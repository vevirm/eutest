# Source register and validation status

Documentation review date: **2026-12-30**. “Inspected” below describes documentation or pages inspected during development; it does not mean the scheduled collector has successfully retrieved that endpoint live.

## Provenance rating rubric

The ratings concern **source provenance**, not political agreement and not a guarantee that an underlying claim is true:

- **5/5: primary official:** the institution publishes the material or operates the official repository/metadata service itself.
- **4/5: established aggregator:** useful discovery metadata, but original publication, context, and access routes require separate checks.

A high provenance rating does not compensate for an unverified endpoint, an exact-match false positive, or an ambiguous number.

## Configured feed candidates

The machine-readable register is [`config/sources.json`](../config/sources.json). Only `rss` and `atom` sources can currently be enabled as feed collectors in the main pipeline. Their allowlisted official item URLs also supply the separate bounded HTML/XHTML and direct-feed PDF document phase. Feed endpoint validation and official-document validation are separate checks; a working feed does not prove that its item pages or PDFs were read. PDFs linked only from HTML articles are not discovered.

| ID | Publisher | Provenance | Default | Development inspection and remaining validation |
| --- | --- | --- | --- | --- |
| `commission_presscorner` | European Commission | 5/5 | Enabled | Official PressCorner API RSS endpoint identified; direct feed reading was unreadable in the build environment. Validate response, XML, dates, and item links live. |
| `parliament_press` | European Parliament | 5/5 | Enabled | Official RSS documentation inspected; automated reading hit JavaScript verification. Do not bypass it; validate from GitHub Actions or leave disabled. |
| `council_press` | Council of the European Union | 5/5 | Enabled | Official RSS endpoint and a full official item page inspected. The live feed itself still requires validation. |
| `ecb_press` | European Central Bank | 5/5 | Enabled | Official RSS documentation and a full monetary-policy page inspected; direct feed reading was unreadable in the build environment. The GREEN baseline skipped two direct-feed ECB PDFs. This PDF update supports explicit `application/pdf` responses, but real-parser and live ECB extraction remain Actions-pending. |
| `europol_news` | Europol | 5/5 | Enabled | Official endpoint candidate; direct feed reading was unreadable. Confirm that the response is the intended news feed. |
| `erc_news` | European Research Council | 5/5 | Enabled, validation pending | Official ERC RSS endpoint identified; the build reader could not parse the XML. Validate the response, dates, and item links in GitHub Actions. |
| `eea_press` | European Environment Agency | 5/5 | Enabled, validation pending | Official EEA RSS index and XML endpoint identified; the build reader could not parse the XML. Live validation is required. |
| `edps_news` | European Data Protection Supervisor | 5/5 | Enabled, validation pending | Official EDPS news-feed endpoint identified; the build reader could not parse the XML. Live validation is required. |
| `eu_osha_news` | European Agency for Safety and Health at Work | 5/5 | Enabled, validation pending | Official EU-OSHA RSS index and latest-news XML endpoint identified; the build reader could not parse the XML. Live validation is required. |
| `enisa_news` | ENISA | 5/5 | **Disabled** | The documented endpoint returned 404 in GitHub Actions. No access-control bypass is included. |
| `enisa_press_releases` | ENISA | 5/5 | **Disabled** | The documented endpoint returned 404 in GitHub Actions. Validate separately from the news feed before any future enablement. |
| `eurostat_euro_indicators` | Eurostat | 5/5 | **Disabled** | Listing and full item pages inspected, but the exact Euro-indicators RSS endpoint is unverified. The configured `html_index` kind is not supported by the enabled-source validator; do not merely flip `enabled`. |
| `eurostat_statistics_update` | Eurostat | 5/5 | **Disabled** | Catalogue RSS opened, but it covers dataset updates rather than general policy news. It is intentionally off by default. |
| `cordis` | CORDIS | 5/5 | **Disabled** | CORDIS documents RSS/XML/CSV/JSON/SPARQL services; the exact current feed URL is unverified and `rss_unverified` is not an enabled kind. |

Direct-feed PDF validation targets from the GREEN baseline (their presence here is not live verification of this update):

- [ECB speech, 21 December 2026](https://www.ecb.europa.eu//press/key/date/2026/html/ecb.sp261221~52c73f342b.en.pdf)
- [ECB speech, 4 December 2026](https://www.ecb.europa.eu//press/key/date/2026/html/ecb.sp261204_1~02a5cfc894.en.pdf)

Exact configured endpoint links (their presence here is not live verification):

- [Commission PressCorner API RSS](https://ec.europa.eu/commission/presscorner/api/rss?language=EN)
- [European Parliament press RSS](https://www.europarl.europa.eu/rss/doc/press-releases/en.xml)
- [Council press RSS](https://www.consilium.europa.eu/en/rss/pressreleases.ashx)
- [ECB press RSS](https://www.ecb.europa.eu/rss/press.html)
- [Europol news RSS](https://www.europol.europa.eu/cms/api/rss/news)
- [ERC RSS](https://erc.europa.eu/rss.xml)
- [EEA press-release RSS](https://www.eea.europa.eu/en/newsroom/rss-feeds/eeas-press-releases-rss/rss.xml)
- [EDPS news feed](https://www.edps.europa.eu/feed/news_en)
- [EU-OSHA latest-news RSS](https://osha.europa.eu/en/rss-feeds/latest/news.xml)
- [ENISA news RSS](https://www.enisa.europa.eu/media/news-items/news-wires/RSS) and [ENISA press-release RSS](https://www.enisa.europa.eu/media/press-releases/press-releases/RSS)
- [Eurostat Euro-indicators](https://ec.europa.eu/eurostat/news/euro-indicators)
- [Eurostat statistics-update RSS](https://ec.europa.eu/eurostat/api/dissemination/catalogue/rss/en/statistics-update.rss)
- [CORDIS services](https://cordis.europa.eu/about/services)

## OpenAlex

**Provenance: 4/5 as an aggregator; enabled for candidate metadata, not publisher full text.**

OpenAlex supplies candidate works, titles, reconstructed abstract metadata, publication types, dates, open-access flags, locations, licenses, and advertised cached-content URLs. API search relevance and stemming never decide local inclusion. Every required phrase group and the European-context rule are checked again locally.

Official documentation inspected:

- [Authentication and rate limits](https://docs.openalex.org/how-to-use-the-api/rate-limits-and-authentication)
- [Search works, fields, phrases, and stemming](https://docs.openalex.org/api-entities/works/search-works)
- [API quick reference](https://docs.openalex.org/api-guide-for-llms)

The delivered project configuration uses a rolling 183-day date window and requests 100 candidates per page and at most 20 pages per leaf date slice (up to 2,000 per slice), with a 20 MB response cap. If a multi-day slice reports more than 2,000 candidates, the client recursively splits it into disjoint inclusive date ranges; a single day over capacity remains truncated. A whole query can therefore exceed 2,000 works without relying on deep page numbers. Each leaf slice's dates, reported/fetched counts, page count, and truncation flag are stored as `openalex_slices` in the run index. `require_oa` is `false`, so lawful OA and non-OA title/abstract metadata can be collected; this does not retrieve publisher full text. Abstract-only and cross-field matches remain in review. A single-day overflow can still truncate a query, and the 20-minute budget can leave work partial or deferred; both outcomes must remain visible. OpenAlex's five-operator project limit is deliberately stricter than an API hard maximum; broader Boolean searches can fall into a lower-rate tier according to the official documentation.

## EU Cellar and Publications Office

**Provenance: 5/5 for the official repository service; disabled in the main pipeline.**

Official documentation inspected:

- [Cellar publications and REST resources](https://op.europa.eu/en/web/cellar/cellar-data/publications)
- [Cellar RSS and Atom notifications](https://op.europa.eu/en/web/cellar/cellar-data/rss-and-atom-feeds)
- [Cellar knowledge graph and SPARQL](https://op.europa.eu/en/web/cellar/cellar-data/metadata/knowledge-graph)
- [Cellar metadata notices](https://op.europa.eu/en/web/cellar/cellar-data/metadata/metadata-notices)

The standalone adapter constructs documented REST resource, notification Atom, and read-only SPARQL requests. It preserves raw bytes and SHA-256 sidecars. It is not yet a reviewed Cellar-to-evidence mapper. Enabling `settings.cellar.enabled` without that mapper intentionally records a configuration execution error and keeps the main run red after preserving partial output.

Documentation examples may show HTTP URLs. This adapter deliberately constructs **HTTPS only** and never downgrades a request. Live HTTPS behavior, redirects, media types, notification pagination, and SPARQL results still require validation.

## Query-reference inspection notes

The exact references and per-reference validation notes are stored beside each rule in [`config/queries.json`](../config/queries.json).

- **Full official pages inspected during development:** the Council EU–Moldova release, Commission 2028–2034 budget page, ECB monetary-policy release, several Eurostat Euro-indicator releases, the Commission ERA Act page, and the Commission 2026 enlargement-package release.
- **Search result inspected but direct page unreadable:** several EUR-Lex legal-act pages and a digital-policy document. Their terminology is a starting hypothesis, not proof of live collector coverage.
- **PDF search result inspected but PDF not downloaded:** the Commission Clean Industrial Deal communication reference.
- **OpenAlex records used as fixtures:** `W7250360099` for exact ERA title evidence, `W7247612655` for research-careers/abstract-only foresight behavior, and `W7249387974` for the `FORESIGHT` project-acronym dataset false positive. Fixture replay is not a new live inspection.

## Source changes require evidence

When adding or enabling a source:

1. Record the official documentation URL and the exact endpoint.
2. Record what was actually inspected and the date; distinguish documentation, search results, full pages, and downloaded bytes.
3. Use HTTPS and exact host allowlists. Do not broaden hosts merely to make a redirect pass.
4. Confirm the response is the intended RSS/Atom feed and inspect rejected items and dates.
5. Run query precision tests and inspect the review queue.
6. Update the source's `validation` note. Never label an endpoint “verified” solely because it returned HTTP 200.

See [`ACCESS.md`](ACCESS.md) for publication-access routes and [`VALIDATION.md`](VALIDATION.md) for the first-live-run checklist.
