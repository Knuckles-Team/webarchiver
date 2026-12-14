"""Typed source observations for Webarchiver, submitted through the SDK.

The configured ingest service owns durable checkpoints and engine transport.
These helpers perform no work at import time; missing configuration and rejected
submissions propagate to the caller. Invoke only for authorized source reads.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from scion_sdk.ingest import (
    ChangeSet,
    ContractSource,
    Document,
    Entity,
    EntityRef,
    KnowledgeIngest,
    MediaAsset,
    Relationship,
    current_ingest,
)
from scion_sdk.links import (
    HAS_LINK_KEY,
    LINK_KEY_NODE_TYPE,
    LinkContractError,
    get_contract,
    key_node_id,
    normalize_key,
)

#: The local declaration the engine must have accepted: the connector's data sources
#: and schema mappings.
_DECLARATION = Path(__file__).parent / "connector_sources.py"

#: The contract every binding of this connector runs under; its digest is the
#: SHA-256 of the shipped declaration, so a changed declaration is refused
#: (``contract_not_accepted``) until the engine accepts the new one.
CONTRACT = ContractSource(digest=hashlib.sha256(_DECLARATION.read_bytes()).hexdigest())

_BINDING = CONTRACT.bind("webarchiver-mcp", "webarchiver")

#: The citation-to-capture join: a capture is the anchor, keyed by its fetched URL.
CITATION_CONTRACT = "source-citation-link"

#: The record class of each kind of capture the connector serves.
CAPTURE_TYPES: dict[str, str] = {
    "fetched": "FetchedWebPage",
    "rendered": "RenderedWebPage",
    "screenshot": "WebPageScreenshot",
}


async def _submit(changes: ChangeSet, ingest: KnowledgeIngest | None) -> dict[str, int]:
    service = ingest if ingest is not None else current_ingest()
    receipt = await service.submit(_BINDING, changes)
    return {"nodes": receipt.affected_count, "edges": receipt.relationship_count}


async def ingest_records(
    records: list[dict[str, Any]], *, ingest: KnowledgeIngest | None = None
) -> dict[str, int]:
    """Submit records as the starter manifest resource; adapt the mapping first."""
    entities = []
    for record in records:
        record_id = record.get("id")
        if record_id is None or not str(record_id).strip():
            raise ValueError("each source record needs a stable id")
        entities.append(
            Entity(
                id=str(record_id),
                node_type="WebarchiverResource",
                properties={
                    "name": record.get("name") or record.get("title") or str(record_id)
                },
            )
        )
    if not entities:
        raise ValueError("ingest_records needs at least one record")
    return await _submit(ChangeSet(entities=tuple(entities)), ingest)


async def ingest_documents(
    docs: list[dict[str, Any]], *, ingest: KnowledgeIngest | None = None
) -> dict[str, int]:
    """Submit text through SDK Document models, preserving the source identity."""
    if not docs:
        raise ValueError("ingest_documents needs at least one document")
    documents = tuple(
        Document(
            id=str(doc["id"]),
            text=doc["text"],
            title=doc.get("title"),
            source_uri=doc.get("source_uri"),
        )
        for doc in docs
    )
    return await _submit(ChangeSet(documents=documents), ingest)


async def ingest_blob(
    data: bytes,
    *,
    mime_type: str,
    name: str = "",
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int]:
    """Submit media through SDK MediaAsset; storage belongs to the engine."""
    if not data or not mime_type.strip():
        raise ValueError("media requires non-empty bytes and a MIME type")
    return await _submit(
        ChangeSet(
            media=(
                MediaAsset(
                    data=data,
                    mime_type=mime_type,
                    name=name,
                ),
            )
        ),
        ingest,
    )


async def ingest_captures(
    captures: list[dict[str, Any]], *, ingest: KnowledgeIngest | None = None
) -> dict[str, int]:
    """Submit captured pages, each anchored on the shared citation key of its URL.

    A capture is ``{"id", "url", "kind"}`` with ``kind`` one of ``CAPTURE_TYPES``.
    The key is the ``source-citation-link`` contract's normalization of the
    fetched URL, so a citation elsewhere that names the same page reaches the
    capture. A URL that is no key refuses that one edge: the capture is still
    submitted, and ``link_refusals`` counts it.
    """
    contract = get_contract(CITATION_CONTRACT)
    entities: dict[str, Entity] = {}
    relationships: list[Relationship] = []
    refused = 0
    for capture in captures:
        record_id = capture.get("id")
        if record_id is None or not str(record_id).strip():
            raise ValueError("each capture needs a stable id")
        record_type = CAPTURE_TYPES[str(capture["kind"])]
        record_id = str(record_id)
        entities[record_id] = Entity(
            id=record_id, node_type=record_type, properties={"url": capture["url"]}
        )
        try:
            key = normalize_key(contract, capture["url"])
        except LinkContractError:
            refused += 1
            continue
        node_id = key_node_id(contract, key)
        entities[node_id] = Entity(
            id=node_id,
            node_type=LINK_KEY_NODE_TYPE,
            properties={"contract": contract.name, "key": key},
        )
        relationships.append(
            Relationship(
                source=EntityRef(id=record_id, node_type=record_type),
                target=node_id,
                relationship=HAS_LINK_KEY,
            )
        )
    if not entities:
        raise ValueError("ingest_captures needs at least one capture")
    sent = await _submit(
        ChangeSet(
            entities=tuple(entities.values()), relationships=tuple(relationships)
        ),
        ingest,
    )
    return {**sent, "link_refusals": refused}
