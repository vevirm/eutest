# Validation guide

The offline tests establish code behavior against fixtures. They do **not** establish that a live feed, OpenAlex query, Cellar route, or downloaded publication works today.

## 1. Local preflight

Use Python 3.12 or newer:

```bash
python -m compileall -q eu_monitor scripts tests
python -m eu_monitor --validate-only
python -m unittest discover -s tests -v
```

Run the offline demo twice in the same directories:

```bash
rm -rf /tmp/eu-source-monitor-validation
python -m eu_monitor \
  --config-dir tests/fixtures/demo_config \
  --fixture-dir tests/fixtures \
  --data-dir /tmp/eu-source-monitor-validation/data \
  --output-dir /tmp/eu-source-monitor-validation/output \
  --now 2026-12-30T09:52:17Z

python -m eu_monitor \
  --config-dir tests/fixtures/demo_config \
  --fixture-dir tests/fixtures \
  --data-dir /tmp/eu-source-monitor-validation/data \
  --output-dir /tmp/eu-source-monitor-validation/output \
  --now 2026-12-30T09:52:17Z
```

Expected frozen first-run totals are **9 new main records and 31 new review records**. The second identical run must report zero new records. Inspect the Markdown and raw JSONL rather than relying only on the exit code.

Never copy `examples/demo-data/` into live `data/`: that would mix fixed test timestamps and replayed fixtures with real append-only history.

### Cumulative DOCX preflight

After either offline monitor run, execute:

```bash
python -m scripts.easy_read_docx \
  --data-dir /tmp/eu-source-monitor-validation/data \
  --output-dir /tmp/eu-source-monitor-validation/output \
  --now 2026-12-30T10:00:00Z
```

Inspect `eu-source-monitor-easy-read.docx` and `eu-source-monitor-easy-read.json` in that output directory. The frozen demo must list all **9 main** and **31 review** records. Rebuilding from unchanged inputs with the same `--now` must produce the same SHA-256 and must not duplicate records. The automated accumulation test then appends a synthetic second run and verifies that the first run's record IDs, the new record IDs, and the new **NOT SCANNED** status all remain visible. Never use that synthetic record in live data.

### Cumulative politics brief preflight

After either offline monitor run, execute:

```bash
python -m scripts.politics_brief \
  --data-dir /tmp/eu-source-monitor-validation/data \
  --output-dir /tmp/eu-source-monitor-validation/output \
  --now 2026-12-30T10:00:00Z
```

Inspect `eu-politics-brief.md` and `eu-politics-brief.json`. The frozen demo must list all **9 main** and **31 review** records, all earlier run history, and every non-ok status. Check that exact excerpts retain their source/metadata labels, abstract-only and cross-field records remain in review, and the “In plain language” labels add navigation rather than new facts. Rebuilding with unchanged inputs and the same `--now` must produce byte-identical output.

For a live run, compare both manifests' counts with the JSONL line counts, open the DOCX and brief, and confirm that earlier record IDs and earlier non-ok run history are still present. A green monitor does not remove the need to inspect disabled, deferred, partial, and failed statuses.

## 2. First GitHub Actions run

1. Extract the ZIP. Through **Add file → Upload files**, upload everything except `.github`, including the visible `github-workflows/` folder.
2. Through **Add file → Create new file**, enter `.github/workflows/monitor.yml`, copy the complete visible `github-workflows/monitor.yml` content into the editor, and commit. This creates the hidden folders.
3. Open `.github/workflows/`, choose **Add file → Upload files**, and upload the visible `github-workflows/test.yml` into that hidden folder as `.github/workflows/test.yml`.
4. Add `OPENALEX_API_KEY` under **Settings → Secrets and variables → Actions**. This is an OpenAlex credential, not a Mistral or other AI-service credential.
5. Allow the workflow to commit `data/` and `output/`, subject to your repository's branch-protection rules.
6. Open **Actions → EU source monitor → Run workflow**.
7. Read the run log, `output/latest.md`, `output/review.md`, `output/index.json`, `output/eu-source-monitor-easy-read.docx`, `output/eu-source-monitor-easy-read.json`, `output/eu-politics-brief.md`, and `output/eu-politics-brief.json` on the default branch.

Schedules are 00:20, 06:20, 12:20, and 18:20 UTC. GitHub can delay scheduled workflows. Manual dispatch is the correct first validation method.

The Actions job has a **25-minute hard timeout**. Collection has a **20-minute internal budget**, leaving about 5 minutes for preflight, output, state, and commit. There is no fixed source/topic batch cap: fast runs attempt everything in rotating order, while slow runs save partial output and resume from persistent ID cursors. After base collection, the official-page phase can attempt up to 2,000 current, historical, and discovered pages, round-robined across sources. Page, history, and discovery ceilings are work limits, not coverage guarantees. `deferred` and `skipped` content means **NOT SCANNED**. Budget exhaustion, page/history/discovery-cap omissions, failed pages, and evidence-limited matches make the run incomplete. The history ceiling selects newest eligible URLs first; older omissions are **NOT SCANNED**, so this is not a complete historical backfill. The monitor does not sleep or repeat fetches merely to fill 20 minutes; honest early completion is allowed.

The workflow runs compilation, config validation, and all **124 tests** before the monitor. It then rebuilds the cumulative easy-read DOCX and the separate cumulative politics brief after every monitor attempt. It commits full or partial `data/` and `output/` before returning a monitor, DOCX-generation, brief-generation, or commit failure, but refuses the commit if rotation recovery is incomplete or any data file exceeds 45 MiB. A red run can therefore still contain useful diagnostic output; do not treat committed partial output as complete. The monitor and both reading-aid builders make no LLM, Vibe, Mistral, or other AI-service calls.

Previous expansion [run #7](https://github.com/vevirm/eutest/actions/runs/52768412008/job/163326647185) attempted all 34 feed queries, 10 OpenAlex queries, 26 topics, and 9 enabled sources. Collection took 206.681 seconds and the overall job took about 3m52s. It added 6 main and 9 review records. That run used the previous version and **did not test official-page scanning**, so it is not validation of this coverage package.

The first live page run, [Actions run 527929333283](https://github.com/vevirm/eutest/actions/runs/527929333283/job/163410612397), attempted all 34 feed queries, 10 OpenAlex queries, 26 topics, and 9 enabled sources. Base collection took 339.354 seconds and the page phase took 217.872 seconds. The page phase attempted 234 pages: 171 read, 60 failed, 3 skipped, and 0 deferred. It added 101 review records and 234 inventory versions, with 122 discoveries and 6 saved/retry backlog tasks. No main findings were added. The run was intentionally incomplete and exited nonzero after saving output; this is not a green coverage guarantee. Its 50.61 MB active review file also triggered GitHub's large-file warning, which the new rotation and commit guards address.

The next live run must measure base and page-phase time separately and inspect all 26 topics. The base configuration has 244 collector tasks before disabled/run statuses: 234 feed tasks and the same 10 OpenAlex tasks. Page work can add up to 2,000 attempts and per-page statuses. Inspect attempted, read, skipped, failed, and deferred pages, plus inventory growth, discoveries, backlog, retries, cap omissions, evidence-limited matches, and per-host waits. The 20-minute collection budget is a maximum, not a target duration. Offline synthetic scale results are reported separately below and are not live collection or GitHub timing.

### Offline results for the discovery and storage update

- Final preflight compiled successfully, validated 14 sources and 34 queries, and passed all **124 tests**.
- The frozen demo produced 9 main and 31 review records, then zero new records on the identical second run. DOCX and brief rebuilds were byte-identical and contained every record ID and gap status.
- A recursive-discovery fixture read four pages and preserved discovery depths 1, 1, and 2. One eligible link beyond depth 2 was not attempted or inventoried; its page and the aggregate run were explicitly `incomplete` / **NOT SCANNED**.
- A rotation stress test preserved all **25,619 records**, their order, IDs, and encoded hashes. It rotated an existing **51,000,276-byte** active file and a second **39,998,032-byte** active file before a 22,711-byte append. The two gzip chunks were **5,273,184** and **4,136,015 bytes**. Twin runs were byte-identical, reopening changed nothing, both reading aids contained all 25,619 review records, and no data file exceeded 45 MiB. Synthetic input was bulk-loaded; this is not a production-fsync benchmark.
- A synthetic queue attempted **2,000 pages across all 9 enabled sources**, with 222 or 223 per source. All were read, with 2,000 inventory versions and 2,001 page/aggregate statuses. Simulated time was 222.1 seconds, including 122.1 seconds of per-host waiting; harness wall time was 3.738 seconds with bulk-loaded inventory and bulk-written statuses.
- A simulated one-minute deadline stopped a five-page queue after two attempts: one read, one partial, and three deferred. The run was incomplete and the remainder was **NOT SCANNED**.
- Output stress used **854 main records, 6,579 review records, 2,404 statuses, 2,003 feed-item versions, and 10 runs**. All 7,433 record IDs and all 68 gap-status IDs and details were present in both outputs. Repeated builds were byte-identical. The brief took 1.237 seconds and was 13,775,543 bytes; the DOCX took 1.516 seconds and was 542,569 bytes.

These are offline fixture and synthetic results, not live network, production-fsync, or GitHub timing.

### Offline results for the previous coverage package

- The previous coverage-package preflight compiled successfully, validated 14 sources and 34 queries, and passed all **119 tests**. Clean ZIP extraction and clean-update checks were repeated during that packaging.
- A synthetic queue attempted **2,000 pages across all 9 enabled sources**, with 222 or 223 page statuses per source. All 2,000 simulated HTML pages were read, 2,000 inventory versions were present, and 2,001 page/aggregate statuses were produced. The simulated clock advanced 222.1 seconds, including 122.1 seconds of per-host waiting. The harness wall time was 4.104 seconds with bulk-loaded inventory and bulk-written statuses. This is not live network, production-fsync, or GitHub timing.
- A simulated one-minute deadline stopped a five-page queue after two attempts: one page was read, one was partial, and three were deferred. The run was incomplete and the remainder was **NOT SCANNED**.
- A discovery check queued two same-host links but attempted only the parent at a one-page ceiling. Both discoveries and two deferred tasks remained in backlog. The next run attempted the three historical tasks and stored two page-review records. A third identical run added zero reviews and zero inventory versions; the inventory stayed at three versions.
- A separate two-URL history-ceiling test retained the two newest eligible unique URLs, reported the one older omitted URL and its sample, and marked the run incomplete / **NOT SCANNED**.
- Output stress used **854 main records, 6,579 review records, 2,404 statuses, 2,003 feed-item versions, and 10 runs**. The brief took 1.028 seconds and was 13,433,527 bytes; the DOCX took 1.274 seconds and was 542,362 bytes. All 7,433 record IDs and all 68 gap-status IDs and details were present in both outputs. Repeated builds were byte-identical.
- A synthetic worst-case matcher benchmark, where every query had its required groups somewhere in the page, took 0.957 seconds for 100,000 characters and 4.763 seconds for 500,000 characters across all 34 feed queries. This is CPU-only and not a network or runner guarantee.

These checks establish queue, deadline, accumulation, and rendering behavior against synthetic inputs. They do **not** establish live endpoint access, recall, precision, actual page yield, comprehensive coverage, or GitHub timing.

## 3. Collector-by-collector checks

For every enabled source, record:

- HTTP success, final HTTPS URL, response media type, byte count, and timeout behavior.
- Whether the response is the intended RSS/Atom feed, not an HTML challenge or unrelated XML.
- Feed/item rejections, missing or future dates, disallowed redirect/item hosts, and parsing errors.
- Number of candidates, main records, review records, and numeric reviews.
- Whether the item text is title/summary metadata or an exact excerpt from a separately fetched official HTML/XHTML page. Feed summaries and page excerpts are not represented as complete article text.
- For the page phase: current/history/discovered task counts, attempted/read/skipped/failed/deferred pages, body-only candidates, new review records, inventory versions, discovered links, saved backlog, retries, cap omissions, evidence-limited matches, and per-host waits.
- Whether round-robin ordering gave each enabled source real page work before the deadline or page ceiling.
- False positives in review and obvious false negatives found by manually checking recent official pages and same-host links.

`ok` means the collector or page task finished without a reported error, truncation, skip, cap omission, or evidence-limited match. It does not prove comprehensive coverage. `disabled` is a coverage gap. `deferred` and `skipped` mean **NOT SCANNED** and must never be counted as successful checks. `error`, `incomplete`, and `truncated` make the run incomplete; budget exhaustion, history- or discovery-cap omissions, and evidence-limited matches also make it incomplete even when some tasks finished successfully.

For a rotating run, inspect the **Rotation and time budget** and **Official-page deep scan** sections for attempted and deferred sources, topics, feed queries, OpenAlex queries, and pages, plus the next persistent cursors. A partial task is labeled `incomplete`, and its counts are partial. Open several `page_candidate_review` records and verify that each exact excerpt occurs on the marked official page and that the extraction/evidence label is accurate.

Response-level metadata failures and rejected feed items make a run incomplete. Item-level ambiguity normally goes to review instead. Check both the banner and per-collector statuses; a nonzero finding count does not cancel a failure.

### Currently disabled sources

Both ENISA candidates, Eurostat Euro-indicators, Eurostat statistics updates, and CORDIS are disabled. The ENISA endpoints returned 404 in GitHub Actions; the other routes remain unverified or intentionally out of scope. Do not enable them just to increase counts or bypass a challenge. First verify the exact endpoint and change the configuration to a supported `rss` or `atom` kind with narrow host allowlists. Update the validation note with what was actually inspected.

### Expansion-specific checks

The 18 new feed-only queries cover 18 additional subject areas and bring the register to 34 queries across 26 topics. Their official reference register in `config/queries.json` distinguishes full-page inspection, snippet-only inspection, blocked/unreadable pages, and 403 responses. These are terminology checks, not live feed validation. Blocked pages must not be retried through mirrors, proxies, or other bypasses.

On the first live coverage run:

- Confirm that every new topic is attempted or explicitly marked **NOT SCANNED**. Run #7 did not complete a comprehensive precision or missed-item audit.
- Measure actual base-collection and page-phase seconds and inspect rotation/deferred tasks against the 20-minute maximum.
- Sample main records from every new subject area and open their marked official URLs.
- Sample official-page review records from each source that produced them. Verify the exact excerpt, normalized-page hash, extraction scope, and review reason.
- Confirm that unmatched current feed items enter `data/feed-items.jsonl`, discovered no-match items are retained, and a repeated identical offline run adds no duplicate records or inventory versions.
- Inspect the review queue for acronym collisions, generic phrase matches, non-European context, abstract-only/cross-field matches, cross-sentence page matches, and body-only page matches.
- Inspect skipped pages, history- and discovery-cap omissions, evidence-limited matches, backlog, retries, and deferred samples. Do not describe them as covered.
- Manually check recent official pages and same-host links for obvious relevant items missed by the exact phrases or page discovery.
- Treat `tests/fixtures/politics_precision.json` and all page fixtures as synthetic regression material only, never as live evidence.

## 4. OpenAlex checks

For each OpenAlex-enabled query:

- Confirm authentication succeeds without printing the key.
- Inspect the request's `search.title_and_abstract`, date filters, `select`, page size, and page count in logs/diagnostics without exposing secrets.
- Compare each leaf date slice's reported candidate `count` with unique works fetched in `output/index.json` under `openalex_slices`. The delivered 100 × 20 settings allow 2,000 candidates per leaf slice inside the rolling 183-day window. Multi-day slices above that capacity split recursively into disjoint inclusive dates; a single-day overflow remains truncated. Confirm that leaf slices are contiguous and cover the full requested start/end dates without gaps or overlap, and compare their summed reported counts with total unique works fetched. `require_oa=false` includes OA and non-OA metadata, not restricted full text. Truncation, reported/fetched mismatches, and budget-deferred work must be visible.
- Treat `meta.timed_out=true`, malformed JSON, invalid work IDs, and response-level metadata errors as incomplete.
- Inspect titles, reconstructed-abstract snippets and errors, publication types, languages, dates, retraction/pulled flags, OA metadata, metadata-only labels, and exact local phrase decisions.
- Look specifically for acronym collisions, datasets/software, abstract-only matches, cross-field matches, and non-European context.
- Check obvious relevant works missing because of exact wording, language, date bounds, OA filtering, or page caps.

OpenAlex API matching is only candidate recall. Local exact matching decides inclusion. A main OpenAlex record still does not imply publisher full text was read.

## 5. Quote, hash, and number audits

Pick several main records and independently open their marked source URLs. Confirm that:

- The quote really occurs in the marked normalized field.
- The field label and evidence scope are accurate.
- The source/publisher/repository labels are not exaggerated.
- Every required phrase group occurs in the required sentence/title scope.
- European context is explicit for OpenAlex main records.
- Metadata-only links are not described as downloaded or read.

Recompute quote and field hashes offline using the example in [`EVIDENCE.md`](EVIDENCE.md#stored-audit-material). Also run the test suite, which includes substring and hash verification.

For numbers, follow each numeric review's `parent_record_id` to the parent evidence. Check the raw value, decimal separator, scale, unit, geography, reference/comparison periods, and sentence. Do not resolve multiple geographies, `respectively`, missing periods, or change direction by guessing. No derived indicator should appear unless separately reviewed and implemented; the current monitor calculates none.

## 6. Cellar validation is separate

Use `scripts/cellar_access.py --dry-run` first. Then explicitly opt in to one live resource, notification page, or short read-only SPARQL request as described in [`ACCESS.md`](ACCESS.md).

Record HTTPS/redirect behavior, actual media type, byte/hash sidecars, notification `moreEntries`, rejected items, and SPARQL result semantics. Cellar documentation examples using HTTP are not a reason to downgrade the adapter.

Cellar remains outside the main evidence pipeline until a reviewed mapper exists. Enabling it without one must produce an incomplete run, not apparent Cellar coverage.

## 7. Validation log template

Copy this into a local validation note or a GitHub issue. Do not paste secrets or sensitive response headers.

```markdown
# Live validation log

- Repository commit:
- GitHub Actions run URL:
- Started/finished (UTC):
- OpenAlex key present (yes/no, not the value):
- Overall status:

| Collector/query | Endpoint result | Candidates | Main | Review | Truncated/error | Inspected by | Date |
| --- | --- | ---: | ---: | ---: | --- | --- | --- |
| example | pending | 0 | 0 | 0 | pending | name | YYYY-MM-DD |

## False positives inspected
- Record ID:
- Reason and decision:

## False negatives found manually
- Source URL:
- Missing phrase/date/page/OA reason:

## Numeric audits
- Parent record ID:
- Decision and unresolved ambiguity:

## Access downloads
- Work/Cellar identifier:
- URL and final URL:
- SHA-256 sidecar:
- Media type and license inspected:

## Changes made
- Config/code change:
- Tests added:
- New validation result:
```

## 8. Ongoing review

Review a sample after every configuration change and periodically thereafter. Re-check disabled sources, deferred/not-scanned tasks, truncated queries, failed collectors, persisted rotation cursors, new acronym collisions, and changed publisher feeds. Append contrary or failed-run evidence rather than silently deleting it. A quiet or green run is not proof that nothing relevant happened.
