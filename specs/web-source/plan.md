# CONN-WEBARCHIVER-WEB-SOURCE — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

This plan states how `webarchiver` delivers the rows of `CONN-WEBARCHIVER-WEB-SOURCE`. The live caller is the `webarchiver-mcp` console script. The owner is the `webarchiver` package. The rows reuse the `scion-sdk` helpers and add no second authority. The plan changes no runtime code.

## Technical Context

- **Language/Version**: Python >=3.12,<3.15
- **Primary Dependencies**: scion-sdk[mcp]>=0.6.4,<0.7.0; fastmcp; further pins in `pyproject.toml` (scion-sdk[mcp]>=0.6.4,<0.7.0, trafilatura>=2.0.0,<3.0.0, lxml>=6.0.0, playwright>=1.55.0,<2.0.0)
- **Storage**: N/A, the connector keeps no store of its own
- **Testing**: pytest; each row names the proving test as `path::name`
- **Target Platform**: Linux container and stdio or streamable HTTP MCP clients
- **Project Type**: connector
- **Performance Goals**: N/A, the vendor service sets the latency
- **Constraints**: vendor calls go through the SDK governed client; no connector-local transport
- **Scale/Scope**: 12 active row(s) in this spec

## Constitution Check

- Organization constitution 1.5.0, spec-first change: pass. Every behaviour is a row of this spec with a bound or planned test.
- Repository article R-I, connector scope: pass. The rows stay inside this connector's one external system and reuse the SDK for shared capabilities.

## Project Structure

- `webarchiver/api/web_source.py` (existing)
- `tests/test_conformance.py` (existing)
- `webarchiver/api/fetcher.py` (existing)
- `webarchiver/api/policy.py` (existing)
- `webarchiver/api/extraction.py` (existing)
- `tests/test_extract.py` (existing)
- `webarchiver/mcp_server.py` (existing)
- `webarchiver/api/browser.py` (existing)
- `tests/test_served.py` (existing)
- `webarchiver/api/request_filter.py` (existing)
- `webarchiver/api/crawl.py` (existing)
- `tests/test_crawl.py` (existing)
- `tests/test_kg_ingest.py` (existing)
- `webarchiver/kg_ingest.py` (existing)
- `pyproject.toml` (existing)
- `webarchiver/__init__.py` (existing)
- `tests/test_fleet_name.py` (new, planned)

## Phase 0: Research

No unknowns. Every row names its code and test; the caller chain of each row was read from the code.

## Phase 1: Design

### Summary

This plan states how `webarchiver` delivers the rows of `CONN-WEBARCHIVER-WEB-SOURCE`. The live caller is the `webarchiver-mcp` console script. The owner is the `webarchiver` package. The rows reuse the `scion-sdk` helpers and add no second authority. The plan changes no runtime code.

### Technical Context

- **Language/Version**: Python >=3.12,<3.15
- **Primary Dependencies**: scion-sdk[mcp]>=0.6.4,<0.7.0; fastmcp; further pins in `pyproject.toml` (scion-sdk[mcp]>=0.6.4,<0.7.0, trafilatura>=2.0.0,<3.0.0, lxml>=6.0.0, playwright>=1.55.0,<2.0.0)
- **Storage**: N/A, the connector keeps no store of its own
- **Testing**: pytest; each row names the proving test as `path::name`
- **Target Platform**: Linux container and stdio or streamable HTTP MCP clients
- **Project Type**: connector
- **Performance Goals**: N/A, the vendor service sets the latency
- **Constraints**: vendor calls go through the SDK governed client; no connector-local transport
- **Scale/Scope**: 12 active row(s) in this spec

### Constitution Check

- Organization constitution 1.5.0, spec-first change: pass. Every behaviour is a row of this spec with a bound or planned test.
- Repository article R-I, connector scope: pass. The rows stay inside this connector's one external system and reuse the SDK for shared capabilities.

### Project Structure

- `webarchiver/api/web_source.py` (existing)
- `tests/test_conformance.py` (existing)
- `tests/test_extract.py` (existing)
- `tests/test_served.py` (existing)
- `webarchiver/api/crawl.py` (existing)
- `tests/test_crawl.py` (existing)
- `tests/test_startup.py` (existing)
- `webarchiver/mcp_server.py` (existing)
- `webarchiver/kg_ingest.py` (existing)
- `pyproject.toml` (existing)
- `webarchiver/__init__.py` (existing)
- `tests/test_conformance_served.py` (new, planned)
- `tests/test_fleet_name.py` (new, planned)

### Phase 0: Research

No unknowns. Every row names its code and test; the caller chain of each row was read from the code.

### Phase 1: Design

### Summary

This plan states how `webarchiver` delivers the rows of `CONN-WEBARCHIVER-WEB-SOURCE`. The live caller is the `webarchiver-mcp` console script. The owner is the `webarchiver` package. The rows reuse the `scion-sdk` helpers and add no second authority. The plan changes no runtime code.

### Technical Context

- **Language/Version**: Python >=3.12,<3.15
- **Primary Dependencies**: scion-sdk[mcp]>=0.6.4,<0.7.0; fastmcp; further pins in `pyproject.toml` (scion-sdk[mcp]>=0.6.4,<0.7.0, trafilatura>=2.0.0,<3.0.0, lxml>=6.0.0, playwright>=1.55.0,<2.0.0)
- **Storage**: N/A, the connector keeps no store of its own
- **Testing**: pytest; each row names the proving test as `path::name`
- **Target Platform**: Linux container and stdio or streamable HTTP MCP clients
- **Project Type**: connector
- **Performance Goals**: N/A, the vendor service sets the latency
- **Constraints**: vendor calls go through the SDK governed client; no connector-local transport
- **Scale/Scope**: 12 active row(s) in this spec

### Constitution Check

- Organization constitution 1.5.0, spec-first change: pass. Every behaviour is a row of this spec with a bound or planned test.
- Repository article R-I, connector scope: pass. The rows stay inside this connector's one external system and reuse the SDK for shared capabilities.

### Project Structure

- `webarchiver/api/web_source.py` (existing)
- `tests/test_conformance.py` (existing)
- `tests/test_extract.py` (existing)
- `tests/test_served.py` (existing)
- `webarchiver/api/crawl.py` (existing)
- `tests/test_crawl.py` (existing)
- `tests/test_startup.py` (existing)
- `webarchiver/mcp_server.py` (existing)
- `webarchiver/kg_ingest.py` (existing)
- `pyproject.toml` (existing)
- `webarchiver/__init__.py` (existing)
- `tests/test_conformance_served.py` (new, planned)
- `tests/test_fleet_name.py` (new, planned)

### Phase 0: Research

No unknowns. Every row names its code and test; the caller chain of each row was read from the code.

### Phase 1: Design

### Existing system and reuse

`Webarchiver.launch_browser` at `webarchiver/webarchiver.py:63` holds the existing browser capture with ad removal. It becomes the render and screenshot path. The fetch and extraction tools are new. The SDK supplies the contract types, the server factory, the egress policy and the conformance kit.

### Architecture

Call path: arbora `research.web` -> engine work item of kind `WebPage` -> SDK ingest worker -> `WebFetchSourceAdapter.extract` -> this connector `web_extract` -> engine `SourceIngest`.

The connector holds no store and no selection rule. It returns one page result or one typed refusal per call.

### Interfaces and data model

The tool arguments and results are the SDK contract types of `SCION-SOURCE-INGEST-R005.40.1`. No connector-local result type exists.

### Live integration path

The production caller is `WebFetchSourceAdapter.extract` in the SDK. arbora reaches it through the engine work item of `ARBORA-OPS-R067.2`.

### Quality and release gates

The SDK conformance kit of `SCION-SOURCE-INGEST-R005.40.2` must pass against the served connector.

### Risks, alternatives, and decisions

A spec-only change on `main` must not publish a release. Merge commits for spec text carry `[skip ci]`.

### Phase 2: Task approach

`tasks.md` holds one task per row, producer first. Rows that depend on none run in parallel. A task is checked when its `Spec:` trailer is on the default branch.

### Complexity Tracking

None. The constitution check passed.

### Build contract

- `pre-commit run --all-files` runs ruff check, ruff format, the shared `connector-standard`, `spec`, `secrets` and `dependency-readiness` gates at the pinned shared revision.
- `uv run pytest tests` runs the proving tests; the shared complexity, duplication and KISS gates apply their org thresholds and this repository sets no local override.
- A change adds no scanner suppression and no duplicate implementation of an SDK helper.

### Production caller chain

- `CONN-WEBARCHIVER-WEB-SOURCE-R001.11`: `webarchiver-mcp` in `pyproject.toml` runs `webarchiver.mcp_server:mcp_server`, which builds the server from the `scion_sdk.connector` entry point `webarchiver` (`webarchiver/__init__.py:0`); `connector_name("webarchiver")` in the SDK resolves the same entry point name for the content pack, the manifest and the ingest binding.
- `CONN-WEBARCHIVER-WEB-SOURCE-R003`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, whose `ConnectorContent` (webarchiver/mcp_server.py:30) serves `webarchiver/ontology/*.ttl`, `webarchiver/prompts/*.json` and `webarchiver/skills/*/SKILL.md` through the SDK content provider.
- `CONN-WEBARCHIVER-WEB-SOURCE-R003.1`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, whose `ConnectorContent` (webarchiver/mcp_server.py:30) serves `webarchiver/ontology/*.ttl`, `webarchiver/prompts/*.json` and `webarchiver/skills/*/SKILL.md` through the SDK content provider.
- `CONN-WEBARCHIVER-WEB-SOURCE-R003.2`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, whose `ConnectorContent` (webarchiver/mcp_server.py:30) serves `webarchiver/ontology/*.ttl`, `webarchiver/prompts/*.json` and `webarchiver/skills/*/SKILL.md` through the SDK content provider.
- `CONN-WEBARCHIVER-WEB-SOURCE-R003.3`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, whose `ConnectorContent` (webarchiver/mcp_server.py:30) serves `webarchiver/ontology/*.ttl`, `webarchiver/prompts/*.json` and `webarchiver/skills/*/SKILL.md` through the SDK content provider.

### Cross-repo seams

None. The rows depend only on the published `scion-sdk` package, which the connector imports.

### Phase 2: Task approach

`tasks.md` holds one task per row, producer first. Rows that depend on none run in parallel. A task is checked when its `Spec:` trailer is on the default branch.

### Complexity Tracking

None. The constitution check passed.

### Build contract

- `pre-commit run --all-files` runs ruff check, ruff format, the shared `connector-standard`, `spec`, `secrets` and `dependency-readiness` gates at the pinned shared revision.
- `uv run pytest tests` runs the proving tests; the shared complexity, duplication and KISS gates apply their org thresholds and this repository sets no local override.
- A change adds no scanner suppression and no duplicate implementation of an SDK helper.

### Production caller chain

- `CONN-WEBARCHIVER-WEB-SOURCE-R001.11`: `webarchiver-mcp` in `pyproject.toml` runs `webarchiver.mcp_server:mcp_server`, which builds the server from the `scion_sdk.connector` entry point `webarchiver` (`webarchiver/__init__.py:0`); `connector_name("webarchiver")` in the SDK resolves the same entry point name for the content pack, the manifest and the ingest binding.

### Cross-repo seams

None. The rows depend only on the published `scion-sdk` package, which the connector imports.

### Adoption of scion-sdk 0.10.0 (CONN-WEBARCHIVER-WEB-SOURCE-R004)

- Owner. This repository, the import lines named in `CONN-WEBARCHIVER-WEB-SOURCE-R004`. The paths belong to scion-sdk.
- Cohesion. The import edits, the pin and the lock change together and sit in one change.
- Dependency direction. The connector imports public modules of the SDK units; no import points to a private module.
- Interface depth. The connector uses the public surface only.
- Special cases. None. Every removed path takes the same replacement, with no alias.
- State. None.
- Environment. None. The pin is package metadata, not environment code.

### A page gives typed offers and public contacts (CONN-WEBARCHIVER-WEB-SOURCE-R020)

- **Owner:** this connector; the change sits in `webarchiver/api/contacts.py` (new), `webarchiver/api/offers.py` (new), `webarchiver/api/policy.py`.
- **Cohesion:** two pure readers over the existing fetch, no state.
- **Dependency direction:** The tools call the client methods, and the client calls the SDK transport. Nothing imports another connector.
- **Interface depth:** 3 rows, each with one small tool contract or one packaged file. Call sites: the served tools and their tests.
- **Special cases:** None beyond the typed refusals of the rows.
- **State:** None. The upstream system holds every record.
- **Environment:** Offline tests with recorded answers; one live read needs the settings of the connector.

## Phase 2: Task approach

`tasks.md` holds one task per row, producer first. Rows that depend on none run in parallel. A task is checked when its `Spec:` trailer is on the default branch.

The tasks of `CONN-WEBARCHIVER-WEB-SOURCE-R020` follow the row order: declaration first, tools next, the packaged prompt last.

## Complexity Tracking

None. The constitution check passed.

## Build contract

- `pre-commit run --all-files` runs ruff check, ruff format, the shared `connector-standard`, `spec`, `secrets` and `dependency-readiness` gates at the pinned shared revision.
- `uv run pytest tests` runs the proving tests; the shared complexity, duplication and KISS gates apply their org thresholds and this repository sets no local override.
- A change adds no scanner suppression and no duplicate implementation of an SDK helper.

## Production caller chain

- `CONN-WEBARCHIVER-WEB-SOURCE-R001.1`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, which calls `register_web_source_tools` (webarchiver/mcp_server.py:46) over `WebarchiverSource` (webarchiver/api/web_source.py:31).
- `CONN-WEBARCHIVER-WEB-SOURCE-R001.2`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, which calls `register_web_source_tools` (webarchiver/mcp_server.py:46) over `WebarchiverSource` (webarchiver/api/web_source.py:31); the fetcher in `webarchiver/api/fetcher.py` applies robots, rate and size policy of `webarchiver/api/policy.py`.
- `CONN-WEBARCHIVER-WEB-SOURCE-R001.3`: an MCP client calls `web_render` or `web_screenshot`, registered by `register_tool_surface` in `webarchiver/mcp_server.py`, which reach `webarchiver/api/browser.py` through `Webarchiver.launch_browser`.
- `CONN-WEBARCHIVER-WEB-SOURCE-R001.4`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, which calls `register_web_source_tools` (webarchiver/mcp_server.py:46) over `WebarchiverSource` (webarchiver/api/web_source.py:31); refusals come from `webarchiver/api/policy.py` and `webarchiver/api/request_filter.py`.
- `CONN-WEBARCHIVER-WEB-SOURCE-R001.5`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, which calls `register_web_source_tools` (webarchiver/mcp_server.py:46) over `WebarchiverSource` (webarchiver/api/web_source.py:31).
- `CONN-WEBARCHIVER-WEB-SOURCE-R001.6`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, which calls `register_web_source_tools` (webarchiver/mcp_server.py:46) over `WebarchiverSource` (webarchiver/api/web_source.py:31); the SDK conformance kit calls the served tools, then `connector-sync --once` ingests one page.
- `CONN-WEBARCHIVER-WEB-SOURCE-R001.7`: an MCP client calls `web_crawl`, implemented in `webarchiver/api/crawl.py`, which fetches every page through the same fetcher.
- `CONN-WEBARCHIVER-WEB-SOURCE-R001.8`: the ingest runner reads `webarchiver/connector_manifest.yml`, whose `schema_mappings` resolve `manifest:<connector>#schema_mappings/Document` and `Chunk`.
- `CONN-WEBARCHIVER-WEB-SOURCE-R001.10`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, which calls `register_web_source_tools` (webarchiver/mcp_server.py:46) over `WebarchiverSource` (webarchiver/api/web_source.py:31); the SDK conformance kit runs against the served connector in process.
- `CONN-WEBARCHIVER-WEB-SOURCE-R001.11`: `webarchiver-mcp` in `pyproject.toml` runs `webarchiver.mcp_server:mcp_server`, which builds the server from the `scion_sdk.connector` entry point `webarchiver` (`webarchiver/__init__.py:0`); `connector_name("webarchiver")` in the SDK resolves the same entry point name for the content pack, the manifest and the ingest binding.
- `CONN-WEBARCHIVER-WEB-SOURCE-R002`: the `webarchiver-mcp` console script runs `webarchiver.mcp_server:mcp_server`, which calls `register_web_source_tools` (webarchiver/mcp_server.py:46) over `WebarchiverSource` (webarchiver/api/web_source.py:31).

The rows of `CONN-WEBARCHIVER-WEB-SOURCE-R020` start at the host call, reach the served tool and end at the client method that each row names.

## Cross-repo seams

- Contract — shared vocabulary, roles and write rules: `CONN-WEBARCHIVER-WEB-SOURCE-R020.1`. Contract: [household-and-outreach-seam.md](contracts/household-and-outreach-seam.md).
- source-citation-link: capture anchor: `CONN-WEBARCHIVER-WEB-SOURCE-R007`. Contract: [source-citation-link.md](contracts/source-citation-link.md).

The rows depend only on the published `scion-sdk` package, which the connector imports.
