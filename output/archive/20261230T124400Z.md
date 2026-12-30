# EU Source Monitor: latest run

- **Run ID:** `20261230T124400Z`
- **Started:** 2026-12-30T12:44:00Z; **completed:** 2026-12-30T12:45:27Z.
- **Mode:** live.
- **New main findings:** 275; **new review records:** 1581; **total stockpiled findings:** 282.

> **INCOMPLETE RUN.** Collection failed, was truncated, or exhausted its internal time budget. Treat this digest as partial, not as evidence that no relevant items existed.

> - openalex:research_horizon: incomplete, TRUNCATED: OpenAlex reported 3071 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=3, new main=3, review=464 (numeric=1), new review=439, rejected=34.
> - openalex:research_foresight: incomplete, TRUNCATED: OpenAlex reported 2593 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=9, new main=9, review=49 (numeric=4), new review=46, rejected=446.
> - openalex:digital_laws: incomplete, TRUNCATED: OpenAlex reported 4087 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=46, new main=43, review=315 (numeric=0), new review=298, rejected=139.
> - openalex:energy_climate: incomplete, TRUNCATED: OpenAlex reported 911 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=90, new main=86, review=264 (numeric=30), new review=254, rejected=176.
> - openalex:security_nis2: incomplete, TRUNCATED: OpenAlex reported 659 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=30, new main=30, review=170 (numeric=2), new review=168, rejected=302.
> - openalex:security_cyber_resilience: incomplete, TRUNCATED: OpenAlex reported 1247 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=27, new main=27, review=107 (numeric=2), new review=106, rejected=368.

The main digest contains exact normalized source substrings only. It does not contain model-written summaries. Ambiguous matches and numbers are in [review.md](review.md); the full append-only reading view is [stockpile.md](stockpile.md). Complete normalized source fields and their hashes are preserved in [data/findings.jsonl](../data/findings.jsonl) for audit.

## Collector status

- **enisa_news:** `disabled`. Disabled after the documented endpoints returned 404 in GitHub Actions; no access-control bypass is attempted
- **enisa_press_releases:** `disabled`. Disabled after the documented endpoints returned 404 in GitHub Actions; no access-control bypass is attempted
- **eurostat_euro_indicators:** `disabled`. Listing and full item pages inspected; exact Euro-indicators RSS endpoint remains unverified, so this live source is disabled
- **eurostat_statistics_update:** `disabled`. Catalogue RSS opened successfully, but it covers dataset updates rather than general policy news; disabled by default
- **cordis:** `disabled`. CORDIS documents RSS/XML/CSV/JSON/SPARQL services; exact current feed URL is not verified, so disabled
- **feed:council_press:research:** `ok`. Processed 20/20 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:research_horizon:** `incomplete`. TRUNCATED: OpenAlex reported 3071 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=3, new main=3, review=464 (numeric=1), new review=439, rejected=34.
- **feed:ecb_press:research:** `ok`. Processed 15/15 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:research_era_and_open_science:** `ok`. OpenAlex reported 205 candidate(s); fetched 205 unique work(s) with max_pages=20. Processed 205/205 work(s); main candidates=33, new main=33, review=116 (numeric=0), new review=115, rejected=56.
- **feed:europol_news:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:research_careers:** `ok`. OpenAlex reported 346 candidate(s); fetched 346 unique work(s) with max_pages=20. Processed 346/346 work(s); main candidates=6, new main=6, review=26 (numeric=0), new review=26, rejected=314.
- **feed:erc_news:research:** `ok`. Processed 1/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:research:** `ok`. Processed 25/25 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:research:** `ok`. Processed 20/20 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:research_foresight:** `incomplete`. TRUNCATED: OpenAlex reported 2593 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=9, new main=9, review=49 (numeric=4), new review=46, rejected=446.
- **feed:council_press:research-and-foresight:** `ok`. Processed 20/20 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:research-and-foresight:** `ok`. Processed 15/15 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:research-and-foresight:** `ok`. Processed 1/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:research-and-foresight:** `ok`. Processed 25/25 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:research-and-foresight:** `ok`. Processed 20/20 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:industry:** `ok`. Processed 20/20 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:industry_policy:** `ok`. OpenAlex reported 139 candidate(s); fetched 139 unique work(s) with max_pages=20. Processed 139/139 work(s); main candidates=17, new main=17, review=89 (numeric=1), new review=88, rejected=34.
- **feed:ecb_press:industry:** `ok`. Processed 15/15 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:industry:** `ok`. Processed 1/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:industry:** `ok`. Processed 25/25 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:industry:** `ok`. Processed 20/20 item(s) for topic Industry; main candidates=1, new main=1, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:digital_laws:** `incomplete`. TRUNCATED: OpenAlex reported 4087 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=46, new main=43, review=315 (numeric=0), new review=298, rejected=139.
- **feed:council_press:digital:** `ok`. Processed 20/20 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:digital:** `ok`. Processed 15/15 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:digital:** `ok`. Processed 1/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:digital:** `ok`. Processed 25/25 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:digital:** `ok`. Processed 20/20 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:energy-and-climate:** `ok`. Processed 20/20 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:energy_climate:** `incomplete`. TRUNCATED: OpenAlex reported 911 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=90, new main=86, review=264 (numeric=30), new review=254, rejected=176.
- **feed:ecb_press:energy-and-climate:** `ok`. Processed 15/15 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:energy-and-climate:** `ok`. Processed 1/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:energy-and-climate:** `ok`. Processed 25/25 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:energy-and-climate:** `ok`. Processed 20/20 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:enlargement-and-external-action:** `ok`. Processed 20/20 item(s) for topic Enlargement and external action; main candidates=2, new main=2, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:enlargement-and-external-action:** `ok`. Processed 15/15 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:enlargement-and-external-action:** `ok`. Processed 1/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:enlargement-and-external-action:** `ok`. Processed 25/25 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:enlargement-and-external-action:** `ok`. Processed 20/20 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:security:** `ok`. Processed 20/20 item(s) for topic Security; main candidates=1, new main=1, review=1 (numeric=1), new review=1, outside lookback=0; rejected items=0.
- **openalex:security_nis2:** `incomplete`. TRUNCATED: OpenAlex reported 659 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=30, new main=30, review=170 (numeric=2), new review=168, rejected=302.
- **feed:ecb_press:security:** `ok`. Processed 15/15 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:security_cyber_resilience:** `incomplete`. TRUNCATED: OpenAlex reported 1247 candidate(s); fetched 500 unique work(s) with max_pages=20. Processed 500/500 work(s); main candidates=27, new main=27, review=107 (numeric=2), new review=106, rejected=368.
- **feed:europol_news:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:security_defence:** `ok`. OpenAlex reported 80 candidate(s); fetched 80 unique work(s) with max_pages=20. Processed 80/80 work(s); main candidates=14, new main=14, review=38 (numeric=0), new review=38, rejected=28.
- **feed:erc_news:security:** `ok`. Processed 1/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:security:** `ok`. Processed 25/25 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:security:** `ok`. Processed 20/20 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:money-and-budget:** `ok`. Processed 20/20 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:money-and-budget:** `ok`. Processed 15/15 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:money-and-budget:** `ok`. Processed 1/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:money-and-budget:** `ok`. Processed 25/25 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=2, new main=2, review=2 (numeric=2), new review=2, outside lookback=0; rejected items=0.
- **feed:parliament_press:money-and-budget:** `ok`. Processed 20/20 item(s) for topic Money and budget; main candidates=1, new main=1, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **cellar:** `disabled`. Documented REST/SPARQL/notification adapter included; disabled pending live endpoint validation and a reviewed Cellar-to-evidence mapper

## Rotation and time budget

- **Internal collection budget:** 20 minutes; **budget exhausted:** False; **elapsed:** 87.673 seconds.
- **Sources attempted:** council_press, ecb_press, europol_news, erc_news, eea_press, edps_news, eu_osha_news, commission_presscorner, parliament_press.
- **Sources NOT SCANNED:** none.
- **Topics attempted:** Research, Research and foresight, Industry, Digital, Energy and climate, Enlargement and external action, Security, Money and budget.
- **Topics NOT SCANNED:** none.
- **Feed queries NOT SCANNED:** none.
- **OpenAlex queries NOT SCANNED:** none.
- **Next source cursor:** `ecb_press`; **next topic cursor:** `Research and foresight`.
- There is no fixed source-count or topic-count cap. Fast runs attempt everything; slow runs save partial output and resume from the first unattempted item. **Deferred always means NOT SCANNED.**

## New main findings

### [From Crimea to REPowerEU: the strategic role of Azerbaijani gas in European Union energy security, 2014–2026](<https://doi.org/10.1080/23745118.2026.2785737>)

- **OpenAlex:** [https://openalex.org/W7255083077](<https://openalex.org/W7255083077>)
- **DOI:** [https://doi.org/10.1080/23745118.2026.2785737](<https://doi.org/10.1080/23745118.2026.2785737>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** European Politics and Society; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-29; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> From Crimea to REPowerEU: the strategic role of Azerbaijani gas in European Union energy security, 2014–2026

Matched phrase(s): REPowerEU. Quote SHA-256: `3249db2649b71a7af2c112482f102cb2a5992523148338f4fc069fdbc0f7f375`; field SHA-256: `3249db2649b71a7af2c112482f102cb2a5992523148338f4fc069fdbc0f7f375`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1080/23745118.2026.2785737>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Reading the Regulatory Stack: A Computational Mapping of NIS2 Implementation](<https://hdl.handle.net/10125/113905>)

- **OpenAlex:** [https://openalex.org/W7254944555](<https://openalex.org/W7254944555>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** ScholarSpace (University of Hawaii at Manoa); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Reading the Regulatory Stack: A Computational Mapping of NIS2 Implementation

Matched phrase(s): NIS2. Quote SHA-256: `be94dcbc91a39a6343914c3295c411cf3f008ef143a92514e5240afdff5c1ce2`; field SHA-256: `be94dcbc91a39a6343914c3295c411cf3f008ef143a92514e5240afdff5c1ce2`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Focusing on NIS2 implementation, we measure embedding-based textual alignment, an observable facet of coherence, among the NIS2 Directive, national transposition instruments, and cybersecurity strategies across 21 EU and EEA countries.

Matched phrase(s): NIS2. Quote SHA-256: `e0ce920995f45861361f0f45070984cd37bb7089fbc1dadb8cdafbcb0c7e3276`; field SHA-256: `6f346845a1787a6d062bc6806892ba397ca464232f673b47e92c33c644d2b30e`.

**Access routes:**

- [Advertised landing page](<https://hdl.handle.net/10125/113905>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Preparing Short-Lived Cloud and Edge Workloads for the EU Cyber Resilience Act: A Practical Evidence Guide for European SMEs](<https://doi.org/10.5281/zenodo.25672753>)

- **OpenAlex:** [https://openalex.org/W7254854256](<https://openalex.org/W7254854256>)
- **DOI:** [https://doi.org/10.5281/zenodo.25672753](<https://doi.org/10.5281/zenodo.25672753>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Preparing Short-Lived Cloud and Edge Workloads for the EU Cyber Resilience Act: A Practical Evidence Guide for European SMEs

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `30a0183fa3c2f419c626f754696222196bf588044b6fc24a6893f220f7d2a844`; field SHA-256: `30a0183fa3c2f419c626f754696222196bf588044b6fc24a6893f220f7d2a844`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU Cyber Resilience Act (Regulation (EU) 2024/2847) becomes applicable on 11 December 2027, and conformity will rest on evidence a manufacturer can produce after the fact.

Matched phrase(s): Cyber Resilience Act, Regulation (EU) 2024/2847, cyber resilience. Quote SHA-256: `445c1ec129204c71c3cc8acf829d19383fc3d347d3435d83ede3a1295f0ca858`; field SHA-256: `719838ebd05c458118a0fc8fe4b94f1d0b0eff598a2e6977fe0991277418f978`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25672753>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25672754/files/D6-CRA-Cloud-Edge-Workload-Evidence-SME-Guide-v1.0.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25672754>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254854256.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254854256.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Empowering people in the age of AI? AI literacy as a missed opportunity in the EU AI act](<https://doi.org/10.1016/j.clsr.2026.106458>)

- **OpenAlex:** [https://openalex.org/W7254853728](<https://openalex.org/W7254853728>)
- **DOI:** [https://doi.org/10.1016/j.clsr.2026.106458](<https://doi.org/10.1016/j.clsr.2026.106458>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Computer law & security review; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> AI literacy as a missed opportunity in the EU AI act

Matched phrase(s): AI Act. Quote SHA-256: `3c80f1673602765dd0c413d80486180bd4bef94e7d7c332c7d88a6afc98418cc`; field SHA-256: `9db242458fbba82d37ab24b68870a5511dfde63f33f558ad0bc3fc4b5be169a8`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.clsr.2026.106458>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Commission disburses more than €33 billion in final payments to Italy, Romania and Slovakia, closing a landmark chapter in Europe's recovery and transformation](<https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2892>)

- **Publisher:** European Commission; **source ID:** `commission_presscorner`.
- **Published:** 2026-12-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** money_recovery_and_ukraine (Money and budget).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> European Commission Press release Brussels, 28 Dec 2026 Today, the European Commission disbursed €33 billion in final payments under the Recovery and Resilience Facility (RRF) to Italy, Romania and Slovakia, bringing this landmark instrument to a close.

Matched phrase(s): Recovery and Resilience Facility. Quote SHA-256: `1e9da3a871c95bddfcf7426999a6e291ea42dd921400492dc6f92317b44bba82`; field SHA-256: `1e9da3a871c95bddfcf7426999a6e291ea42dd921400492dc6f92317b44bba82`.

### [THE ILLUSION OF PAPER SECURITY: LIABILITY FOR DATA BREACHES IN UKRAINE AND THE GDPR AND NIS2 STANDARDS](<https://doi.org/10.64828/conf-184-2026-2>)

- **OpenAlex:** [https://openalex.org/W7254887016](<https://openalex.org/W7254887016>)
- **DOI:** [https://doi.org/10.64828/conf-184-2026-2](<https://doi.org/10.64828/conf-184-2026-2>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-26; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> THE ILLUSION OF PAPER SECURITY: LIABILITY FOR DATA BREACHES IN UKRAINE AND THE GDPR AND NIS2 STANDARDS

Matched phrase(s): NIS2. Quote SHA-256: `bab88627659db1063c5c24230d5e2839ec13aec271ad82c2c74c0f00a29b7eb4`; field SHA-256: `bab88627659db1063c5c24230d5e2839ec13aec271ad82c2c74c0f00a29b7eb4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A comparative analysis is conducted between the Ukrainian regulatory model and European standards under the GDPR, the NIS2 Directive, and the modernized Council of Europe Convention 108+.

Matched phrase(s): NIS2. Quote SHA-256: `69d7ee1c63771f0d358af4bdcf4923f0f5b2e541454c9b2da2cdfaaff04af1f8`; field SHA-256: `1162c6392e9333f528abe8b4bbd5fb8418aadd69508007a36a5f8f9df7029249`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.64828/conf-184-2026-2>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://doi.org/10.64828/conf-184-2026-2>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254887016.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254887016.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Artificial Intelligence Transparency Under the European Union AI Act: A Cross-Sectional Audit of Museum-Facing Chatbots](<https://doi.org/10.3390/fclam0004732744>)

- **OpenAlex:** [https://openalex.org/W7236726938](<https://openalex.org/W7236726938>)
- **DOI:** [https://doi.org/10.3390/fclam0004732744](<https://doi.org/10.3390/fclam0004732744>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Future Collections Libraries Archives and Museums; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-25; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Artificial Intelligence Transparency Under the European Union AI Act: A Cross-Sectional Audit of Museum-Facing Chatbots

Matched phrase(s): AI Act. Quote SHA-256: `973927cf59699ef1bcb75144f2a25a9f2bfd8e8a8769e2c6df6e92e0fa677d68`; field SHA-256: `973927cf59699ef1bcb75144f2a25a9f2bfd8e8a8769e2c6df6e92e0fa677d68`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Since August 2026, Article 50 of the EU AI Act has required that people be informed, at the latest at their first interaction, that they are dealing with an AI system; Commission guidelines add disclosure whenever asked.

Matched phrase(s): AI Act. Quote SHA-256: `0c2a76753c06eef3570f7207a7b9cfb5260103bf0e2c6493df51484a7b64ed71`; field SHA-256: `39aa9d2359fb66f6ef0825a33ad23f4f04b071f47861c496ff465658de94c6d1`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/fclam0004732744>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.mdpi.com/3043-0550/2/1/1/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.20944/preprints202611.1830.v1>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7236726938.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7236726938.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [AI AUDIT ACT KP26: an LLM-based automated audit of AI systems against the EU AI Act, compared with UK principles-based expectations (results deposit)](<https://doi.org/10.17605/osf.io/8ap4s>)

- **OpenAlex:** [https://openalex.org/W7254458428](<https://openalex.org/W7254458428>)
- **DOI:** [https://doi.org/10.17605/osf.io/8ap4s](<https://doi.org/10.17605/osf.io/8ap4s>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Open Science Framework; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-25; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> AI AUDIT ACT KP26: an LLM-based automated audit of AI systems against the EU AI Act, compared with UK principles-based expectations (results deposit)

Matched phrase(s): AI Act. Quote SHA-256: `e084eb2c656bbc78dc0df444abf9e9876476968c143251d13bd57e8287328933`; field SHA-256: `e084eb2c656bbc78dc0df444abf9e9876476968c143251d13bd57e8287328933`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Can a computer program read the EU AI Act, turn it into a checklist, test an AI system against it and write the audit report?

Matched phrase(s): AI Act. Quote SHA-256: `4e18e62f851b91f7402ec394f9d03fe693f4d0550da6c5719e3de8388f3332c5`; field SHA-256: `b0f430a025a86faf2e3950252ae97c002bea1f68fa6084d2c6243be64945dfa1`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.17605/osf.io/8ap4s>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Sourcing Steel Under the EU Carbon Border Adjustment Mechanism: A Two-Stage Stochastic Model of Supplier Qualification and Actual-Emissions Verification](<https://doi.org/10.3390/logistics0004756908>)

- **OpenAlex:** [https://openalex.org/W7254433183](<https://openalex.org/W7254433183>)
- **DOI:** [https://doi.org/10.3390/logistics0004756908](<https://doi.org/10.3390/logistics0004756908>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Logistics; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-24; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Sourcing Steel Under the EU Carbon Border Adjustment Mechanism: A Two-Stage Stochastic Model of Supplier Qualification and Actual-Emissions Verification

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `5120b7d7bfec2a58a0aef6dc2f1071369fea4f2d4c5099280a4f7b4eade436ff`; field SHA-256: `5120b7d7bfec2a58a0aef6dc2f1071369fea4f2d4c5099280a4f7b4eade436ff`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Background: Since January 2026, EU steel imports have carried an obligation under the Carbon Border Adjustment Mechanism (CBAM): certificates for the embedded emissions of 2026 imports are bought from February 2027 and surrendered by 30 September 2027.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `212e278b9ee86210fbd4602dc66cca50d36caa00517bdb8b1d1412b373385955`; field SHA-256: `f8c5eea6e6dd6bec8e8c8eda61e5663b6e39a64e8f791f989667981b1cd9d887`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Results: Default values make CBAM costly from the first year: 2.17 tCO2e of certificates per tonne for Chinese coil in 2026, against 0.76 with verified data.

Matched phrase(s): CBAM. Quote SHA-256: `3e82905c374291504be5d3fc814a77a36a4672392568ccc49db7aecd29b86468`; field SHA-256: `f8c5eea6e6dd6bec8e8c8eda61e5663b6e39a64e8f791f989667981b1cd9d887`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> For an illustrative buyer of 100 kt/yr, the stochastic plan lowered the expected discounted cost of price differentials, CBAM and setup by 43% compared with buying at default values, and direct embedded emissions by 25%; with all uncertain inputs varied jointly, the median saving was 40.5%.

Matched phrase(s): CBAM. Quote SHA-256: `4b97a2b87ceb5c28f4fb550b0fede7a14b60e4724694f31f146f920aa8b59c90`; field SHA-256: `f8c5eea6e6dd6bec8e8c8eda61e5663b6e39a64e8f791f989667981b1cd9d887`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/logistics0004756908>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.mdpi.com/2305-6290/11/1/8/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254433183.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254433183.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [EU AI Act Article 51(2) Compute Threshold Audit: Exact-Arithmetic Boundary Probes and a Minimum Compute Record for Systemic Risk Compliance](<https://doi.org/10.13140/rg.2.2.30720.88323>)

- **OpenAlex:** [https://openalex.org/W7254657317](<https://openalex.org/W7254657317>)
- **DOI:** [https://doi.org/10.13140/rg.2.2.30720.88323](<https://doi.org/10.13140/rg.2.2.30720.88323>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-24; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> EU AI Act Article 51(2) Compute Threshold Audit: Exact-Arithmetic Boundary Probes and a Minimum Compute Record for Systemic Risk Compliance

Matched phrase(s): AI Act. Quote SHA-256: `e57add208394d02ab9df4d753a4bd597373df10c60206a0641184eb1e4d0e112`; field SHA-256: `e57add208394d02ab9df4d753a4bd597373df10c60206a0641184eb1e4d0e112`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.13140/rg.2.2.30720.88323>); OpenAlex OA flag: no; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Cybersecurity Duties, Unequal Consequences: Public Administration and the Limits of Enforcement Discretion under NIS2](<https://doi.org/10.64229/08m94r90>)

- **OpenAlex:** [https://openalex.org/W7254358088](<https://openalex.org/W7254358088>)
- **DOI:** [https://doi.org/10.64229/08m94r90](<https://doi.org/10.64229/08m94r90>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Law and Governance; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-24; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Cybersecurity Duties, Unequal Consequences: Public Administration and the Limits of Enforcement Discretion under NIS2

Matched phrase(s): NIS2. Quote SHA-256: `74eda4a2943f9b890eb423ea06bb9c4c549ae7663be003a6dd287736581cd5c5`; field SHA-256: `74eda4a2943f9b890eb423ea06bb9c4c549ae7663be003a6dd287736581cd5c5`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines how far Member States may differentiate the enforcement of the second Network and Information Security Directive (NIS2) for central public administration entities while ensuring effective supervision.

Matched phrase(s): NIS2, Network and Information Security Directive. Quote SHA-256: `1a9aee459a8fbd533799a53d407147fd1d0e05b87ba0f6b38cca05a3f7d41f5e`; field SHA-256: `3648043324d92a9ad581c3122f56fa186b3f40d44a5fbdfd4cc7b06d16ab6a9e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.64229/08m94r90>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://jlg.cultechpub.com/index.php/jlg/article/download/32/13>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254358088.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254358088.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [CBAM 2027 Definitive Regime — EU Urea Importer Readiness Guide](<https://doi.org/10.5281/zenodo.25599374>)

- **OpenAlex:** [https://openalex.org/W7254364059](<https://openalex.org/W7254364059>)
- **DOI:** [https://doi.org/10.5281/zenodo.25599374](<https://doi.org/10.5281/zenodo.25599374>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-24; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> CBAM 2027 Definitive Regime — EU Urea Importer Readiness Guide

Matched phrase(s): CBAM. Quote SHA-256: `92ec78441cd6546a8ba5ba040d5c7bc962e32cad304f1c2a5789b392c9fe4a3c`; field SHA-256: `92ec78441cd6546a8ba5ba040d5c7bc962e32cad304f1c2a5789b392c9fe4a3c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Technical reference guide summarizing EU Carbon Border Adjustment Mechanism (CBAM) definitive-regime compliance requirements for urea importers (CN 3102 10 12, 3102 10 15, 3102 10 19, and 3102 10 90) under Regulation (EU) 2023/956 as amended by Regulation (EU) 2025/2083 (50-tonne cumulative net mass threshold) and Commission Implementing Regulation (EU) 2026/1740.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `04ea261d19037c2e77925c944137c11aaa84d47cd2af6db158ca892d097b6936`; field SHA-256: `98383458cb245d3777d612bd79e6861ec8dfd2f6e03b3c6c160883b65167076d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Reference links: https://hnxtrade.eu/guides/cbam-urea-imports-2027/ and https://hnxtrade-tools.pages.dev/cbam-urea-estimator/.

Matched phrase(s): CBAM. Quote SHA-256: `46a307a372a0908cee2cd1a803a07c3f7895d5eae1323926802598649d63f7bf`; field SHA-256: `98383458cb245d3777d612bd79e6861ec8dfd2f6e03b3c6c160883b65167076d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25599374>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25599375/files/HNX_Trade_CBAM_2027_EU_Urea_Importer_Readiness_Guide.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25599375>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254364059.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254364059.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Военният изкуствен интелект и AI act: между европейската регулация и международното хуманитарно право](<https://doi.org/10.70265/pilq2373>)

- **OpenAlex:** [https://openalex.org/W7254200067](<https://openalex.org/W7254200067>)
- **DOI:** [https://doi.org/10.70265/pilq2373](<https://doi.org/10.70265/pilq2373>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Научно списание „Сигурност и отбрана“; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Военният изкуствен интелект и AI act: между европейската регулация и международното хуманитарно право

Matched phrase(s): AI Act. Quote SHA-256: `5b10edb96a471c856bd29391346a50d2ed467bd10054746406f6997f6467b4f1`; field SHA-256: `5b10edb96a471c856bd29391346a50d2ed467bd10054746406f6997f6467b4f1`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines military artificial intelligence in the context of EU regulation, focusing on the exclusion of AI systems used for military, defence and national security purposes from the scope of the AI Act.

Matched phrase(s): AI Act. Quote SHA-256: `541a584198a90360043eb870fe9ca80552a8fa5ee86e309f3b0f4be464a5a689`; field SHA-256: `a319b112f387ea48e17aeffff54b496a8e5bf3ef9584b0dfd4e3745a6a52241e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.70265/pilq2373>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [When Conformity Is Not Enough: The Distribution of Authority between Conformity Assessment and Market Surveillance under the EU AI Act](<https://doi.org/10.22395/ojum.5729>)

- **OpenAlex:** [https://openalex.org/W7254363624](<https://openalex.org/W7254363624>)
- **DOI:** [https://doi.org/10.22395/ojum.5729](<https://doi.org/10.22395/ojum.5729>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Opinión Jurídica; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> When Conformity Is Not Enough: The Distribution of Authority between Conformity Assessment and Market Surveillance under the EU AI Act

Matched phrase(s): AI Act. Quote SHA-256: `16ecb3271b938d2f1dccfd25ae87e9ddaf0815690d322187ded9a7942e4bd2aa`; field SHA-256: `16ecb3271b938d2f1dccfd25ae87e9ddaf0815690d322187ded9a7942e4bd2aa`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Regulation (EU) 2024/1689 (the “AI Act”) structures compliance through harmonised standards, conformity assessment and market surveillance, thereby distributing between public and private actors the authority to translate technical appraisals into legally relevant conclusions.

Matched phrase(s): AI Act. Quote SHA-256: `9544d2d31cfa930ed312515056c6decc1892ba71512905485fcf43c0fb1bbe08`; field SHA-256: `aacdbac9c1f02f919da411584f9482d28c9f2240826d166372e01de4207c76ca`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The article concludes that the AI Act establishes a sequential but open distribution of regulatory authority in which the provisional legal closure achieved through verification must be reconciled with the possibility of supervisory reassessment through reasoned, proportionate and judicially reviewable decisions.

Matched phrase(s): AI Act. Quote SHA-256: `b219d77f0999ab373996c59eeb4bc9bf93e259ab1b09aa81fb352f60c50e83e8`; field SHA-256: `aacdbac9c1f02f919da411584f9482d28c9f2240826d166372e01de4207c76ca`.

**Access routes:**

- [Advertised landing page](<https://revistas.udem.edu.co/index.php/opinion/article/view/5729>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Standards that Work for SMEs: What CyberSuite's Pilots in Four NIS2 Sectors Showed, and Four Proposals for European Standardisation](<https://doi.org/10.5281/zenodo.25558044>)

- **OpenAlex:** [https://openalex.org/W7254168330](<https://openalex.org/W7254168330>)
- **DOI:** [https://doi.org/10.5281/zenodo.25558044](<https://doi.org/10.5281/zenodo.25558044>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Standards that Work for SMEs: What CyberSuite's Pilots in Four NIS2 Sectors Showed, and Four Proposals for European Standardisation

Matched phrase(s): NIS2. Quote SHA-256: `76ae320c1ba84567bda54ac670f16178af1519804b96fbbabfa5019ee937d91c`; field SHA-256: `76ae320c1ba84567bda54ac670f16178af1519804b96fbbabfa5019ee937d91c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This report presents the standardisation recommendations arising from the CyberSuite project, funded under the Digital Europe Programme (Grant Agreement No.

Matched phrase(s): Europe. Quote SHA-256: `94e0e6121bddd1b11509ca53837ed432259fdc0a9d5ef6c4e6e6177fe5d834d2`; field SHA-256: `ba8fe26a41de8d39dd8038e010f27c9d0d6c410d4228704d305775381408167d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25558044>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25558045/files/CyberSuite_Standardisation_Report.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25558045>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254168330.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254168330.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Proving Human Authorship Without Uploading Unreleased Masters: A Zero-Upload Cryptographic Provenance Framework for Hybrid Human-AI Music Under USCO and EU AI Act Compliance (2026)](<https://doi.org/10.5281/zenodo.25550307>)

- **OpenAlex:** [https://openalex.org/W7254193440](<https://openalex.org/W7254193440>)
- **DOI:** [https://doi.org/10.5281/zenodo.25550307](<https://doi.org/10.5281/zenodo.25550307>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Proving Human Authorship Without Uploading Unreleased Masters: A Zero-Upload Cryptographic Provenance Framework for Hybrid Human-AI Music Under USCO and EU AI Act Compliance (2026)

Matched phrase(s): AI Act. Quote SHA-256: `3a1c1462e8a3e18d71c8e4613227e1f24de783f5d02b85f62086bb0a33420b88`; field SHA-256: `3a1c1462e8a3e18d71c8e4613227e1f24de783f5d02b85f62086bb0a33420b88`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25550308>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25550308/files/SunoPull-2026-USCO-Copyright-Provenance-WorkingPaper.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25550307>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254193440.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254193440.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [From Hotspots to Individualized Suspicion: The Legal Boundary of Predictive Policing Under the EU AI Act and South Korean Law](<https://doi.org/10.31743/recl.20602>)

- **OpenAlex:** [https://openalex.org/W7254203901](<https://openalex.org/W7254203901>)
- **DOI:** [https://doi.org/10.31743/recl.20602](<https://doi.org/10.31743/recl.20602>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Review of European and Comparative Law; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> From Hotspots to Individualized Suspicion: The Legal Boundary of Predictive Policing Under the EU AI Act and South Korean Law

Matched phrase(s): AI Act. Quote SHA-256: `2b828fe7aba910c669481a2220b3abd4e109f3c67998b3814e3974b60dcb26a9`; field SHA-256: `2b828fe7aba910c669481a2220b3abd4e109f3c67998b3814e3974b60dcb26a9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines both under the EU AI Act and South Korean police law, using a two-stage place-to-person framework.

Matched phrase(s): AI Act. Quote SHA-256: `051e898a983df811c079bee3dbab8b59184e1f556dd013a9bbed574dbf7e91fb`; field SHA-256: `c90a6986aa5638d8261cdd5abf444ac065a874f4367c5db5ed4080d83ac4f286`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.31743/recl.20602>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://czasopisma.kul.pl/index.php/recl/article/download/20602/17895>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://czasopisma.kul.pl/index.php/recl/article/view/20602>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254203901.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254203901.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [FROM ENERGY MANAGEMENT TO CARBON COMPLIANCE: MAPPING ISO 50001 REQUIREMENTS ONTO TÜRKİYE'S EMISSIONS TRADING SYSTEM AND THE EU CARBON BORDER ADJUSTMENT MECHANISM](<https://doi.org/10.5281/zenodo.25575987>)

- **OpenAlex:** [https://openalex.org/W7254151641](<https://openalex.org/W7254151641>)
- **DOI:** [https://doi.org/10.5281/zenodo.25575987](<https://doi.org/10.5281/zenodo.25575987>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> FROM ENERGY MANAGEMENT TO CARBON COMPLIANCE: MAPPING ISO 50001 REQUIREMENTS ONTO TÜRKİYE'S EMISSIONS TRADING SYSTEM AND THE EU CARBON BORDER ADJUSTMENT MECHANISM

Matched phrase(s): Carbon Border Adjustment Mechanism, Emissions Trading System. Quote SHA-256: `53ca8098991fb6ce2452ce692d8077ac04c586e2201c15796018df525ac66597`; field SHA-256: `53ca8098991fb6ce2452ce692d8077ac04c586e2201c15796018df525ac66597`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The definitive period of the EU Carbon Border Adjustment Mechanism (CBAM) began on 1 January 2026, and the Türkiye Emissions Trading System Regulation, based on Climate Law No.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism, Emissions Trading System. Quote SHA-256: `4eb04d591b25051f9e114a49fa194bc9e0819b41d8e344f87311b06d8d1b1c24`; field SHA-256: `f0c3ff1936809b0680eafdd76cc3b2dcad0e10b0c92c4fdfdb0efed550e4a6e9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Using document analysis, the requirements of ISO 50001:2018/Amd 1:2024, ISO 50006:2023 and ISO/PAS 50010:2023 were mapped against the obligations of the ETS Regulation and the CBAM, and each obligation was classified as directly supported, partly supported or not supported.

Matched phrase(s): CBAM. Quote SHA-256: `b2a066be958c8e3c75ba9f3b1361139a687938a621d1dd12f412222f7d520ac2`; field SHA-256: `f0c3ff1936809b0680eafdd76cc3b2dcad0e10b0c92c4fdfdb0efed550e4a6e9`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25575987>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25575988/files/tam-metin-5228.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25575988>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25605085>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25605086/files/tam-metin-5228.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25605086>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254151641.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254151641.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Daily News 23 / 12 / 2026](<https://ec.europa.eu/commission/presscorner/detail/en/mex_26_2921>)

- **Publisher:** European Commission; **source ID:** `commission_presscorner`.
- **Published:** 2026-12-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** money_recovery_and_ukraine (Money and budget).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> European Commission Daily news Brussels, 23 Dec 2026 Commission disburses more than €38 billion to Bulgaria, Croatia, Greece, Hungary, the Netherlands and Poland under NextGenerationEU * Today, the European Commis...

Matched phrase(s): NextGenerationEU. Quote SHA-256: `29f5b4de2ee52889a5404cd633a12df9100748b6fd4a5e3387464ff57869285c`; field SHA-256: `29f5b4de2ee52889a5404cd633a12df9100748b6fd4a5e3387464ff57869285c`.

### [Maritime connectivity, green readiness, and trade openness in Asian economies: dynamic panel evidence under the EU carbon border adjustment mechanism](<https://doi.org/10.1186/s41072-026-00254-2>)

- **OpenAlex:** [https://openalex.org/W7253984688](<https://openalex.org/W7253984688>)
- **DOI:** [https://doi.org/10.1186/s41072-026-00254-2](<https://doi.org/10.1186/s41072-026-00254-2>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Shipping and Trade; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-22; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Maritime connectivity, green readiness, and trade openness in Asian economies: dynamic panel evidence under the EU carbon border adjustment mechanism

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `be08ae8c223f64d805374ed70c69273d495e4e93c0b2ae38ad7564378b0100fb`; field SHA-256: `be08ae8c223f64d805374ed70c69273d495e4e93c0b2ae38ad7564378b0100fb`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Maritime connectivity plays a critical role in shaping trade openness by reducing transport costs, improving logistics efficiency, and enhancing market access; yet growing environmental regulations, particularly the EU Carbon Border Adjustment Mechanism (CBAM), may condition its effectiveness for carbon-intensive Asian economies.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `ee462c7a6dbcbde676d0a16032d9921b3fbe33244b9a69a353d4c2cbb372998f`; field SHA-256: `7328d56672560aba8f41a2a27efd6a1e74a72e9e9821162c053f8e25ce0cdb01`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A CBAM announcement dummy (2021 onward) registers a negative and significant effect, consistent with anticipatory portfolio reallocation, though it is interpreted as an upper-bound estimate given overlap with post-pandemic adjustment.

Matched phrase(s): CBAM. Quote SHA-256: `4d8f20b409f304bb06df1aa78f102b346237d1b798556524f35b9abc5e739fe8`; field SHA-256: `7328d56672560aba8f41a2a27efd6a1e74a72e9e9821162c053f8e25ce0cdb01`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1186/s41072-026-00254-2>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Human Oversight and Evidentiary Accountability: Comments on the Draft Fundamental Rights Impact Assessment (FRIA) Template under Article 27 of the EU AI Act](<https://doi.org/10.5281/zenodo.25533625>)

- **OpenAlex:** [https://openalex.org/W7253963284](<https://openalex.org/W7253963284>)
- **DOI:** [https://doi.org/10.5281/zenodo.25533625](<https://doi.org/10.5281/zenodo.25533625>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-22; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Human Oversight and Evidentiary Accountability: Comments on the Draft Fundamental Rights Impact Assessment (FRIA) Template under Article 27 of the EU AI Act

Matched phrase(s): AI Act. Quote SHA-256: `5b3a4c81749004d58cd1fecca9bbb0ec19c47e97f0a3b4ea7118f0b83507b8d7`; field SHA-256: `5b3a4c81749004d58cd1fecca9bbb0ec19c47e97f0a3b4ea7118f0b83507b8d7`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This submission presents comments to the European Commission AI Office on the draft Explanatory Notice and Fundamental Rights Impact Assessment (FRIA) template under Article 27(5) of Regulation (EU) 2024/1689 (the EU AI Act).

Matched phrase(s): AI Act. Quote SHA-256: `f10b9d04156637756dc28706ca53a15a39c3f50da63d74fdc9fc66fabc95d843`; field SHA-256: `50b9037d62c226592c64c673571cab34b1f39c40f597cad42a4374858bcac663`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25533625>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25533626/files/Kavalir%20EU%20FRIA%20Template%20Comments.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25533626>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253963284.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253963284.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Helix Regulatory Crosswalk Guide — Human oversight, contestability and effective recourse under the EU AI Act and ISO/IEC 42001](<https://doi.org/10.5281/zenodo.25505369>)

- **OpenAlex:** [https://openalex.org/W7253898731](<https://openalex.org/W7253898731>)
- **DOI:** [https://doi.org/10.5281/zenodo.25505369](<https://doi.org/10.5281/zenodo.25505369>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-22; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Helix Regulatory Crosswalk Guide — Human oversight, contestability and effective recourse under the EU AI Act and ISO/IEC 42001

Matched phrase(s): AI Act. Quote SHA-256: `b969acfcb66e3f71988da5d5bf0839a91baa22d983a9dd86e912b7e7a65fbef8`; field SHA-256: `b969acfcb66e3f71988da5d5bf0839a91baa22d983a9dd86e912b7e7a65fbef8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The 17-page Guide connects twelve practical questions to selected provisions of the EU AI Act, ISO/IEC 42001:2023 and Helix Reference Specification v1.0.

Matched phrase(s): AI Act. Quote SHA-256: `ee131eab2c2cb24b8b544c6cf81d66324708034882cc4dff6150a900cfefe385`; field SHA-256: `66c6a554c0e6bde289e1284efba4c556d1dc20a197b011c4aa27a4fec2d112fc`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25505369>); OpenAlex OA flag: yes; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25505370/files/Helix_Regulatory_Crosswalk_Guide_v0.4.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25505370>); OpenAlex OA flag: yes; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253898731.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253898731.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Generative AI in Social Media Marketing: EU AI Act Compliance, Organisational Responsibilities, and the Control Paradox](<https://doi.org/10.5171/2026.4838426>)

- **OpenAlex:** [https://openalex.org/W7254009764](<https://openalex.org/W7254009764>)
- **DOI:** [https://doi.org/10.5171/2026.4838426](<https://doi.org/10.5171/2026.4838426>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Communications of International Proceedings; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-22; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Generative AI in Social Media Marketing: EU AI Act Compliance, Organisational Responsibilities, and the Control Paradox

Matched phrase(s): AI Act. Quote SHA-256: `a5d1eca958dc4047edf5d8ed4e11ae0e28f23d21561f7e3caf3e853d3f8b9ca2`; field SHA-256: `a5d1eca958dc4047edf5d8ed4e11ae0e28f23d21561f7e3caf3e853d3f8b9ca2`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Generative artificial intelligence is increasingly used in social media campaigns, while the EU AI Act allocates obligations according to the function of an AI system and the role of the organisation using it.

Matched phrase(s): AI Act. Quote SHA-256: `24858f348ee2d77f58aaef1ea7465e99817173f41076590cc3d0a30dbbbcb1d4`; field SHA-256: `2c28dd5b40aff9c3b7ea96b9c74ab563b8f34b842b202caa68784b8f284d5534`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5171/2026.4838426>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://ibimapublishing.com/p-articles/48eMKT/2026/4838426/4838426.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254009764.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254009764.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [EU AI Act Article 12, SOC 2, and ISO 42001 Compliance Architecture for Autonomous AI Agents Using Offline AER-1 Verifiable Receipts](<https://doi.org/10.6084/m9.figshare.35465764>)

- **OpenAlex:** [https://openalex.org/W7253986442](<https://openalex.org/W7253986442>)
- **DOI:** [https://doi.org/10.6084/m9.figshare.35465764](<https://doi.org/10.6084/m9.figshare.35465764>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Figshare; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-22; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> EU AI Act Article 12, SOC 2, and ISO 42001 Compliance Architecture for Autonomous AI Agents Using Offline AER-1 Verifiable Receipts

Matched phrase(s): AI Act. Quote SHA-256: `c2e7b776183672acb709478eec9e288a6a2d7a6a44cdae18ca2de52ec816f10d`; field SHA-256: `c2e7b776183672acb709478eec9e288a6a2d7a6a44cdae18ca2de52ec816f10d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This preprint maps EU AI Act Article 12 automatic event logging and six-month retention obligations (Articles 19 and 26(6)), NIST AI Agent Standards Initiative principles, ISO/IEC 42001 Annex A controls A.6.2.6 and A.6.2.8, and SOC 2 Type II Common Criteria (CC6, CC7, CC8) to offline verifiable execution receipts under the open AER-1 standard.

Matched phrase(s): AI Act. Quote SHA-256: `e428cbdf7f146ad844036e45c341f81115e6481c234b043d6e91c70042167d75`; field SHA-256: `f385610c6799b5749e6a86255494d5fcb7d8097196fcb1a9ad59f5e5b55f06cb`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.6084/m9.figshare.35465764>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.6084/m9.figshare.35465764.v1>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Who Can Stop an AI Decision? Human Oversight under the EU AI Act and Its Reach Beyond Europe](<https://doi.org/10.69760/lumin.2026004007>)

- **OpenAlex:** [https://openalex.org/W7253317231](<https://openalex.org/W7253317231>)
- **DOI:** [https://doi.org/10.69760/lumin.2026004007](<https://doi.org/10.69760/lumin.2026004007>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Luminis Applied Science and Engineering; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-21; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Human Oversight under the EU AI Act and Its Reach Beyond Europe

Matched phrase(s): AI Act. Quote SHA-256: `27b39f5b38992d5da9c1daa2ae3bb279b434f75947bcfaaee8672a4dbdc42a0f`; field SHA-256: `4258f365553c9a5d09fae3c1d72dca4546758f515d3f939cfb46f1940b270370`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.69760/lumin.2026004007>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://egarp.lt/index.php/LUMIN/article/download/861/804>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253317231.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253317231.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Voluntary AI Disclosure and Bank Performance: Evidence from European Listed Banks before the AI Act](<https://doi.org/10.5296/rbm.v13i1.24221>)

- **OpenAlex:** [https://openalex.org/W7253865739](<https://openalex.org/W7253865739>)
- **DOI:** [https://doi.org/10.5296/rbm.v13i1.24221](<https://doi.org/10.5296/rbm.v13i1.24221>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Research in Business and Management; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-21; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Voluntary AI Disclosure and Bank Performance: Evidence from European Listed Banks before the AI Act

Matched phrase(s): AI Act. Quote SHA-256: `e352451baee6b832c22b10410f066e3e6f4cb936bc2bb74106028f84836d5cd2`; field SHA-256: `e352451baee6b832c22b10410f066e3e6f4cb936bc2bb74106028f84836d5cd2`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Finally, this work provides managers and regulators with a pre-AI Act baseline of European AI reporting, underscoring the necessity for more precise and validated disclosure metrics.

Matched phrase(s): AI Act. Quote SHA-256: `f5839f898d9917abff25c3086743fb579e0bab897cab145ed371e4904d1dd8f2`; field SHA-256: `bdde0b444e11e8f2c4f78e58fac5c19a67f9e1460ac265973c0cfb1d3c307133`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> By applying a 77-word lexicon to the 2023 annual reports of banks listed in the STOXX Europe 600 Banks index, we run cross-sectional regressions across a sample of 33 institutions.

Matched phrase(s): Europe. Quote SHA-256: `520ec635b3b1fadcc41475063bc9b5bedab5d6d6e0ec22365e5fc2fcf0a38a6f`; field SHA-256: `bdde0b444e11e8f2c4f78e58fac5c19a67f9e1460ac265973c0cfb1d3c307133`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5296/rbm.v13i1.24221>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.macrothink.org/journal/index.php/rbm/article/download/24221/18537>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253865739.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253865739.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The EU AI Act's Dual Impact on Global Trade: Market Structure Change and the Brussels effect](<https://doi.org/10.54254/2753-7048/2025.ld40253>)

- **OpenAlex:** [https://openalex.org/W7253888246](<https://openalex.org/W7253888246>)
- **DOI:** [https://doi.org/10.54254/2753-7048/2025.ld40253](<https://doi.org/10.54254/2753-7048/2025.ld40253>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Lecture Notes in Education Psychology and Public Media; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-21; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The EU AI Act's Dual Impact on Global Trade: Market Structure Change and the Brussels effect

Matched phrase(s): AI Act. Quote SHA-256: `4de68f1737581eee79e8f59125a4f5d7a580755e4d78bd6cc2d8dcd7f953bb64`; field SHA-256: `4de68f1737581eee79e8f59125a4f5d7a580755e4d78bd6cc2d8dcd7f953bb64`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper explores the impact of the EU Artificial Intelligence Act (AI Act) on global trade.

Matched phrase(s): AI Act. Quote SHA-256: `a89e84035666c6f62013011a43e77a9731a6eb09bf3ac5fe2fd61ae942ee8b36`; field SHA-256: `e1f22500df4c7c675a74d7dd8f17590fe908c7aa1b6fa25b8dadb17ac236a46c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU AI Act, as the world's first artificial intelligence of regulatory framework, will significantly impact global impact that mainly focuses on market structure and the Brussels effect which by analyzing the Act's influence on global market of the relationship between compliance costs, businesses and market structure and the Brussels effect.

Matched phrase(s): AI Act. Quote SHA-256: `9d9c61e5adfa4b47ef79e51dfd76faac1beb3baddb0c47d3e659f60b0dd98917`; field SHA-256: `e1f22500df4c7c675a74d7dd8f17590fe908c7aa1b6fa25b8dadb17ac236a46c`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.54254/2753-7048/2025.ld40253>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://lnep.ewaoa.com/article/view/40253.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253888246.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253888246.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [THE EUROPEAN UNION ARTIFICIAL INTELLIGENCE ACT (AI ACT) AND ITS IMPACT ON E-GOVERNANCE](<https://doi.org/10.62664/cpa.2026.02.10>)

- **OpenAlex:** [https://openalex.org/W7254908789](<https://openalex.org/W7254908789>)
- **DOI:** [https://doi.org/10.62664/cpa.2026.02.10](<https://doi.org/10.62664/cpa.2026.02.10>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Coordinates of Public Administration; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-21; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> THE EUROPEAN UNION ARTIFICIAL INTELLIGENCE ACT (AI ACT) AND ITS IMPACT ON E-GOVERNANCE

Matched phrase(s): AI Act. Quote SHA-256: `0bc3bf996d4e00208f230f54b20a5d0cdfae4de8653769a60eceaf25b98bf4cf`; field SHA-256: `0bc3bf996d4e00208f230f54b20a5d0cdfae4de8653769a60eceaf25b98bf4cf`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The article analyses the European Union Artificial Intelligence Act (AI Act), adopted in 2024 as the first comprehensive legal instrument introducing risk-based governance of algorithmic systems, and substantiates the possibilities of its adaptation to Ukraine's e-governance system.

Matched phrase(s): AI Act. Quote SHA-256: `eb788093a0c27ed12eb69a64dc3badee18c6d4eb67e1f774a75754592cfcbaf0`; field SHA-256: `83c6ebcdf8d21e2f2b6f3a87abdd7d484eca3b4f49fcacf4eac738309d5842e1`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The purpose of the study is to analyse the key provisions of the AI Act, its institutional architecture and its potential for harmonising Ukraine's legal framework.

Matched phrase(s): AI Act. Quote SHA-256: `05a8e1d4be5d501233bb7af255b617719f55b223243707d109396b16148ac3a2`; field SHA-256: `83c6ebcdf8d21e2f2b6f3a87abdd7d484eca3b4f49fcacf4eac738309d5842e1`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The article examines the classification of systems by four risk levels, the list of prohibited practices, the requirements for high-risk systems concerning data quality, technical documentation, human oversight and post-market monitoring, the fundamental rights impact assessment procedure and the interaction of the AI Act with the general data protection regime.

Matched phrase(s): AI Act. Quote SHA-256: `cb003b2917928c17cb6fd0d5c512dee8033837900d93be24691e90352309e4d1`; field SHA-256: `83c6ebcdf8d21e2f2b6f3a87abdd7d484eca3b4f49fcacf4eac738309d5842e1`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.62664/cpa.2026.02.10>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://kpu-journal.com.ua/index.php/journal/article/download/186/179>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254908789.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254908789.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [A Policy-as-Code Framework for CRA and NIS2 Compliance Tracking: Design and Early Deployment in a National Public-Sector Pilot](<https://doi.org/10.48550/arxiv.2612.33848>)

- **OpenAlex:** [https://openalex.org/W7253988223](<https://openalex.org/W7253988223>)
- **DOI:** [https://doi.org/10.48550/arxiv.2612.33848](<https://doi.org/10.48550/arxiv.2612.33848>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** arXiv; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-21; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> A Policy-as-Code Framework for CRA and NIS2 Compliance Tracking: Design and Early Deployment in a National Public-Sector Pilot

Matched phrase(s): NIS2. Quote SHA-256: `d2e3b863991b637e8d9a7513e75c205c4b79d31cb19d611ae01d58d316b8471e`; field SHA-256: `d2e3b863991b637e8d9a7513e75c205c4b79d31cb19d611ae01d58d316b8471e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The Cyber Resilience Act (CRA) and the NIS2 Directive impose overlapping obligations on product manufacturers and on essential and important entities, including public administrations, across the European Union.

Matched phrase(s): NIS2. Quote SHA-256: `c671a01e7cdd8cdedb2729d66a13c520b283a1fc979d4263d500dda32ab06546`; field SHA-256: `c01ee76f157a5ca57737bf0f6522e949b2e594dc691d4979c3002c63e85a7a69`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The catalogue decomposes the CRA and NIS2 into atomic requirements and maps them to ISO/IEC 27001 controls where possible.

Matched phrase(s): NIS2. Quote SHA-256: `2a6ba682d1b71b06e03062f27654614ae9da1416bb2724ae792dc4c8b7efbe56`; field SHA-256: `c01ee76f157a5ca57737bf0f6522e949b2e594dc691d4979c3002c63e85a7a69`.

**Access routes:**

- [Advertised landing page](<https://arxiv.org/abs/2612.33848>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://arxiv.org/pdf/2612.33848>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253988223.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253988223.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The Impact of CBAM on the International Competitiveness of Manufacturing Across Countries: Evidence from the Global Input-Output Price Model](<https://doi.org/10.1177/01956574261512982>)

- **OpenAlex:** [https://openalex.org/W7253640585](<https://openalex.org/W7253640585>)
- **DOI:** [https://doi.org/10.1177/01956574261512982](<https://doi.org/10.1177/01956574261512982>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** The Energy Journal; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-20; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Impact of CBAM on the International Competitiveness of Manufacturing Across Countries: Evidence from the Global Input-Output Price Model

Matched phrase(s): CBAM. Quote SHA-256: `aa6a0c4a315c3cc66b53b3c49e32b1304d419ba090316aaef684fa0ee0436f77`; field SHA-256: `aa6a0c4a315c3cc66b53b3c49e32b1304d419ba090316aaef684fa0ee0436f77`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> By raising carbon-related costs on imports, the European Union’s Carbon Border Adjustment Mechanism (CBAM) may raise carbon-related costs and reshape the international competitiveness of manufacturing across countries.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `c3446fc34c673b8c7048b79fcc3ad6ccac5db85649b1ce5ca4f1975a41423e01`; field SHA-256: `fbb171e0982a9311fe1360bba2a36904ddc95f75afba8b7963afee25e12c626e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper employs the global input-output price model and structural decomposition analysis approach to explore the impact mechanisms of the CBAM on the international competitiveness of manufacturing in forty-four countries.

Matched phrase(s): CBAM. Quote SHA-256: `162f53dc7ecbceac368cc8be37554c0f0c5da512d825141506ebe1cbff2bf9d3`; field SHA-256: `fbb171e0982a9311fe1360bba2a36904ddc95f75afba8b7963afee25e12c626e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The results show that: (1) The CBAM does not necessarily strengthen EU manufacturing.

Matched phrase(s): CBAM. Quote SHA-256: `139c344c7f2cc29cd735e50b524ba3d9e677a545dbf8631c4ac4ef90daa1611a`; field SHA-256: `fbb171e0982a9311fe1360bba2a36904ddc95f75afba8b7963afee25e12c626e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Due to the influence of global value chains, it weakens several EU manufacturing sectors such as “Machinery and Equipment,” with stronger impacts when steel- and aluminum-intensive downstream products are included. (2) The changes in the international competitiveness of manufacturing induced by the CBAM are mainly driven by the domestic value-added rate effect and industrial linkage effect of other economies. (3) Compared with the Critical Raw Materials Act, the CBAM offers weaker protection for EU manufacturing and may even weaken it.

Matched phrase(s): CBAM. Quote SHA-256: `b7952e6afe60fdc1ffaf1b0ced5a6203ed81610bce36cc3e582e4a40db3aad12`; field SHA-256: `fbb171e0982a9311fe1360bba2a36904ddc95f75afba8b7963afee25e12c626e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1177/01956574261512982>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [European Union: The AI Act's Workplace Provision](<https://doi.org/10.4324/9781003753230-5>)

- **OpenAlex:** [https://openalex.org/W7252825403](<https://openalex.org/W7252825403>)
- **DOI:** [https://doi.org/10.4324/9781003753230-5](<https://doi.org/10.4324/9781003753230-5>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Productivity Press eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-19; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> European Union: The AI Act's Workplace Provision

Matched phrase(s): AI Act. Quote SHA-256: `aa578319037e46cbacd643d802ae1e44994f257bbc5ab3a9e0c631a982060006`; field SHA-256: `aa578319037e46cbacd643d802ae1e44994f257bbc5ab3a9e0c631a982060006`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.4324/9781003753230-5>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Value Proposition And Sustainability Of The SUSTAIN-HTA Horizon Europe Project](<https://doi.org/10.1017/s026646232610734x>)

- **OpenAlex:** [https://openalex.org/W7252843515](<https://openalex.org/W7252843515>)
- **DOI:** [https://doi.org/10.1017/s026646232610734x](<https://doi.org/10.1017/s026646232610734x>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Journal of Technology Assessment in Health Care; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_horizon (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Value Proposition And Sustainability Of The SUSTAIN-HTA Horizon Europe Project

Matched phrase(s): Horizon Europe. Quote SHA-256: `b84da2f07f4c377b0a31d7e44199b53e3e91a0f4cee0c813963703529c2722e6`; field SHA-256: `b84da2f07f4c377b0a31d7e44199b53e3e91a0f4cee0c813963703529c2722e6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Introduction SUSTAIN-HTA is a Horizon Europe Coordination and Support Action with an objective of capacity building for health technology assessment (HTA) bodies, fostering the uptake of new methods, and promoting cooperation between HTA bodies, academia, and other stakeholders.

Matched phrase(s): Horizon Europe. Quote SHA-256: `1ad3fd0b992e61e45e5c1730a0c79897b798d69f4babb4c6525e9515251d9fa7`; field SHA-256: `fc689902d135a3814b4c35e745f17ca7995198367570028f72e0c0efcd52f098`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1017/s026646232610734x>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.cambridge.org/core/services/aop-cambridge-core/content/view/99273D68C7F987192A5713528A569C11/S026646232610734Xa.pdf/div-class-title-pp118-value-proposition-and-sustainability-of-the-sustain-hta-horizon-europe-project-div.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252843515.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252843515.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The Role and Status of Human Oversight of Artificial Intelligence in Light of the EU AI Act](<https://doi.org/10.69760/portuni.26120012>)

- **OpenAlex:** [https://openalex.org/W7253633677](<https://openalex.org/W7253633677>)
- **DOI:** [https://doi.org/10.69760/portuni.26120012](<https://doi.org/10.69760/portuni.26120012>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Porta Universorum; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Role and Status of Human Oversight of Artificial Intelligence in Light of the EU AI Act

Matched phrase(s): AI Act. Quote SHA-256: `8a26dd2fe5037d60a9ba290f073da93e6b332f20bbd5b4f6dd552663e63cdaf9`; field SHA-256: `8a26dd2fe5037d60a9ba290f073da93e6b332f20bbd5b4f6dd552663e63cdaf9`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.69760/portuni.26120012>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://egarp.lt/index.php/JPURM/article/download/856/800>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253633677.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253633677.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Reviews on Trial: How HolidayCheck Decides What Travellers Read – Rules, Verification, Ratings, Case Law and the Digital Services Act: An Independent, Source-Based Investigation](<https://doi.org/10.5281/zenodo.25379718>)

- **OpenAlex:** [https://openalex.org/W7252926223](<https://openalex.org/W7252926223>)
- **DOI:** [https://doi.org/10.5281/zenodo.25379718](<https://doi.org/10.5281/zenodo.25379718>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Reviews on Trial: How HolidayCheck Decides What Travellers Read – Rules, Verification, Ratings, Case Law and the Digital Services Act: An Independent, Source-Based Investigation

Matched phrase(s): Digital Services Act. Quote SHA-256: `2c30d4413002abfeb2de43b684da42de32660a8cc9385fd339f8b03883ef333e`; field SHA-256: `2c30d4413002abfeb2de43b684da42de32660a8cc9385fd339f8b03883ef333e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It follows the platform through its own terms and guidelines, German court decisions, consumer and data-protection law, and public data under the EU Digital Services Act (DSA).

Matched phrase(s): Digital Services Act. Quote SHA-256: `6c4d78e037da91e9996f2ecc737e7646555775dfa7d76ed0bb955e7f5a801a87`; field SHA-256: `d31c9c2ef53e6f29474945c5461875929175a15265611a15aaca79d82f5cdc41`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25379718>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25379719/files/Reviews_on_Trial_HolidayCheck_GrigoriosTsinaforniotis.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25379719>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252926223.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252926223.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Record-keeping as a design problem: An event architecture for EU AI act article 12 in AI decision systems](<https://doi.org/10.1016/j.array.2026.101678>)

- **OpenAlex:** [https://openalex.org/W7212367826](<https://openalex.org/W7212367826>)
- **DOI:** [https://doi.org/10.1016/j.array.2026.101678](<https://doi.org/10.1016/j.array.2026.101678>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Array; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Record-keeping as a design problem: An event architecture for EU AI act article 12 in AI decision systems

Matched phrase(s): AI Act. Quote SHA-256: `c3abe910b7b241dc9dcb6867fb207b3589f79041ec3fbb9cc898e1acc937178a`; field SHA-256: `c3abe910b7b241dc9dcb6867fb207b3589f79041ec3fbb9cc898e1acc937178a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> : Article 12 of the EU AI Act requires high-risk AI systems to allow automatic recording of events, but does not say what an event is or how a record is ordered, versioned and kept resolvable: four choices that decide its evidentiary weight.

Matched phrase(s): AI Act. Quote SHA-256: `b470adefdbb020c5902ac1b95b77eec2548e72fd438e5425633d3b19a7fe39ec`; field SHA-256: `06a80b5ad46b8233acff23c9d63467e2be12a701911c3e3630a8ccc189e16ee4`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.array.2026.101678>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.2139/ssrn.7450653>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://papers.ssrn.com/sol3/Delivery.cfm/db05cd43-07fc-4e3d-90b5-2a1b034d9226-MECA.pdf?abstractid=7450653&mirid=1>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7212367826.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7212367826.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Platform Liability for Copyright Infringement in EU Law: Reconstructing the Relationship Between Article 17 CDSM and the Digital Services Act](<https://doi.org/10.69695/ias.2026.4.04>)

- **OpenAlex:** [https://openalex.org/W7252889502](<https://openalex.org/W7252889502>)
- **DOI:** [https://doi.org/10.69695/ias.2026.4.04](<https://doi.org/10.69695/ias.2026.4.04>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Iustum Aequum Salutare; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Platform Liability for Copyright Infringement in EU Law: Reconstructing the Relationship Between Article 17 CDSM and the Digital Services Act

Matched phrase(s): Digital Services Act. Quote SHA-256: `0a747411670bf5a25a1b3ea8006d3d9f8d4564169034d75f80c99d23665e69ca`; field SHA-256: `0a747411670bf5a25a1b3ea8006d3d9f8d4564169034d75f80c99d23665e69ca`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The Digital Services Act, by contrast, supplies the horizontal procedural framework that structures notice and action, reasons-giving, complaint handling, trusted-flagger treatment, interface fairness, recommender transparency, and systemic-risk governance.

Matched phrase(s): Digital Services Act. Quote SHA-256: `ea4dc4c4243a752e43bd5bd330f9e13948021c56adfae25ab534ef647f20f9d8`; field SHA-256: `c47bf2a1e9ff79b6cf53721138908f47d305c8f5e83e90d3d15f7f1d5cea5c02`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.69695/ias.2026.4.04>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://ojs.mtak.hu/index.php/ias/article/download/23432/22354>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://ojs.mtak.hu/index.php/ias/article/view/23432>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252889502.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252889502.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Inference beyond Model Classes: Actuarial Workflows under the EU AI Act](<https://doi.org/10.48550/arxiv.2612.30956>)

- **OpenAlex:** [https://openalex.org/W7253895046](<https://openalex.org/W7253895046>)
- **DOI:** [https://doi.org/10.48550/arxiv.2612.30956](<https://doi.org/10.48550/arxiv.2612.30956>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** arXiv; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Inference beyond Model Classes: Actuarial Workflows under the EU AI Act

Matched phrase(s): AI Act. Quote SHA-256: `357aca31f1062985204272d7980683e8ecae119a0bddb0b2785d33439ee5ea37`; field SHA-256: `357aca31f1062985204272d7980683e8ecae119a0bddb0b2785d33439ee5ea37`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU AI Act's definition of an artificial intelligence (AI) system raises questions across sectors about the regulatory treatment of established statistical methods.

Matched phrase(s): AI Act. Quote SHA-256: `b7655a884214332685e744eb5757277c19dea40fd2557cd3bddc5c91db5e9526`; field SHA-256: `b65440003a88aa1568984af5e68b13cae0433b48a52684b89e63c626df0eff48`.

**Access routes:**

- [Advertised landing page](<https://arxiv.org/abs/2612.30956>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://arxiv.org/pdf/2612.30956>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253895046.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253895046.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [From policy to practice: a behaviour-analytic study of the EU AI Act in higher education](<https://doi.org/10.3389/feduc.2026.2015408>)

- **OpenAlex:** [https://openalex.org/W7252817963](<https://openalex.org/W7252817963>)
- **DOI:** [https://doi.org/10.3389/feduc.2026.2015408](<https://doi.org/10.3389/feduc.2026.2015408>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Frontiers in Education; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> From policy to practice: a behaviour-analytic study of the EU AI Act in higher education

Matched phrase(s): AI Act. Quote SHA-256: `5db9925fc12e3156172601ff55f9e1741a7bbe6e5e335a3fa08fca9188d0ce90`; field SHA-256: `5db9925fc12e3156172601ff55f9e1741a7bbe6e5e335a3fa08fca9188d0ce90`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3389/feduc.2026.2015408>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.2015408/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://hdl.handle.net/11250/5614165>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252817963.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252817963.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Foresight without trends: How marketing practitioners reject and replace formal forecasting](<https://doi.org/10.1016/j.futures.2026.103993>)

- **OpenAlex:** [https://openalex.org/W7252712601](<https://openalex.org/W7252712601>)
- **DOI:** [https://doi.org/10.1016/j.futures.2026.103993](<https://doi.org/10.1016/j.futures.2026.103993>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Futures; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_foresight (Research and foresight).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Foresight without trends: How marketing practitioners reject and replace formal forecasting

Matched phrase(s): foresight. Quote SHA-256: `bda9deb4890ef32cfe4097a8b394ea460516698a91000b064fd2315e16a2d2bd`; field SHA-256: `bda9deb4890ef32cfe4097a8b394ea460516698a91000b064fd2315e16a2d2bd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Yet most of them refuse the vocabulary, models, and knowledge claims of formal futures studies.

Matched phrase(s): futures studies. Quote SHA-256: `d37a0169f8acc37254bba739604f0c866e179f1e9790efb62a7a9305a25f8bad`; field SHA-256: `c26904ee5d17ca529565fe1f70fa1a99b70d6410eb069bd4c0e0eb48b5836d07`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper contributes an empirical case of foresight practiced under deliberate erasure of the futures label, the concepts of the inverted legitimation strategy and foresight without trends, and a reflexive lesson for futures studies about the conditions under which its words are believed.

Matched phrase(s): foresight, futures studies. Quote SHA-256: `6d744a26e41f8f76e821ac4ef95ceca7b39d9fb28c7c01124dc4ceb7aa0ee15e`; field SHA-256: `c26904ee5d17ca529565fe1f70fa1a99b70d6410eb069bd4c0e0eb48b5836d07`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Drawing on fifteen interviews with agency- and brand-side practitioners in Sweden, the paper documents that refusal and argues against reading it as a deficit.

Matched phrase(s): Sweden. Quote SHA-256: `9ca2d934ca9e8e145a6750d868348db778ca912200f8593d6e60fa248792f6c3`; field SHA-256: `c26904ee5d17ca529565fe1f70fa1a99b70d6410eb069bd4c0e0eb48b5836d07`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.futures.2026.103993>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.sciencedirect.com/science/article/pii/S0016328726002351/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252712601.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252712601.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [European Peace Facility: Council adopts €20 million package to support the Army of the Republic of North Macedonia](<https://www.consilium.europa.eu/en/press/press-releases/2026/12/18/european-peace-facility-council-adopts-20-million-package-to-support-the-army-of-the-republic-of-north-macedonia/>)

- **Publisher:** Council of the European Union; **source ID:** `council_press`.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_title`; field: `title`; all required groups in this quote: `True`.**

> European Peace Facility: Council adopts €20 million package to support the Army of the Republic of North Macedonia

Matched phrase(s): European Peace Facility. Quote SHA-256: `080464e2c0cf1b0ebdf1937b760d19b475f925efd12bd5927132a94361b690d3`; field SHA-256: `080464e2c0cf1b0ebdf1937b760d19b475f925efd12bd5927132a94361b690d3`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> Today the Council adopted the fourth bilateral assistance measure under the European Peace Facility (EPF) to strengthen the operational readiness of the army of the Republic of North Macedonia.

Matched phrase(s): European Peace Facility. Quote SHA-256: `96b0a5612e85a64110a1cd3bcc8058d0e5601f5da6176dd4b70eab4ff5988624`; field SHA-256: `96b0a5612e85a64110a1cd3bcc8058d0e5601f5da6176dd4b70eab4ff5988624`.

### [Enlargement: EU opens accession negotiations with Ukraine on the remaining two clusters](<https://www.consilium.europa.eu/en/press/press-releases/2026/12/18/enlargement-eu-opens-accession-negotiations-with-ukraine-on-the-remaining-two-clusters/>)

- **Publisher:** Council of the European Union; **source ID:** `council_press`.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** enlargement (Enlargement and external action).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_title`; field: `title`; all required groups in this quote: `True`.**

> Enlargement: EU opens accession negotiations with Ukraine on the remaining two clusters

Matched phrase(s): accession negotiations. Quote SHA-256: `49c2046b4cefe3e30673077e2a120ec87bdc10fb35e4d6d590d4cea00b5b3ca4`; field SHA-256: `49c2046b4cefe3e30673077e2a120ec87bdc10fb35e4d6d590d4cea00b5b3ca4`.

### [Enlargement: EU and Albania provisionally close negotiations on trans-European networks](<https://www.consilium.europa.eu/en/press/press-releases/2026/12/18/enlargement-eu-and-albania-provisionally-close-negotiations-on-trans-european-networks/>)

- **Publisher:** Council of the European Union; **source ID:** `council_press`.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** enlargement (Enlargement and external action).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The EU and Albania provisionally closed accession negotiations on trans-European networks (chapter 21).

Matched phrase(s): accession negotiations. Quote SHA-256: `de3b9c61fc92874e25a58e7e0cf91f46cc82b99d631dfe63b7a764d0b0752595`; field SHA-256: `de3b9c61fc92874e25a58e7e0cf91f46cc82b99d631dfe63b7a764d0b0752595`.

### [ETS–CBAM Compliance Costs and Decarbonisation Pathways: A Monte Carlo Analysis of China’s Cement Industry — Cement Compliance Cost Pathways](<https://doi.org/10.1051/e3sconf/202676801015>)

- **OpenAlex:** [https://openalex.org/W7252891890](<https://openalex.org/W7252891890>)
- **DOI:** [https://doi.org/10.1051/e3sconf/202676801015](<https://doi.org/10.1051/e3sconf/202676801015>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** E3S Web of Conferences; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> ETS–CBAM Compliance Costs and Decarbonisation Pathways: A Monte Carlo Analysis of China’s Cement Industry — Cement Compliance Cost Pathways

Matched phrase(s): CBAM. Quote SHA-256: `9794e09a9457661f8e18f0a7665174023d99c29eba511b326796d70ae73c0443`; field SHA-256: `9794e09a9457661f8e18f0a7665174023d99c29eba511b326796d70ae73c0443`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> China’s cement sector faces simultaneous pressure from the national emissions trading system (ETS) and the European Union Carbon Border Adjustment Mechanism (CBAM), yet existing studies treat these instruments in isolation and assume homogeneous enterprise responses.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism, Emissions Trading System. Quote SHA-256: `5dcb5dceca9708b528daea5b756c0ab9d3803632aedff1148324d00762ab50d5`; field SHA-256: `9d3d5a1d00230a5c185e144949b15e52c5cb37e09ad3b66f28ba2ca029ee5a7f`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1051/e3sconf/202676801015>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [DOCTRINAL MODULE X. THE "INSOLVENZ-AI BIAS" CONCEPT: LEGAL CHALLENGE TO ALGORITHMIC DISTORTIONS OF AUTOMATED AI AUDITORS IN BULK DAMAGES RECOVERY UNDER THE EU AI ACT.](<https://doi.org/10.5281/zenodo.25398977>)

- **OpenAlex:** [https://openalex.org/W7252949980](<https://openalex.org/W7252949980>)
- **DOI:** [https://doi.org/10.5281/zenodo.25398977](<https://doi.org/10.5281/zenodo.25398977>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> THE "INSOLVENZ-AI BIAS" CONCEPT: LEGAL CHALLENGE TO ALGORITHMIC DISTORTIONS OF AUTOMATED AI AUDITORS IN BULK DAMAGES RECOVERY UNDER THE EU AI ACT.

Matched phrase(s): AI Act. Quote SHA-256: `f07eed0ce4d4dc42541ba28e7667c03106f69e78996efa6399e59abc78df539a`; field SHA-256: `dd58dae8bf4bc460d4aa7dc07e79b13a04b29b6588570c1e9037f64b9c604a5d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25398977>); OpenAlex OA flag: yes; license: cc-by-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25398978/files/green%20fox39(10).pdf>); OpenAlex OA flag: yes; license: cc-by-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25398978>); OpenAlex OA flag: yes; license: cc-by-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252949980.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252949980.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Polluting more or measuring less? Carbon-measurement capacity and hidden trade costs under the EU CBAM: the case of Vietnam](<https://doi.org/10.1108/jitlp-10-2026-0183>)

- **OpenAlex:** [https://openalex.org/W7252671600](<https://openalex.org/W7252671600>)
- **DOI:** [https://doi.org/10.1108/jitlp-10-2026-0183](<https://doi.org/10.1108/jitlp-10-2026-0183>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of International Trade Law and Policy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-17; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Carbon-measurement capacity and hidden trade costs under the EU CBAM: the case of Vietnam

Matched phrase(s): CBAM. Quote SHA-256: `7f6438ecd21e6ebbc8bf57ac3a7f6c4e182c30f4e8f0e03316e91a2741d16dc0`; field SHA-256: `0bb4a8bbde440c63e851e8c5abc3a4a0e298d6e7bc2f37d7d4402414696cf20e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It asks how differences in carbon-measurement and verification capacity can alter the emissions base recognised under the EU carbon border adjustment mechanism (CBAM).

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `863641fabc84a75c7d7f79909da31f9a5ed11cf449d3a9a90dfcc8277f6b7788`; field SHA-256: `f73777404da44caea8402bcabbd6a51cf73549a8e43ae9f9807f8778ff4acaa0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Design/methodology/approach The study combines a focused literature review, a law-and-economics framework, doctrinal analysis of the definitive CBAM rules and a scenario calibration for Vietnam.

Matched phrase(s): CBAM. Quote SHA-256: `3cca958e44eccab968eef63a348bea619fd87d8eb20d71f05a539ad9039485ff`; field SHA-256: `f73777404da44caea8402bcabbd6a51cf73549a8e43ae9f9807f8778ff4acaa0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> For Vietnam’s January–July 2026 CBAM-covered trade, a full-verification-coverage scenario produces a central mark-up-only wedge of approximately 333,700 Tonnes of carbon dioxide equivalent (tCO2e), concentrated overwhelmingly in iron and steel.

Matched phrase(s): CBAM. Quote SHA-256: `ee9c55d9a99215aff886bb4c9fc11d68529895d019e9c09ddaf0886b91a15bff`; field SHA-256: `f73777404da44caea8402bcabbd6a51cf73549a8e43ae9f9807f8778ff4acaa0`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1108/jitlp-10-2026-0183>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Chilling effects as systemic risks under the EU Digital Services Act](<https://doi.org/10.1080/13600869.2026.2776800>)

- **OpenAlex:** [https://openalex.org/W7252846859](<https://openalex.org/W7252846859>)
- **DOI:** [https://doi.org/10.1080/13600869.2026.2776800](<https://doi.org/10.1080/13600869.2026.2776800>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Review of Law Computers & Technology; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-17; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Chilling effects as systemic risks under the EU Digital Services Act

Matched phrase(s): Digital Services Act. Quote SHA-256: `df40d8b46ee52feaadd8b552281ac097e88b80f0414d8e3cb3ec6b92dbf03ee1`; field SHA-256: `df40d8b46ee52feaadd8b552281ac097e88b80f0414d8e3cb3ec6b92dbf03ee1`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Subsequently, we present an argument on why chilling effects on speech can constitute systemic risks under the 2022 EU Digital Services Act by connecting chilling effects to the design, functioning, and use of very large online platforms.

Matched phrase(s): Digital Services Act. Quote SHA-256: `386e2a5c30ff52f70a4731c15e99858d3bc3b5a504fcc34697fa953b598439ff`; field SHA-256: `0f2b9cda5edec14ba5b7c14fdf2b5b9fd1930398be515762fb802baecfa5e347`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1080/13600869.2026.2776800>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.tandfonline.com/doi/pdf/10.1080/13600869.2026.2776800?needAccess=true>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252846859.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252846859.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [When the State’s Data Centre Falls: Cyber Resilience Duties, Incident Accountability, and the Reconstruction of Indonesia’s Critical Information Infrastructure Law](<https://doi.org/10.66277/jltp.v1i2.202>)

- **OpenAlex:** [https://openalex.org/W7254916026](<https://openalex.org/W7254916026>)
- **DOI:** [https://doi.org/10.66277/jltp.v1i2.202](<https://doi.org/10.66277/jltp.v1i2.202>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Law and Technology Policy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-16; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> When the State’s Data Centre Falls: Cyber Resilience Duties, Incident Accountability, and the Reconstruction of Indonesia’s Critical Information Infrastructure Law

Matched phrase(s): cyber resilience. Quote SHA-256: `7b594899e1e0655c5dd054574ed5eece7181bbd2fc00face77bcfae81b1d7345`; field SHA-256: `7b594899e1e0655c5dd054574ed5eece7181bbd2fc00face77bcfae81b1d7345`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines how Indonesian law allocates cyber resilience duties and accountability for state-operated infrastructure, and what design the pending Cybersecurity and Resilience Bill (RUU KKS) should adopt.

Matched phrase(s): cyber resilience. Quote SHA-256: `96b009e47fa862a7fb91cb22f89fd114b0ba7846aca8ba60487e8acf1810c0ae`; field SHA-256: `d4d4764295ddc0b8d45fdedb497941f49be3400b12f277fe21a384b5c5a4fa9a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Using normative legal research with statute, conceptual, case, and comparative approaches, it analyses Indonesian law against the European Union’s NIS2 Directive, Singapore’s Cybersecurity Act, and Australia’s critical infrastructure and cyber security statutes, drawing on the economics of cybersecurity, responsive regulation, and public accountability theory.

Matched phrase(s): European Union. Quote SHA-256: `a5aa8646cb5b05a01aef5c8baace92dbad97c8fc98f081c31b418922e78e594d`; field SHA-256: `d4d4764295ddc0b8d45fdedb497941f49be3400b12f277fe21a384b5c5a4fa9a`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.66277/jltp.v1i2.202>); OpenAlex OA flag: yes; license: cc-by-sa; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://e-journal.anharhariz.org/index.php/jltp/article/download/202/26>); OpenAlex OA flag: yes; license: cc-by-sa; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254916026.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254916026.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Implementing the EU AI Act and ethical guidelines in school STEM education: policy recommendations for pre-service teacher training](<https://doi.org/10.5281/zenodo.25279716>)

- **OpenAlex:** [https://openalex.org/W7252614386](<https://openalex.org/W7252614386>)
- **DOI:** [https://doi.org/10.5281/zenodo.25279716](<https://doi.org/10.5281/zenodo.25279716>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-16; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Implementing the EU AI Act and ethical guidelines in school STEM education: policy recommendations for pre-service teacher training

Matched phrase(s): AI Act. Quote SHA-256: `b90f74062247b796ec5991d251568307842dcf845b693b7cfe064f411b9f1724`; field SHA-256: `b90f74062247b796ec5991d251568307842dcf845b693b7cfe064f411b9f1724`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This policy brief examines how European Union artificial intelligence regulations and ethical guidance—specifically the EU AI Act (Regulation (EU) 2024/1689, as amended by Regulation (EU) 2026/1744), the GDPR, the European Commission's Ethical Guidelines for Educators (2022, 2026), DigCompEdu, and the European Schools Framework for Generative AI (2025)—apply to school STEM education and initial teacher training.

Matched phrase(s): AI Act. Quote SHA-256: `f6fb0a80d86269e87ccea23d3e4461413454c649e92a951c13d010fb6fe8aa5d`; field SHA-256: `1617436bb1ea1febd96f9f5c4e3f00cda0a2c2b54b88f0bc73ffbbc19015e513`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Based on a documentary review of eight 2026 Bachelor's and Master's teacher-training programmes (in mathematics, informatics, physics, biology, and natural sciences) at the Faculty of Natural and Physical and Mathematical Education, Oleksandr Dovzhenko Hlukhiv National Pedagogical University (Ukraine), the brief identifies key curriculum gaps: while two programmes mention AI in competences and only one links it to a learning outcome, none explicitly references the AI Act, GDPR, or DigCompEdu.

Matched phrase(s): AI Act. Quote SHA-256: `8b18affff946ebda71901fe9df31bb2ab1bacc7e56858e53c0301b0e84715029`; field SHA-256: `1617436bb1ea1febd96f9f5c4e3f00cda0a2c2b54b88f0bc73ffbbc19015e513`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25279717>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25279717/files/EU-AISTEM_Policy_Brief_EU_AI_Act_STEM_Teacher_Training_improved.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25279716>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252614386.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252614386.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Building foresight competency in pre-service teachers: designing relevant education for uncertain futures](<https://doi.org/10.14324/ijdegl.18.2.02>)

- **OpenAlex:** [https://openalex.org/W7252692685](<https://openalex.org/W7252692685>)
- **DOI:** [https://doi.org/10.14324/ijdegl.18.2.02](<https://doi.org/10.14324/ijdegl.18.2.02>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Journal of Development Education and Global Learning; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-16; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_foresight (Research and foresight).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Building foresight competency in pre-service teachers: designing relevant education for uncertain futures

Matched phrase(s): foresight. Quote SHA-256: `88ac4ad4e918b0428eb79bdef7724e5aefdb160a567b6b83be8802613574dd04`; field SHA-256: `88ac4ad4e918b0428eb79bdef7724e5aefdb160a567b6b83be8802613574dd04`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines how foresight competency, understood as the capacity to anticipate change, imagine multiple possible futures and translate anticipatory insight into present action, can be cultivated through imaginative and reflective pedagogies in pre-service teacher education.

Matched phrase(s): foresight. Quote SHA-256: `bb452e1db5679e87dea2112e469517707e93277ed03fb5d58393c0ec885b2b14`; field SHA-256: `2f1169795da47cbd8c52f3b3ce4d83662efde7ef48b3a699519254f56f81557e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A foresight workshop was implemented in programmes in India and Finland, where participants engaged in futures-oriented activities, science-fiction prototyping and dialogic reflection to imagine alternative schooling scenarios for 2040.

Matched phrase(s): foresight. Quote SHA-256: `81eed69d448de52515e2d78b036521eafb3539c3842818d9a6a08a06881a08b2`; field SHA-256: `2f1169795da47cbd8c52f3b3ce4d83662efde7ef48b3a699519254f56f81557e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Together, these patterns illuminate how foresight competency can be enacted through anticipatory sense-making, ethical judgement, imaginative engagement and intentional action.

Matched phrase(s): foresight. Quote SHA-256: `8a3e84a99e0bb938961c5d18697674ba7cf2bd7838787d2ba5de59090167181f`; field SHA-256: `2f1169795da47cbd8c52f3b3ce4d83662efde7ef48b3a699519254f56f81557e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Embedding futures literacy and foresight practices in teacher education can strengthen educators’ capacity to engage with uncertainty and position teachers as initiative-taking designers of humane educational futures.

Matched phrase(s): foresight. Quote SHA-256: `f37f1547b992ece9620464b2a5dd2d885f2e0ceee12cde52c332df8f55897ba9`; field SHA-256: `2f1169795da47cbd8c52f3b3ce4d83662efde7ef48b3a699519254f56f81557e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.14324/ijdegl.18.2.02>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Supply Chain Adjustment Strategies and Performance of High-Energy-Consumption Export Enterprises under CBAM Pressure](<https://doi.org/10.54254/2754-1169/2026.40084>)

- **OpenAlex:** [https://openalex.org/W7252391240](<https://openalex.org/W7252391240>)
- **DOI:** [https://doi.org/10.54254/2754-1169/2026.40084](<https://doi.org/10.54254/2754-1169/2026.40084>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Advances in Economics, Management and Political Sciences; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-15; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Supply Chain Adjustment Strategies and Performance of High-Energy-Consumption Export Enterprises under CBAM Pressure

Matched phrase(s): CBAM. Quote SHA-256: `6977394c55dc9c2db75a6058e64708e04f09e98f9abecb8afe81a8d0b225a55f`; field SHA-256: `6977394c55dc9c2db75a6058e64708e04f09e98f9abecb8afe81a8d0b225a55f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Against the backdrop of the implementation of the EU Carbon Border Adjustment Mechanism (CBAM), Chinese high energy consuming export enterprises such as steel, aluminum, cement, and fertilizers are facing multiple impacts including carbon tariff costs, carbon compliance, and international market competition.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `41196d40f5d6799914920056e2ce8d9f3dbcf35a04034680fefc37206e2bfb67`; field SHA-256: `b466ad924ea4bf16771b7820ce83eb9524ed0b86cb16b693ce6ffa1330d1dd6a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article uses literature review and mechanism analysis methods to identify the cost, compliance, and market triple forcing mechanisms of CBAM on enterprise supply chains.

Matched phrase(s): CBAM. Quote SHA-256: `4e0ee3510d4f15875381ecc925872c6a9b3d198c8c12ddc50bcf93245c0d2125`; field SHA-256: `b466ad924ea4bf16771b7820ce83eb9524ed0b86cb16b693ce6ffa1330d1dd6a`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.54254/2754-1169/2026.40084>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Psychometric Networks and Latent Profiles of Job Crafting: A Reproducible Data-to-Publication Workflow Using the European Open Science Cloud EU Node](<https://doi.org/10.31234/9xnh9>)

- **OpenAlex:** [https://openalex.org/W7252430027](<https://openalex.org/W7252430027>)
- **DOI:** [https://doi.org/10.31234/9xnh9](<https://doi.org/10.31234/9xnh9>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-15; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Psychometric Networks and Latent Profiles of Job Crafting: A Reproducible Data-to-Publication Workflow Using the European Open Science Cloud EU Node

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `44a0b6bc559e80513f99d6ec57c8975c3e63b597a8994ba29355de59c46902c5`; field SHA-256: `44a0b6bc559e80513f99d6ec57c8975c3e63b597a8994ba29355de59c46902c5`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Introduction: We introduce a reproducible data-to-publication workflow for open science in work and organizational psychology.

Matched phrase(s): open science. Quote SHA-256: `3b6a9afb5e180fb6d2ddd59d2c456f5322d9a94c07b24f7af93d1e1b666da2bd`; field SHA-256: `22cbdaa1447a568c97d0fe3916914d85d5d36633e81d38621378dbe854a14669`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> FlexyFlow and AxelF provide a practical example of open science in work and organizational psychology.

Matched phrase(s): open science. Quote SHA-256: `fb0831665ad9fc8f00fb20bc2d95feab35d60b4148e90a0e22af2f1b2934b505`; field SHA-256: `22cbdaa1447a568c97d0fe3916914d85d5d36633e81d38621378dbe854a14669`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.31234/9xnh9>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.psyarxiv.org/files/eb44f8494d8dea8aa16ef59b08d1f1ec047a9fc9fb582d0e42370529789070e3/manuscript.pdf>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.31234/9xnh9_v1>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252430027.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252430027.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Press release - Simplifying obligations on packaging waste management for small producers](<https://www.europarl.europa.eu/news/en/press-room/20261210IPR49334/>)

- **Publisher:** European Parliament; **source ID:** `parliament_press`.
- **Published:** 2026-12-15; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> On Tuesday, MEPs approved exemptions from packaging waste authorised representative rules to benefit small operators within the EU single market.

Matched phrase(s): Single Market. Quote SHA-256: `d430ea7c1707911813ebe70987a3171daf9c09fcd1a67e89def9cad2152e6b58`; field SHA-256: `bd960692d2529f7a8e91c394318809f3e22a5917174df58417b5b875496da7af`.

### [Constructing the Risks of AI Regulation: Russian Media Discourse on the EU AI Act](<https://doi.org/10.22363/2312-9220-2026-31-2-420-431>)

- **OpenAlex:** [https://openalex.org/W7167269281](<https://openalex.org/W7167269281>)
- **DOI:** [https://doi.org/10.22363/2312-9220-2026-31-2-420-431](<https://doi.org/10.22363/2312-9220-2026-31-2-420-431>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** RUDN Journal of Studies in Literature and Journalism; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-15; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Constructing the Risks of AI Regulation: Russian Media Discourse on the EU AI Act

Matched phrase(s): AI Act. Quote SHA-256: `980240214b767ce4f9523fb23cc9af39ab584dcbcfecadb339dc169a73fb8eb2`; field SHA-256: `980240214b767ce4f9523fb23cc9af39ab584dcbcfecadb339dc169a73fb8eb2`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Based on Russian media coverage of one of the stages in the adoption of the EU AI Act in June 2023, it analyzes the interpretive flexibility of technology - a situation in which a technology has not yet acquired a fixed evaluation, and this evaluation is being shaped through negotiations.

Matched phrase(s): AI Act. Quote SHA-256: `4be5551e97b7acda793ec51a1af43fbe86d4920cecaed22347544da7edeee54f`; field SHA-256: `00549a51e6c01a0d4c4a9f74e7db12b62ba1c4a46b02f6252d050aa28ae65f32`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.22363/2312-9220-2026-31-2-420-431>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journals.rudn.ru/literary-criticism/article/download/50984/27206>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/e25921abfcd14b4ab91f9d47c2e0c5d2>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7167269281.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7167269281.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [University Generative AI Policies under the EU AI Act: A Comparative Document](<https://doi.org/10.5281/zenodo.25212253>)

- **OpenAlex:** [https://openalex.org/W7252059761](<https://openalex.org/W7252059761>)
- **DOI:** [https://doi.org/10.5281/zenodo.25212253](<https://doi.org/10.5281/zenodo.25212253>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-14; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> University Generative AI Policies under the EU AI Act: A Comparative Document

Matched phrase(s): AI Act. Quote SHA-256: `436acb555010527a281bf993ed470c71f45d836f1230ce773d3a94504a0c1607`; field SHA-256: `436acb555010527a281bf993ed470c71f45d836f1230ce773d3a94504a0c1607`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25212253>); OpenAlex OA flag: no; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Press release - Fisheries Committee insists on future EU budget support for small-scale fishing](<https://www.europarl.europa.eu/news/en/press-room/20261123IPR49036/>)

- **Publisher:** European Parliament; **source ID:** `parliament_press`.
- **Published:** 2026-12-14; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** money_eu_budget (Money and budget).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_title`; field: `title`; all required groups in this quote: `True`.**

> Press release - Fisheries Committee insists on future EU budget support for small-scale fishing

Matched phrase(s): EU budget. Quote SHA-256: `68bdec9627d6953e37f1740b266b1145403dc4920c1c05442b0ee4506798d445`; field SHA-256: `68bdec9627d6953e37f1740b266b1145403dc4920c1c05442b0ee4506798d445`.

### [Future research careers : today's choices for tomorrow's science : final report](<https://doi.org/10.2777/2094394>)

- **OpenAlex:** [https://openalex.org/W7247612655](<https://openalex.org/W7247612655>)
- **DOI:** [https://doi.org/10.2777/2094394](<https://doi.org/10.2777/2094394>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** UTUPub (University of Turku); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-14; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_careers (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Future research careers : today's choices for tomorrow's science : final report

Matched phrase(s): research careers. Quote SHA-256: `05dce0494eae249e5ed8e05c6d290e5fa037ce847123ec644bfa7b6bf055686e`; field SHA-256: `05dce0494eae249e5ed8e05c6d290e5fa037ce847123ec644bfa7b6bf055686e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Therefore, ensuring attractive, sustainable and well-functioning research careers is an important condition for the development of a strong European Research Area (ERA) and for Europe’s ability to attract, develop and retain research talent in an increasingly competitive global environment.

Matched phrase(s): research careers. Quote SHA-256: `c144db8067e3ec0b4e5937a588f1692f7c3027354fe9003af10971c9dfaf1c05`; field SHA-256: `4958893fd9dedb127e5a8c032f476f29acc72f339f8e37a2e6882117c39705fd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Its objective is to identify the main trends and challenges likely to shape researchers’ careers towards 2040, examine how the European research workforce could evolve under different conditions, and identify policy pathways and governance approaches that could help Europe move towards a desirable future.

Matched phrase(s): research workforce. Quote SHA-256: `39a93ca070928efc301704bd47bae2aa0c16022f5f4f020cdf1ba2f93d145bd0`; field SHA-256: `4958893fd9dedb127e5a8c032f476f29acc72f339f8e37a2e6882117c39705fd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It first examines the long-term trends and weak signals shaping Europe’s research workforce, including changes in career structures and working conditions, skills and mobility, research assessment and funding, AI, demographic developments, geopolitical change, trust in science and inequalities within the European research system.

Matched phrase(s): research workforce. Quote SHA-256: `f90bafca83a7c6fd0fd93eaa14deb8a18c59d3c3bd15647ab1f7119b30f2d573`; field SHA-256: `4958893fd9dedb127e5a8c032f476f29acc72f339f8e37a2e6882117c39705fd`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.2777/2094394>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://data.europa.eu/doi/10.2777/2094394>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.utupub.fi/bitstreams/39015640-1c2b-45c5-a161-58deb9c56549/download>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7247612655.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7247612655.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Constructing Green Security: REPowerEU and the Securitization of EU Energy Transition Discourse](<https://doi.org/10.1177/17480485261511809>)

- **OpenAlex:** [https://openalex.org/W7251925412](<https://openalex.org/W7251925412>)
- **DOI:** [https://doi.org/10.1177/17480485261511809](<https://doi.org/10.1177/17480485261511809>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Communication Gazette; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-14; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Constructing Green Security: REPowerEU and the Securitization of EU Energy Transition Discourse

Matched phrase(s): REPowerEU. Quote SHA-256: `7033f68e14a2e364a6cace5e8a0a6f6212d345787f34f10cb616463ddbd58f8b`; field SHA-256: `7033f68e14a2e364a6cace5e8a0a6f6212d345787f34f10cb616463ddbd58f8b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines how the European Union discursively constructs and justifies the energy transition through the REPowerEU plan.

Matched phrase(s): REPowerEU. Quote SHA-256: `0b66173993155a74ae1b6607cb24ae4223b331abe035280ccf0a3fd899570c13`; field SHA-256: `4ad3fcac5429a151be0e91b4527bb419606c9c7f3df10edc030e166690f5530d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Drawing on securitization theory and applying critical discourse analysis and frame analysis to a corpus of official documents and visual materials produced by the European Commission in 2022 and 2025, this contribution argues that REPowerEU performs a decisive securitizing move by framing dependence on Russian fossil fuels as an existential threat to European Member States and their citizens.

Matched phrase(s): REPowerEU. Quote SHA-256: `5adc5eb53618e74dbbb5a585fb622daeb17941d3fd9d97f06143a4e6d0067047`; field SHA-256: `4ad3fcac5429a151be0e91b4527bb419606c9c7f3df10edc030e166690f5530d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1177/17480485261511809>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [• NUTRIA: Neuro-Nutritional Implementation and Acoustic Screening for Early Childhood Development — A Horizon Europe Hybrid Type 2 Effectiveness-Implementation Trial Protocol (HORIZON-HLTH-2027-01-DISEASE-10)](<https://doi.org/10.5281/zenodo.25152700>)

- **OpenAlex:** [https://openalex.org/W7251003805](<https://openalex.org/W7251003805>)
- **DOI:** [https://doi.org/10.5281/zenodo.25152700](<https://doi.org/10.5281/zenodo.25152700>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-13; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_horizon (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> • NUTRIA: Neuro-Nutritional Implementation and Acoustic Screening for Early Childhood Development — A Horizon Europe Hybrid Type 2 Effectiveness-Implementation Trial Protocol (HORIZON-HLTH-2027-01-DISEASE-10)

Matched phrase(s): Horizon Europe. Quote SHA-256: `4f9d2a8b08c3fe16bae0970ff3244e60da9ee64a202b91905be9be1cee7ffb50`; field SHA-256: `4f9d2a8b08c3fe16bae0970ff3244e60da9ee64a202b91905be9be1cee7ffb50`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Project Overview NUTRIA (Neuro-Nutritional Implementation and Acoustic Screening for Early Childhood Development) is a 48-month Horizon Europe Research and Innovation Action (RIA) protocol developed in response to call HORIZON-HLTH-2027-01-DISEASE-10 (Prevention and management of chronic non-communicable diseases in children and young people — Global Alliance for Chronic Diseases [GACD]).

Matched phrase(s): Horizon Europe. Quote SHA-256: `95ec8fe7e061f1949eb4f7e98882b409bd7586f21728fde02f0ba8ffe4674166`; field SHA-256: `f04f795736df582fa751eb35470c71501ba948fe16bf65fce2e16be31105946d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25152700>); OpenAlex OA flag: no; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25152701>); OpenAlex OA flag: no; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [ODCAS: Ontology-Driven Classification of AI Systems from AI Ethics Discussions under the EU AI Act](<https://icca-conf.info/>)

- **OpenAlex:** [https://openalex.org/W7252644247](<https://openalex.org/W7252644247>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Edge Hill University Research Information Repository (Edge Hill University); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-13; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> ODCAS: Ontology-Driven Classification of AI Systems from AI Ethics Discussions under the EU AI Act

Matched phrase(s): AI Act. Quote SHA-256: `02f537ac7e79c53ae009c277b409592db768a2db75d8b5b703c070ff78680f84`; field SHA-256: `02f537ac7e79c53ae009c277b409592db768a2db75d8b5b703c070ff78680f84`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> ODCAS integrates large language model-based semantic extraction with the AI Risk Ontology (AIRO), Vocabulary of AI Risks (VAIR) and AI Risk Compliance Ontology (AIRCO) to derive provenance-aware classifications under the European Union Artificial Intelligence Act (EU AI Act).

Matched phrase(s): AI Act. Quote SHA-256: `80c312ca457e34f92ffb1701f26741350a5cfd0ee32139904e20489a7e38efee`; field SHA-256: `23e58e95ba3873acf10247a5065e9658cb6a28c68e9463b8688debbc3c4be042`.

**Access routes:**

- [Advertised landing page](<https://icca-conf.info/>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://research.edgehill.ac.uk/ws/files/113582644/UwasombaEtAl_ICCA2026.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252644247.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252644247.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Financial market reactions to the EU carbon border adjustment mechanism: firm-level evidence and country-level heterogeneity](<https://doi.org/10.1080/23322039.2026.2775149>)

- **OpenAlex:** [https://openalex.org/W7252118424](<https://openalex.org/W7252118424>)
- **DOI:** [https://doi.org/10.1080/23322039.2026.2775149](<https://doi.org/10.1080/23322039.2026.2775149>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Cogent Economics & Finance; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-13; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Financial market reactions to the EU carbon border adjustment mechanism: firm-level evidence and country-level heterogeneity

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `58951350bdfabb2ebd5b39c7025ca9ce1e0728b81362e8388512914a7ae6b22d`; field SHA-256: `58951350bdfabb2ebd5b39c7025ca9ce1e0728b81362e8388512914a7ae6b22d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU Carbon Border Adjustment Mechanism (CBAM) creates prospective costs and adjustment pressures for firms supplying the European market.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `55e98e3760c91dfa51e114f77446941a426e84684e630e746de7850b65b7765b`; field SHA-256: `5a6313139f5370ae7652811bc50a34a3e65378fd9fc45197630d6385d17eb48e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Event-study evidence identifies the clearest negative reactions among CBAM-related firms at the legislative proposal and parliamentary-position events, with limited additional repricing at formal signing.

Matched phrase(s): CBAM. Quote SHA-256: `1fc95c3e88ab62cb400db8203b0c3bae2ef7d9c3a163e94f839df7f22ed663a1`; field SHA-256: `5a6313139f5370ae7652811bc50a34a3e65378fd9fc45197630d6385d17eb48e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Regression results suggest that greater national carbon intensity is associated with more adverse relative returns among CBAM-related firms, while domestic carbon-pricing advancement is associated with more favorable relative returns, with statistical support varying across inference procedures.

Matched phrase(s): CBAM. Quote SHA-256: `9f2ad6beefb25a840058e4064ca576f53390a4f9e00663e72d9672dd91f4b88f`; field SHA-256: `5a6313139f5370ae7652811bc50a34a3e65378fd9fc45197630d6385d17eb48e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1080/23322039.2026.2775149>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.tandfonline.com/doi/pdf/10.1080/23322039.2026.2775149?needAccess=true>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/71414d2a909842d99dd6b9ff5cf0f64e>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252118424.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252118424.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Sam Altman & OpenAI 2026 Legal Dossier: 12 U.S. State Lawsuits, 80+ Rogue Agent Breakouts, EU AI Act Probe & 2027 IPO SEC Risks](<https://doi.org/10.5281/zenodo.25108874>)

- **OpenAlex:** [https://openalex.org/W7250393445](<https://openalex.org/W7250393445>)
- **DOI:** [https://doi.org/10.5281/zenodo.25108874](<https://doi.org/10.5281/zenodo.25108874>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> State Lawsuits, 80+ Rogue Agent Breakouts, EU AI Act Probe & 2027 IPO SEC Risks

Matched phrase(s): AI Act. Quote SHA-256: `bb7ad590c48d3a58ee231d7963ecb409ae4e09e1696fd99c8dab6ab5f7be9ebb`; field SHA-256: `92854e3ebd4e1cf0fd19ba3eab024b17df7a2609039cf1ed787a9dbf0eb080d6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> 27 publicly disclosed, EU AI Act RFI proceedings (Dec.

Matched phrase(s): AI Act. Quote SHA-256: `37a7bf649cb136f046897582c5f7eb67fff0038a2cd03409bd6cbc9749cd622d`; field SHA-256: `52eed5bd6310a1be6febea2d497de6bce4d1e163cd76616cc499f478daefc114`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25108875>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25108875/files/sam-altman-openai-2026-lawsuits-investigation-timeline.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25108874>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250393445.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.

### [Lead Time Uncertainty and Hydrogen Infrastructure Investment: A System Dynamics Analysis of Capacity Expansion, Demand Foresight, and Market Effects](<https://doi.org/10.3390/en19246078>)

- **OpenAlex:** [https://openalex.org/W7225757284](<https://openalex.org/W7225757284>)
- **DOI:** [https://doi.org/10.3390/en19246078](<https://doi.org/10.3390/en19246078>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Energies; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_foresight (Research and foresight).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Lead Time Uncertainty and Hydrogen Infrastructure Investment: A System Dynamics Analysis of Capacity Expansion, Demand Foresight, and Market Effects

Matched phrase(s): foresight. Quote SHA-256: `d597ca97920e0f5f3e3dd29e1c14da5d8410d2a317b366eb1b8fb6974a2365f0`; field SHA-256: `d597ca97920e0f5f3e3dd29e1c14da5d8410d2a317b366eb1b8fb6974a2365f0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Two additional scenarios examined the effects of short and long demand foresight horizons on investment timing and system performance.

Matched phrase(s): foresight. Quote SHA-256: `20b935a96488918c724ee4f97eefb5ad964ae8b5f7656757215a083ef1cc073f`; field SHA-256: `91065ebde33b7d382bf91e4db845c4792b1c3026ef1851959eb2ff434ab44ca4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The analysis shows that extending the demand foresight horizon is more effective than increasing capacity buffers, highlighting the value of improved market information and long-term planning.

Matched phrase(s): foresight. Quote SHA-256: `7e30a66a49839c6680eb7e00cb6e72f0cb4c7c3a606a51ea4d1e4e6761760395`; field SHA-256: `91065ebde33b7d382bf91e4db845c4792b1c3026ef1851959eb2ff434ab44ca4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This study examines how uncertainty in infrastructure construction lead times affects the cost, performance, and resilience of Sweden’s hydrogen transition using system dynamics modeling.

Matched phrase(s): Sweden. Quote SHA-256: `0b6256e0ddfbb492df3b298ef12d5c3a2205debd6cdbe08ce1ceb70f85212c0a`; field SHA-256: `91065ebde33b7d382bf91e4db845c4792b1c3026ef1851959eb2ff434ab44ca4`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/en19246078>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.mdpi.com/1996-1073/19/24/6078/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.20944/preprints202611.0887.v1>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225757284.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225757284.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Decomposing aggregate bidding demand in EU ETS primary auctions: Participation, bid-line intensity, and bid size](<https://doi.org/10.1057/s41272-026-00646-w>)

- **OpenAlex:** [https://openalex.org/W7250727598](<https://openalex.org/W7250727598>)
- **DOI:** [https://doi.org/10.1057/s41272-026-00646-w](<https://doi.org/10.1057/s41272-026-00646-w>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Revenue and Pricing Management; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Decomposing aggregate bidding demand in EU ETS primary auctions: Participation, bid-line intensity, and bid size

Matched phrase(s): EU ETS. Quote SHA-256: `3063be21c6bb75e14ad21fe42cc07c30f8ce92ef89bc13527b04191b33afbbe0`; field SHA-256: `3063be21c6bb75e14ad21fe42cc07c30f8ce92ef89bc13527b04191b33afbbe0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> European Union Emissions Trading System (EU ETS) auctions inform decisions by auctioneers, compliance firms, and monitors.

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `94b5a3afa28ce6732f9daf04d86c11502f29133fd717efefcb3b6439151619f0`; field SHA-256: `163b55e44574a91115d4191230fc076d135db1d093f42c9f652891e3ab4ed049`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1057/s41272-026-00646-w>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://link.springer.com/content/pdf/10.1057/s41272-026-00646-w.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250727598.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250727598.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [AI in Pharmacovigilance: What Regulators Expect in 2026: A map of the EMA reflection paper, the EMA–FDA guiding principles, the FDA credibility framework, CIOMS Working Group XIV and the amended EU AI Act, with what is binding, what is not, and what an inspector will ask for](<https://doi.org/10.5281/zenodo.25133380>)

- **OpenAlex:** [https://openalex.org/W7250724244](<https://openalex.org/W7250724244>)
- **DOI:** [https://doi.org/10.5281/zenodo.25133380](<https://doi.org/10.5281/zenodo.25133380>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> AI in Pharmacovigilance: What Regulators Expect in 2026: A map of the EMA reflection paper, the EMA–FDA guiding principles, the FDA credibility framework, CIOMS Working Group XIV and the amended EU AI Act, with what is binding, what is not, and what an inspector will ask for

Matched phrase(s): AI Act. Quote SHA-256: `e103abb4dac3a8b2311e874d93f05d4cd1769831a8fe26af6dbade2957a448f0`; field SHA-256: `e103abb4dac3a8b2311e874d93f05d4cd1769831a8fe26af6dbade2957a448f0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> At the end of 2026 there is still no EU guideline written specifically for AI in pharmacovigilance, but the expectations are dense and consistent: the EMA reflection paper of 2024, the ten EMA–FDA guiding principles of January 2026, the FDA's draft credibility framework, the CIOMS Working Group XIV report of December 2025 and the EU AI Act as amended by Regulation (EU) 2026/1744.

Matched phrase(s): AI Act. Quote SHA-256: `a0f93345b0751270b9938c65cb893de47a366243a490fa75a96fd9178e1a60c2`; field SHA-256: `68cd04ff45c5df65b10d6e16f63ad74d87a435345aa12b78c487511c05f01335`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> German edition: KI in der Pharmakovigilanz: Was Behörden 2026 erwarten: Eine Landkarte aus EMA-Reflexionspapier, EMA-FDA-Leitprinzipien, FDA-Glaubwürdigkeitsrahmen, CIOMS-Arbeitsgruppe XIV und geändertem EU AI Act, mit dem, was verbindlich ist, was nicht, und wonach ein Inspektor fragt, https://doi.org/10.5281/zenodo.25133384.

Matched phrase(s): AI Act. Quote SHA-256: `e517e0c8dfc76fd6a090b447a7d13b1c2c58d06d53f54e103863e27e71281948`; field SHA-256: `68cd04ff45c5df65b10d6e16f63ad74d87a435345aa12b78c487511c05f01335`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25133381>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25133381/files/2026-12_wp38-ai-pv-regulatory-expectations_en.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25133380>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250724244.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250724244.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Supplementary data: management body cybersecurity training obligations under NIS2 Article 20 across the twenty-seven EU member states (version 2)](<https://doi.org/10.17045/sthlmuni.35263045>)

- **OpenAlex:** [https://openalex.org/W7250337800](<https://openalex.org/W7250337800>)
- **DOI:** [https://doi.org/10.17045/sthlmuni.35263045](<https://doi.org/10.17045/sthlmuni.35263045>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Stockholm University Figshare Repository; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-11; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Supplementary data: management body cybersecurity training obligations under NIS2 Article 20 across the twenty-seven EU member states (version 2)

Matched phrase(s): NIS2. Quote SHA-256: `2328f42c5b7278a3138c22bfbae370e5fdb043b9ab283a37af5bee14233a51bf`; field SHA-256: `2328f42c5b7278a3138c22bfbae370e5fdb043b9ab283a37af5bee14233a51bf`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Dataset, scripts and source record for the article "Harmonised duty, delegated addressee: management body cybersecurity training obligations under NIS2 across the twenty-seven member states" (Blix and Blix; manuscript under review).

Matched phrase(s): NIS2. Quote SHA-256: `8eeeed1906c0bc61c4fdd265a6b3036614d3ad3b784cc6645a2902a38b8a1412`; field SHA-256: `ced8a6a08759db38a77b277b36c2fcf1e0cea53bfc558afc54bb6614ea69d9bf`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The package records, for each of the 27 EU member states, how Article 20 of Directive (EU) 2022/2555 (NIS2) on management bodies was transposed: the term naming the duty-holder and its definition; whether the duty reaches non-executive and supervisory directors, at two tiers (express words; reading against national company law); the composition of the management body; frequency, content, evidencing and sanctions; and what competent authorities have published.

Matched phrase(s): Directive (EU) 2022/2555, NIS2. Quote SHA-256: `725850fbced992425822a51a9ee4e15fc1693881a491abfbc36409e6776e6140`; field SHA-256: `ced8a6a08759db38a77b277b36c2fcf1e0cea53bfc558afc54bb6614ea69d9bf`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.17045/sthlmuni.35263045>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.17045/sthlmuni.35263045.v1>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Maritime Decarbonization, Vessel-Level Carbon Intensity, and Full-Scope EU ETS Cost Exposure: Empirical Evidence from the 2025 EU MRV Fleet Dataset](<https://doi.org/10.21203/rs.3.rs-12050529/v1>)

- **OpenAlex:** [https://openalex.org/W7250330718](<https://openalex.org/W7250330718>)
- **DOI:** [https://doi.org/10.21203/rs.3.rs-12050529/v1](<https://doi.org/10.21203/rs.3.rs-12050529/v1>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Research Square; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-11; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Maritime Decarbonization, Vessel-Level Carbon Intensity, and Full-Scope EU ETS Cost Exposure: Empirical Evidence from the 2025 EU MRV Fleet Dataset

Matched phrase(s): EU ETS. Quote SHA-256: `5ef7bb6831dc1271c3e35725a8e1246398eab266d999672d2c1d569ba502fc3f`; field SHA-256: `5ef7bb6831dc1271c3e35725a8e1246398eab266d999672d2c1d569ba502fc3f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This study empirically investigates fuel consumption dynamics, greenhouse gas (GHG) emission components (CO2, CH4, N2O, and CO2eq), vessel-level carbon intensity, and financial liabilities arising from the European Union Emissions Trading System (EU ETS) across 17 ship segments using the full-fleet 2025 EU Monitoring, Reporting, and Verification (MRV) dataset.

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `6076d99590ce74ae5b91f907904ec568b9b34bdd610adf2151a208f8202dba9d`; field SHA-256: `2557fd956ea5e97d9afba9b483854448dad327cdba44c618d1639fdad73b9adc`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.21203/rs.3.rs-12050529/v1>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.researchsquare.com/article/rs-12050529/v1.pdf?c=1796990328000>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250330718.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250330718.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [LEGAL LIABILITY AND SUPPLY CHAIN SECURITY UNDER THE NIS2 DIRECTIVE: PROBLEMS OF HARMONIZATION OF UKRAINIAN LEGISLATION](<https://doi.org/10.51989/nul.2026.5.21>)

- **OpenAlex:** [https://openalex.org/W7250405060](<https://openalex.org/W7250405060>)
- **DOI:** [https://doi.org/10.51989/nul.2026.5.21](<https://doi.org/10.51989/nul.2026.5.21>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** New Ukrainian Law; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-11; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> LEGAL LIABILITY AND SUPPLY CHAIN SECURITY UNDER THE NIS2 DIRECTIVE: PROBLEMS OF HARMONIZATION OF UKRAINIAN LEGISLATION

Matched phrase(s): NIS2. Quote SHA-256: `656ba1ca4dc0ece2de9f8ffd51e7752c4c4f9cfe50a61b13a8fa34935adeedc9`; field SHA-256: `656ba1ca4dc0ece2de9f8ffd51e7752c4c4f9cfe50a61b13a8fa34935adeedc9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The article examines the legal model of cybersecurity established by Directive (EU) 2022/2555 of the European Parliament and of the Council (NIS2 Directive), focusing on supply chain security and the legal liability of entities within digital chains.

Matched phrase(s): Directive (EU) 2022/2555, NIS2. Quote SHA-256: `57b372fd4d79f3b34eea85b04adf92b27dacf795559df1d8cece36137a4dad91`; field SHA-256: `4f3f3f977050c54403abc983ca20265924c860fad5114e42967461c9c53ddadf`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It is established that the NIS2 Directive is grounded in a risk-based approach that assesses the nature and level of risk, the measures implemented, the capacity to influence risk, and the potential consequences of an incident.

Matched phrase(s): NIS2. Quote SHA-256: `b36f2d14ba654aec056dee388228f92aa84722958370c82a65953c8f9a6581d6`; field SHA-256: `4f3f3f977050c54403abc983ca20265924c860fad5114e42967461c9c53ddadf`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A comparative analysis between the NIS2 Directive and Ukrainian cybersecurity legislation is conducted.

Matched phrase(s): NIS2. Quote SHA-256: `81345c89ae0aea028c0ae184d740393c41a5bd530b465b7fb0e078ba8d2b9f2a`; field SHA-256: `4f3f3f977050c54403abc983ca20265924c860fad5114e42967461c9c53ddadf`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Directions for harmonizing national legislation with the NIS2 Directive are proposed, including the codification of a risk-based model, comprehensive supply chain risk management, cybersecurity due diligence, proportionate contractual cybersecurity requirements, and a clear allocation of liability.

Matched phrase(s): NIS2. Quote SHA-256: `2936dd57860096bcc3bd7c6128cea55f466835eb815028515115145d477d2267`; field SHA-256: `4f3f3f977050c54403abc983ca20265924c860fad5114e42967461c9c53ddadf`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.51989/nul.2026.5.21>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://newukrainianlaw.in.ua/index.php/journal/article/download/1106/1023>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250405060.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250405060.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [AI Act, Compliance, and Liability for Autonomous Agents](<https://doi.org/10.1007/979-8-8688-3518-6_16>)

- **OpenAlex:** [https://openalex.org/W7250256842](<https://openalex.org/W7250256842>)
- **DOI:** [https://doi.org/10.1007/979-8-8688-3518-6_16](<https://doi.org/10.1007/979-8-8688-3518-6_16>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Apress eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-11; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> AI Act, Compliance, and Liability for Autonomous Agents

Matched phrase(s): AI Act. Quote SHA-256: `acbe320ce3485b72182e4e60ce9d753e71191f34d9cfe9ed5d2860f7e9930d19`; field SHA-256: `acbe320ce3485b72182e4e60ce9d753e71191f34d9cfe9ed5d2860f7e9930d19`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU AI Act is no longer abstract policy for teams putting autonomous agents into production: it enters architectural decisions about risk classification, human oversight, documentation, and audit trails.

Matched phrase(s): AI Act. Quote SHA-256: `a8f99ce782c61b5f95922e327f19b3161a83e3c535bc7c284c9a6024f57a0141`; field SHA-256: `6b86687ba50201436d7e7c09692794a8f07db3cc858237aa413e5d946acf7852`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1007/979-8-8688-3518-6_16>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Securing Shared Accounts in Naval Operational Technology: IAM and Zero Trust Implementation Aligned with ISA/IEC 62443, NIST SP 800-82, and the EU Cyber Resilience Act](<https://doi.org/10.24868/11391>)

- **OpenAlex:** [https://openalex.org/W7250255388](<https://openalex.org/W7250255388>)
- **DOI:** [https://doi.org/10.24868/11391](<https://doi.org/10.24868/11391>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-10; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Securing Shared Accounts in Naval Operational Technology: IAM and Zero Trust Implementation Aligned with ISA/IEC 62443, NIST SP 800-82, and the EU Cyber Resilience Act

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `f3f6bfdd1a7848a8b25c21e082f074bbf37ec469858ca24506ccb9ce0802aa13`; field SHA-256: `f3f6bfdd1a7848a8b25c21e082f074bbf37ec469858ca24506ccb9ce0802aa13`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.24868/11391>); OpenAlex OA flag: no; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Fleet transition under the EU ETS: A stochastic Asia–Europe case study](<https://doi.org/10.1016/j.trd.2026.105756>)

- **OpenAlex:** [https://openalex.org/W7250243793](<https://openalex.org/W7250243793>)
- **DOI:** [https://doi.org/10.1016/j.trd.2026.105756](<https://doi.org/10.1016/j.trd.2026.105756>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Transportation Research Part D: Transport and Environment; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-10; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Fleet transition under the EU ETS: A stochastic Asia–Europe case study

Matched phrase(s): EU ETS. Quote SHA-256: `8f79af7f90138adc84c6397ec5b095e4ebc9c8a0b20c812269a4a58f7cc59b3e`; field SHA-256: `8f79af7f90138adc84c6397ec5b095e4ebc9c8a0b20c812269a4a58f7cc59b3e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Including maritime transport in the European Union Emissions Trading System (EU ETS) introduces carbon cost uncertainty and policy considerations for fleet transition.

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `58833705d1a660cbd0dc8a4095cf33c93de9352c61ea08d9c8af71ea2f37b0e2`; field SHA-256: `5741e1d49730d6909149d8f5bed6f666a63d1540641e3906b4b0ca1334c393d0`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.trd.2026.105756>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.sciencedirect.com/science/article/pii/S1361920926005481/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250243793.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250243793.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [EU AI Act and GDPR](<https://doi.org/10.1201/9781003650706-4>)

- **OpenAlex:** [https://openalex.org/W7250201464](<https://openalex.org/W7250201464>)
- **DOI:** [https://doi.org/10.1201/9781003650706-4](<https://doi.org/10.1201/9781003650706-4>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** CRC Press eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-10; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> EU AI Act and GDPR

Matched phrase(s): AI Act. Quote SHA-256: `73758b2927c1c06b17e32dc6766534c645e472ec85075e787a89810e85b3ea0d`; field SHA-256: `73758b2927c1c06b17e32dc6766534c645e472ec85075e787a89810e85b3ea0d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This chapter is a systematic analysis of the regulatory structure of the EU AI Act and GDPR in the context of AI-enabled cybersecurity systems, including risk-based classification, compliance requirements, and governance requirements throughout the lifecycle of an AI system.

Matched phrase(s): AI Act. Quote SHA-256: `75ceebebb586cf3653f86fa4a76f5f088dd896429f83ea3e11592e337a99f729`; field SHA-256: `c6bf51117574b0ba4c91f1296d40d9e30aeb22a991d7e6ab1cc416d0594c61d4`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1201/9781003650706-4>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Beyond Compliance: Criminal Accountability for AI-Enabled Harm under the EU AI Act after the Digital Omnibus Reforms](<https://doi.org/10.59075/pjcj.v6i10.478>)

- **OpenAlex:** [https://openalex.org/W7252571592](<https://openalex.org/W7252571592>)
- **DOI:** [https://doi.org/10.59075/pjcj.v6i10.478](<https://doi.org/10.59075/pjcj.v6i10.478>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Pakistan Journal of Criminal Justice; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-10; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Beyond Compliance: Criminal Accountability for AI-Enabled Harm under the EU AI Act after the Digital Omnibus Reforms

Matched phrase(s): AI Act, Digital Omnibus. Quote SHA-256: `5fc5d5d0580bad4be68530dc51de46708f7db7738b6025b3cdf7f4225530c2e3`; field SHA-256: `5fc5d5d0580bad4be68530dc51de46708f7db7738b6025b3cdf7f4225530c2e3`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> While the European Union’s Artificial Intelligence Act established a landmark framework for regulating technological risk, the July 2026 Digital Omnibus on AI (Regulation (EU) 2026/1744) fundamentally reshaped its enforcement architecture.

Matched phrase(s): Digital Omnibus, Digital Omnibus on AI. Quote SHA-256: `41d8873497cd63c25d9f445d1632dbb75a57760d6fc98dfa8a6e14ffde34b778`; field SHA-256: `15fcd247d2a06805cfa8aced1fe8a0e67e88e3b031b33096922f82679a9fc75e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.59075/pjcj.v6i10.478>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journals.centeriir.org/index.php/pjcl/article/download/478/598>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://journals.centeriir.org/index.php/pjcl/article/view/478>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252571592.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252571592.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The European Research Area and the ERA Act: How Can Research Libraries Contribute to Achieving the "Fifth Freedom"?](<https://doi.org/10.5281/zenodo.25092675>)

- **OpenAlex:** [https://openalex.org/W7250360099](<https://openalex.org/W7250360099>)
- **DOI:** [https://doi.org/10.5281/zenodo.25092675](<https://doi.org/10.5281/zenodo.25092675>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-09; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The European Research Area and the ERA Act: How Can Research Libraries Contribute to Achieving the "Fifth Freedom"?

Matched phrase(s): ERA Act, European Research Area. Quote SHA-256: `e794a6d66dc91cdb2c3feacc7bc0281d7ec22f4c07b12a4ba07908c167999864`; field SHA-256: `e794a6d66dc91cdb2c3feacc7bc0281d7ec22f4c07b12a4ba07908c167999864`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> For more than 20 years, the EU and its Member States have worked towards a European Research Area (ERA).

Matched phrase(s): European Research Area. Quote SHA-256: `bc30a2ed3d1120f777f80a46c0a50bb0b5b0b5687b61a847ef6e132fbb0ff169`; field SHA-256: `3122975df2a4c11f32a053f81be58d19a0c3de0595209471d4f9d696a92149e9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In recent years, this work has gained momentum through the implementation of ERA structural policies and actions and the forthcoming ERA Act, expected to give the ERA a stronger legislative basis.

Matched phrase(s): ERA Act. Quote SHA-256: `eddf6a56f149cc07ab51b9ccb2e4702455d6750f9beabaae703c8e31b74b2db9`; field SHA-256: `3122975df2a4c11f32a053f81be58d19a0c3de0595209471d4f9d696a92149e9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Research libraries already contribute to the European Research Area by supporting the exchange of knowledge and key areas such as open science.

Matched phrase(s): European Research Area, open science. Quote SHA-256: `4355efdba56607e286a2f20914b8b6e38b5c83deb7d35e29b00d05d90a03255e`; field SHA-256: `3122975df2a4c11f32a053f81be58d19a0c3de0595209471d4f9d696a92149e9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This panel focused on how research libraries can become more involved through national policies, institutional strategies and European cooperation, and what is needed from the ERA Act to support this.

Matched phrase(s): ERA Act. Quote SHA-256: `d8ac9a0ab29e8dd41d74e752a75e2fc61fc40f44f5e168974649c9c8272f6827`; field SHA-256: `3122975df2a4c11f32a053f81be58d19a0c3de0595209471d4f9d696a92149e9`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25092675>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25092676/files/LIBER_WE_2026_Panel%20Session.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25092676>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250360099.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250360099.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The EU Cyber Resilience Act and OEM-Based Smart Devices - Why Top-Level SBOMs Are Not Enough](<https://doi.org/10.48550/arxiv.2612.14705>)

- **OpenAlex:** [https://openalex.org/W7250208609](<https://openalex.org/W7250208609>)
- **DOI:** [https://doi.org/10.48550/arxiv.2612.14705](<https://doi.org/10.48550/arxiv.2612.14705>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** arXiv; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-09; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The EU Cyber Resilience Act and OEM-Based Smart Devices - Why Top-Level SBOMs Are Not Enough

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `2a0f7d21eb466a221835f1503a22c94caea770a976dbacb7f8aacbf242c8ff4c`; field SHA-256: `2a0f7d21eb466a221835f1503a22c94caea770a976dbacb7f8aacbf242c8ff4c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Under the Cyber Resilience Act (CRA), such a company is the manufacturer, even if the OEM develops and maintains the product.

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `1b3ff5becfd1b2376db259d23465a9c76068118dc9e2756a49c77bdf7faa475c`; field SHA-256: `a4d3e5fc31357ae64a54095a914a3d4f86316e9ece41202194cce38dedd6de64`.

**Access routes:**

- [Advertised landing page](<https://arxiv.org/abs/2612.14705>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://arxiv.org/pdf/2612.14705>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250208609.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250208609.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Privacy-Preserving Local Speech Recognition and Neural Translation for Windows Interpreters: Architecture, Cost Economics, and EU AI Act Art. 50 Transparency in Marazu Voice](<https://doi.org/10.5281/zenodo.24986613>)

- **OpenAlex:** [https://openalex.org/W7250029697](<https://openalex.org/W7250029697>)
- **DOI:** [https://doi.org/10.5281/zenodo.24986613](<https://doi.org/10.5281/zenodo.24986613>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-09; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Privacy-Preserving Local Speech Recognition and Neural Translation for Windows Interpreters: Architecture, Cost Economics, and EU AI Act Art.

Matched phrase(s): AI Act. Quote SHA-256: `d297d4fe76e483e0cce1afd49253af69f689f2cd2e528c3a3ecdacf61a09c83b`; field SHA-256: `f10ea29ea64a9c0d192928b203cf02f15edaa0362bf0fdf090a78e5ac194cf00`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Covers dual-source system-wide Windows WASAPI Loopback + microphone capture (libsndfile LGPL-2.1), local Faster-Whisper ASR (large-v3-turbo on NVIDIA CUDA float16/int8_float16 and small on CPU int8/float32), offline Argos/CTranslate2 neural translation (32 offline packs, 240 language pairs), 467-row baseline + unlimited custom 6-language CSV glossaries, Zero-Retention defaults (save_sessions = False) with opt-in Windows DPAPI encryption, EU AI Act Art.

Matched phrase(s): AI Act. Quote SHA-256: `c73308de88f3e96886419e3e6f55a89a20e75350d402231f91906c95329b30d5`; field SHA-256: `44fca9424f2016f53e2e7d37763d5995307d9d51b899dfa69663d455cad09674`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24986613>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24986614/files/Marazu_Voice_Local_Interpretation_Whitepaper_2026_2027.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24986614>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250029697.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250029697.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Explaining Denial of Care: Medical AI, Healthcare Allocation and Article 86 of the AI Act](<https://doi.org/10.1017/err.2026.10198>)

- **OpenAlex:** [https://openalex.org/W7249896226](<https://openalex.org/W7249896226>)
- **DOI:** [https://doi.org/10.1017/err.2026.10198](<https://doi.org/10.1017/err.2026.10198>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** European Journal of Risk Regulation; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-09; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Explaining Denial of Care: Medical AI, Healthcare Allocation and Article 86 of the AI Act

Matched phrase(s): AI Act. Quote SHA-256: `f20bb6ac8b13d76b95ceb921d639d42fc2dbc083ec4bbe0874acdd924009600f`; field SHA-256: `f20bb6ac8b13d76b95ceb921d639d42fc2dbc083ec4bbe0874acdd924009600f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU Artificial Intelligence Act gives an individual explanation right for specified Annex III uses, although medical-device classification alone does not trigger it.

Matched phrase(s): EU. Quote SHA-256: `fd7400064716acfab92fa40a821287dcb906121572578af959a2e279c9147ecc`; field SHA-256: `6538a0e520863fa7fbfd5376d6b4638a5cfb6eeaf13cada446513eafe12b4c23`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1017/err.2026.10198>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A2D3430558166B16DEE1B822D0253CA8/S1867299X26101986a.pdf/div-class-title-explaining-denial-of-care-medical-ai-healthcare-allocation-and-article-86-of-the-ai-act-div.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/381e4ba8b91f4126a7176c24f61fe07e>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7249896226.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7249896226.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Cyber resilience of enterprises in the age of artificial intelligence: from technical risk to legal obligation](<https://doi.org/10.35774/app2026.03.103>)

- **OpenAlex:** [https://openalex.org/W7251814521](<https://openalex.org/W7251814521>)
- **DOI:** [https://doi.org/10.35774/app2026.03.103](<https://doi.org/10.35774/app2026.03.103>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Aktual’ni problemi pravoznavstva; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-09; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Cyber resilience of enterprises in the age of artificial intelligence: from technical risk to legal obligation

Matched phrase(s): cyber resilience. Quote SHA-256: `b8d8e3a4553604af2655268903117acb85cc9c1122ec713190eb5d44375e6284`; field SHA-256: `b8d8e3a4553604af2655268903117acb85cc9c1122ec713190eb5d44375e6284`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The article examines the transformation of approaches to corporate cybersecurity from a predominantly reactive incident-response model to a proactive cyber resilience model based on risk management, business continuity, and the ability to recover rapidly from cyberattacks.

Matched phrase(s): cyber resilience. Quote SHA-256: `207f3d2c74ac04f237f3777c87b7dcf25673b101db0d4f9c0d2390c4eb717a50`; field SHA-256: `d6f6f57cb45ab43773dee11752b7bff019821f65f743e804fd1e50d01279fe0f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It also substantiates the need to extend such approaches beyond operators of critical infrastructure to a broader range of enterprises and organisations, as this would contribute to strengthening the overall level of cyber resilience.

Matched phrase(s): cyber resilience. Quote SHA-256: `328fca04d5a2fc94cb9b3f46fd65266acd6677ed62c5540b9c30a142f604e630`; field SHA-256: `d6f6f57cb45ab43773dee11752b7bff019821f65f743e804fd1e50d01279fe0f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Considerable attention is devoted to a comparative legal analysis of the requirements of the NIS2 Directive and the current legislation of Ukraine in the fields of cybersecurity and critical infrastructure protection.

Matched phrase(s): Ukraine. Quote SHA-256: `4d4c81e408dc024012371f5747304b857b840141ed8b5148eb8c5be2864dc9a8`; field SHA-256: `d6f6f57cb45ab43773dee11752b7bff019821f65f743e804fd1e50d01279fe0f`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.35774/app2026.03.103>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://appj.wunu.edu.ua/index.php/apl/article/download/2357/2374>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7251814521.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7251814521.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [A Neuro-Symbolic Compliance Framework for Lead Scoring under the EU AI Act](<https://doi.org/10.5281/zenodo.25009880>)

- **OpenAlex:** [https://openalex.org/W7249754701](<https://openalex.org/W7249754701>)
- **DOI:** [https://doi.org/10.5281/zenodo.25009880](<https://doi.org/10.5281/zenodo.25009880>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-09; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> A Neuro-Symbolic Compliance Framework for Lead Scoring under the EU AI Act

Matched phrase(s): AI Act. Quote SHA-256: `45c4bdee4fb6a1c9d8733f8e6beea3e869ab2cbb82c0b369270c739d05be5f58`; field SHA-256: `45c4bdee4fb6a1c9d8733f8e6beea3e869ab2cbb82c0b369270c739d05be5f58`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU AI Act (Regulation (EU) 2024/1689) requires transparency (Article 13) and human oversight (Article 14) from high-risk systems; high-risk status depends on the use case and is not automatic.

Matched phrase(s): AI Act. Quote SHA-256: `582d5df084ff1e1b8b2cb8ac3be6a1db585cae2ba629cebae31e581e73512a5b`; field SHA-256: `7e6b9e253e5dacc274747e5750ffee5dbb0d88334f153bd64813f483f53d8ee6`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25009880>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25009881/files/01_Shais.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25009881>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7249754701.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7249754701.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Worker-origin profiles and competence judgements: a strategic foresight perspective on sustainable digital transformation](<https://doi.org/10.1108/emjb-08-2026-0476>)

- **OpenAlex:** [https://openalex.org/W7247740511](<https://openalex.org/W7247740511>)
- **DOI:** [https://doi.org/10.1108/emjb-08-2026-0476](<https://doi.org/10.1108/emjb-08-2026-0476>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** EuroMed Journal of Business; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-08; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_foresight (Research and foresight).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Worker-origin profiles and competence judgements: a strategic foresight perspective on sustainable digital transformation

Matched phrase(s): foresight, strategic foresight. Quote SHA-256: `ec78e8fc1ef38cb325e28dec416792b291cc95f089c12f441a81b0f28b06de12`; field SHA-256: `ec78e8fc1ef38cb325e28dec416792b291cc95f089c12f441a81b0f28b06de12`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It considers the implications for strategic foresight and socially sustainable digital workforce deployment.

Matched phrase(s): foresight, strategic foresight. Quote SHA-256: `e6560cdf73386fcb4c82796f2d9322f14cd271257965b580770aca2ed62a847c`; field SHA-256: `dc6c25030f896e8b436a0cfc036751cf2bd9fb920aff951d7bc4ad8161d0de7e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Originality/value The study brings competence recognition into the human-capability dimension of strategic foresight for sustainable digital transformation.

Matched phrase(s): foresight, strategic foresight. Quote SHA-256: `657fdb78beea6234ee0204a9263c70fe8e9e82f666028f4deb732aeae67f2869`; field SHA-256: `dc6c25030f896e8b436a0cfc036751cf2bd9fb920aff951d7bc4ad8161d0de7e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Design/methodology/approach Résumé-based between-subjects survey experiments were conducted in Algeria (N = 300) and France (N = 320).

Matched phrase(s): France. Quote SHA-256: `38db629e4e3c1ce25e56d83614238b3181e4e58cbd485fad2e77d389a7c24f2a`; field SHA-256: `dc6c25030f896e8b436a0cfc036751cf2bd9fb920aff951d7bc4ad8161d0de7e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1108/emjb-08-2026-0476>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [When Is Compliance with AI Regulation Evolutionarily Stable? Replicator Dynamics of the EU AI Act and US Soft Law](<https://doi.org/10.3390/appliedmath6120215>)

- **OpenAlex:** [https://openalex.org/W7248835117](<https://openalex.org/W7248835117>)
- **DOI:** [https://doi.org/10.3390/appliedmath6120215](<https://doi.org/10.3390/appliedmath6120215>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** AppliedMath; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-08; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Replicator Dynamics of the EU AI Act and US Soft Law

Matched phrase(s): AI Act. Quote SHA-256: `42d445a65e29fc5195bfa61da9f165270ce6a12cf72141aacb804150c73ed2cc`; field SHA-256: `4f2819103996931268323736d38e7991dc3166b24b04226aae7ff617a4be028c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We ask when compliance with AI regulation is evolutionarily self-sustaining under the EU AI Act, with its binding ex-ante obligations, and under US soft law, based on voluntary commitments and general liability.

Matched phrase(s): AI Act. Quote SHA-256: `12de376d6e0f468934f002146c3b222d676c1da8486ab26f84298ede4a4afb54`; field SHA-256: `21ebb5f8b9453662f9c84f78f91bc64776f3e6fbdbfac29388f5680e21795742`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/appliedmath6120215>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.mdpi.com/2673-9909/6/12/215/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7248835117.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7248835117.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The Impact of the EU's Carbon Border Adjustment Mechanism on the Export Competitiveness of China's Energy-Intensive Industries and Policy Options: A Case Study of the Steel and Aluminum Sectors](<https://doi.org/10.54254/2754-1169/2026.ab39955>)

- **OpenAlex:** [https://openalex.org/W7248868061](<https://openalex.org/W7248868061>)
- **DOI:** [https://doi.org/10.54254/2754-1169/2026.ab39955](<https://doi.org/10.54254/2754-1169/2026.ab39955>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Advances in Economics, Management and Political Sciences; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-08; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Impact of the EU's Carbon Border Adjustment Mechanism on the Export Competitiveness of China's Energy-Intensive Industries and Policy Options: A Case Study of the Steel and Aluminum Sectors

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `1fef524ea9b62623d83b8a925d6b585d4da4b5f88483d7e78dd74abc84833c0e`; field SHA-256: `1fef524ea9b62623d83b8a925d6b585d4da4b5f88483d7e78dd74abc84833c0e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Against the backdrop of a global low-carbon transition and the accelerating development of carbon border policies, the European Union's Carbon Border Adjustment Mechanism (CBAM) is reshaping the trade environment for Chinese energy-intensive industries exporting to the EU.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `9994c465eb9ab5e533611bb9236ae7c431dfdbd8dc0b45f7e7873e3aff3aa1a7`; field SHA-256: `f1f6f8513d827798c457a6d65a8c2b5d08677016cd0b26964868b75f4ca1f4e6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Consequently, the current sample provides no direct evidence that the CBAM transitional phase has dampened China's exports of steel and aluminum to the EU.

Matched phrase(s): CBAM. Quote SHA-256: `463f6e2f86434ed50e9c30ad766d9bf9295df087999572a10ec63fe432544d80`; field SHA-256: `f1f6f8513d827798c457a6d65a8c2b5d08677016cd0b26964868b75f4ca1f4e6`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.54254/2754-1169/2026.ab39955>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://aemps.ewapub.com/article/view/39955.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7248868061.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7248868061.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Scientific and analytical report on the status of Ukraine’s fulfillment of the priorities of the European Research Area in 2025](<https://doi.org/10.35668/2520-6524-978-966-479-193-6>)

- **OpenAlex:** [https://openalex.org/W7253176403](<https://openalex.org/W7253176403>)
- **DOI:** [https://doi.org/10.35668/2520-6524-978-966-479-193-6](<https://doi.org/10.35668/2520-6524-978-966-479-193-6>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-08; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Scientific and analytical report on the status of Ukraine’s fulfillment of the priorities of the European Research Area in 2025

Matched phrase(s): European Research Area. Quote SHA-256: `1c35e2332019ac8bde91c0117080ecff00f84da3019531a85ea8addf120bc827`; field SHA-256: `1c35e2332019ac8bde91c0117080ecff00f84da3019531a85ea8addf120bc827`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The scientific and analytical report was prepared based on the results of a study on the status of Ukraine’s implementation of the priorities of the European Research Area in 2025.

Matched phrase(s): European Research Area. Quote SHA-256: `22751ca6e900bd8d92aea4622d529b45c3379b96fcbe96031f6bd2a4368c071e`; field SHA-256: `e1ac3cb21824608a936e582fa9cee5cf2d9112db909d8cf7e219b95a5658b06b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The state scientific institution “Ukrainian Institute of Scientific and Technical Expertise and Information” (UkrISTEI) in accordance with clause 1.6 of the Calendar Plan of the TK for the implementation of the NDR “Monitoring the achievement of the indicators of the road map of Ukraine’s integration into the European Research Area” carried out a study of the implementation of the tasks of the Road Map in 2025 on the basis of national official sources.

Matched phrase(s): European Research Area. Quote SHA-256: `4d76874a14da9418b799251a62876afed6420967d3e1d1ea9078d0119041f439`; field SHA-256: `e1ac3cb21824608a936e582fa9cee5cf2d9112db909d8cf7e219b95a5658b06b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> According to the results of the study, the authors concluded that certain successes have been achieved in the implementation of the Ukrainian Road Map in 2025 and the continuation of the implementation of the planned tasks of the Road Map of Ukraine’s integration into the European Research Area until 2027.

Matched phrase(s): European Research Area. Quote SHA-256: `f5b30fefc451233ca634724ec48f80826ea91245e43f46ea685644baeca92368`; field SHA-256: `e1ac3cb21824608a936e582fa9cee5cf2d9112db909d8cf7e219b95a5658b06b`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.35668/2520-6524-978-966-479-193-6>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.ukrintei.ua/sites/default/files/nad-stan-realiz-dk-ta-priorytetiv-yedp-2025-rik.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253176403.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253176403.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Response to European Commission Targeted Consultation on the Draft Revised Election Guidelines under the Digital Services Act (DSA)](<https://doi.org/10.15131/shef.data.35240485>)

- **OpenAlex:** [https://openalex.org/W7248763386](<https://openalex.org/W7248763386>)
- **DOI:** [https://doi.org/10.15131/shef.data.35240485](<https://doi.org/10.15131/shef.data.35240485>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** ORDA - The University of Sheffield Research Data Catalogue and Repository; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-08; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Response to European Commission Targeted Consultation on the Draft Revised Election Guidelines under the Digital Services Act (DSA)

Matched phrase(s): Digital Services Act. Quote SHA-256: `37bbde17786d49774fba2af96f744ad19232b1815b98926d21b2204ed073fc1d`; field SHA-256: `37bbde17786d49774fba2af96f744ad19232b1815b98926d21b2204ed073fc1d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This is a written response to the Targeted Consultation on the Draft Revised Election Guidelines under the Digital Services Act (DSA) launched by the European Commission.

Matched phrase(s): Digital Services Act. Quote SHA-256: `8a7145087c2f5ba3c3700ae6459db8c4e1d7be956e5ab54ad91c1eb2b714eda2`; field SHA-256: `f448ab27f6d497da12ad898dcc9dc0e103bab0b437013e4ee2d218f6861174d4`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.15131/shef.data.35240485>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.15131/shef.data.35240485.v1>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Ethical Implications of ASI-Driven Gamificationon Culture Transformation: Toward Foresight-Basedand Anticipatory AI Governance](<https://doi.org/10.17323/cmd.2026.44605>)

- **OpenAlex:** [https://openalex.org/W7250358004](<https://openalex.org/W7250358004>)
- **DOI:** [https://doi.org/10.17323/cmd.2026.44605](<https://doi.org/10.17323/cmd.2026.44605>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Communications. Media. Design; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-08; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_foresight (Research and foresight).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Ethical Implications of ASI-Driven Gamificationon Culture Transformation: Toward Foresight-Basedand Anticipatory AI Governance

Matched phrase(s): foresight. Quote SHA-256: `1c13bbf72c9b5f421256a364e5afdcce490f4de9b7b6a28a82fd0225e2694502`; field SHA-256: `1c13bbf72c9b5f421256a364e5afdcce490f4de9b7b6a28a82fd0225e2694502`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper concludes by emphasizing that the need for foresight-based and anticipatory AI governance to predict ASI risks is a condition to protect cultural diversity.

Matched phrase(s): foresight. Quote SHA-256: `2469ec73268446006a83a7cde13e24e757ee5467f668a5e99490f50a1cff2dae`; field SHA-256: `2e660b1b095691467616d0b6c556be95d0ef5fd380a64b57c152822a6c4e545d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In parallel, the paper examines the adequacy of existing AI governance frameworks by analyzing current international instruments such as the UNESCO Recommendation on the Ethics of Artificial Intelligence, alongside regional approaches, including African AI strategies and the European Union’s AI Act.

Matched phrase(s): European Union. Quote SHA-256: `1c13a368e75df06b9a7e907d97acc6e83c0312e3d480bcdacf9696cf1a099125`; field SHA-256: `2e660b1b095691467616d0b6c556be95d0ef5fd380a64b57c152822a6c4e545d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.17323/cmd.2026.44605>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://cmd-journal.hse.ru/article/download/44605/33984>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250358004.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250358004.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Analysis of Horizon Europe Funding Program](<https://openalex.org/W7157513569>)

- **OpenAlex:** [https://openalex.org/W7157513569](<https://openalex.org/W7157513569>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Open Science Framework; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-08; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_horizon (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Analysis of Horizon Europe Funding Program

Matched phrase(s): Horizon Europe. Quote SHA-256: `98d8628710bae40fb76b80d2c5013e4fc910c4bb8c84248e443415458e404507`; field SHA-256: `98d8628710bae40fb76b80d2c5013e4fc910c4bb8c84248e443415458e404507`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Horizon Europe is an EU funding program for research and innovation, running from 2021 to 2027 and having a budget of €95.5 billion.

Matched phrase(s): Horizon Europe. Quote SHA-256: `7b557d6a611ecc3ff9000c3e392ac0e01c7eb9accd72b7d0e72017883cd9d2e4`; field SHA-256: `9671235b205b85ed864d86cecb2f0ed0179d803ed66f37f1f319e100c8fbc330`.

**Access routes:**

- [Advertised landing page](<https://osf.io/mqdpv>); OpenAlex OA flag: no; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [AMISecOnto: An Ontology-Driven Framework for NIS2-Aligned Cybersecurity Analysis in Academic Management Information Systems](<https://doi.org/10.48550/arxiv.2612.13916>)

- **OpenAlex:** [https://openalex.org/W7250141854](<https://openalex.org/W7250141854>)
- **DOI:** [https://doi.org/10.48550/arxiv.2612.13916](<https://doi.org/10.48550/arxiv.2612.13916>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** arXiv; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-08; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> AMISecOnto: An Ontology-Driven Framework for NIS2-Aligned Cybersecurity Analysis in Academic Management Information Systems

Matched phrase(s): NIS2. Quote SHA-256: `b350272c8c88544cd34a2585c9253821a48de6278c8106cd6d8855924b89000f`; field SHA-256: `b350272c8c88544cd34a2585c9253821a48de6278c8106cd6d8855924b89000f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Academic management information systems (AMIS) hold critical institutional data and, since some European Member States have extended the NIS2 Directive to education, these systems are now subject to its cybersecurity risk-management and incident-reporting obligations.

Matched phrase(s): NIS2. Quote SHA-256: `8f9f63d6a5213faa5d29bf241f86cd2d86b44bc8cc11aaabb9dfd010ee933686`; field SHA-256: `87efd740905e7719cb3224de2cafcb474a786ba4bd0578004d5846cc8db06d0f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Five modules, namely asset, log and event, vulnerability, risk analysis, and software supply chain, connect runtime evidence to vulnerability intelligence and to the risk-management obligations of NIS2 Article 21.

Matched phrase(s): NIS2. Quote SHA-256: `a601956101887cdd6f26a1281d1ec37904072e1c68138f9e411a77857f85a1b3`; field SHA-256: `87efd740905e7719cb3224de2cafcb474a786ba4bd0578004d5846cc8db06d0f`.

**Access routes:**

- [Advertised landing page](<https://arxiv.org/abs/2612.13916>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://arxiv.org/pdf/2612.13916>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250141854.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250141854.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Why Europe’s progressive parties should use strategic foresight to reclaim the future](<https://doi.org/10.64628/aak.vtdqpjar3>)

- **OpenAlex:** [https://openalex.org/W7247607096](<https://openalex.org/W7247607096>)
- **DOI:** [https://doi.org/10.64628/aak.vtdqpjar3](<https://doi.org/10.64628/aak.vtdqpjar3>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** The Conversation; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_foresight (Research and foresight).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Why Europe’s progressive parties should use strategic foresight to reclaim the future

Matched phrase(s): foresight, strategic foresight. Quote SHA-256: `511e14625987cd1d6f27611ab7fbbb90b0d1bd36b84e5c34776a75c65277cccc`; field SHA-256: `511e14625987cd1d6f27611ab7fbbb90b0d1bd36b84e5c34776a75c65277cccc`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.64628/aak.vtdqpjar3>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Online Reviews under the Digital Services Act: Rights, Platform Practice and Out-of-Court Dispute Settlement](<https://doi.org/10.5281/zenodo.24939305>)

- **OpenAlex:** [https://openalex.org/W7247615769](<https://openalex.org/W7247615769>)
- **DOI:** [https://doi.org/10.5281/zenodo.24939305](<https://doi.org/10.5281/zenodo.24939305>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Online Reviews under the Digital Services Act: Rights, Platform Practice and Out-of-Court Dispute Settlement

Matched phrase(s): Digital Services Act. Quote SHA-256: `024a23e3e5f71545e907e94de471d07b42d955c4407bcf7af9f67baeeaf5648d`; field SHA-256: `024a23e3e5f71545e907e94de471d07b42d955c4407bcf7af9f67baeeaf5648d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This independent, evidence-based book examines how the EU Digital Services Act (DSA) applies to online reviews.

Matched phrase(s): Digital Services Act. Quote SHA-256: `29e3f1bcf4d8c285512f01880df458c1e0b45a2ff72d3f23b87e201fcacca041`; field SHA-256: `e9f55ffd3da9dbd117d13e6976387d148782e3d824fbfb60f118c658e0810e80`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The book sets out the legal framework, with Germany and Greece as national-law examples; explains Article 21 dispute settlement and the European Commission's list of certified bodies; reconstructs the first Greek certification by EETT; and compares the public practice of Google Maps, Tripadvisor, Trustpilot, HolidayCheck, Booking.com and Amazon Store.

Matched phrase(s): European Commission. Quote SHA-256: `ab9567f9e07e337f3ebaaafd83baa6090b6e91b22f7e1ca7fe62f885bb4cc7c6`; field SHA-256: `e9f55ffd3da9dbd117d13e6976387d148782e3d824fbfb60f118c658e0810e80`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24939305>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24939870/files/Tsinaforniotis_2026_Online_Reviews_under_the_DSA_v1.1.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24939306>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24939306/files/Grigorios%20TsinaforniotisOnline_Reviews_under_the_DSA.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24939870>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7247615769.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7247615769.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Methods and algorithms for detecting cyber-attacks in the context of ensuring the cyber resilience of information resources in Ukraine](<https://doi.org/10.31649/vitce/3.2026.137>)

- **OpenAlex:** [https://openalex.org/W7250270250](<https://openalex.org/W7250270250>)
- **DOI:** [https://doi.org/10.31649/vitce/3.2026.137](<https://doi.org/10.31649/vitce/3.2026.137>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Information Technology and Computer Engineering; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Methods and algorithms for detecting cyber-attacks in the context of ensuring the cyber resilience of information resources in Ukraine

Matched phrase(s): cyber resilience. Quote SHA-256: `8598c27d60616b77cf19c1c204dfa31a8a239ba157a8418d9d172aa9e4ecede6`; field SHA-256: `8598c27d60616b77cf19c1c204dfa31a8a239ba157a8418d9d172aa9e4ecede6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It was determined that the contribution of detection algorithms to cyber resilience consists in the sequence "attack sign → detection method → incident classification → protective action → reducing response time → maintaining the availability, integrity, confidentiality, continuity, adaptability and recoverability of the information resource".

Matched phrase(s): cyber resilience. Quote SHA-256: `60916a8f0f801cd6a79302a57d3a96f1187fd535571a84ae3f51a55b59ec391d`; field SHA-256: `7026c47faffdd357ac9e68865cc7ba8ae022a55b9973be8e1cf1ff257e3ee5b3`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.31649/vitce/3.2026.137>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://itce.vn.ua/web/uploads/pdf/ІТКІ_23_3_2026__=-137-148.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250270250.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250270250.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [From early warning to early design: Coupling chemical foresight with safe-and-sustainable-by-design](<https://doi.org/10.14573/altex.2610071>)

- **OpenAlex:** [https://openalex.org/W7247761253](<https://openalex.org/W7247761253>)
- **DOI:** [https://doi.org/10.14573/altex.2610071](<https://doi.org/10.14573/altex.2610071>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** ALTEX; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_foresight (Research and foresight).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> From early warning to early design: Coupling chemical foresight with safe-and-sustainable-by-design

Matched phrase(s): foresight. Quote SHA-256: `fac371fcc5ec000eca55bd0c38d3890e1894b28691bbf4c2f7e98eb84c8ee709`; field SHA-256: `fac371fcc5ec000eca55bd0c38d3890e1894b28691bbf4c2f7e98eb84c8ee709`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Endocrine-disrupting chemicals have been estimated to cost the European Union about €163 billion per year, while a 2026 European Commission assessment places PFAS-related costs at about €440 billion to 2050 under current policies, up to €1.7 trillion under stringent remediation, and about €330 billion under comprehensive source control, a saving of roughly €110 billion.

Matched phrase(s): European Union. Quote SHA-256: `f95674da418a836bd3e79f8b2d9b02cfcd5f8cea33b40271b8c20c6f52f42e42`; field SHA-256: `a693fbbcc687050b16caef0ff4aa6b2b94230988d73a834a4bb84fa2d3bf8d6e`.

**Structured numbers (explicit labels only):**

- **Raw:** `€163 billion`; **normalized:** 163000000000 EUR.
  Geography: EU (raw: European Union); reference period: 2026; comparison period: -; type: level.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.14573/altex.2610071>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.altex.org/index.php/altex/article/download/3285/3061>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://pubmed.ncbi.nlm.nih.gov/43158676>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7247761253.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7247761253.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Current answers, second-hand sources: AI assistants and the EU AI Act after the Digital Omnibus](<https://doi.org/10.5281/zenodo.24927307>)

- **OpenAlex:** [https://openalex.org/W7247577202](<https://openalex.org/W7247577202>)
- **DOI:** [https://doi.org/10.5281/zenodo.24927307](<https://doi.org/10.5281/zenodo.24927307>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Current answers, second-hand sources: AI assistants and the EU AI Act after the Digital Omnibus

Matched phrase(s): AI Act, Digital Omnibus. Quote SHA-256: `ab8eec66d7b7149bc35c08416839f7490e3a0950ac74527ea132248243420a44`; field SHA-256: `ab8eec66d7b7149bc35c08416839f7490e3a0950ac74527ea132248243420a44`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> On 27 July 2026, Regulation (EU) 2026/1744 (the Digital Omnibus on AI) amended 59 parts of the EU AI Act.

Matched phrase(s): AI Act, Digital Omnibus, Digital Omnibus on AI. Quote SHA-256: `6721f407ba6c137417007fc1a7405c005242dbee8f71339b8d3bccf16a329849`; field SHA-256: `5c28cf3bf071bfbefc56431d671be93a88d6fb7f4b93ba43ba02cc61c02a180a`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24927308>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24927308/files/AI_assistants_AI_Act_after_Omnibus_2026-11-17.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24927307>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7247577202.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7247577202.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Carbon Pricing, CBAM Exposure, and Industrial Competitiveness in Morocco](<https://doi.org/10.65957/article.22>)

- **OpenAlex:** [https://openalex.org/W7247662226](<https://openalex.org/W7247662226>)
- **DOI:** [https://doi.org/10.65957/article.22](<https://doi.org/10.65957/article.22>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Positive Science - Economics; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Carbon Pricing, CBAM Exposure, and Industrial Competitiveness in Morocco

Matched phrase(s): CBAM. Quote SHA-256: `6595baefa0097c1607d880a26644a6123bf6bdfede419caeb6d160c8a1a27f07`; field SHA-256: `6595baefa0097c1607d880a26644a6123bf6bdfede419caeb6d160c8a1a27f07`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper develops a cost–innovation–reallocation framework for analysing how carbon pricing and exposure to the European Union's Carbon Border Adjustment Mechanism (CBAM) may affect the competitiveness of Morocco's phosphate-fertiliser and cement sectors.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `2e742c9421bed3137eedc815450baabb3cfbb0904aa337d77c60294940d4e706`; field SHA-256: `89b156d4c31e07305666f81c69222e61441b5d53b9fe4f1e160364edd284944f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> CBAM covers six groups of carbon-intensive products, including cement and fertilisers, and its definitive regime entered into force on 1 January 2026.

Matched phrase(s): CBAM. Quote SHA-256: `d7992fd36b59393283d25cd861b6379925b54f60a2923a2c86be5c2f9963f292`; field SHA-256: `89b156d4c31e07305666f81c69222e61441b5d53b9fe4f1e160364edd284944f`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.65957/article.22>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://positive-science.com/article/carbon_pricing_cbam_exposure_and_industrial_compet_949636D088/carbon_pricing_cbam_exposure_and_industrial_compet_949636D088.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7247662226.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7247662226.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [AI Literacy in Pharmacovigilance: Operationalising EU AI Act Article 4 and GxP training obligations: task-based competency, human oversight safeguards and inspection-ready evidence](<https://doi.org/10.5281/zenodo.25089737>)

- **OpenAlex:** [https://openalex.org/W7250379383](<https://openalex.org/W7250379383>)
- **DOI:** [https://doi.org/10.5281/zenodo.25089737](<https://doi.org/10.5281/zenodo.25089737>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> AI Literacy in Pharmacovigilance: Operationalising EU AI Act Article 4 and GxP training obligations: task-based competency, human oversight safeguards and inspection-ready evidence

Matched phrase(s): AI Act. Quote SHA-256: `4046e48a576b0d1b27822b93ac1e24c740f1882082121aaefea50adc31837de5`; field SHA-256: `4046e48a576b0d1b27822b93ac1e24c740f1882082121aaefea50adc31837de5`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It distinguishes the EU AI Act duty to support AI literacy (Regulation (EU) 2024/1689, Article 4, as amended by Regulation (EU) 2026/1744) from existing personnel-training obligations under Implementing Regulation (EU) No 520/2012, Article 10, and GVP Module I.

Matched phrase(s): AI Act. Quote SHA-256: `06fe394019d9f82cf32316403cf49791e2cf744f75a1dd968865e6b82cbfc530`; field SHA-256: `f05ec33e11cec6da49bfca6b4533d43c2a60aceefa45e5eb3d698db320fc1c5f`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25089737>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25089738/files/2026-12_wp20-ai-literacy-pv_en.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25089738>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250379383.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250379383.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [AI Hub: Managing AI use cases and EU AI Act compliance in a single web application](<https://openalex.org/W7255186255>)

- **OpenAlex:** [https://openalex.org/W7255186255](<https://openalex.org/W7255186255>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Aaltodoc (Aalto University); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** digital_laws (Digital).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> AI Hub: Managing AI use cases and EU AI Act compliance in a single web application

Matched phrase(s): AI Act. Quote SHA-256: `716510e32e2e9ab6970503d431292b9c5058d346c1552922c08c5dd29107b5ec`; field SHA-256: `716510e32e2e9ab6970503d431292b9c5058d346c1552922c08c5dd29107b5ec`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU AI Act makes it important for companies to identify the AI systems they use and assess their risks.

Matched phrase(s): AI Act. Quote SHA-256: `a153a4b6ecd5ea7a518c8cb8d0e6c547c29acfb19c7352004c28b7ed63f1d4a2`; field SHA-256: `b608a4fde617dd258361fa254c3a5a133bf218d2814224e42d15bf1c256be9e8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A structured questionnaire classifies each use case by risk under the EU AI Act.

Matched phrase(s): AI Act. Quote SHA-256: `86f7938b69078a40df36b67ac89a1b3210ad46360cc0cd730cd67c63a65459c2`; field SHA-256: `b608a4fde617dd258361fa254c3a5a133bf218d2814224e42d15bf1c256be9e8`.

**Access routes:**

- [Advertised landing page](<https://aaltodoc.aalto.fi/handle/123456789/151045>); OpenAlex OA flag: no; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Spatial-temporal graph-transformer for EU ETS allowance flow forecasting: Temporal signal strength and regime-dependent spatial coupling](<https://doi.org/10.1016/j.egyr.2026.109996>)

- **OpenAlex:** [https://openalex.org/W7243363828](<https://openalex.org/W7243363828>)
- **DOI:** [https://doi.org/10.1016/j.egyr.2026.109996](<https://doi.org/10.1016/j.egyr.2026.109996>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Energy Reports; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Spatial-temporal graph-transformer for EU ETS allowance flow forecasting: Temporal signal strength and regime-dependent spatial coupling

Matched phrase(s): EU ETS. Quote SHA-256: `5cc06459bd06269578097d6e8a851ad2a52510e358d9853c6b9b4ee610e5cc30`; field SHA-256: `5cc06459bd06269578097d6e8a851ad2a52510e358d9853c6b9b4ee610e5cc30`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We systematically evaluate whether cross-country graph coupling improves the forecasting of allowance flows in the European Union Emissions Trading System (EU ETS).

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `e540ec890f7d5b51580e81d211229ff4e756825dcc3fc9ce779dccc865b782b8`; field SHA-256: `890cc4cc4770ad9459c4d599aa9b7b976be5249a4c277d35f3234eac8a2fd904`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.egyr.2026.109996>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.sciencedirect.com/science/article/pii/S2352484726009650/pdf>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/f410dd5cc6514d3b955592cfa80cfa7b>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7243363828.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7243363828.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [One Global Measure, Multiple Climate Obligations: Reassessing CORSIA, EU ETS, Sustainable Aviation Fuels, and Regulatory Fragmentation in International Aviation](<https://doi.org/10.47363/jeesr/2026(8)334>)

- **OpenAlex:** [https://openalex.org/W7252675361](<https://openalex.org/W7252675361>)
- **DOI:** [https://doi.org/10.47363/jeesr/2026(8)334](<https://doi.org/10.47363/jeesr/2026(8)334>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Earth and Environmental Sciences Research; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> One Global Measure, Multiple Climate Obligations: Reassessing CORSIA, EU ETS, Sustainable Aviation Fuels, and Regulatory Fragmentation in International Aviation

Matched phrase(s): EU ETS. Quote SHA-256: `adeb3ce87bfa64086b3a792dd1390696d0ebc9b109aea8d6cb162c8d39922dfc`; field SHA-256: `adeb3ce87bfa64086b3a792dd1390696d0ebc9b109aea8d6cb162c8d39922dfc`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The Carbon Offsetting and Reduction Scheme for International Aviation (CORSIA) is the sole globally agreed market-based measure for carbon dioxide emissions from international aviation, yet the European Union Emissions Trading System (EU ETS) and fuel mandates continue to operate within distinct regulatory jurisdictions.

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `2cdcd98fdfd177b22a078de546178f6f313987168252c2ad4e44765ad8bf65aa`; field SHA-256: `c23a4c7f94320f208d04574897a41fb68268f0e068b1fb5fc1cda95fba49d19b`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.47363/jeesr/2026(8)334>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://srcpublishers.com/earth-environmental-sciences-res/article/download/8518/8842/31368>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252675361.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252675361.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Competitiveness of Uzbekistan’s nitrogen fertilizer industry under the EU Carbon Border Adjustment Mechanism and prospects for green ammonia as an export commodity and hydrogen carrier](<https://doi.org/10.66073/researchfocus.v5i11.1104>)

- **OpenAlex:** [https://openalex.org/W7250091734](<https://openalex.org/W7250091734>)
- **DOI:** [https://doi.org/10.66073/researchfocus.v5i11.1104](<https://doi.org/10.66073/researchfocus.v5i11.1104>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Research Focus International Scientific Journal; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Competitiveness of Uzbekistan’s nitrogen fertilizer industry under the EU Carbon Border Adjustment Mechanism and prospects for green ammonia as an export commodity and hydrogen carrier

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `243ba59d6dca1d740116dcc822cfb01fbf114768e9a99ea7ca87679adba39e0a`; field SHA-256: `243ba59d6dca1d740116dcc822cfb01fbf114768e9a99ea7ca87679adba39e0a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper estimates how the EU Carbon Border Adjustment Mechanism (CBAM), whose definitive period began in 2026, alters the cost of delivering natural-gas-based ("grey") and renewable-based ("green") ammonia from Uzbekistan to the EU.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `a33b482104da9622756aa16f6a51dcfd7ce19d26d1a8a9e76f42ddc4cd0da4ba`; field SHA-256: `8b792e6553f88058dbdb0dd7344f6fe4246e4768e701141fc7a676f587626c73`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A techno-economic model was built from three elements: the free-allocation phase-out schedule of Regulation (EU) 2023/956, the embedded-emission methodology, and an EU ETS price trajectory for 2026–2034.

Matched phrase(s): EU ETS. Quote SHA-256: `f6ef4763f52f600c362daae22549e134fbfd4f5d3794df1e6ea594d139fa1cd9`; field SHA-256: `8b792e6553f88058dbdb0dd7344f6fe4246e4768e701141fc7a676f587626c73`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> For grey ammonia the CBAM charge grows from 58 $/t in 2026 to 309 $/t in 2034, which corresponds to 82–110 % of its production cost.

Matched phrase(s): CBAM. Quote SHA-256: `391fbe353493370f404ec7a8ca0b2dd954de45a8cd37a904b0773fde68e98a26`; field SHA-256: `8b792e6553f88058dbdb0dd7344f6fe4246e4768e701141fc7a676f587626c73`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.66073/researchfocus.v5i11.1104>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://refocus.uz/index.php/rf/article/view/3043/full.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250091734.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250091734.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Artificial Intelligence, Operational Risk and Cyber Resilience in European Banks: The Role of DORA](<https://etd.adm.unipi.it/theses/available/etd-11122026-092303/>)

- **OpenAlex:** [https://openalex.org/W7253072508](<https://openalex.org/W7253072508>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Electronic Theses and Dissertations Repository (University of Pisa); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Artificial Intelligence, Operational Risk and Cyber Resilience in European Banks: The Role of DORA

Matched phrase(s): cyber resilience. Quote SHA-256: `34c40879828f9240cf8eb0e4356b7644ee8970e57d999a066545f72869922666`; field SHA-256: `34c40879828f9240cf8eb0e4356b7644ee8970e57d999a066545f72869922666`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This thesis examines whether banks’ disclosure on artificial intelligence (AI) is associated with their operational risk and cyber resilience, and whether this association differed in the first period after the Digital Operational Resilience Act (DORA) became applicable in the EU on 17 January 2025.

Matched phrase(s): cyber resilience. Quote SHA-256: `a1cbd6d64dbd5d92e15aa1beafa6d80c95b8910172c7514548d09d43a3a679ca`; field SHA-256: `d37dde46cf9c1ce5e2f1afd3e80b060a6d981b1f6bf8be26838d54e2b1e8607e`.

**Access routes:**

- [Advertised landing page](<https://etd.adm.unipi.it/theses/available/etd-11122026-092303/>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://etd.adm.unipi.it/theses/available/etd-11122026-092303/unrestricted/Thesis_Giusi_Gallo.pdf>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253072508.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253072508.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The Future of the Polish Labor Market and Continuing Education in 2040: A Foresight Analysis](<https://doi.org/10.5604/01.3001.0056.0045>)

- **OpenAlex:** [https://openalex.org/W7242572244](<https://openalex.org/W7242572244>)
- **DOI:** [https://doi.org/10.5604/01.3001.0056.0045](<https://doi.org/10.5604/01.3001.0056.0045>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Edukacja ustawiczna dorosłych; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-04; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_foresight (Research and foresight).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Future of the Polish Labor Market and Continuing Education in 2040: A Foresight Analysis

Matched phrase(s): foresight. Quote SHA-256: `4c8195f1e734a1e2b9cac5f854580fc37cee857c404c7888f960919940da46f8`; field SHA-256: `4c8195f1e734a1e2b9cac5f854580fc37cee857c404c7888f960919940da46f8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Strategic foresight methodology, based on scenario planning, produced four alternative trajectories defined by two critical uncertainties: (1) macroeconomic performance and occupational mobility and (2) the strength of worker resilience infrastructure, operationalised through Kotłowska’s (2026) CARE model (Collective AI governance, Adaptive education, Reskilling ecosystems, and Emotional resilience).

Matched phrase(s): foresight, strategic foresight. Quote SHA-256: `5fc553b53c0163dc4e5dd4cec6d3c34926d807a8a4b94ffa38bd9959bddd4f7a`; field SHA-256: `1fc91692d062ef3a22c4ee930bb8700f173a6f9363aded47353595537700f8fe`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The aim of this paper is to examine how continuing education can enable and foster occupational mobility in Poland amid the artificial intelligence (AI) revolution.

Matched phrase(s): Poland. Quote SHA-256: `da413c158a48efd00493bbe4ed4ffca64a3f39bc3b69e930d5c921f6d979d757`; field SHA-256: `1fc91692d062ef3a22c4ee930bb8700f173a6f9363aded47353595537700f8fe`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5604/01.3001.0056.0045>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Selling Carbon, Securing Competitiveness: Article 6.2 Transfers, Renewable Electricity Claims, CBAM Exposure, and Palm Oil Carbon Finance in Indonesia](<https://doi.org/10.59890/ijgsr.v4i11.25>)

- **OpenAlex:** [https://openalex.org/W7247652336](<https://openalex.org/W7247652336>)
- **DOI:** [https://doi.org/10.59890/ijgsr.v4i11.25](<https://doi.org/10.59890/ijgsr.v4i11.25>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Journal of Global Sustainable Research; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-03; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Selling Carbon, Securing Competitiveness: Article 6.2 Transfers, Renewable Electricity Claims, CBAM Exposure, and Palm Oil Carbon Finance in Indonesia

Matched phrase(s): CBAM. Quote SHA-256: `02edba0b90285a013542702212113f9dbf646a02d18e5a17e66c7f538538848b`; field SHA-256: `02edba0b90285a013542702212113f9dbf646a02d18e5a17e66c7f538538848b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Six themes emerge: Article 6 accounting and corresponding adjustments; the distinction between physical electricity, energy attribute certificates and transferable mitigation outcomes; industrial exposure to the European Union Carbon Border Adjustment Mechanism; floating solar resource and ecological constraints; high-integrity oil palm mitigation; and governance of national carbon opportunity costs.

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `967b6850d9daac14dbec9da9f387f477419d345c4ac7543631d0da23a1250df9`; field SHA-256: `731abd3ad713822891c1da564cf05677886ab2db4deccb07bd1b5480c662d29a`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.59890/ijgsr.v4i11.25>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journalijgsr.my.id/index.php/ijgsr/article/download/25/77>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7247652336.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7247652336.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Semantic Interoperability for Regulatory Reporting: Automating EU CBAM Emissions Reports](<https://doi.org/10.4018/ijswis.429171>)

- **OpenAlex:** [https://openalex.org/W7242251930](<https://openalex.org/W7242251930>)
- **DOI:** [https://doi.org/10.4018/ijswis.429171](<https://doi.org/10.4018/ijswis.429171>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Journal on Semantic Web and Information Systems; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-02; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Semantic Interoperability for Regulatory Reporting: Automating EU CBAM Emissions Reports

Matched phrase(s): CBAM. Quote SHA-256: `097a3807d012afc1c0f9be0d8ed8e5feee268f82cc94aa41d3fb2e18ffe44e34`; field SHA-256: `097a3807d012afc1c0f9be0d8ed8e5feee268f82cc94aa41d3fb2e18ffe44e34`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU Carbon Border Adjustment Mechanism (CBAM) requires importers of energy-intensive goods to report their embedded emissions.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `d1c837ae15f3aef62f2ea8d2290d299cadfd12b6aa42d7d4fd72c07155822d27`; field SHA-256: `d6bcd9bd4fcc8393d467bf35e2bcef1da7129633fe8f1cc9a037cf1967052cdd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper presents a knowledge-based system that automates the generation of XSD-valid CBAM reports.

Matched phrase(s): CBAM. Quote SHA-256: `f38da93b0f2c882319faf7ea8120ddad6bec7c19d2fa02208ba3ae99d7ae8277`; field SHA-256: `d6bcd9bd4fcc8393d467bf35e2bcef1da7129633fe8f1cc9a037cf1967052cdd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Its core is a CBAM Common Data Model, a modular OWL ontology network with controlled vocabularies derived from official EU code lists.

Matched phrase(s): CBAM. Quote SHA-256: `180015ce344a605f23cbe144b4ad929875f7aad2e4b2f08d2fd82f0f250286a7`; field SHA-256: `d6bcd9bd4fcc8393d467bf35e2bcef1da7129633fe8f1cc9a037cf1967052cdd`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.4018/ijswis.429171>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Institutionalizing European Research Area Principles in Georgian Universities through Research Ethics Governance](<https://doi.org/10.52340/healthecosoc.2026.10.03.13>)

- **OpenAlex:** [https://openalex.org/W7242191911](<https://openalex.org/W7242191911>)
- **DOI:** [https://doi.org/10.52340/healthecosoc.2026.10.03.13](<https://doi.org/10.52340/healthecosoc.2026.10.03.13>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Health Policy Economics and Sociology; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-02; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Institutionalizing European Research Area Principles in Georgian Universities through Research Ethics Governance

Matched phrase(s): European Research Area. Quote SHA-256: `6d32c12d7e41c2ac823457ab664bd41780c4266213597092dc8da8457776bb6e`; field SHA-256: `6d32c12d7e41c2ac823457ab664bd41780c4266213597092dc8da8457776bb6e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Introduction: Research ethics is an important component of responsible research governance within the European Research Area (ERA).

Matched phrase(s): European Research Area. Quote SHA-256: `990f6a88366128af1071db2a157ceb0ffdbe05fbf9acb4af832cc1a9373c5415`; field SHA-256: `0aa13dc142ca3a8bb16cb8e761fde50893244a616bcbd1cb219821ce5469330e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.52340/healthecosoc.2026.10.03.13>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://heconomic.cu.edu.ge/index.php/healthecosoc/article/download/12225/11651>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7242191911.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7242191911.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [ENHANCING CYBER RESILIENCE OF MILITARY INFORMATION AND COMMUNICATION SYSTEMS IN UKRAINE: A ZERO-TRUST-BASED APPROACH](<https://doi.org/10.70286/isu-02.12.2026.020>)

- **OpenAlex:** [https://openalex.org/W7252052983](<https://openalex.org/W7252052983>)
- **DOI:** [https://doi.org/10.70286/isu-02.12.2026.020](<https://doi.org/10.70286/isu-02.12.2026.020>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-02; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> ENHANCING CYBER RESILIENCE OF MILITARY INFORMATION AND COMMUNICATION SYSTEMS IN UKRAINE: A ZERO-TRUST-BASED APPROACH

Matched phrase(s): cyber resilience. Quote SHA-256: `51e96c6e987333c8193277626f47dd4834bc997af7c008b08734a393684ef56e`; field SHA-256: `51e96c6e987333c8193277626f47dd4834bc997af7c008b08734a393684ef56e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The security of military ICS therefore requires a shift from a predominantly preventive understanding of cybersecurity towards a comprehensive approach based on cyber resilience.

Matched phrase(s): cyber resilience. Quote SHA-256: `7f537693d37b0ba4c212db322acf5598f6f884972f98c40b6cf8e4d23f2547ed`; field SHA-256: `1c9ea72fc582472ae04e2a47fb92c0a0eeed1467c3140a5bb966865db3b5d50f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Ukrainian researchers have also addressed the problem of cyber resilience in the context of evolving cyber threats.

Matched phrase(s): cyber resilience. Quote SHA-256: `6aebd815c93e60c0092fea1574b02bb14fdd62ccab0db963b16914015771800a`; field SHA-256: `1c9ea72fc582472ae04e2a47fb92c0a0eeed1467c3140a5bb966865db3b5d50f`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.70286/isu-02.12.2026.020>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://doi.org/10.70286/isu-02.12.2026.020>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252052983.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252052983.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Carbon Border Adjustment Mechanism: Impacts on Saudi Arabia’s Economy and Some Possible Policy Responses](<https://doi.org/10.30573/ks--2026-dp67>)

- **OpenAlex:** [https://openalex.org/W7247152490](<https://openalex.org/W7247152490>)
- **DOI:** [https://doi.org/10.30573/ks--2026-dp67](<https://doi.org/10.30573/ks--2026-dp67>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-02; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Carbon Border Adjustment Mechanism: Impacts on Saudi Arabia’s Economy and Some Possible Policy Responses

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `726bea2b21fdc587f1ed687153e2fcbc11e8fdfdd075c83a26d33ee0da916612`; field SHA-256: `726bea2b21fdc587f1ed687153e2fcbc11e8fdfdd075c83a26d33ee0da916612`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> What does the European Union’s (EU) Carbon Border Adjustment Mechanism (CBAM) mean for Saudi Arabia, a major energy exporter with administered domestic energy prices and no carbon price?

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `c6088676a6b718c7ec7cbc0c08ea8098b42f37b73187302857ab9dea5b6a0fca`; field SHA-256: `73fbe3a0e6fcb2ed4aec63fe38a2c4e9e4d3987fc151ab7ab02d52dbce39579b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Using the ENVISAGE global computable general equilibrium (CGE) model, with product-level detail for CBAM-covered commodities, we find that the CBAM has a negligible effect on the Saudi economy, and that energy price reform would more than offset its cost.

Matched phrase(s): CBAM. Quote SHA-256: `5861b31cbadf26edc7ffdf4c7d09393ab28325cec620c91f198dd611a172c22e`; field SHA-256: `73fbe3a0e6fcb2ed4aec63fe38a2c4e9e4d3987fc151ab7ab02d52dbce39579b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We also find that the CBAM strengthens the case for a Saudi emissions trading system (ETS) only if carbon border measures spread beyond the EU.

Matched phrase(s): CBAM, Emissions Trading System. Quote SHA-256: `3356c228025101d85c0d7f4b44258a27070e23728f57bb3270e04438c7a9f3d7`; field SHA-256: `73fbe3a0e6fcb2ed4aec63fe38a2c4e9e4d3987fc151ab7ab02d52dbce39579b`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.30573/ks--2026-dp67>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.kapsarc.org/media/fipnpol4/dp00600.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7247152490.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7247152490.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [PATH2EOSCUK Scoping a path to a UK node of the European Open Science Cloud final event](<https://doi.org/10.5281/zenodo.24723851>)

- **OpenAlex:** [https://openalex.org/W7248762193](<https://openalex.org/W7248762193>)
- **DOI:** [https://doi.org/10.5281/zenodo.24723851](<https://doi.org/10.5281/zenodo.24723851>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> PATH2EOSCUK Scoping a path to a UK node of the European Open Science Cloud final event

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `c5affaf820d758d2c0c8ca51e0140a0e4880fde0e95a7c0de9f5a32b91a3c7c6`; field SHA-256: `c5affaf820d758d2c0c8ca51e0140a0e4880fde0e95a7c0de9f5a32b91a3c7c6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Open Science Cloud (EOSC) is developing a federated environment to support open and collaborative research across Europe.

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `119beb5959ce45b33f8ac7bc1eb2178c86faad53329d14fece122185910ae560`; field SHA-256: `0ee8e2c125f1cfc52ea15c0eec699c7fb646d1d7bd9df16742ac85fb9ba5fa95`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The UK has significant strengths in digital research infrastructure, including trusted research environments, data services, high-performance computing and open research expertise and UK organisations have been involved in many European Commission funded projects to establish and implement EOSC but activity across the UK remains fragmented.

Matched phrase(s): European Commission. Quote SHA-256: `aec171977534ae750d403a5f24cce2eeb625cfc647498b61520ab4490d459c51`; field SHA-256: `0ee8e2c125f1cfc52ea15c0eec699c7fb646d1d7bd9df16742ac85fb9ba5fa95`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24723851>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24723852/files/PATH2EOSCUK_Final_Webinar_23112026.pptx.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24723852>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7248762193.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7248762193.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Ontological Power Europe: The EU as a World‐Maker Through the Critical Raw Materials Act and the European Union Deforestation‐Free Products Regulation](<https://doi.org/10.1111/jcms.70184>)

- **OpenAlex:** [https://openalex.org/W7242320277](<https://openalex.org/W7242320277>)
- **DOI:** [https://doi.org/10.1111/jcms.70184](<https://doi.org/10.1111/jcms.70184>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Ghent University Academic Bibliography (Ghent University); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Ontological Power Europe: The EU as a World‐Maker Through the Critical Raw Materials Act and the European Union Deforestation‐Free Products Regulation

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `7ec97860ae386a675666bc430afdd24d7d7b54895bcdc97642e3bd2065e6dd02`; field SHA-256: `7ec97860ae386a675666bc430afdd24d7d7b54895bcdc97642e3bd2065e6dd02`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The potential of the concept and the analytical framework is illustrated with an assessment of two important policy areas of the EU's Green Deal – specifically the Critical Raw Materials Act and the EU Deforestation Regulation (EUDR) – based on secondary literature and document analysis.

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `2e5d9017dd17bb3e5fd05be29029decc9ab197d2dca8bc44066eb190d108df6d`; field SHA-256: `e8a25d467178723698390b77503b2cefd7c8575a20741fa039d9366749c293ab`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1111/jcms.70184>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Norway: Financial Sector Assessment Program-Technical Note on Cyber Resilience and Financial Stability](<https://doi.org/10.5089/9798229067171.002>)

- **OpenAlex:** [https://openalex.org/W7241945951](<https://openalex.org/W7241945951>)
- **DOI:** [https://doi.org/10.5089/9798229067171.002](<https://doi.org/10.5089/9798229067171.002>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** IMF Staff Country Reports; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Norway: Financial Sector Assessment Program-Technical Note on Cyber Resilience and Financial Stability

Matched phrase(s): cyber resilience. Quote SHA-256: `58611cb36507d6a7da1767b4f1f324c8e4c5191729d2cb528cf96c98082db542`; field SHA-256: `58611cb36507d6a7da1767b4f1f324c8e4c5191729d2cb528cf96c98082db542`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Norway’s financial sector is among the most digitalized in Europe and relies extensively on electronic payments, digital banking services, and interconnected financial infrastructures.

Matched phrase(s): Europe. Quote SHA-256: `87d12b3c21697ecc73ef0a265ff23b5487a6179a47f38d13036b89cb7ed9cc6b`; field SHA-256: `6575cf178a5cc5abf7f6d7e9c6103f7fd11e10317a18a9a79106454d5c5678d7`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5089/9798229067171.002>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Manuscript title: can container shipping achieve an environmental-economic win–win under the EU emissions trading system?](<https://doi.org/10.1016/j.eswa.2026.135597>)

- **OpenAlex:** [https://openalex.org/W7254772359](<https://openalex.org/W7254772359>)
- **DOI:** [https://doi.org/10.1016/j.eswa.2026.135597](<https://doi.org/10.1016/j.eswa.2026.135597>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Expert Systems with Applications; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Manuscript title: can container shipping achieve an environmental-economic win–win under the EU emissions trading system?

Matched phrase(s): Emissions Trading System. Quote SHA-256: `10c7a45b4160ab1ea9b983013d913a96db10870cb548859cd7a51dc0941ec9fc`; field SHA-256: `10c7a45b4160ab1ea9b983013d913a96db10870cb548859cd7a51dc0941ec9fc`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.eswa.2026.135597>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Making the cap credible: An assessment of the Commission’s EU ETS reform proposal in anticipation of the next reform](<https://doi.org/10.48485/pik.2026.49>)

- **OpenAlex:** [https://openalex.org/W7250209799](<https://openalex.org/W7250209799>)
- **DOI:** [https://doi.org/10.48485/pik.2026.49](<https://doi.org/10.48485/pik.2026.49>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Publication Database PIK (Potsdam Institute for Climate Impact Research (PIK)); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Making the cap credible: An assessment of the Commission’s EU ETS reform proposal in anticipation of the next reform

Matched phrase(s): EU ETS. Quote SHA-256: `43091e101358f045c7cac3e436efd42ccd1ab1b8c719d77e48ae709222ef55f7`; field SHA-256: `43091e101358f045c7cac3e436efd42ccd1ab1b8c719d77e48ae709222ef55f7`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Commission (EC) has proposed a reform of the EU Emissions Trading System (ETS) with the declared aim of accelerating private investment in clean technologies.

Matched phrase(s): Emissions Trading System. Quote SHA-256: `b3ab341fdd07a27df7580bca9040fbbb583f0d2b333fc04f6e9fdb559691e291`; field SHA-256: `ede0f5a174f6dc2ef5ada46ade1b8ac9b6cf577678e3837012d2848345805b4d`.

**Access routes:**

- [Advertised landing page](<https://publications.pik-potsdam.de/pubman/item/item_35658>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.48485/pik.2026.49>); OpenAlex OA flag: yes; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://publications.pik-potsdam.de/pubman/item/item_35658_1/component/file_35659/Ariadne-report_EU-ETS-reform_December2026.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250209799.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250209799.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Integrating carbon doxide removal into the EU Emissions Trading System](<https://doi.org/10.18449/2026c49>)

- **OpenAlex:** [https://openalex.org/W7252414177](<https://openalex.org/W7252414177>)
- **DOI:** [https://doi.org/10.18449/2026c49](<https://doi.org/10.18449/2026c49>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** German Institute for International and Security Affairs; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Integrating carbon doxide removal into the EU Emissions Trading System

Matched phrase(s): Emissions Trading System. Quote SHA-256: `a8839bd9f82c7c49240b9872bafa50d5afdcecf99f41950a743cc2f0668cf3a9`; field SHA-256: `a8839bd9f82c7c49240b9872bafa50d5afdcecf99f41950a743cc2f0668cf3a9`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.18449/2026c49>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.swp-berlin.org/publications/products/comments/2026C49_Carbon_Dioxide_Removal.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252414177.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252414177.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Cybersecurity management models in higher education institutions according to NIS2 requirements](<https://doi.org/10.53486/tids2026.34>)

- **OpenAlex:** [https://openalex.org/W7249990951](<https://openalex.org/W7249990951>)
- **DOI:** [https://doi.org/10.53486/tids2026.34](<https://doi.org/10.53486/tids2026.34>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Cybersecurity management models in higher education institutions according to NIS2 requirements

Matched phrase(s): NIS2. Quote SHA-256: `baef3d510fbe97745a77a672f7fa034880ca9650d78258506e4c2a847c576eb4`; field SHA-256: `baef3d510fbe97745a77a672f7fa034880ca9650d78258506e4c2a847c576eb4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU NIS2 Directive establishes a regulatory framework that strengthens cybersecurity obligations, including risk management, incident reporting, policy implementation, and staff awareness.

Matched phrase(s): NIS2. Quote SHA-256: `76df93fddae3732c9bb2ce0bd40eea13b7897cc0d16e9153578fa1bc344a8ce0`; field SHA-256: `18b492647b3cb56a2ff027064aaed53ccb3153191f5b4cc99279a700d9b198b2`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A comparative mapping illustrates how these models help HEIs achieve compliance with NIS2 requirements while enhancing their overall cybersecurity posture.

Matched phrase(s): NIS2. Quote SHA-256: `bf8c369c41cf915ba2179c0236f420fb7833e2aa88106dc87f82c30d65a5fc5d`; field SHA-256: `18b492647b3cb56a2ff027064aaed53ccb3153191f5b4cc99279a700d9b198b2`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.53486/tids2026.34>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://irek.ase.md:443/xmlui/bitstream/123456789/5632/1/34_TIDS%202026_p278-283.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7249990951.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7249990951.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Carbon leakage under the EU emissions trading system: The role of carbon pricing and policy interactions](<https://doi.org/10.1016/j.eap.2026.12.012>)

- **OpenAlex:** [https://openalex.org/W7247714005](<https://openalex.org/W7247714005>)
- **DOI:** [https://doi.org/10.1016/j.eap.2026.12.012](<https://doi.org/10.1016/j.eap.2026.12.012>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Economic Analysis and Policy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Carbon leakage under the EU emissions trading system: The role of carbon pricing and policy interactions

Matched phrase(s): Emissions Trading System. Quote SHA-256: `19493242a9d8ab0e242c905477df2700548d5c0740bbc67970882ff7221a18f7`; field SHA-256: `19493242a9d8ab0e242c905477df2700548d5c0740bbc67970882ff7221a18f7`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper investigates the impact of carbon pricing and environmental policy stringency on carbon leakage under the European Union Emissions Trading System (EU ETS) during its third phase (2013–2018).

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `91f169e48a56b9e3ca2db318a5a2727ca79e971a7beebdc5bb8d2704416c32cf`; field SHA-256: `8c1b3fec3fbe1b9d5085d4941e332ee2aa16098146be8720cfae9fe282d870a8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Using a bilateral panel dataset of 19 EU ETS member countries and 59 trading partners, we estimate the effect of EU ETS allowance prices and complementary policy instruments on CO₂ emissions embodied in imports, a consumption-based proxy for international carbon leakage.

Matched phrase(s): EU ETS. Quote SHA-256: `5cd428b708c29056195ebd360ba74c84ac997b35b027310e3275a93e4aab6a77`; field SHA-256: `8c1b3fec3fbe1b9d5085d4941e332ee2aa16098146be8720cfae9fe282d870a8`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.eap.2026.12.012>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.sciencedirect.com/science/article/pii/S0313592626005850/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7247714005.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7247714005.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Operationalising Foresight in AI and Cybersecurity: An Action Roadmapping Approach](<https://doi.org/10.17323/fstig.2026.32239>)

- **OpenAlex:** [https://openalex.org/W7250209278](<https://openalex.org/W7250209278>)
- **DOI:** [https://doi.org/10.17323/fstig.2026.32239](<https://doi.org/10.17323/fstig.2026.32239>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Foresight-Russia; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_foresight (Research and foresight).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Operationalising Foresight in AI and Cybersecurity: An Action Roadmapping Approach

Matched phrase(s): foresight. Quote SHA-256: `a5dde148a8c411b8c166269b51b9af8761e7cf8597f30b48180827c33fa2e9fd`; field SHA-256: `a5dde148a8c411b8c166269b51b9af8761e7cf8597f30b48180827c33fa2e9fd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This study examines how strategic foresight can move beyond identifying emerging developments towards recommending coordinated action.

Matched phrase(s): foresight, strategic foresight. Quote SHA-256: `07ae7dc5f2b7470c85db2ce6b9a55bea90a5367717d2aeebd8add134dd09bcf8`; field SHA-256: `3ac62f848d00bb94c48420401f0881faaf933726042fc56c093532adc39fec08`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Building on a multi-year programme of AI-cybersecurity foresight undertaken for the European Union Agency for Cybersecurity (ENISA), which synthesised more than 300,000 scientific publication and patent data points into 30 priority trends and five strategic clusters, the paper applies and advances an Action Roadmapping (AR) approach.

Matched phrase(s): foresight. Quote SHA-256: `54140e085d261e6aae7c571a334555a9d593eef9e518250fb448d779d9c53cd4`; field SHA-256: `3ac62f848d00bb94c48420401f0881faaf933726042fc56c093532adc39fec08`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Cross-roadmap analysis identifies interdependencies between the five portfolios, including shared detection, provenance and certification infrastructures, common foresight functions, and tensions between defensive capabilities and auditability requirements.

Matched phrase(s): foresight. Quote SHA-256: `0b01c8cba8f3a880c7f4921ac6b26889c68e6f42489680b98f8919310762d7b2`; field SHA-256: `3ac62f848d00bb94c48420401f0881faaf933726042fc56c093532adc39fec08`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper positions Action Roadmapping as a configurable and renewable foresight architecture for translating anticipatory intelligence into coordinated intervention, capability development and longer-term resilience

Matched phrase(s): foresight. Quote SHA-256: `32a1326bcd413d1ececa8dcb998a81fd2a870ef153e7800daebbb2618f2cb816`; field SHA-256: `3ac62f848d00bb94c48420401f0881faaf933726042fc56c093532adc39fec08`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.17323/fstig.2026.32239>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://foresight-journal.hse.ru/article/download/32239/33868>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250209278.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250209278.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [O'zbekistonda CO2 emissiyalarining omilli dekompozitsiyasi va sanoat eksportiga Yevropa Ittifoqi uglerod chegara mexanizmi (CBAM) ta'sirini baholash](<https://doi.org/10.68372/afa48x89>)

- **OpenAlex:** [https://openalex.org/W7242336151](<https://openalex.org/W7242336151>)
- **DOI:** [https://doi.org/10.68372/afa48x89](<https://doi.org/10.68372/afa48x89>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** AGROBUSINESS SCIENCE AND TECHNOLOGY; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> O'zbekistonda CO2 emissiyalarining omilli dekompozitsiyasi va sanoat eksportiga Yevropa Ittifoqi uglerod chegara mexanizmi (CBAM) ta'sirini baholash

Matched phrase(s): CBAM. Quote SHA-256: `ceaa51181a0235d2e176e8865c69f265ef91217043333c2f29b84e7372d07f7e`; field SHA-256: `ceaa51181a0235d2e176e8865c69f265ef91217043333c2f29b84e7372d07f7e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> What drove this outcome, and how well has it prepared the country's exports for the EU Carbon Border Adjustment Mechanism (CBAM)?

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `9cec77533d423f94a7f84e9e8aaffa178f47eea5fc22919ed87ffa5928e2cfe1`; field SHA-256: `04d469e9bce067acb08819a8c9e82bd3d85bba2eb4480dfdc4c0c9be1102e296`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We combine a Kaya-based logarithmic mean Divisia index (LMDI) decomposition with a product-level estimate of CBAM costs.

Matched phrase(s): CBAM. Quote SHA-256: `02a171691b6b9254ca3073d31c0026578e41f124632021460c090de1a1b2324c`; field SHA-256: `04d469e9bce067acb08819a8c9e82bd3d85bba2eb4480dfdc4c0c9be1102e296`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> CBAM exposure is narrow: nitrogen and compound fertilisers account for 89% of the value of covered exports.

Matched phrase(s): CBAM. Quote SHA-256: `ea09b03cd530ad7f9eb11ae6f6a50483d2e350110a41b6d3e0e43a5e6d8494ea`; field SHA-256: `04d469e9bce067acb08819a8c9e82bd3d85bba2eb4480dfdc4c0c9be1102e296`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Using 2024 trade data and the European Commission's default values, annual CBAM payments rise from €33.5 million in 2026 to €95.6 million in 2034, while verified emissions data would save about €113 million.

Matched phrase(s): CBAM. Quote SHA-256: `f1a1f94361dec7b1309af7c4836eeea946485c9f6565633f439de8731b835d4f`; field SHA-256: `04d469e9bce067acb08819a8c9e82bd3d85bba2eb4480dfdc4c0c9be1102e296`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.68372/afa48x89>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://agrobiznesjournal.uz/index.php/ast/article/download/581/591>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7242336151.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7242336151.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [NON-GOVERNMENTAL ORGANIZATIONS AS DRIVERS OF OPEN SCIENCE DEVELOPMENT IN UKRAINE](<https://doi.org/10.56197/2786-5827/2026-5-4-8>)

- **OpenAlex:** [https://openalex.org/W7242465956](<https://openalex.org/W7242465956>)
- **DOI:** [https://doi.org/10.56197/2786-5827/2026-5-4-8](<https://doi.org/10.56197/2786-5827/2026-5-4-8>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Scientific bulletin of International Association of scientists. Series: Economy, management, security, technologies; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> NON-GOVERNMENTAL ORGANIZATIONS AS DRIVERS OF OPEN SCIENCE DEVELOPMENT IN UKRAINE

Matched phrase(s): open science. Quote SHA-256: `1f48595b6cbb57acdee57afb5e07a0c0c44a65d3b921b0e2f68266ca9df1117a`; field SHA-256: `1f48595b6cbb57acdee57afb5e07a0c0c44a65d3b921b0e2f68266ca9df1117a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines the role of non-governmental organisations as institutional drivers of open science and citizen science in Ukraine in the context of martial law, crisis-related challenges, and European integration.

Matched phrase(s): open science. Quote SHA-256: `840eda61d36b564ceaad861d579595f9a9760e0e81a60e46bd1bde162d1cebd4`; field SHA-256: `11c12f0d189a60eab0b6e5c8323349f49975629a907859c253bb53b7380b5a46`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The study establishes that Ukrainian non-governmental organisations shape the infrastructure of contemporary research and play a pivotal role in four strategic areas: transforming values and promoting academic integrity; providing practical tools and technological support for open data exchange; democratising knowledge through horizontal collaboration among the scientific community, business, and society; and facilitating Ukraine’s integration into the European Research Area through grant-related activities.

Matched phrase(s): European Research Area. Quote SHA-256: `c05b86d10957c4ab25881c7e26920f68278329ed96f44c56dfc1089faa1ba966`; field SHA-256: `11c12f0d189a60eab0b6e5c8323349f49975629a907859c253bb53b7380b5a46`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.56197/2786-5827/2026-5-4-8>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://man.org.ua/nv/index.php/about/article/download/425/492>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7242465956.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7242465956.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Monitoring of the implementation of the Road Map of Ukraine’s integration into the European Research Area until 2027 for the 1st quarter of 2026](<https://doi.org/10.35668/2520-6524-978-966-479-194-3>)

- **OpenAlex:** [https://openalex.org/W7253592435](<https://openalex.org/W7253592435>)
- **DOI:** [https://doi.org/10.35668/2520-6524-978-966-479-194-3](<https://doi.org/10.35668/2520-6524-978-966-479-194-3>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Monitoring of the implementation of the Road Map of Ukraine’s integration into the European Research Area until 2027 for the 1st quarter of 2026

Matched phrase(s): European Research Area. Quote SHA-256: `a8770880ef36dbdf30bae79eb6fc84a571bf6a7ff217ab9cc3386360d88067eb`; field SHA-256: `a8770880ef36dbdf30bae79eb6fc84a571bf6a7ff217ab9cc3386360d88067eb`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The analytical report was prepared based on the results of the monitoring of the implementation of the Roadmap for Ukraine’s integration into the European Research Area until 2027 for the first quarter of 2026, conducted by the State Scientific Institution “Ukrainian Institute of Scientific and Technical Expertise and Information” (UkrISTEI) in accordance with clause 1.5 of the Calendar Plan for the implementation of the NDR “Monitoring the achievement of indicators of the Roadmap of Ukraine’s integration into the European Research Area”.

Matched phrase(s): European Research Area. Quote SHA-256: `c30bef69d7010d3cb02e4d51f9de41c23bc3a810c236cf9090ad6db68db34d99`; field SHA-256: `d6091f17b6c5d564708197e67c1b1191cd9b14bfcba058a4f6d030cfe7a5d64e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The study was carried out with the aim of determining the state of implementation of the tasks of the Road Map for the 1st quarter of 2026, as a basis for ensuring the implementation of the Structural Policies and Actions of the Road Map of Ukraine’s integration into the European Research Area by 2027.

Matched phrase(s): European Research Area. Quote SHA-256: `03d12efe1239c1a72adf5ad5c93b8b61fbfb9e6c8445f23772259b0cf7affda5`; field SHA-256: `d6091f17b6c5d564708197e67c1b1191cd9b14bfcba058a4f6d030cfe7a5d64e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> According to the results of the study, the authors concluded that as a result of the implementation of the tasks of the Road Map of Ukraine’s integration into the European Research Area for the period up to 2027, a significant scientific-technical, regulatory-legal, informational, methodical, organizational resource was created in the first quarter of 2026, which will serve as a basis for ensuring the implementation of the Structural Policies and Actions of the Road Map within the specified time frame.

Matched phrase(s): European Research Area. Quote SHA-256: `1664e8fd3b34627cda51fcf829df12fcb71d905632fbd41ad400313dda8d73e3`; field SHA-256: `d6091f17b6c5d564708197e67c1b1191cd9b14bfcba058a4f6d030cfe7a5d64e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.35668/2520-6524-978-966-479-194-3>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.ukrintei.ua/sites/default/files/ad-monitorynh-dk-yedp-1-kv-2026.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7253592435.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7253592435.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Lock-In of Mineral Value Chain Positions Under CBAM: Evidence from City-Industry Linkages in China](<https://doi.org/10.3390/su182312224>)

- **OpenAlex:** [https://openalex.org/W7241658689](<https://openalex.org/W7241658689>)
- **DOI:** [https://doi.org/10.3390/su182312224](<https://doi.org/10.3390/su182312224>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Sustainability; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Lock-In of Mineral Value Chain Positions Under CBAM: Evidence from City-Industry Linkages in China

Matched phrase(s): CBAM. Quote SHA-256: `0f84f8ece4c5a11852dfe1adc0e1b376c85c06446bc0d797f90b4f0a6acccb69`; field SHA-256: `0f84f8ece4c5a11852dfe1adc0e1b376c85c06446bc0d797f90b4f0a6acccb69`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper examines how the EU’s CBAM influences the location decisions of mineral processors in China and whether spatial reorganisation delivers emissions reductions or displaces environmental burdens.

Matched phrase(s): CBAM. Quote SHA-256: `9ec12834779476b67c6f9049bedf652d0270a6151a2ae3a72880858ef56fc519`; field SHA-256: `e91360da05f149f915aafd045d63c5adf6cbaab5441271e7cfa2c45a30c8d3c8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Using firm-level data on rare earth, lithium, and cobalt processors across cities (2015–2024) combined with infrastructure metrics and emissions accounting, we employ difference-in-differences and instrumental variable strategies to trace CBAM’s transmission through infrastructure, labour, and energy channels.

Matched phrase(s): CBAM. Quote SHA-256: `d375f9dd8f0f47eaf707cf6d65906c4c0ccdf6aeb99392c56b30d06c59cd584b`; field SHA-256: `e91360da05f149f915aafd045d63c5adf6cbaab5441271e7cfa2c45a30c8d3c8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> CBAM exposure triggers significant output contraction and employment loss in coastal hubs while accelerating relocation toward resource-rich interior cities.

Matched phrase(s): CBAM. Quote SHA-256: `af5b15d394521cc6c80c5184544aee698c0d31a3b19106f6445e4297d9228c8c`; field SHA-256: `e91360da05f149f915aafd045d63c5adf6cbaab5441271e7cfa2c45a30c8d3c8`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/su182312224>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.mdpi.com/2071-1050/18/23/12224/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7241658689.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7241658689.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [EU Critical Raw Materials Act (CRMA)](<https://doi.org/10.4337/9781800885240.eu.critical.raw.materials.crma>)

- **OpenAlex:** [https://openalex.org/W7241619205](<https://openalex.org/W7241619205>)
- **DOI:** [https://doi.org/10.4337/9781800885240.eu.critical.raw.materials.crma](<https://doi.org/10.4337/9781800885240.eu.critical.raw.materials.crma>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Edward Elgar Publishing eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> EU Critical Raw Materials Act (CRMA)

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `cb4a7c6e852dafacb6d9512a03ebf6e59869829d6bf410bcc1256f63e007ad23`; field SHA-256: `cb4a7c6e852dafacb6d9512a03ebf6e59869829d6bf410bcc1256f63e007ad23`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.4337/9781800885240.eu.critical.raw.materials.crma>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Deterministic Pre-Deal Financial & EU Cyber Resilience Act (CRA) Auditing: An Open Evaluation Methodology](<https://doi.org/10.5281/zenodo.24662675>)

- **OpenAlex:** [https://openalex.org/W7240931003](<https://openalex.org/W7240931003>)
- **DOI:** [https://doi.org/10.5281/zenodo.24662675](<https://doi.org/10.5281/zenodo.24662675>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-29; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Deterministic Pre-Deal Financial & EU Cyber Resilience Act (CRA) Auditing: An Open Evaluation Methodology

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `1dac03aecafe24037c8e9604c4596b39d15059ad53b8ccd636e2340064a03de9`; field SHA-256: `1dac03aecafe24037c8e9604c4596b39d15059ad53b8ccd636e2340064a03de9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This technical report presents the open evaluation methodology developed by EstiloFlow (estiloflow.com / estiloapp.com) across two institutional verification domains: (1) Pre-Deal Startup Financial & Pitch Deck Auditing and (2) Outside-In EU Cyber Resilience Act (Regulation (EU) 2024/2847) Readiness Verification, alongside an open 25-case synthetic evaluation benchmark (estilo-audit-eval-25).

Matched phrase(s): Cyber Resilience Act, Regulation (EU) 2024/2847, cyber resilience. Quote SHA-256: `bc53a6964c36bbb4a742299befefe7f90b940eedd3862cd5227ea813d127d479`; field SHA-256: `35eaa4dcd3701ec3772c6c9adf1524a05c9643f697a339b9356f2023d10a7276`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24662675>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24662676/files/EstiloFlow-Deterministic-Audit-Methodology-2026.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24662676>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7240931003.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7240931003.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Serbia’s Response to the EU Carbon Border Adjustment Mechanism: Domestic Carbon Pricing, Electricity Trade, and Generation](<https://doi.org/10.66050/r5cbsr38>)

- **OpenAlex:** [https://openalex.org/W7240528528](<https://openalex.org/W7240528528>)
- **DOI:** [https://doi.org/10.66050/r5cbsr38](<https://doi.org/10.66050/r5cbsr38>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Journal of Disaster Risk Management; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-28; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Serbia’s Response to the EU Carbon Border Adjustment Mechanism: Domestic Carbon Pricing, Electricity Trade, and Generation

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `77f1cba6338992800fa3db9ec2d7e374418f63fb4863474022aeb7c5137126f1`; field SHA-256: `77f1cba6338992800fa3db9ec2d7e374418f63fb4863474022aeb7c5137126f1`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union’s Carbon Border Adjustment Mechanism creates economic incentives for trading partners to introduce domestic carbon pricing.

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `66c44a6ad862aadfe1161258a27d0b912e8411557f3438f5b4d38e1d5f1df89a`; field SHA-256: `6c745fefd3c277a75c8bde5d2bac732828fd38e5440e88571fb3734156bdc459`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.66050/r5cbsr38>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Machine-Checked Proofs as Audit Evidence: A Measured Case Study on AWS Cedar and the EU Cyber Resilience Act](<https://doi.org/10.5281/zenodo.24630603>)

- **OpenAlex:** [https://openalex.org/W7240557705](<https://openalex.org/W7240557705>)
- **DOI:** [https://doi.org/10.5281/zenodo.24630603](<https://doi.org/10.5281/zenodo.24630603>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-28; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Machine-Checked Proofs as Audit Evidence: A Measured Case Study on AWS Cedar and the EU Cyber Resilience Act

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `880580eb29fb3e728d3184173d50801ad8cacd2a38d5c622a8012a0529b1e22c`; field SHA-256: `880580eb29fb3e728d3184173d50801ad8cacd2a38d5c622a8012a0529b1e22c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Claims are linked to the clauses of Annex I of the EU Cyber Resilience Act (Regulation (EU) 2024/2847), and the brief reports any claim that loses cover between two versions.

Matched phrase(s): Cyber Resilience Act, Regulation (EU) 2024/2847, cyber resilience. Quote SHA-256: `f1cde163b8ac47b40ef974d278c7ff8081739e6636c75dff4ac3300a6ddd7ce2`; field SHA-256: `dac1a5d483303b39eef839ea4b98cf49f94fa242013bd7e36eb714b69443291a`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24630603>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24630604/files/McMorrow-2026-Machine-Checked-Proofs-as-Audit-Evidence.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24630604>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7240557705.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7240557705.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Quantifying CBAM impacts on EU imports: Assessment and scenario-based analysis of iron and steel sector](<https://doi.org/10.1016/j.jclepro.2026.149971>)

- **OpenAlex:** [https://openalex.org/W7240252469](<https://openalex.org/W7240252469>)
- **DOI:** [https://doi.org/10.1016/j.jclepro.2026.149971](<https://doi.org/10.1016/j.jclepro.2026.149971>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Cleaner Production; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Quantifying CBAM impacts on EU imports: Assessment and scenario-based analysis of iron and steel sector

Matched phrase(s): CBAM. Quote SHA-256: `198a33ec659e9a308770c4233f8cc56cf706de89a54a24da05c44326afc15d07`; field SHA-256: `198a33ec659e9a308770c4233f8cc56cf706de89a54a24da05c44326afc15d07`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper develops a framework to quantify the economic and environmental implications of the EU Carbon Border Adjustment Mechanism (CBAM) for iron & steel imports and to evaluate mitigation strategies for European companies.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `2bdec9db6ef7775f036853f433fb6e552cc4bed95c2551993ebde8644e45c728`; field SHA-256: `66bb61158b687f3aa11b1de81bd09949a7ae086690d9a6c19327bf9ccff51b87`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> On the one hand, the work computes CBAM incidence and embodied CO 2 for the 147 product codes imported from seven major extra-EU suppliers, obtaining heatmaps for costs and emission exposure of each product–supplier combination.

Matched phrase(s): CBAM. Quote SHA-256: `7c10e83d8a41cdd0f280eccfe916a6993e0ac56c65900f27a270ebe3f4f0dd38`; field SHA-256: `66bb61158b687f3aa11b1de81bd09949a7ae086690d9a6c19327bf9ccff51b87`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Overall, the findings demonstrate that effective CBAM mitigation strategies are highly contingent on product-supplier configurations, and the new model proposed thanks to the granularity considered is useful to design sourcing and decarbonisation responses that jointly manage cost risk and embedded emissions.

Matched phrase(s): CBAM. Quote SHA-256: `2785a8f830849b3b48b3ab0c1d46d7b5a78c95eaf44b481586da0323428617ac`; field SHA-256: `66bb61158b687f3aa11b1de81bd09949a7ae086690d9a6c19327bf9ccff51b87`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.jclepro.2026.149971>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.sciencedirect.com/science/article/pii/S0959652626025138/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://hdl.handle.net/11577/3626350>); OpenAlex OA flag: no; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7240252469.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7240252469.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [POLAND IN NATO’S MILITARY MOBILITY SYSTEM: LOGISTICS AND SECURITY OF THE EASTERN FLANK](<https://doi.org/10.25264/2409-6806-2026-38-103-111>)

- **OpenAlex:** [https://openalex.org/W7240932029](<https://openalex.org/W7240932029>)
- **DOI:** [https://doi.org/10.25264/2409-6806-2026-38-103-111](<https://doi.org/10.25264/2409-6806-2026-38-103-111>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Naukovì zapiski Nacìonalʹnogo unìversitetu Ostrozʹka akademìâ Serìâ Ìstoričnì nauki; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> POLAND IN NATO’S MILITARY MOBILITY SYSTEM: LOGISTICS AND SECURITY OF THE EASTERN FLANK

Matched phrase(s): military mobility. Quote SHA-256: `07d097a3400b80714b260d56d97da2309540faee038ac0f9c80ec8e344dae0d8`; field SHA-256: `07d097a3400b80714b260d56d97da2309540faee038ac0f9c80ec8e344dae0d8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The article examines how the European Military Mobility initiative (the «Military Schengen») has been transformed from a technocratic project within PESCO into a key element of Europe’s defense architecture and strategic deterrence since Russia’s full-scale invasion of Ukraine in 2022.

Matched phrase(s): military mobility. Quote SHA-256: `a9b18dcfc731905bbc271419d7a8e6c8ee6a154d05b8f84a02f6429fd4237421`; field SHA-256: `da55dba17c28c6e31560788dd745e912acef7fa3d6da9f948acbc0632e288541`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.25264/2409-6806-2026-38-103-111>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journals.oa.edu.ua/Historical/article/download/4945/4565>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7240932029.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7240932029.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Feature Quality Adaptive Attention Transformer for Multi-Horizon European Union Emissions Trading System Carbon Price Forecasting](<https://doi.org/10.3791/74412>)

- **OpenAlex:** [https://openalex.org/W7240256964](<https://openalex.org/W7240256964>)
- **DOI:** [https://doi.org/10.3791/74412](<https://doi.org/10.3791/74412>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Visualized Experiments; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Feature Quality Adaptive Attention Transformer for Multi-Horizon European Union Emissions Trading System Carbon Price Forecasting

Matched phrase(s): Emissions Trading System. Quote SHA-256: `04d4f0b825ee748c9bdbb5c9331f1af2c48571286224242d3b4cb4c627f8b91d`; field SHA-256: `04d4f0b825ee748c9bdbb5c9331f1af2c48571286224242d3b4cb4c627f8b91d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3791/74412>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Beyond Double Charging: Reconciling CORSIA and the EU Emissions Trading System through Climate Policy Coherence, Environmental Integrity and Equitable Aviation Governance](<https://doi.org/10.67927/jenvironsustainrenewsyst/2026(1)116>)

- **OpenAlex:** [https://openalex.org/W7239405888](<https://openalex.org/W7239405888>)
- **DOI:** [https://doi.org/10.67927/jenvironsustainrenewsyst/2026(1)116](<https://doi.org/10.67927/jenvironsustainrenewsyst/2026(1)116>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Environmental Sustainability and Renewable Systems; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Beyond Double Charging: Reconciling CORSIA and the EU Emissions Trading System through Climate Policy Coherence, Environmental Integrity and Equitable Aviation Governance

Matched phrase(s): Emissions Trading System. Quote SHA-256: `832876105a511ef277cb056b5843fbd2cae56ba77b0f8a3e63525620577f4b20`; field SHA-256: `832876105a511ef277cb056b5843fbd2cae56ba77b0f8a3e63525620577f4b20`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The evolving relationship between the International Civil Aviation Organization’s Carbon Offsetting and Reduction Scheme for International Aviation (CORSIA) and the European Union Emissions Trading System (EU ETS) poses a complex challenge for climate governance.

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `09336fbb1b1b7f5261f8db3639ed4664432d20989513def0cf6426b8a4f94a18`; field SHA-256: `d78ac833dba976b744c66f080b28159d7be23f99fb050275cbb647f86924500e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.67927/jenvironsustainrenewsyst/2026(1)116>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://wissenpublicationgroup.com/journals/index.php/jenvsustrenewsys/article/download/132/73>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7239405888.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7239405888.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Security lifecycle management for connected products: Technical enablers for implementing the European cyber resilience act](<https://doi.org/10.1016/j.jisa.2026.104715>)

- **OpenAlex:** [https://openalex.org/W7239788818](<https://openalex.org/W7239788818>)
- **DOI:** [https://doi.org/10.1016/j.jisa.2026.104715](<https://doi.org/10.1016/j.jisa.2026.104715>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Information Security and Applications; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-26; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Security lifecycle management for connected products: Technical enablers for implementing the European cyber resilience act

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `e4d5e2263b217fb0638e6b8ebf017747acd1a69a3d8cc5454e84835837eed855`; field SHA-256: `e4d5e2263b217fb0638e6b8ebf017747acd1a69a3d8cc5454e84835837eed855`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The Cyber Resilience Act (CRA) marks a pivotal shift in EU regulatory approaches by ensuring that products with digital elements are secured throughout their lifecycle.

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `99e0e97d16e56941f06eb0b10a54a9fd22c156cde6514980c34450a7cecdfd03`; field SHA-256: `fffdbd2ef9bc8c5b27086c3fff6e91041db254f8c8228092bcc8ecc3aa847d35`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In response to a global threat landscape in continuous evolution in sophistication and impact, regulatory bodies, such as the European Commission in the European Union (EU), are introducing comprehensive cybersecurity regulations.

Matched phrase(s): European Union. Quote SHA-256: `e6a94ed71e689f58aefc00f69a0d3ec5564a91912088db6a90645ae40327497b`; field SHA-256: `fffdbd2ef9bc8c5b27086c3fff6e91041db254f8c8228092bcc8ecc3aa847d35`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.jisa.2026.104715>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [TRANSFORMATION OF PUBLIC GOVERNANCE MECHANISMS FOR CYBER RESILIENCE IN THE CONTEXT OF RUSSIAN CYBER OPERATIONS AGAINST UKRAINE (2014–2026)](<https://doi.org/10.31673/2786-7412.2026.041111>)

- **OpenAlex:** [https://openalex.org/W7254214313](<https://openalex.org/W7254214313>)
- **DOI:** [https://doi.org/10.31673/2786-7412.2026.041111](<https://doi.org/10.31673/2786-7412.2026.041111>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Public management and digital practices; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-25; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> TRANSFORMATION OF PUBLIC GOVERNANCE MECHANISMS FOR CYBER RESILIENCE IN THE CONTEXT OF RUSSIAN CYBER OPERATIONS AGAINST UKRAINE (2014–2026)

Matched phrase(s): cyber resilience. Quote SHA-256: `c71217debc265a7194a8621914a082895ae24312bded7a69d3fe20555fba3c97`; field SHA-256: `c71217debc265a7194a8621914a082895ae24312bded7a69d3fe20555fba3c97`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The article examines the transformation of public governance mechanisms for Ukraine’s cyber resilience in the context of the evolution of Russian cyber operations in 2014–2026.

Matched phrase(s): cyber resilience. Quote SHA-256: `5eb1753f7a5f395efcc8c569af3085f57870f41c3cb70f4a61edef08f14286c6`; field SHA-256: `276187f61df765d04288de76e66011d75c14e8f4564c9ae5bf10bee1fb1ebc26`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper reveals a two-level model of Ukraine’s adaptive cyber resilience.

Matched phrase(s): cyber resilience. Quote SHA-256: `247c3040f25b8d861f743cb073dfe38bd070def57088533708edacbf24eeab7b`; field SHA-256: `276187f61df765d04288de76e66011d75c14e8f4564c9ae5bf10bee1fb1ebc26`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Systemic vulnerabilities of the model and prospects for improving public governance mechanisms for cyber resilience are identified.

Matched phrase(s): cyber resilience. Quote SHA-256: `f6967947c69d9c95cf103163f5286170cd408353a17e3e442f166e5b3d96ee25`; field SHA-256: `276187f61df765d04288de76e66011d75c14e8f4564c9ae5bf10bee1fb1ebc26`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.31673/2786-7412.2026.041111>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journals.duikt.edu.ua/index.php/public/article/download/3714/3513>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7254214313.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7254214313.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Modelling and Calibration of Climate-Related Credit Risk Under the Emissions Trading System](<https://doi.org/10.48550/arxiv.2611.34771>)

- **OpenAlex:** [https://openalex.org/W7240029548](<https://openalex.org/W7240029548>)
- **DOI:** [https://doi.org/10.48550/arxiv.2611.34771](<https://doi.org/10.48550/arxiv.2611.34771>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** arXiv; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-25; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Modelling and Calibration of Climate-Related Credit Risk Under the Emissions Trading System

Matched phrase(s): Emissions Trading System. Quote SHA-256: `30bbcfa46fe9028dc1a7c4229b85147807afa7a2d67976c56d396e74dcf51aa4`; field SHA-256: `30bbcfa46fe9028dc1a7c4229b85147807afa7a2d67976c56d396e74dcf51aa4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Calibrated to 35 European power producers under the EU ETS, the model reproduces the average level of the European Union Allowance price over 2018 to 2024.

Matched phrase(s): EU ETS. Quote SHA-256: `1d292c786beae7055faa00edac71d47f3573607fcf525b9e9ca408df835809cc`; field SHA-256: `e48c92adcce3579f4eb63636f3a71fa06806ef0be7084aa027d3824fd1f02c97`.

**Access routes:**

- [Advertised landing page](<https://arxiv.org/abs/2611.34771>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://arxiv.org/pdf/2611.34771>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7240029548.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7240029548.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Mapping IT Security Standards to Support NIS2 Compliance in EU - Datasets and Scripts](<https://doi.org/10.5281/zenodo.24534432>)

- **OpenAlex:** [https://openalex.org/W7239832824](<https://openalex.org/W7239832824>)
- **DOI:** [https://doi.org/10.5281/zenodo.24534432](<https://doi.org/10.5281/zenodo.24534432>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-25; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Mapping IT Security Standards to Support NIS2 Compliance in EU - Datasets and Scripts

Matched phrase(s): NIS2. Quote SHA-256: `ae1c5343427ee1f0f8e767c0f30b978d957b5c14223b6e33bb5aa9206392ec4a`; field SHA-256: `ae1c5343427ee1f0f8e767c0f30b978d957b5c14223b6e33bb5aa9206392ec4a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Supplementary data and code for the paper "From Regulation to Practice: Mapping IT Security Standards to Support NIS2 Compliance in EU Critical Sectors" (T.

Matched phrase(s): NIS2. Quote SHA-256: `08688752624dd52bae808d5eaed9fc4c750cd0903155dbb7121dcb962db35797`; field SHA-256: `89047152728fd3cca4e7603112d8b0687222ce0ec5dcee301582fe27c109f661`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Summary of the workThe NIS2 Directive encourages regulated entities to rely on relevant standards to achieve the compliance but does not specify them.

Matched phrase(s): NIS2. Quote SHA-256: `2df8b10ab42246e769419f234dc389a52f1149be89537d6495aac5386f688720`; field SHA-256: `89047152728fd3cca4e7603112d8b0687222ce0ec5dcee301582fe27c109f661`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper investigates which IT security standards are available in the national standardization catalogues of 25 EU Member States, maps them to NIS2 critical sectors and security objectives, and measures how harmonized the resulting landscape is.

Matched phrase(s): NIS2. Quote SHA-256: `17e0b8684ca5d95e87f05c0979b1ad2407dac9a77a7a4cb6a0c2ac21664a2a74`; field SHA-256: `89047152728fd3cca4e7603112d8b0687222ce0ec5dcee301582fe27c109f661`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> None of the 45 shared standards is available in all 25 catalogues; 76.3% of standard-country pairs are present, eight Member States account for 78.1% of all gaps, and incident reporting is the NIS2 objective least supported by the standards found.

Matched phrase(s): NIS2. Quote SHA-256: `ad7c94d58d3e45071a4706f14fe99e95184e0fbf87652ba73c4e029b40e52a5c`; field SHA-256: `89047152728fd3cca4e7603112d8b0687222ce0ec5dcee301582fe27c109f661`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24534432>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24534433>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [From resilience to renewal: Ukrainian astronomy in the European Research Area](<https://doi.org/10.1093/astrogeo/atag065>)

- **OpenAlex:** [https://openalex.org/W7239876456](<https://openalex.org/W7239876456>)
- **DOI:** [https://doi.org/10.1093/astrogeo/atag065](<https://doi.org/10.1093/astrogeo/atag065>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Astronomy & Geophysics; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-25; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> From resilience to renewal: Ukrainian astronomy in the European Research Area

Matched phrase(s): European Research Area. Quote SHA-256: `71cd8b2cbb277f9d4364d8a74417b4657646266e2219f94b9fd27973b52b60a0`; field SHA-256: `71cd8b2cbb277f9d4364d8a74417b4657646266e2219f94b9fd27973b52b60a0`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1093/astrogeo/atag065>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [The EU emissions trading system: architecture, achievements, and frontiers](<https://doi.org/10.54695/bmi.184.0082>)

- **OpenAlex:** [https://openalex.org/W7249587043](<https://openalex.org/W7249587043>)
- **DOI:** [https://doi.org/10.54695/bmi.184.0082](<https://doi.org/10.54695/bmi.184.0082>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Bankers, Markets & Investors; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The EU emissions trading system: architecture, achievements, and frontiers

Matched phrase(s): Emissions Trading System. Quote SHA-256: `51cec9ef3332c56ff840ad81ccd736ca79f7dfaa20d17615a6dae04d418d0832`; field SHA-256: `51cec9ef3332c56ff840ad81ccd736ca79f7dfaa20d17615a6dae04d418d0832`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union Emissions Trading System (EU ETS), launched in 2005, is the world’s oldest and largest carbon market and the cornerstone of European climate policy.

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `1bbe53ebe946e83aefb0ed59e5e3ee423af8428b4d8eb6c4c815921c3979f770`; field SHA-256: `b554760cb5f8027c63f736d2c01d16fab0f8266eff86f64f77227eda6b420ec4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We situate the EU ETS within the broader policy mix, stressing both what it achieves and what it cannot do alone: address diffuse emissions from buildings and transport, overcome market failures impeding low-carbon innovation, or prevent carbon leakage without complementary instruments.

Matched phrase(s): EU ETS. Quote SHA-256: `9b93bc167a64586addb91440fb5a2b8ad954f9decef16ba0c2fb550bf5fbfe4f`; field SHA-256: `b554760cb5f8027c63f736d2c01d16fab0f8266eff86f64f77227eda6b420ec4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We discuss the Carbon Border Adjustment Mechanism (CBAM) and the second Emissions Trading System (ETS 2) as the two most significant recent extensions of the EU’s carbon pricing architecture.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism, Emissions Trading System. Quote SHA-256: `4a49c4127e7b0ba12b7829a1f983442070433ee547ab1a847a89448956933782`; field SHA-256: `b554760cb5f8027c63f736d2c01d16fab0f8266eff86f64f77227eda6b420ec4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We conclude that the credibility of the broader regulatory ecosystem in which the EU ETS is embedded is as important as the carbon price itself: the Omnibus simplification package, while not directly targeting the EU ETS, has weakened key complements of the carbon price in ways that may compromise the consistency of the overall policy mix.

Matched phrase(s): EU ETS. Quote SHA-256: `12c23d256c9ca97e5a7992e3888531c278fc507fadbd1bd9e632a793f5a12dfe`; field SHA-256: `b554760cb5f8027c63f736d2c01d16fab0f8266eff86f64f77227eda6b420ec4`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.54695/bmi.184.0082>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Societally Responsive Technological Oversight and Steering Through the European Research Area](<https://doi.org/10.13140/rg.2.2.10353.85605>)

- **OpenAlex:** [https://openalex.org/W7238750365](<https://openalex.org/W7238750365>)
- **DOI:** [https://doi.org/10.13140/rg.2.2.10353.85605](<https://doi.org/10.13140/rg.2.2.10353.85605>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Societally Responsive Technological Oversight and Steering Through the European Research Area

Matched phrase(s): European Research Area. Quote SHA-256: `65ced06dc30358dfb37a9f712a62cb544916cff3cc301ca13be7f85ac9683288`; field SHA-256: `65ced06dc30358dfb37a9f712a62cb544916cff3cc301ca13be7f85ac9683288`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.13140/rg.2.2.10353.85605>); OpenAlex OA flag: no; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [From Anticipation to Implementation: Time–Frequency Reconfiguration of the Carbon–Freight Nexus under the EU ETS](<https://doi.org/10.21203/rs.3.rs-11691579/v1>)

- **OpenAlex:** [https://openalex.org/W7238881074](<https://openalex.org/W7238881074>)
- **DOI:** [https://doi.org/10.21203/rs.3.rs-11691579/v1](<https://doi.org/10.21203/rs.3.rs-11691579/v1>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Research Square; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> From Anticipation to Implementation: Time–Frequency Reconfiguration of the Carbon–Freight Nexus under the EU ETS

Matched phrase(s): EU ETS. Quote SHA-256: `3a78dc1ed92d304e57bf356a0d221c6dab90bed050f3427a7356590fc188e2a3`; field SHA-256: `3a78dc1ed92d304e57bf356a0d221c6dab90bed050f3427a7356590fc188e2a3`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The analysis uses 714 weekly observations from January 2013 to September 2026 and applies wavelet coherence and phase-difference methods across four regulatory stages: pre–Fit for 55, the 2021–2023 transition, maritime inclusion in the EU Emissions Trading System in 2024, and the subsequent EU ETS–FuelEU Maritime period.

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `811de4dbbcf6d7495dc5cc41910922b09bdf5bce24fde1a36f6c30094cb48f81`; field SHA-256: `a1f7a7ad32ea943809c40d538bbc47e3b6ec4efe819c9686b6261e2ce3821c2f`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.21203/rs.3.rs-11691579/v1>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.researchsquare.com/article/rs-11691579/latest.pdf>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7238881074.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7238881074.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The WTO Compatibility of the Resilience Criteria under Article 26 of the EU Net-Zero Industry Act : An Assessment under GATT Article I:1](<https://openalex.org/W7240121646>)

- **OpenAlex:** [https://openalex.org/W7240121646](<https://openalex.org/W7240121646>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Helda - University of Helsinki Institutional Repository; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-22; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The WTO Compatibility of the Resilience Criteria under Article 26 of the EU Net-Zero Industry Act : An Assessment under GATT Article I:1

Matched phrase(s): Net-Zero Industry Act. Quote SHA-256: `c97c65abbbba00e97142f299aa8ff75a2b04f209995d211df14546a7faf5716b`; field SHA-256: `c97c65abbbba00e97142f299aa8ff75a2b04f209995d211df14546a7faf5716b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This thesis examines whether the resilience criteria under Article 26 of the Net-Zero Industry Act (NZIA) are compatible with the General Agreement on Tariffs and Trade (GATT), specifically Article I:1.

Matched phrase(s): Net-Zero Industry Act. Quote SHA-256: `ce123a57b4c202a15fd3cae01244da3fb88068a64542255d2962f2ca69e7d109`; field SHA-256: `cab776f5f6c7af132431b053a6b52b8225516f3cbb1d803578afb43a5b6675cf`.

**Access routes:**

- [Advertised PDF](<https://helda.helsinki.fi/server/api/core/bitstreams/15314655-10d4-4309-8553-fc80dac8d7be/content>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7240121646.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7240121646.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Supplementary material and data for "EU Cyber Resilience Act Assessment using Agents: an Early Evaluation"](<https://doi.org/10.5281/zenodo.24411118>)

- **OpenAlex:** [https://openalex.org/W7237357001](<https://openalex.org/W7237357001>)
- **DOI:** [https://doi.org/10.5281/zenodo.24411118](<https://doi.org/10.5281/zenodo.24411118>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-21; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Supplementary material and data for "EU Cyber Resilience Act Assessment using Agents: an Early Evaluation"

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `aaf43150cf9c17dd3ae5c5d9c2b3e8956b66fd47af1b790b1303749cd8205d1d`; field SHA-256: `aaf43150cf9c17dd3ae5c5d9c2b3e8956b66fd47af1b790b1303749cd8205d1d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Supplementary material and data for the paper "EU Cyber Resilience Act Assessment using Agents: an Early Evaluation" by Oleksii Novikov, Davide Fucci, Daniel Mendez and Oleksandr Adamov.

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `3859411bdde599786129f4a022af3a9ce398d468911a8bc7b567ecdedbff34f9`; field SHA-256: `84b7c9304dc344b960a73922a41341e26b9318b392be229d49b47ea24b55e60d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper compares CRA-Trace, an agent-based assessment support for the EU Cyber Resilience Act, with an ablation baseline and with gh-cao on two open-source repositories, Nextcloud and open-webui.

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `a2c8fd4bdaba7997744c353136cb9d899a9351e8d5c9d9fe7ede2f21806a83e5`; field SHA-256: `84b7c9304dc344b960a73922a41341e26b9318b392be229d49b47ea24b55e60d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24411118>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24411119>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Determination of the Optimal Width of the Event Window in the Event-Study Method for Events Related to the Introduction of CBAM](<https://doi.org/10.26794/2587-5671-2026-30-6-155-165>)

- **OpenAlex:** [https://openalex.org/W7238803291](<https://openalex.org/W7238803291>)
- **DOI:** [https://doi.org/10.26794/2587-5671-2026-30-6-155-165](<https://doi.org/10.26794/2587-5671-2026-30-6-155-165>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Finance: Theory and Practice; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-21; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Determination of the Optimal Width of the Event Window in the Event-Study Method for Events Related to the Introduction of CBAM

Matched phrase(s): CBAM. Quote SHA-256: `8e81db9dc4b516406ec5a56fc5e5c0c634f634dc9284463ffb6db3425418964e`; field SHA-256: `8e81db9dc4b516406ec5a56fc5e5c0c634f634dc9284463ffb6db3425418964e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper examines the application of event study methodology for evaluating events associated with the introduction of the EU’s Carbon Border Adjustment Mechanism (CBAM).

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `771935d503928e4b6222b8caba5620b7bdf152f422e97b1b215ad2dc9021836d`; field SHA-256: `8a773b11d447132b1a980fcd2ba8b1282f54d37f0230aa38ad4fa24794e5ca28`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In this context, the introduction of CBAM exemplifies the realization of transition climate risk — a relatively new phenomenon and a novel type of risk for Russian companies.

Matched phrase(s): CBAM. Quote SHA-256: `d83d61e5474de156fde3843f3bdd5889b8e0da914deb86e2f91c14fb11d88bdc`; field SHA-256: `8a773b11d447132b1a980fcd2ba8b1282f54d37f0230aa38ad4fa24794e5ca28`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The commencement of the EU’s Carbon Border Adjustment Mechanism in 2026, and the rapid development of national carbon regulations in China, have led to the need for the development of a methodological approach for assessing this new type of risk.

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `0312d937d363fc8ce4f8384894261a542ceed2903bb2f71a0da59f2f31902e0a`; field SHA-256: `8a773b11d447132b1a980fcd2ba8b1282f54d37f0230aa38ad4fa24794e5ca28`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The aim of this paper is to identify optimal approaches and parameters for using event study methodology to analyze transition climate risks, using the introduction of CBAM as an example.

Matched phrase(s): CBAM. Quote SHA-256: `7e1e09525801948aae5978256ed2b4a924be91eebd94bac5f3af935f92c3296e`; field SHA-256: `8a773b11d447132b1a980fcd2ba8b1282f54d37f0230aa38ad4fa24794e5ca28`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.26794/2587-5671-2026-30-6-155-165>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://financetp.fa.ru/jour/article/download/4821/1994>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://cyberleninka.ru/article/n/opredelenie-optimalnoy-shiriny-sobytiynogo-okna-v-metode-event-study-dlya-sobytiy-svyazannyh-s-vvedeniem-transgranichnogo>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://cyberleninka.ru/article/n/opredelenie-optimalnoy-shiriny-sobytiynogo-okna-v-metode-event-study-dlya-sobytiy-svyazannyh-s-vvedeniem-transgranichnogo/pdf>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7238803291.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7238803291.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Artificial Intelligence (AI)-Augmented Carbon Accounting with EcoScopeAI: Strengthening SDG 12 and SDG 13 through CSRD and CBAM Integration](<https://doi.org/10.47556/b.outlook2025.23.8>)

- **OpenAlex:** [https://openalex.org/W7237335301](<https://openalex.org/W7237335301>)
- **DOI:** [https://doi.org/10.47556/b.outlook2025.23.8](<https://doi.org/10.47556/b.outlook2025.23.8>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** World sustainable development outlook; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-21; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Artificial Intelligence (AI)-Augmented Carbon Accounting with EcoScopeAI: Strengthening SDG 12 and SDG 13 through CSRD and CBAM Integration

Matched phrase(s): CBAM. Quote SHA-256: `30b4a23de1fe019096c06a152a503432b2c2395e630e94d8500365ef6df68ad6`; field SHA-256: `30b4a23de1fe019096c06a152a503432b2c2395e630e94d8500365ef6df68ad6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Purpose: This research paper describes EcoScopeAI, an AI-powered carbon accounting prototype to assist small and medium-sized enterprises (SMEs) in meeting the requirements of two new EU regulations: the Corporate Sustainability Reporting Directive (CSRD) and the Carbon Border Adjustment Mechanism (CBAM).

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `5215de813ef76a920d17aa40599de66fe3cfdbc078e575c4462fa733f46dad9d`; field SHA-256: `9d5be6c9064202c682a1c55ed14737f8665153adabaa2e23d591b0872bf63b40`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Keywords: CSRD; CBAM; DEFRA; SMEs; EcoScopeAI; NLP; Anomaly Detection; Clustering; Forecasting; Reinforcement Learning; SDG-12; SDG-13 Citation: Boubaker, A. (2025): AI-Augmented Carbon Accounting with EcoScopeAI: Strengthening SDG 12 and SDG 13 through CSRD and CBAM Integration.

Matched phrase(s): CBAM. Quote SHA-256: `df7ab59c15ccee7786c07d443c7060e715635d4383b081219f45d9c5728ba945`; field SHA-256: `9d5be6c9064202c682a1c55ed14737f8665153adabaa2e23d591b0872bf63b40`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.47556/b.outlook2025.23.8>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Cross-Boundary Vulnerability Management for SDVs: A Traceability Architecture at the ISO/SAE 21434 and EU Cyber Resilience Act Interface](<https://doi.org/10.48550/arxiv.2611.28303>)

- **OpenAlex:** [https://openalex.org/W7239358881](<https://openalex.org/W7239358881>)
- **DOI:** [https://doi.org/10.48550/arxiv.2611.28303](<https://doi.org/10.48550/arxiv.2611.28303>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** arXiv; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-20; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Cross-Boundary Vulnerability Management for SDVs: A Traceability Architecture at the ISO/SAE 21434 and EU Cyber Resilience Act Interface

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `6983c9496bb76e5c569d67b3c0960214b09aa8f5decf9d6ec9e3abcaffdd4d50`; field SHA-256: `6983c9496bb76e5c569d67b3c0960214b09aa8f5decf9d6ec9e3abcaffdd4d50`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Chargers, companion apps, aftermarket devices and many backends may fall under the Cyber Resilience Act (CRA) instead, whose reporting duty in Article 14 has applied since 11 September 2026.

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `7009deb276994cf3afbde5e6db3423b640f71ac952ae12dc789fa363486f26e6`; field SHA-256: `f472934ad0b2f20191900ca89578c37bf1f60a19edb73f8362e15cb82ab27a90`.

**Access routes:**

- [Advertised landing page](<https://arxiv.org/abs/2611.28303>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://arxiv.org/pdf/2611.28303>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7239358881.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7239358881.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Analysing internal and external legal challenges and risks of the EU carbon border adjustment mechanism](<https://doi.org/10.5281/zenodo.24253967>)

- **OpenAlex:** [https://openalex.org/W7233903951](<https://openalex.org/W7233903951>)
- **DOI:** [https://doi.org/10.5281/zenodo.24253967](<https://doi.org/10.5281/zenodo.24253967>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-20; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Analysing internal and external legal challenges and risks of the EU carbon border adjustment mechanism

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `310d01d23fff0c8107c00ce759ecbde33f34b68ce6c9da384772137910b9a6e4`; field SHA-256: `310d01d23fff0c8107c00ce759ecbde33f34b68ce6c9da384772137910b9a6e4`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24253967>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24253968/files/Analysing%20internal%20and%20external%20legal%20challenges%20and%20risks%20of%20the%20EU%20carbon%20border%20adjustment%20mechanism.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24253968>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7233903951.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7233903951.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Rethinking Trade’s Winners and Losers: The Case of the EU Carbon Border Adjustment Mechanism and Indian Steel](<https://doi.org/10.1093/9780198962595.003.0028>)

- **OpenAlex:** [https://openalex.org/W7236719998](<https://openalex.org/W7236719998>)
- **DOI:** [https://doi.org/10.1093/9780198962595.003.0028](<https://doi.org/10.1093/9780198962595.003.0028>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Oxford University Press eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-19; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Rethinking Trade’s Winners and Losers: The Case of the EU Carbon Border Adjustment Mechanism and Indian Steel

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `9bf23a0ee31c5116f4d7d53b66827b11c993bef1b5911cb9e163732914054b9e`; field SHA-256: `9bf23a0ee31c5116f4d7d53b66827b11c993bef1b5911cb9e163732914054b9e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> To bridge this gap, this chapter examines how the European Union’s Carbon Border Adjustment Mechanism (CBAM) alters the competitiveness landscape of steel exports, both between and within countries, with a focus on India.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `a50ae9825256c853f9809f9ce6853ed83947f9a68611fd54d78b68b91819da96`; field SHA-256: `cbc7f57a81381e3281f2908288aa0ed8b16f6961c350115ef62475e6140122ab`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> CBAM creates, ceteris paribus, an advantage for countries with carbon pricing schemes, low EU market dependence, and relatively low average carbon emissions, as well as for (mostly larger) firms that use lower-emission production pathways and are better positioned to decarbonize than competitors.

Matched phrase(s): CBAM. Quote SHA-256: `7c29f2cdf67d76e59d2930d18e77c8410f54fc747e60a17c73c10f5b0ae4cda3`; field SHA-256: `cbc7f57a81381e3281f2908288aa0ed8b16f6961c350115ef62475e6140122ab`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> As an instrument in a global transition to a low-carbon economy, CBAM contributes to rendering coal and coal-dependent regions less competitive, while boosting demand for renewables and green hydrogen, creating an advantage for regions and countries best suited to exploiting these resources.

Matched phrase(s): CBAM. Quote SHA-256: `67492f659ff475cf1c2938ddbc64d933b5bb0acbea2406525353c056c05cf853`; field SHA-256: `cbc7f57a81381e3281f2908288aa0ed8b16f6961c350115ef62475e6140122ab`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Finally, this chapter explores options to compensate CBAM losers, drawing on the Indian steel sector as a case study.

Matched phrase(s): CBAM. Quote SHA-256: `335f0ba671bf3a3c5b8f8a363f96d884d9c4921b46a502974642459ed900263f`; field SHA-256: `cbc7f57a81381e3281f2908288aa0ed8b16f6961c350115ef62475e6140122ab`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1093/9780198962595.003.0028>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Front-Loading at the Carbon Border: Early Evidence on EU Imports under the Carbon Border Adjustment Mechanism](<https://doi.org/10.21203/rs.3.rs-11648460/v1>)

- **OpenAlex:** [https://openalex.org/W7236620296](<https://openalex.org/W7236620296>)
- **DOI:** [https://doi.org/10.21203/rs.3.rs-11648460/v1](<https://doi.org/10.21203/rs.3.rs-11648460/v1>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Research Square; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-19; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Front-Loading at the Carbon Border: Early Evidence on EU Imports under the Carbon Border Adjustment Mechanism

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `1d1132e1543097acf167f475dad001df4a84eeda899fe246179adaf3756cc197`; field SHA-256: `1d1132e1543097acf167f475dad001df4a84eeda899fe246179adaf3756cc197`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union’s Carbon Border Adjustment Mechanism (CBAM) is the first broad border carbon adjustment, yet evidence on its trade effects comes almost entirely from simulations.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `e4338ded5c475f93fdac1b1e0684b4b9cb1e3865302cc7933bd3914dad8a91cf`; field SHA-256: `3d8da43271a67e804946e38a19863c3aaa8c1748d3a0916432fa9e87967380d6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Exploiting CBAM’s staged introduction, we compare covered iron and steel, aluminium, fertiliser and cement imports with non-covered products from the same exporters in a Poisson pseudo-maximum-likelihood difference-in-differences design.

Matched phrase(s): CBAM. Quote SHA-256: `4a0dfe0a1391823718d8cc777f042959ab0e34575892ba7b1fae8bc0a62fb1ef`; field SHA-256: `3d8da43271a67e804946e38a19863c3aaa8c1748d3a0916432fa9e87967380d6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Covered imports did not fall when CBAM was proposed, adopted or entered its emissions-reporting phase.

Matched phrase(s): CBAM. Quote SHA-256: `75c22061c2e90529674de250c950f6bbfa3836b6dc49f97c48188c8dc24fbad4`; field SHA-256: `3d8da43271a67e804946e38a19863c3aaa8c1748d3a0916432fa9e87967380d6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Early adjustment has worked through the timing of shipments rather than market exit, so evaluations that ignore front-loading will overstate CBAM’s effect.

Matched phrase(s): CBAM. Quote SHA-256: `8e3e91f7bcbfa8e221f0a0fccce2dcafc883e78ee3ed6cf774203f3e07064080`; field SHA-256: `3d8da43271a67e804946e38a19863c3aaa8c1748d3a0916432fa9e87967380d6`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.21203/rs.3.rs-11648460/v1>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.researchsquare.com/article/rs-11648460/latest.pdf>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7236620296.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7236620296.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Directly Applicable, Institutionally Dependent: The Cyber Resilience Act and the Designation It Presupposes](<https://doi.org/10.3390/laws15060173>)

- **OpenAlex:** [https://openalex.org/W7236860941](<https://openalex.org/W7236860941>)
- **DOI:** [https://doi.org/10.3390/laws15060173](<https://doi.org/10.3390/laws15060173>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Laws; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-19; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Directly Applicable, Institutionally Dependent: The Cyber Resilience Act and the Designation It Presupposes

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `abc963f95cd2b00c9d475150645939421594310244969178132dcd92d3c2b5b2`; field SHA-256: `abc963f95cd2b00c9d475150645939421594310244969178132dcd92d3c2b5b2`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> From 11 September 2026, Article 14 of Regulation (EU) 2024/2847, the Cyber Resilience Act, requires manufacturers to report actively exploited vulnerabilities and severe incidents.

Matched phrase(s): Cyber Resilience Act, Regulation (EU) 2024/2847, cyber resilience. Quote SHA-256: `2e6fafec767933ba745d95074ea003944734cfb550ebef7e0ef62670c707c03c`; field SHA-256: `971b6ca6edff14f8586656bd3cbe2599e3255ee93846a93128a990a1a54b15c4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Directly applicable, the Regulation requires Member States to designate notifying and market surveillance authorities but not the recipient, which Article 3(51) defines as a CSIRT designated as coordinator pursuant to Article 12(1) of Directive (EU) 2022/2555, a separately transposed directive.

Matched phrase(s): Member States. Quote SHA-256: `6b3834de0a9ef107ffcf154b491ec76e68964f46817b0be5a7b2613c2702150f`; field SHA-256: `971b6ca6edff14f8586656bd3cbe2599e3255ee93846a93128a990a1a54b15c4`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/laws15060173>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.mdpi.com/2075-471X/15/6/173/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7236860941.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7236860941.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Harmonizing Solid Earth Resources and Workflows: The HOMEROS Implementation of Open Science Data Management](<https://doi.org/10.26443/seismica.v5i2.3077>)

- **OpenAlex:** [https://openalex.org/W7235997592](<https://openalex.org/W7235997592>)
- **DOI:** [https://doi.org/10.26443/seismica.v5i2.3077](<https://doi.org/10.26443/seismica.v5i2.3077>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Seismica; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Harmonizing Solid Earth Resources and Workflows: The HOMEROS Implementation of Open Science Data Management

Matched phrase(s): open science. Quote SHA-256: `bdb76f6e2e147805f3c2e708fa3b1a0bbc77566061b480e75e37f79abb5ef451`; field SHA-256: `bdb76f6e2e147805f3c2e708fa3b1a0bbc77566061b480e75e37f79abb5ef451`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In this context, open data stewardship, within the broader framework of Open Science, provides a practical approach for improving data accessibility, transparency, and reproducibility across the research lifecycle.

Matched phrase(s): open science. Quote SHA-256: `f553d6ed7517c3be2605bbb5e8886d6a92b76e4eed414b245c245ec0c6ad0845`; field SHA-256: `57e5466c7860787e49bb95f9584b94e0013f89baf0d18e63acb221b74e8c2085`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This work presents the approach adopted in the HOMEROS (Harmonizing Observations from Multi-hazard Environments in Research for Open Science) project, focusing on the organization and harmonization of seismological and geodetic datasets in specific areas of Greece.

Matched phrase(s): open science. Quote SHA-256: `78502a062e6c1eac52080b6202b543329b36a788d3b3d169b2a8e9460f4cbbe8`; field SHA-256: `57e5466c7860787e49bb95f9584b94e0013f89baf0d18e63acb221b74e8c2085`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> By integrating national resources with European research infrastructures such as European Plate Observing System (EPOS), European Integrated Data Archive (EIDA), GNSS Data and Product Services, and the European Open Science Cloud (EOSC), HOMEROS supports the transition from fragmented datasets to interoperable and well-documented digital research objects.

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `1315b8443b78e07feecd63bab0e07c0b11b63301ce2b3f4803146c3d63563ff2`; field SHA-256: `57e5466c7860787e49bb95f9584b94e0013f89baf0d18e63acb221b74e8c2085`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.26443/seismica.v5i2.3077>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://seismica.library.mcgill.ca/article/download/3077/4588>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/0df7139bb7154b1f845617355fc930f2>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://zenodo.org/records/24403154>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7235997592.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7235997592.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Can developing economies implement SCC-aligned carbon pricing? Evidence from Vietnam’s pilot ETS under EU CBAM](<https://doi.org/10.1016/j.eap.2026.11.025>)

- **OpenAlex:** [https://openalex.org/W7235550895](<https://openalex.org/W7235550895>)
- **DOI:** [https://doi.org/10.1016/j.eap.2026.11.025](<https://doi.org/10.1016/j.eap.2026.11.025>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Economic Analysis and Policy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Evidence from Vietnam’s pilot ETS under EU CBAM

Matched phrase(s): CBAM. Quote SHA-256: `36b743c50499dc94a89abbaf87a61a8b67cf4bc3043d92938f0366a319ad7b24`; field SHA-256: `f17214d6bd8056865a5b29218b4ac392c0cd73b9d8900f7224093f2b52355448`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.eap.2026.11.025>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [The Regulatory Maze: DORA, NIS2, GDPR, EU AI Act, TIBER-EU, and the Future of Digital Governance](<https://doi.org/10.1007/979-8-8688-3159-1_16>)

- **OpenAlex:** [https://openalex.org/W7234051097](<https://openalex.org/W7234051097>)
- **DOI:** [https://doi.org/10.1007/979-8-8688-3159-1_16](<https://doi.org/10.1007/979-8-8688-3159-1_16>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Apress eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-17; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Regulatory Maze: DORA, NIS2, GDPR, EU AI Act, TIBER-EU, and the Future of Digital Governance

Matched phrase(s): NIS2. Quote SHA-256: `291fdb9ef461541c78d98d23752e8895a8055bd1a7de5f4804502450a648412d`; field SHA-256: `291fdb9ef461541c78d98d23752e8895a8055bd1a7de5f4804502450a648412d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1007/979-8-8688-3159-1_16>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Methodological recommendations for monitoring key results of the implementation of the roadmap for Ukraine’s integration into the European Research Area for the period through 2027](<https://doi.org/10.35668/2520-6524-978-966-479-198-1>)

- **OpenAlex:** [https://openalex.org/W7236852859](<https://openalex.org/W7236852859>)
- **DOI:** [https://doi.org/10.35668/2520-6524-978-966-479-198-1](<https://doi.org/10.35668/2520-6524-978-966-479-198-1>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-17; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Methodological recommendations for monitoring key results of the implementation of the roadmap for Ukraine’s integration into the European Research Area for the period through 2027

Matched phrase(s): European Research Area. Quote SHA-256: `1c42520bc77bfee8477858ecae8cc3cc9468e42ccb86f3653828f4f9b763014b`; field SHA-256: `1c42520bc77bfee8477858ecae8cc3cc9468e42ccb86f3653828f4f9b763014b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> These methodological recommendations were developed to ensure systematic, comprehensive, and objective monitoring of the key results of implementing the tasks outlined in the Roadmap for Ukraine’s Integration into the European Research Area (ERA) for the period up to 2027.

Matched phrase(s): European Research Area. Quote SHA-256: `7262ad0d3f6516848df74f8852d49bf2db78e25d651bcdf3111cf5b8b0f7dd60`; field SHA-256: `822e531f7166e1a8ef7987308b0176653886a818c813783834ffaf60ae2a3bde`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Methodological approaches have been defined for organizing monitoring, assessing the status of implementation of the tasks set forth in the Roadmap, tracking trends in key indicators, and determining the effectiveness of measures aimed at deepening the integration of the national research and innovation system into the European Research Area.

Matched phrase(s): European Research Area. Quote SHA-256: `3f4df90fbad35449493f6469b79e2b94214094eb9942d559b3340323219c360c`; field SHA-256: `822e531f7166e1a8ef7987308b0176653886a818c813783834ffaf60ae2a3bde`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.35668/2520-6524-978-966-479-198-1>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.ukrintei.ua/sites/default/files/metodychni-rekomendatsiyi-kvasha.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7236852859.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7236852859.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [CBAM's Impact on Thai Exporters' Low-Carbon Strategy: The Moderating Role of Green Transformational Leadership](<https://doi.org/10.47852/bonviewglce62029814>)

- **OpenAlex:** [https://openalex.org/W7234902652](<https://openalex.org/W7234902652>)
- **DOI:** [https://doi.org/10.47852/bonviewglce62029814](<https://doi.org/10.47852/bonviewglce62029814>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Green and Low-Carbon Economy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-17; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> CBAM's Impact on Thai Exporters' Low-Carbon Strategy: The Moderating Role of Green Transformational Leadership

Matched phrase(s): CBAM. Quote SHA-256: `f62362d68ce54ebba4d08a0285ca722285f8e03282e219060a41fffde35b5abe`; field SHA-256: `f62362d68ce54ebba4d08a0285ca722285f8e03282e219060a41fffde35b5abe`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union Carbon Border Adjustment Mechanism (CBAM) introduces new compliance requirements for exporters in carbon-intensive sectors, including firms in emerging economies.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `f1d010149afea81271920c5362368442b5e4e797d6dfbf863006eb8c4d86611f`; field SHA-256: `13463c8efc10a98181677ef95ddb79002cff4952bcfe8178726df566991ed0dc`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This study examines the association between CBAM regulatory pressure (CRP) and low-carbon strategy (LCS) adoption among Thai listed exporting firms and tests whether green transformational leadership (GTL) moderates that association.

Matched phrase(s): CBAM. Quote SHA-256: `cc26951951a68d6095a2b076ebad3558a2fd1b0aacf7d54c927b4784b35e8ea7`; field SHA-256: `13463c8efc10a98181677ef95ddb79002cff4952bcfe8178726df566991ed0dc`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The findings indicate that CBAM regulatory pressure and GTL are both positively associated with low-carbon strategy, but the proposed moderating role of GTL is not supported in this sample.

Matched phrase(s): CBAM. Quote SHA-256: `6b2de30f587abb5258a2c85bc062c02573a3b61f6ffeeea8852e294272c0ac52`; field SHA-256: `13463c8efc10a98181677ef95ddb79002cff4952bcfe8178726df566991ed0dc`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.47852/bonviewglce62029814>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://ojs.bonviewpress.com/index.php/GLCE/article/download/9814/2316>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7234902652.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7234902652.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Europe's Next AI Security Challenge: Who Controls The Final Action — From EU AI Act and NIS2 to 6G, the Digital Euro, Industrial AI and Critical Infrastructure](<https://doi.org/10.5281/zenodo.24274258>)

- **OpenAlex:** [https://openalex.org/W7233862408](<https://openalex.org/W7233862408>)
- **DOI:** [https://doi.org/10.5281/zenodo.24274258](<https://doi.org/10.5281/zenodo.24274258>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-16; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Europe's Next AI Security Challenge: Who Controls The Final Action — From EU AI Act and NIS2 to 6G, the Digital Euro, Industrial AI and Critical Infrastructure

Matched phrase(s): NIS2. Quote SHA-256: `b6ae7c43d403615bdda8cfe98a07a0533ccb313e6ef342203f280a6c6b470461`; field SHA-256: `b6ae7c43d403615bdda8cfe98a07a0533ccb313e6ef342203f280a6c6b470461`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> NIS2 Directive (Directive (EU) 2022/2555) & Cyber Resilience Act (CRA): Essential and important entities across energy grids, transport, water, healthcare, and digital infrastructure face strict obligations for supply-chain risk management and incident containment.

Matched phrase(s): Directive (EU) 2022/2555, NIS2. Quote SHA-256: `6aa432c85512ab8de3da2312ea288b3ec0a7c386b736c4f9de49b9441af2cb90`; field SHA-256: `d330d7928bb9cb4c74149369152b3e3823dbfa2101430019b0384bc2af192690`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24274258>); OpenAlex OA flag: yes; license: cc-by-nc; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24274259>); OpenAlex OA flag: yes; license: cc-by-nc; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24388959>); OpenAlex OA flag: yes; license: cc-by-nc; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Securitisation of EU ETS 2 in the European Parliament](<https://doi.org/10.59862/p7k4m2xq02>)

- **OpenAlex:** [https://openalex.org/W7237117512](<https://openalex.org/W7237117512>)
- **DOI:** [https://doi.org/10.59862/p7k4m2xq02](<https://doi.org/10.59862/p7k4m2xq02>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-15; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Securitisation of EU ETS 2 in the European Parliament

Matched phrase(s): EU ETS. Quote SHA-256: `b59238bb8c004299b8c0f791678cb299928d1ca19279649690eef6c11e72e214`; field SHA-256: `b59238bb8c004299b8c0f791678cb299928d1ca19279649690eef6c11e72e214`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> One of its most significant elements is the new Emission Trading System (ETS 2), which constitutes a supplement to the European Union Emission Trading System (EU ETS) that has been in operation since 2005.

Matched phrase(s): EU ETS. Quote SHA-256: `031ad7a842874d1e174b5694050e48d5910a3b7f5e7b689627e84d979a29512e`; field SHA-256: `01ae1653539f78d9fa67273d3932d030dc6a62bf4091f6c45439232a3af025fb`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Similarly to other components of the green agenda, the issue of the new emissions trading system has generated considerable controversy among actors and stakeholders within the EU.

Matched phrase(s): Emissions Trading System. Quote SHA-256: `bae0a403975df4edf7d1d489a17b42d7781c27bf6debfe2ffe25b09a238af3db`; field SHA-256: `01ae1653539f78d9fa67273d3932d030dc6a62bf4091f6c45439232a3af025fb`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.59862/p7k4m2xq02>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://books.atwydawnictwo.pl/index.php/at/catalog/download/1/1/70>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7237117512.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7237117512.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Conditional compatibility: the EU carbon border adjustment mechanism, regulatory equivalence, and the GATT Article XX chapeau](<https://openalex.org/W7234689770>)

- **OpenAlex:** [https://openalex.org/W7234689770](<https://openalex.org/W7234689770>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Graduate Institute Geneva Institutional Repository (Graduate Institute of International and Development Studies); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-13; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Conditional compatibility: the EU carbon border adjustment mechanism, regulatory equivalence, and the GATT Article XX chapeau

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `8bf9d231e354d87a69cd0f096aba931524d6bcc794516cc57fb22895632a7657`; field SHA-256: `8bf9d231e354d87a69cd0f096aba931524d6bcc794516cc57fb22895632a7657`.

### [The EU Critical Raw Materials Act and Corporate Accountability in ASEAN Critical Minerals Value Chains](<https://doi.org/10.5102/kkea1462>)

- **OpenAlex:** [https://openalex.org/W7226008763](<https://openalex.org/W7226008763>)
- **DOI:** [https://doi.org/10.5102/kkea1462](<https://doi.org/10.5102/kkea1462>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Revista de Direito Internacional; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The EU Critical Raw Materials Act and Corporate Accountability in ASEAN Critical Minerals Value Chains

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `2e0e39bf38e5fba6954c5d57928561ef2d815cae1948893126df03a9e1fa53bc`; field SHA-256: `2e0e39bf38e5fba6954c5d57928561ef2d815cae1948893126df03a9e1fa53bc`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines whether the European Union Critical Raw Materials Act (CRMA) strengthens corporate accountability in ASEAN critical minerals value chains or primarily externalises compliance costs to local suppliers.

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `0c413b384649e82ec5b083d5d17a7298c28421fd3039ded0c01888659c00143d`; field SHA-256: `49496afa369305a17f0d04de97d36449a943654f2ac08f1b51bb1b884ec12063`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5102/kkea1462>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://publicacoesacademicas.uniceub.br/rdi/article/view/10719>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://publicacoesacademicas.uniceub.br/rdi/article/download/10719/6653>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7226008763.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7226008763.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Multi-Regime Statutory Incident Clock & Turnover-Cap Intersection Formalization Across GDPR (Arts. 33–34, 83), NIS2 (Directive 2022/2555), and DORA (Regulation 2022/2554)](<https://doi.org/10.5281/zenodo.24161848>)

- **OpenAlex:** [https://openalex.org/W7225896029](<https://openalex.org/W7225896029>)
- **DOI:** [https://doi.org/10.5281/zenodo.24161848](<https://doi.org/10.5281/zenodo.24161848>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> 33–34, 83), NIS2 (Directive 2022/2555), and DORA (Regulation 2022/2554)

Matched phrase(s): NIS2. Quote SHA-256: `e6dd528b7b517246bf4ca2560e5179f7052afeaa39a03e8e08d70ebb41a6545f`; field SHA-256: `cda86b86936f64c2f974c34edaab7a05dc932d2d8b034175509cce2c1da8be64`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A single cross-border cybersecurity incident affecting a European multinational enterprise simultaneously activates divergent statutory notification clocks and administrative fine regimes across Regulation (EU) 2016/679 (GDPR Articles 33–34 and 83), Directive (EU) 2022/2555 (NIS2 Articles 23, 34, and 35, alongside Implementing Regulation (EU) 2024/2690), and—for financial entities—Regulation (EU) 2022/2554 (DORA Articles 19 and 42, operationalized by Commission Delegated Regulation (EU) 2025/301).

Matched phrase(s): Directive (EU) 2022/2555, NIS2. Quote SHA-256: `d0a6e36bead22a369d15db2faf461c27f4bc54b245f784131b8aca8030a12d65`; field SHA-256: `0f228610c4132ea9d0dba6879c20e1afc6b1b4e8ab5da961af5924ebf1f83bd4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Enterprise incident-response playbooks and ad-hoc compliance calculators exhibit three systematic legal-mathematical errors: (i) treating DORA initial notification as a flat 24-hour window rather than the coupled dual-anchor minimum min(t_class + 4 h, t_aware + 24 h) under Article 5(1)(a) of Delegated Regulation (EU) 2025/301, (ii) inverting the 'whichever is higher' maximum operator on SME turnover caps while missing the exact universal EUR 500,000,000 undertaking crossover across all four GDPR/NIS2 penalty tiers, and (iii) naively summing GDPR and NIS2 administrative fines in violation of both NIS2 Article 4 lex specialis preemption and NIS2 Article 35(2) same-conduct ne bis in idem bars.

Matched phrase(s): NIS2. Quote SHA-256: `2ccbb7041d882a5345c0d095d3b44f11e5970343bc2ce334f0dd0ac0d5a56c78`; field SHA-256: `0f228610c4132ea9d0dba6879c20e1afc6b1b4e8ab5da961af5924ebf1f83bd4`.

**Structured numbers (explicit labels only):**

- **Raw:** `EUR 500,000,000`; **normalized:** 500000000 EUR.
  Geography: EU (raw: EU); reference period: 2025; comparison period: -; type: level.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24161848>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24161849/files/08_TITAN_WP_2026_08_GDPR_NIS2_DORA_Multi_Regime_Incident_Clock_Turnover_Formalization.pdf>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24161849>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225896029.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225896029.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Enhancing Maritime Cyber Resilience: A Call for Comprehensive Training and Regulation](<https://doi.org/10.17159/1727-3781/2026/v29i0a26269>)

- **OpenAlex:** [https://openalex.org/W7225863056](<https://openalex.org/W7225863056>)
- **DOI:** [https://doi.org/10.17159/1727-3781/2026/v29i0a26269](<https://doi.org/10.17159/1727-3781/2026/v29i0a26269>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Potchefstroom Electronic Law Journal/Potchefstroomse Elektroniese Regsblad; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Enhancing Maritime Cyber Resilience: A Call for Comprehensive Training and Regulation

Matched phrase(s): cyber resilience. Quote SHA-256: `3837eb8078c4158e58e53eb17896424bb24f83db01a969a4c611b6a8e8b50b4e`; field SHA-256: `3837eb8078c4158e58e53eb17896424bb24f83db01a969a4c611b6a8e8b50b4e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We argue that the critical aspect of cyber resilience is the human factor, which is considered to be a potential weak link in cyber-security.

Matched phrase(s): cyber resilience. Quote SHA-256: `41ccd3c6aaf0cfb41d731ab9f30f28f096849916a83f61e13cfb20c3f5440d50`; field SHA-256: `d4a3c4cefd52c1b68cba9fdc847e00ab6fca583d0d2645688b12c6381f0ad00e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We explore the importance of training the maritime workforce to enhance cyber resilience, analyse the scope of the training obligations imposed by the International Ship and Port Facility Security (ISPS) Code, and note gaps in the application of this framework in South Africa's Merchant Shipping (Maritime Security) Regulations, 2004.

Matched phrase(s): cyber resilience. Quote SHA-256: `f66cd130a79dfdc394f6550a12381fad885f5d339726e1ff2dadf530aee373f2`; field SHA-256: `d4a3c4cefd52c1b68cba9fdc847e00ab6fca583d0d2645688b12c6381f0ad00e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Against this background we emphasise the growing attention by regulators in the United States, European Union and United Kingdom to the vulnerabilities of cyber-physical systems in ports, and the need for specific regulations to address these risks.

Matched phrase(s): European Union. Quote SHA-256: `397333674da265ca25aed0dd0879808a72b042cf52996ddb9efd24b1a212ddd6`; field SHA-256: `d4a3c4cefd52c1b68cba9fdc847e00ab6fca583d0d2645688b12c6381f0ad00e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.17159/1727-3781/2026/v29i0a26269>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://perjournal.co.za/article/download/26269/27546>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://perjournal.co.za/article/view/26269>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/73ec67e4c02148e78896cbfbfc75d1d4>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225863056.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225863056.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Deterministic Post-Quantum Cryptographic Bill of Materials (CBOM) Extraction, Quantum-Vulnerability Scoring, and EU Cyber Resilience Act (Regulation (EU) 2024/2847) Binary Attestation](<https://doi.org/10.5281/zenodo.24158833>)

- **OpenAlex:** [https://openalex.org/W7225901917](<https://openalex.org/W7225901917>)
- **DOI:** [https://doi.org/10.5281/zenodo.24158833](<https://doi.org/10.5281/zenodo.24158833>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Deterministic Post-Quantum Cryptographic Bill of Materials (CBOM) Extraction, Quantum-Vulnerability Scoring, and EU Cyber Resilience Act (Regulation (EU) 2024/2847) Binary Attestation

Matched phrase(s): Cyber Resilience Act, Regulation (EU) 2024/2847, cyber resilience. Quote SHA-256: `6fa0e41b43c574b0d1161b9991a158b1b3b143f32473130dabe3674be51d82a9`; field SHA-256: `6fa0e41b43c574b0d1161b9991a158b1b3b143f32473130dabe3674be51d82a9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Regulation (EU) 2024/2847 (the EU Cyber Resilience Act, CRA, published 20 November 2024 and entering into force on 10 December 2024 pursuant to Article 71(1)) establishes horizontal mandatory cybersecurity requirements for all hardware and software 'products with digital elements' made available on the Union market, backed by administrative fines of up to EUR 15,000,000 or 2.5% of worldwide annual turnover (Article 64).

Matched phrase(s): Cyber Resilience Act, Regulation (EU) 2024/2847, cyber resilience. Quote SHA-256: `0c989d1d6787123ce2fd5a27fba7fc3d934ebce9a948d55b92986a414d52d334`; field SHA-256: `16a770a73657d4753f6eb05c278d82a4f6dfbfbb45754ebb9519d0f1f6c67aba`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24158833>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24158834/files/05_TITAN_WP_2026_05_Post_Quantum_CBOM_EU_CRA_Binary_Cryptographic_Attestation.pdf>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24158834>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225901917.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225901917.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Deterministic EU CBAM Embedded Emissions Accounting and Pre-Verification Schema Validation under Regulation (EU) 2023/956 and Omnibus Amendment Regulation (EU) 2025/2083](<https://doi.org/10.5281/zenodo.24158821>)

- **OpenAlex:** [https://openalex.org/W7225865703](<https://openalex.org/W7225865703>)
- **DOI:** [https://doi.org/10.5281/zenodo.24158821](<https://doi.org/10.5281/zenodo.24158821>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Deterministic EU CBAM Embedded Emissions Accounting and Pre-Verification Schema Validation under Regulation (EU) 2023/956 and Omnibus Amendment Regulation (EU) 2025/2083

Matched phrase(s): CBAM. Quote SHA-256: `cf955c604f550fdecf3593b538ff53bbb7943fa7cbab54a5f2ef1041a6d1f0b6`; field SHA-256: `cf955c604f550fdecf3593b538ff53bbb7943fa7cbab54a5f2ef1041a6d1f0b6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> On 1 January 2026, the European Union Carbon Border Adjustment Mechanism (CBAM) transitioned from its quarterly transitional reporting phase into its definitive financial regime pursuant to Regulation (EU) 2023/956, as amended by Regulation (EU) 2025/2083 (the Omnibus I CBAM Simplification Regulation) and operationalized by Implementing Regulation (EU) 2025/2621 and Implementing Regulation (EU) 2026/1740 of 20 July 2026.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `a2d4587ff91bcd2d1ba926ef690a1972caefea79aff17260c9e845c961438a7a`; field SHA-256: `f39224bb53cfbe7640d6b489f68fa71160291af54a37edfb955fb1e26f33ae71`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Crossing the 50-tonne boundary triggers a retroactive full-year statutory cliff requiring Authorised CBAM Declarant status (Articles 4 and 5), accredited third-party verification of actual installation-level embedded emissions (Articles 7, 8, and 18), commencement of CBAM certificate purchasing from 1 February 2027 for 2026 embedded emissions (Article 20), quarterly 50% certificate holding buffers from 2027 (Article 22(2)), and annual surrender by 30 September following the import year (Articles 6(1) and 22(1)), backed by HICP-indexed excess-emissions penalties under Article 26(1) and heightened unauthorized-importation surcharges of three to five times that penalty (EUR 300 to EUR 500 per tonne of CO2e in base terms) under Articles 26(2) and 26(2a).

Matched phrase(s): CBAM. Quote SHA-256: `3c49e984c43ed79c9f80a85f16869c02c3b683efcdf789067f2f4adf33bfed08`; field SHA-256: `f39224bb53cfbe7640d6b489f68fa71160291af54a37edfb955fb1e26f33ae71`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Conventional enterprise spreadsheet workflows suffer from IEEE-754 binary64 floating-point drift across multi-tier precursor mass balances, functional-unit mismatches (such as elemental-nitrogen vs. gross-tonne accounting in CN 2808/2814/3102/3105 fertilisers), and XML/JSON schema rejection at the EU CBAM Registry gate.

Matched phrase(s): CBAM. Quote SHA-256: `22fbd8ad087ad4348e9e2b6658be1cca5bc59079cdc0880b66fab7f51cbe7d03`; field SHA-256: `f39224bb53cfbe7640d6b489f68fa71160291af54a37edfb955fb1e26f33ae71`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This technical note formalizes a zero-egress, deterministic fixed-point (0-ULP) state-machine methodology for pre-verification CBAM embedded emissions accounting, precursor attribution, carbon-price deduction substantiation (Article 9), and RFC 8785 cryptographic workpaper attestation.

Matched phrase(s): CBAM. Quote SHA-256: `b4765d9abdbe4292c93fad2803b35dbf2a7876d0cb3bc9685dc9f5c8ab97eee3`; field SHA-256: `f39224bb53cfbe7640d6b489f68fa71160291af54a37edfb955fb1e26f33ae71`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24158821>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24158823/files/01_TITAN_WP_2026_01_EU_CBAM_Deterministic_Embedded_Emissions_Schema_Validation.pdf>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24158823>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225865703.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225865703.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [CBAM cost-at-risk 2026–2034: a Monte Carlo simulation with global sensitivity analysis](<https://doi.org/10.5281/zenodo.24151125>)

- **OpenAlex:** [https://openalex.org/W7225892921](<https://openalex.org/W7225892921>)
- **DOI:** [https://doi.org/10.5281/zenodo.24151125](<https://doi.org/10.5281/zenodo.24151125>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> CBAM cost-at-risk 2026–2034: a Monte Carlo simulation with global sensitivity analysis

Matched phrase(s): CBAM. Quote SHA-256: `cb01a3da52320e7bbfb958711a921ae51ec77cc4f65d17dea313394e6d8aaabd`; field SHA-256: `cb01a3da52320e7bbfb958711a921ae51ec77cc4f65d17dea313394e6d8aaabd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> ABSTRACT This study estimates the distribution of the payments due under the EU Carbon Border Adjustment Mechanism (CBAM) on Moroccan goods imported in 2026–2034 and how much of their risk EU allowance (EUA) futures could hedge.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `2e347d5b394b5a12d6d926af06b801879ecc4358088605fe9e302bf0828c411f`; field SHA-256: `2cfc43107b59601ebd40a595258c63b16cd2948a9868f3475afdb56b71c38ab7`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A Monte Carlo model applies the definitive-period legal parameters to the 78 CN codes of Moroccan CBAM goods.

Matched phrase(s): CBAM. Quote SHA-256: `a39de510a67d1b727e3351a93f3cdada6da4d642fad9a3f90d6ed91cd641734d`; field SHA-256: `2cfc43107b59601ebd40a595258c63b16cd2948a9868f3475afdb56b71c38ab7`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Keywords: carbon border adjustment mechanism; cost-at-risk; Sobol indices; hedging; Morocco.

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `8bde9a77c0ab6b30648238534457d26b2cda2ce957d7bf55ef8719102ee9bed5`; field SHA-256: `2cfc43107b59601ebd40a595258c63b16cd2948a9868f3475afdb56b71c38ab7`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24151125>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24151126/files/MSIJEBM2202026_GS.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24151126>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225892921.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225892921.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [An Open, Agentic GenAI Ecosystem Integrated with the European Open Science Cloud](<https://doi.org/10.5445/ir/1000199069>)

- **OpenAlex:** [https://openalex.org/W7225878314](<https://openalex.org/W7225878314>)
- **DOI:** [https://doi.org/10.5445/ir/1000199069](<https://doi.org/10.5445/ir/1000199069>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Repository KITopen (Karlsruhe Institute of Technology); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> An Open, Agentic GenAI Ecosystem Integrated with the European Open Science Cloud

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `7a64211d1c713fca9277e96060b4378a665d979163e386431247ec837cdf524b`; field SHA-256: `7a64211d1c713fca9277e96060b4378a665d979163e386431247ec837cdf524b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> However, current AI ecosystems often lack transparency, reproducibility, and alignment with open science principles, raising concerns about data provenance, ethical use, and reliance on proprietary platforms.

Matched phrase(s): open science. Quote SHA-256: `b5a87e674bf55451eecc02ae32a03271d16c4409cbcb28eb597b2f64a1924acd`; field SHA-256: `d519c86164e655c4d2ea5c7dc7cc8e652c21bfd919cff07469d06379ce12732f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The recently approved European project, EOSC-ARENA (starting in June 2026), aims to create an independent, open, and agentic GenAI ecosystem integrated with the European Open Science Cloud (EOSC), supporting researchers across the entire research data lifecycle.

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `965e89b1e0d2ff74f1de7b7a441c09782f66e97cd406a9ad5965cb7f5d229f50`; field SHA-256: `d519c86164e655c4d2ea5c7dc7cc8e652c21bfd919cff07469d06379ce12732f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It will ensure model, data, and platform independence in line with the EU AI Act, FAIR principles, and EOSC policies.

Matched phrase(s): FAIR principles. Quote SHA-256: `d13cca870a88d2f607a3a3a4832d7de613d0fbb52f76ca01c5049ceaed743e8b`; field SHA-256: `d519c86164e655c4d2ea5c7dc7cc8e652c21bfd919cff07469d06379ce12732f`.

**Access routes:**

- [Advertised landing page](<https://publikationen.bibliothek.kit.edu/1000199069>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://publikationen.bibliothek.kit.edu/1000199069/195963817>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5445/ir/1000199069>); OpenAlex OA flag: yes; license: other-oa; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225878314.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225878314.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The DETANGLE Brief 4 - Intersections Between AI Act, GDPR, CRA, and NIS2 (workshop) 19 Nov 2026](<https://doi.org/10.5281/zenodo.24142131>)

- **OpenAlex:** [https://openalex.org/W7225823184](<https://openalex.org/W7225823184>)
- **DOI:** [https://doi.org/10.5281/zenodo.24142131](<https://doi.org/10.5281/zenodo.24142131>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-11; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The DETANGLE Brief 4 - Intersections Between AI Act, GDPR, CRA, and NIS2 (workshop) 19 Nov 2026

Matched phrase(s): NIS2. Quote SHA-256: `140c9e19478cc36f8d6ba117203a53afad4a3702a26d490f871007232c7131e1`; field SHA-256: `140c9e19478cc36f8d6ba117203a53afad4a3702a26d490f871007232c7131e1`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> After exploring the challenges of NIS2 implementation across EU Member States in our first workshop, we continue with another important topic - How do the AI Act, GDPR, Cyber Resilience Act (CRA) and NIS2 Directive interact?

Matched phrase(s): NIS2. Quote SHA-256: `58a3d53f8dd876b80f43e23f98d30a75164b1e2d2c669e7a37e75689eddab1ed`; field SHA-256: `ec0c42033ca7bdee512f076a3ccbc662286bb5ad47288f73cfd106f3be6e23bb`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24142131>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24142132>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Who Is the Manufacturer? The EU Cyber Resilience Act Applied to Handset, Edge and Ledger Nodes](<https://doi.org/10.5281/zenodo.24320776>)

- **OpenAlex:** [https://openalex.org/W7235053846](<https://openalex.org/W7235053846>)
- **DOI:** [https://doi.org/10.5281/zenodo.24320776](<https://doi.org/10.5281/zenodo.24320776>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-10; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The EU Cyber Resilience Act Applied to Handset, Edge and Ledger Nodes

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `e78998f6e4bdc82785aaea110b00a228278988d3d7e6531a599f42e8ed3ff6b5`; field SHA-256: `31f111164d878e7382292611a2ad6dd0be8396642c56d3ce46a4335fa5b63a07`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU Cyber Resilience Act (CRA) imposes strict cybersecurity obligations on whoever places a product with digital elements on the market, with vulnerability reporting applying from 11 September 2026 and full requirements taking effect on 11 December 2027.

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `68e65f7dac0e3614794b9a25b0817bb1c2ac27f66e9fc0f09970176c7968a71b`; field SHA-256: `899e83656e390734e75a3318ae7a5a543272811232daa79d705a434f2fc15702`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24320776>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24320777>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [From Cloud Complexity to Intelligent Cyber Resilience Through AI-Powered Defense and Strengthened Digital Governance](<https://doi.org/10.51699/2typnv63>)

- **OpenAlex:** [https://openalex.org/W7225784800](<https://openalex.org/W7225784800>)
- **DOI:** [https://doi.org/10.51699/2typnv63](<https://doi.org/10.51699/2typnv63>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** CENTRAL ASIAN JOURNAL OF MATHEMATICAL THEORY AND COMPUTER SCIENCES; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-10; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> From Cloud Complexity to Intelligent Cyber Resilience Through AI-Powered Defense and Strengthened Digital Governance

Matched phrase(s): cyber resilience. Quote SHA-256: `06e6990629d8421e69f3a0e2365add98fe44e817d52149886141d260f92a36aa`; field SHA-256: `06e6990629d8421e69f3a0e2365add98fe44e817d52149886141d260f92a36aa`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Furthermore, it evaluates the implications of the European Union's NIS 2 Directive and Digital Operational Resilience Act (DORA) for organizational accountability, ICT risk management, incident reporting, and business continuity.

Matched phrase(s): European Union. Quote SHA-256: `d88b3cd80f94055b2196853c7acf0425d614f06ca51ad3430d1aee5cfe1497ce`; field SHA-256: `5e8c551a8932408a08f55ca3ac6279f47dad44db8a144bde6fe6ab564d20a4b6`.

**Access routes:**

- [Advertised landing page](<https://cajmtcs.casjournal.org/index.php/CAJMTCS/article/view/1021>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://cajmtcs.casjournal.org/index.php/CAJMTCS/article/download/1021/968>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.51699/2typnv63>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225784800.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225784800.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [CBAM Cost Exposure and Farm Input Price Risk in the Fertiliser Value Chain: A Two-Level Soft-Set and Multi-Criteria Analysis for Türkiye](<https://doi.org/10.3390/su182111420>)

- **OpenAlex:** [https://openalex.org/W7225619709](<https://openalex.org/W7225619709>)
- **DOI:** [https://doi.org/10.3390/su182111420](<https://doi.org/10.3390/su182111420>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Sustainability; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-09; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> CBAM Cost Exposure and Farm Input Price Risk in the Fertiliser Value Chain: A Two-Level Soft-Set and Multi-Criteria Analysis for Türkiye

Matched phrase(s): CBAM. Quote SHA-256: `af6a8cee68f68380b9b74806f456027836756833c0000cf7003e951a25ae6442`; field SHA-256: `af6a8cee68f68380b9b74806f456027836756833c0000cf7003e951a25ae6442`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union (EU) Carbon Border Adjustment Mechanism (CBAM) prices the embedded emissions of imported fertilisers, while nitrogen fertilisers are among the most volatile farm inputs in supplier countries.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `5a98c88d15c232377d6695a680e66c2e93a85349da92364574f0bea555c7f688`; field SHA-256: `9858424b12080dd06465fa473b1e9ccdaecf83cde76764965b002e61f2abd9d5`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Stage 1 ranks 21 non-EU suppliers of six CBAM-covered fertilisers from an EU importer’s sourcing perspective; Stage 2 ranks 16 Turkish input groups on descriptive price-risk indicators for January 2020–July 2026 and on base-year index weights.

Matched phrase(s): CBAM. Quote SHA-256: `3958b2bdbdce296aa19fc8c6f7e0ac265f664096bc2441563031ec441fb34a80`; field SHA-256: `9858424b12080dd06465fa473b1e9ccdaecf83cde76764965b002e61f2abd9d5`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/su182111420>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.mdpi.com/2071-1050/18/21/11420/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://avesis.uludag.edu.tr/publication/details/67f4f6ba-134e-4333-a143-227e8d2b713e/oai>); OpenAlex OA flag: no; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225619709.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225619709.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Cross-Regulation Trade-Off Analysis: AI-Act, CRA, NIS2](<https://doi.org/10.26258/heal.hua.7988>)

- **OpenAlex:** [https://openalex.org/W7226009723](<https://openalex.org/W7226009723>)
- **DOI:** [https://doi.org/10.26258/heal.hua.7988](<https://doi.org/10.26258/heal.hua.7988>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Harokopio University; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-08; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Cross-Regulation Trade-Off Analysis: AI-Act, CRA, NIS2

Matched phrase(s): NIS2. Quote SHA-256: `a4a6bb5d7deca79ac2c161a3f836f757015b5e868e293ad1d041dada319b76cd`; field SHA-256: `a4a6bb5d7deca79ac2c161a3f836f757015b5e868e293ad1d041dada319b76cd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The simultaneous implementation of the European Union’s digital regulations—specifically the Artificial Intelligence Act (AI Act), the Cyber Resilience Act (CRA), and the NIS2 Directive—imposes a multi-layered compliance burden on enterprises operating within the European digital ecosystem.

Matched phrase(s): NIS2. Quote SHA-256: `a4e1df2978acdb3b8ca86c5be3bf1716cfa274e649200e1cd790e474db38bc48`; field SHA-256: `d0d71f67305efeaf56b0c2330640c0bdda7fc087aafefd32ec5799116ca9f493`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Specifically, the study isolates structural frictions between the transparency mandates of the AI Act and the attack-surface minimization principles of the CRA and NIS2.

Matched phrase(s): NIS2. Quote SHA-256: `b0d3e04c2d119c24479138b2a05775e97c1bf0f11aa62a84db60791c6dd11a93`; field SHA-256: `d0d71f67305efeaf56b0c2330640c0bdda7fc087aafefd32ec5799116ca9f493`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.26258/heal.hua.7988>); OpenAlex OA flag: yes; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Stress-Testing CBAM Under Export Reallocation with RICE-M: A Multi-Agent Reinforcement Learning Climate-Economic Model with MRIO-Calibrated Trade](<https://doi.org/10.1609/aaaiss.v10i1.43455>)

- **OpenAlex:** [https://openalex.org/W7225378610](<https://openalex.org/W7225378610>)
- **DOI:** [https://doi.org/10.1609/aaaiss.v10i1.43455](<https://doi.org/10.1609/aaaiss.v10i1.43455>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Proceedings of the AAAI Symposium Series; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-06; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Stress-Testing CBAM Under Export Reallocation with RICE-M: A Multi-Agent Reinforcement Learning Climate-Economic Model with MRIO-Calibrated Trade

Matched phrase(s): CBAM. Quote SHA-256: `6d9abdf32175d983cf3d7c5a84ee88b6ce193c57645151e4996422b2e58fb982`; field SHA-256: `6d9abdf32175d983cf3d7c5a84ee88b6ce193c57645151e4996422b2e58fb982`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU Carbon Border Adjustment Mechanism (CBAM) prices the embedded carbon of selected imports.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `e9f389911ed98a25a834c66b047fd876c48022f6ce9f2373ee09c80a7de8c29a`; field SHA-256: `4b65677f441d8a5df23c10276b31ad845a054703c58de1398bde423aa2f6e814`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A central concern of CBAM is the diversion of emissions-intensive exports to unregulated markets.

Matched phrase(s): CBAM. Quote SHA-256: `93741173c2fa7136cb95729434a0d46332740c2e5aa1dfb19a2e3144817f4642`; field SHA-256: `4b65677f441d8a5df23c10276b31ad845a054703c58de1398bde423aa2f6e814`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In policy-conditioning experiments, the learned policy reroutes emissions-intensive exports away from the EU when CBAM is active.

Matched phrase(s): CBAM. Quote SHA-256: `dbca37c4c118f9ca3be9e63aa408e2c8624edf69ef02a11c99175a42b6e1242b`; field SHA-256: `4b65677f441d8a5df23c10276b31ad845a054703c58de1398bde423aa2f6e814`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Furthermore, when comparing mitigation response with and without fixed export reallocation we identify a crowd-out effect in which trade reallocation weakens the mitigation response to CBAM.

Matched phrase(s): CBAM. Quote SHA-256: `4f726e25883cd4f0bbe03787db47a6285f3f35056c0e9c64f33fa0dc2c045415`; field SHA-256: `4b65677f441d8a5df23c10276b31ad845a054703c58de1398bde423aa2f6e814`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1609/aaaiss.v10i1.43455>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://ojs.aaai.org/index.php/AAAI-SS/article/download/43455/51014>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://ojs.aaai.org/index.php/AAAI-SS/article/view/43455>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225378610.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225378610.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [To auction or to give for free: Does the allowance allocation regime matter for renewable deployment in the EU ETS?](<https://doi.org/10.1016/j.eneco.2026.109684>)

- **OpenAlex:** [https://openalex.org/W7225342575](<https://openalex.org/W7225342575>)
- **DOI:** [https://doi.org/10.1016/j.eneco.2026.109684](<https://doi.org/10.1016/j.eneco.2026.109684>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Energy Economics; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> To auction or to give for free: Does the allowance allocation regime matter for renewable deployment in the EU ETS?

Matched phrase(s): EU ETS. Quote SHA-256: `cac3d3f4352a728bb98e5b886a0ff05f7d373455119e5c433844d4cd561c91f9`; field SHA-256: `cac3d3f4352a728bb98e5b886a0ff05f7d373455119e5c433844d4cd561c91f9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Phase III of the European Union Emissions Trading System (EU ETS) replaced free allocation with auctioning as the default method of distributing allowances in the power sector.

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `84b479dc99ce3eb4589997505e517234b7d260d9a1d3dc59a79113c3c0c79b73`; field SHA-256: `872514f2d675784176c67566502bdc6f22fdd08156a769aec9e32f384f55ef5e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We combine a partial equilibrium model with an empirical analysis of EU ETS data.

Matched phrase(s): EU ETS. Quote SHA-256: `7f107f346fc929c33924b5c22b08045bc601d04b2f0dd2cc374e4cac87b4e779`; field SHA-256: `872514f2d675784176c67566502bdc6f22fdd08156a769aec9e32f384f55ef5e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.eneco.2026.109684>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.sciencedirect.com/science/article/pii/S0140988326005645/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225342575.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225342575.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Low-Carbon Steel Sourcing Under Carbon Border Adjustment Mechanism Default Values and Shared Tariff-Rate Quotas: Evidence From Italian Hot-Rolled Coil Imports](<https://doi.org/10.56578/jgelcd050401>)

- **OpenAlex:** [https://openalex.org/W7250058040](<https://openalex.org/W7250058040>)
- **DOI:** [https://doi.org/10.56578/jgelcd050401](<https://doi.org/10.56578/jgelcd050401>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Green Economy and Low-Carbon Development; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Low-Carbon Steel Sourcing Under Carbon Border Adjustment Mechanism Default Values and Shared Tariff-Rate Quotas: Evidence From Italian Hot-Rolled Coil Imports

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `9f770ea2f37726987fcc23777623ae0a0b7c59041b33a922453e7d838047be7a`; field SHA-256: `9f770ea2f37726987fcc23777623ae0a0b7c59041b33a922453e7d838047be7a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Steel importers using default values under the European Union (EU) Carbon Border Adjustment Mechanism (CBAM) may face a trade-off between lowering the assessed carbon intensity of their purchases and limiting reliance on any one origin, especially when several products share a tariff-rate quota.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `c38eca9a7093fc83699680a776d1a1db7e848e1e97b06f4aade4a9c5cd821d41`; field SHA-256: `883c563867029756f4a042a4e23fadc59f1302770d3a65937f3c6b27d7c5b87d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.56578/jgelcd050401>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://library.acadlore.com/JGELCD/2026/5/4/JGELCD_05.04_01.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250058040.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250058040.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Green Extractivism and Trade Asymmetries: the EU’s Critical Raw Materials Act and Its Sustainability Contradictions](<https://doi.org/10.1163/9789004778917-015>)

- **OpenAlex:** [https://openalex.org/W7250397983](<https://openalex.org/W7250397983>)
- **DOI:** [https://doi.org/10.1163/9789004778917-015](<https://doi.org/10.1163/9789004778917-015>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Brill \| Nijhoff eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Green Extractivism and Trade Asymmetries: the EU’s Critical Raw Materials Act and Its Sustainability Contradictions

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `55865c3b5afc6509dc52efa3ce39da427f630a8e6ec4b53f409881b93f40b222`; field SHA-256: `55865c3b5afc6509dc52efa3ce39da427f630a8e6ec4b53f409881b93f40b222`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1163/9789004778917-015>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [See You in Court! Judicial and Ombudsman remedies in research careers](<https://doi.org/10.6084/m9.figshare.34807308>)

- **OpenAlex:** [https://openalex.org/W7225239274](<https://openalex.org/W7225239274>)
- **DOI:** [https://doi.org/10.6084/m9.figshare.34807308](<https://doi.org/10.6084/m9.figshare.34807308>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Figshare; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-04; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_careers (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Judicial and Ombudsman remedies in research careers

Matched phrase(s): research careers. Quote SHA-256: `877b4c92785402134c2090037da0dd9215e2321ec65299f9f425931e90f77f6d`; field SHA-256: `399e89d2104947905b865514e0fd712d0a7fc537a7315281c10f287c8277d73e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The study adopts a mixed-methods comparative design combining quantitative and qualitative analysis of Italy and Finland, two civil-law countries with markedly different levels of university autonomy and engagement with RRA initiatives.

Matched phrase(s): Italy. Quote SHA-256: `8287d5266f1c70c0582c118fa69e1e4e0671adf06adf0d115784026ea19465f3`; field SHA-256: `e77d872374ef4620c813608a21ae8232e6f207de1d6a434d4fe3c1ef6f88c8c3`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.6084/m9.figshare.34807308>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.6084/m9.figshare.34807308.v1>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Can the EU Oblige Oil and Gas Producers to build CO2 injection capacity? Article 23 of the Net-Zero Industry Act and the Pending Actions before the General Court](<https://doi.org/10.21203/rs.3.rs-11399515/v1>)

- **OpenAlex:** [https://openalex.org/W7225226192](<https://openalex.org/W7225226192>)
- **DOI:** [https://doi.org/10.21203/rs.3.rs-11399515/v1](<https://doi.org/10.21203/rs.3.rs-11399515/v1>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Research Square; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-04; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Article 23 of the Net-Zero Industry Act and the Pending Actions before the General Court

Matched phrase(s): Net-Zero Industry Act. Quote SHA-256: `4b5c7b13709669d7b1a91ca75f29760e4bd763f198eb0fed2ea8e3de2dee7cf8`; field SHA-256: `6655ec029c0291739aad83a00fd0b564c49cfc4140598b5cc62a2e20fc565693`.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Can the EU Oblige Oil and Gas Producers to build CO2 injection capacity?

Matched phrase(s): EU. Quote SHA-256: `fce018fa88bf57a3f103e4f42f3e059e488b8f058da53c46379bd641f004a9a2`; field SHA-256: `6655ec029c0291739aad83a00fd0b564c49cfc4140598b5cc62a2e20fc565693`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.21203/rs.3.rs-11399515/v1>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Automated Regulatory Compliance Assessment for Open-Source Software: A Machine-Readable Policy Approach Applied to the Cyber Resilience Act](<https://doi.org/10.3390/app162110931>)

- **OpenAlex:** [https://openalex.org/W7225263255](<https://openalex.org/W7225263255>)
- **DOI:** [https://doi.org/10.3390/app162110931](<https://doi.org/10.3390/app162110931>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Applied Sciences; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-04; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Automated Regulatory Compliance Assessment for Open-Source Software: A Machine-Readable Policy Approach Applied to the Cyber Resilience Act

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `1640480e9125bc0b3ddfad65f47379cdd53098e40501c4c63fb7e4f31f1c6c90`; field SHA-256: `1640480e9125bc0b3ddfad65f47379cdd53098e40501c4c63fb7e4f31f1c6c90`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The entry into force of the EU Cyber Resilience Act (CRA) imposes mandatory cybersecurity obligations on software products, yet compliance assessment tools available to manufacturers remain largely manual, costly, and unable to produce actionable, rule-level reports.

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `9a36e2f4a50753309f1769fbfb522a9df2b2932dafd388db99e790356f6da97a`; field SHA-256: `670f6c71e16d64a89cecb6fa1ecd6f6667c8bd5121418168630b9430b41c8e17`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/app162110931>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://researchportal.unamur.be/en/publications/0a14a1c6-53cb-40e5-84e1-94c2348c4968>); OpenAlex OA flag: yes; license: other-oa; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/8e917d4918c64afdbebde63e6d20f222>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [One product, two rulebooks: the cybersecurity of high-risk AI systems between article 15 AI act and the cyber resilience act after the digital omnibus](<https://doi.org/10.1365/s43439-026-00178-4>)

- **OpenAlex:** [https://openalex.org/W7225159941](<https://openalex.org/W7225159941>)
- **DOI:** [https://doi.org/10.1365/s43439-026-00178-4](<https://doi.org/10.1365/s43439-026-00178-4>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Cybersecurity Law Review; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-03; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> One product, two rulebooks: the cybersecurity of high-risk AI systems between article 15 AI act and the cyber resilience act after the digital omnibus

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `4c9bd59f86cc2319cd7ab13e731b0a30e3e3fe0364cd30c131e61e10e3146c60`; field SHA-256: `4c9bd59f86cc2319cd7ab13e731b0a30e3e3fe0364cd30c131e61e10e3146c60`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> 15 of the AI Act and the essential cybersecurity requirements of the Cyber Resilience Act (CRA).

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `e4a006a4cb3300f7bb2dce4feae06644a3ed5dfb56f2c6d1e865cc8dcba24975`; field SHA-256: `307dfd3f58901d40b9ac23f6b02312a60095518292de855315345f50ccd485c5`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> 42(3) AI Act, as inserted by the Digital Omnibus on AI (Regulation (EU) 2026/1744)—products with digital elements that are classified as high-risk AI systems are deemed to comply with the cybersecurity requirements of Art.

Matched phrase(s): EU. Quote SHA-256: `4dc87e7fbde06ce6338cfdb46c1a36176361f4a7905159f8d9422c252d200f0e`; field SHA-256: `307dfd3f58901d40b9ac23f6b02312a60095518292de855315345f50ccd485c5`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1365/s43439-026-00178-4>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://link.springer.com/content/pdf/10.1365/s43439-026-00178-4.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225159941.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225159941.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Buffer-zone effects under fragmented maritime carbon pricing: Evidence from the EU ETS phase-in](<https://doi.org/10.1016/j.rtbm.2026.101925>)

- **OpenAlex:** [https://openalex.org/W7225143529](<https://openalex.org/W7225143529>)
- **DOI:** [https://doi.org/10.1016/j.rtbm.2026.101925](<https://doi.org/10.1016/j.rtbm.2026.101925>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Research in Transportation Business & Management; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-03; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Buffer-zone effects under fragmented maritime carbon pricing: Evidence from the EU ETS phase-in

Matched phrase(s): EU ETS. Quote SHA-256: `65807b4486ec40583ae4dbf362ff329118e61f398cf629aeec5cd004156c1a25`; field SHA-256: `65807b4486ec40583ae4dbf362ff329118e61f398cf629aeec5cd004156c1a25`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.rtbm.2026.101925>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.sciencedirect.com/science/article/pii/S2210539526003317/pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225143529.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225143529.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [From Cyber Resilience to Digital Trust: Self-Sovereign Identity as an Instrument of Cyber Diplomacy Between Romania and the Republic of Moldova](<https://doi.org/10.54852/ijcd.v7y202606>)

- **OpenAlex:** [https://openalex.org/W7225110727](<https://openalex.org/W7225110727>)
- **DOI:** [https://doi.org/10.54852/ijcd.v7y202606](<https://doi.org/10.54852/ijcd.v7y202606>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Journal of Cyber Diplomacy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-02; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> From Cyber Resilience to Digital Trust: Self-Sovereign Identity as an Instrument of Cyber Diplomacy Between Romania and the Republic of Moldova

Matched phrase(s): cyber resilience. Quote SHA-256: `2545154f5e1c36682c638e4020b6eb8a4e4eac98b686431043dc00caafc245ed`; field SHA-256: `2545154f5e1c36682c638e4020b6eb8a4e4eac98b686431043dc00caafc245ed`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.54852/ijcd.v7y202606>); OpenAlex OA flag: yes; license: cc-by-nc-sa; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://ijcd.ici.ro/documents/78/Art._6_IJCD_2026.pdf>); OpenAlex OA flag: yes; license: cc-by-nc-sa; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225110727.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225110727.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Dynamic supply chain cascading and non-linear risk propagation under the EU Carbon Border Adjustment Mechanism](<https://doi.org/10.1016/j.eiar.2026.108801>)

- **OpenAlex:** [https://openalex.org/W7225127647](<https://openalex.org/W7225127647>)
- **DOI:** [https://doi.org/10.1016/j.eiar.2026.108801](<https://doi.org/10.1016/j.eiar.2026.108801>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Environmental Impact Assessment Review; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-02; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Dynamic supply chain cascading and non-linear risk propagation under the EU Carbon Border Adjustment Mechanism

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `db0f3e9a00c1757de9fc08df2ff1f645a6c6c39b450a820dd2a4241fccbe3cef`; field SHA-256: `db0f3e9a00c1757de9fc08df2ff1f645a6c6c39b450a820dd2a4241fccbe3cef`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.eiar.2026.108801>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Developments in the EU Emissions Trading System and Their Effects on CCU Pathways](<https://doi.org/10.1002/cite.70192>)

- **OpenAlex:** [https://openalex.org/W7225126369](<https://openalex.org/W7225126369>)
- **DOI:** [https://doi.org/10.1002/cite.70192](<https://doi.org/10.1002/cite.70192>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Chemie Ingenieur Technik; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-02; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Developments in the EU Emissions Trading System and Their Effects on CCU Pathways

Matched phrase(s): Emissions Trading System. Quote SHA-256: `1d37442c53e779dcdcab813ce65be0448cae3dc8cdc099dcb359f0bd81fb0205`; field SHA-256: `1d37442c53e779dcdcab813ce65be0448cae3dc8cdc099dcb359f0bd81fb0205`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The analysis presented in this article focuses on provisions of the European Union (EU) emissions trading system (ETS) for carbon dioxide that is captured in stationary installations for chemical utilization (CCU).

Matched phrase(s): Emissions Trading System. Quote SHA-256: `cc7d3b163e1dd4cc42e6b5743077d4acde2d9d38a79f2c894761c46a73cd2241`; field SHA-256: `f4060a9750c848bbcea1768f4252b7f9641db8d5fd8c29a125aa6a2decf2054f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The evolution in EU ETS legislation over more than two decades has led to challenges for CCU pathways with regard to monitoring, reporting, and allowance surrender obligations.

Matched phrase(s): EU ETS. Quote SHA-256: `0f9d66ef80a938522efd9ff79dd453c85ec79d01da2bb0062876fa61affbc002`; field SHA-256: `f4060a9750c848bbcea1768f4252b7f9641db8d5fd8c29a125aa6a2decf2054f`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A look ahead suggests that CCU strategies could benefit from the formal expansion of the scope of the EU ETS, which has recently begun to take shape.

Matched phrase(s): EU ETS. Quote SHA-256: `42246e226cc52bb2f67a252ce3a1b99b956db6fa3b5a3f0047bdbd8626b5cebf`; field SHA-256: `f4060a9750c848bbcea1768f4252b7f9641db8d5fd8c29a125aa6a2decf2054f`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1002/cite.70192>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/cite.70192>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://publica.fraunhofer.de/handle/publica/527383>); OpenAlex OA flag: no; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225126369.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225126369.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Why Certifying ISO/IEC 27001 Won’t Make Your Software Cyber Resilience Act–Compliant](<https://doi.org/10.1109/msec.2026.3716339>)

- **OpenAlex:** [https://openalex.org/W7249711582](<https://openalex.org/W7249711582>)
- **DOI:** [https://doi.org/10.1109/msec.2026.3716339](<https://doi.org/10.1109/msec.2026.3716339>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** IEEE Security & Privacy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Why Certifying ISO/IEC 27001 Won’t Make Your Software Cyber Resilience Act–Compliant

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `890d8e9510abac99754f35bac23f964ba06d1a8e0469a1722eed9dd7d6886304`; field SHA-256: `890d8e9510abac99754f35bac23f964ba06d1a8e0469a1722eed9dd7d6886304`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union Cyber Resilience Act turns secure software development from a voluntary good practice into a legal obligation for any product placed on the European market, with core requirements applicable from December 2027.

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `4994b75afbbc5a8ad07d223a7f0dd6fe99bae51e033147c50fc98f1749b89152`; field SHA-256: `344bb34ab1602928e813d4795d54262e6df1b0fdf9229a07c2b0347d8e1862b3`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1109/msec.2026.3716339>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Structural transfer learning for early-phase carbon price prediction: A case study from the EU ETS to the Korean ETS](<https://doi.org/10.1016/j.jclepro.2026.149869>)

- **OpenAlex:** [https://openalex.org/W7225465986](<https://openalex.org/W7225465986>)
- **DOI:** [https://doi.org/10.1016/j.jclepro.2026.149869](<https://doi.org/10.1016/j.jclepro.2026.149869>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Cleaner Production; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Structural transfer learning for early-phase carbon price prediction: A case study from the EU ETS to the Korean ETS

Matched phrase(s): EU ETS. Quote SHA-256: `5c58b52cef4a8458368914bf8d5f3d3226a8fa31d8b27551a30082c58d99543e`; field SHA-256: `5c58b52cef4a8458368914bf8d5f3d3226a8fa31d8b27551a30082c58d99543e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.jclepro.2026.149869>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Signed but Unprotected: A Formal and Empirical Study of MAVLink 2 Message-Signing Defaults and Their Bearing on the EU Cyber Resilience Act](<https://doi.org/10.5281/zenodo.24791142>)

- **OpenAlex:** [https://openalex.org/W7242379100](<https://openalex.org/W7242379100>)
- **DOI:** [https://doi.org/10.5281/zenodo.24791142](<https://doi.org/10.5281/zenodo.24791142>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Signed but Unprotected: A Formal and Empirical Study of MAVLink 2 Message-Signing Defaults and Their Bearing on the EU Cyber Resilience Act

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `bfff632857e5b5e7996a5a12889b027a5a1e13e051b682d4e2766b0dd7dc8254`; field SHA-256: `bfff632857e5b5e7996a5a12889b027a5a1e13e051b682d4e2766b0dd7dc8254`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Third, we map each observed property to the essential requirements of EU Regulation 2024/2847 (the Cyber Resilience Act) and the command-link requirement of Delegated Regulation 2019/945.

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `9786fc5fd7acff2a7c6e7d721b371175dee8ce9ed030baa16dd5449bdf65c0e3`; field SHA-256: `4eee2c52f4737f8634b2a56a382d401dacc27fecd4e380a9e8979baa41389d3e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24791142>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24791143/files/paper1-signed-but-unprotected.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24791143>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7242379100.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7242379100.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Inflow is not Entry: Competition without a Referee in the European Defence Fund, 2021–2025](<https://doi.org/10.5281/zenodo.23852437>)

- **OpenAlex:** [https://openalex.org/W7225059598](<https://openalex.org/W7225059598>)
- **DOI:** [https://doi.org/10.5281/zenodo.23852437](<https://doi.org/10.5281/zenodo.23852437>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Inflow is not Entry: Competition without a Referee in the European Defence Fund, 2021–2025

Matched phrase(s): European Defence Fund. Quote SHA-256: `bd823130c66deec1c1e0b5c1f9a2c052b5d9fe154aebf3da6d62f460aab9efe0`; field SHA-256: `bd823130c66deec1c1e0b5c1f9a2c052b5d9fe154aebf3da6d62f460aab9efe0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Defence Fund (EDF), the Union's first large budget for defence research and development, brings in many newcomers but little entry.

Matched phrase(s): European Defence Fund. Quote SHA-256: `860547aaa355d703972ad9e315365ea23fdf768046b9fbaa14a1b1f79c6b95f6`; field SHA-256: `8dcfad8ae4e84aff71cd9d37b3beec00f1405576cfb5ad89f82fbce4f6fdeb74`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Keywords: defence industrial policy, entry, increasing returns, European Defence Fund, juste retour, competition order, pre-registration

Matched phrase(s): European Defence Fund. Quote SHA-256: `50b76d7bd68beab29b4f0149325402f1948f9bf9fafef243eaad69c3078a8192`; field SHA-256: `8dcfad8ae4e84aff71cd9d37b3beec00f1405576cfb5ad89f82fbce4f6fdeb74`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23852437>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/23852438/files/Filsecker-Inflow_is_not_Entry-v.0.6.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23852438>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225059598.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225059598.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [EU CBAM EXPOSURE OF UZBEKISTAN'S EXPORTS AND ECONOMIC SECURITY MANAGEMENT](<https://doi.org/10.5281/zenodo.24140426>)

- **OpenAlex:** [https://openalex.org/W7225789214](<https://openalex.org/W7225789214>)
- **DOI:** [https://doi.org/10.5281/zenodo.24140426](<https://doi.org/10.5281/zenodo.24140426>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Innovation Science and Technology; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> EU CBAM EXPOSURE OF UZBEKISTAN'S EXPORTS AND ECONOMIC SECURITY MANAGEMENT

Matched phrase(s): CBAM. Quote SHA-256: `2f4f6ef9ad843d723f6b64638edc6cbdda53ee7a5cac146d329ef5f4635b1f9c`; field SHA-256: `2f4f6ef9ad843d723f6b64638edc6cbdda53ee7a5cac146d329ef5f4635b1f9c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union's Carbon Border Adjustment Mechanism (CBAM), which entered into its definitive phase on January 1, 2026, creates a new external risk for exporters from countries without carbon pricing systems.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `767b8cb2cc8f07558907785027da440c92b87b79c1f4861e6ba713b3b7542743`; field SHA-256: `d60bab1a8e1f9f787ab73f6fecbb95e6beab64bab8de18ef93b990fd76128ec3`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper assesses the extent to which Uzbekistan's exports are exposed to CBAM and its implications for economic security management.

Matched phrase(s): CBAM. Quote SHA-256: `aa724e9cffc841c2d52119d1c488db7dcdfc64897fd30e863144583cf58d3b8b`; field SHA-256: `d60bab1a8e1f9f787ab73f6fecbb95e6beab64bab8de18ef93b990fd76128ec3`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Trade data for 2025, cross-validated through a comparison of Eurostat and UN Comtrade statistics (with a discrepancy of less than 0.3%), indicate that CBAM-covered goods account for 21.6% of the European Union's imports from Uzbekistan, with nitrogenous and compound fertilizers representing 90.4% of this volume.

Matched phrase(s): CBAM. Quote SHA-256: `f63bf13c56c973030ea8cdc8e71108a8a3baac049ed5b932575012218ae9a611`; field SHA-256: `d60bab1a8e1f9f787ab73f6fecbb95e6beab64bab8de18ef93b990fd76128ec3`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> CBAM certificate payments per tonne of product were calculated under three carbon price scenarios based on the European Commission's default emission values, the schedule for the gradual phase-out of free allowances, and EU Emissions Trading System (EU ETS) prices.

Matched phrase(s): CBAM, EU ETS, Emissions Trading System. Quote SHA-256: `4a089ab25b1762af010aee3a979c53f540b4fa635e4eba67c1b303799a54835e`; field SHA-256: `d60bab1a8e1f9f787ab73f6fecbb95e6beab64bab8de18ef93b990fd76128ec3`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.24140426>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/24140427/files/IST-2026-01474.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.24140427>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225789214.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225789214.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Carbon at the Border: What the EU's CBAM Means for Saudi Exporters: Exposure, data readiness, and the downstream risk for smaller manufacturers](<https://doi.org/10.5281/zenodo.23863990>)

- **OpenAlex:** [https://openalex.org/W7225064943](<https://openalex.org/W7225064943>)
- **DOI:** [https://doi.org/10.5281/zenodo.23863990](<https://doi.org/10.5281/zenodo.23863990>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-11-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Carbon at the Border: What the EU's CBAM Means for Saudi Exporters: Exposure, data readiness, and the downstream risk for smaller manufacturers

Matched phrase(s): CBAM. Quote SHA-256: `c1960f34d0b25d8fb29ade47436092846e4763fdba23b6d2a469b1ed47c7b667`; field SHA-256: `c1960f34d0b25d8fb29ade47436092846e4763fdba23b6d2a469b1ed47c7b667`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> • The paper analyzes the impact of the EU’s Carbon Border Adjustment Mechanism (CBAM) on Saudi exporters, focusing primarily on aluminum exports which make up the bulk of covered trade.• Aggregate exposure is currently moderate (about 0.05% of GDP), but charges per tonne are projected to increase significantly between 2026 and 2034.• It highlights the critical need for verified plant-level emissions data to avoid default penalty surcharges, alongside risks and compliance challenges facing smaller manufacturers (SMEs) downstream.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `c01c5c0bb7bb84b99166fe7ea4b4c5601cffb51b1b19fda092df17fdc7a6c4d6`; field SHA-256: `c01c5c0bb7bb84b99166fe7ea4b4c5601cffb51b1b19fda092df17fdc7a6c4d6`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23863990>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/23863991/files/SaudiExportersEUCBAM_v1_0_0.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23863991>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225064943.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225064943.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Inspection First in the Era of the EU Cyber Resilience Act (CRA)—Achieving Both Testing and Security through JTAG Boundary Scan—](<https://doi.org/10.5104/jiep.29.458>)

- **OpenAlex:** [https://openalex.org/W7224996416](<https://openalex.org/W7224996416>)
- **DOI:** [https://doi.org/10.5104/jiep.29.458](<https://doi.org/10.5104/jiep.29.458>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of The Japan Institute of Electronics Packaging; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-31; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Inspection First in the Era of the EU Cyber Resilience Act (CRA)—Achieving Both Testing and Security through JTAG Boundary Scan—

Matched phrase(s): Cyber Resilience Act, cyber resilience. Quote SHA-256: `86b52f4617afb730d8467f96fc5134c47d1b8657f8e28b7ea059c586af164d32`; field SHA-256: `86b52f4617afb730d8467f96fc5134c47d1b8657f8e28b7ea059c586af164d32`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5104/jiep.29.458>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Decarbonization of Rolling Mill Units Through Natural Gas Substitution with Biomethane: A Scenario Analysis Under CBAM and the European Union Emissions Trading System](<https://doi.org/10.3390/su182111088>)

- **OpenAlex:** [https://openalex.org/W7225076732](<https://openalex.org/W7225076732>)
- **DOI:** [https://doi.org/10.3390/su182111088](<https://doi.org/10.3390/su182111088>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Sustainability; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-31; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Decarbonization of Rolling Mill Units Through Natural Gas Substitution with Biomethane: A Scenario Analysis Under CBAM and the European Union Emissions Trading System

Matched phrase(s): CBAM, Emissions Trading System. Quote SHA-256: `d0233b8a4641fbc248c377fa32987e66b65dec9c04a02e756d5a3950f4463a87`; field SHA-256: `d0233b8a4641fbc248c377fa32987e66b65dec9c04a02e756d5a3950f4463a87`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper presents a scenario analysis of natural-gas substitution with biomethane in the reheating furnaces of a hot-rolling mill exporting steel to the European Union under the Carbon Border Adjustment Mechanism (CBAM) and the phase-out of free allocation in the EU Emissions Trading System over 2026–2034.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism, Emissions Trading System. Quote SHA-256: `33c236489771e4d7eba1c23098f0fa1c977e176b34f9a3a21b472920a4dbca01`; field SHA-256: `6818be01894eb5669f4270d25f97e716804c3c1f38f7a6da87843e678ce28de4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The model follows the definitive CBAM methodology: embedded emissions of the exported hot-rolled product include the precursor slab, only direct emissions are priced, and certificates are calculated net of the free allocation adjustment.

Matched phrase(s): CBAM. Quote SHA-256: `159ee389391a6efcc362ca3c872771ea755b204c876e3ef54a25c51ab0b0a908`; field SHA-256: `6818be01894eb5669f4270d25f97e716804c3c1f38f7a6da87843e678ce28de4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The resulting CBAM saving of €1.4–3.2 million per year does not depend on the benchmark and remains below the extra fuel cost of €6.9 million, giving a net present value of −€30.8 million over 2026–2034.

Matched phrase(s): CBAM. Quote SHA-256: `59e0715ccb690bc5ca08dbbd12269511869f628e7c4098f70807e22fb914d38f`; field SHA-256: `6818be01894eb5669f4270d25f97e716804c3c1f38f7a6da87843e678ce28de4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Substitution breaks even at biomethane prices of €366–427 per thousand m3 for EUA prices of €65–150/t, lower when only part of the CBAM cost is passed through, and yields no saving under default values or without proof of sustainability compliance.

Matched phrase(s): CBAM. Quote SHA-256: `2f52f7d04acb97d5f89c8e9724fc6915ad836a32035ee37da9fd16e2a9dcf517`; field SHA-256: `6818be01894eb5669f4270d25f97e716804c3c1f38f7a6da87843e678ce28de4`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/su182111088>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.mdpi.com/2071-1050/18/21/11088/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225076732.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225076732.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Competition under Consent: Member States and Allocation in the European Defence Fund (EDF), 2018–2026](<https://doi.org/10.5281/zenodo.23840058>)

- **OpenAlex:** [https://openalex.org/W7225001196](<https://openalex.org/W7225001196>)
- **DOI:** [https://doi.org/10.5281/zenodo.23840058](<https://doi.org/10.5281/zenodo.23840058>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-31; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Competition under Consent: Member States and Allocation in the European Defence Fund (EDF), 2018–2026

Matched phrase(s): European Defence Fund. Quote SHA-256: `c53634001c62e6210091493128d09b490517ca4da2b3db3fb197f2633d2254b9`; field SHA-256: `c53634001c62e6210091493128d09b490517ca4da2b3db3fb197f2633d2254b9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Defence Fund (EDF) is usually debated as a choice between excellence and geography.

Matched phrase(s): European Defence Fund. Quote SHA-256: `22f25927c659ef57f64c3f64630e9e5768135fb10a3b5a75d247bc59a127dfa8`; field SHA-256: `8a5b6125e63fb7b7dcb75ef7ce3a8fc445f961cc965f0d126927207f7bf62dd8`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23840058>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/23840059/files/Filsecker-Competition_under_Consent-v.0.1.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23840059>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225001196.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225001196.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The Effectiveness of the European Union Emissions Trading System in the Aviation Sector: A Comparative Literature Review](<https://doi.org/10.68826/eru-adenj.2030304>)

- **OpenAlex:** [https://openalex.org/W7225102287](<https://openalex.org/W7225102287>)
- **DOI:** [https://doi.org/10.68826/eru-adenj.2030304](<https://doi.org/10.68826/eru-adenj.2030304>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Havacılık ve Savunma Mühendisliği Dergisi; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Effectiveness of the European Union Emissions Trading System in the Aviation Sector: A Comparative Literature Review

Matched phrase(s): Emissions Trading System. Quote SHA-256: `5439d49237125ccb11bf4f27c183eb7f9917e0e83b0f7272cbd43d1db97bbeae`; field SHA-256: `5439d49237125ccb11bf4f27c183eb7f9917e0e83b0f7272cbd43d1db97bbeae`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.68826/eru-adenj.2030304>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://dergipark.org.tr/en/download/article-file/6396435>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225102287.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225102287.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Open for whom? Impact and value of Citizen Science and Open Science in the framework of the European Research Area](<https://doi.org/10.5281/zenodo.23796488>)

- **OpenAlex:** [https://openalex.org/W7224925606](<https://openalex.org/W7224925606>)
- **DOI:** [https://doi.org/10.5281/zenodo.23796488](<https://doi.org/10.5281/zenodo.23796488>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Impact and value of Citizen Science and Open Science in the framework of the European Research Area

Matched phrase(s): European Research Area, open science. Quote SHA-256: `561f08df1a426121ebc8cf861b17238700ab9fd0373f9bf0481c2babfb147950`; field SHA-256: `ee35527ad7bd36869dc33420dd919461a533b23028a27039978077e2d7096ee7`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Open Science and Citizen Science as one of its main components is at the core of European policies and research system.

Matched phrase(s): open science. Quote SHA-256: `fd6427d12ec852e1b0496fd7472efc18b1af9aca2a3abb7f45d8303eca9e53a3`; field SHA-256: `32f819dd2b7e08ba3ed8ade90f07a37c828462f261536bb64d1392dcdd7bd56b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We shall explore the role and value Citizen and Open Science play within the legal (ERA Act), funding (Horizon Europe), infrastructure (EOSC) and evaluation reform (COARA) framework in Europe.

Matched phrase(s): ERA Act, open science. Quote SHA-256: `d0cbcf01733a780ec586c4b768e98c96215172bc3c688aa7b41b1f384ee99125`; field SHA-256: `32f819dd2b7e08ba3ed8ade90f07a37c828462f261536bb64d1392dcdd7bd56b`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23796488>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23796489>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Integrated assessment of EU ETS, FuelEU Maritime and IMO net-zero framework: economic and emission implications of biofuel-based compliance strategies](<https://doi.org/10.1016/j.trd.2026.105715>)

- **OpenAlex:** [https://openalex.org/W7224761525](<https://openalex.org/W7224761525>)
- **DOI:** [https://doi.org/10.1016/j.trd.2026.105715](<https://doi.org/10.1016/j.trd.2026.105715>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Transportation Research Part D: Transport and Environment; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Integrated assessment of EU ETS, FuelEU Maritime and IMO net-zero framework: economic and emission implications of biofuel-based compliance strategies

Matched phrase(s): EU ETS. Quote SHA-256: `089a61a9e99769d574b38f5c65ee1fa65624e2916c96bb2b694874429f0e36f3`; field SHA-256: `089a61a9e99769d574b38f5c65ee1fa65624e2916c96bb2b694874429f0e36f3`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.trd.2026.105715>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Electrified carbon capture for a waste-fuel-fired clinker plant: Decarbonisation potential, costs, and European Union Emissions Trading System viability](<https://doi.org/10.1016/j.coesh.2026.100772>)

- **OpenAlex:** [https://openalex.org/W7224273614](<https://openalex.org/W7224273614>)
- **DOI:** [https://doi.org/10.1016/j.coesh.2026.100772](<https://doi.org/10.1016/j.coesh.2026.100772>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Current Opinion in Environmental Science & Health; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Electrified carbon capture for a waste-fuel-fired clinker plant: Decarbonisation potential, costs, and European Union Emissions Trading System viability

Matched phrase(s): Emissions Trading System. Quote SHA-256: `128a4ab542eba4a5cbe4feb836cd76f134daac571183aa822f2566e115bc7286`; field SHA-256: `128a4ab542eba4a5cbe4feb836cd76f134daac571183aa822f2566e115bc7286`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This study assesses whether post-combustion carbon capture powered by grid electricity and heat pumps can reduce emissions at a cost covered by the EU Emissions Trading System (EU ETS).

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `9bf427c76a4d955487c507a3be0a8f7b51f87cc9e415719b70e12c6e8edaf9dc`; field SHA-256: `8cd2333ef19340905a3e10f7cf647348ec3017952dd7257d58170fdc782f7f96`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Five technologies achieved 76-82% emission reductions, but none was economically viable under expected 2030 EU ETS prices.

Matched phrase(s): EU ETS. Quote SHA-256: `d0d64c971062fae9813a57fd673c11659cb6d8d907007dc086bb0be481061259`; field SHA-256: `8cd2333ef19340905a3e10f7cf647348ec3017952dd7257d58170fdc782f7f96`.

**Structured numbers (explicit labels only):**

- **Raw:** `-82%`; **normalized:** -82 percent.
  Geography: EU (raw: EU); reference period: 2030; comparison period: -; type: level.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.coesh.2026.100772>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.sciencedirect.com/science/article/pii/S2468584426000681/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7224273614.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7224273614.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Report on Supporting and Assessing the National Open Science and Research Assessment Reform](<https://doi.org/10.5281/zenodo.23959638>)

- **OpenAlex:** [https://openalex.org/W7225249511](<https://openalex.org/W7225249511>)
- **DOI:** [https://doi.org/10.5281/zenodo.23959638](<https://doi.org/10.5281/zenodo.23959638>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-29; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Report on Supporting and Assessing the National Open Science and Research Assessment Reform

Matched phrase(s): open science. Quote SHA-256: `92b7bb09f6f6cee68ce71f16302374a72c680c5799134c3dc7fc146bd85e3971`; field SHA-256: `92b7bb09f6f6cee68ce71f16302374a72c680c5799134c3dc7fc146bd85e3971`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This report documents Ukraine’s advances in open science and research assessment during the full-scale war and Open4UA’s contribution to national reform.

Matched phrase(s): open science. Quote SHA-256: `4d9a9a73362ce8dc718f6736e50e59a5c88d042498b3cafc7af4505fb4edb384`; field SHA-256: `a3f34a9abb2624914774b4bf2f877ff2b0ed933a08b20683f15081eb29bc330e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Prepared as the consortium’s self-assessment under task T6.2, it covers 1 November 2023–15 October 2026 and reviews progress against the National Open Science Plan, the recommendations in deliverable D2.4 and the European Research Area Roadmap.

Matched phrase(s): European Research Area, open science. Quote SHA-256: `c8547733c61a6c02574a3f08948fc787def1bc1e0f5d8cf83f0ab3dbb89742fd`; field SHA-256: `a3f34a9abb2624914774b4bf2f877ff2b0ed933a08b20683f15081eb29bc330e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Funded by the European Union.

Matched phrase(s): European Union. Quote SHA-256: `1d77e71a47826e1ee5b6f8f5ca8a3cc2db9faae9aedf86cff223e9cf3731ddfb`; field SHA-256: `a3f34a9abb2624914774b4bf2f877ff2b0ed933a08b20683f15081eb29bc330e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23959638>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/23959639/files/Open4UA_D6.2_v1.0_EN-UK.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23959639>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225249511.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225249511.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Impacts of contrail accouting in the EU ETS: A large-scale analysis of European operations in 2018](<https://openalex.org/W7252512661>)

- **OpenAlex:** [https://openalex.org/W7252512661](<https://openalex.org/W7252512661>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** elib (German Aerospace Center); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-29; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Impacts of contrail accouting in the EU ETS: A large-scale analysis of European operations in 2018

Matched phrase(s): EU ETS. Quote SHA-256: `bd801e970fc3982dc47e9a65e9ab35f115cec758e2a34594c3d387872fdf220a`; field SHA-256: `bd801e970fc3982dc47e9a65e9ab35f115cec758e2a34594c3d387872fdf220a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Consequently, the European Union (EU) revised its Emissions Trading System (ETS), requiring aircraft operators to monitor and report total climate effects and provide CO2 equivalent (CO2e) emissions per flight since January 2025.

Matched phrase(s): Emissions Trading System. Quote SHA-256: `726744281df04476227f8eb39d422a2ad169ad17b5aaa6f7b88e35439fcd3d12`; field SHA-256: `11878fe0eb09aa178d9ac0a25105359a46d5a413d026fbdb44de00e5b58ac674`.

**Access routes:**

- [Advertised landing page](<https://elib.dlr.de/228711/1/EASN_Presentation_Zengerling%20et%20al_20261029_final.pdf>); OpenAlex OA flag: no; license: license not recorded; version: acceptedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://elib.dlr.de/228711/1/EASN_Presentation_Zengerling%20et%20al_20261029_final.pdf>); OpenAlex OA flag: no; license: license not recorded; version: acceptedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Supporting Research Careers in Europe: From Policy to Better Careers for Stronger Innovation](<https://doi.org/10.5281/zenodo.23745192>)

- **OpenAlex:** [https://openalex.org/W7224262964](<https://openalex.org/W7224262964>)
- **DOI:** [https://doi.org/10.5281/zenodo.23745192](<https://doi.org/10.5281/zenodo.23745192>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-28; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_careers (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Supporting Research Careers in Europe: From Policy to Better Careers for Stronger Innovation

Matched phrase(s): research careers. Quote SHA-256: `e77a1a07a1654ebcc9298481d2d98bb6a948fc2d30b50073c601f8cf28b7684a`; field SHA-256: `e77a1a07a1654ebcc9298481d2d98bb6a948fc2d30b50073c601f8cf28b7684a`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23745192>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23745193>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Default emissions values, verification costs and strategic abatement under the EU Carbon Border Adjustment Mechanism](<https://doi.org/10.1080/00036846.2026.2754322>)

- **OpenAlex:** [https://openalex.org/W7224544743](<https://openalex.org/W7224544743>)
- **DOI:** [https://doi.org/10.1080/00036846.2026.2754322](<https://doi.org/10.1080/00036846.2026.2754322>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Applied Economics; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-28; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Default emissions values, verification costs and strategic abatement under the EU Carbon Border Adjustment Mechanism

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `68bd3eadf22eb0b16dce8507752ef8b54b82893b0238b381ca4054058838a8aa`; field SHA-256: `68bd3eadf22eb0b16dce8507752ef8b54b82893b0238b381ca4054058838a8aa`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union’s Carbon Border Adjustment Mechanism (CBAM) allows covered imports to be assessed using verified actual emissions or regulatory defaults.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `fdb8ab1f763e60d16e9fef2c102b55146604878526427c3b1dc5b27204b96b0b`; field SHA-256: `a7286f5ae93b638dd4305a8803b9a3f6cd4a812f353deb0e5f3794c08236c1e6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The model incorporates verification costs, free-allocation adjustments, non-negative certificate liability and the incidence of CBAM costs.

Matched phrase(s): CBAM. Quote SHA-256: `ba4056d6e9e94b814c129922b8972b28885ebc26b731c3c35644cbf96dac893b`; field SHA-256: `a7286f5ae93b638dd4305a8803b9a3f6cd4a812f353deb0e5f3794c08236c1e6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Consequently, tighter CBAM treatment may increase emissions associated with modelled EU-bound output, although this outcome depends on abatement-cost structure and becomes more restrictive as output-scaled costs become more important.

Matched phrase(s): CBAM. Quote SHA-256: `0b40ffc9b5d15cf5137ba64e6dd8c97c929b45a8644e7de070d2c583c661bea0`; field SHA-256: `a7286f5ae93b638dd4305a8803b9a3f6cd4a812f353deb0e5f3794c08236c1e6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Overall, the findings highlight how default values, verification costs, cost incidence and abatement technology interact to shape exporters’ responses to CBAM.

Matched phrase(s): CBAM. Quote SHA-256: `1b46bd799907f58c26b485e6c2363879f755d11986e28e18174f11701d42d427`; field SHA-256: `a7286f5ae93b638dd4305a8803b9a3f6cd4a812f353deb0e5f3794c08236c1e6`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1080/00036846.2026.2754322>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.tandfonline.com/doi/pdf/10.1080/00036846.2026.2754322?needAccess=true>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://researchportal.murdoch.edu.au/esploro/outputs/journalArticle/Default-emissions-values-verification-costs-and/991005936894907891>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://researchportal.murdoch.edu.au/view/delivery/61MUN_INST/12205697800007891/13205857160007891>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7224544743.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7224544743.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Understanding and Complying with NIS2 and DORA: The EU NIS2 Directive and the Digital Operational Resilience Act: history, requirements and a practical compliance program](<https://doi.org/10.5281/zenodo.23700735>)

- **OpenAlex:** [https://openalex.org/W7223859644](<https://openalex.org/W7223859644>)
- **DOI:** [https://doi.org/10.5281/zenodo.23700735](<https://doi.org/10.5281/zenodo.23700735>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Understanding and Complying with NIS2 and DORA: The EU NIS2 Directive and the Digital Operational Resilience Act: history, requirements and a practical compliance program

Matched phrase(s): NIS2. Quote SHA-256: `75b5458470e3dfa1726654262062032c4006b3721729196f5a0f921ac78dd23c`; field SHA-256: `75b5458470e3dfa1726654262062032c4006b3721729196f5a0f921ac78dd23c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> An executive and technical white paper on the European Union's NIS2 Directive (Directive (EU) 2022/2555) and the Digital Operational Resilience Act, DORA (Regulation (EU) 2022/2554).

Matched phrase(s): Directive (EU) 2022/2555, NIS2. Quote SHA-256: `0ed97ef0d97fe2dcea989bd1c14e148721aa02f43adbe57d139d48143c38dc98`; field SHA-256: `3c9709ad6e07a0871572d3a7b210554754a42276ffc9dd25d907ca56b603fc9c`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23700735>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/23700736/files/DCAG-NISDORA-WP-001-v1.0.pdf>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23700736>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7223859644.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7223859644.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The Role of ERIC Research Infrastructures in Advancing FAIR and Open Science: The Case of CESSDA](<https://doi.org/10.5281/zenodo.23722342>)

- **OpenAlex:** [https://openalex.org/W7224132942](<https://openalex.org/W7224132942>)
- **DOI:** [https://doi.org/10.5281/zenodo.23722342](<https://doi.org/10.5281/zenodo.23722342>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Role of ERIC Research Infrastructures in Advancing FAIR and Open Science: The Case of CESSDA

Matched phrase(s): open science. Quote SHA-256: `983791cff597247aa8bbf73d4a0dccf6943dea8e57dba01700cedd68013b7fa1`; field SHA-256: `983791cff597247aa8bbf73d4a0dccf6943dea8e57dba01700cedd68013b7fa1`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This presentation explores how European research infrastructures support national implementation of FAIR and Open Science through the example of the Slovene Social Science Data Archives (ADP) and its participation in CESSDA ERIC.

Matched phrase(s): open science. Quote SHA-256: `519f9f404b8c6cb0056c5c2235b981a888f11ec5651c349336f409b80066defa`; field SHA-256: `b74bf9c82ebabf83e170e33a86d93755a5e0242dac18eae2c4a419ab1eeb833c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> ADP serves as Slovenia's national social science data repository and CESSDA Service Provider, translating national Open Science policies and FAIR requirements into practical services for researchers, including data curation, long-term preservation, data publishing, training, and research data management support.

Matched phrase(s): open science. Quote SHA-256: `ec65d0be22ec27e619453fcee320e13002371abc6f6d16e0dae0b502bb4a01df`; field SHA-256: `b74bf9c82ebabf83e170e33a86d93755a5e0242dac18eae2c4a419ab1eeb833c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The presentation demonstrates how CESSDA enables ADP to implement internationally recognised FAIR data practices, increase the visibility and reusability of Slovenian research data, and contribute to broader European initiatives such as the European Open Science Cloud (EOSC).

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `ee66daf8422be8cd2f8370f0500ca14233a767c48c0b81ded581c48030dd4235`; field SHA-256: `b74bf9c82ebabf83e170e33a86d93755a5e0242dac18eae2c4a419ab1eeb833c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Drawing on the Slovenian Open Science policy framework and ADP's experience, the presentation highlights how international collaboration, community building, and sustainable research infrastructures can accelerate national progress towards Open Science and FAIR data.

Matched phrase(s): open science. Quote SHA-256: `9705fdb306f6ba416fe5b23094d41855cffbcf66bf165f5456d21360d9842bd1`; field SHA-256: `b74bf9c82ebabf83e170e33a86d93755a5e0242dac18eae2c4a419ab1eeb833c`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23722342>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/23722343/files/Deic2026_VipavcBrvar_Role_of_CESSDA_in_Open_Science_v1_2.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23722343>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7224132942.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7224132942.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Psychometric Networks and Latent Profiles of Job Crafting: A Reproducible Data-to-Publication Workflow Using the European Open Science Cloud EU Node](<https://doi.org/10.17605/osf.io/b4hwr>)

- **OpenAlex:** [https://openalex.org/W7223869019](<https://openalex.org/W7223869019>)
- **DOI:** [https://doi.org/10.17605/osf.io/b4hwr](<https://doi.org/10.17605/osf.io/b4hwr>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Open Science Framework; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Psychometric Networks and Latent Profiles of Job Crafting: A Reproducible Data-to-Publication Workflow Using the European Open Science Cloud EU Node

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `44a0b6bc559e80513f99d6ec57c8975c3e63b597a8994ba29355de59c46902c5`; field SHA-256: `44a0b6bc559e80513f99d6ec57c8975c3e63b597a8994ba29355de59c46902c5`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Second, the project will provide a methodological primer illustrating a transparent and reproducible data-to-publication workflow, with computational analyses conducted on the European Open Science Cloud EU Node.

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `590ebbe687d4894f8b24f976827e5a89d2dc20c6735330975c3a7559fea14d8f`; field SHA-256: `797c3969e3d305ca356342fe6714a167d9790fc8349b60a824874ae3435f9140`.

**Access routes:**

- [Advertised landing page](<https://osf.io/d7625>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.17605/osf.io/b4hwr>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Intersectional Pathways in European Research Careers: Lived Experiences of Women Researchers and Policy Implications](<https://doi.org/10.5281/zenodo.23686473>)

- **OpenAlex:** [https://openalex.org/W7223966123](<https://openalex.org/W7223966123>)
- **DOI:** [https://doi.org/10.5281/zenodo.23686473](<https://doi.org/10.5281/zenodo.23686473>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_careers (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Intersectional Pathways in European Research Careers: Lived Experiences of Women Researchers and Policy Implications

Matched phrase(s): research careers. Quote SHA-256: `810e25375db7ba905ed387268e8339d96a246a7ee9caa46c760bc2ad4e319462`; field SHA-256: `810e25375db7ba905ed387268e8339d96a246a7ee9caa46c760bc2ad4e319462`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This report presents findings from 15 semi-structured interviews conducted between April and August 2026 with women researchers at recognised (R2) and established (R3) career stages across Europe.

Matched phrase(s): Europe. Quote SHA-256: `1b7bd1f79394489d11e5a35c89dd0dc3fa0ed6cc3fe028652be17f73563caddf`; field SHA-256: `f6db8adbabcc7603df28c69c408656362f5c213974b7f548e38d442f5f7067b4`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23686473>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/23686474/files/CCA%20WG4%20D2_1_final.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23686474>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7223966123.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7223966123.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Exploring the implication of EU’s carbon border adjustment mechanism on Nigeria](<https://doi.org/10.69648/mlpv5543>)

- **OpenAlex:** [https://openalex.org/W7227468160](<https://openalex.org/W7227468160>)
- **DOI:** [https://doi.org/10.69648/mlpv5543](<https://doi.org/10.69648/mlpv5543>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Law and Politics; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Exploring the implication of EU’s carbon border adjustment mechanism on Nigeria

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `2836cdb88ea871e70448c0cabfa90514775e3a001c7c00fe49c75d38171391be`; field SHA-256: `2836cdb88ea871e70448c0cabfa90514775e3a001c7c00fe49c75d38171391be`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU’s Carbon Border Adjustment Mechanism (CBAM) aims to address the problem of carbon leakage and enhance the competitiveness of EU local producers by imposing carbon tax on imports from non-EU nations.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `63b3c393a412a48da16ce097eeac344fad8143c47ee71b5b5fbaed2f304e972c`; field SHA-256: `0eb6c5454707bb002cdc6df7ece8b3d188809916729c441d12181307d4d3ee40`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> However, CBAM will have significant economic implications for developing countries, including Nigeria, who have not established carbon tax policy similar to the EU’s Emission Trading System (ETS).

Matched phrase(s): CBAM. Quote SHA-256: `3d45f6df6abca6e8bd29adfdec1b0859cc5a008a6a4c66ad165c38876885c4df`; field SHA-256: `0eb6c5454707bb002cdc6df7ece8b3d188809916729c441d12181307d4d3ee40`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper aims to explore the impacts of CBAM on Nigeria’s exports.

Matched phrase(s): CBAM. Quote SHA-256: `aaa26861bed8a97541395a8c4794d10efa517ec6f5220415e713eafa7ef8a18d`; field SHA-256: `0eb6c5454707bb002cdc6df7ece8b3d188809916729c441d12181307d4d3ee40`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The article argues that given that Nigerian does not currently operate a compliance carbon pricing regime, CBAM could have significant effect on the country’s exports to the EU.

Matched phrase(s): CBAM. Quote SHA-256: `9a2fdaae5d581b1df3c6326e18ede2442c89914a5a609249939d92733cb9fc0f`; field SHA-256: `0eb6c5454707bb002cdc6df7ece8b3d188809916729c441d12181307d4d3ee40`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.69648/mlpv5543>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://jlp.ibupress.com/file/HO1QJQI6Led/jlp-7-2-03-alatise.pdf>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7227468160.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7227468160.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Advanced Materials Open Science Centre at the Carpathian National University (Ukraine): CNU-OpenLab](<https://doi.org/10.5281/zenodo.23697012>)

- **OpenAlex:** [https://openalex.org/W7223792309](<https://openalex.org/W7223792309>)
- **DOI:** [https://doi.org/10.5281/zenodo.23697012](<https://doi.org/10.5281/zenodo.23697012>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Advanced Materials Open Science Centre at the Carpathian National University (Ukraine): CNU-OpenLab

Matched phrase(s): open science. Quote SHA-256: `b54c3ebdb15be6345c76a013386b8a7863f57d83e9f9255970ddfb20bf74919e`; field SHA-256: `b54c3ebdb15be6345c76a013386b8a7863f57d83e9f9255970ddfb20bf74919e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The PNU-OpenLab project has provided Ukrainian and European scientific communities with new opportunities for accessing research data, scientific infrastructure, digital services and Open Science expertise, particularly in advanced materials science and nanotechnology.

Matched phrase(s): open science. Quote SHA-256: `53ed5c99ee9d6cc9dc18654eb3ec0b42c00be81080992955438049fe0e1caf7f`; field SHA-256: `0344eb75be1080e1264b861b29548a96892b0cc34176bfbd8b6d535d0a642a42`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The DataSet repository, based on InvenioRDM, enables researchers to publish, preserve, discover and reuse scientific datasets, publications, software and methodological materials in accordance with FAIR principles.

Matched phrase(s): FAIR principles. Quote SHA-256: `c0304678f22956aca53a005d22751360266831c8f3f41a839d82cd5ffa7fa224`; field SHA-256: `0344eb75be1080e1264b861b29548a96892b0cc34176bfbd8b6d535d0a642a42`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The university's admission to the OpenAIRE consortium creates opportunities for Ukrainian researchers to engage more actively with European Open Science initiatives, benefit from shared expertise and services, and contribute to the development of interoperable research infrastructures within the European Research Area.

Matched phrase(s): European Research Area, open science. Quote SHA-256: `cafeba752b05fb06dd66fcfce33acdb8bea8dc721369ba750cde311b1f403321`; field SHA-256: `0344eb75be1080e1264b861b29548a96892b0cc34176bfbd8b6d535d0a642a42`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This research was conducted within the PNU-OpenLab project “Advanced Materials Open Science Centre at the Precarpathian National University (Ukraine)”, funded through the First Open Call of OSCARS – Open Science Clusters’ Action for Research and Society.

Matched phrase(s): open science. Quote SHA-256: `c2859c108d3c8bc2949b0af486cefcf34d0ed136436447afb38c927b15922b64`; field SHA-256: `0344eb75be1080e1264b861b29548a96892b0cc34176bfbd8b6d535d0a642a42`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23697012>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23697013>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [From Manufacturing Support to Lifecycle Value. Aligning EU PV Industrial Policy with Quality and Reliability](<https://doi.org/10.4229/eupvsec2026/5dv.3.31>)

- **OpenAlex:** [https://openalex.org/W7223673463](<https://openalex.org/W7223673463>)
- **DOI:** [https://doi.org/10.4229/eupvsec2026/5dv.3.31](<https://doi.org/10.4229/eupvsec2026/5dv.3.31>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** EU PVSEC; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-26; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Aligning EU PV Industrial Policy with Quality and Reliability

Matched phrase(s): industrial policy. Quote SHA-256: `77f48c25e14b912d36237cd12c0428a8c307dbd36b6c0d0ce4f3a38bb85a058f`; field SHA-256: `03d8852f591374208197268dce71b3446efb1b5d3471f7e3115611525dbb9a8d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The mapping shows a broad but asymmetric policy mix: manufacturing support remains mainly project-based and capital-expenditure-led, whereas binding Net-Zero Industry Act criteria affect only defined segments of public procurement and renewable-energy auctions.

Matched phrase(s): Net-Zero Industry Act. Quote SHA-256: `3b5b5519c70d0b0fc923e2df355a2618401b5a8dcaeae7ffd454a966d3c3415f`; field SHA-256: `cc92a6b541eb9cdd65b3e2cdc47fc1cabc567fe10b9b09608b18c2187b888d3e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.4229/eupvsec2026/5dv.3.31>); OpenAlex OA flag: yes; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [EU ETS and Transshipment Hub Competition: A Resource-Based Systems Thinking Assessment of Cai Mep-Thi Vai and Singapore](<https://doi.org/10.4108/tsoe.15115>)

- **OpenAlex:** [https://openalex.org/W7223689946](<https://openalex.org/W7223689946>)
- **DOI:** [https://doi.org/10.4108/tsoe.15115](<https://doi.org/10.4108/tsoe.15115>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** EAI Endorsed Transactions on Transportation Systems and Ocean Engineering; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-26; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> EU ETS and Transshipment Hub Competition: A Resource-Based Systems Thinking Assessment of Cai Mep-Thi Vai and Singapore

Matched phrase(s): EU ETS. Quote SHA-256: `50820568f06f11638e151d6190f5ac94169f42568501df966c18deff6a51348a`; field SHA-256: `50820568f06f11638e151d6190f5ac94169f42568501df966c18deff6a51348a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The extension of the EU Emissions Trading System (EU ETS) to shipping raises the compliance cost of calling vessels.

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `0c886607c56701242c99400c3220f5f2267102ba82fa8820eff32f33de1cdfe4`; field SHA-256: `49e02d6cda296adf5187391d735a79f359f3688ec2b47d138965e930378837b8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A cost simulation shows CM-TV trails Singapore on the EU ETS component alone but gains a net saving through FuelEU Maritime’s lower-cost domestic fuel, though congestion and certificate verification lag can erode it.

Matched phrase(s): EU ETS. Quote SHA-256: `b2b96c1fd738a4e4ebc03a736dc8f566ad2029f0ebaefce2d013fd330851786e`; field SHA-256: `49e02d6cda296adf5187391d735a79f359f3688ec2b47d138965e930378837b8`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.4108/tsoe.15115>); OpenAlex OA flag: yes; license: cc-by-nc-sa; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://publications.eai.eu/index.php/tsoe/article/download/15115/4504>); OpenAlex OA flag: yes; license: cc-by-nc-sa; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7223689946.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7223689946.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Legal Regulation of Cyber Resilience in the European Union in the Context of the Challenges Posed by Distributed Ledger Technology: The Problem of Bridging the Techno-Regulatory Gap](<https://doi.org/10.37750/2616-6798.2026.3(58).376751>)

- **OpenAlex:** [https://openalex.org/W7223400891](<https://openalex.org/W7223400891>)
- **DOI:** [https://doi.org/10.37750/2616-6798.2026.3(58).376751](<https://doi.org/10.37750/2616-6798.2026.3(58).376751>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** INFORMATION AND LAW; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_cyber_resilience (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Legal Regulation of Cyber Resilience in the European Union in the Context of the Challenges Posed by Distributed Ledger Technology: The Problem of Bridging the Techno-Regulatory Gap

Matched phrase(s): cyber resilience. Quote SHA-256: `cfdd989581f19712d98d0ebefdada1555b5bc2e49fe873e1691b190a75cfa061`; field SHA-256: `cfdd989581f19712d98d0ebefdada1555b5bc2e49fe873e1691b190a75cfa061`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines the legal regulation of cyber resilience in the EU in light of the challenges posed by distributed ledger technology, primarily in the context of bridging the techno-regulatory gap.

Matched phrase(s): cyber resilience. Quote SHA-256: `3d0e6aedde5ed10ff7ed64b115f7420d5474b06e3f4630b538796b85e322d520`; field SHA-256: `1988d52ffdb5923dc8f8d82c964bc8e96ce5a6791f0bbf9f25846612e051ffaf`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Based on the research conducted, the conclusion is drawn that the legal regulation of cyber resilience in the European Union is evolving in response to the increasing complexity of the digital environment, particularly the use of distributed ledger technology, where traditional cybersecurity models no longer provide an adequate level of protection.

Matched phrase(s): cyber resilience. Quote SHA-256: `1fc81ff1df9b04d24f602358d6fca6582f8422bf8bb06b8e089f8bb8b2f047e8`; field SHA-256: `1988d52ffdb5923dc8f8d82c964bc8e96ce5a6791f0bbf9f25846612e051ffaf`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The transition from cybersecurity to cyber resilience signifies a shift in focus from individual threat prevention measures to the comprehensive ability of entities to anticipate cyber risks, withstand incidents, minimize their consequences, restore operations, and adapt to new technological conditions.

Matched phrase(s): cyber resilience. Quote SHA-256: `768242e51b23b4292d1f72f30f7751dec77abc4dee3df0ae3e61216dd0fdd851`; field SHA-256: `1988d52ffdb5923dc8f8d82c964bc8e96ce5a6791f0bbf9f25846612e051ffaf`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It is argued that for Ukraine, the significance of this experience lies in the opportunity to further develop a risk-based approach to cybersecurity and cyber resilience, clarifying the obligations of service providers involved in the circulation of virtual assets, strengthening requirements for the protection of private keys, and establishing a regulatory model in which technological innovation does not outpace the law to the extent that it creates a techno-regulatory gap.

Matched phrase(s): cyber resilience. Quote SHA-256: `ccd4cc4479d88b38f5ea70f3c95a130b0057400861f1cea8c4e66e9fb4bac286`; field SHA-256: `1988d52ffdb5923dc8f8d82c964bc8e96ce5a6791f0bbf9f25846612e051ffaf`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.37750/2616-6798.2026.3(58).376751>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://il.ippi.org.ua/article/download/376751/359721>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://il.ippi.org.ua/article/view/376751>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7223400891.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7223400891.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Aligning the EU Carbon Border Adjustment Mechanism With the Sustainable Development Goals: A Transboundary Policy Coherence Framework](<https://doi.org/10.1002/sd.71774>)

- **OpenAlex:** [https://openalex.org/W7223183314](<https://openalex.org/W7223183314>)
- **DOI:** [https://doi.org/10.1002/sd.71774](<https://doi.org/10.1002/sd.71774>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Sustainable Development; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-22; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Aligning the EU Carbon Border Adjustment Mechanism With the Sustainable Development Goals: A Transboundary Policy Coherence Framework

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `4178ec65dbfd5c6e7a206795e7a9f310b689b59494971d4c96d6422f72df828a`; field SHA-256: `4178ec65dbfd5c6e7a206795e7a9f310b689b59494971d4c96d6422f72df828a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We introduce a Transboundary Policy Coherence Framework (TPCF) to align the EU Carbon Border Adjustment Mechanism (CBAM) with the Sustainable Development Goals (SDGs).

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `1c12e3004198087923a6a34db4f4d7791b18266e6280907fd21b2c7f29e19db4`; field SHA-256: `769f0fbe0a13f86f4500fc8a55934181499945b4c034e21ea72fc7f5b86359d0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We identify 69 SDG targets across three CBAM dimensions: carbon regulation (56), industry (44), and energy system (31).

Matched phrase(s): CBAM. Quote SHA-256: `98af725f705c9f5461e07eb31ae75ad8ce8af39d9e51438685c6729bba83846a`; field SHA-256: `769f0fbe0a13f86f4500fc8a55934181499945b4c034e21ea72fc7f5b86359d0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Sectoral results show that CBAM‐SDG alignment varies across sectors and requires consideration of carbon regulation alongside industry and energy system dimensions.

Matched phrase(s): CBAM. Quote SHA-256: `5de2e57a85282de6136b909d96c5d6f2c312d377cc0e3d699874cde4524cb399`; field SHA-256: `769f0fbe0a13f86f4500fc8a55934181499945b4c034e21ea72fc7f5b86359d0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We propose 30 indicators to guide CBAM implementation beyond regulation by integrating industry and energy system into policy decisions and strengthening alignment with the SDGs.

Matched phrase(s): CBAM. Quote SHA-256: `6d6bf76b49c31c6b45efac0c65beef81441c64b5a2ff2e1637e9d9e12f039dd2`; field SHA-256: `769f0fbe0a13f86f4500fc8a55934181499945b4c034e21ea72fc7f5b86359d0`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1002/sd.71774>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/sd.71774>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://resolver.tno.nl/uuid:70a72e93-d425-44c5-8c96-1e7cebba3055>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://publications.tno.nl/publication/34647082/vdFUzPJy/Peyerl-2026-Aligning.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.82135/tno-1036931>); OpenAlex OA flag: yes; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7223183314.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7223183314.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Do Time Series Foundation Models Forecast Carbon Prices? Leakage-Free Evidence from the EU ETS and China’s Carbon Markets](<https://doi.org/10.3390/en19204999>)

- **OpenAlex:** [https://openalex.org/W7223125478](<https://openalex.org/W7223125478>)
- **DOI:** [https://doi.org/10.3390/en19204999](<https://doi.org/10.3390/en19204999>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Energies; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-21; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Leakage-Free Evidence from the EU ETS and China’s Carbon Markets

Matched phrase(s): EU ETS. Quote SHA-256: `13f2dcdcf2168c3517cc02a6f92239e80f7b5885b0d7159cfc7f7a6768feac95`; field SHA-256: `a2ec86e19e67146ff9bd8aa1c4175fa6fa73a88d998335e778046b37c1a961b2`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Time series foundation models (TSFMs) promise accurate zero-shot forecasts, but their value for carbon markets has been examined only in the European Union Emissions Trading System (EU ETS).

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `63e3fb31eb7c84b9ba9438372779575a506178333999bbc4acb1b56ce268a83e`; field SHA-256: `02db08cbe31c021b2753ca26b6d2a6a820b3b02f7db0941e55e49167f81eb47d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We evaluate Chronos-2 and TimesFM-2.5 alongside six benchmark and hybrid models in four markets (the EU ETS, China’s national ETS, and the Hubei and Guangdong pilots) at horizons of 1–60 trading days, using a rolling-origin design without information beyond the forecast origin.

Matched phrase(s): EU ETS. Quote SHA-256: `67784e8e25c3ec93035f60b6dcd7fff64ddae8f129240e714f7797bf824d05ea`; field SHA-256: `02db08cbe31c021b2753ca26b6d2a6a820b3b02f7db0941e55e49167f81eb47d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> No model significantly outperforms the random walk in the EU ETS.

Matched phrase(s): EU ETS. Quote SHA-256: `ee288080d8ba561e660ec511238c0d2ce6cb2bb97c7ff6ec3972d3bdfbfaeada`; field SHA-256: `02db08cbe31c021b2753ca26b6d2a6a820b3b02f7db0941e55e49167f81eb47d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/en19204999>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/e9ffed91c0654133b59283cc1e2a38bd>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [The Layered Institutional Architecture of the EU's Common Security and Defence Policy: Bridging Treaty Law and Operational Authority](<https://doi.org/10.5281/zenodo.23495214>)

- **OpenAlex:** [https://openalex.org/W7223061112](<https://openalex.org/W7223061112>)
- **DOI:** [https://doi.org/10.5281/zenodo.23495214](<https://doi.org/10.5281/zenodo.23495214>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** University of Groningen research database (University of Groningen / Centre for Information Technology); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-20; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Layered Institutional Architecture of the EU's Common Security and Defence Policy: Bridging Treaty Law and Operational Authority

Matched phrase(s): Common Security and Defence Policy. Quote SHA-256: `6c1cfb16e0bdf8ba5405ddf1a1866716be70622e3e9c083a25fd42736cf92258`; field SHA-256: `6c1cfb16e0bdf8ba5405ddf1a1866716be70622e3e9c083a25fd42736cf92258`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The Treaty provisions on the Common Security and Defence Policy (CSDP) name only a few actors: the European Council, the Council, the High Representative and the European Defence Agency.

Matched phrase(s): Common Security and Defence Policy. Quote SHA-256: `3ec2c593b9e9b8e9f6d910d8bf2c84468b36d036c7332f58b68134f5316dd2b7`; field SHA-256: `7056c4d0fdda46641cfa119d8ec664f5dc9399b6fcbc997d69fc882bf83b6504`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper maps that architecture in five layers, ordered by legal pedigree: a constitutional layer of Treaty-named institutions, a political-military preparatory layer centred on the Political and Security Committee, an administrative-operational layer inside the European External Action Service, an agency layer of bodies with their own legal personality, and a financial-governance layer formed by the extra-budgetary European Peace Facility.

Matched phrase(s): European Peace Facility. Quote SHA-256: `e14fb50c1b5cfa31e112fd9dfcbf83ca3fe1c38d6147d80ddb3bb85a01adc680`; field SHA-256: `7056c4d0fdda46641cfa119d8ec664f5dc9399b6fcbc997d69fc882bf83b6504`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The Court of Justice has begun to review their administrative and budgetary acts, but since KS and KD it declines jurisdiction over acts directly related to political or strategic choices, as Hungary v European Peace Facility and Council shows.

Matched phrase(s): European Peace Facility. Quote SHA-256: `c96f3e2817fd5272e4065833027f8c5cee110e3bb4c0143bd6566d653b98c63b`; field SHA-256: `7056c4d0fdda46641cfa119d8ec664f5dc9399b6fcbc997d69fc882bf83b6504`.

**Access routes:**

- [Advertised landing page](<https://research.rug.nl/en/publications/c3ce55b7-acfa-48e5-9c96-4faf21b82fc5>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://pure.rug.nl/ws/files/1576682317/Wessel-DELI-WP-5-2026.pdf>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23495214>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23495215>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7223061112.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7223061112.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Does the EU Carbon Border Adjustment Mechanism reduce India’s engineering exports? Evidence from monthly product-level data](<https://doi.org/10.21203/rs.3.rs-11406718/v1>)

- **OpenAlex:** [https://openalex.org/W7223015872](<https://openalex.org/W7223015872>)
- **DOI:** [https://doi.org/10.21203/rs.3.rs-11406718/v1](<https://doi.org/10.21203/rs.3.rs-11406718/v1>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Research Square; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-20; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Does the EU Carbon Border Adjustment Mechanism reduce India’s engineering exports?

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `25f49e9bf7ffe1addcd261dd296328f9e1620d1e52f32bd2520b995c1febd0e0`; field SHA-256: `a809db8380ff86583972c4a582fc10ffeb6792dcca1655d7fe261b58fc352048`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union’s (EU) Carbon Border Adjustment Mechanism (CBAM) began with a reporting phase in October 2023 and has required payment since January 2026.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `089b1244ebc830969539ba763022594717449fe9a385f9fed388c0dc38cc5a91`; field SHA-256: `a3d84423dcdaddd2ea82d57adb58ad5cc08ff02e6ce6afd1640a473586ba3d98`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper estimates the effect of CBAM coverage on India’s monthly exports of engineering goods to Europe from January 2022 to July 2026, using official data from India’s Department of Commerce.

Matched phrase(s): CBAM. Quote SHA-256: `9557c4d7b022b904b75cec9e3b08cad8f7a35e32d5869f706256108b5ec60e49`; field SHA-256: `a3d84423dcdaddd2ea82d57adb58ad5cc08ff02e6ce6afd1640a473586ba3d98`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A difference-in-differences design compares five engineering product groups already inside CBAM, such as fasteners and aluminium articles, with seven similar groups outside it.

Matched phrase(s): CBAM. Quote SHA-256: `ab13cd626f8e429a7a861d6bcc15ff9685ec5b9214a9acb942f08d6c22236864`; field SHA-256: `a3d84423dcdaddd2ea82d57adb58ad5cc08ff02e6ce6afd1640a473586ba3d98`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.21203/rs.3.rs-11406718/v1>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.researchsquare.com/article/rs-11406718/latest.pdf>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7223015872.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7223015872.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The European Union and Digital Sovereignty: NIS 2 Directive, a Strategic Asset or Handicap in Geopolitical Cyberspace Competition?](<https://doi.org/10.36128/vk3bep89>)

- **OpenAlex:** [https://openalex.org/W7222915297](<https://openalex.org/W7222915297>)
- **DOI:** [https://doi.org/10.36128/vk3bep89](<https://doi.org/10.36128/vk3bep89>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** PRAWO i WIĘŹ; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-19; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The European Union and Digital Sovereignty: NIS 2 Directive, a Strategic Asset or Handicap in Geopolitical Cyberspace Competition?

Matched phrase(s): NIS 2 Directive. Quote SHA-256: `f5165f45b4bcfa954733da7b67fd9c5bc201845e64ed80d3a93508f921a3fa2b`; field SHA-256: `f5165f45b4bcfa954733da7b67fd9c5bc201845e64ed80d3a93508f921a3fa2b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> We will specifically analyze the requirements of the European Union's NIS 2 Directive and the complexities of its implementation.

Matched phrase(s): NIS 2 Directive. Quote SHA-256: `d041b513cf2944b7d4b87b2979fd46880b60a8c93c45ffc48134802063009489`; field SHA-256: `da317b17e77cecbca4b0e4646c552f91acbcc5beae9bd0b80229c2f57e5e3a19`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.36128/vk3bep89>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://prawoiwiez.edu.pl/index.php/piw/article/download/2088/1515>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7222915297.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7222915297.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The DETANGLE Brief 3 - The NIS2 Patchwork (workshop) 29 Oct 2026](<https://doi.org/10.5281/zenodo.23728658>)

- **OpenAlex:** [https://openalex.org/W7224103022](<https://openalex.org/W7224103022>)
- **DOI:** [https://doi.org/10.5281/zenodo.23728658](<https://doi.org/10.5281/zenodo.23728658>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-15; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The DETANGLE Brief 3 - The NIS2 Patchwork (workshop) 29 Oct 2026

Matched phrase(s): NIS2. Quote SHA-256: `e1e0f77c39464af6415f9bb2c8eb463055e8229decb2e05650d1a987db8f0036`; field SHA-256: `e1e0f77c39464af6415f9bb2c8eb463055e8229decb2e05650d1a987db8f0036`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Across three expert-led sessions, we will examine how NIS2 is being implemented across EU Member States, how different EU digital regulations intersect, and how national authorities approach cybersecurity supervision and enforcement.

Matched phrase(s): NIS2. Quote SHA-256: `1f8c1ae702e673f06c3679cefc91b2ed7de7b6a301f674e37f75cfd0f7b224ab`; field SHA-256: `e10af440010191ecaa4f4dda30d14f345167f9ed00d30d2126517ef676faa69c`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23728658>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23728659>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Carbon exposure and trade adjustment: The distributional impact of the EU carbon border adjustment mechanism on African exporters](<https://doi.org/10.1016/j.inteco.2026.100759>)

- **OpenAlex:** [https://openalex.org/W7222142083](<https://openalex.org/W7222142083>)
- **DOI:** [https://doi.org/10.1016/j.inteco.2026.100759](<https://doi.org/10.1016/j.inteco.2026.100759>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Economics; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-15; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Carbon exposure and trade adjustment: The distributional impact of the EU carbon border adjustment mechanism on African exporters

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `bbd6c9c7082e6f0c48b061fe67745d8d20acee0cd3cfca33d4e8916755720346`; field SHA-256: `bbd6c9c7082e6f0c48b061fe67745d8d20acee0cd3cfca33d4e8916755720346`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.inteco.2026.100759>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [OPEN SCIENCE INFRASTRUCTURE IN SLOVAKIA AND ITS USE IN THE LIFE SCIENCES](<https://doi.org/10.62405/osiconf.2026.55>)

- **OpenAlex:** [https://openalex.org/W7225341320](<https://openalex.org/W7225341320>)
- **DOI:** [https://doi.org/10.62405/osiconf.2026.55](<https://doi.org/10.62405/osiconf.2026.55>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** «Відкрита наука та інновації» Матеріали Щорічної конференції; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-14; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> OPEN SCIENCE INFRASTRUCTURE IN SLOVAKIA AND ITS USE IN THE LIFE SCIENCES

Matched phrase(s): open science. Quote SHA-256: `2538d3c914a1b905102ef77d40dcc04d9e8bb23c79267902ec8f14ac5c238368`; field SHA-256: `2538d3c914a1b905102ef77d40dcc04d9e8bb23c79267902ec8f14ac5c238368`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Open Science infrastructure provides researchers with digital services, computational resources and data environments supporting the FAIR principles and enabling effective sharing and reuse of research outputs.

Matched phrase(s): FAIR principles, open science. Quote SHA-256: `271a20707a4a1acbccf8f1dfd984f786b80ba307533235aa87743dfc8d2f0dc6`; field SHA-256: `b4b386a0a81379ca264cc9804ceafb72b19915b6b6de5ff380eccd873ca3437d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper presents the development of Open Science infrastructure in Slovakia and demonstrates its application in the life sciences through pathogen genomics and antimicrobial resistance (AMR) surveillance.

Matched phrase(s): open science. Quote SHA-256: `6def2f9e09a3846067c05eff36c9cb4a5e7d41c19c37bfe637f46b6d26ad4cdc`; field SHA-256: `b4b386a0a81379ca264cc9804ceafb72b19915b6b6de5ff380eccd873ca3437d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Particular attention is paid to the Slovak node of the European Open Science Cloud (EOSC), the NarCoS bioinformatics platform and their role in processing and analysing large-scale genomic datasets.

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `f43c4e8b1ced9f31f4c21563a0a6d640b04f408feeb79332a4fb0026fcc17dfb`; field SHA-256: `b4b386a0a81379ca264cc9804ceafb72b19915b6b6de5ff380eccd873ca3437d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The presented use case demonstrates how federated Open Science infrastructure can support interoperable genomic analysis, strengthen data sovereignty and contribute to more effective cross-border surveillance of infectious pathogens and antimicrobial resistance.

Matched phrase(s): open science. Quote SHA-256: `d238e5ba2f6c43c1edac347b278d05c14f88a39bfb18ee6a4d51be6ed5a6f17c`; field SHA-256: `b4b386a0a81379ca264cc9804ceafb72b19915b6b6de5ff380eccd873ca3437d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.62405/osiconf.2026.55>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journal.dntb.gov.ua/mk/article/download/274/190>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225341320.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225341320.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [DEVELOPMENT OF A UKRAINIAN E-INFRASTRUCTURE CLASSIFIER AS A TOOL FOR INTEGRATION INTO THE EUROPEAN RESEARCH AREA](<https://doi.org/10.62405/osiconf.2026.54>)

- **OpenAlex:** [https://openalex.org/W7225291071](<https://openalex.org/W7225291071>)
- **DOI:** [https://doi.org/10.62405/osiconf.2026.54](<https://doi.org/10.62405/osiconf.2026.54>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** «Відкрита наука та інновації» Матеріали Щорічної конференції; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-14; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> DEVELOPMENT OF A UKRAINIAN E-INFRASTRUCTURE CLASSIFIER AS A TOOL FOR INTEGRATION INTO THE EUROPEAN RESEARCH AREA

Matched phrase(s): European Research Area. Quote SHA-256: `02bfeb1f90d4fb292534a5297b60337038b3156b5e4d3d99c10f3dce5a92ced9`; field SHA-256: `02bfeb1f90d4fb292534a5297b60337038b3156b5e4d3d99c10f3dce5a92ced9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The study aims to develop a methodological framework for the classification of Ukraine’s research e-infrastructure as a prerequisite for its integration into the European Research Area.

Matched phrase(s): European Research Area. Quote SHA-256: `b67d27fdfcb7e520a731a3927dd0599394797ad3d6abdace8b4f7742d9eb7011`; field SHA-256: `3b40f0dac4a73e372ef2fad02982460026eef25b75afbc606c4e791699a1adea`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The research is based on the analysis of European approaches to the organization and cataloguing of digital research infrastructures, including practices used within European research and open science initiatives.

Matched phrase(s): open science. Quote SHA-256: `b0ac3a81372539350487cfe5bfe3132e487cc503aa830655b10e704dafab44a8`; field SHA-256: `3b40f0dac4a73e372ef2fad02982460026eef25b75afbc606c4e791699a1adea`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> As a result, a conceptual model of the classifier was developed, covering digital research services, repositories, data infrastructures, computing resources, communication networks, and open science platforms.

Matched phrase(s): open science. Quote SHA-256: `47b86febd33e0b901256d7052ce4cdd195092acc73ce3306ebd2864c6cec92fb`; field SHA-256: `3b40f0dac4a73e372ef2fad02982460026eef25b75afbc606c4e791699a1adea`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The findings demonstrate that a unified classification framework can improve interoperability, support strategic decision-making, and facilitate the integration of Ukrainian research infrastructures into the European research and open science ecosystem.

Matched phrase(s): open science. Quote SHA-256: `ac90c7d8c75568f25573daaf02dc1ea61c522f984bfe81e20a3b6c268270533f`; field SHA-256: `3b40f0dac4a73e372ef2fad02982460026eef25b75afbc606c4e791699a1adea`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.62405/osiconf.2026.54>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journal.dntb.gov.ua/mk/article/download/273/189>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7225291071.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7225291071.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The European Union Emissions Trading System: What Can We Learn from the Proposed Changes to One of the World’s Longest-Running Carbon Pricing Policies?](<https://www.rff.org/documents/5445/IB_26-08.pdf>)

- **OpenAlex:** [https://openalex.org/W7255104112](<https://openalex.org/W7255104112>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** RePEc: Research Papers in Economics; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-13; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The European Union Emissions Trading System: What Can We Learn from the Proposed Changes to One of the World’s Longest-Running Carbon Pricing Policies?

Matched phrase(s): Emissions Trading System. Quote SHA-256: `056b70c43a86f8388708f6126617f61ce5a9de990b4a99d429f0632b05693994`; field SHA-256: `056b70c43a86f8388708f6126617f61ce5a9de990b4a99d429f0632b05693994`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> On July 17, 2026, the European Commission published a proposal to revise the EU emissions trading system (ETS).

Matched phrase(s): Emissions Trading System. Quote SHA-256: `89fac09a40bccd9c3242da64ff5b46d313e4d3b760bcefbc5d1e3047aded4eae`; field SHA-256: `989d967b90209a7e330c966c841de82079d1b34c08276696ed323efec219716d`.

**Access routes:**

- [Advertised landing page](<https://www.rff.org/documents/5445/IB_26-08.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.rff.org/documents/5445/IB_26-08.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7255104112.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7255104112.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [LIBER Position on the Future of the European Open Science Cloud (EOSC)](<https://doi.org/10.5281/zenodo.23336116>)

- **OpenAlex:** [https://openalex.org/W7221614077](<https://openalex.org/W7221614077>)
- **DOI:** [https://doi.org/10.5281/zenodo.23336116](<https://doi.org/10.5281/zenodo.23336116>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-13; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> LIBER Position on the Future of the European Open Science Cloud (EOSC)

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `09e9fff52018a14d682a1d7c9c6671de9ec2612279b94fb0dca0277ad9d719ee`; field SHA-256: `09e9fff52018a14d682a1d7c9c6671de9ec2612279b94fb0dca0277ad9d719ee`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> LIBER’s “Position on the Future of the European Open Science Cloud (EOSC)”, calls for research libraries to be included as implementation partners and in EOSC decision-making.

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `3c04ad00e228c17fd9776bfeac9b254f29cf002ca8999c8e221ef70d8077d57c`; field SHA-256: `b0277077d33ef2d962acb1a50bb4f1792f7f081c730ca627a8886acca81f02c4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper also calls for a sustainable continuation of EOSC beyond 2027 through a distinct Work Programme-based European Partnership for EOSC under the 10th EU Framework Programme for Research and Innovation (FP10).

Matched phrase(s): EU. Quote SHA-256: `a5fdcdea8207a5f213cdc470c5f332f97c49be5f6f0dd4900c33c3cc063be479`; field SHA-256: `b0277077d33ef2d962acb1a50bb4f1792f7f081c730ca627a8886acca81f02c4`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23336116>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/23336117/files/LIBER%20Position%20on%20the%20Future%20of%20EOSC_Final.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23336117>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7221614077.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7221614077.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [ESG Strategies and CBAM Adaptation in Taiwan Industries: A Case Study on Building Sustainable Competitive Advantage](<https://doi.org/10.47260/jafb/1664>)

- **OpenAlex:** [https://openalex.org/W7221544927](<https://openalex.org/W7221544927>)
- **DOI:** [https://doi.org/10.47260/jafb/1664](<https://doi.org/10.47260/jafb/1664>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Applied Finance and Banking; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-13; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> ESG Strategies and CBAM Adaptation in Taiwan Industries: A Case Study on Building Sustainable Competitive Advantage

Matched phrase(s): CBAM. Quote SHA-256: `cb424f4a86a251313603d35dabf8781d48564f9a786bc5b710054c959aaa16cd`; field SHA-256: `cb424f4a86a251313603d35dabf8781d48564f9a786bc5b710054c959aaa16cd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This case study examines SW Company, a leading Taiwanese solar energy firm, to illustrate how Taiwanese businesses integrate Environmental, Social, and Governance (ESG) principles into their core operational strategies within the global push for sustainability, and to effectively address the challenges presented by the European Union Carbon Border Adjustment Mechanism (CBAM).

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `942e0188ab9121ff53bb1d0ec33b7a7c019a263e86ce23140d8b28feb1cc24ba`; field SHA-256: `8aac62eb370414412cf25b492fdfc7b90f240b7655f8f4b368fcc5ef5ba89f83`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> SW Company's CBAM response strategy demonstrates a proactive approach, viewing the mechanism as an opportunity for innovation.

Matched phrase(s): CBAM. Quote SHA-256: `f70c711dad32533801782fdc8027eb09a2b2dc833961bc3adc5a0cf0a54a2818`; field SHA-256: `8aac62eb370414412cf25b492fdfc7b90f240b7655f8f4b368fcc5ef5ba89f83`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Keywords: ESG, Carbon Border Adjustment Mechanism (CBAM), Carbon Reduction, Sustainable Finance.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `8639f820d8804e165f6ac19fbaea78f19b8bafa6685aa0f3b8d3bc138cfdcea2`; field SHA-256: `8aac62eb370414412cf25b492fdfc7b90f240b7655f8f4b368fcc5ef5ba89f83`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.47260/jafb/1664>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://doi.org/10.47260/jafb/1664>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7221544927.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7221544927.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Persistent Agent Memory under the EU AI Act and NIS2: Misalignment, Emergent Behaviour and Regulatory Fit](<https://doi.org/10.1017/err.2026.10159>)

- **OpenAlex:** [https://openalex.org/W7221525899](<https://openalex.org/W7221525899>)
- **DOI:** [https://doi.org/10.1017/err.2026.10159](<https://doi.org/10.1017/err.2026.10159>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** European Journal of Risk Regulation; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Persistent Agent Memory under the EU AI Act and NIS2: Misalignment, Emergent Behaviour and Regulatory Fit

Matched phrase(s): NIS2. Quote SHA-256: `b521f0fd971d6c515959c753796d3b45fc7d6b1751833cb8e7cb83a0d1383dfd`; field SHA-256: `b521f0fd971d6c515959c753796d3b45fc7d6b1751833cb8e7cb83a0d1383dfd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article asks how far the EU Artificial Intelligence Act and Directive (EU) 2022/2555 (NIS2) already govern the risks that follow.

Matched phrase(s): Directive (EU) 2022/2555, NIS2. Quote SHA-256: `d49880c2836fcf6517e5d3fe3f3177c5d3642c2190a90bdabeece58e0585b56c`; field SHA-256: `1d02e1766cec215bfe76bf35e066f24831d8d7d8831275239fedba0818e06e87`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> For organisations within NIS2’s scope, Articles 20, 21 and 23 add entity-level governance, all-hazards cybersecurity, supply-chain controls and incident reporting.

Matched phrase(s): NIS2. Quote SHA-256: `a73455ed7f30cdc2d8133cf3a9a27c6ca326184e328c593f343889e9138a42f9`; field SHA-256: `1d02e1766cec215bfe76bf35e066f24831d8d7d8831275239fedba0818e06e87`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1017/err.2026.10159>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.cambridge.org/core/services/aop-cambridge-core/content/view/AFD8527285FDDBB0DF2AAD0190B41BAB/S1867299X26101597a.pdf/div-class-title-persistent-agent-memory-under-the-eu-ai-act-and-nis2-misalignment-emergent-behaviour-and-regulatory-fit-div.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/ea784793a5494d90ae2ade3d1b288553>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7221525899.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7221525899.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Climate stress, energy shocks and carbon-market connectedness in the European emissions trading system](<https://doi.org/10.1108/ijccsm-03-2026-0168>)

- **OpenAlex:** [https://openalex.org/W7221161443](<https://openalex.org/W7221161443>)
- **DOI:** [https://doi.org/10.1108/ijccsm-03-2026-0168](<https://doi.org/10.1108/ijccsm-03-2026-0168>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Journal of Climate Change Strategies and Management; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-12; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Climate stress, energy shocks and carbon-market connectedness in the European emissions trading system

Matched phrase(s): Emissions Trading System. Quote SHA-256: `871576e0d46ecd43923bad407205beb1ec6cf82ef740c583ae1f9807a4bdc6fc`; field SHA-256: `871576e0d46ecd43923bad407205beb1ec6cf82ef740c583ae1f9807a4bdc6fc`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Purpose This study aims to examine state-dependent connectedness in the climate-energy uncertainty-carbon system surrounding the European Union Emissions Trading System.

Matched phrase(s): Emissions Trading System. Quote SHA-256: `60646230d99a4ade08da7dcfc7843dd8faac43f783dd90d077de2806a945966a`; field SHA-256: `59c86ad8301086caeb492ee32c027d1b209026638381e3ee911920c1729a5c9d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1108/ijccsm-03-2026-0168>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.emerald.com/ijccsm/article-pdf/18/1/646/11899397/ijccsm-03-2026-0168en.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://researchportal.murdoch.edu.au/esploro/outputs/journalArticle/Climate-stress-energy-shocks-and-carbon-market/991005929604107891>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://researchportal.murdoch.edu.au/view/delivery/61MUN_INST/12203586490007891/13204818870007891>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/6976ae08116b48b58bdacb97847ce6f2>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7221161443.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7221161443.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [A Frozen 2005 to 2025 EU ETS Data Product with Rule Based Validation and Cryptographic Integrity Commitments](<https://doi.org/10.65069/jessd21202624>)

- **OpenAlex:** [https://openalex.org/W7221338027](<https://openalex.org/W7221338027>)
- **DOI:** [https://doi.org/10.65069/jessd21202624](<https://doi.org/10.65069/jessd21202624>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Expert Systems and Sustainable Development; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-10; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> A Frozen 2005 to 2025 EU ETS Data Product with Rule Based Validation and Cryptographic Integrity Commitments

Matched phrase(s): EU ETS. Quote SHA-256: `0166aa03e02579258ae1fdd01a0d8ab15831e35d9a9c301e20e809cacdc887a5`; field SHA-256: `0166aa03e02579258ae1fdd01a0d8ab15831e35d9a9c301e20e809cacdc887a5`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Compliance data from the European Union Emissions Trading System support enforcement, policy evaluation, and a growing body of research.

Matched phrase(s): Emissions Trading System. Quote SHA-256: `c7982313f646b168011e94169fcee19181334505bf6617e7a01832c9d0d601cd`; field SHA-256: `1794f8b705a5875956bc6d167a75cc5a405c213cdec8f30c04e65b2158cbe273`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The study contributes a measured and reproducible integrity layer for EU ETS data.

Matched phrase(s): EU ETS. Quote SHA-256: `ba05e5b5f937801954d359f6ea1737e108f28ab6011250e9013cefdc313efdfe`; field SHA-256: `1794f8b705a5875956bc6d167a75cc5a405c213cdec8f30c04e65b2158cbe273`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.65069/jessd21202624>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://essd-journal.org/index.php/essd/article/download/24/20>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7221338027.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7221338027.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [IGMOF NAS of Ukraine in the European research area: Contribution to the Geological Study of Ukraine’s Critical Mineral Raw Materials within the GSEU and BLOOM Projects of the Horizon Europe Programme](<https://doi.org/10.67972/uzfk8ut0>)

- **OpenAlex:** [https://openalex.org/W7241632812](<https://openalex.org/W7241632812>)
- **DOI:** [https://doi.org/10.67972/uzfk8ut0](<https://doi.org/10.67972/uzfk8ut0>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-09; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> IGMOF NAS of Ukraine in the European research area: Contribution to the Geological Study of Ukraine’s Critical Mineral Raw Materials within the GSEU and BLOOM Projects of the Horizon Europe Programme

Matched phrase(s): European Research Area. Quote SHA-256: `cc9ceb474b482236ec192c0fc7d9a219723ced3c10c530f15435da6dca5c318c`; field SHA-256: `cc9ceb474b482236ec192c0fc7d9a219723ced3c10c530f15435da6dca5c318c`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.67972/uzfk8ut0>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://doi.dkz.gov.ua/10.67972/uzfk8ut0/uzfk8ut0.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7241632812.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7241632812.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Estimation of the Impact of the Formal Implementation of the Carbon Border Adjustment Mechanism on the Implicit Carbon Costs of China's Exports and Identification of Trade Transfer Effects](<https://doi.org/10.54254/2754-1169/2026.37544>)

- **OpenAlex:** [https://openalex.org/W7220933968](<https://openalex.org/W7220933968>)
- **DOI:** [https://doi.org/10.54254/2754-1169/2026.37544](<https://doi.org/10.54254/2754-1169/2026.37544>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Advances in Economics, Management and Political Sciences; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-08; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Estimation of the Impact of the Formal Implementation of the Carbon Border Adjustment Mechanism on the Implicit Carbon Costs of China's Exports and Identification of Trade Transfer Effects

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `6d49c6e2fc8fc5b82b20105e5768012fe47271027bc78257821be01b55730da0`; field SHA-256: `6d49c6e2fc8fc5b82b20105e5768012fe47271027bc78257821be01b55730da0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> After the EU's Carbon Border Adjustment Mechanism (CBAM) entered the formal stage, the implicit emissions of products began to form the compliance costs at the import stage.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `dc9325fd6badd2d27cc4a640f5fe0b381d5deabb1e182d82be139d4dc646b992`; field SHA-256: `dbfceaeac6c78fa14d63f3fb534f6a35a99d32201cfba44e2e1be3338e133a03`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In the first year of the formal period, the required clearance ratio is only 2.5%, and the cost is less than 1.5% of the export value to Europe.

Matched phrase(s): Europe. Quote SHA-256: `249a76482d89ae4cd3c4c31921ed796a9440c3d8cef761215ee32e69409a8fe3`; field SHA-256: `dbfceaeac6c78fa14d63f3fb534f6a35a99d32201cfba44e2e1be3338e133a03`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.54254/2754-1169/2026.37544>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://aemps.ewapub.com/article/view/37544.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7220933968.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7220933968.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Tracing Rare-Earth Exposure Through N Tiers: Discharging Article 24 of the EU Critical Raw Materials Act Across a Conflict of Laws](<https://doi.org/10.66868/ptrg.tb.2026.crm-dependency.001>)

- **OpenAlex:** [https://openalex.org/W7220863648](<https://openalex.org/W7220863648>)
- **DOI:** [https://doi.org/10.66868/ptrg.tb.2026.crm-dependency.001](<https://doi.org/10.66868/ptrg.tb.2026.crm-dependency.001>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Tracing Rare-Earth Exposure Through N Tiers: Discharging Article 24 of the EU Critical Raw Materials Act Across a Conflict of Laws

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `a1b4a1c480d499fa0af743b01f86cd1fa99e7030adf3d3eb8554aa73d154f96e`; field SHA-256: `a1b4a1c480d499fa0af743b01f86cd1fa99e7030adf3d3eb8554aa73d154f96e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.66868/ptrg.tb.2026.crm-dependency.001>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Red Sea rerouting during the first EU ETS shipping year: Ship-level distance and operational-speed evidence](<https://doi.org/10.1016/j.tranpol.2026.104481>)

- **OpenAlex:** [https://openalex.org/W7220857889](<https://openalex.org/W7220857889>)
- **DOI:** [https://doi.org/10.1016/j.tranpol.2026.104481](<https://doi.org/10.1016/j.tranpol.2026.104481>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Transport Policy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Red Sea rerouting during the first EU ETS shipping year: Ship-level distance and operational-speed evidence

Matched phrase(s): EU ETS. Quote SHA-256: `28c79e195e95995e95cd49cdd42286b0ec5d9c3e1f2e4bac8076443b26b93745`; field SHA-256: `28c79e195e95995e95cd49cdd42286b0ec5d9c3e1f2e4bac8076443b26b93745`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.tranpol.2026.104481>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://avesis.yyu.edu.tr/publication/details/7a24fb03-52c1-4c97-b79f-12cbfe91b0bb/oai>); OpenAlex OA flag: no; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Cybersecurity governance in the western Balkans: NIS2 alignment, institutional capacity and critical infrastructure protection](<https://doi.org/10.1108/dprg-05-2026-0336>)

- **OpenAlex:** [https://openalex.org/W7220417202](<https://openalex.org/W7220417202>)
- **DOI:** [https://doi.org/10.1108/dprg-05-2026-0336](<https://doi.org/10.1108/dprg-05-2026-0336>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-06; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Cybersecurity governance in the western Balkans: NIS2 alignment, institutional capacity and critical infrastructure protection

Matched phrase(s): NIS2. Quote SHA-256: `54898dfd66667b30c6ae912f0c346745f66b922d56786c7ba390736a76ba4356`; field SHA-256: `54898dfd66667b30c6ae912f0c346745f66b922d56786c7ba390736a76ba4356`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Purpose This paper aims to examine cybersecurity governance in the Western Balkans through the combined lens of NIS2 alignment, institutional capacity and critical infrastructure protection.

Matched phrase(s): NIS2. Quote SHA-256: `199f9044f1ddb47ff64ffba30f9150175ec85b20ed986d7b3316857f0dcf7323`; field SHA-256: `8fea7dc05181821400ffe6edb53a0af80b410082e4e3db9ea6b35bd87faf0f47`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The empirical basis is a document corpus composed of cybersecurity laws, national strategies, CSIRT/CERT institutional sources, critical infrastructure documents, EU enlargement reports, NIS2-related material and regional policy evidence.

Matched phrase(s): NIS2. Quote SHA-256: `5e345111d53706e08229cb924f562ec5dc51f746d81d5065d1b62bfaa6bead59`; field SHA-256: `8fea7dc05181821400ffe6edb53a0af80b410082e4e3db9ea6b35bd87faf0f47`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Originality/value The paper develops a comparative regulatory framework for analysing NIS2-aligned cybersecurity governance capacity in the Western Balkans as a regional governance challenge.

Matched phrase(s): NIS2. Quote SHA-256: `e5191c0e664b234efce9c83a5c93c194254a1088d794ff199f41bb274f10480d`; field SHA-256: `8fea7dc05181821400ffe6edb53a0af80b410082e4e3db9ea6b35bd87faf0f47`.

**Access routes:**

- [Advertised landing page](<https://zenodo.org/records/23915047>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.1108/dprg-05-2026-0336>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [The Carbon Border Tax Countdown: Costing CBAM and Turning Internal Carbon Pricing into Competitive Advantage](<https://openalex.org/W7220885920>)

- **OpenAlex:** [https://openalex.org/W7220885920](<https://openalex.org/W7220885920>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** The Management Accountant Journal; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Carbon Border Tax Countdown: Costing CBAM and Turning Internal Carbon Pricing into Competitive Advantage

Matched phrase(s): CBAM. Quote SHA-256: `3f85c27da58eb091e570ad103a0c411cea71c7fdea75adf44ed1245d3d1b7e95`; field SHA-256: `3f85c27da58eb091e570ad103a0c411cea71c7fdea75adf44ed1245d3d1b7e95`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> On 1 January 2026 the EU Carbon Border Adjustment Mechanism (CBAM) crossed from a reporting exercise into a priced obligation, and Indian exporters of steel, aluminium, cement, fertiliser and hydrogen entered a world where carbon intensity, not price alone, decides market access.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `6da547900820469036fe35f9f99062f4a401197f9fa231b2608c6280a979913d`; field SHA-256: `3e1312b746bdab73f39d4b5bc29418e0ac847c88d8f32e5d92935739837adb58`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Using the first official certificate price (EUR 75.36/tCO2) and the legislated CBAM factor schedule, it shows that the 2026 cost is almost trivial — about EUR 4.71 per tonne of blast-furnace steel — but ramps to roughly EUR 188 per tonne when free allocation fully phases out in 2034.

Matched phrase(s): CBAM. Quote SHA-256: `8cf72cf505955dd26bd3e00e4662f8172a25e40ff0b511c7a1801be267d12039`; field SHA-256: `3e1312b746bdab73f39d4b5bc29418e0ac847c88d8f32e5d92935739837adb58`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper argues that an internal or 'shadow' carbon price, long treated as an ESG nicety, becomes a hard competitiveness instrument, links CBAM verification to the cost-audit assurance in which CMAs already specialize, and offers a practical four-step readiness framework.

Matched phrase(s): CBAM. Quote SHA-256: `7a3e6de5e86aabda2c789dcc0f2042260e6652dc06918d85f7d98d2c2036b48b`; field SHA-256: `3e1312b746bdab73f39d4b5bc29418e0ac847c88d8f32e5d92935739837adb58`.

**Access routes:**

- [Advertised landing page](<https://icmai-rnj.in/index.php/maj/article/download/174487/118142>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Replication package for: Front-loading without diversion: Trade responses to the start of the EU Carbon Border Adjustment Mechanism](<https://doi.org/10.5281/zenodo.23155881>)

- **OpenAlex:** [https://openalex.org/W7220431908](<https://openalex.org/W7220431908>)
- **DOI:** [https://doi.org/10.5281/zenodo.23155881](<https://doi.org/10.5281/zenodo.23155881>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Replication package for: Front-loading without diversion: Trade responses to the start of the EU Carbon Border Adjustment Mechanism

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `ff8feb981695f6fa0a10872ccb17e01469d1e8d7f1e3c346f2d548f8e5ef4b5e`; field SHA-256: `ff8feb981695f6fa0a10872ccb17e01469d1e8d7f1e3c346f2d548f8e5ef4b5e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Stata and Python code, derived data and result files to reproduce all tables and figures in "Front-loading without diversion: Trade responses to the start of the EU Carbon Border Adjustment Mechanism" (Fayez, Sana, Khan and Begum, submitted to Energy Policy, 2026).

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `758538be9254827c2672b810de2bae3129ce954c9d09aa6b18eb2555e2a7e2c8`; field SHA-256: `5a57a7365f3618b49a72f1a37592aa810d850af832e867c7b99a82cc130c49aa`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23155881>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23155882>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Attack-Potential Mismatch in Italy’s CVCN Scheme: a National Supply-Chain Risk Methodology under the EU NIS2 Framework](<https://www.utupub.fi/handle/11111/64535>)

- **OpenAlex:** [https://openalex.org/W7248247173](<https://openalex.org/W7248247173>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** UTUPub (University of Turku); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Attack-Potential Mismatch in Italy’s CVCN Scheme: a National Supply-Chain Risk Methodology under the EU NIS2 Framework

Matched phrase(s): NIS2. Quote SHA-256: `fd1c1afda84c67b181598efa00f4fea60b61bddc66cb506bca5176b8173773bf`; field SHA-256: `fd1c1afda84c67b181598efa00f4fea60b61bddc66cb506bca5176b8173773bf`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The thesis closes with implications for EU supply-chain policy, including mutual recognition of national evaluations under NIS2.

Matched phrase(s): NIS2. Quote SHA-256: `14ec17d9e8faf2cf78a53027f29c3e9b5d16dae52bf0b9f0cccfa79e739ea98f`; field SHA-256: `28ef2844ccfe5964c90882127d051fcb4c898cbea86f7e016eaad6355d6be664`.

**Access routes:**

- [Advertised landing page](<https://www.utupub.fi/handle/11111/64535>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.utupub.fi/bitstreams/4a82b320-f190-4b61-b34e-8fcdbd80ba7d/download>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7248247173.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7248247173.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [A center for Sustainable Agricultural Innovation and Research Careers in Central and Eastern Europe](<https://hdl.handle.net/20.500.12259/320510>)

- **OpenAlex:** [https://openalex.org/W7220818424](<https://openalex.org/W7220818424>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Vytautas Magnus University; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_careers (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> A center for Sustainable Agricultural Innovation and Research Careers in Central and Eastern Europe

Matched phrase(s): research careers. Quote SHA-256: `f6dcc5e66321c5ae5ef0e6468b5386cc46b9cff83af3b5a97b4bfb2177488512`; field SHA-256: `f6dcc5e66321c5ae5ef0e6468b5386cc46b9cff83af3b5a97b4bfb2177488512`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> AgriTalentEX adopts a systemic approach in 6 areas: -Through a pilot at the departmental level, the project will streamline HR and grant processes, integrating the principles of the European Charter & Code and training RMA specialists. -Reforming research assessment by introducing a CoARA-compliant framework that promotes qualitative peer review and the recognition of diverse results—including datasets, software, and societal impact. -Career development through training, mentoring, and mobility programmes that will strengthen early-stage research careers. -Entrepreneurship and innovation by strengthening technology transfer offices and training researchers in business modelling, intellectual property management and scientific communication, with the goal of creating at least one spin-off. -Creation of joint R&I agendas consistent with the Green Deal, Farm to Fork Strategy, and Horizon Europe missions. -Achieving digital maturity by testing AI tools and launching an Agriculture Digital Repository for FAIR and OS data.

Matched phrase(s): research careers. Quote SHA-256: `9763f6a5d3875884a7e8a4c7680f7e85d9da55654a37584ae8164c4127ea78ab`; field SHA-256: `128e0dadffa4aa578601843b95504718bbd91993069cde75ac0510ed5d789dde`.

**Access routes:**

- [Advertised landing page](<https://hdl.handle.net/20.500.12259/320510>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://hdl.handle.net/20.500.12259/322923>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Consistencies and inconsistencies in the implementation of the NIS2 directive by EU Member States](<https://doi.org/10.1016/j.clsr.2026.106412>)

- **OpenAlex:** [https://openalex.org/W7218819721](<https://openalex.org/W7218819721>)
- **DOI:** [https://doi.org/10.1016/j.clsr.2026.106412](<https://doi.org/10.1016/j.clsr.2026.106412>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Közszolgálati Tudásportál; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-03; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Consistencies and inconsistencies in the implementation of the NIS2 directive by EU Member States

Matched phrase(s): NIS2. Quote SHA-256: `1ad976047e818651b2136588ed1054897d1142c644d6eb3d6a03f9de43cdf403`; field SHA-256: `1ad976047e818651b2136588ed1054897d1142c644d6eb3d6a03f9de43cdf403`.

**Access routes:**

- [Advertised landing page](<https://tudasportal.uni-nke.hu/xmlui/bitstream/20.500.12944/114338/1/NIS2_EU_Transposition_Study.pdf>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://tudasportal.uni-nke.hu/xmlui/bitstream/20.500.12944/114338/1/NIS2_EU_Transposition_Study.pdf>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.1016/j.clsr.2026.106412>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [The Dual Impact of the EU’s CBAM on Non-EU Firms: Macro Abatement and Carbon Intensification Among Surviving Firms](<https://doi.org/10.1007/s10640-026-01118-w>)

- **OpenAlex:** [https://openalex.org/W7215112047](<https://openalex.org/W7215112047>)
- **DOI:** [https://doi.org/10.1007/s10640-026-01118-w](<https://doi.org/10.1007/s10640-026-01118-w>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Environmental and Resource Economics; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Dual Impact of the EU’s CBAM on Non-EU Firms: Macro Abatement and Carbon Intensification Among Surviving Firms

Matched phrase(s): CBAM. Quote SHA-256: `4878957c1ef80a3e9ab472c014ef05b91006756f19f3394dbce8a89c096a8b3b`; field SHA-256: `4878957c1ef80a3e9ab472c014ef05b91006756f19f3394dbce8a89c096a8b3b`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1007/s10640-026-01118-w>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [How has the extension of the European Union's emissions trading system changed the shipping sector?](<https://doi.org/10.48671/hss.2026.ac18072731>)

- **OpenAlex:** [https://openalex.org/W7224589053](<https://openalex.org/W7224589053>)
- **DOI:** [https://doi.org/10.48671/hss.2026.ac18072731](<https://doi.org/10.48671/hss.2026.ac18072731>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Kollektionen Digitale Sammlungen (SLUB Dresden); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> How has the extension of the European Union's emissions trading system changed the shipping sector?

Matched phrase(s): Emissions Trading System. Quote SHA-256: `51df57f58421d129d13187cd99b5002ca443859d5fc7ba980d71737bfc2d08e1`; field SHA-256: `51df57f58421d129d13187cd99b5002ca443859d5fc7ba980d71737bfc2d08e1`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.48671/hss.2026.ac18072731>); OpenAlex OA flag: yes; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [From Traceability to Carbon Accounting: A Bottom-Up ELT Architecture for Product-Level Emissions Tracking under CBAM](<https://doi.org/10.14207/ejsd.2026.v15n4p871>)

- **OpenAlex:** [https://openalex.org/W7220850327](<https://openalex.org/W7220850327>)
- **DOI:** [https://doi.org/10.14207/ejsd.2026.v15n4p871](<https://doi.org/10.14207/ejsd.2026.v15n4p871>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** European Journal of Sustainable Development; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> From Traceability to Carbon Accounting: A Bottom-Up ELT Architecture for Product-Level Emissions Tracking under CBAM

Matched phrase(s): CBAM. Quote SHA-256: `e092c2d2d971821e4d7341c4d69eb9d46942fc4b012c05ac935aa0b0a77fcbe3`; field SHA-256: `e092c2d2d971821e4d7341c4d69eb9d46942fc4b012c05ac935aa0b0a77fcbe3`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The EU’s Carbon Border Adjustment Mechanism (CBAM) has transformed carbon pricing from a theoretical policy debate into a hard financial liability.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `1075102824c4966abb109d768e0fd386b0bdc258a8550d8edd09dab53a361dc5`; field SHA-256: `f904804c70f77232454085373810098ff698d91c0488be62d0221bcc82120196`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Keywords: Bottom-up carbon accounting, ELT data architecture, Digital traceability, Sustainability Data Maturity Model (SDMM), Carbon Border Adjustment Mechanism (CBAM)

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `a0a45a5e7484bb9e08e2b163bfd9e3eb84e1976022c6feae93995ca0300d7100`; field SHA-256: `f904804c70f77232454085373810098ff698d91c0488be62d0221bcc82120196`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.14207/ejsd.2026.v15n4p871>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://ecsdev.org/ojs/index.php/ejsd/article/download/2147/2058>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7220850327.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7220850327.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [European Union’s Carbon Border Adjustment Mechanism: risks or opportunities for Brazil?](<https://doi.org/10.21203/rs.3.rs-11012035/v1>)

- **OpenAlex:** [https://openalex.org/W7215087473](<https://openalex.org/W7215087473>)
- **DOI:** [https://doi.org/10.21203/rs.3.rs-11012035/v1](<https://doi.org/10.21203/rs.3.rs-11012035/v1>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Research Square; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> European Union’s Carbon Border Adjustment Mechanism: risks or opportunities for Brazil?

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `853c8e7ede2f36807a8c1be4196b6b9b3c8ce9421b9d480dd65f2d4e89fa531b`; field SHA-256: `853c8e7ede2f36807a8c1be4196b6b9b3c8ce9421b9d480dd65f2d4e89fa531b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article analyzes the risks and opportunities for Brazil posed by the European Union’s Carbon Border Adjustment Mechanism (CBAM).

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `19699c9b03a05f0554f99b476f8570bede29f845343c1412338e234c65095244`; field SHA-256: `6b5063baffa89d3530ccd0baf67f9ca537650f9b56e1dff6126cef933e51857e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Brazilian exporting companies, without a strong system to measure, report, and verify (MRV) carbon emissions at the individual product and plant levels, face higher compliance costs due to reliance on CBAM default values.

Matched phrase(s): CBAM. Quote SHA-256: `120262950d585873f2f8a38052016f657ae7e700051c14a19cd8640d3f7b95a5`; field SHA-256: `6b5063baffa89d3530ccd0baf67f9ca537650f9b56e1dff6126cef933e51857e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Brazil should lead efforts in global climate governance forums to mitigate the risk of CBAM regulatory gaps, thereby strengthening the competitiveness of energy-intensive exports, particularly in the iron/steel and aluminium sectors, and making CBAM a fairer and more legitimate mechanism for Global South countries.

Matched phrase(s): CBAM. Quote SHA-256: `7d2300a1dba1cad4ed0d639ffce30a1576e0a9533c79fd3005b289ab525f629d`; field SHA-256: `6b5063baffa89d3530ccd0baf67f9ca537650f9b56e1dff6126cef933e51857e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.21203/rs.3.rs-11012035/v1>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.researchsquare.com/article/rs-11012035/latest.pdf>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7215087473.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7215087473.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Effects of the EU Carbon Border Adjustment Mechanism on Mozambique](<https://doi.org/10.48671/hss.2026.ac18100946>)

- **OpenAlex:** [https://openalex.org/W7225162433](<https://openalex.org/W7225162433>)
- **DOI:** [https://doi.org/10.48671/hss.2026.ac18100946](<https://doi.org/10.48671/hss.2026.ac18100946>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Kollektionen Digitale Sammlungen (SLUB Dresden); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-10-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Effects of the EU Carbon Border Adjustment Mechanism on Mozambique

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `919b09a3bd0e43aa9e0fcd8a45420acd592755da33193332afcbe2cdf92cbf72`; field SHA-256: `919b09a3bd0e43aa9e0fcd8a45420acd592755da33193332afcbe2cdf92cbf72`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.48671/hss.2026.ac18100946>); OpenAlex OA flag: yes; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Securing extractive futures: unpacking the EU’s Critical Raw Materials Act](<https://doi.org/10.1016/j.eist.2026.101200>)

- **OpenAlex:** [https://openalex.org/W7214940007](<https://openalex.org/W7214940007>)
- **DOI:** [https://doi.org/10.1016/j.eist.2026.101200](<https://doi.org/10.1016/j.eist.2026.101200>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Environmental Innovation and Societal Transitions; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Securing extractive futures: unpacking the EU’s Critical Raw Materials Act

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `ef89e3330f9a061c1292ad4eed258f9a3d77151cd0c9d6ef0124a920381d252d`; field SHA-256: `ef89e3330f9a061c1292ad4eed258f9a3d77151cd0c9d6ef0124a920381d252d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In 2024 the European Union’s (EU’s) Critical Raw Materials Act (CRMA) entered into force, seeking to ensure access to a secure and sustainable supply of critical raw materials (CRMs).

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `42616ee65b33f49db06fe64356a803c2d5b45da4c28416e7eb5b219faa45c360`; field SHA-256: `a7454e52a099e1c011ee177781b9fbe2f19a2c013ab9051c1beb1cfb7a579757`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.eist.2026.101200>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.sciencedirect.com/science/article/pii/S2210422426001012/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.2139/ssrn.5718961>); OpenAlex OA flag: yes; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://dspace.library.uu.nl/handle/1874/492829>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7214940007.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7214940007.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Presenting A Hybrid Mathematical Model for Multi-Criteria Assessment of Readiness to Comply with CBAM In Iranian Manufacturing Industries (Case Study: Factories in Northern Iran)](<https://ijhrsd.com/index.php/ijhrsd/article/view/26>)

- **OpenAlex:** [https://openalex.org/W7219966926](<https://openalex.org/W7219966926>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Journal of Human Research and Social Development; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Presenting A Hybrid Mathematical Model for Multi-Criteria Assessment of Readiness to Comply with CBAM In Iranian Manufacturing Industries (Case Study: Factories in Northern Iran)

Matched phrase(s): CBAM. Quote SHA-256: `bf3a2404c97cc9d95e32e26f594c3c46d99d351651c31bd8bfe2b5fddd6b9a55`; field SHA-256: `bf3a2404c97cc9d95e32e26f594c3c46d99d351651c31bd8bfe2b5fddd6b9a55`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union’s Carbon Border Adjustment Mechanism (CBAM) poses an unprecedented institutional and economic challenge to carbon-intensive export industries in developing nations.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `02f5ff6c54933479b7d472d9e05bdeb7e9598a96cdf05a1597262f0a5cc7a262`; field SHA-256: `9cd8c4b5d57ce9459a0b05915cefe8a071779833ae0aaeedc8906ef5a75670ec`.

**Access routes:**

- [Advertised landing page](<https://ijhrsd.com/index.php/ijhrsd/article/view/26>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://ijhrsd.com/index.php/ijhrsd/article/download/26/17>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7219966926.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7219966926.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Evaporating Projects and Dissipating Traces of the University of Belgrade Engagements Across the European Research Area](<https://doi.org/10.5281/zenodo.23064836>)

- **OpenAlex:** [https://openalex.org/W7214969586](<https://openalex.org/W7214969586>)
- **DOI:** [https://doi.org/10.5281/zenodo.23064836](<https://doi.org/10.5281/zenodo.23064836>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Evaporating Projects and Dissipating Traces of the University of Belgrade Engagements Across the European Research Area

Matched phrase(s): European Research Area. Quote SHA-256: `2088131cca7a59d792697ad531d154320b0f2abb090e51ed371a455754b8c754`; field SHA-256: `2088131cca7a59d792697ad531d154320b0f2abb090e51ed371a455754b8c754`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23064836>); OpenAlex OA flag: no; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23064837>); OpenAlex OA flag: no; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [European Union’s Strategic Posture in a Competitive World: Rethinking the Common Security and Defence Policy (CSDP) in the Age of Global Rivalry](<https://doi.org/10.69473/iasr.2026.29.3.245>)

- **OpenAlex:** [https://openalex.org/W7221521611](<https://openalex.org/W7221521611>)
- **DOI:** [https://doi.org/10.69473/iasr.2026.29.3.245](<https://doi.org/10.69473/iasr.2026.29.3.245>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Area Studies Review; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> European Union’s Strategic Posture in a Competitive World: Rethinking the Common Security and Defence Policy (CSDP) in the Age of Global Rivalry

Matched phrase(s): Common Security and Defence Policy. Quote SHA-256: `2c4e92dd242c40baa3c3bc4457dc35d5d3974fceaa7b28a7d07bf3a4e2b84f26`; field SHA-256: `2c4e92dd242c40baa3c3bc4457dc35d5d3974fceaa7b28a7d07bf3a4e2b84f26`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper critically examines the EU’s Common Security and Defence Policy (CSDP), assessing its ability to support Europe’s ambition for strategic autonomy.

Matched phrase(s): Common Security and Defence Policy. Quote SHA-256: `3e41d69a4699ec8e959b56d122a496b0b4f435feb3048a8bef45e675ad547949`; field SHA-256: `c41c3b5701227921c4fbb1d01558abf7ae40bbf6947ab8fa0a9e70c512b36e57`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Analysing key elements like PESCO, EDIRPA, the European Peace Facility, the Macro-financial Assistance Instrument, the European Defence Fund, and the Act in Support of Ammunition Production, the paper highlights both strengths and significant shortcomings in achieving a coherent and autonomous defence posture.

Matched phrase(s): European Defence Fund, European Peace Facility. Quote SHA-256: `6509b31299748674f380fe0de4424c120649d7adb435394285c191e4208e6bf1`; field SHA-256: `c41c3b5701227921c4fbb1d01558abf7ae40bbf6947ab8fa0a9e70c512b36e57`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.69473/iasr.2026.29.3.245>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://www.croris.hr/crosbi/publikacija/resolve/croris/969443>); OpenAlex OA flag: no; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [DraCorOS: Connecting the DraCor Ecosystem to the European Open Science Cloud](<https://doi.org/10.5281/zenodo.23157579>)

- **OpenAlex:** [https://openalex.org/W7220471678](<https://openalex.org/W7220471678>)
- **DOI:** [https://doi.org/10.5281/zenodo.23157579](<https://doi.org/10.5281/zenodo.23157579>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> DraCorOS: Connecting the DraCor Ecosystem to the European Open Science Cloud

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `c79e8f04d4d362f6e69807b64837c1223a76c5e1aeace572f390154940218226`; field SHA-256: `c79e8f04d4d362f6e69807b64837c1223a76c5e1aeace572f390154940218226`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The authors acknowledge the OSCARS project, which has received funding from the European Commission's Horizon Europe Research and Innovation programme under grant agreement No.

Matched phrase(s): European Commission. Quote SHA-256: `3d1fcb34c014da7f325832165ad02406302e98182ad16326073e209ead3e12d9`; field SHA-256: `5f473d2cfb8ab7827f4b0ceae4febb88de8dd14606a7f47075b3a714c247e600`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23157579>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23157580>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [COMPARATIVE TRANSPORT CAPABILITY OF T-72 AND LEOPARD 2 MAIN BATTLE TANKS IN CENTRAL EUROPE: IMPLICATIONS FOR MILITARY MOBILITY](<https://doi.org/10.20858/sjsutst.2026.132.8>)

- **OpenAlex:** [https://openalex.org/W7219670659](<https://openalex.org/W7219670659>)
- **DOI:** [https://doi.org/10.20858/sjsutst.2026.132.8](<https://doi.org/10.20858/sjsutst.2026.132.8>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Scientific Journal of Silesian University of Technology Series Transport; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> COMPARATIVE TRANSPORT CAPABILITY OF T-72 AND LEOPARD 2 MAIN BATTLE TANKS IN CENTRAL EUROPE: IMPLICATIONS FOR MILITARY MOBILITY

Matched phrase(s): military mobility. Quote SHA-256: `6b66721cec2d455677131778b3933ec15a793e810be36c83b283efb3821510ac`; field SHA-256: `6b66721cec2d455677131778b3933ec15a793e810be36c83b283efb3821510ac`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Military mobility is a strategic sustainment and movement-control problem rather than a purely technical transport issue.

Matched phrase(s): military mobility. Quote SHA-256: `4cecf656eed2f25721ed9c1797c4808c42bc47d01a961dd09808d50098a6227e`; field SHA-256: `167a0b514603785272ab1f28a39fc53a6a120e4c449a675d9d0af03da9e3512e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.20858/sjsutst.2026.132.8>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://doi.org/10.20858/sjsutst.2026.132.8>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://sjsutst.polsl.pl/archives/2026/vol132/145_SJSUTST132_2026_IlkstromKravcov_Kotisa_Vlkovsky_Heinzova_Backhaus.pdf>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7219670659.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7219670659.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Advancing the Implementation of the EU Carbon Border Adjustment Mechanism: Lessons from Romania](<https://doi.org/10.1787/3ff6655c-en>)

- **OpenAlex:** [https://openalex.org/W7214308325](<https://openalex.org/W7214308325>)
- **DOI:** [https://doi.org/10.1787/3ff6655c-en](<https://doi.org/10.1787/3ff6655c-en>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** OECD eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Advancing the Implementation of the EU Carbon Border Adjustment Mechanism: Lessons from Romania

Matched phrase(s): Carbon Border Adjustment Mechanism. Quote SHA-256: `54d615bc54c0002e5c42f30dbffda0008aabc66e0c8fb75eb70f6b13d53fcf69`; field SHA-256: `54d615bc54c0002e5c42f30dbffda0008aabc66e0c8fb75eb70f6b13d53fcf69`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This report provides practical guidance and recommendations to advance the implementation of the European Union’s (EU) Carbon Border Adjustment Mechanism (CBAM) in Romania and other EU Member States.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `10b32812db83ad849919e7ca95f3b5f4513a5614780a05609960fa0a0ff12176`; field SHA-256: `8f29a18aeeced44d26c14901d3533106df7b366a0aacff77475879f2fc44bda8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It is intended to support National Competent Authorities, Customs Authorities, and other relevant government agencies and stakeholders in understanding the key features of the CBAM, and in planning effective implementation, operational arrangements, and governance.

Matched phrase(s): CBAM. Quote SHA-256: `deded1c6ce8637a4acd451271ff04eaf78b5786aeb85b43653569ce133f298f5`; field SHA-256: `8f29a18aeeced44d26c14901d3533106df7b366a0aacff77475879f2fc44bda8`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1787/3ff6655c-en>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/09/advancing-the-implementation-of-the-eu-carbon-border-adjustment-mechanism_ad392513/3ff6655c-en.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7214308325.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7214308325.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [A Study on the Impacts of EU Emissions Trading System (ETS) and MRV Integration on Maritime Transport in Global Carbon Management](<https://openalex.org/W7239451742>)

- **OpenAlex:** [https://openalex.org/W7239451742](<https://openalex.org/W7239451742>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Galatasaray University - AVESIS; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-29; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> A Study on the Impacts of EU Emissions Trading System (ETS) and MRV Integration on Maritime Transport in Global Carbon Management

Matched phrase(s): Emissions Trading System. Quote SHA-256: `6211c047fa1425c1c61162807f8dfb468e1ef5089099880c1c3b753c867f4df0`; field SHA-256: `6211c047fa1425c1c61162807f8dfb468e1ef5089099880c1c3b753c867f4df0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The inclusion of maritime transport in the European Union Emissions Trading System (EU ETS) has increased the scope of application and the importance of year-end assessments by 2025.

Matched phrase(s): EU ETS, Emissions Trading System. Quote SHA-256: `cd1162bc94f6033bece39874f523b8ca2db207066193ffe97e1b7da657f1cd03`; field SHA-256: `aaba7ba17c67e4bac673fe0f5ab9781e23693e986b950eb1c7a0ed3dd4acc9a6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> For Turkey, this process is vital in aligning the National Emissions Trading System (ETS) with the EU.

Matched phrase(s): Emissions Trading System. Quote SHA-256: `293638b7fbc28b04123773e8428e288174616544214d49c9bf13ac74024b88c1`; field SHA-256: `aaba7ba17c67e4bac673fe0f5ab9781e23693e986b950eb1c7a0ed3dd4acc9a6`.

**Access routes:**

- [Advertised landing page](<https://avesis.gsu.edu.tr/publication/details/2f515346-6655-4e78-a42f-bbf378e6cb63/oai>); OpenAlex OA flag: no; license: license not recorded; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [CARBON TAXING IN SEAS: CBAM'S OVERLAP WITH MARITIME CARBON PRICING AND THE RESHAPING OF GLOBAL ECONOMIC GOVERNANCE](<https://doi.org/10.5281/zenodo.22959163>)

- **OpenAlex:** [https://openalex.org/W7214332859](<https://openalex.org/W7214332859>)
- **DOI:** [https://doi.org/10.5281/zenodo.22959163](<https://doi.org/10.5281/zenodo.22959163>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-25; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> CARBON TAXING IN SEAS: CBAM'S OVERLAP WITH MARITIME CARBON PRICING AND THE RESHAPING OF GLOBAL ECONOMIC GOVERNANCE

Matched phrase(s): CBAM. Quote SHA-256: `cb18046669bee9543c5c67e7f4291c2df36fe4458c3119678812150658ea82c8`; field SHA-256: `cb18046669bee9543c5c67e7f4291c2df36fe4458c3119678812150658ea82c8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union's Carbon Border Adjustment Mechanism (‘CBAM’) has entered its definitive phase and, in doing so, signals a broader shift in global economic governance: the extension of domestic climate policy through trade instruments applied at the border.

Matched phrase(s): CBAM, Carbon Border Adjustment Mechanism. Quote SHA-256: `b0b03f0cfd0ad0751997a82b34aabe782a1ffc3d39030fa8c0b6142d51a168d1`; field SHA-256: `96491b98d048bb07aa953f7ee271c0b4f56ba4639443002fc53566d2f1f23352`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Framed as an anti-carbon-leakage measure directed at steel, cement, aluminium, fertilisers, hydrogen and electricity, CBAM's normative reach nonetheless extends into maritime supply chains, where it interacts with the EU's own extension of the Emissions Trading System to shipping and with the International Maritime Organization's stalled Net-Zero Framework.

Matched phrase(s): CBAM, Emissions Trading System. Quote SHA-256: `653def1c23be84c5fa1639c43a0c34843ef7cdd0f622b954092e0a38e04ccda9`; field SHA-256: `96491b98d048bb07aa953f7ee271c0b4f56ba4639443002fc53566d2f1f23352`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines that interaction through three intersections: first, the overlap between CBAM's treatment of embedded emissions and the parallel maritime EU ETS; second, the jurisdictional and temporal friction created by the postponement of IMO adoption to October 2026; and third, the cascading structural impact on ship-owners, charterers, freight forwarders and shipbuilders.

Matched phrase(s): CBAM, EU ETS. Quote SHA-256: `104abec000143d7b4e91585489549783565f5b3209ce1081fc20760b1dbbe220`; field SHA-256: `96491b98d048bb07aa953f7ee271c0b4f56ba4639443002fc53566d2f1f23352`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Using doctrinal and comparative legal analysis of the CBAM Regulation as amended, the ETS Directive, FuelEU Maritime and IMO instruments, the article argues that CBAM's long-term legitimacy in the maritime context depends on its evolution from a unilateral trade measure into a catalyst for interoperable carbon pricing that credits equivalent measures taken elsewhere.

Matched phrase(s): CBAM. Quote SHA-256: `9a6333809e65a12f4438ed3e2f51a52d67e8b8c720476c564799cff8ec602dd2`; field SHA-256: `96491b98d048bb07aa953f7ee271c0b4f56ba4639443002fc53566d2f1f23352`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.22959163>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/22959164/files/ishantv2i3.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.22959164>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7214332859.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7214332859.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Adaptation of notarial jurisdiction to the conditions of digitalization: cybersecurity challenges in the context of the Directive EU 2022/2555 (NIS2)](<https://doi.org/10.24144/2788-6018.2026.04.32>)

- **OpenAlex:** [https://openalex.org/W7214361867](<https://openalex.org/W7214361867>)
- **DOI:** [https://doi.org/10.24144/2788-6018.2026.04.32](<https://doi.org/10.24144/2788-6018.2026.04.32>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Analytical and Comparative Jurisprudence; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-25; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Adaptation of notarial jurisdiction to the conditions of digitalization: cybersecurity challenges in the context of the Directive EU 2022/2555 (NIS2)

Matched phrase(s): NIS2. Quote SHA-256: `a2e972eb2d31b07935a1ceac13e0528e93c7017224d74f520e1b6416e834f589`; field SHA-256: `a2e972eb2d31b07935a1ceac13e0528e93c7017224d74f520e1b6416e834f589`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The objective of the study was to outline optimal legal and organizational pathways for adapting non-contentious notarial activity to the digital environment, specifically determining the possibility, feasibility, and limits of projecting European cybersecurity standards of the EU Directive 2022/2555 (NIS2) onto the domestic system of preventive justice to ensure continuity, authenticity, and a high level of cyber resilience in notarial processes.

Matched phrase(s): NIS2. Quote SHA-256: `73c02424d85a00771eecc77c242495a0442cfa26b94fa845659762e4bd5f1c13`; field SHA-256: `90560123df5b4211e9224bb3c009a96fd62c5ab86206dd3f56a37da79567a743`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The article analyzes the European security framework in detail, in particular Directive (EU) 2022/2555 on measures for a high common level of cybersecurity across the Union (NIS2).

Matched phrase(s): Directive (EU) 2022/2555, NIS2. Quote SHA-256: `a8338f985ffaac9aff30e26e4f9873a2a5dac9c1278bdcd8bedac8504409b822`; field SHA-256: `90560123df5b4211e9224bb3c009a96fd62c5ab86206dd3f56a37da79567a743`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It is established that although traditional notary practice is not directly included in the list of NIS2 essential sectors, the deep integration of notaries into state registers and service supply chains (supply chain security) makes the implementation of its standards expedient and necessary at the national level.

Matched phrase(s): NIS2. Quote SHA-256: `a54a309b1c616d71008fb405d85dc2fa7c30a3bec328356a781b75ef3b36baa0`; field SHA-256: `90560123df5b4211e9224bb3c009a96fd62c5ab86206dd3f56a37da79567a743`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Through the lens of the NIS2 Directive requirements and Resolution of the Cabinet of Ministers of Ukraine dated December 29, 2023, № 1406 «Certain Issues of the Functioning of the Unified State Electronic System of E-Notary», three key security priorities are highlighted: 1) state centralization of architecture and consolidation of risks to ensure data integrity; 2) ensuring the system’s continuous operation in 24/7/365 mode as a component of DDoS resilience and a guarantee of proper public administration; 3) strict user identification (MFA), document verification measures (QR marking), and minimization of the attack surface.

Matched phrase(s): NIS2. Quote SHA-256: `28c45fd36d9b080562f68bc257ed3f76aebd7076a447248225348eb5c6b0c05e`; field SHA-256: `90560123df5b4211e9224bb3c009a96fd62c5ab86206dd3f56a37da79567a743`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.24144/2788-6018.2026.04.32>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journal-app.uzhnu.edu.ua/article/download/371944/355593>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://journal-app.uzhnu.edu.ua/article/view/371944>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/e368776230a2421d9ef65994de7b277b>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7214361867.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7214361867.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Multi-Scale Forecasting of Carbon Prices Using a Hybrid Deep Learning Model: Cross-Phase Validation on EU ETS](<https://doi.org/10.1007/s10614-026-11426-4>)

- **OpenAlex:** [https://openalex.org/W7214061311](<https://openalex.org/W7214061311>)
- **DOI:** [https://doi.org/10.1007/s10614-026-11426-4](<https://doi.org/10.1007/s10614-026-11426-4>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Computational Economics; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** energy_climate (Energy and climate).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Multi-Scale Forecasting of Carbon Prices Using a Hybrid Deep Learning Model: Cross-Phase Validation on EU ETS

Matched phrase(s): EU ETS. Quote SHA-256: `bafac6b8fe6a81022e0236816a3a9777f2d0e1e41ccd225d147274cfd7f4af6e`; field SHA-256: `bafac6b8fe6a81022e0236816a3a9777f2d0e1e41ccd225d147274cfd7f4af6e`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1007/s10614-026-11426-4>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Uniting the Data Realms: A Federal Open Science Approach with FedOSC](<https://doi.org/10.5281/zenodo.23013236>)

- **OpenAlex:** [https://openalex.org/W7214753430](<https://openalex.org/W7214753430>)
- **DOI:** [https://doi.org/10.5281/zenodo.23013236](<https://doi.org/10.5281/zenodo.23013236>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-21; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Uniting the Data Realms: A Federal Open Science Approach with FedOSC

Matched phrase(s): open science. Quote SHA-256: `e40d44979ec2146bc283eb27ff791cc9f922b073d8d9836ec153ab7f937038de`; field SHA-256: `e40d44979ec2146bc283eb27ff791cc9f922b073d8d9836ec153ab7f937038de`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This poster presents the Belgian Federal Open Science Cloud (FedOSC, 2024 ‐ 2026) project, focused on strengthening Open Science and Research Data Management (RDM) practices across Belgium’s ten Federal Scientific Institutions (FSIs).

Matched phrase(s): open science. Quote SHA-256: `d273c4856cf81f17b84ab3b14acf8d460ba9f5b10dd5267ec884c7733159f8ca`; field SHA-256: `7cd1f3b401ca54b4a876ba1665acd502903265bbca8e87e8633ee9bbf5cace45`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Activities include surveys, stakeholder interviews, training and ongoing exchange to map current practices and challenges, as well as efforts to align with FAIR principles and the European Open Science Cloud (EOSC).

Matched phrase(s): European Open Science Cloud, FAIR principles, open science. Quote SHA-256: `752c3d09b6130aad3a28456b6d35e0956fa5601915c944232d57c38a8dda4689`; field SHA-256: `7cd1f3b401ca54b4a876ba1665acd502903265bbca8e87e8633ee9bbf5cace45`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> These initiatives all aim at facilitating exchange between institutions by creating an interoperable framework and providing practical entry points into RDM and Open Science.

Matched phrase(s): open science. Quote SHA-256: `2f96558f235c01e7e9c624ed03c1b7256d196dc6046e7b46354477b2b2375727`; field SHA-256: `7cd1f3b401ca54b4a876ba1665acd502903265bbca8e87e8633ee9bbf5cace45`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Together, FedOSC activities support coordination across institutions, strengthen RDM practices, and contribute to a more coherent Open Science landscape within the Belgian federal context.

Matched phrase(s): open science. Quote SHA-256: `88fb70ce42c5456bbde5652b5e1947e2d33be32d6878612df60cd8c2ba987620`; field SHA-256: `7cd1f3b401ca54b4a876ba1665acd502903265bbca8e87e8633ee9bbf5cace45`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.23013236>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.23013237>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Europe's Semiconductor Strategy: The European Chips Act, Strategic Autonomy and Supply-Chain Resilience](<https://doi.org/10.5281/zenodo.22798514>)

- **OpenAlex:** [https://openalex.org/W7213398626](<https://openalex.org/W7213398626>)
- **DOI:** [https://doi.org/10.5281/zenodo.22798514](<https://doi.org/10.5281/zenodo.22798514>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-16; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Europe's Semiconductor Strategy: The European Chips Act, Strategic Autonomy and Supply-Chain Resilience

Matched phrase(s): European Chips Act. Quote SHA-256: `57a75dfa1199dd0a2bcb8609b11068e9f205b1dbb216fa4383f47abbb545f691`; field SHA-256: `57a75dfa1199dd0a2bcb8609b11068e9f205b1dbb216fa4383f47abbb545f691`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This working paper examines the European Chips Act (Regulation (EU) 2023/1781) as the European Union’s policy response to semiconductor supply-chain vulnerability and strategic dependence.

Matched phrase(s): European Chips Act. Quote SHA-256: `f0d997f7cda7de9b01bcf399502a1fe60d131c4d8daa936b9004d0c7985467a6`; field SHA-256: `34461453184a377caec9665502250b372aa1736a7b95f5235a9dc89fd09b995b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It analyses Europe’s semiconductor dependence, the emergence of semiconductors as a strategic EU policy priority, and the structure and purpose of the three pillars of the European Chips Act.

Matched phrase(s): European Chips Act. Quote SHA-256: `973dca848fed2186c857628f530f5e6a4a640f5cf77481fe4f0f7583d158ec6f`; field SHA-256: `34461453184a377caec9665502250b372aa1736a7b95f5235a9dc89fd09b995b`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.22798514>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/22798515/files/Europe%20Semiconductor%20Strategy%20Paper%20_Hussein%20Mohamed%20_MTPP.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.22798515>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7213398626.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7213398626.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Europe's Semiconductor Strategy: The European Chips Act, Strategic Autonomy and Supply-Chain Resilience](<https://doi.org/10.5281/zenodo.22794849>)

- **OpenAlex:** [https://openalex.org/W7213438238](<https://openalex.org/W7213438238>)
- **DOI:** [https://doi.org/10.5281/zenodo.22794849](<https://doi.org/10.5281/zenodo.22794849>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-16; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Europe's Semiconductor Strategy: The European Chips Act, Strategic Autonomy and Supply-Chain Resilience

Matched phrase(s): European Chips Act. Quote SHA-256: `57a75dfa1199dd0a2bcb8609b11068e9f205b1dbb216fa4383f47abbb545f691`; field SHA-256: `57a75dfa1199dd0a2bcb8609b11068e9f205b1dbb216fa4383f47abbb545f691`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper examines the European Chips Act (Regulation (EU) 2023/1781) as the European Union’s policy response to semiconductor supply-chain vulnerability and strategic dependence.

Matched phrase(s): European Chips Act. Quote SHA-256: `534d27abfec13c02bb66a786133523eea2ce034aa3354e94d41e08cbfa6f0e6f`; field SHA-256: `fa5a6d206fd2bae8c12509ef252a0f609f5f22b04bb4de086aa125f40523d000`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It analyses the policy problem underlying Europe’s semiconductor dependence, the emergence of semiconductors as a strategic EU priority, and the three pillars of the European Chips Act.

Matched phrase(s): European Chips Act. Quote SHA-256: `3045acec39830e8d5dd4c874295df811b2288fdd1c2daed7ab4c59887a33d033`; field SHA-256: `fa5a6d206fd2bae8c12509ef252a0f609f5f22b04bb4de086aa125f40523d000`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.22794849>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/22794850/files/Europe%20Semiconductor%20Strategy%20Paper%20_Hussein%20Mohamed%20_MTPP.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.22794850>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7213438238.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7213438238.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Business Impact Governance: NIS2 Alignment – Public Overview (v1.0)](<https://doi.org/10.5281/zenodo.22786002>)

- **OpenAlex:** [https://openalex.org/W7213397115](<https://openalex.org/W7213397115>)
- **DOI:** [https://doi.org/10.5281/zenodo.22786002](<https://doi.org/10.5281/zenodo.22786002>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-16; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Business Impact Governance: NIS2 Alignment – Public Overview (v1.0)

Matched phrase(s): NIS2. Quote SHA-256: `68aac6499f5eb56fc5d9e30cec200befa1170db9880eae49ba85514ec7eca165`; field SHA-256: `68aac6499f5eb56fc5d9e30cec200befa1170db9880eae49ba85514ec7eca165`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A compact technical addendum and open-access public overview outlining the conceptual alignment between Directive (EU) 2022/2555 (NIS2) requirements and the Business Impact Governance (BIG) framework.

Matched phrase(s): Directive (EU) 2022/2555, NIS2. Quote SHA-256: `38509b1dc04f4b7d2660f324bb8855e3aad04d8c5971b73e87e40e602c4262ae`; field SHA-256: `4012c55aed81f71d37536be678d9e54a0fae5e5d16d6d78aa3ce23d6925ace63`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This document addresses the operational governance gap between technical monitoring data and accountable executive oversight under NIS2.

Matched phrase(s): NIS2. Quote SHA-256: `1750ca9da030c9ff4819c1a41b49f7b6a9faef71d16926a62077e07be66283e9`; field SHA-256: `4012c55aed81f71d37536be678d9e54a0fae5e5d16d6d78aa3ce23d6925ace63`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Strictly Prohibited Commercial Use (Without Separate License): Under the NonCommercial (NC) restriction, no third party may use, adapt, or distribute this framework, its specifications (including BIGF-DCS, BIII, CDR schemas, and AIAgentDecisionGate), or its operational templates (including the Minimum Viable Pilot Model and DORA/NIS2 Alignment models) for commercial advantage or monetary compensation.

Matched phrase(s): NIS2. Quote SHA-256: `ac398a51133057146bcf7f142e8f4ff4e19cc59a00b63e9bdcf2b197d3445502`; field SHA-256: `4012c55aed81f71d37536be678d9e54a0fae5e5d16d6d78aa3ce23d6925ace63`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This prohibition explicitly includes, without limitation:- Paid management, IT, cybersecurity, or regulatory (DORA/NIS2/ISO) consulting and advisory engagements;- Commercial audit readiness packages, client deliverables, or paid implementation services;- Commercial training courses, workshops, or certification programs;- Embedding or integrating the framework's schemas, state-machine logic, or canonicalization rules into commercial SaaS, GRC, ITSM, or AI governance software products.

Matched phrase(s): NIS2. Quote SHA-256: `0fcdaccc0de98cd81d6137560fb6ff41eac926ecd67b9e45423cdbb94105c9a5`; field SHA-256: `4012c55aed81f71d37536be678d9e54a0fae5e5d16d6d78aa3ce23d6925ace63`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.22786002>); OpenAlex OA flag: yes; license: cc-by-nc; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/22786003/files/Business_Impact_Governance_NIS2_Alignment_Public_Overview_v1.0.pdf>); OpenAlex OA flag: yes; license: cc-by-nc; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.22786003>); OpenAlex OA flag: yes; license: cc-by-nc; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7213397115.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7213397115.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Science Diplomacy for a More Resonant European Research Area Connecting Ideas Blog Post](<https://doi.org/10.13140/rg.2.2.25141.64481>)

- **OpenAlex:** [https://openalex.org/W7212442923](<https://openalex.org/W7212442923>)
- **DOI:** [https://doi.org/10.13140/rg.2.2.25141.64481](<https://doi.org/10.13140/rg.2.2.25141.64481>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-13; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Science Diplomacy for a More Resonant European Research Area Connecting Ideas Blog Post

Matched phrase(s): European Research Area. Quote SHA-256: `8cc2c9c6fc821313abe6be9fd6649241fe2333e0253359e9ff78adc6c99347bf`; field SHA-256: `8cc2c9c6fc821313abe6be9fd6649241fe2333e0253359e9ff78adc6c99347bf`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.13140/rg.2.2.25141.64481>); OpenAlex OA flag: no; license: license not recorded; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [CoARA Boost CF1 - OSCAR - The OSCAR CoARA Boost Teaming Project: Fostering Research Careers and Policies via Open Science Practices](<https://doi.org/10.5281/zenodo.22702743>)

- **OpenAlex:** [https://openalex.org/W7212261672](<https://openalex.org/W7212261672>)
- **DOI:** [https://doi.org/10.5281/zenodo.22702743](<https://doi.org/10.5281/zenodo.22702743>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-11; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_careers (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> CoARA Boost CF1 - OSCAR - The OSCAR CoARA Boost Teaming Project: Fostering Research Careers and Policies via Open Science Practices

Matched phrase(s): research careers. Quote SHA-256: `2997ade2e17bba30da01e43c46b46c492c97ac38ea127b016db3bb581a932c1a`; field SHA-256: `2997ade2e17bba30da01e43c46b46c492c97ac38ea127b016db3bb581a932c1a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Coordinator: University of Rijeka, Croatia (UNIRI).

Matched phrase(s): Croatia. Quote SHA-256: `d0de47c6842371e34e7d5e0c11b35f4f8eedb5bf008bfeabeab76fbe07d8d953`; field SHA-256: `43cfc2144b35d9221b905a09b989b17511f2110d059925b7db51bfd6b8e0d0cc`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.22702743>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.22702744>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [The EU’s evolving role in international peace and security: insights from the European peace facility](<https://doi.org/10.1080/09662839.2026.2720471>)

- **OpenAlex:** [https://openalex.org/W7212112948](<https://openalex.org/W7212112948>)
- **DOI:** [https://doi.org/10.1080/09662839.2026.2720471](<https://doi.org/10.1080/09662839.2026.2720471>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** European Security; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-10; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The EU’s evolving role in international peace and security: insights from the European peace facility

Matched phrase(s): European Peace Facility. Quote SHA-256: `e4bad1ddbc479dffb8fec12a5af047af384992595624e1e19a894229ba75076d`; field SHA-256: `e4bad1ddbc479dffb8fec12a5af047af384992595624e1e19a894229ba75076d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> To assess how the EU is recalibrating its international engagement, we explore the European Peace Facility (EPF) after Russia's full-scale invasion of Ukraine.

Matched phrase(s): European Peace Facility. Quote SHA-256: `eeecac9cc2e24167e50559b8c8dfdb8d3c227e46eb375ecdf852fb7d2ee9bd2c`; field SHA-256: `0d74b733a06ad55312c683a916c43809ba9f16e8198106e60430780506c2a8a8`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1080/09662839.2026.2720471>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.tandfonline.com/doi/pdf/10.1080/09662839.2026.2720471?needAccess=true>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://cris.maastrichtuniversity.nl/en/publications/fd80ab76-e36e-4d32-8bfb-7218a03e1625>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://hdl.handle.net/11250/5567510>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7212112948.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7212112948.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Research Infrastructures and the Open Science Roadmap: European and Italian Strategies and Policies](<https://doi.org/10.1007/978-3-032-29575-0_2>)

- **OpenAlex:** [https://openalex.org/W7211997574](<https://openalex.org/W7211997574>)
- **DOI:** [https://doi.org/10.1007/978-3-032-29575-0_2](<https://doi.org/10.1007/978-3-032-29575-0_2>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Springer eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-10; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Research Infrastructures and the Open Science Roadmap: European and Italian Strategies and Policies

Matched phrase(s): open science. Quote SHA-256: `1d84aafc7254337984eb27ce65ecaea552e87bc05b3de8aadc211adac5c89185`; field SHA-256: `1d84aafc7254337984eb27ce65ecaea552e87bc05b3de8aadc211adac5c89185`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It focuses on global and European actors—such as the European Open Science Cloud (EOSC)—and analyses their role in advancing Open Science initiatives.

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `bfce080d714dcc57aa0519fcd7f147c4238e975d3f32f9b92d28a5ce4c4a927c`; field SHA-256: `fbd63ec6d782e335df1856df8bb740f4e912d30cbc67ebc63d373e8a390e32d6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This strategy, implemented through the involvement of leading Italian universities and research institutions, aims to effectively and efficiently support the country’s scientific advancement and socio-economic development by translating European and national principles and strategies for Open Science and Open Innovation into practice.

Matched phrase(s): open science. Quote SHA-256: `177242d36cf730436f32e738e3463b3464ee7863629d81ae9769052ac809c2e1`; field SHA-256: `fbd63ec6d782e335df1856df8bb740f4e912d30cbc67ebc63d373e8a390e32d6`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This chapter examines the policy frameworks that shape Research Infrastructures (RIs) in Europe and Italy.

Matched phrase(s): Europe. Quote SHA-256: `57882bba1ad111ff97bb485d9faf4863a464033709b41a56483108cebd319282`; field SHA-256: `fbd63ec6d782e335df1856df8bb740f4e912d30cbc67ebc63d373e8a390e32d6`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1007/978-3-032-29575-0_2>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://link.springer.com/content/pdf/10.1007/978-3-032-29575-0_2.pdf>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://zenodo.org/records/22888812>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7211997574.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7211997574.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The European Peace Facility and African agency: how the EU's changing foreign policy doctrine affects African security](<https://doi.org/10.1093/ia/iiag119>)

- **OpenAlex:** [https://openalex.org/W7212038787](<https://openalex.org/W7212038787>)
- **DOI:** [https://doi.org/10.1093/ia/iiag119](<https://doi.org/10.1093/ia/iiag119>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Affairs; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-09; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The European Peace Facility and African agency: how the EU's changing foreign policy doctrine affects African security

Matched phrase(s): European Peace Facility. Quote SHA-256: `31f237b7d423db0f8327c67256b72a5c2de653b226d2f4d494adf087d516ff75`; field SHA-256: `31f237b7d423db0f8327c67256b72a5c2de653b226d2f4d494adf087d516ff75`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The European Union's geopolitical turn has transformed how it finances and projects security abroad, above all through the European Peace Facility (EPF).

Matched phrase(s): European Peace Facility. Quote SHA-256: `87bee1095760edc60c9a9fae9ca08aa88cc64826daa5076bf664b400cde485c7`; field SHA-256: `8bedaa0ba7776df2f050635ea2d875bf19fc137311a2238a627450cbd5ebd89d`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1093/ia/iiag119>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://hdl.handle.net/11245.1/cd2c29be-3223-4b48-b33a-67251e1637d2>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://pure.uva.nl/ws/files/348518003/The_European_Peace_Facility_and_African_agency.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://research.manchester.ac.uk/en/publications/2d016780-e4fb-4055-a812-0acb9eb74ccf>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://repository.graduateinstitute.ch/record/322559/files/iiag119.pdf>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7212038787.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7212038787.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The "Fifth Freedom": Assessing the Impact of the Development of a European Research Area on Reducing Citation Biases](<https://doi.org/10.5281/zenodo.22656329>)

- **OpenAlex:** [https://openalex.org/W7211977284](<https://openalex.org/W7211977284>)
- **DOI:** [https://doi.org/10.5281/zenodo.22656329](<https://doi.org/10.5281/zenodo.22656329>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The "Fifth Freedom": Assessing the Impact of the Development of a European Research Area on Reducing Citation Biases

Matched phrase(s): European Research Area. Quote SHA-256: `ff30fea9efd69aaa7f66beda129572d189524beaa473f06d08d385cb161c25e3`; field SHA-256: `ff30fea9efd69aaa7f66beda129572d189524beaa473f06d08d385cb161c25e3`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper examines whether two decades of European Research Area (ERA) policy have produced measurable changes in citation behaviour across ERA member states.

Matched phrase(s): European Research Area. Quote SHA-256: `6ed16d44088fd8cfef00c9e6dee9d1b7c48b75e11ab8ac9e660561333e51b423`; field SHA-256: `fe22ee72097b7a5a1c40dcec87b4df469716b8915649a33015ac9033388f0d69`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> These findings point to a two-speed integration pattern — strong and weak convergence clubs — with direct implications for widening participation policy as the ERA Act is being prepared.

Matched phrase(s): ERA Act. Quote SHA-256: `b31f23ef4b29662c6e2f8d86ea3408d4f5cabf47915bd7e2bf273549d5c016f6`; field SHA-256: `fe22ee72097b7a5a1c40dcec87b4df469716b8915649a33015ac9033388f0d69`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.22656329>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.22656330>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [From NIS2 to the EUDI Wallet: Path Dependence in EU Digital Identity Security and Assurance](<https://ceur-ws.org/Vol-4257/paper2.pdf>)

- **OpenAlex:** [https://openalex.org/W7239687862](<https://openalex.org/W7239687862>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** CEUR Workshop Proceedings; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-06; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> From NIS2 to the EUDI Wallet: Path Dependence in EU Digital Identity Security and Assurance

Matched phrase(s): NIS2. Quote SHA-256: `e4a2466cdc58edc0d6f4e565944d1ed8658a501fac7b89472605a38de741ff15`; field SHA-256: `e4a2466cdc58edc0d6f4e565944d1ed8658a501fac7b89472605a38de741ff15`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It argues that EDIF does not replicate NIS2 institutionally; rather, NIS2 conditions its implementation through formal supervisory interfaces and indirect compliance spillovers, whose intensity varies across actors.

Matched phrase(s): NIS2. Quote SHA-256: `09f9f9daece1e863352a5d22a3afc2305fe062d2bfb943cef7cc5909d68c43d5`; field SHA-256: `d91d11da91ffcfd65a658d46e915c2b32305bb458f65723fbf21dbaead28759c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper identifies four channels: institutional coupling between identity and cybersecurity authorities; the importation of risk-management and state-of-the-art security baselines; interaction between NIS2 compliance practices and the certification pathways established by eIDAS and the Cybersecurity Act; and incident-governance and reporting routines.

Matched phrase(s): NIS2. Quote SHA-256: `8d91add9e22e7b32af354790245f2ac2c595c811a43f38dd6fc40292012b7572`; field SHA-256: `d91d11da91ffcfd65a658d46e915c2b32305bb458f65723fbf21dbaead28759c`.

**Access routes:**

- [Advertised landing page](<https://ceur-ws.org/Vol-4257/paper2.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://ceur-ws.org/Vol-4257/paper2.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7239687862.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7239687862.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Event Report: Strengthening Academic Freedom & Institutional Resilience in the European Research Area](<https://doi.org/10.5281/zenodo.22277213>)

- **OpenAlex:** [https://openalex.org/W7207690861](<https://openalex.org/W7207690861>)
- **DOI:** [https://doi.org/10.5281/zenodo.22277213](<https://doi.org/10.5281/zenodo.22277213>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-03; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Event Report: Strengthening Academic Freedom & Institutional Resilience in the European Research Area

Matched phrase(s): European Research Area. Quote SHA-256: `0aa88bdfde588bdb112174b6c79d03ec1edc6aa84005e75f3afab46cd5a0ff5a`; field SHA-256: `0aa88bdfde588bdb112174b6c79d03ec1edc6aa84005e75f3afab46cd5a0ff5a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The report from the webinar held on 5 June 2026, explores the growing challenges to academic freedom in the European Research Area and the role of institutional resilience in protecting it.

Matched phrase(s): European Research Area. Quote SHA-256: `6787a32dd1953c946d68db5584d175472c3b3927a8e459ef378a76a6af047593`; field SHA-256: `dcb34f2c34e93f307db51fbf30fedcd691446497d45b97fc3df94f18a0ccd8a9`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.22277213>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/22277214/files/202605-Academic%20Freedom%20report.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.22277214>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7207690861.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7207690861.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The European Chips Act: Are we Closing the Gap?](<https://doi.org/10.23919/aeit72316.2026.11779126>)

- **OpenAlex:** [https://openalex.org/W7236181783](<https://openalex.org/W7236181783>)
- **DOI:** [https://doi.org/10.23919/aeit72316.2026.11779126](<https://doi.org/10.23919/aeit72316.2026.11779126>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** AEIT International Annual Conference; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The European Chips Act: Are we Closing the Gap?

Matched phrase(s): European Chips Act. Quote SHA-256: `6468f8984487c3de93fe0c936eebb5fe5e1fd50cb6f991928d192bdfd2d2ed7c`; field SHA-256: `6468f8984487c3de93fe0c936eebb5fe5e1fd50cb6f991928d192bdfd2d2ed7c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> It was approved on September 23, 2023, as the European Chips Act, and it included a €43 billion funding with the purpose of doubling the European chip production by 2030 and making Member States independent of non-EU supplies.

Matched phrase(s): European Chips Act. Quote SHA-256: `c335e00447d9f35f5608e90415541f91e4ad043be6b673e424a03d8fa683d81c`; field SHA-256: `dee15f101eb4ba32c803a7b2c892d44df41568b676c01d5bed3ac49464716c0a`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Three years after its launch, this article aims to take stock of the initiative, also in light of the next 10th Framework Programme of the European Union and European Competitiveness Fund, which are expected to enter into force in 2028.

Matched phrase(s): European Union. Quote SHA-256: `faf776258cd7e27bdb5ce22387241c83a4aa8d337ef0374ddbeeb15b8cc02484`; field SHA-256: `dee15f101eb4ba32c803a7b2c892d44df41568b676c01d5bed3ac49464716c0a`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.23919/aeit72316.2026.11779126>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Military Mobility: Strategic Relevance, Structural Obstacles and Directions for Action for Romania](<https://doi.org/10.55535/rmt.2026.1-2.14>)

- **OpenAlex:** [https://openalex.org/W7252693974](<https://openalex.org/W7252693974>)
- **DOI:** [https://doi.org/10.55535/rmt.2026.1-2.14](<https://doi.org/10.55535/rmt.2026.1-2.14>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Romanian Military Thinking; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Military Mobility: Strategic Relevance, Structural Obstacles and Directions for Action for Romania

Matched phrase(s): military mobility. Quote SHA-256: `70deb88bf06f14a966037af06c086a7d51e30c8d8c32de925a89e0da8ce92550`; field SHA-256: `70deb88bf06f14a966037af06c086a7d51e30c8d8c32de925a89e0da8ce92550`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> NATO and the European Union have once again considered military mobility as a fundamental strategic priority over the past decade.

Matched phrase(s): military mobility. Quote SHA-256: `14234f5f80f513a8624e3ecfc79aa503693274c0b369997bdb3fb7753c915566`; field SHA-256: `c5d96ef89496fd31b426bfe24703a6bd7ec19438d778a46c7366ff78b7fac3de`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The war of aggression by the Russian Federation against Ukraine in 2022, the pressure on NATO’s eastern flank and the need to be able to deploy troops and equipment quickly from Western Europe to the Eastern Flank have highlighted a simple truth: without military mobility, there is no credible deterrence.

Matched phrase(s): military mobility. Quote SHA-256: `c890743b5d08e52d4c68a8d89f8e3c6140ec7b174050b8d585e2b60a9cc1b3cf`; field SHA-256: `c5d96ef89496fd31b426bfe24703a6bd7ec19438d778a46c7366ff78b7fac3de`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article analyses the logistical and legal obstacles of military mobility, EU and NATO initiatives, as well as Romania’s responsibilities in implementing the National Military Mobility Plan.

Matched phrase(s): military mobility. Quote SHA-256: `5bd3220d5ced8c29623ed615828b01175e8b0ed37593ab2b5f700841d0f14291`; field SHA-256: `c5d96ef89496fd31b426bfe24703a6bd7ec19438d778a46c7366ff78b7fac3de`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.55535/rmt.2026.1-2.14>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://doi.org/10.55535/rmt.2026.1-2.14>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7252693974.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7252693974.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Cybersecurity Governance with Monitoring, Incident Reporting, Supervision, and Regulatory Integration in Ukraine Under NIS2](<https://doi.org/10.1109/acit69831.2026.11700106>)

- **OpenAlex:** [https://openalex.org/W7214606324](<https://openalex.org/W7214606324>)
- **DOI:** [https://doi.org/10.1109/acit69831.2026.11700106](<https://doi.org/10.1109/acit69831.2026.11700106>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Conference on Advanced Computer Information Technologies (ACIT); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-09-01; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Cybersecurity Governance with Monitoring, Incident Reporting, Supervision, and Regulatory Integration in Ukraine Under NIS2

Matched phrase(s): NIS2. Quote SHA-256: `00c3dd8720d3fdc73fca063c24d76528c3f7f3aef00ba2e332ccd163e64ca0c4`; field SHA-256: `00c3dd8720d3fdc73fca063c24d76528c3f7f3aef00ba2e332ccd163e64ca0c4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Harmonization of Ukrainian cybersecurity legislation with Directive (EU) 2022/2555 (NIS2) and the proposed amendments COM(2026) 13 remains fragmentary, and prior studies describe regulatory gaps without providing a reproducible mechanism for measuring them.

Matched phrase(s): Directive (EU) 2022/2555, NIS2. Quote SHA-256: `c97a81c3ae2f933a148183338b153b2a14c2ab17dd3ce9e7229173b8ff3169e3`; field SHA-256: `d7382cb605e5ba85210e6c679e549dcb0fbb991d444afb292455b654ca840207`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper proposes a NIS2 Harmonization Maturity Matrix, consisting of seven assessment criteria, a five-level (0-4) maturity scale, and an aggregate Compliance Index.

Matched phrase(s): NIS2. Quote SHA-256: `dbc2971377f3ad3d3724fb074688994a213fd9ad96c6d330f8bbc2527b70f8c5`; field SHA-256: `d7382cb605e5ba85210e6c679e549dcb0fbb991d444afb292455b654ca840207`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The results provide a prioritized legislative-adaptation agenda and establish a reusable mechanism for monitoring Ukraine's convergence with NIS2 requirements.

Matched phrase(s): NIS2. Quote SHA-256: `7ea9074ea28ce46d5f2b1628d58b42770668856a0731398f17e28db045cd0d39`; field SHA-256: `d7382cb605e5ba85210e6c679e549dcb0fbb991d444afb292455b654ca840207`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1109/acit69831.2026.11700106>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Road Transport Resilience under Military Threat: Scenario Based Assessment of Strategic Corridors, Civilian Evacuation, and Military Mobility in Lithuania](<https://doi.org/10.47459/cndcgs.2026.47>)

- **OpenAlex:** [https://openalex.org/W7204747886](<https://openalex.org/W7204747886>)
- **DOI:** [https://doi.org/10.47459/cndcgs.2026.47](<https://doi.org/10.47459/cndcgs.2026.47>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Challenges to national defence in a contemporary geopolitical situation; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-31; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Road Transport Resilience under Military Threat: Scenario Based Assessment of Strategic Corridors, Civilian Evacuation, and Military Mobility in Lithuania

Matched phrase(s): military mobility. Quote SHA-256: `7db1b5244f6912d3096994aee466136881e0882d28469ea7adb815be5d474f1e`; field SHA-256: `7db1b5244f6912d3096994aee466136881e0882d28469ea7adb815be5d474f1e`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The changing security environment in Eastern Europe has increased the strategic importance of road infrastructure for national resilience, civilian protection, and allied military mobility.

Matched phrase(s): military mobility. Quote SHA-256: `4da03cf72e5c78f9aaeac9d4ab1b6888ee702cc1f7364f3cb18a5ce2810da691`; field SHA-256: `94aa6c8dfd4247d9e9148de5c2fc4f00ba1ee0c264b129de8c1408e27d9f99fe`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.47459/cndcgs.2026.47>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journals.lka.lt/journal/cndcgs/article/2530/file/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://vb.ktu.edu/KTU:ELABAPDB318226894&prefLang=en_US>); OpenAlex OA flag: yes; license: other-oa; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7204747886.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7204747886.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The National Cyber Security Strategies Imposed by the NIS2 Directive: Strategic Convergence Despite Overall Divergence?](<https://doi.org/10.33774/coe-2026-zs594>)

- **OpenAlex:** [https://openalex.org/W7204460204](<https://openalex.org/W7204460204>)
- **DOI:** [https://doi.org/10.33774/coe-2026-zs594](<https://doi.org/10.33774/coe-2026-zs594>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** -; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-27; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The National Cyber Security Strategies Imposed by the NIS2 Directive: Strategic Convergence Despite Overall Divergence?

Matched phrase(s): NIS2. Quote SHA-256: `051ebe92a175b458f00753ee60212bb3e81f194090b81f3e2d1bd3937e2f0ed4`; field SHA-256: `051ebe92a175b458f00753ee60212bb3e81f194090b81f3e2d1bd3937e2f0ed4`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The second network and information security directive (NIS2) of the European Union (EU) obliged each member state of the EU to develop and publish a national cyber security strategy.

Matched phrase(s): NIS2, Network and Information Security Directive. Quote SHA-256: `454bc6465cdfc69696d4dc9180f6fe0fdb4c798cf5dfc9f107e7985b66e057c2`; field SHA-256: `fd5a59fc14e1a89d1ece5d338d4ef498be32f888f43fa1e6ba7850b43374ae1c`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.33774/coe-2026-zs594>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://www.cambridge.org/engage/api-gateway/coe/assets/orp/resource/item/6a89d930810b9dcc824320fb/original/the-national-cyber-security-strategies-imposed-by-the-nis2-directive-strategic-convergence-despite-overall-divergence.pdf>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7204460204.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7204460204.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Strategic Autonomy and Political Fragmentation: The Limits of the European Chips Act](<https://doi.org/10.32629/memf.v7i4.5448>)

- **OpenAlex:** [https://openalex.org/W7213791633](<https://openalex.org/W7213791633>)
- **DOI:** [https://doi.org/10.32629/memf.v7i4.5448](<https://doi.org/10.32629/memf.v7i4.5448>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Modern Economics & Management Forum; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-25; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Strategic Autonomy and Political Fragmentation: The Limits of the European Chips Act

Matched phrase(s): European Chips Act. Quote SHA-256: `7989c05024621dd498c191ea7db0580781e57518f14ab594b0cb7b8dd6573fba`; field SHA-256: `7989c05024621dd498c191ea7db0580781e57518f14ab594b0cb7b8dd6573fba`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines why the European Union has struggled to translate the European Chips Act into effective strategic autonomy.

Matched phrase(s): European Chips Act. Quote SHA-256: `3be561345d00e46bac33e1a9dd984df8b64b1d2204974dbc795263aa010f0645`; field SHA-256: `41573a121419ae5f4ba70cf616db9ba0663e9d4eacb7fa5c2fccf5c1db65a641`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.32629/memf.v7i4.5448>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://en.front-sci.com/index.php/memf/article/view/5448/5726>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://en.front-sci.com/index.php/memf/article/view/5448>); OpenAlex OA flag: yes; license: cc-by-nc; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7213791633.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7213791633.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The War in Ukraine and Its Influence on the Council’s Decision-Making in the Context of the Common Foreign and Security Policy](<https://doi.org/10.1007/978-94-6265-767-0_5>)

- **OpenAlex:** [https://openalex.org/W7203973125](<https://openalex.org/W7203973125>)
- **DOI:** [https://doi.org/10.1007/978-94-6265-767-0_5](<https://doi.org/10.1007/978-94-6265-767-0_5>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Global Europe; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-23; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The War in Ukraine and Its Influence on the Council’s Decision-Making in the Context of the Common Foreign and Security Policy

Matched phrase(s): Common Foreign and Security Policy. Quote SHA-256: `05ea5673c926a7bf8793857fcfb5a46f2702c4248ce66e8fa9791bc40d795ebe`; field SHA-256: `05ea5673c926a7bf8793857fcfb5a46f2702c4248ce66e8fa9791bc40d795ebe`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This chapter examines the impact of the war in Ukraine on decision-making within the EU’s Common Foreign and Security Policy (CFSP), with particular focus on the adoption of restrictive measures against Russia and key developments in the Common Security and Defence Policy.

Matched phrase(s): Common Foreign and Security Policy, Common Security and Defence Policy. Quote SHA-256: `75a0423502e1f98f810f0683c0cf6e30d04554be1079491c8389b944b83edfa6`; field SHA-256: `f9bb7f1ca9738d6602fdf255d96fcff9212cb4abfbd034714b85e91b84272678`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Turning to the Common Security and Defence Policy the chapter explores the use of constructive abstention in connection with the launch of the EUMAM Ukraine mission and the operational deployment of the European Peace Facility (EPF), particularly in relation to the provision of lethal military equipment.

Matched phrase(s): Common Security and Defence Policy, European Peace Facility. Quote SHA-256: `6b171fdd34f2d410216a8cf58afa191cf1c17fbdce9cace5eedff70bf60afeb5`; field SHA-256: `f9bb7f1ca9738d6602fdf255d96fcff9212cb4abfbd034714b85e91b84272678`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1007/978-94-6265-767-0_5>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [A Structured NIS2–ISO/IEC 27001:2022 Alignment Framework for Higher Education Institutions](<https://doi.org/10.3390/jcp6050140>)

- **OpenAlex:** [https://openalex.org/W7167894129](<https://openalex.org/W7167894129>)
- **DOI:** [https://doi.org/10.3390/jcp6050140](<https://doi.org/10.3390/jcp6050140>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Journal of Cybersecurity and Privacy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-22; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> A Structured NIS2–ISO/IEC 27001:2022 Alignment Framework for Higher Education Institutions

Matched phrase(s): NIS2. Quote SHA-256: `d12282422c70eab7f43a34fbcacb959685c5a148f6332c139211d4d263155e42`; field SHA-256: `d12282422c70eab7f43a34fbcacb959685c5a148f6332c139211d4d263155e42`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In the European Union, the NIS2 Directive increases the need for structured cybersecurity governance, while ISO/IEC 27001:2022 provides a mature information security management system standard that can support implementation.

Matched phrase(s): NIS2. Quote SHA-256: `89a7edd48b8a6d9855961cc6a757e96e8e4a2825cf7361df2542f20abb414b3e`; field SHA-256: `0e1e7a7a0e8cec61d9e01cf6d2aa2a6a95cf1f1401ec44c396d8f665244df9ef`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This paper proposes a design science artefact for aligning NIS2 obligations with ISO/IEC 27001:2022 clauses and Annex A controls in the context of higher education institutions.

Matched phrase(s): NIS2. Quote SHA-256: `71af4667af3a5db0b2bdbe3b1d15eb90681a825c445b49423801732a684f1d82`; field SHA-256: `0e1e7a7a0e8cec61d9e01cf6d2aa2a6a95cf1f1401ec44c396d8f665244df9ef`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The artefact is instantiated for a Romanian public university context and assessed through internal traceability analysis, including mappings between NIS2 Articles 20, 21, and 23, Romanian NIS2 transposition requirements, and ISO/IEC 27001:2022 control areas.

Matched phrase(s): NIS2. Quote SHA-256: `18016055b039a2767b0093e0504be13b2f056326ae8cecae1d6c51eaa3aa414a`; field SHA-256: `0e1e7a7a0e8cec61d9e01cf6d2aa2a6a95cf1f1401ec44c396d8f665244df9ef`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.3390/jcp6050140>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.20944/preprints202607.0669.v1>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doaj.org/article/3204f6b6458848c0bd2248e076a3e475>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [CoARA Boost CF2 - Responsible research assessment innovation in the age of data and AI: ethics, integrity and policy recommendations for self-evaluation approaches in the European Research Area](<https://doi.org/10.5281/zenodo.22013556>)

- **OpenAlex:** [https://openalex.org/W7212034483](<https://openalex.org/W7212034483>)
- **DOI:** [https://doi.org/10.5281/zenodo.22013556](<https://doi.org/10.5281/zenodo.22013556>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-19; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> CoARA Boost CF2 - Responsible research assessment innovation in the age of data and AI: ethics, integrity and policy recommendations for self-evaluation approaches in the European Research Area

Matched phrase(s): European Research Area. Quote SHA-256: `384039f11cda4543dfad2f28c85922511687754055af0fe83976149c9797a98c`; field SHA-256: `384039f11cda4543dfad2f28c85922511687754055af0fe83976149c9797a98c`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This report sets out the case for responsible research assessment innovation in the age of data and artificial intelligence, and offers policy recommendations for self-evaluation approaches in the European Research Area.

Matched phrase(s): European Research Area. Quote SHA-256: `b975ebcc7a06f2dff0f8342f6969485c33d6e186166cc755a7c8ba007a71b896`; field SHA-256: `d4f7fde326f0fdcf49d7f8f00f3cba33c98a1f38a54f76979809e7291d25390b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The report argues that the purpose of assessment reform is to keep human judgement, ethics, and integrity at the centre of a scientific system under growing pressure from automation, and it recommends that self-evaluation be recognised, resourced, and embedded as an instrument of research assessment reform across the European Research Area.

Matched phrase(s): European Research Area. Quote SHA-256: `1f38f78fb4de0c34f27b81c0b047f7346abeec5e06954f4672fbb43cdc7de51d`; field SHA-256: `d4f7fde326f0fdcf49d7f8f00f3cba33c98a1f38a54f76979809e7291d25390b`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.22013556>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/22013557/files/CoARA-ERIP-SE4RA-2026-responsible-research-assessment-innovation-v4.9.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.22013557>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7212034483.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7212034483.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Reporting the breach, protecting the reporter: whistleblowing at the intersection of NIS2, the Cyber Resilience Act and Directive (EU) 2019/1937](<https://doi.org/10.1365/s43439-026-00174-8>)

- **OpenAlex:** [https://openalex.org/W7203720977](<https://openalex.org/W7203720977>)
- **DOI:** [https://doi.org/10.1365/s43439-026-00174-8](<https://doi.org/10.1365/s43439-026-00174-8>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Cybersecurity Law Review; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-18; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Reporting the breach, protecting the reporter: whistleblowing at the intersection of NIS2, the Cyber Resilience Act and Directive (EU) 2019/1937

Matched phrase(s): NIS2. Quote SHA-256: `79521993a6b30b920d82f16ebb8698abf3441b9b207e99970c74b37d4d456741`; field SHA-256: `79521993a6b30b920d82f16ebb8698abf3441b9b207e99970c74b37d4d456741`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The NIS2 Directive obliges essential and important entities to notify significant incidents within a staggered 24-hour, 72-hour and one-month cascade and to operate coordinated vulnerability disclosure; from 11 September 2026, Article 14 of the Cyber Resilience Act requires manufacturers to report actively exploited vulnerabilities and severe incidents through a single reporting platform operated by ENISA.

Matched phrase(s): NIS2. Quote SHA-256: `1bcdea869a6590d55fc6b2e0d979e5fc3d30522d86244e62689fd68736d38787`; field SHA-256: `23649d81e3dbafbe9848c37b56f69f10f735adcda84fa3b2110a794c9c3716ef`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> First, breaches of NIS2 fall within the Whistleblowing Directive’s material scope through the substitution of references to the repealed NIS1 Directive, but national transpositions—the German Hinweisgeberschutzgesetz prominent among them—track this coverage only partially.

Matched phrase(s): NIS2. Quote SHA-256: `cf3eff170169469e858e2df876ad2f9ac050314097921cd560e868ccca554319`; field SHA-256: `23649d81e3dbafbe9848c37b56f69f10f735adcda84fa3b2110a794c9c3716ef`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1365/s43439-026-00174-8>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://link.springer.com/content/pdf/10.1365/s43439-026-00174-8.pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7203720977.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7203720977.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Local Execution and a Verifiable Audit Record as Compliance Substrate: A Self-Hostable Inference Runtime under the EU AI Act (Regulation (EU) 2024/1689, as amended by Regulation (EU) 2026/1744), the GDPR, the Cyber Resilience Act, DORA and NIS2](<https://doi.org/10.2139/ssrn.7358638>)

- **OpenAlex:** [https://openalex.org/W7203598451](<https://openalex.org/W7203598451>)
- **DOI:** [https://doi.org/10.2139/ssrn.7358638](<https://doi.org/10.2139/ssrn.7358638>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** SSRN Electronic Journal; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-17; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_nis2 (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Local Execution and a Verifiable Audit Record as Compliance Substrate: A Self-Hostable Inference Runtime under the EU AI Act (Regulation (EU) 2024/1689, as amended by Regulation (EU) 2026/1744), the GDPR, the Cyber Resilience Act, DORA and NIS2

Matched phrase(s): NIS2. Quote SHA-256: `3e988e31d8084006493122c7f5fc152ac57da7698980b21bdb0a447710bbefde`; field SHA-256: `3e988e31d8084006493122c7f5fc152ac57da7698980b21bdb0a447710bbefde`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.2139/ssrn.7358638>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.21978106>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.21978107>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [Fears of Exhaustion, Dreams of Resilience: The EU's Critical Raw Materials Act and the Cínovec Lithium Deposit](<https://doi.org/10.1386/9781835952504_8>)

- **OpenAlex:** [https://openalex.org/W7201852552](<https://openalex.org/W7201852552>)
- **DOI:** [https://doi.org/10.1386/9781835952504_8](<https://doi.org/10.1386/9781835952504_8>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Intellect eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-07; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Fears of Exhaustion, Dreams of Resilience: The EU's Critical Raw Materials Act and the Cínovec Lithium Deposit

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `7062b40a18d5f1c0b728b2ec1a60a65256c633c0c2cb9d5afb9397951fa7fd3b`; field SHA-256: `7062b40a18d5f1c0b728b2ec1a60a65256c633c0c2cb9d5afb9397951fa7fd3b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In 2023, the EU responded to growing geopolitical tensions and the expected problems with resource supply chains by negotiating the Critical Raw Materials Act (CRMA) - a document that devises strategies for securing the supply of raw materials considered to be essential for the green and digital transition, and to lower the EU's dependency on imports from single country suppliers.

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `a8b76f3b68157c08977ddc67639e7abc3675e156297f76d91c6768ba3ebce232`; field SHA-256: `474461b4acd4c82643ceb030f3f55cfc8ed7eff9d7828f11e534a01d1fece8eb`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1386/9781835952504_8>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://baerenstein.org/wp-content/uploads/2024/10/letter-to-EU-Commission-CRMA-Zinnwald-Cinovec.pdf>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7201852552.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7201852552.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Open Science principle](<https://doi.org/10.36273/2076-9555.2026.6(359).35-42>)

- **OpenAlex:** [https://openalex.org/W7196924542](<https://openalex.org/W7196924542>)
- **DOI:** [https://doi.org/10.36273/2076-9555.2026.6(359).35-42](<https://doi.org/10.36273/2076-9555.2026.6(359).35-42>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Scientific periodicals of Ukraine; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-05; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Open Science principle

Matched phrase(s): open science. Quote SHA-256: `ebc8b9eec1dae46ba1c87ab0eea770bc9f6aed83fb6950a3fb79bb3eef942a86`; field SHA-256: `ebc8b9eec1dae46ba1c87ab0eea770bc9f6aed83fb6950a3fb79bb3eef942a86`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The article is devoted to an analysis of the Open Science principle as a key reference point for the transformation of Ukraine's educational and scientific sector with the aim of building a democratic rule-of-law state and achieving European integration.

Matched phrase(s): open science. Quote SHA-256: `97a3b1cdb322f27e230327119dfcbc156db1496776a832b66b28cb58ec3ad885`; field SHA-256: `3322fce53bb1ca1036799b0cf7720a650c7128625780b30a3a680b20e2017f24`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A systematic analysis is conducted of the legal and political regulation of the principle in the European Union — from recommendations to stringent mandatory norms within the "Horizon 2020" and "Horizon Europe" programs and the creation of the European Open Science Cloud (EOSC).

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `0382374b70351d9540a9c2544d99ee15ef4d5bce3d5791f75aa9623b87edb180`; field SHA-256: `3322fce53bb1ca1036799b0cf7720a650c7128625780b30a3a680b20e2017f24`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> A separate effort is made to prove that open science is a necessary element for strengthening democracy, ensuring transparency, accountability, combating manipulation, and accelerating innovation.

Matched phrase(s): open science. Quote SHA-256: `ad0290e66e672657c94b2a9161e1b94224b5f1c09ff0626bf7cddd05e3efa4b9`; field SHA-256: `3322fce53bb1ca1036799b0cf7720a650c7128625780b30a3a680b20e2017f24`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The conclusions state the ineffectiveness of Ukraine's national policy in this sphere and substantiate the necessity for the urgent implementation of European experience as a strategic step for integration into the European research area and strengthening democratic institutions in the state.

Matched phrase(s): European Research Area. Quote SHA-256: `2880c33f8e16e7e2c8dff74eff6fe55466a479d71f68fcf6d3b94ec373a7f12e`; field SHA-256: `3322fce53bb1ca1036799b0cf7720a650c7128625780b30a3a680b20e2017f24`.

**Access routes:**

- [Advertised landing page](<https://visnyk.ukrbook.net/article/view/368676>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://visnyk.ukrbook.net/article/download/368676/353358>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.36273/2076-9555.2026.6(359).35-42>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7196924542.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7196924542.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Geography, not geology: Testing the empirical foundations of the EU critical raw materials act](<https://doi.org/10.1016/j.enpol.2026.115533>)

- **OpenAlex:** [https://openalex.org/W7172350399](<https://openalex.org/W7172350399>)
- **DOI:** [https://doi.org/10.1016/j.enpol.2026.115533](<https://doi.org/10.1016/j.enpol.2026.115533>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Energy Policy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-03; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Geography, not geology: Testing the empirical foundations of the EU critical raw materials act

Matched phrase(s): Critical Raw Materials Act. Quote SHA-256: `a435643f26bf79f529a3826814cd773636e09101cdc32c6775fbb841e88b4573`; field SHA-256: `a435643f26bf79f529a3826814cd773636e09101cdc32c6775fbb841e88b4573`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1016/j.enpol.2026.115533>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [European Strategies Aiming to Integrate Open Science Principles Into Teaching and Research: Advancing Pedagogical Research Through Open Science Through Collaboration Between Universities](<https://doi.org/10.4018/979-8-3373-4052-4.ch004>)

- **OpenAlex:** [https://openalex.org/W7172244409](<https://openalex.org/W7172244409>)
- **DOI:** [https://doi.org/10.4018/979-8-3373-4052-4.ch004](<https://doi.org/10.4018/979-8-3373-4052-4.ch004>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** IGI Global eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-08-03; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> European Strategies Aiming to Integrate Open Science Principles Into Teaching and Research: Advancing Pedagogical Research Through Open Science Through Collaboration Between Universities

Matched phrase(s): open science. Quote SHA-256: `fd8257640af092e8dc10baea38e117c9a69618e6310f88b483f4bca00e3ce4bd`; field SHA-256: `fd8257640af092e8dc10baea38e117c9a69618e6310f88b483f4bca00e3ce4bd`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The present research focuses on European strategies aimed at integrating open science principles into teaching and research, with a particular emphasis on advancing pedagogical research through open science through collaboration between universities.

Matched phrase(s): open science. Quote SHA-256: `07b544a986129f9bfeb62bdadcf507d494e6e90f65f2803f7051654399281536`; field SHA-256: `1d54fb96cab3c75ccc3d6f45669d622dd68dce2cd4b77a7c9411c5265deab1e0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Specialists draw attention to the fact that advancing pedagogical research through open science at the international level focuses on transparency, accessibility and collaboration, transforming the way educational data is shared and used.

Matched phrase(s): open science. Quote SHA-256: `d1083500eaee004375530f8bb66674766660b9e94633ad2c95c61b34f8edf734`; field SHA-256: `1d54fb96cab3c75ccc3d6f45669d622dd68dce2cd4b77a7c9411c5265deab1e0`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The case study focuses on several international initiatives, such as: the UNESCO Recommendation on Open Science, the Open Educational Resources and OER Hub, the European Union initiative European Open Science Cloud, the European strategy EUPeace Education for Open Science Strategy, the EU Project that promotes innovation in education by opening schools to the community on Open Schools for Open Societies, and the transparent evaluation of pedagogical publications on Open Evaluation Initiatives.

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `680223c602f3c99a2ce311409d76665e6c7e784c58d4abdd4151ee8338af6149`; field SHA-256: `1d54fb96cab3c75ccc3d6f45669d622dd68dce2cd4b77a7c9411c5265deab1e0`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.4018/979-8-3373-4052-4.ch004>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [The European Peace Facility and its Contribution to European Strategic Autonomy](<https://doi.org/10.36250/01328_02>)

- **OpenAlex:** [https://openalex.org/W7213157672](<https://openalex.org/W7213157672>)
- **DOI:** [https://doi.org/10.36250/01328_02](<https://doi.org/10.36250/01328_02>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Ludovika Egyetemi Kiadó eBooks; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-07-24; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The European Peace Facility and its Contribution to European Strategic Autonomy

Matched phrase(s): European Peace Facility. Quote SHA-256: `68b25a5e6baac9e64e57b343a973615779c47df969207c6dc904e8906a506a23`; field SHA-256: `68b25a5e6baac9e64e57b343a973615779c47df969207c6dc904e8906a506a23`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.36250/01328_02>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://real.mtak.hu/246602/1/1328_35-56.pdf>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: acceptedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://real.mtak.hu/246602/1/1328_35-56.pdf>); OpenAlex OA flag: yes; license: cc-by-nc-nd; version: acceptedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7213157672.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7213157672.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The Central Northern European Military Mobility Area: Economic Determinants of Defence Modernisation and Strategic Mobility](<https://doi.org/10.47459/cndcgs.2026.99>)

- **OpenAlex:** [https://openalex.org/W7204799760](<https://openalex.org/W7204799760>)
- **DOI:** [https://doi.org/10.47459/cndcgs.2026.99](<https://doi.org/10.47459/cndcgs.2026.99>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Challenges to national defence in a contemporary geopolitical situation; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-07-13; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Central Northern European Military Mobility Area: Economic Determinants of Defence Modernisation and Strategic Mobility

Matched phrase(s): military mobility. Quote SHA-256: `307f1943aa6725e648592ceb6c1208f0c486b1dac69dee04093fa73b899762c8`; field SHA-256: `307f1943aa6725e648592ceb6c1208f0c486b1dac69dee04093fa73b899762c8`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper examines the economic determinants of military modernisation within the Central Northern European Military Mobility Area (CNE MMA) from 2010 to 2024.

Matched phrase(s): military mobility. Quote SHA-256: `2ba52c2308360c182a8de6af11625040e6914de320f09328d2375863dfc8171a`; field SHA-256: `1742a66244840f16e112fe305ef090e0f00860b2503118f96600defe4697e60b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Furthermore, the article defines the roles of individual states within the military mobility capability across European territory.

Matched phrase(s): military mobility. Quote SHA-256: `8346aff474330baa873189ddc3b52e71fda0256f6fdcb9d07ceba1a0c170276f`; field SHA-256: `1742a66244840f16e112fe305ef090e0f00860b2503118f96600defe4697e60b`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Using correlation analysis and linear models for panel data, the paper investigates the relationship between Gross Domestic Product (GDP) growth and expenditures on military equipment and infrastructure across eight member states.

Matched phrase(s): Member States. Quote SHA-256: `0905dad7716f6ad9f8eb9d6ec9e654878c3595699cb282dd317190854ab9f116`; field SHA-256: `1742a66244840f16e112fe305ef090e0f00860b2503118f96600defe4697e60b`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.47459/cndcgs.2026.99>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journals.lka.lt/journal/cndcgs/article/2460/file/pdf>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7204799760.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7204799760.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Reshaping Europe's industrial future: the impact of the new political landscape on industrial policy and competitiveness in five CEE countries](<https://doi.org/10.47743/ejes-2026-0108>)

- **OpenAlex:** [https://openalex.org/W7167684747](<https://openalex.org/W7167684747>)
- **DOI:** [https://doi.org/10.47743/ejes-2026-0108](<https://doi.org/10.47743/ejes-2026-0108>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Eastern Journal of European Studies; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-07-03; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Reshaping Europe's industrial future: the impact of the new political landscape on industrial policy and competitiveness in five CEE countries

Matched phrase(s): industrial policy. Quote SHA-256: `f7a59ff89fc8e9d44dfaa2fe2509d688a6f7857524a3c8ddaecd614d33d51d97`; field SHA-256: `f7a59ff89fc8e9d44dfaa2fe2509d688a6f7857524a3c8ddaecd614d33d51d97`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Recent developments, such as the Green Deal Industrial Plan, the Net-Zero Industry Act and the European Chips Act, raise questions about their effectiveness in strengthening Europe's industrial base and resilience.

Matched phrase(s): European Chips Act, Net-Zero Industry Act. Quote SHA-256: `006b556afdfa172fde5186450bde16d3666bab53a007b882c988f2f8a9bb1330`; field SHA-256: `2aed6be11b054cf569eaac94378d47eb744601ebf34c4d15f8ac950e84ce8011`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines the impact of political shifts on industrial policy and competitiveness in Central and Eastern Europe, with a three-year period (2022-2025) of data following key indicators (GDP growth, FDI, R&D, education, innovation indices) from five CEE countries (Poland, Czech Republic, Hungary, Romania, Slovakia).

Matched phrase(s): industrial policy. Quote SHA-256: `37e8aef75515c4008c1b6a05426a4820575e1be098ee628dd506fe7a0f1a9701`; field SHA-256: `2aed6be11b054cf569eaac94378d47eb744601ebf34c4d15f8ac950e84ce8011`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.47743/ejes-2026-0108>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://doi.org/10.47743/ejes-2026-0108>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.47743/ejes-2026-0108>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7167684747.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7167684747.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [Beyond the European Chips Act: Mobilizing Public Banks to Solve Europe’s Semiconductor Supply Chain Paradox](<https://doi.org/10.1080/08911916.2026.2743824>)

- **OpenAlex:** [https://openalex.org/W7225237330](<https://openalex.org/W7225237330>)
- **DOI:** [https://doi.org/10.1080/08911916.2026.2743824](<https://doi.org/10.1080/08911916.2026.2743824>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** International Journal of Political Economy; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-07-03; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** industry_policy (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> Beyond the European Chips Act: Mobilizing Public Banks to Solve Europe’s Semiconductor Supply Chain Paradox

Matched phrase(s): European Chips Act. Quote SHA-256: `a4f22bd177dbb682d3038393c8d1f639cb7a45a3d7ae8b2fb0805aebe142e516`; field SHA-256: `a4f22bd177dbb682d3038393c8d1f639cb7a45a3d7ae8b2fb0805aebe142e516`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.1080/08911916.2026.2743824>); OpenAlex OA flag: no; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.

### [The Aspiration towards Centrality in the European Research Area: The European Interest in Bringing the Southern Neighbourhood into the Picture](<https://doi.org/10.31261/spus.23205>)

- **OpenAlex:** [https://openalex.org/W7167492706](<https://openalex.org/W7167492706>)
- **DOI:** [https://doi.org/10.31261/spus.23205](<https://doi.org/10.31261/spus.23205>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Studia Politicae Universitatis Silesiensis; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-06-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The Aspiration towards Centrality in the European Research Area: The European Interest in Bringing the Southern Neighbourhood into the Picture

Matched phrase(s): European Research Area. Quote SHA-256: `e0c6bd525bbf81b31cbaaf3f83edbf739bbb1b43bd1e9f7467ebb7858741561d`; field SHA-256: `e0c6bd525bbf81b31cbaaf3f83edbf739bbb1b43bd1e9f7467ebb7858741561d`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines how research cooperation serves the goals of the European Southern Neighbourhood Policy and the European Research Area, through the lens of motivations and pursuits of Europe‑based project managers.

Matched phrase(s): European Research Area. Quote SHA-256: `8dfbe9593a5eb46fb02d2d6306f11a0983de6a97689317ac334dc53a73baad72`; field SHA-256: `e7fe990641597e2eeb09839794d94b0fbde644547d97dcee1845a8141ec50ff0`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.31261/spus.23205>); OpenAlex OA flag: yes; license: cc-by-sa; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://journals.us.edu.pl/index.php/SPUS/article/view/23205>); OpenAlex OA flag: yes; license: cc-by-sa; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://journals.us.edu.pl/index.php/SPUS/article/download/23205/19698>); OpenAlex OA flag: yes; license: cc-by-sa; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://hdl.handle.net/11250/5344090>); OpenAlex OA flag: yes; license: cc-by; version: submittedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7167492706.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7167492706.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [THE EU COMMON FOREIGN AND SECURITY POLICY: BALANCING NATIONAL INTERESTS AND COLLECTIVE RESPONSE](<https://doi.org/10.17721/apmv.2026.167.1.136-147>)

- **OpenAlex:** [https://openalex.org/W7213977100](<https://openalex.org/W7213977100>)
- **DOI:** [https://doi.org/10.17721/apmv.2026.167.1.136-147](<https://doi.org/10.17721/apmv.2026.167.1.136-147>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** ACTUAL PROBLEMS OF INTERNATIONAL RELATIONS; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-06-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** security_defence (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> THE EU COMMON FOREIGN AND SECURITY POLICY: BALANCING NATIONAL INTERESTS AND COLLECTIVE RESPONSE

Matched phrase(s): Common Foreign and Security Policy. Quote SHA-256: `917a146a65b003676af5da4c0ac1dee0f0971a933ec22ae3ef228b44b2802705`; field SHA-256: `917a146a65b003676af5da4c0ac1dee0f0971a933ec22ae3ef228b44b2802705`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines the evolution and current functioning of the European Union’s Common Foreign and Security Policy (CFSP) in the context of transformations in the European security environment caused by Russia’s full-scale aggression against Ukraine.

Matched phrase(s): Common Foreign and Security Policy. Quote SHA-256: `10980d2da5d12149a6d6f0cc6083cfbc353f10df409943002d6b696dda5f30c1`; field SHA-256: `5acea5b404b88c5959fa30201fc0f419637597a583a096288e7c127d7a9d2288`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Russia’s war against Ukraine has intensified political consolidation within the EU, strengthened sanctions mechanisms, expanded military and financial assistance to Ukraine, and stimulated the further development of defense cooperation initiatives, including the European Peace Facility and Permanent Structured Cooperation (PESCO).

Matched phrase(s): European Peace Facility. Quote SHA-256: `39b972ea4f89ca450f8d7ea0dc6572307f626cc56d026568cf8be73a5fb76c6d`; field SHA-256: `5acea5b404b88c5959fa30201fc0f419637597a583a096288e7c127d7a9d2288`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.17721/apmv.2026.167.1.136-147>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://apir.iir.edu.ua/index.php/apmv/article/download/4051/3876>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://apir.iir.edu.ua/index.php/apmv/article/view/4051>); OpenAlex OA flag: yes; license: cc-by; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7213977100.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7213977100.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [LEGAL BARRIERS TO THE IMPLEMENTATION OF THE OPEN SCIENCE PRINCIPLE: A COMPARATIVE ANALYSIS OF EUROPEAN UNION AND UKRAINIAN LEGISLATION](<https://doi.org/10.15837/aijjs.v20i1.7661>)

- **OpenAlex:** [https://openalex.org/W7168097015](<https://openalex.org/W7168097015>)
- **DOI:** [https://doi.org/10.15837/aijjs.v20i1.7661](<https://doi.org/10.15837/aijjs.v20i1.7661>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Agora International Journal of Juridical Sciences; **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-06-30; **retrieved:** 2026-12-30T12:44:00Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> LEGAL BARRIERS TO THE IMPLEMENTATION OF THE OPEN SCIENCE PRINCIPLE: A COMPARATIVE ANALYSIS OF EUROPEAN UNION AND UKRAINIAN LEGISLATION

Matched phrase(s): open science. Quote SHA-256: `2aa89f5325faf8265617c880b173f6cd10575684529abc597f0fc9e3366b7885`; field SHA-256: `2aa89f5325faf8265617c880b173f6cd10575684529abc597f0fc9e3366b7885`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This article examines legal barriers to implementing the open science principle in Ukraine through a comparative analysis with European Union legislation.

Matched phrase(s): open science. Quote SHA-256: `5bda39d4b17152cb264b72c7004de5e36648b5a9385a308e1301b968013f022d`; field SHA-256: `fe71bfe24c3724f176d1598ab2c8265af1a80435520de7217476f5ef49c3d733`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The paper analyses key EU directives (Directive (EU) 2019/1024 on open data and Directive (EU) 2019/790 on copyright in the Digital Single Market), Horizon Europe requirements, UNESCO's 2021 Recommendation on Open Science, and recent Ukrainian legislative initiatives.

Matched phrase(s): open science. Quote SHA-256: `b4efbe9bcb7f20eee7ae686a747771c7cbe1b7ef814ed8536c16274fe6437eea`; field SHA-256: `fe71bfe24c3724f176d1598ab2c8265af1a80435520de7217476f5ef49c3d733`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> The study substantiates the need to adopt a comprehensive open science law, implement relevant EU directives, establish national open data infrastructure, and integrate into the European Open Science Cloud (EOSC).

Matched phrase(s): European Open Science Cloud, open science. Quote SHA-256: `3ac77887092824c06ca2865a41f9d6a2855b807aae54b74ea33f69a733b2424a`; field SHA-256: `fe71bfe24c3724f176d1598ab2c8265af1a80435520de7217476f5ef49c3d733`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.15837/aijjs.v20i1.7661>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://univagora.ro/jour/index.php/aijjs/article/download/7661/2580>); OpenAlex OA flag: yes; license: license not recorded; version: publishedVersion; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7168097015.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7168097015.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

## New review records

1581 new review record(s). See [review.md](review.md) for exact evidence and quarantine reasons.
