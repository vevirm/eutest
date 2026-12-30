# Validation guide

The offline tests establish code behavior against fixtures. They do **not** establish that a live feed, OpenAlex query, Cellar route, or downloaded publication works today.

## 1. Local preflight

Use Python 3.12 or newer. Install the pinned PDF parser before running the complete suite:

```bash
python -m pip install --disable-pip-version-check -r requirements.txt
python -c "from importlib.metadata import version; assert version('pypdf') == '7.4.2'"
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
7. Read the run log, `output/latest.md`, `output/review.md`, `output/index.json`, `output/eu-source-monitor-easy-read.docx`, `output/eu-source-monitor-easy-read.json`, `output/eu-politics-brief.md`, and `output/eu-politics-brief.json` on the default branch. Confirm that the pinned parser installed and all 147 tests ran without the three local dependency skips.
8. Open the two direct-feed ECB PDF URLs listed in [`SOURCES.md`](SOURCES.md) and find their per-URL statuses. Inspect `pdf_documents_read`, `pdf_documents_failed`, `pdf_documents_partial`, `pdf_pages_read`, `pdf_bytes_read`, `pdf_content_stream_bytes`, and `pdf_parser_versions`. A readable PDF must show `Official PDF scanned`, `official_pdf_text`, `pypdf_page_text`, page counts, and normalized-text/source-binary hashes. A blocked, encrypted, malformed, oversized, thin, or image-only PDF must remain an explicit **NOT SCANNED** gap, not a silent skip or successful read.

Schedules are 00:20, 06:20, 12:20, and 18:20 UTC. GitHub can delay scheduled workflows. Manual dispatch is the correct first validation method.

The Actions job has a **25-minute hard timeout**. Collection has a **20-minute internal budget**, leaving about 5 minutes for preflight, output, state, and commit. There is no fixed source/topic batch cap: fast runs attempt everything in rotating order, while slow runs save partial output and resume from persistent ID cursors. After base collection, the official-document phase can attempt up to 2,000 current-feed and direct feed-history URLs, round-robined across sources. It reads explicit HTML/XHTML and `application/pdf` responses but does not follow links, so linked-only documents remain outside scope. HTML responses are capped at 8,000,000 bytes. PDFs use pinned `pypdf==7.4.2` and separate limits of 50,000,000 source bytes, 500 pages, 100,000,000 decompressed content-stream bytes, and 500,000 normalized-text characters. These are defensive work ceilings, not coverage guarantees or a guarantee against every parser resource-exhaustion case. `deferred` and `skipped` content means **NOT SCANNED**. Encrypted, malformed, oversized, thin, unreadable, and scanned/image-only PDFs are explicit failed gaps; no OCR or encryption bypass is attempted. Budget exhaustion, page/history-cap omissions, failed or skipped documents, and evidence-limited matches keep `coverage_status` and legacy `status` incomplete; by themselves they do not force a red job when execution completed. Missing or wrong-version pypdf is a configuration execution error and remains red. The history ceiling selects newest eligible direct feed URLs first; older omissions are **NOT SCANNED**, so this is not a complete historical backfill. The monitor does not sleep or repeat fetches merely to fill 20 minutes; honest early completion is allowed.

The workflow installs and verifies `pypdf==7.4.2`, then runs compilation, config validation, and all **147 tests** before the monitor. It then rebuilds the cumulative easy-read DOCX and the separate cumulative politics brief after every monitor attempt. It commits full or partial `data/` and `output/` before returning an execution, DOCX-generation, brief-generation, commit, or push failure, but refuses the commit if rotation recovery is incomplete or any data file exceeds 45 MiB. `execution_status: complete` with `coverage_status: incomplete` returns success from the monitor CLI, so Actions can be green while the report remains explicitly partial. Unexpected internal, configuration, storage, or output errors set `execution_status: error` or raise an unhandled exception and remain red. A committed partial output is not complete coverage. The monitor and both reading-aid builders make no LLM, Vibe, Mistral, or other AI-service calls.

Previous expansion [run #7](https://github.com/vevirm/eutest/actions/runs/52768412008/job/163326647185) attempted all 34 feed queries, 10 OpenAlex queries, 26 topics, and 9 enabled sources. Collection took 206.681 seconds and the overall job took about 3m52s. It added 6 main and 9 review records. That run used the previous version and **did not test official-page scanning**, so it is not validation of this coverage package.

The first live page run, [Actions run 527929333283](https://github.com/vevirm/eutest/actions/runs/527929333283/job/163410612397), attempted all 34 feed queries, 10 OpenAlex queries, 26 topics, and 9 enabled sources. Base collection took 339.354 seconds and the page phase took 217.872 seconds. The page phase attempted 234 pages: 171 read, 60 failed, 3 skipped, and 0 deferred. It added 101 review records and 234 inventory versions, with 122 discoveries and 6 saved/retry backlog tasks. No main findings were added. The run was intentionally incomplete and exited nonzero after saving output; this is not a green coverage guarantee. Its 50.61 MB active review file also triggered GitHub's large-file warning, which the new rotation and commit guards address.

The simplified live run [Actions run 52813349405](https://github.com/vevirm/eutest/actions/runs/52813349405), run ID `20261230T182947Z`, passed all 120 tests and attempted all 9 enabled sources, 34 feed queries, 10 OpenAlex queries, and 26 topics. Its page phase attempted 112 current-feed tasks: 56 read, 54 failed, 2 skipped non-HTML, and 0 deferred. It wrote and committed output with zero new main and zero new review records, but the CLI exited 2 because legacy `status` was incomplete. That run diagnosed the exit-code bug; it did not validate the GREEN fix. See the [committed output](https://github.com/vevirm/eutest/tree/24d2886/output).

The GREEN baseline completed successfully in [Actions run #11](https://github.com/vevirm/eutest/actions/runs/52817465391/job/163494452176), in about 3m17s. Its [commit-specific report](https://raw.githubusercontent.com/vevirm/eutest/515799a/output/latest.md) recorded `execution_status: complete`, `coverage_status: incomplete`, 56 of 112 current-feed pages read, 54 failed, two direct-feed ECB PDFs skipped, zero deferred pages, and no new findings or review records. That run validated the execution/coverage exit-code fix, not PDF extraction.

The separate PDF update must be run manually against the existing repository history. Confirm that the pinned parser installs, all 147 tests run without the three local dependency skips, and the log still distinguishes `execution=complete` from `coverage=incomplete` when access gaps remain. Inspect all 26 topics, attempted/read/skipped/failed/deferred documents, both ECB PDF URLs, PDF counters and parser versions, inventory growth, legacy exclusions, history-cap omissions, evidence-limited matches, timing, and per-host waits. Confirm `execution_errors` is empty unless a real configuration/internal failure occurs, `deep_scan_discovery` is `disabled`, and no discovered URL is fetched. The base configuration has 244 collector tasks before disabled/run statuses: 234 feed tasks and the same 10 OpenAlex tasks. The 20-minute collection budget is a maximum, not a target duration.

### Offline results for the GREEN exit-code update

- Preflight compiled successfully, validated 14 sources and 34 queries, and passed all **127 tests**.
- Clean targeted-update application was byte-identical to the working tree and passed all **127 tests**. The targeted ZIP rebuild was deterministic.
- The frozen demo produced 9 main and 31 review records, then zero new records on the identical second run. DOCX and brief rebuilds were byte-identical and contained every record ID and gap status.
- Regression tests prove that finished execution with incomplete coverage returns exit code 0, while unexpected collector errors, missing runtime configuration, storage/output exceptions, and legacy error summaries still return exit code 2. Source HTTP 403 errors, deadlines, and decoding failures remain coverage errors rather than being hidden.

These were offline fixture and synthetic results before the GREEN live run. The exact GREEN update subsequently passed live Actions run #11, linked above. That live result does not validate this separate PDF update.

### Offline results for the PDF update

- Preflight compiled successfully, validated 14 sources and 34 queries, and ran **147 tests: 144 passed and three real-pypdf tests skipped** because the pinned dependency is unavailable in the build environment.
- Clean full-ZIP extraction and clean targeted application onto the GREEN baseline were byte-identical to the working tree. Each clean tree ran the same 147 tests with 144 passes and three dependency skips. Both ZIP builds were deterministic. The targeted update contains 23 files, including both hidden workflow copies and no live data or generated output except `output/README.md`.
- The frozen demo produced 9 main and 31 review records, then zero new records on the identical second run. All 40 record IDs and both gap-status IDs remained in the DOCX and brief, and repeated DOCX/brief builds were byte-identical.
- The real CLI regression still returned exit code 0 for finished execution with incomplete coverage while preserving `execution_status: complete`, `coverage_status: incomplete`, and visible **NOT SCANNED** output.
- The `pypdf==7.4.2` release and constructor options were checked against [PyPI metadata](https://pypi.org/pypi/pypdf/7.4.2/json) and the [pinned parser source](https://raw.githubusercontent.com/py-pdf/pypdf/7.4.2/pypdf/_reader.py). This is not a substitute for running the parser. Real generated-PDF integration and live ECB extraction remain Actions-pending.

These are offline fixture, synthetic, and package-integrity results, not live network, real-parser, production-fsync, or GitHub timing results. The companion validation JSON records the exact final hashes and checks.

### Offline results for the previous simplified direct-page update

- Final preflight compiled successfully, validated 14 sources and 34 queries, and passed all **120 tests**.
- Clean full-ZIP extraction and clean targeted-update application were byte-identical to the working tree. Each clean tree passed all **120 tests**. Both ZIP builds were deterministic.
- The frozen demo produced 9 main and 31 review records, then zero new records on the identical second run. DOCX and brief rebuilds were byte-identical and contained every record ID and gap status.
- A regression fixture containing valid article links, an image, a PDF download, and a search URL attempted only the feed-supplied parent page. No link was fetched. A stale crawler cursor restarted safely at the valid queue. A legacy backlog entry was retained under an excluded state key and reported through a `disabled` discovery status.
- The storage-rotation implementation is unchanged from the previous package. The larger historical stress results below were not rerun with the removed crawler harness and are not live timing results.

These are offline fixture and synthetic results, not live network, production-fsync, or GitHub timing.

### Offline results for the previous coverage package

- The previous coverage-package preflight compiled successfully, validated 14 sources and 34 queries, and passed all **119 tests**. Clean ZIP extraction and clean-update checks were repeated during that packaging.
- A synthetic queue attempted **2,000 pages across all 9 enabled sources**, with 222 or 223 page statuses per source. All 2,000 simulated HTML pages were read, 2,000 inventory versions were present, and 2,001 page/aggregate statuses were produced. The simulated clock advanced 222.1 seconds, including 122.1 seconds of per-host waiting. The harness wall time was 4.104 seconds with bulk-loaded inventory and bulk-written statuses. This is not live network, production-fsync, or GitHub timing.
- A simulated one-minute deadline stopped a five-page queue after two attempts: one page was read, one was partial, and three were deferred. The run was incomplete and the remainder was **NOT SCANNED**.
- The previous version queued same-host links and maintained a retry backlog. That code path has been removed; this bullet is retained only as historical context, not as a current-package result.
- A separate two-URL history-ceiling test retained the two newest eligible unique URLs, reported the one older omitted URL and its sample, and marked the run incomplete / **NOT SCANNED**.
- Output stress used **854 main records, 6,579 review records, 2,404 statuses, 2,003 feed-item versions, and 10 runs**. The brief took 1.028 seconds and was 13,433,527 bytes; the DOCX took 1.274 seconds and was 542,362 bytes. All 7,433 record IDs and all 68 gap-status IDs and details were present in both outputs. Repeated builds were byte-identical.
- A synthetic worst-case matcher benchmark, where every query had its required groups somewhere in the page, took 0.957 seconds for 100,000 characters and 4.763 seconds for 500,000 characters across all 34 feed queries. This is CPU-only and not a network or runner guarantee.

These checks establish queue, deadline, accumulation, and rendering behavior against synthetic inputs. They do **not** establish live endpoint access, recall, precision, actual page yield, comprehensive coverage, or GitHub timing.

## 3. Collector-by-collector checks

For every enabled source, record:

- HTTP success, final HTTPS URL, response media type, byte count, and timeout behavior.
- Whether the feed response is the intended RSS/Atom feed, not an HTML challenge or unrelated XML.
- Feed/item rejections, missing or future dates, disallowed redirect/item hosts, and parsing errors.
- Number of candidates, main records, review records, and numeric reviews.
- Whether the item text is title/summary metadata, OpenAlex metadata, an exact official HTML/XHTML excerpt, or an exact direct-feed PDF excerpt. None of these labels means independent verification or automatic main-digest eligibility for document evidence.
- For the document phase: current/direct-history task counts, attempted/read/skipped/failed/deferred documents, body-only candidates, new review records, inventory versions, legacy exclusions, history-cap omissions, evidence-limited matches, and per-host waits.
- For PDFs: `pdf_documents_read`, `pdf_documents_failed`, `pdf_documents_partial`, `pdf_pages_read`, `pdf_bytes_read`, `pdf_content_stream_bytes`, and `pdf_parser_versions`, plus each PDF URL's page count and normalized-text/source-binary hashes. `read` means extraction and the configured query scan finished; `partial` means the deadline interrupted processing. PDF-specific failure counters begin once the response is identified as `application/pdf`; earlier network/HTTP failures remain in general failed-document counts.
- Whether round-robin ordering gave each enabled source real document work before the deadline or document ceiling.
- False positives in review and obvious false negatives found by manually checking recent official feed-supplied documents. Linked-only pages and PDFs are outside scope and were not checked by the monitor.

`ok` means the collector or document task finished without a reported error, truncation, skip, cap omission, or evidence-limited match. It does not prove comprehensive coverage. `disabled` is a coverage boundary, including disabled recursive discovery. `deferred` and `skipped` mean **NOT SCANNED** and must never be counted as successful checks. `error`, `incomplete`, and `truncated` keep coverage incomplete; budget exhaustion, direct-history-cap omissions, and evidence-limited matches also keep it incomplete even when some tasks finished successfully. These coverage gaps do not alone force Actions red when `execution_status` is complete. Missing or wrong-version pypdf and unexpected internal errors remain red. A complete simplified coverage result still does not claim linked-only coverage.

For a rotating run, inspect the **Rotation and time budget** and **Official-page deep scan** sections for attempted and deferred sources, topics, feed queries, OpenAlex queries, and documents, plus the next persistent cursors and PDF counters. A partial task is labeled `incomplete`, and its counts are partial. Open several `page_candidate_review` records and verify that each exact excerpt occurs on the marked official HTML page or PDF. Check the extraction/evidence label, normalized-text hash, review reason, and, for PDFs, parser version, page count, and source-binary hash.

Response-level metadata failures and rejected feed items keep coverage incomplete. Item-level ambiguity normally goes to review instead. Check both the banner and per-collector statuses; a nonzero finding count or green Actions job does not cancel a coverage gap.

### Currently disabled sources

Both ENISA candidates, Eurostat Euro-indicators, Eurostat statistics updates, and CORDIS are disabled. The ENISA endpoints returned 404 in GitHub Actions; the other routes remain unverified or intentionally out of scope. Do not enable them just to increase counts or bypass a challenge. First verify the exact endpoint and change the configuration to a supported `rss` or `atom` kind with narrow host allowlists. Update the validation note with what was actually inspected.

### Expansion-specific checks

The 18 new feed-only queries cover 18 additional subject areas and bring the register to 34 queries across 26 topics. Their official reference register in `config/queries.json` distinguishes full-page inspection, snippet-only inspection, blocked/unreadable pages, and 403 responses. These are terminology checks, not live feed validation. Blocked pages must not be retried through mirrors, proxies, or other bypasses.

On the first live coverage run:

- Confirm that every new topic is attempted or explicitly marked **NOT SCANNED**. Run #7 did not complete a comprehensive precision or missed-item audit.
- Measure actual base-collection and page-phase seconds and inspect rotation/deferred tasks against the 20-minute maximum.
- Sample main records from every new subject area and open their marked official URLs.
- Sample official HTML/XHTML and PDF review records from each source that produced them. Verify the exact excerpt, normalized-text hash, extraction scope, and review reason. For PDFs also verify parser version, page count, and source-binary hash.
- Confirm that unmatched current feed items enter `data/feed-items.jsonl`, legacy crawler-era records remain unchanged but excluded, and a repeated identical offline run adds no duplicate records or inventory versions.
- Inspect the review queue for acronym collisions, generic phrase matches, non-European context, abstract-only/cross-field matches, cross-sentence document matches, and body-only document matches.
- Inspect skipped or failed documents, PDF partials, direct-history-cap omissions, evidence-limited matches, legacy exclusions, and deferred samples. Do not describe them as covered.
- Manually check recent official feed items for obvious relevant items missed by the exact phrases. Linked-only HTML pages and PDFs are outside the simplified scope, so do not claim they were checked by the monitor.
- Treat `tests/fixtures/politics_precision.json`, generated PDF fixtures, and all page fixtures as synthetic regression material only, never as live evidence.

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

Recompute quote and field hashes offline using the example in [`EVIDENCE.md`](EVIDENCE.md#stored-audit-material). Also run the test suite, which includes substring and hash verification. For a PDF review record, use a lawful normal-browser or institutional copy, compare its source-binary SHA-256 with the record, and verify the exact excerpt against text extracted with the same pinned parser. Do not bypass encryption or other access controls to perform this audit.

For numbers, follow each numeric review's `parent_record_id` to the parent evidence. Check the raw value, decimal separator, scale, unit, geography, reference/comparison periods, and sentence. Do not resolve multiple geographies, `respectively`, missing periods, or change direction by guessing. No derived indicator should appear unless separately reviewed and implemented; the current monitor calculates none.

## 6. Cellar validation is separate

Use `scripts/cellar_access.py --dry-run` first. Then explicitly opt in to one live resource, notification page, or short read-only SPARQL request as described in [`ACCESS.md`](ACCESS.md).

Record HTTPS/redirect behavior, actual media type, byte/hash sidecars, notification `moreEntries`, rejected items, and SPARQL result semantics. Cellar documentation examples using HTTP are not a reason to downgrade the adapter.

Cellar remains outside the main evidence pipeline until a reviewed mapper exists. Enabling it without one records a configuration execution error and must produce a red job, not apparent Cellar coverage.

## 7. Validation log template

Copy this into a local validation note or a GitHub issue. Do not paste secrets or sensitive response headers.

```markdown
# Live validation log

- Repository commit:
- GitHub Actions run URL:
- Started/finished (UTC):
- OpenAlex key present (yes/no, not the value):
- Overall Actions result:
- Execution status:
- Coverage status and legacy status:
- Internal execution errors:
- PDF documents read/failed/partial:
- PDF pages/bytes/content-stream bytes read:
- PDF parser versions:
- ECB PDF per-URL statuses inspected:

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
