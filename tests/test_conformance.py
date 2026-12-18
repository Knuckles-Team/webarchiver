"""webarchiver passes the SDK web-source conformance kit (CONN-WEBARCHIVER-WEB-SOURCE-R001.1)."""

from __future__ import annotations

from dataclasses import replace

import pytest
from fastmcp import Client
from scion_sdk.testing._routed_http_server import RoutedHttpServer, RoutedRequest
from scion_sdk.testing.web_source_conformance import (
    check_web_source,
    fastmcp_caller,
    fixture_site,
    served_tool_schemas,
)

import webarchiver.auth as auth_module
from webarchiver.mcp_server import get_mcp_instance

INTERVAL = 0.3


class VirtualClock:
    """The rate limiter's clock and sleeper: time moves only when it sleeps.

    The kit measures spacing between page arrivals. Real arrival times are
    stamped by a server thread, so scheduler delay under load moves them; the
    limiter's own grants, read off this clock, cannot be moved.
    """

    def __init__(self) -> None:
        self.now = 1000.0
        self.grants: list[float] = []

    def __call__(self) -> float:
        return self.now

    async def sleep(self, seconds: float) -> None:
        self.now += seconds

    def watch(self, limiter: object) -> None:
        acquire = limiter.acquire  # type: ignore[attr-defined]

        async def acquire_and_record(origin: str) -> None:
            await acquire(origin)
            self.grants.append(self.now)

        limiter.clock = self  # type: ignore[attr-defined]
        limiter.sleep = self.sleep  # type: ignore[attr-defined]
        limiter.acquire = acquire_and_record  # type: ignore[attr-defined]


class VirtualTimeSite:
    """The fixture site, with each request stamped by the limiter's grant.

    Each fetch takes one grant and then sends one request, in order, so the
    nth request on the site is the nth grant on the clock.
    """

    def __init__(self, site: RoutedHttpServer, clock: VirtualClock) -> None:
        self._site = site
        self._clock = clock

    @property
    def base_url(self) -> str:
        return self._site.base_url

    @property
    def requests(self) -> list[RoutedRequest]:
        return [
            replace(request, at=at)
            for request, at in zip(
                self._site.requests, self._clock.grants, strict=False
            )
        ]


async def _run_kit(
    monkeypatch: pytest.MonkeyPatch, interval: float, kit_interval: float
):
    auth_module.close_client()
    monkeypatch.setenv("WEBARCHIVER_ALLOW_LOOPBACK", "true")
    monkeypatch.setenv("WEBARCHIVER_MIN_INTERVAL_S", str(interval))
    clock = VirtualClock()
    clock.watch(auth_module.get_client().fetcher.limiter)
    server, _args, _mw = get_mcp_instance(command_args=[])
    with fixture_site() as real_site:
        site = VirtualTimeSite(real_site, clock)
        async with Client(server) as client:
            report = await check_web_source(
                fastmcp_caller(client),
                site,  # type: ignore[arg-type]
                backend="webarchiver",
                served_tools=await served_tool_schemas(client),
                min_interval_s=kit_interval,
            )
    auth_module.close_client()
    return report


@pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R001.1")
@pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R001.6")
@pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R001.10")
async def test_webarchiver_conforms_to_the_web_source_contract(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    report = await _run_kit(monkeypatch, INTERVAL, INTERVAL)
    assert report.ok, report.results


@pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R001.10")
async def test_the_rate_limit_check_still_detects_an_unspaced_connector(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    report = await _run_kit(monkeypatch, 0.0, INTERVAL)
    assert report.broken == ("rate_limit",), report.results
