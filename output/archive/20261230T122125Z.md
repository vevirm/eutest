# EU Source Monitor: latest run

- **Run ID:** `20261230T122125Z`
- **Started:** 2026-12-30T12:21:25Z; **completed:** 2026-12-30T12:21:33Z.
- **Mode:** live.
- **New main findings:** 0; **new review records:** 0; **total stockpiled findings:** 7.

> **Run status: COMPLETE (attempted collectors finished).** No attempted collector reported a truncation or fetch failure. This is not a guarantee of comprehensive coverage.
> **Rotation:** deferred items are **NOT SCANNED**, not successful checks; see the rotation and collector-status sections.

The main digest contains exact normalized source substrings only. It does not contain model-written summaries. Ambiguous matches and numbers are in [review.md](review.md); the full append-only reading view is [stockpile.md](stockpile.md). Complete normalized source fields and their hashes are preserved in [data/findings.jsonl](../data/findings.jsonl) for audit.

## Collector status

- **enisa_news:** `disabled`. Official RSS documentation inspected; direct automated reading was blocked
- **enisa_press_releases:** `disabled`. Official RSS documentation inspected; direct automated reading was blocked
- **eurostat_euro_indicators:** `disabled`. Listing and full item pages inspected; exact Euro-indicators RSS endpoint remains unverified, so this live source is disabled
- **eurostat_statistics_update:** `disabled`. Catalogue RSS opened successfully, but it covers dataset updates rather than general policy news; disabled by default
- **cordis:** `disabled`. CORDIS documents RSS/XML/CSV/JSON/SPARQL services; exact current feed URL is not verified, so disabled
- **feed:parliament_press:money-and-budget:** `ok`. Processed 0/20 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:council_press:money-and-budget:** `ok`. Processed 0/20 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:money-and-budget:** `ok`. Processed 0/15 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:money-and-budget:** `ok`. Processed 6/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **openalex:research_horizon:** `ok`. OpenAlex reported 29 candidate(s); fetched 29 unique work(s) with max_pages=2. Processed 29/29 work(s); main candidates=0, new main=0, review=25 (numeric=0), new review=0, rejected=4.
- **feed:parliament_press:research:** `ok`. Processed 0/20 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **openalex:research_era_and_open_science:** `ok`. OpenAlex reported 1 candidate(s); fetched 1 unique work(s) with max_pages=2. Processed 1/1 work(s); main candidates=0, new main=0, review=1 (numeric=0), new review=0, rejected=0.
- **feed:council_press:research:** `ok`. Processed 0/20 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **openalex:research_careers:** `ok`. OpenAlex reported 1 candidate(s); fetched 1 unique work(s) with max_pages=2. Processed 1/1 work(s); main candidates=0, new main=0, review=0 (numeric=0), new review=0, rejected=1.
- **feed:ecb_press:research:** `ok`. Processed 0/15 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:research:** `ok`. Processed 6/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **feed:parliament_press:research-and-foresight:** `ok`. Processed 0/20 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **openalex:research_foresight:** `ok`. OpenAlex reported 29 candidate(s); fetched 29 unique work(s) with max_pages=2. Processed 29/29 work(s); main candidates=0, new main=0, review=3 (numeric=0), new review=0, rejected=26.
- **feed:council_press:research-and-foresight:** `ok`. Processed 0/20 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:research-and-foresight:** `ok`. Processed 0/15 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:research-and-foresight:** `ok`. Processed 6/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **openalex:industry_policy:** `ok`. OpenAlex reported 1 candidate(s); fetched 1 unique work(s) with max_pages=2. Processed 1/1 work(s); main candidates=0, new main=0, review=1 (numeric=0), new review=0, rejected=0.
- **feed:parliament_press:industry:** `ok`. Processed 0/20 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:council_press:industry:** `ok`. Processed 0/20 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:industry:** `ok`. Processed 0/15 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:industry:** `ok`. Processed 6/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **feed:parliament_press:digital:** `ok`. Processed 0/20 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **openalex:digital_laws:** `ok`. OpenAlex reported 28 candidate(s); fetched 28 unique work(s) with max_pages=2. Processed 28/28 work(s); main candidates=3, new main=0, review=17 (numeric=0), new review=0, rejected=8.
- **feed:council_press:digital:** `ok`. Processed 0/20 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:digital:** `ok`. Processed 0/15 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:digital:** `ok`. Processed 6/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **openalex:energy_climate:** `ok`. OpenAlex reported 13 candidate(s); fetched 13 unique work(s) with max_pages=2. Processed 13/13 work(s); main candidates=4, new main=0, review=10 (numeric=5), new review=0, rejected=4.
- **feed:parliament_press:energy-and-climate:** `ok`. Processed 0/20 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:council_press:energy-and-climate:** `ok`. Processed 0/20 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:energy-and-climate:** `ok`. Processed 0/15 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:energy-and-climate:** `ok`. Processed 6/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **feed:parliament_press:enlargement-and-external-action:** `ok`. Processed 0/20 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:council_press:enlargement-and-external-action:** `ok`. Processed 0/20 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **feed:ecb_press:enlargement-and-external-action:** `ok`. Processed 0/15 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:enlargement-and-external-action:** `ok`. Processed 6/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **openalex:security_nis2:** `ok`. OpenAlex reported 4 candidate(s); fetched 4 unique work(s) with max_pages=2. Processed 4/4 work(s); main candidates=0, new main=0, review=2 (numeric=0), new review=0, rejected=2.
- **feed:parliament_press:security:** `ok`. Processed 0/20 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **openalex:security_cyber_resilience:** `ok`. OpenAlex reported 16 candidate(s); fetched 16 unique work(s) with max_pages=2. Processed 16/16 work(s); main candidates=0, new main=0, review=1 (numeric=0), new review=0, rejected=15.
- **feed:council_press:security:** `ok`. Processed 0/20 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=20; rejected items=0.
- **openalex:security_defence:** `ok`. OpenAlex reported 1 candidate(s); fetched 1 unique work(s) with max_pages=2. Processed 1/1 work(s); main candidates=0, new main=0, review=0 (numeric=0), new review=0, rejected=1.
- **feed:ecb_press:security:** `ok`. Processed 0/15 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=15; rejected items=0.
- **feed:europol_news:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:security:** `ok`. Processed 6/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=4; rejected items=0.
- **cellar:** `disabled`. Documented REST/SPARQL/notification adapter included; disabled pending live endpoint validation and a reviewed Cellar-to-evidence mapper

## Rotation and time budget

- **Internal collection budget:** 20 minutes; **budget exhausted:** False; **elapsed:** 8.29 seconds.
- **Sources attempted:** parliament_press, council_press, ecb_press, europol_news, commission_presscorner.
- **Sources NOT SCANNED:** none.
- **Topics attempted:** Money and budget, Research, Research and foresight, Industry, Digital, Energy and climate, Enlargement and external action, Security.
- **Topics NOT SCANNED:** none.
- **Feed queries NOT SCANNED:** none.
- **OpenAlex queries NOT SCANNED:** none.
- **Next source cursor:** `council_press`; **next topic cursor:** `Research`.
- There is no fixed source-count or topic-count cap. Fast runs attempt everything; slow runs save partial output and resume from the first unattempted item. **Deferred always means NOT SCANNED.**

## New main findings

No new main findings passed the exact-match and evidence rules in this run. This is not proof that nothing relevant was published.

## New review records

0 new review record(s). See [review.md](review.md) for exact evidence and quarantine reasons.
