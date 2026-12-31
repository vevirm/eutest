# Source registry and investigation

Validated on 2026-12-31 from this build environment. Validation means real HTTP response and expected machine-readable structure; it does not guarantee the same service behavior on GitHub-hosted runners tomorrow.

## Official sources actually tested

| Collector | What it covers | Observed capability |
|---|---|---|
| Commission Press Corner | Decisions, packages, statements, proposals | RSS yielded 10 items; public print PDF returned 5/6 tested documents |
| Parliament press releases | Plenary decisions, negotiations | RSS yielded 20; linked HTML often returned 403 |
| Council press releases | Council decisions, sanctions, agreements | RSS yielded 20; linked HTML often returned 403 |
| ECB press | Monetary policy, finance, speeches | RSS yielded 15; direct PDF/body where available |
| Europol | Serious crime, cybercrime, security | RSS yielded 10, with no supplied publication date |
| ERC | Research announcements | RSS parsed but current feed stale; no records within 14 days |
| EEA | Climate, resources, economic/industry sustainability | RSS yielded 25 |
| EDPS | AI regulation, data protection | RSS yielded 10 |
| EU-OSHA | Working conditions | RSS parsed; no in-window entries in test |
| Eurostat catalogue updates | Dataset revisions, not news or numerical analysis | XML success; zero items on test date |
| DG Energy | Energy, power, hydrogen, infrastructure | Official news page linked RSS; 30 items parsed |
| DG GROW | Industry, Single Market, standards, industrial competitiveness | Official news page linked RSS; 30 items parsed |
| DG Environment | Circular economy, materials, climate/environment | Official news page linked RSS; 30 items parsed |
| DG FISMA | Finance, sanctions, capital markets, regulation | Official news page linked RSS; 30 items parsed |
| JRC newsroom | Science for policy and research news | Official news page linked RSS; 100 items parsed |

Exact URLs and audited item hostname allowlists are in config/feeds.json. No generic web-search inference is performed by the scanner. Direct page reads are constrained to the publisher's article/main region; no navigation link crawling. Commission PDF fallback derives the precise publisher-provided print endpoint from the actual feed item's release identifier; verifies PDF magic bytes and extracts text. A PDF may not exist for every item.

## Cellar: operational discovery and actual content

Documentation:
- https://op.europa.eu/en/web/cellar/cellar-data
- https://op.europa.eu/en/web/cellar/cellar-data/metadata/knowledge-graph
- https://op.europa.eu/en/web/cellar/the-official-journal-act-by-act
- https://op.europa.eu/en/web/cellar/cellar-data/rss-and-atom-feeds
- https://op.europa.eu/documents/d/cellar/cellar_ml_dataset_guide

Use https://publications.europa.eu/webapi/rdf/sparql; issue read-only date-bounded queries with explicit English expressions, stable ordering, and pagination. Separate the Official Journal publication date from preparatory-document date. Resolve work → English expression → manifestation → item. Retrieve a returned item URI over HTTPS on the Publications Office host; prefer XHTML, then PDF, never guess a UUID or file path.

Two distinct production queries:
1. Official Journal acts via `cdm:official-journal-act_date_publication`.
2. Preparatory texts of type `cdm:act_preparatory` via `cdm:work_date_document`.

Both require `cdm:expression_title` and `cdm:expression_uses_language` = ENG. The code checks dates and work URI shape again locally. The date-based query is intentionally not limited by topical keywords. The full body is scanned even if the title has no recognized policy phrase.

The generic `work_date_document` query returned future consolidated-document dates in an exploratory test; it is not used as a broad publication-date proxy. The generic `publication_general` experiment yielded zero records and is not enabled. The ingestion notification endpoint yielded valid RSS including 1,000 work notifications, but requires additional notification-ID resolution and pagination; it is documented as a next extension, not claimed as live coverage.

## Research

OpenAlex API documentation: https://help.openalex.org/api/ and https://help.openalex.org/api/paging/ . Search is restricted to fixed journal identifiers looked up by ISSN. Source registry includes JCMS, Journal of European Public Policy, European Security, Journal of European Integration, West European Politics, Research Policy, Energy Policy, European Economic Review, Journal of the European Economic Association, Defence and Peace Economics, International Affairs and other verified venues. The exact IDs and queries are in config.

Venue-first scan covers the EU-oriented journals without requiring a predetermined search phrase. Security/industry and money/research queries combine a journal allowlist with named European policy phrases. A returned title/abstract must contain explicit European wording. Source scope is always OpenAlex metadata, not full-text reading. Research findings are attributed to authors and do not become official claims.

## Search vocabulary: examples grounded in real material

| Observed wording or programme | Topic / why it matters |
|---|---|
| European defence industry; common procurement; EDIRPA | Commission evaluation, CELEX 52026DC0694 |
| State aid; rescuing and restructuring non-financial undertakings | Official Journal work 78cee672-04ba-11f2-ac06-01aa75ed71a1 |
| Harmonised standards; machinery; internal market | OJ, 31 Dec 2026 |
| National and Regional Partnership Fund | Parliamentary report, 18 Dec 2026 |
| Visa suspension mechanism | Commission report, CELEX 52026DC0714 |
| Innovation Fund | Commission implementation report, 16 Dec 2026 |
| Legislative priorities | Joint declaration, OJ, 29 Dec 2026 |
| Digital euro; deposit facility; financial stability | ECB official publication vocabulary |
| Critical raw materials; circular economy; green transition | EEA publication vocabulary |
| Hydrogen delegated regulations; harmonised standards | Verified DG Energy / DG GROW source feeds |
| Horizon Europe; European Research Area; research and innovation | Commission research policy and programme terminology |
| European defence; industrial policy; strategic autonomy | Verified OpenAlex search syntax with journal filter |

The 219 local phrases are a starting vocabulary, not a proven exhaustive topic model. Real sensitivity/precision evaluation should continuously sample missed documents and unrelated hits; add terms based on published texts and archive the vocabulary change. One source mention is not a forecast or conclusion.

## Pending extension — do not pretend these are already covered

- CORDIS projects/results: official services support RSS, linked data and bulk downloads (https://cordis.europa.eu/about/services/en). Need verified production feed/API query and structured project/date/funding semantics.
- TED public procurement: official unauthenticated search API exists, POST /v3/notices/search (https://docs.ted.europa.eu/api/latest/search.html). Needs real CPV/contracting-authority/query tests and separate treatment for notices vs awards.
- European Parliament Open Data API (https://data.europarl.europa.eu/en/developer-corner/opendata-api): endpoint tests returned 503. Re-test on GitHub runner.
- JRC Publications Repository (https://publications.jrc.ec.europa.eu/repository/help): candidate RSS returned temporary-unavailability HTML, not valid RSS. JRC newsroom feed works separately.
- Commission DG Research & Innovation RSS link returned 403; not enabled.
- National ministries, UK/Norway, court opinions, think-tank reports, central-bank data series, Eurostat numerical releases and EU procurement records need their own vetted adapters.
- An unrestricted web crawl, anonymous circumvention proxies, protected/paywalled PDFs, or broad generic news aggregator are not substitutes.
