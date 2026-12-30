# EU Source Monitor: latest run

- **Run ID:** `20261230T141913Z`
- **Started:** 2026-12-30T14:19:13Z; **completed:** 2026-12-30T14:22:40Z.
- **Mode:** live.
- **New main findings:** 6; **new review records:** 9; **total stockpiled findings:** 860.

> **Run status: COMPLETE (attempted collectors finished).** No attempted collector reported a truncation or fetch failure. This is not a guarantee of comprehensive coverage.
> **Rotation:** deferred items are **NOT SCANNED**, not successful checks; see the rotation and collector-status sections.

The main digest contains exact normalized source substrings only. It does not contain model-written summaries. Ambiguous matches and numbers are in [review.md](review.md); the full append-only reading view is [stockpile.md](stockpile.md). Complete normalized source fields and their hashes are preserved in [data/findings.jsonl](../data/findings.jsonl) for audit.

## Collector status

- **enisa_news:** `disabled`. Disabled after the documented endpoints returned 404 in GitHub Actions; no access-control bypass is attempted
- **enisa_press_releases:** `disabled`. Disabled after the documented endpoints returned 404 in GitHub Actions; no access-control bypass is attempted
- **eurostat_euro_indicators:** `disabled`. Listing and full item pages inspected; exact Euro-indicators RSS endpoint remains unverified, so this live source is disabled
- **eurostat_statistics_update:** `disabled`. Catalogue RSS opened successfully, but it covers dataset updates rather than general policy news; disabled by default
- **cordis:** `disabled`. CORDIS documents RSS/XML/CSV/JSON/SPARQL services; exact current feed URL is not verified, so disabled
- **feed:erc_news:digital:** `ok`. Processed 1/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **openalex:digital_laws:** `ok`. OpenAlex reported 4087 candidate(s) across 3 date slice(s); fetched 4087 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 4087/4087 work(s); main candidates=410, new main=0, review=2473 (numeric=3), new review=0, rejected=1207.
- **feed:eea_press:digital:** `ok`. Processed 25/25 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:digital:** `ok`. Processed 20/20 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:digital:** `ok`. Processed 20/20 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:digital:** `ok`. Processed 15/15 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:digital:** `ok`. Processed 10/10 item(s) for topic Digital; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:energy_climate:** `ok`. OpenAlex reported 911 candidate(s) across 1 date slice(s); fetched 911 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 911/911 work(s); main candidates=159, new main=0, review=442 (numeric=33), new review=0, rejected=343.
- **feed:erc_news:energy-and-climate:** `ok`. Processed 1/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:energy-and-climate:** `ok`. Processed 25/25 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:energy-and-climate:** `ok`. Processed 20/20 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:energy-and-climate:** `ok`. Processed 20/20 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:energy-and-climate:** `ok`. Processed 15/15 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:energy-and-climate:** `ok`. Processed 10/10 item(s) for topic Energy and climate; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:enlargement-and-external-action:** `ok`. Processed 1/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:enlargement-and-external-action:** `ok`. Processed 25/25 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:enlargement-and-external-action:** `ok`. Processed 20/20 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:enlargement-and-external-action:** `ok`. Processed 20/20 item(s) for topic Enlargement and external action; main candidates=2, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:enlargement-and-external-action:** `ok`. Processed 15/15 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:enlargement-and-external-action:** `ok`. Processed 10/10 item(s) for topic Enlargement and external action; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:democracy-and-rule-of-law:** `ok`. Processed 1/10 item(s) for topic Democracy and rule of law; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:democracy-and-rule-of-law:** `ok`. Processed 25/25 item(s) for topic Democracy and rule of law; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:democracy-and-rule-of-law:** `ok`. Processed 10/10 item(s) for topic Democracy and rule of law; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:democracy-and-rule-of-law:** `ok`. Processed 10/10 item(s) for topic Democracy and rule of law; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:democracy-and-rule-of-law:** `ok`. Processed 10/10 item(s) for topic Democracy and rule of law; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:democracy-and-rule-of-law:** `ok`. Processed 20/20 item(s) for topic Democracy and rule of law; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:democracy-and-rule-of-law:** `ok`. Processed 20/20 item(s) for topic Democracy and rule of law; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:democracy-and-rule-of-law:** `ok`. Processed 15/15 item(s) for topic Democracy and rule of law; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:democracy-and-rule-of-law:** `ok`. Processed 10/10 item(s) for topic Democracy and rule of law; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:migration-and-asylum:** `ok`. Processed 1/10 item(s) for topic Migration and asylum; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:migration-and-asylum:** `ok`. Processed 25/25 item(s) for topic Migration and asylum; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:migration-and-asylum:** `ok`. Processed 10/10 item(s) for topic Migration and asylum; main candidates=1, new main=1, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:migration-and-asylum:** `ok`. Processed 10/10 item(s) for topic Migration and asylum; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:migration-and-asylum:** `ok`. Processed 10/10 item(s) for topic Migration and asylum; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:migration-and-asylum:** `ok`. Processed 20/20 item(s) for topic Migration and asylum; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:migration-and-asylum:** `ok`. Processed 20/20 item(s) for topic Migration and asylum; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:migration-and-asylum:** `ok`. Processed 15/15 item(s) for topic Migration and asylum; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:migration-and-asylum:** `ok`. Processed 10/10 item(s) for topic Migration and asylum; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:jobs-and-social-rights:** `ok`. Processed 1/10 item(s) for topic Jobs and social rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:jobs-and-social-rights:** `ok`. Processed 25/25 item(s) for topic Jobs and social rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:jobs-and-social-rights:** `ok`. Processed 10/10 item(s) for topic Jobs and social rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:jobs-and-social-rights:** `ok`. Processed 10/10 item(s) for topic Jobs and social rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:jobs-and-social-rights:** `ok`. Processed 10/10 item(s) for topic Jobs and social rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:jobs-and-social-rights:** `ok`. Processed 20/20 item(s) for topic Jobs and social rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:jobs-and-social-rights:** `ok`. Processed 20/20 item(s) for topic Jobs and social rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:jobs-and-social-rights:** `ok`. Processed 15/15 item(s) for topic Jobs and social rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:jobs-and-social-rights:** `ok`. Processed 10/10 item(s) for topic Jobs and social rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:public-health:** `ok`. Processed 1/10 item(s) for topic Public health; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:public-health:** `ok`. Processed 25/25 item(s) for topic Public health; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:public-health:** `ok`. Processed 10/10 item(s) for topic Public health; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:public-health:** `ok`. Processed 10/10 item(s) for topic Public health; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:public-health:** `ok`. Processed 10/10 item(s) for topic Public health; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:public-health:** `ok`. Processed 20/20 item(s) for topic Public health; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:public-health:** `ok`. Processed 20/20 item(s) for topic Public health; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:public-health:** `ok`. Processed 15/15 item(s) for topic Public health; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:public-health:** `ok`. Processed 10/10 item(s) for topic Public health; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:farming-food-and-fisheries:** `ok`. Processed 1/10 item(s) for topic Farming food and fisheries; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:farming-food-and-fisheries:** `ok`. Processed 25/25 item(s) for topic Farming food and fisheries; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:farming-food-and-fisheries:** `ok`. Processed 10/10 item(s) for topic Farming food and fisheries; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:farming-food-and-fisheries:** `ok`. Processed 10/10 item(s) for topic Farming food and fisheries; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:farming-food-and-fisheries:** `ok`. Processed 10/10 item(s) for topic Farming food and fisheries; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:farming-food-and-fisheries:** `ok`. Processed 20/20 item(s) for topic Farming food and fisheries; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:farming-food-and-fisheries:** `ok`. Processed 20/20 item(s) for topic Farming food and fisheries; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:farming-food-and-fisheries:** `ok`. Processed 15/15 item(s) for topic Farming food and fisheries; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:farming-food-and-fisheries:** `ok`. Processed 10/10 item(s) for topic Farming food and fisheries; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:regions-and-cohesion:** `ok`. Processed 1/10 item(s) for topic Regions and cohesion; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:regions-and-cohesion:** `ok`. Processed 25/25 item(s) for topic Regions and cohesion; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:regions-and-cohesion:** `ok`. Processed 10/10 item(s) for topic Regions and cohesion; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:regions-and-cohesion:** `ok`. Processed 10/10 item(s) for topic Regions and cohesion; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:regions-and-cohesion:** `ok`. Processed 10/10 item(s) for topic Regions and cohesion; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:regions-and-cohesion:** `ok`. Processed 20/20 item(s) for topic Regions and cohesion; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:regions-and-cohesion:** `ok`. Processed 20/20 item(s) for topic Regions and cohesion; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:regions-and-cohesion:** `ok`. Processed 15/15 item(s) for topic Regions and cohesion; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:regions-and-cohesion:** `ok`. Processed 10/10 item(s) for topic Regions and cohesion; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:trade-and-economic-security:** `ok`. Processed 1/10 item(s) for topic Trade and economic security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:trade-and-economic-security:** `ok`. Processed 25/25 item(s) for topic Trade and economic security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:trade-and-economic-security:** `ok`. Processed 10/10 item(s) for topic Trade and economic security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:trade-and-economic-security:** `ok`. Processed 10/10 item(s) for topic Trade and economic security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:trade-and-economic-security:** `ok`. Processed 10/10 item(s) for topic Trade and economic security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:trade-and-economic-security:** `ok`. Processed 20/20 item(s) for topic Trade and economic security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:trade-and-economic-security:** `ok`. Processed 20/20 item(s) for topic Trade and economic security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:trade-and-economic-security:** `ok`. Processed 15/15 item(s) for topic Trade and economic security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:trade-and-economic-security:** `ok`. Processed 10/10 item(s) for topic Trade and economic security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:foreign-policy-and-sanctions:** `ok`. Processed 1/10 item(s) for topic Foreign policy and sanctions; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:foreign-policy-and-sanctions:** `ok`. Processed 25/25 item(s) for topic Foreign policy and sanctions; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:foreign-policy-and-sanctions:** `ok`. Processed 10/10 item(s) for topic Foreign policy and sanctions; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:foreign-policy-and-sanctions:** `ok`. Processed 10/10 item(s) for topic Foreign policy and sanctions; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:foreign-policy-and-sanctions:** `ok`. Processed 10/10 item(s) for topic Foreign policy and sanctions; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:foreign-policy-and-sanctions:** `ok`. Processed 20/20 item(s) for topic Foreign policy and sanctions; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:foreign-policy-and-sanctions:** `ok`. Processed 20/20 item(s) for topic Foreign policy and sanctions; main candidates=1, new main=1, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:foreign-policy-and-sanctions:** `ok`. Processed 15/15 item(s) for topic Foreign policy and sanctions; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:foreign-policy-and-sanctions:** `ok`. Processed 10/10 item(s) for topic Foreign policy and sanctions; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:justice-and-home-affairs:** `ok`. Processed 1/10 item(s) for topic Justice and home affairs; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:justice-and-home-affairs:** `ok`. Processed 25/25 item(s) for topic Justice and home affairs; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:justice-and-home-affairs:** `ok`. Processed 10/10 item(s) for topic Justice and home affairs; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:justice-and-home-affairs:** `ok`. Processed 10/10 item(s) for topic Justice and home affairs; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:justice-and-home-affairs:** `ok`. Processed 10/10 item(s) for topic Justice and home affairs; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:justice-and-home-affairs:** `ok`. Processed 20/20 item(s) for topic Justice and home affairs; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:justice-and-home-affairs:** `ok`. Processed 20/20 item(s) for topic Justice and home affairs; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:justice-and-home-affairs:** `ok`. Processed 15/15 item(s) for topic Justice and home affairs; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:justice-and-home-affairs:** `ok`. Processed 10/10 item(s) for topic Justice and home affairs; main candidates=0, new main=0, review=9 (numeric=0), new review=9, outside lookback=0; rejected items=0.
- **feed:erc_news:tax-and-competition:** `ok`. Processed 1/10 item(s) for topic Tax and competition; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:tax-and-competition:** `ok`. Processed 25/25 item(s) for topic Tax and competition; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:tax-and-competition:** `ok`. Processed 10/10 item(s) for topic Tax and competition; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:tax-and-competition:** `ok`. Processed 10/10 item(s) for topic Tax and competition; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:tax-and-competition:** `ok`. Processed 10/10 item(s) for topic Tax and competition; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:tax-and-competition:** `ok`. Processed 20/20 item(s) for topic Tax and competition; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:tax-and-competition:** `ok`. Processed 20/20 item(s) for topic Tax and competition; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:tax-and-competition:** `ok`. Processed 15/15 item(s) for topic Tax and competition; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:tax-and-competition:** `ok`. Processed 10/10 item(s) for topic Tax and competition; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:transport-and-infrastructure:** `ok`. Processed 1/10 item(s) for topic Transport and infrastructure; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:transport-and-infrastructure:** `ok`. Processed 25/25 item(s) for topic Transport and infrastructure; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:transport-and-infrastructure:** `ok`. Processed 10/10 item(s) for topic Transport and infrastructure; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:transport-and-infrastructure:** `ok`. Processed 10/10 item(s) for topic Transport and infrastructure; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:transport-and-infrastructure:** `ok`. Processed 10/10 item(s) for topic Transport and infrastructure; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:transport-and-infrastructure:** `ok`. Processed 20/20 item(s) for topic Transport and infrastructure; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:transport-and-infrastructure:** `ok`. Processed 20/20 item(s) for topic Transport and infrastructure; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:transport-and-infrastructure:** `ok`. Processed 15/15 item(s) for topic Transport and infrastructure; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:transport-and-infrastructure:** `ok`. Processed 10/10 item(s) for topic Transport and infrastructure; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:environment-and-circular-economy:** `ok`. Processed 1/10 item(s) for topic Environment and circular economy; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:environment-and-circular-economy:** `ok`. Processed 25/25 item(s) for topic Environment and circular economy; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:environment-and-circular-economy:** `ok`. Processed 10/10 item(s) for topic Environment and circular economy; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:environment-and-circular-economy:** `ok`. Processed 10/10 item(s) for topic Environment and circular economy; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:environment-and-circular-economy:** `ok`. Processed 10/10 item(s) for topic Environment and circular economy; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:environment-and-circular-economy:** `ok`. Processed 20/20 item(s) for topic Environment and circular economy; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:environment-and-circular-economy:** `ok`. Processed 20/20 item(s) for topic Environment and circular economy; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:environment-and-circular-economy:** `ok`. Processed 15/15 item(s) for topic Environment and circular economy; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:environment-and-circular-economy:** `ok`. Processed 10/10 item(s) for topic Environment and circular economy; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:education-and-youth:** `ok`. Processed 1/10 item(s) for topic Education and youth; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:education-and-youth:** `ok`. Processed 25/25 item(s) for topic Education and youth; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:education-and-youth:** `ok`. Processed 10/10 item(s) for topic Education and youth; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:education-and-youth:** `ok`. Processed 10/10 item(s) for topic Education and youth; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:education-and-youth:** `ok`. Processed 10/10 item(s) for topic Education and youth; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:education-and-youth:** `ok`. Processed 20/20 item(s) for topic Education and youth; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:education-and-youth:** `ok`. Processed 20/20 item(s) for topic Education and youth; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:education-and-youth:** `ok`. Processed 15/15 item(s) for topic Education and youth; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:education-and-youth:** `ok`. Processed 10/10 item(s) for topic Education and youth; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:eu-institutions-and-citizens:** `ok`. Processed 1/10 item(s) for topic EU institutions and citizens; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:eu-institutions-and-citizens:** `ok`. Processed 25/25 item(s) for topic EU institutions and citizens; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:eu-institutions-and-citizens:** `ok`. Processed 10/10 item(s) for topic EU institutions and citizens; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:eu-institutions-and-citizens:** `ok`. Processed 10/10 item(s) for topic EU institutions and citizens; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:eu-institutions-and-citizens:** `ok`. Processed 10/10 item(s) for topic EU institutions and citizens; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:eu-institutions-and-citizens:** `ok`. Processed 20/20 item(s) for topic EU institutions and citizens; main candidates=1, new main=1, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:eu-institutions-and-citizens:** `ok`. Processed 20/20 item(s) for topic EU institutions and citizens; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:eu-institutions-and-citizens:** `ok`. Processed 15/15 item(s) for topic EU institutions and citizens; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:eu-institutions-and-citizens:** `ok`. Processed 10/10 item(s) for topic EU institutions and citizens; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:consumer-rights:** `ok`. Processed 1/10 item(s) for topic Consumer rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:consumer-rights:** `ok`. Processed 25/25 item(s) for topic Consumer rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:consumer-rights:** `ok`. Processed 10/10 item(s) for topic Consumer rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:consumer-rights:** `ok`. Processed 10/10 item(s) for topic Consumer rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:consumer-rights:** `ok`. Processed 10/10 item(s) for topic Consumer rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:consumer-rights:** `ok`. Processed 20/20 item(s) for topic Consumer rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:consumer-rights:** `ok`. Processed 20/20 item(s) for topic Consumer rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:consumer-rights:** `ok`. Processed 15/15 item(s) for topic Consumer rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:consumer-rights:** `ok`. Processed 10/10 item(s) for topic Consumer rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:data-protection-and-fundamental-rights:** `ok`. Processed 1/10 item(s) for topic Data protection and fundamental rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:data-protection-and-fundamental-rights:** `ok`. Processed 25/25 item(s) for topic Data protection and fundamental rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:data-protection-and-fundamental-rights:** `ok`. Processed 10/10 item(s) for topic Data protection and fundamental rights; main candidates=3, new main=3, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:data-protection-and-fundamental-rights:** `ok`. Processed 10/10 item(s) for topic Data protection and fundamental rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:data-protection-and-fundamental-rights:** `ok`. Processed 10/10 item(s) for topic Data protection and fundamental rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:data-protection-and-fundamental-rights:** `ok`. Processed 20/20 item(s) for topic Data protection and fundamental rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:data-protection-and-fundamental-rights:** `ok`. Processed 20/20 item(s) for topic Data protection and fundamental rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:data-protection-and-fundamental-rights:** `ok`. Processed 15/15 item(s) for topic Data protection and fundamental rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:data-protection-and-fundamental-rights:** `ok`. Processed 10/10 item(s) for topic Data protection and fundamental rights; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:media-and-culture:** `ok`. Processed 1/10 item(s) for topic Media and culture; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:media-and-culture:** `ok`. Processed 25/25 item(s) for topic Media and culture; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:media-and-culture:** `ok`. Processed 10/10 item(s) for topic Media and culture; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:media-and-culture:** `ok`. Processed 10/10 item(s) for topic Media and culture; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:media-and-culture:** `ok`. Processed 10/10 item(s) for topic Media and culture; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:media-and-culture:** `ok`. Processed 20/20 item(s) for topic Media and culture; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:media-and-culture:** `ok`. Processed 20/20 item(s) for topic Media and culture; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:media-and-culture:** `ok`. Processed 15/15 item(s) for topic Media and culture; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:media-and-culture:** `ok`. Processed 10/10 item(s) for topic Media and culture; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:civil-protection-and-preparedness:** `ok`. Processed 1/10 item(s) for topic Civil protection and preparedness; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:civil-protection-and-preparedness:** `ok`. Processed 25/25 item(s) for topic Civil protection and preparedness; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:civil-protection-and-preparedness:** `ok`. Processed 10/10 item(s) for topic Civil protection and preparedness; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:civil-protection-and-preparedness:** `ok`. Processed 10/10 item(s) for topic Civil protection and preparedness; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:civil-protection-and-preparedness:** `ok`. Processed 10/10 item(s) for topic Civil protection and preparedness; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:civil-protection-and-preparedness:** `ok`. Processed 20/20 item(s) for topic Civil protection and preparedness; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:civil-protection-and-preparedness:** `ok`. Processed 20/20 item(s) for topic Civil protection and preparedness; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:civil-protection-and-preparedness:** `ok`. Processed 15/15 item(s) for topic Civil protection and preparedness; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:civil-protection-and-preparedness:** `ok`. Processed 10/10 item(s) for topic Civil protection and preparedness; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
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
- **feed:europol_news:security:** `ok`. Processed 10/10 item(s) for topic Security; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:money-and-budget:** `ok`. Processed 1/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:money-and-budget:** `ok`. Processed 25/25 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=2, new main=0, review=2 (numeric=2), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:money-and-budget:** `ok`. Processed 20/20 item(s) for topic Money and budget; main candidates=1, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:money-and-budget:** `ok`. Processed 20/20 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:money-and-budget:** `ok`. Processed 15/15 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:money-and-budget:** `ok`. Processed 10/10 item(s) for topic Money and budget; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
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
- **feed:europol_news:research:** `ok`. Processed 10/10 item(s) for topic Research; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:erc_news:research-and-foresight:** `ok`. Processed 1/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **openalex:research_foresight:** `ok`. OpenAlex reported 2593 candidate(s) across 2 date slice(s); fetched 2593 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 2593/2593 work(s); main candidates=59, new main=0, review=218 (numeric=4), new review=0, rejected=2320.
- **feed:eea_press:research-and-foresight:** `ok`. Processed 25/25 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:research-and-foresight:** `ok`. Processed 20/20 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:research-and-foresight:** `ok`. Processed 20/20 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:research-and-foresight:** `ok`. Processed 15/15 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:research-and-foresight:** `ok`. Processed 10/10 item(s) for topic Research and foresight; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **openalex:industry_policy:** `ok`. OpenAlex reported 139 candidate(s) across 1 date slice(s); fetched 139 unique work(s) with per_page=100 and max_pages=20 per slice. Processed 139/139 work(s); main candidates=17, new main=0, review=89 (numeric=1), new review=0, rejected=34.
- **feed:erc_news:industry:** `ok`. Processed 1/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=9; rejected items=0.
- **feed:eea_press:industry:** `ok`. Processed 25/25 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:edps_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:eu_osha_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:commission_presscorner:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:parliament_press:industry:** `ok`. Processed 20/20 item(s) for topic Industry; main candidates=1, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:council_press:industry:** `ok`. Processed 20/20 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:ecb_press:industry:** `ok`. Processed 15/15 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **feed:europol_news:industry:** `ok`. Processed 10/10 item(s) for topic Industry; main candidates=0, new main=0, review=0 (numeric=0), new review=0, outside lookback=0; rejected items=0.
- **cellar:** `disabled`. Documented REST/SPARQL/notification adapter included; disabled pending live endpoint validation and a reviewed Cellar-to-evidence mapper

## Rotation and time budget

- **Internal collection budget:** 20 minutes; **budget exhausted:** False; **elapsed:** 206.681 seconds.
- **Sources attempted:** erc_news, eea_press, edps_news, eu_osha_news, commission_presscorner, parliament_press, council_press, ecb_press, europol_news.
- **Sources NOT SCANNED:** none.
- **Topics attempted:** Digital, Energy and climate, Enlargement and external action, Democracy and rule of law, Migration and asylum, Jobs and social rights, Public health, Farming food and fisheries, Regions and cohesion, Trade and economic security, Foreign policy and sanctions, Justice and home affairs, Tax and competition, Transport and infrastructure, Environment and circular economy, Education and youth, EU institutions and citizens, Consumer rights, Data protection and fundamental rights, Media and culture, Civil protection and preparedness, Security, Money and budget, Research, Research and foresight, Industry.
- **Topics NOT SCANNED:** none.
- **Feed queries NOT SCANNED:** none.
- **OpenAlex queries NOT SCANNED:** none.
- **Next source cursor:** `eea_press`; **next topic cursor:** `Energy and climate`.
- There is no fixed source-count or topic-count cap. Fast runs attempt everything; slow runs save partial output and resume from the first unattempted item. **Deferred always means NOT SCANNED.**

## New main findings

### [EDPS publishes Opinion on proposed recast of the Frontex Regulation](<https://www.edps.europa.eu/press-publications/press-news/news/2026/edps-publishes-opinion-proposed-recast-frontex-regulation>)

- **Publisher:** European Data Protection Supervisor; **source ID:** `edps_news`.
- **Published:** 2026-12-21; **retrieved:** 2026-12-30T14:19:13Z.
- **Queries:** migration_asylum (Migration and asylum), data_protection_rights (Data protection and fundamental rights).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_title`; field: `title`; all required groups in this quote: `True`.**

> EDPS publishes Opinion on proposed recast of the Frontex Regulation

Matched phrase(s): Frontex. Quote SHA-256: `587ac046a2a9af6258fae37459fa60b82a6506418fb8588f6fb8b9dd55ab8f7a`; field SHA-256: `587ac046a2a9af6258fae37459fa60b82a6506418fb8588f6fb8b9dd55ab8f7a`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> EDPS publishes Opinion on proposed recast of the Frontex Regulation ileanjoh Mon, 12/21/2026 - 12:53 22 DEC 2026 The EDPS has published an Opinion on the European Commission's proposal for a Regulation on the European Border and Coast Guard (recast).

Matched phrase(s): Frontex. Quote SHA-256: `b95a3a267e1f8ac2c1c9b73f2d37073ea7b1e13004a4ed1447307c9d4fbf5d67`; field SHA-256: `bfa3615366ced668eaf653c34b543bdd51857b809337d9e2c0f3676134fd116b`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The Opinion acknowledges the need to strengthen the mandate of the European Border and Coast Guard Agency (Frontex) to ensure its operational effectiveness and capacity to protect the EU's external borders.

Matched phrase(s): European Border and Coast Guard Agency, Frontex. Quote SHA-256: `d11ffc031371f99cc6713a2fece0aaf61063fdcc39c4d20ab3e634a30d282e4e`; field SHA-256: `bfa3615366ced668eaf653c34b543bdd51857b809337d9e2c0f3676134fd116b`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> At the same time, it stresses that a stronger mandate must be accompanied by a clear and comprehensive legal framework that provides sufficient safeguards to protect fundamental rights.

Matched phrase(s): fundamental rights. Quote SHA-256: `d6b182a559f8fb462ba7903858be51162908a877d1723df908b9553ec09978c0`; field SHA-256: `bfa3615366ced668eaf653c34b543bdd51857b809337d9e2c0f3676134fd116b`.

### [EDPS publishes Exit Report on its first AI regulatory sandbox pilot project](<https://www.edps.europa.eu/press-publications/press-news/news/2026/edps-publishes-exit-report-its-first-ai-regulatory-sandbox-pilot-project>)

- **Publisher:** European Data Protection Supervisor; **source ID:** `edps_news`.
- **Published:** 2026-12-21; **retrieved:** 2026-12-30T14:19:13Z.
- **Queries:** data_protection_rights (Data protection and fundamental rights).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The report sets out findings on bias detection, risk management, human oversight, fundamental rights impact assessment and data protection.

Matched phrase(s): fundamental rights. Quote SHA-256: `c6b877ec8ce25aec04d38917c0bdea71a4e8dc9bd28cb62321fe3a63c4648d16`; field SHA-256: `9933793199fd721a20b0140e199e1fa5d063e5f1835e1d624a8670d50ed5923c`.

### [Guatemala: Council upholds restrictive measures for another year](<https://www.consilium.europa.eu/en/press/press-releases/2026/12/18/guatemala-council-upholds-restrictive-measures-for-another-year/>)

- **Publisher:** Council of the European Union; **source ID:** `council_press`.
- **Published:** 2026-12-18; **retrieved:** 2026-12-30T14:19:13Z.
- **Queries:** foreign_policy_sanctions (Foreign policy and sanctions).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The Council prolonged EU restrictive measures in view of the situation in Guatemala until 13 January 2028.

Matched phrase(s): EU restrictive measures. Quote SHA-256: `ae54c617d840a3294bf92c54b7b0949a170298cb723bf002c57c11624203df7b`; field SHA-256: `ae54c617d840a3294bf92c54b7b0949a170298cb723bf002c57c11624203df7b`.

### [Press release - 2026 Sakharov Prize honours the International Criminal Court and its officials](<https://www.europarl.europa.eu/news/en/press-room/20261210IPR49327/>)

- **Publisher:** European Parliament; **source ID:** `parliament_press`.
- **Published:** 2026-12-15; **retrieved:** 2026-12-30T14:19:13Z.
- **Queries:** institutions_citizens (EU institutions and citizens).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_title`; field: `title`; all required groups in this quote: `True`.**

> Press release - 2026 Sakharov Prize honours the International Criminal Court and its officials

Matched phrase(s): Sakharov Prize. Quote SHA-256: `d3058671286a38b33b30cc48d3bfb3e4f793f0b74e0f3dce835b5cbec89654cc`; field SHA-256: `d3058671286a38b33b30cc48d3bfb3e4f793f0b74e0f3dce835b5cbec89654cc`.

### [Data Protection Day 2027 - Protecting the vulnerable](<https://www.edps.europa.eu/press-publications/press-news/news/2026/data-protection-day-2027-protecting-vulnerable-0>)

- **Publisher:** European Data Protection Supervisor; **source ID:** `edps_news`.
- **Published:** 2026-12-07; **retrieved:** 2026-12-30T14:19:13Z.
- **Queries:** data_protection_rights (Data protection and fundamental rights).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> As AI and other digital technologies become part of everyday public and private life, measures meant to promote fairness, safety and security can also create new risks for privacy, autonomy and other fundamental rights.

Matched phrase(s): fundamental rights. Quote SHA-256: `abe6c98f35ea437ce4a252cea25476783728b8a760675b747f217ff270fa41a2`; field SHA-256: `26283ea63cd2823fef8de1584794761ecfa4439b46c61e7c96cc71603469cabd`.

## New review records

9 new review record(s). See [review.md](review.md) for exact evidence and quarantine reasons.
