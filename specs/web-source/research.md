# CONN-WEBARCHIVER-WEB-SOURCE — Research

## Grounding

- Fetch: `webarchiver/api/web_source.py:56` applies robots, rate, size and type policy.
- Crawl: `webarchiver/api/crawl.py:135` (`crawl_site`) bounds pages and depth.
- Address harvesting raises the penalties of the commercial email rules, 15 USC 7704(b), so `CONN-WEBARCHIVER-WEB-SOURCE-R020.2` reads one named organization at a time (read 2026-12-21).

## Assumptions

- A-1: A weekly advertisement often is an image. Status: decided D-2. Decision: such a page returns no offers; the owner hands in a file with text or uses a provider with an interface.

## Gap sweep

- crud: n/a: the connector stores no record
- consumers: `CONN-WEBARCHIVER-WEB-SOURCE-R020.3`
- config: n/a: no new setting
- docs: n/a: the tool descriptions and the README table document the tools
- observability: n/a: the SDK records each call without its values
- security-privacy: `CONN-WEBARCHIVER-WEB-SOURCE-R020.2`
- performance: `CONN-WEBARCHIVER-WEB-SOURCE-R020.2`
- deploy: n/a: a connector release carries it
- non-goals: n/a: the connector logs in to no store and sends no message

## Contradictions

- same-repo: none found
- cross-repo-index: none found
- constitution: none found
- ecosystem-boundaries: none found

## Decisions

- D-1: One organization per call, no pattern guess and no bulk list keep the contact read out of address harvesting.
- D-2: Offers come from structured data only.
- D-3: Design of `CONN-WEBARCHIVER-WEB-SOURCE-R020`: two pure readers over the existing fetch, no state.

## Alternatives

- A page reader for each store. Rejected: it breaks with each layout and often breaks the terms of the store.

## Review

- Author: spec group home
- Reviewer: pending
