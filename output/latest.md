# EU Source Monitor: latest run

- **Run ID:** `20261230T132556Z`
- **Started:** 2026-12-30T13:25:56Z; **completed:** 2026-12-30T13:28:47Z.
- **Mode:** live.
- **New main findings:** 0; **new review records:** 0; **total stockpiled findings:** 854.

> **Run status: COMPLETE (attempted collectors finished).** No attempted collector reported a truncation or fetch failure. This is not a guarantee of comprehensive coverage.
> **Rotation:** deferred items are **NOT SCANNED**, not successful checks; see the rotation and collector-status sections.

The main digest contains exact normalized source substrings only. It does not contain model-written summaries. Ambiguous matches and numbers are in [review.md](review.md); the full append-only reading view is [stockpile.md](stockpile.md). Complete normalized source fields and their hashes are preserved in [data/findings.jsonl](../data/findings.jsonl) for audit.

## Collector status

- **enisa_news:** `disabled`. Disabled after the documented endpoints returned 404 in GitHub Actions; no access-control bypass is attempted
- **enisa_press_releases:** `disabled`. Disabled after the documented endpoints returned 404 in GitHub Actions; no access-control bypass is attempted
- **eurostat_euro_indicators:** `disabled`. Listing and full item pages inspected; exact Euro-indicators RSS endpoint remains unverified, so this live source is disabled
- **eurostat_statistics_update:** `disabled`. Catalogue RSS opened successfully, but it covers dataset updates rather than general policy news; disabled by default
- **cordis:** `disabled`. CORDIS documents RSS/XML/CSV/JSON/SPARQL services; exact current feed URL is not verified, so disabled
- **feed:europol_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:industry_policy:** `ok`. OpenAlex reported 139 candidate(s) across 1 date slice(s); fetched 139 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 139/139 work(s); main candidates=17, new main=0, review=89 (numeric=1), new review=0, rejected=34.
- **feed:erc_news:industry:** `ok`. Processed 1/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:industry:** `ok`. Processed 25/25 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:industry:** `ok`. Processed 20/20 item(s) for topic Industry; main candidates=1, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:industry:** `ok`. Processed 20/20 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:industry:** `ok`. Processed 15/15 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:digital_laws:** `ok`. OpenAlex reported 4087 candidate(s) across 3 date slice(s); fetched 4087 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 4087/4087 work(s); main candidates=410, new main=0, review=2473 (numeric=3), new review=0, rejected=1207.
- **feed:europol_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:digital:** `ok`. Processed 1/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:digital:** `ok`. Processed 25/25 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:digital:** `ok`. Processed 20/20 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:digital:** `ok`. Processed 20/20 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:digital:** `ok`. Processed 15/15 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:energy_climate:** `ok`. OpenAlex reported 911 candidate(s) across 1 date slice(s); fetched 911 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 911/911 work(s); main candidates=159, new main=0, review=442 (numeric=33), new review=0, rejected=343.
- **feed:erc_news:energy-and-climate:** `ok`. Processed 1/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:energy-and-climate:** `ok`. Processed 25/25 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:energy-and-climate:** `ok`. Processed 20/20 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:energy-and-climate:** `ok`. Processed 20/20 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:energy-and-climate:** `ok`. Processed 15/15 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:enlargement-and-external-action:** `ok`. Processed 1/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:enlargement-and-external-action:** `ok`. Processed 25/25 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:enlargement-and-external-action:** `ok`. Processed 20/20 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:enlargement-and-external-action:** `ok`. Processed 20/20 item(s) for topic Enlargement and external action; main candidates=2, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:enlargement-and-external-action:** `ok`. Processed 15/15 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:security_nis2:** `ok`. OpenAlex reported 659 candidate(s) across 1 date slice(s); fetched 659 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 659/659 work(s); main candidates=33, new main=0, review=214 (numeric=2), new review=0, rejected=414.
- **feed:erc_news:security:** `ok`. Processed 1/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **openalex:security_cyber_resilience:** `ok`. OpenAlex reported 1247 candidate(s) across 1 date slice(s); fetched 1247 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 1247/1247 work(s); main candidates=47, new main=0, review=234 (numeric=2), new review=0, rejected=968.
- **feed:eea_press:security:** `ok`. Processed 25/25 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:security_defence:** `ok`. OpenAlex reported 80 candidate(s) across 1 date slice(s); fetched 80 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 80/80 work(s); main candidates=14, new main=0, review=38 (numeric=0), new review=0, rejected=28.
- **feed:edps_news:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:security:** `ok`. Processed 20/20 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:security:** `ok`. Processed 20/20 item(s) for topic Security; main candidates=1, new main=0, review=1 (numeric=1), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:security:** `ok`. Processed 15/15 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:money-and-budget:** `ok`. Processed 1/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:money-and-budget:** `ok`. Processed 25/25 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=2, new main=0, review=2 (numeric=2), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:money-and-budget:** `ok`. Processed 20/20 item(s) for topic Money and budget; main candidates=1, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:money-and-budget:** `ok`. Processed 20/20 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:money-and-budget:** `ok`. Processed 15/15 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:research_horizon:** `ok`. OpenAlex reported 3071 candidate(s) across 2 date slice(s); fetched 3071 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 3071/3071 work(s); main candidates=69, new main=0, review=2724 (numeric=4), new review=0, rejected=282.
- **feed:erc_news:research:** `ok`. Processed 1/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **openalex:research_era_and_open_science:** `ok`. OpenAlex reported 205 candidate(s) across 1 date slice(s); fetched 205 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 205/205 work(s); main candidates=33, new main=0, review=116 (numeric=0), new review=0, rejected=56.
- **feed:eea_press:research:** `ok`. Processed 25/25 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:research_careers:** `ok`. OpenAlex reported 346 candidate(s) across 1 date slice(s); fetched 346 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 346/346 work(s); main candidates=6, new main=0, review=26 (numeric=0), new review=0, rejected=314.
- **feed:edps_news:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:research:** `ok`. Processed 20/20 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:research:** `ok`. Processed 20/20 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:research:** `ok`. Processed 15/15 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:research_foresight:** `ok`. OpenAlex reported 2593 candidate(s) across 2 date slice(s); fetched 2593 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 2593/2593 work(s); main candidates=59, new main=0, review=218 (numeric=4), new review=0, rejected=2320.
- **feed:europol_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:research-and-foresight:** `ok`. Processed 1/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:research-and-foresight:** `ok`. Processed 25/25 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:research-and-foresight:** `ok`. Processed 20/20 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:research-and-foresight:** `ok`. Processed 20/20 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:research-and-foresight:** `ok`. Processed 15/15 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **cellar:** `disabled`. Documented REST/SPARQL/notification adapter included; disabled pending live endpoint validation and a reviewed Cellar-to-evidence mapper

## Rotation and time budget

- **Internal collection budget:** 20 minutes; **budget exhausted:** False; **elapsed:** 170.398 seconds.
- **Sources attempted:** europol_news, erc_news, eea_press, edps_news, eu_osha_news, commission_presscorner, parliament_press, council_press, ecb_press.
- **Sources NOT SCANNED:** none.
- **Topics attempted:** Industry, Digital, Energy and climate, Enlargement and external action, Security, Money and budget, Research, Research and foresight.
- **Topics NOT SCANNED:** none.
- **Feed queries NOT SCANNED:** none.
- **OpenAlex queries NOT SCANNED:** none.
- **Next source cursor:** `erc_news`; **next topic cursor:** `Digital`.
- There is no fixed source-count or topic-count cap. Fast runs attempt everything; slow runs save partial output and resume from the first unattempted item. **Deferred always means NOT SCANNED.**

## New main findings

No new main findings passed the exact-match and evidence rules in this run. This is not proof that nothing relevant was published.

## New review records

0 new review record(s). See [review.md](review.md) for exact evidence and quarantine reasons.
