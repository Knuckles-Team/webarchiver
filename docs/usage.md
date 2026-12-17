# Usage — API / CLI / MCP

`webarchiver` exposes the same capability three ways: as **MCP tools** an agent
calls, as a **Python API** you import, and as a **CLI**.

## As an MCP server

Once [deployed](deployment.md), the server registers one typed, read-only
tool modules. Each module is independently togglable with a `*TOOL` environment
flag.

## As a Python API

```python
from webarchiver.auth import get_client

api = get_client()        # builds the fetch policy from SDK settings
result = await api.extract("https://example.org/article")
print(result.page.title, result.page.canonical_url)
```

## Fetch policy

`webarchiver` reads public web pages only and keeps nothing; it holds no credentials and sends no cookies or form data. Every tool runs under one policy, which the server also serves as the `webarchiver://policy` resource:

- robots.txt is honoured; a disallowed page is refused as `robots_disallowed`.
- Requests are rate limited per origin; a limited call is refused as `rate_limited`.
- Redirects are followed up to a fixed number of hops and each hop is re-checked against the policy.
- Private, loopback and link-local destinations are refused as `egress_denied`.
- Responses over the size cap or of an unaccepted content type are refused (`policy_refused`, `unsupported_type`).
- Every result carries `final_url`, `retrieved_at` and `content_digest`.
- The closed set of refusal reasons is `robots_disallowed`, `egress_denied`, `policy_refused`, `unsupported_type`, `extract_empty`, `rate_limited` and `upstream_failed`.

`web_fetch` and `web_extract` follow the scion-sdk web-source contract, so they return the same request, page result and refusal reasons as every other page connector, and each page names its `backend` (`webarchiver`). `web_render` uses headless Chromium for pages built by scripts: ad and tracker requests are aborted, as are requests to destinations outside the public egress boundary, and fixed or sticky overlays are removed. `web_crawl` is a bounded breadth-first walk from one seed URL that returns up to 1000 page URLs under the same robots and rate policy.

| Setting | Default | Meaning |
|---|---|---|
| `WEBARCHIVER_USER_AGENT` | `webarchiver/1.0 (+https://github.com/Knuckles-Team/webarchiver)` | Sent on every request and used as the robots.txt agent token. |
| `WEBARCHIVER_MAX_BYTES` | `5242880` (5 MiB) | Largest response body accepted. |
| `WEBARCHIVER_MIN_INTERVAL_S` | `1.0` | Minimum seconds between two requests to the same origin. |
| `WEBARCHIVER_TIMEOUT_S` | `20` | Per-request timeout in seconds. |
| `WEBARCHIVER_OBEY_ROBOTS` | `true` | Respect robots.txt. |
| `WEBARCHIVER_ALLOWED_PRIVATE_HOSTS` | empty | Comma-separated private hosts that may be fetched. |
| `WEBARCHIVER_ALLOW_LOOPBACK` | `false` | Allow fetching loopback addresses such as localhost. |

## As a CLI

Optionally tune the fetch policy (`WEBARCHIVER_MIN_INTERVAL_S`, `WEBARCHIVER_MAX_BYTES`,
`WEBARCHIVER_OBEY_ROBOTS`), then run `webarchiver-mcp --transport stdio`.

### Explicit HTTP endpoint

HTTPS remains the default. For an existing HTTP-only endpoint you are authorized
to use, set `WEBARCHIVER_BASE_URL=http://service.example.invalid` and explicitly
set `WEBARCHIVER_ALLOW_PLAINTEXT=true`. This forwards the SDK's
`HttpClientOptions.allow_plaintext` choice only to that vendor client. Requests
remain bound to its exact scheme, host and port; redirects stay disabled.
HTTP carries requests without TLS encryption. The flag never retries HTTPS over
HTTP, changes certificate verification, or authorizes another endpoint. OIDC
token exchanges retain their separate TLS policy. Leave the flag false for HTTPS.
