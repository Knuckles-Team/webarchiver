"""A capture joins the shared citation key (CONN-WEBARCHIVER-WEB-SOURCE-R007)."""

from __future__ import annotations

import asyncio
from types import SimpleNamespace
from typing import Any

import pytest
from scion_sdk.links import (
    declaration_problem,
    get_contract,
    key_node_id,
    normalize_key,
)

from webarchiver import kg_ingest

CONTRACT = get_contract("source-citation-link")


class _Ingest:
    def __init__(self) -> None:
        self.calls: list[Any] = []

    async def submit(self, binding: Any, changes: Any) -> Any:
        self.calls.append((binding, changes))
        return SimpleNamespace(
            affected_count=len(changes.entities),
            relationship_count=len(changes.relationships),
        )


def _ingest(captures: list[dict[str, Any]]) -> tuple[dict[str, int], Any]:
    fake = _Ingest()
    result = asyncio.run(kg_ingest.ingest_captures(captures, ingest=fake))
    return result, fake.calls[0][1]


@pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R007")
def test_every_capture_class_is_an_anchor_of_the_contract() -> None:
    for record_type in kg_ingest.CAPTURE_TYPES.values():
        assert (
            declaration_problem(
                kg_ingest.CITATION_CONTRACT, "anchor", record_type, "hasLinkKey"
            )
            is None
        )


@pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R007")
def test_a_capture_carries_the_normalized_citation_key() -> None:
    captures = [
        {
            "id": "cap-1",
            "kind": "fetched",
            "url": "HTTPS://Example.COM:443/Post/?utm_source=x#top",
        },
        {"id": "cap-2", "kind": "rendered", "url": "https://example.com/Post"},
        {"id": "cap-3", "kind": "screenshot", "url": "https://example.com/Post/"},
    ]
    result, changes = _ingest(captures)
    key = normalize_key(CONTRACT, "https://example.com/Post")
    node = key_node_id(CONTRACT, key)
    assert result == {"nodes": 4, "edges": 3, "link_refusals": 0}
    keys = [e for e in changes.entities if e.node_type == "LinkKey"]
    assert [e.id for e in keys] == [node]
    assert keys[0].properties == {"contract": "source-citation-link", "key": key}
    assert {(r.source.id, r.relationship, r.target) for r in changes.relationships} == {
        (cap["id"], "hasLinkKey", node) for cap in captures
    }
    assert {e.id: e.node_type for e in changes.entities if e.id != node} == {
        "cap-1": "FetchedWebPage",
        "cap-2": "RenderedWebPage",
        "cap-3": "WebPageScreenshot",
    }


@pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R007")
def test_an_unusable_url_refuses_one_edge_not_the_run() -> None:
    result, changes = _ingest(
        [
            {"id": "cap-1", "kind": "fetched", "url": "https://example.com/a"},
            {"id": "cap-2", "kind": "fetched", "url": "not a url"},
        ]
    )
    assert result["link_refusals"] == 1
    assert {e.id for e in changes.entities if e.node_type == "FetchedWebPage"} == {
        "cap-1",
        "cap-2",
    }
    assert {r.source.id for r in changes.relationships} == {"cap-1"}


@pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R007")
def test_the_submission_builds_an_engine_request() -> None:
    from scion_sdk.ingest.request import build_request

    _, changes = _ingest(
        [{"id": "cap-1", "kind": "fetched", "url": "https://example.com/a"}]
    )
    request = build_request(kg_ingest._BINDING, changes, previous=None)
    assert {r.relation_reference.rsplit("/", 1)[-1] for r in request.relationships} == {
        "hasLinkKey"
    }
