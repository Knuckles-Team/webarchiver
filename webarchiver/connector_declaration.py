"""What Webarchiver provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.

The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Fetch web pages politely, extract their main text as markdown, render them in a browser, "
        "take screenshots, list links and discover the pages of a site."
    ),
    asks=(
        "Fetch this article and give me its title, author and text as markdown.",
        "List every outbound link on this page.",
        "Take a screenshot of our status page and tell me what it shows.",
    ),
    example=ProfileExample(
        tool="web_links",
        arguments={"url": "https://example.com/"},
        text="Returns the outbound http(s) links found on the page; nothing is changed anywhere.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Fetch and extract",
            can_do="Fetch a page while honouring robots.txt and rate limits, or extract its main content as markdown.",
            tools=("web_fetch", "web_extract"),
        ),
        ProfilePurpose(
            purpose="Render and screenshot",
            can_do="Load a page in a headless browser to get its rendered DOM or a PNG screenshot.",
            tools=("web_render", "web_screenshot"),
        ),
        ProfilePurpose(
            purpose="Links and crawling",
            can_do="List the links of one page or discover up to 1000 page URLs from a starting address.",
            tools=("web_links", "web_crawl"),
        ),
    ),
    settings=(
        ProfileSetting(
            name="WEBARCHIVER_USER_AGENT",
            required=False,
            meaning="The user agent sent with every request.",
            example="my-archiver/1.0",
        ),
        ProfileSetting(
            name="WEBARCHIVER_MAX_BYTES",
            required=False,
            meaning="Largest response body to accept, in bytes.",
        ),
        ProfileSetting(
            name="WEBARCHIVER_MIN_INTERVAL_S",
            required=False,
            meaning="Minimum seconds between two requests to the same domain.",
        ),
        ProfileSetting(
            name="WEBARCHIVER_TIMEOUT_S",
            required=False,
            meaning="Seconds to wait for a page before giving up.",
        ),
        ProfileSetting(
            name="WEBARCHIVER_OBEY_ROBOTS",
            required=False,
            meaning="Respect robots.txt (on by default).",
        ),
        ProfileSetting(
            name="WEBARCHIVER_ALLOWED_PRIVATE_HOSTS",
            required=False,
            meaning="Comma-separated private hosts that may be fetched; private addresses are refused otherwise.",
            example="intranet.example.com",
        ),
        ProfileSetting(
            name="WEBARCHIVER_ALLOW_LOOPBACK",
            required=False,
            meaning="Allow fetching loopback addresses such as localhost.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    title="Webarchiver",
    profile=PROFILE,
    capabilities=(
        CapabilityClaim(
            id="web.extract", tool="web_extract", arguments={"url": "request.url"}
        ),
        CapabilityClaim(id="web", tool="web_fetch"),
    ),
)
