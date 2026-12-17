# CONN-WEBARCHIVER-WEB-SOURCE — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-WEBARCHIVER-WEB-SOURCE-R001` | covered by the child rows | See each child. |
| T-002 | `CONN-WEBARCHIVER-WEB-SOURCE-R001.1` | `tests/test_conformance.py::test_webarchiver_conforms_to_the_web_source_contract` | The served tool schemas equal the contract's, and an unknown argument is refused. |
| T-003 | `CONN-WEBARCHIVER-WEB-SOURCE-R001.2` | `tests/test_extract.py::test_fetch_follows_redirect_and_returns_html` | Fixture pages yield the expected markdown and metadata, and a disallowed path is refused. |
| T-004 | `CONN-WEBARCHIVER-WEB-SOURCE-R001.3` | `tests/test_served.py::test_one_read_only_tool_per_operation` | A served `tools/call` reaches the extractor and the capture path. |
| T-005 | `CONN-WEBARCHIVER-WEB-SOURCE-R001.4` | `tests/test_extract.py::test_refusals` | Each case returns its reason and no page body. |
| T-006 | `CONN-WEBARCHIVER-WEB-SOURCE-R001.5` | `tests/test_extract.py::test_result_provenance` | Each named field is present and matches the fixture response. |
| T-007 | `CONN-WEBARCHIVER-WEB-SOURCE-R001.6` | `tests/test_conformance.py::test_webarchiver_conforms_to_the_web_source_contract` | The kit reports no broken obligation, and the engine holds one Document with `backend=webarchiver`. |
| T-008 | `CONN-WEBARCHIVER-WEB-SOURCE-R001.7` | `tests/test_crawl.py::test_bounded_crawl` | A fixture site yields the expected URLs in order, the disallowed path is reported and never fetched, and out-of-range bounds refuse with `policy_refused`. |
| T-009 | `CONN-WEBARCHIVER-WEB-SOURCE-R001.8` | `tests/test_kg_ingest.py::test_manifest_maps_document_and_chunk` (planned) | The served manifest maps both record types with their text, title, source and backend fields. |
| T-010 | `CONN-WEBARCHIVER-WEB-SOURCE-R001.10` | `tests/test_conformance.py::test_webarchiver_conforms_to_the_web_source_contract` | The kit reports no broken obligation. |
| T-011 | `CONN-WEBARCHIVER-WEB-SOURCE-R001.11` | `tests/test_fleet_name.py::test_connector_name_is_the_fleet_name` (planned) | The served content, the manifest and the ingest binding all name `webarchiver-mcp`. |
| T-012 | `CONN-WEBARCHIVER-WEB-SOURCE-R002` | `tests/test_extract.py::test_json_entity_document_passes_through` (planned) | Test: `tests/test_extract.py::test_json_entity_document_passes_through` fetches a fixture entity document and asserts the body, media type and digest. |
| T-013 | `CONN-WEBARCHIVER-WEB-SOURCE-R003` | covered by the child rows | See each child. |
| T-014 | `CONN-WEBARCHIVER-WEB-SOURCE-R003.1` | `tests/test_content_pack.py::test_every_class_rolls_up_to_medulla_core` | Every class reaches a core class, and the pack's tools, skills and prompts equal the served ones. |
| T-015 | `CONN-WEBARCHIVER-WEB-SOURCE-R003.2` | `tests/test_content_pack.py::test_access_contracts_route_every_class_to_a_served_tool` | The SDK parser accepts every contract, and the contracts cover every served tool and result class. |
| T-016 | `CONN-WEBARCHIVER-WEB-SOURCE-R003.3` | `tests/test_content_pack.py::test_prompts_and_skills_are_served_as_agent_definitions` | Both prompts and both skills are served, each prompt names its goal, tools, skills, data, guardrails and output, and the stubs are gone. |
| T-017 | `CONN-WEBARCHIVER-WEB-SOURCE-R008` | `tests/test_agent_rows.py` | The prompt `webarchiver_market_researcher` has exactly one row and the row names only tools the prompt holds. |
| T-018 | `CONN-WEBARCHIVER-WEB-SOURCE-R009` | `tests/test_agent_rows.py` | The prompt `webarchiver_operator` has exactly one row and the row names only tools the prompt holds. |
| T-019 | `CONN-WEBARCHIVER-WEB-SOURCE-R010` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Adoption of scion-sdk 0.10.0 (`CONN-WEBARCHIVER-WEB-SOURCE-R004`)

| Requirement | Test | Observation |
|---|---|---|
| `CONN-WEBARCHIVER-WEB-SOURCE-R004` | `tests/test_scion_sdk_0_10_imports.py::test_every_scion_sdk_import_resolves_on_the_pinned_release` | Every `scion_sdk` import resolves on the pinned release; a removed path fails the test. |

## Pack extends only the core ontology (`CONN-WEBARCHIVER-WEB-SOURCE-R005`)

| Requirement | Test | Observation |
|---|---|---|
| `CONN-WEBARCHIVER-WEB-SOURCE-R005` | `tests/test_pack_extends_core.py::test_pack_declares_no_core_term` | No core term is redeclared, no retired IRI base remains, and features link to members by URI. |

## Row test entries

- `CONN-WEBARCHIVER-WEB-SOURCE-R006`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.
- `CONN-WEBARCHIVER-WEB-SOURCE-R007`: `tests/test_link_emission.py::test_a_capture_carries_the_normalized_citation_key`, `tests/test_link_emission.py::test_an_unusable_url_refuses_one_edge_not_the_run`, `tests/test_link_emission.py::test_every_capture_class_is_an_anchor_of_the_contract`, `tests/test_link_emission.py::test_the_submission_builds_an_engine_request` (the emitted record carries the edge with the contract and role, the key normalizes through the contract, and a record with an unusable key yields a counted per-edge refusal that does not fail the run), `tests/test_served_declaration.py::test_the_served_declaration_carries_the_declared_edges`

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-WEBARCHIVER-WEB-SOURCE-R006` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-WEBARCHIVER-WEB-SOURCE-R006` (the bound test fails when the installed scion-sdk leaves a declared range) |
| `CONN-WEBARCHIVER-WEB-SOURCE-R007` | `CONN-WEBARCHIVER-WEB-SOURCE-R007` (a value that is no usable key refuses that one edge with LINK_KEY_INVALID; the run completes) | n/a: the key function ships in the pinned scion-sdk | n/a: the key is a pure function of the record's field | `CONN-WEBARCHIVER-WEB-SOURCE-R007` (a refused key leaves the record and its other edges in the batch) | `CONN-WEBARCHIVER-WEB-SOURCE-R007` (the key node id is a function of the contract and the normalized key, so a replay mints the same node) | n/a: the key is computed in process, no I/O | n/a: the edge reads a field of the record the read already returned | `CONN-WEBARCHIVER-WEB-SOURCE-R007` (the floor moves to scion-sdk 0.17, which carries the contract) |
| `CONN-WEBARCHIVER-WEB-SOURCE-R008` | n/a: the prompt takes no input | n/a: the prompt imports nothing | n/a: the prompt file is read only | n/a: the prompt is served whole or not at all | n/a: serving the prompt twice returns the same text | n/a: the prompt has no limit | n/a: the prompt grants no access beyond its tools | n/a: the prompt file is replaced with the package |
| `CONN-WEBARCHIVER-WEB-SOURCE-R009` | n/a: the prompt takes no input | n/a: the prompt imports nothing | n/a: the prompt file is read only | n/a: the prompt is served whole or not at all | n/a: serving the prompt twice returns the same text | n/a: the prompt has no limit | n/a: the prompt grants no access beyond its tools | n/a: the prompt file is replaced with the package |
| `CONN-WEBARCHIVER-WEB-SOURCE-R010` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
