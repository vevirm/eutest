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

The Actions job has a **25-minute hard timeout**. Collection has a **20-minute internal budget**, leaving about 5 minutes for preflight, output, state, and commit. There is no fixed source/topic batch cap: fast runs attempt everything in rotating order, while slow runs save partial output and resume from persistent ID cursors. `deferred` means **NOT SCANNED**. Budget exhaustion makes the run incomplete.

The workflow runs compilation, config validation, and all **95 tests** before the monitor. It then rebuilds the cumulative easy-read DOCX and the separate cumulative politics brief after every monitor attempt. It commits full or partial `data/` and `output/` before returning a monitor, DOCX-generation, brief-generation, or commit failure. A red run can therefore still contain useful diagnostic output; do not treat committed partial output as complete. The monitor and both reading-aid builders make no LLM, Vibe, Mistral, or other AI-service calls.

The first expansion run must also measure actual collection time and inspect all 26 topics. The configuration grows from 82 to 244 collector tasks before disabled/run statuses: 72 to 234 feed tasks, with the same 10 OpenAlex tasks. Offline synthetic output stress at 854 main records, 6,577 review records, 390 statuses, and five runs took about 5 to 6 seconds combined for both builders in this environment. That is not a live collection timing or a GitHub runner guarantee. The 20-minute collection budget is a maximum, not a target duration.

## 3. Collector-by-collector checks

For every enabled source, record:

- HTTP success, final HTTPS URL, response media type, byte count, and timeout behavior.
- Whether the response is the intended RSS/Atom feed, not an HTML challenge or unrelated XML.
- Feed/item rejections, missing or future dates, disallowed redirect/item hosts, and parsing errors.
- Number of candidates, main records, review records, and numeric reviews.
- Whether the item text is title/summary metadata or actual full text. The current feed collector does not fetch full article pages.
- False positives in review and obvious false negatives found by manually checking recent official pages.

`ok` means the collector task finished without a reported error or truncation. It does not prove comprehensive coverage. `disabled` is a coverage gap. `deferred` means **NOT SCANNED** and must never be counted as a successful check. `error`, `incomplete`, and `truncated` make the run incomplete; budget exhaustion also makes it incomplete even when some tasks finished successfully.

For a rotating run, inspect the **Rotation and time budget** section for attempted and deferred sources, topics, feed queries, and OpenAlex queries, plus the next persistent cursors. A partial task is labeled `incomplete`, and its counts are partial.

Response-level metadata failures and rejected feed items make a run incomplete. Item-level ambiguity normally goes to review instead. Check both the banner and per-collector statuses; a nonzero finding count does not cancel a failure.

### Currently disabled sources

Both ENISA candidates, Eurostat Euro-indicators, Eurostat statistics updates, and CORDIS are disabled. The ENISA endpoints returned 404 in GitHub Actions; the other routes remain unverified or intentionally out of scope. Do not enable them just to increase counts or bypass a challenge. First verify the exact endpoint and change the configuration to a supported `rss` or `atom` kind with narrow host allowlists. Update the validation note with what was actually inspected.

### Expansion-specific checks

The 18 new feed-only queries cover 18 additional subject areas and bring the register to 34 queries across 26 topics. Their official reference register in `config/queries.json` distinguishes full-page inspection, snippet-only inspection, blocked/unreadable pages, and 403 responses. These are terminology checks, not live feed validation. Blocked pages must not be retried through mirrors, proxies, or other bypasses.

On the first live expansion run:

- Confirm that every new topic is attempted or explicitly marked **NOT SCANNED**.
- Measure actual collection seconds and inspect rotation/deferred tasks against the 20-minute maximum.
- Sample main records from every new subject area and open their marked official URLs.
- Inspect the review queue for acronym collisions, generic phrase matches, non-European context, and abstract-only/cross-field matches.
- Manually check recent official pages for obvious relevant items missed by the exact phrases.
- Treat `tests/fixtures/politics_precision.json` as synthetic regression material only, never as live evidence.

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
