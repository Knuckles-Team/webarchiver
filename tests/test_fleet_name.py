"""CONN-WEBARCHIVER-WEB-SOURCE-R001.11: the pack is filed under the fleet name."""

import pytest

pytestmark = pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R001.11")


def test_connector_name_is_the_fleet_name():
    """Content pack, manifest and ingest binding all carry the fleet name."""
    from scion_sdk.connector_identity import connector_name
    from scion_sdk.ingest.live_declaration import load_declaration

    from webarchiver import kg_ingest
    from webarchiver.mcp_server import CONNECTOR_NAME

    assert connector_name("webarchiver") == "webarchiver-mcp"
    assert CONNECTOR_NAME == "webarchiver-mcp"
    assert load_declaration("webarchiver").connector == "webarchiver-mcp"
    assert kg_ingest._BINDING.connector == "webarchiver-mcp"
