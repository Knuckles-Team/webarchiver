# Webarchiver

[Pages](https://knuckles-team.github.io/webarchiver/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=webarchiver) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/webarchiver)](https://pypi.org/project/webarchiver/) [![License](https://img.shields.io/pypi/l/webarchiver)](LICENSE) [![CI](https://github.com/Knuckles-Team/webarchiver/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/webarchiver/actions/workflows/connector.yml)

Fetch web pages politely, extract their main text as markdown, render them in a browser, take screenshots, list links and discover the pages of a site.

## What you can ask

- Fetch this article and give me its title, author and text as markdown.
- List every outbound link on this page.
- Take a screenshot of our status page and tell me what it shows.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Webarchiver tools")`. Arbora serves this connector as the fleet server `webarchiver`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `webarchiver`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install webarchiver
webarchiver --transport stdio
```

## Example

Returns the outbound http(s) links found on the page; nothing is changed anywhere.

```python
act(
    op="fleet.call",
    params={
        "server": "webarchiver",
        "tool": "web_links",
        "arguments": {"url": "https://example.com/"},
    },
)
```

## Tools by purpose

6 tools; 6 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Fetch and extract | Fetch a page while honouring robots.txt and rate limits, or extract its main content as markdown. | none |
| Render and screenshot | Load a page in a headless browser to get its rendered DOM or a PNG screenshot. | none |
| Links and crawling | List the links of one page or discover up to 1000 page URLs from a starting address. | none |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `WEBARCHIVER_USER_AGENT` | no | The user agent sent with every request. |
| `WEBARCHIVER_MAX_BYTES` | no | Largest response body to accept, in bytes. |
| `WEBARCHIVER_MIN_INTERVAL_S` | no | Minimum seconds between two requests to the same domain. |
| `WEBARCHIVER_TIMEOUT_S` | no | Seconds to wait for a page before giving up. |
| `WEBARCHIVER_OBEY_ROBOTS` | no | Respect robots.txt (on by default). |
| `WEBARCHIVER_ALLOWED_PRIVATE_HOSTS` | no | Comma-separated private hosts that may be fetched; private addresses are refused otherwise. |
| `WEBARCHIVER_ALLOW_LOOPBACK` | no | Allow fetching loopback addresses such as localhost. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
