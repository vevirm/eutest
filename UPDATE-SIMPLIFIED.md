# Simplified monitor update

## What changed

Recursive article-link crawling has been removed. The page scanner now reads only:

1. URLs supplied by the enabled official feeds.
2. Direct feed URLs already present in append-only history.

It no longer extracts article links, creates discovery tasks, follows depth levels, or maintains an active discovery backlog. Crawler-era records remain unchanged in append-only history and are excluded from future page tasks. The old active backlog is retained in `data/state.json` under `legacy_discovered_backlog_excluded`.

The nine enabled official feeds, 34 queries across 26 topics, 10 OpenAlex queries, 183-day lookback, four schedules, 20-minute collection maximum, 25-minute workflow timeout, evidence rules, numeric quarantine, and storage rotation are unchanged.

A complete run now means this simplified scope finished. It does not claim coverage of linked-only pages. The run output keeps a `deep_scan_discovery` status of `disabled` so this boundary remains visible. Feed or page access failures still make the run incomplete.

## Update an existing GitHub repository

Use `EU-source-monitor-SIMPLIFIED-update.zip`, not the full new-repository ZIP. The update ZIP contains only the files listed below. It contains no evidence JSONL, live output, examples, secrets, or workflow files.

1. Download and extract the update ZIP.
2. In the repository, choose **Add file → Upload files**.
3. Upload the extracted `eu-source-monitor` folder contents while preserving its folder structure. GitHub's folder drag-and-drop preserves the paths.
4. Check that `config/settings.json`, the files under `eu_monitor/` and `tests/`, and the documentation files are the only changes.
5. Commit the update.
6. Open **Actions → EU source monitor → Run workflow** and choose **Run workflow**.
7. Inspect `output/latest.md` and `output/index.json`. Confirm that the page scope says current feed URLs and direct feed-history URLs only, and that `deep_scan_discovery` is `disabled`.

Do not upload or replace `data/findings.jsonl`, `data/review.jsonl`, `data/feed-items.jsonl`, `data/source-status.jsonl`, `data/state.json`, compressed history, or live output. Do not delete history to make the run green.

No workflow update is needed. The visible and hidden workflow files are byte-identical to the previous package. `config/sources.json`, `config/queries.json`, and `config/promotions.json` are also unchanged.

## Files in the targeted update

- `UPDATE-SIMPLIFIED.md`
- `README.md`
- `config/settings.json`
- `data/README.md`
- `docs/ACCESS.md`
- `docs/EVIDENCE.md`
- `docs/QUERY_GUIDE.md`
- `docs/VALIDATION.md`
- `eu_monitor/config.py`
- `eu_monitor/deep_scan.py`
- `eu_monitor/digest.py`
- `eu_monitor/easy_read.py`
- `eu_monitor/feeds.py`
- `eu_monitor/politics_brief.py`
- `eu_monitor/rotating.py`
- `output/README.md`
- `tests/test_config_storage.py`
- `tests/test_deep_scan.py`

## What to expect

The simplified package passes 120 offline tests and clean full/update installation checks. Live GitHub effectiveness is still unproven until you run it. Official 403 responses, thin pages, oversized responses, timeouts, and other access failures remain explicit coverage gaps. The monitor does not bypass them.

If the run is red, inspect the committed output before changing code. A red run can still contain valid committed evidence. Do not respond by deleting history, disabling failed sources silently, or treating navigation, media, search, and download links as articles.
