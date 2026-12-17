"""What Web Archiver provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
)

DECLARATION = ConnectorDeclaration(
    title="Web Archiver",
    capabilities=(
        CapabilityClaim(
            id="web.extract", tool="web_extract", arguments={"url": "request.url"}
        ),
        CapabilityClaim(id="web", tool="web_fetch"),
        CapabilityClaim(id="browser", tool="web_render"),
    ),
)
