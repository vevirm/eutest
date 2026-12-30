# EU Source Monitor: latest run

- **Run ID:** `20261230T121413Z`
- **Started:** 2026-12-30T12:14:13Z; **completed:** 2026-12-30T12:14:20Z.
- **Mode:** live.
- **New main findings:** 7; **new review records:** 60; **total stockpiled findings:** 7.

> **INCOMPLETE RUN.** Collection failed, was truncated, or exhausted its internal time budget. Treat this digest as partial, not as evidence that no relevant items existed.

> - feed:enisa_news:security: error, HTTP 404 for https://www.enisa.europa.eu/media/news-items/news-wires/RSS
> - feed:enisa_press_releases:security: error, HTTP 404 for https://www.enisa.europa.eu/media/press-releases/press-releases/RSS

> **14 deferred status(es): NOT SCANNED.** No successful check is claimed for them.

The main digest contains exact normalized source substrings only. It does not contain model-written summaries. Ambiguous matches and numbers are in [review.md](review.md); the full append-only reading view is [stockpile.md](stockpile.md). Complete normalized source fields and their hashes are preserved in [data/findings.jsonl](../data/findings.jsonl) for audit.

## Collector status

- **eurostat_euro_indicators:** `disabled`. Listing and full item pages inspected; exact Euro-indicators RSS endpoint remains unverified, so this live source is disabled
- **eurostat_statistics_update:** `disabled`. Catalogue RSS opened successfully, but it covers dataset updates rather than general policy news; disabled by default
- **cordis:** `disabled`. CORDIS documents RSS/XML/CSV/JSON/SPARQL services; exact current feed URL is not verified, so disabled
- **feed:commission_presscorner:security:** `ok`. Processed 6/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **openalex:security_nis2:** `ok`. OpenAlex reported 4 candidate(s); fetched 4 unique work(s) with max_pages=2. Processed 4/4 work(s); main candidates=0, new main=0, review=2 (numeric=0), new review=2, rejected=2.
- **feed:parliament_press:security:** `ok`. Processed 0/20 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **openalex:security_cyber_resilience:** `ok`. OpenAlex reported 16 candidate(s); fetched 16 unique work(s) with max_pages=2. Processed 16/16 work(s); main candidates=0, new main=0, review=1 (numeric=0), new review=1, rejected=15.
- **feed:council_press:security:** `ok`. Processed 0/20 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **openalex:security_defence:** `ok`. OpenAlex reported 1 candidate(s); fetched 1 unique work(s) with max_pages=2. Processed 1/1 work(s); main candidates=0, new main=0, review=0 (numeric=0), new review=0, rejected=1.
- **feed:ecb_press:security:** `ok`. Processed 0/15 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:enisa_news:security:** `error`. HTTP 404 for https://www.enisa.europa.eu/media/news-items/news-wires/RSS
- **feed:enisa_press_releases:security:** `error`. HTTP 404 for https://www.enisa.europa.eu/media/press-releases/press-releases/RSS
- **feed:commission_presscorner:money-and-budget:** `ok`. Processed 6/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **feed:parliament_press:money-and-budget:** `ok`. Processed 0/20 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:council_press:money-and-budget:** `ok`. Processed 0/20 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:money-and-budget:** `ok`. Processed 0/15 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:research:** `ok`. Processed 6/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **openalex:research_horizon:** `ok`. OpenAlex reported 29 candidate(s); fetched 29 unique work(s) with max_pages=2. Processed 29/29 work(s); main candidates=0, new main=0, review=25 (numeric=0), new review=25, rejected=4.
- **feed:parliament_press:research:** `ok`. Processed 0/20 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **openalex:research_era_and_open_science:** `ok`. OpenAlex reported 1 candidate(s); fetched 1 unique work(s) with max_pages=2. Processed 1/1 work(s); main candidates=0, new main=0, review=1 (numeric=0), new review=1, rejected=0.
- **feed:council_press:research:** `ok`. Processed 0/20 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **openalex:research_careers:** `ok`. OpenAlex reported 1 candidate(s); fetched 1 unique work(s) with max_pages=2. Processed 1/1 work(s); main candidates=0, new main=0, review=0 (numeric=0), new review=0, rejected=1.
- **feed:ecb_press:research:** `ok`. Processed 0/15 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:research_foresight:** `ok`. OpenAlex reported 29 candidate(s); fetched 29 unique work(s) with max_pages=2. Processed 29/29 work(s); main candidates=0, new main=0, review=3 (numeric=0), new review=3, rejected=26.
- **feed:commission_presscorner:research-and-foresight:** `ok`. Processed 6/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **feed:parliament_press:research-and-foresight:** `ok`. Processed 0/20 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:council_press:research-and-foresight:** `ok`. Processed 0/20 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:research-and-foresight:** `ok`. Processed 0/15 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:industry:** `ok`. Processed 6/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **openalex:industry_policy:** `ok`. OpenAlex reported 1 candidate(s); fetched 1 unique work(s) with max_pages=2. Processed 1/1 work(s); main candidates=0, new main=0, review=1 (numeric=0), new review=1, rejected=0.
- **feed:parliament_press:industry:** `ok`. Processed 0/20 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:council_press:industry:** `ok`. Processed 0/20 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:industry:** `ok`. Processed 0/15 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:digital_laws:** `ok`. OpenAlex reported 28 candidate(s); fetched 28 unique work(s) with max_pages=2. Processed 28/28 work(s); main candidates=3, new main=3, review=17 (numeric=0), new review=17, rejected=8.
- **feed:commission_presscorner:digital:** `ok`. Processed 6/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **feed:parliament_press:digital:** `ok`. Processed 0/20 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:council_press:digital:** `ok`. Processed 0/20 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:digital:** `ok`. Processed 0/15 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:energy-and-climate:** `ok`. Processed 6/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **openalex:energy_climate:** `ok`. OpenAlex reported 13 candidate(s); fetched 13 unique work(s) with max_pages=2. Processed 13/13 work(s); main candidates=4, new main=4, review=10 (numeric=5), new review=10, rejected=4.
- **feed:parliament_press:energy-and-climate:** `ok`. Processed 0/20 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:council_press:energy-and-climate:** `ok`. Processed 0/20 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:energy-and-climate:** `ok`. Processed 0/15 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:enlargement-and-external-action:** `ok`. Processed 6/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **feed:parliament_press:enlargement-and-external-action:** `ok`. Processed 0/20 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:council_press:enlargement-and-external-action:** `ok`. Processed 0/20 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:enlargement-and-external-action:** `ok`. Processed 0/15 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:enisa_news:money-and-budget:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/news-items/news-wires/RSS
- **feed:enisa_press_releases:money-and-budget:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/press-releases/press-releases/RSS
- **feed:enisa_news:research:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/news-items/news-wires/RSS
- **feed:enisa_press_releases:research:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/press-releases/press-releases/RSS
- **feed:enisa_news:research-and-foresight:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/news-items/news-wires/RSS
- **feed:enisa_press_releases:research-and-foresight:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/press-releases/press-releases/RSS
- **feed:enisa_news:industry:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/news-items/news-wires/RSS
- **feed:enisa_press_releases:industry:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/press-releases/press-releases/RSS
- **feed:enisa_news:digital:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/news-items/news-wires/RSS
- **feed:enisa_press_releases:digital:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/press-releases/press-releases/RSS
- **feed:enisa_news:energy-and-climate:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/news-items/news-wires/RSS
- **feed:enisa_press_releases:energy-and-climate:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/press-releases/press-releases/RSS
- **feed:enisa_news:enlargement-and-external-action:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/news-items/news-wires/RSS
- **feed:enisa_press_releases:enlargement-and-external-action:** `deferred`. NOT SCANNED: feed fetch failed earlier in this run: HTTP 404 for https://www.enisa.europa.eu/media/press-releases/press-releases/RSS
- **cellar:** `disabled`. Documented REST/SPARQL/notification adapter included; disabled pending live endpoint validation and a reviewed Cellar-to-evidence mapper

## Rotation and time budget

- **Internal collection budget:** 20 minutes; **budget exhausted:** False; **elapsed:** 6.804 seconds.
- **Sources attempted:** commission_presscorner, parliament_press, council_press, ecb_press, europol_news, enisa_news, enisa_press_releases.
- **Sources NOT SCANNED:** none.
- **Topics attempted:** Security, Money and budget, Research, Research and foresight, Industry, Digital, Energy and climate, Enlargement and external action.
- **Topics NOT SCANNED:** none.
- **Feed queries NOT SCANNED:** none.
- **OpenAlex queries NOT SCANNED:** none.
- **Next source cursor:** `parliament_press`; **next topic cursor:** `Money and budget`.
- There is no fixed source-count or topic-count cap. Fast runs attempt everything; slow runs save partial output and resume from the first unattempted item. **Deferred always means NOT SCANNED.**

## New main findings

### [Steel Exports in the Carbon Border Adjustment Mechanism Transitional Period: A Structural Gravity Analysis](<https://doi.org/10.55065/intraders.2051680>)

- **OpenAlex:** [https://openalex.org/W7255083114](<https://openalex.org/W7255083114>)
- **DOI:** [https://doi.org/10.55065/intraders.2051680](<https://doi.org/10.55065/intraders.2051680>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** InTraders International Trade Academic Journal; **source ID:** `openalex`.
- **Published:** 2026-12-30; **retrieved:** 2026-12-30T12:14:13Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Steel Exports in the Carbon Border Adjustment Mechanism Transitional Period: A Structural Gravity Analysis

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `1e4f5f59adcd256ef2137615c90617fb1b47941e80e786d4e0d37f9625f5f903`; field SHA-256: `1e4f5f59adcd256ef2137615c90617fb1b47941e80e786d4e0d37f9625f5f903`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This study explores whether, during the observed years of the transitional period of the EU Carbon Border Adjustment Mechanism (CBAM), the EU-bound steel exports of covered exporters other than Türkiye changed relative to a joint benchmark of exempt exporters, non-EU destinations and an uncovered sector.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `748e21dfedebec4ce9d501613d12c83a89534793debb4e6492b798beb8e08601`; field SHA-256: `9519941da1b58f0120456c92b8171964ab57334805e991717347dd00237a2ea4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The evidence for Türkiye is descriptive, and the design cannot attribute its relative position to the transitional period, because its divergence from other covered exporters predates CBAM and is sensitive to the choice of comparison market.

Matched phrase(s): CBAM. Quote SHA-256: `a74add223e6611e74002d5c5a104908dd2b52a458ccf9647bf62519f8ecff870`; field SHA-256: `9519941da1b58f0120456c92b8171964ab57334805e991717347dd00237a2ea4`.

**Access routes:**

- [Open-access landing page](<https://doi.org/10.55065/intraders.2051680>); license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded.

### [Generative artificial intelligence (AI) in SME marketing under the EU AI Act: multi-agent solutions and empirical tests](<https://doi.org/10.9770/k9536725473>)

- **OpenAlex:** [https://openalex.org/W7252747251](<https://openalex.org/W7252747251>)
- **DOI:** [https://doi.org/10.9770/k9536725473](<https://doi.org/10.9770/k9536725473>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Entrepreneurship and Sustainability Issues; **source ID:** `openalex`.
- **Published:** 2026-12-30; **retrieved:** 2026-12-30T12:14:13Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Generative artificial intelligence (AI) in SME marketing under the EU AI Act: multi-agent solutions and empirical tests

Matched phrase(s): AI Act. Quote SHA-256: `06f304e0f7f57ad3803227fe3498b95590f9e1522b837d05c9966b1ce838f760`; field SHA-256: `06f304e0f7f57ad3803227fe3498b95590f9e1522b837d05c9966b1ce838f760`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Small and medium-sized enterprises (SMEs) face a critical socio-technical challenge: the integration of generative artificial intelligence into marketing while ensuring strict compliance with regulatory frameworks such as the EU AI Act.

Matched phrase(s): AI Act. Quote SHA-256: `83453081a60ea53af1c162c4e3565c9847a2183e59f2e6446c437fd8765a1236`; field SHA-256: `0e5746a3d497d2328130d84a25fb40948e96747c05dcf3a0314593686abfc823`.

**Access routes:**

- [Open-access landing page](<https://doi.org/10.9770/k9536725473>); license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded.
- [Open-access PDF](<https://jssidoi.org/jesi/article/download/1505>); license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded.
- [Open-access landing page](<https://zenodo.org/records/25707385>); license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252747251.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252747251.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [An Agent-Native Compliance Database: Verifiable Records, Erasure and Oversight for AI Agents under the EU AI Act, DORA and GDPR](<https://doi.org/10.5281/zenodo.25772017>)

- **OpenAlex:** [https://openalex.org/W7255054146](<https://openalex.org/W7255054146>)
- **DOI:** [https://doi.org/10.5281/zenodo.25772017](<https://doi.org/10.5281/zenodo.25772017>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Published:** 2026-12-30; **retrieved:** 2026-12-30T12:14:13Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> An Agent-Native Compliance Database: Verifiable Records, Erasure and Oversight for AI Agents under the EU AI Act, DORA and GDPR

Matched phrase(s): AI Act. Quote SHA-256: `da9d1ab5b62e22a94092e6e59e8b7cf02a2fc653be248fec7575e4b8789ad82f`; field SHA-256: `da9d1ab5b62e22a94092e6e59e8b7cf02a2fc653be248fec7575e4b8789ad82f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Organisations that run AI agents in regulated work must keep automatic records of what the agents did (EU AI Act Art.

Matched phrase(s): AI Act. Quote SHA-256: `9e066764626529ecb3855f1ca4bf7b7f22c63ba9ef4cfd72e6a0e018cef1d2b4`; field SHA-256: `5739ab253e0034fce98c5b2d5c3067bab09e7e566ae9fc7c35b9770617d81518`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> 17), keep people in control of the agents (AI Act Art.

Matched phrase(s): AI Act. Quote SHA-256: `f95153e4bf9debbaf2946ba010755b20d9416e0561a6f26654936e3997bbb913`; field SHA-256: `5739ab253e0034fce98c5b2d5c3067bab09e7e566ae9fc7c35b9770617d81518`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> 14), and report incidents on fixed clocks (AI Act Art.

Matched phrase(s): AI Act. Quote SHA-256: `aff3610f088d02c40436a5748b403a7bcb03cfbed40e4beb3b4ed13964c82625`; field SHA-256: `5739ab253e0034fce98c5b2d5c3067bab09e7e566ae9fc7c35b9770617d81518`.

**Access routes:**

- [Open-access landing page](<https://doi.org/10.5281/zenodo.25772017>); license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded.
- [Open-access landing page](<https://doi.org/10.5281/zenodo.25772018>); license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded.

### [Absolute and relative exposure to the EU CBAM under default values: Product-level evidence from Morocco](<https://doi.org/10.23882/emss26417>)

- **OpenAlex:** [https://openalex.org/W7247743291](<https://openalex.org/W7247743291>)
- **DOI:** [https://doi.org/10.23882/emss26417](<https://doi.org/10.23882/emss26417>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** RMd Economics Management & Social Sciences; **source ID:** `openalex`.
- **Published:** 2026-12-30; **retrieved:** 2026-12-30T12:14:13Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Absolute and relative exposure to the EU CBAM under default values: Product-level evidence from Morocco

Matched phrase(s): CBAM. Quote SHA-256: `d027efc4d962cf7c66d0c1643f9a2ed38d755579e901010af3bd891fb4263b30`; field SHA-256: `d027efc4d962cf7c66d0c1643f9a2ed38d755579e901010af3bd891fb4263b30`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU Carbon Border Adjustment Mechanism (CBAM) applies, from 2026, default emission values that differ by country of origin.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `84d759165b076a99db524760a5bafffa2d459dfd0a40bbaaf03be64f5e580efb`; field SHA-256: `049cd3e7aa6379d8d56a2e42056048476e2c3d152f00a931f74e1d18102d8878`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> On 2025 volumes and at the 2026 certificate price, CBAM payments due on Moroccan goods declared with default values would be EUR 49 million in 2026 and EUR 103 million in 2034, or 4.8–10.1% of their value, 70–75% of it on fertilisers; electricity would add EUR 14–25 million a year.

Matched phrase(s): CBAM. Quote SHA-256: `7c52e66d4a4f32e87b3649a476a1b521cbf3895c985ad693c3a458d45a8892f3`; field SHA-256: `049cd3e7aa6379d8d56a2e42056048476e2c3d152f00a931f74e1d18102d8878`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Because the free-allocation adjustment is common to suppliers on the same route, the gaps between them do not depend on the CBAM factor and apply from 2026.

Matched phrase(s): CBAM. Quote SHA-256: `4e1913fbc48ba6bab9c9e6411d6a4ddd2869e1d4aba2f7377e49ed3c68591c8d`; field SHA-256: `049cd3e7aa6379d8d56a2e42056048476e2c3d152f00a931f74e1d18102d8878`.

**Access routes:**

- [Open-access landing page](<https://doi.org/10.23882/emss26417>); license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded.
- [Open-access PDF](<https://ojs.nmdjournals.org/index.php/emss/article/download/417/292>); license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7247743291.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7247743291.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Carbon Border Adjustment Mechanism and Export Competitiveness of India: A Secondary Data Review of Carbon-Intensive Industries](<https://doi.org/10.55041/ijcope.v2i12.075>)

- **OpenAlex:** [https://openalex.org/W7255098096](<https://openalex.org/W7255098096>)
- **DOI:** [https://doi.org/10.55041/ijcope.v2i12.075](<https://doi.org/10.55041/ijcope.v2i12.075>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Journal of Creative and Open Research in Engineering and Management; **source ID:** `openalex`.
- **Published:** 2026-12-29; **retrieved:** 2026-12-30T12:14:13Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Carbon Border Adjustment Mechanism and Export Competitiveness of India: A Secondary Data Review of Carbon-Intensive Industries

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `d4c847c207eaf69561a5c28352f58c1a8db136fc88b82030ac9c50985604c993`; field SHA-256: `d4c847c207eaf69561a5c28352f58c1a8db136fc88b82030ac9c50985604c993`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union’s Carbon Border Adjustment Mechanism (CBAM) accounts for the embedded emissions of some imports in the European Union’s carbon-pricing system.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `23bd57b830e06e309e5df691ab0a55b8f9abff85db5ae8f1e83e5d224fa7c3cc`; field SHA-256: `cf5e04edb9033591960121ab96e63273f977ecd09c823c712c8c908f92dcbcc2`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Keywords: Carbon Border Adjustment Mechanism; India; export competitiveness; carbon emissions; international trade; steel; aluminum; cement; fertilizers.

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `0646698f6c0b0bfa71a45a175d40d1ee7d964f2f2467f8dcb0eb54e40d97265b`; field SHA-256: `cf5e04edb9033591960121ab96e63273f977ecd09c823c712c8c908f92dcbcc2`.

**Access routes:**

- [Open-access landing page](<https://doi.org/10.55041/ijcope.v2i12.075>); license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded.

### [Calculating Compliance Under Maritime Emission Regulations: A Worked Application of IMO DCS, CII, EU MRV, EU ETS and FuelEU Maritime](<https://doi.org/10.21203/rs.3.rs-12240993/v1>)

- **OpenAlex:** [https://openalex.org/W7255057160](<https://openalex.org/W7255057160>)
- **DOI:** [https://doi.org/10.21203/rs.3.rs-12240993/v1](<https://doi.org/10.21203/rs.3.rs-12240993/v1>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Research Square; **source ID:** `openalex`.
- **Published:** 2026-12-29; **retrieved:** 2026-12-30T12:14:13Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Calculating Compliance Under Maritime Emission Regulations: A Worked Application of IMO DCS, CII, EU MRV, EU ETS and FuelEU Maritime

Matched phrase(s): EU ETS. Quote SHA-256: `e217e5acff19c65bbe869f1d3ece3d8e418a0211f49cdf2fcb7f0c6668ae3893`; field SHA-256: `e217e5acff19c65bbe869f1d3ece3d8e418a0211f49cdf2fcb7f0c6668ae3893`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article presents the calculation methods of the IMO Data Collection System (DCS), the Carbon Intensity Indicator (CII), the EU Monitoring, Reporting and Verification (MRV) system, the EU Emissions Trading System (ETS) and FuelEU Maritime, and applies them to an illustrative dataset for a 50,000 DWT product tanker in 2026.

Matched phrase(s): Emissions Trading System. Quote SHA-256: `077460d652232b2c9ae82628b4a0145b807728ad5827dca231308427b4b565d9`; field SHA-256: `04bb41e0d39300adbd90e6c5d382e768764bb07daf6af299defccdfc346dde5c`.

**Access routes:**

- [Open-access landing page](<https://doi.org/10.21203/rs.3.rs-12240993/v1>); license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded.
- [Open-access PDF](<https://www.researchsquare.com/article/rs-12240993/v1.pdf?c=1798553655000>); license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7255057160.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7255057160.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Regulating addictive design in Turkish law: Lessons from US litigation and the EU Digital Services Act](<https://doi.org/10.15805/addicta.2026.965>)

- **OpenAlex:** [https://openalex.org/W7254870779](<https://openalex.org/W7254870779>)
- **DOI:** [https://doi.org/10.15805/addicta.2026.965](<https://doi.org/10.15805/addicta.2026.965>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Addicta: The Turkish Journal on Addictions; **source ID:** `openalex`.
- **Published:** 2026-12-28; **retrieved:** 2026-12-30T12:14:13Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Regulating addictive design in Turkish law: Lessons from US litigation and the EU Digital Services Act

Matched phrase(s): Digital Services Act. Quote SHA-256: `d4b8cf54885337cfe2dd783e03e98c3c671f89402c9933b077684db65eed396d`; field SHA-256: `d4b8cf54885337cfe2dd783e03e98c3c671f89402c9933b077684db65eed396d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> State-level US legislation has also targeted social network addiction, while the EU’s Digital Services Act prohibits manipulative design and imposes systemic-risk obligations.

Matched phrase(s): Digital Services Act. Quote SHA-256: `63028acbe4d7711a2357c702ddf670548f3239df4618ae512a3d795d1e0c9604`; field SHA-256: `3f2b5d4073c89d5adea40314a5b407cfa32b100f6659f4f5858f2cd5c64769c5`.

**Access routes:**

- [Open-access landing page](<https://doi.org/10.15805/addicta.2026.965>); license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded.

## New review records

60 new review record(s). See [review.md](review.md) for exact evidence and quarantine reasons.
