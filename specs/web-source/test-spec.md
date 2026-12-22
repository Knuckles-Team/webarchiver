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

- `CONN-WEBARCHIVER-WEB-SOURCE-R006`: `tests/test_scion_0_17.py::test_the_scion_sdk_0_17_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved 0.17.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-WEBARCHIVER-WEB-SOURCE-R007`: `tests/test_link_emission.py::test_a_capture_carries_the_normalized_citation_key`, `tests/test_link_emission.py::test_an_unusable_url_refuses_one_edge_not_the_run`, `tests/test_link_emission.py::test_every_capture_class_is_an_anchor_of_the_contract`, `tests/test_link_emission.py::test_the_submission_builds_an_engine_request` (the emitted record carries the edge with the contract and role, the key normalizes through the contract, and a record with an unusable key yields a counted per-edge refusal that does not fail the run), `tests/test_served_declaration.py::test_the_served_declaration_carries_the_declared_edges`
- `CONN-WEBARCHIVER-WEB-SOURCE-R011`: `tests/test_sdk_extras.py::test_no_declared_package_is_one_the_sdk_carries` compares every declared package with the packages of the installed scion-sdk; `tests/test_sdk_extras.py::test_the_install_requests_the_extras_the_code_imports` asserts that the requested extras carry each shared package the code imports.
- `CONN-WEBARCHIVER-WEB-SOURCE-R020.1`: `tests/test_page_offers.py::test_structured_offers_only_and_no_guess` (planned, L1). Expected: Each offer returns with price, currency, source and read time, or the list is empty with a reason. A file of HTML gives the same offers as the page. A file of 3 MiB, an image, both arguments and no argument each refuse. Refusals asserted: ROBOTS_DISALLOWED, POLICY_REFUSED, SIZE_EXCEEDED, UNSUPPORTED_TYPE, INVALID_INPUT.
- `CONN-WEBARCHIVER-WEB-SOURCE-R020.2`: `tests/test_site_contacts.py::test_only_shown_contacts_return_and_a_refusal_statement_is_kept` (planned, L1). Expected: Only shown contacts return, each with its page and kind. A site that forbids contact gives an empty list with the quoted sentence and its page. A change to `www.` or https keeps the host, another end host refuses, and a later foreign page counts in `pages_skipped`. The served tool holds the mark `contact`. Refusals asserted: ROBOTS_DISALLOWED, POLICY_REFUSED, SITE_NOT_SINGLE_HOST.
- `CONN-WEBARCHIVER-WEB-SOURCE-R020.3`: `tests/test_site_contacts.py::test_the_researcher_prompt_covers_both_tools` (planned, L1). Expected: The prompt lists both tools and holds the contact rule. Refusals asserted: none.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-WEBARCHIVER-WEB-SOURCE-R006` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-WEBARCHIVER-WEB-SOURCE-R006` (the bound test fails when a pin leaves the 0.17 line or the lock resolves another line) |
| `CONN-WEBARCHIVER-WEB-SOURCE-R007` | `CONN-WEBARCHIVER-WEB-SOURCE-R007` (a value that is no usable key refuses that one edge with LINK_KEY_INVALID; the run completes) | n/a: the key function ships in the pinned scion-sdk | n/a: the key is a pure function of the record's field | `CONN-WEBARCHIVER-WEB-SOURCE-R007` (a refused key leaves the record and its other edges in the batch) | `CONN-WEBARCHIVER-WEB-SOURCE-R007` (the key node id is a function of the contract and the normalized key, so a replay mints the same node) | n/a: the key is computed in process, no I/O | n/a: the edge reads a field of the record the read already returned | `CONN-WEBARCHIVER-WEB-SOURCE-R007` (the floor moves to scion-sdk 0.17, which carries the contract) |
| `CONN-WEBARCHIVER-WEB-SOURCE-R011` | n/a: the row reads a manifest, it takes no input | `CONN-WEBARCHIVER-WEB-SOURCE-R011` (a requested extra set that does not carry an imported package fails the test) | n/a: resolution is single-threaded at build time | n/a: the lock resolves whole or not at all | n/a: reading the manifest is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-WEBARCHIVER-WEB-SOURCE-R011` (the next scion-sdk release moves the shared versions with no edit here) |
| `CONN-WEBARCHIVER-WEB-SOURCE-R020.1` | A bad argument refuses before any upstream call (`CONN-WEBARCHIVER-WEB-SOURCE-R020.1`) | An unreachable upstream answers a typed refusal and no partial success (`CONN-WEBARCHIVER-WEB-SOURCE-R020.1`) | n/a: the call reads and holds no shared state | A failed page is named in the result with the pages already read (`CONN-WEBARCHIVER-WEB-SOURCE-R020.1`) | A repeated read is safe and changes nothing (`CONN-WEBARCHIVER-WEB-SOURCE-R020.1`) | The call timeout and the page cap bound the read (`CONN-WEBARCHIVER-WEB-SOURCE-R020.1`) | The upstream permission of the service account decides, and a denial is typed (`CONN-WEBARCHIVER-WEB-SOURCE-R020.1`) | A new upstream field is ignored until the contract names it (`CONN-WEBARCHIVER-WEB-SOURCE-R020.1`) |
| `CONN-WEBARCHIVER-WEB-SOURCE-R020.2` | A bad argument refuses before any upstream call (`CONN-WEBARCHIVER-WEB-SOURCE-R020.2`) | An unreachable upstream answers a typed refusal and no partial success (`CONN-WEBARCHIVER-WEB-SOURCE-R020.2`) | n/a: the call reads and holds no shared state | A failed page is named in the result with the pages already read (`CONN-WEBARCHIVER-WEB-SOURCE-R020.2`) | A repeated read is safe and changes nothing (`CONN-WEBARCHIVER-WEB-SOURCE-R020.2`) | The call timeout and the page cap bound the read (`CONN-WEBARCHIVER-WEB-SOURCE-R020.2`) | The upstream permission of the service account decides, and a denial is typed (`CONN-WEBARCHIVER-WEB-SOURCE-R020.2`) | A new upstream field is ignored until the contract names it (`CONN-WEBARCHIVER-WEB-SOURCE-R020.2`) |
| `CONN-WEBARCHIVER-WEB-SOURCE-R020.3` | The content check fails the build and names the file (`CONN-WEBARCHIVER-WEB-SOURCE-R020.3`) | A missing named tool or skill fails the build (`CONN-WEBARCHIVER-WEB-SOURCE-R020.3`) | n/a: packaged files are read-only at run time | n/a: the package builds whole or not at all | Two generations give the same bytes (`CONN-WEBARCHIVER-WEB-SOURCE-R020.3`) | n/a: the content is a fixed set of packaged files | n/a: packaged content is public and holds no credential | A new release replaces the content by digest and the last good release keeps serving on a refusal (`CONN-WEBARCHIVER-WEB-SOURCE-R020.3`) |
