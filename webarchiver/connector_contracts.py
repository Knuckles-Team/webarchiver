"""Surface contracts: tool use, links, data locations and business roles."""

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    SurfaceLink,
)

from .tool_use_contracts import CONTRACTS

__all__ = ("CONTRACTS", "LINKS", "LOCATIONS", "ROLES")

LINKS = (
    SurfaceLink(
        task="read-web-page",
        tools=("web_extract", "web_fetch", "web_render"),
        prompts=("webarchiver_operator", "webarchiver_market_researcher"),
        skills=("webarchiver-web-capture",),
    ),
    SurfaceLink(
        task="capture-page-evidence",
        tools=("web_screenshot",),
        prompts=("webarchiver_operator", "webarchiver_market_researcher"),
        skills=("webarchiver-web-capture",),
    ),
    SurfaceLink(
        task="discover-site-pages",
        tools=("web_links", "web_crawl"),
        prompts=("webarchiver_operator", "webarchiver_market_researcher"),
        skills=("webarchiver-web-capture",),
    ),
    SurfaceLink(
        task="research-market-pages",
        tools=("web_links", "web_crawl", "web_extract", "web_render", "web_screenshot"),
        prompts=("webarchiver_market_researcher",),
        skills=("webarchiver-market-research-capture",),
    ),
)

LOCATIONS = (
    DataLocation(
        name="public-web-pages",
        holds=("FetchedWebPage", "ExtractedWebPage", "RenderedWebPage"),
        instance="the public web, read on demand under robots, rate and egress policy",
        read_tool="web_extract",
        federation_key="url",
    ),
    DataLocation(
        name="public-web-links",
        holds=("WebLinkList", "WebCrawlResult"),
        instance="the public web, read on demand under robots, rate and egress policy",
        read_tool="web_links",
        federation_key="seed_url",
    ),
    DataLocation(
        name="public-web-screenshots",
        holds=("WebPageScreenshot",),
        instance="the public web, read on demand under robots, rate and egress policy",
        read_tool="web_screenshot",
        federation_key="url",
    ),
)

ROLES = (
    BusinessRole(
        name="market-research-analyst",
        tasks=("research-market-pages", "read-web-page", "capture-page-evidence"),
        description="Captures competitor and market pages for a cited research brief.",
    ),
)
