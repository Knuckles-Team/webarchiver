"""webarchiver passes the SDK web-source conformance kit (CONN-WEBARCHIVER-WEB-SOURCE-R001.1)."""

from __future__ import annotations

import pytest
from fastmcp import Client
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
    """The rate limiter's clock and sleeper, and the fixture site's arrival clock.

    Time moves only when the limiter sleeps, so the spacing the kit measures
    between page arrivals cannot be moved by scheduler delay under load.
    """

    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now

    async def sleep(self, seconds: float) -> None:
        self.now += seconds

    def drive(self, limiter: object) -> None:
        limiter.clock = self  # type: ignore[attr-defined]
        limiter.sleep = self.sleep  # type: ignore[attr-defined]


async def _run_kit(
    monkeypatch: pytest.MonkeyPatch, interval: float, kit_interval: float
):
    auth_module.close_client()
    monkeypatch.setenv("WEBARCHIVER_ALLOW_LOOPBACK", "true")
    monkeypatch.setenv("WEBARCHIVER_MIN_INTERVAL_S", str(interval))
    clock = VirtualClock()
    clock.drive(auth_module.get_client().fetcher.limiter)
    server, _args, _mw = get_mcp_instance(command_args=[])
    with fixture_site(clock=clock) as site:
        async with Client(server) as client:
            report = await check_web_source(
                fastmcp_caller(client),
                site,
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
