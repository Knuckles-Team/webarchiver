# source-citation-link: capture anchor

Provider: scion-sdk SCION-SOURCE-INGEST-R926.17
Consumer: webarchiver CONN-WEBARCHIVER-WEB-SOURCE-R007

## Wire shape

A capture record emits one `hasLinkKey` relationship to the shared key node `linkkey:source-citation-link:url:<sha256 of the canonical URL>`. The node carries `contract` = `source-citation-link` and `key`. The canonical URL has a lower-case scheme and host, no default port, no fragment, no tracking parameters and no trailing slash. The role is anchor.

## Refusal codes

- `LINK_KEY_INVALID`: the field the key is read from is no usable key for the contract. The connector refuses that one edge, counts it in the run report and still writes the record.
- `LINK_ROLE_CLASS_MISMATCH`: the declared role or record type is not one the contract lists for it. The declaration refuses at load, before any sync.

## Authoritative types

- `scion_sdk/links/entries.py` in scion-sdk: the `source-citation-link` contract entry, its classes and its derived property.
- `scion_sdk/links/keys.py` in scion-sdk: the key function the contract names.
- `scion_sdk/manifest/sources.py` in scion-sdk: `EdgeSpec`.

## Test vectors

- `tests/links/fixtures/source_citation.json` in scion-sdk: the recorded pair of the contract.
- `tests/test_link_emission.py` in this repository.
