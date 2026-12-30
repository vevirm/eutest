# EU Source Monitor

A conservative, source-bound European politics and policy monitor for GitHub Actions. It scans official feed candidates, allowlisted official HTML/XHTML pages, PDFs supplied directly by those feeds or their direct history, and OpenAlex metadata four times per day. It stores exact evidence, separates uncertain matches and numbers into a review queue, and builds cumulative reading aids for a general reader.

> **No AI-written factual summaries.** The monitor does not call an LLM. Main findings contain exact normalized substrings from the marked feed field or OpenAlex metadata field. The separate reading brief uses exact excerpts and navigational plain-language labels only. It does not infer relevance, fill in missing context, or turn a metadata link into a claim that full text was read.

> **Validation status.** The GREEN execution/coverage fix passed 127 tests and completed successfully in [Actions run #11](https://github.com/vevirm/eutest/actions/runs/52817465391/job/163494452176), in about 3m17s. Its [commit-specific report](https://raw.githubusercontent.com/vevirm/eutest/515799a/output/latest.md) shows `execution_status: complete`, `coverage_status: incomplete`, 56 of 112 current-feed pages read, 54 failed, and two ECB PDFs skipped. That successful run is the baseline for this separate PDF update. The PDF suite contains 147 tests: 144 pass locally and three real-pypdf tests are skipped in the offline build environment because the pinned parser is unavailable there. Actions installs `pypdf==7.4.2` and runs all 147; real parser integration and live ECB PDF extraction remain pending until that workflow runs. Included examples are offline fixtures, not live current-awareness digests. Cellar is disabled in the main pipeline.

## What is included

- Four scheduled runs per day: **00:20, 06:20, 12:20, and 18:20 UTC**, plus manual dispatch.
- Nine enabled official-feed candidates and five disabled/unverified source candidates in `config/sources.json`. New endpoints remain subject to live validation.
- **34 exact query rules across 26 topics**: the original 16 queries plus 18 feed-only expansion queries for democracy/rule of law, migration/asylum, jobs/social rights, public health, agriculture/food/fisheries, regions/cohesion, trade/economic security, foreign policy/sanctions, justice/home affairs, tax/competition, transport/infrastructure, environment/circular economy, education/youth, institutions/citizens, consumer rights, data protection/rights, media/culture, and civil protection/preparedness.
- The original 16 query objects, all 10 OpenAlex-enabled queries, sources, schedules, 183-day lookback, 20-minute collection cap, and 25-minute job timeout are preserved. The query expansion adds official-feed candidate phrases only; it does not add new OpenAlex queries.
- OpenAlex title/abstract candidate search followed by local exact matching. API stemming does not decide inclusion.
- OA and non-OA OpenAlex metadata, including reconstructed abstracts, with every entry labeled metadata-only. The OpenAlex channel does not retrieve publisher full text.
- An append-only inventory of matched and unmatched feed items, plus legacy crawler-era records retained for audit, and a rotating official-document scanner for allowlisted HTTPS HTML/XHTML and direct-feed PDF URLs. Only current feed URLs and direct feed-history URLs become document tasks. PDF text is extracted with pinned `pypdf==7.4.2`, with byte, page, decompressed-content-stream, text, and deadline limits. The scanner round-robins sources, stores exact excerpts plus normalized-text and source-binary hashes rather than complete documents, and keeps every page/PDF match in review. Recursive link following is removed, so a PDF linked only from an HTML article is not discovered.
- Advertised locations and OpenAlex cached-content links labeled as metadata until an actual download is recorded.
- Documented EU Cellar REST, notification, and read-only SPARQL utilities, disabled by default pending live validation.
- Append-only JSONL evidence with deterministic gzip rotation at 40,000,000 bytes, complete chunk-plus-active readers, interrupted-rotation recovery, feed-item inventory, deduplication state, collector status, dated Markdown archives, and a separate quarantine file. The workflow refuses to commit unrecovered rotation staging or data files over 45 MiB.
- A cumulative easy-read DOCX and a separate cumulative EU politics reading brief, both rebuilt from complete history after every monitor attempt.
- **147 tests** covering the previous 127 regressions plus PDF headers, real parser integration, encrypted and scanned/image-only PDFs, malformed parser failures, missing or wrong-version parser configuration, byte/page/content-stream/text limits, deadlines, PDF-specific HTTP limits and Accept headers, evidence scope and binary hashes, renderer labels, non-PDF skips, and second-run deduplication. The offline build environment passes 144 and skips three real-pypdf tests because the dependency is unavailable; Actions installs the pin and runs all 147. Existing coverage includes false-positive fixtures, ambiguous numbers, secret redaction, execution-versus-coverage exit codes, source-fair rotation, proof that article links are not followed, legacy exclusion, cross-sentence review, evidence limits, compressed-history recovery, accumulation, workflow guards, and deterministic output.

## Runtime limit and persistent rotation

- The GitHub Actions **job timeout is 25 minutes**. The internal collection budget is **20 minutes maximum**, reserving about 5 minutes for preflight tests, output, state, and commit. It is not a required duration: a run can finish earlier. The internal cutoff is designed to finish and commit before GitHub's hard job limit.
- There is **no fixed 3-source or 4-topic cap**. A fast run can attempt all 9 enabled sources across all 26 topics: 234 feed tasks plus the unchanged 10 OpenAlex tasks, before disabled/run statuses. Feed and OpenAlex tasks are interleaved within each topic, and each feed is fetched at most once per run. More tasks can increase collection time; deferred work remains **NOT SCANNED**.
- After feed/OpenAlex collection, the official-document phase can attempt up to **2,000 document URLs** drawn from current feeds and up to **20,000 recent direct feed-history URLs** (newest eligible first). Older direct-history URLs above that ceiling are reported **NOT SCANNED**. Tasks are round-robined across sources. HTML/XHTML responses are capped at 8,000,000 bytes. PDFs have separate limits of 50,000,000 source bytes, 500 pages, 100,000,000 decompressed content-stream bytes, and the existing 500,000 normalized-text characters. Each host has a one-second start-to-start minimum. These are defensive work ceilings, not promises that every document will be read or that every parser resource-exhaustion case is prevented.
- ID-based source, topic, and page cursors persist in `data/state.json`. A provisional cursor advance is saved before collection so a hard stop cannot pin the same batch. A partial run resumes at the first unattempted item; after a full scan, the starting order rotates. Page cursors are checkpointed every 25 page attempts and at phase end.
- Active JSONL files rotate into verified deterministic gzip chunks before exceeding 40,000,000 bytes. Readers return every chunk oldest first and then the active file. Existing oversized active files rotate at startup, and staging files are recovered only after their hash and size match. This keeps GitHub pushes below the 50 MB warning threshold without Git LFS or deleting history.
- Deadline checks occur before collectors and during feed items, OpenAlex pages and works, official-document fetches, between PDF pages, and query matching. Network timeouts are capped by the remaining collection budget. The monitor does not sleep merely to fill 20 minutes; an honest early finish is allowed, and unattempted in-scope work is marked **NOT SCANNED**.
- `deferred` and `skipped` always mean **NOT SCANNED**, never a successful check. Budget exhaustion, failed or skipped documents, direct-history-cap omissions, and evidence-limited matches keep `status` and `coverage_status` `incomplete` while still saving partial evidence, output, and cursors. When execution itself finished, these coverage gaps alone do not make Actions red. Missing or wrong-version PDF parser configuration, unexpected internal, storage, or output errors set `execution_status: error` and still return exit code 2. GitHub's 25-minute limit remains the hard backstop.
- **Simplified scope:** recursive link discovery is disabled and reported as a `disabled` coverage boundary. `execution_status: complete` means the monitor finished; `coverage_status: complete` means no attempted collector reported a gap within the enabled feed, OpenAlex, current-document, and direct-history scope. Neither means that linked-only HTML pages or PDFs, or the whole EU web presence, were covered. Legacy discovered records remain in append-only history but are excluded from future page tasks.
- **No AI service or Mistral connection.** The collector makes no LLM, Vibe, or Mistral API calls and needs no AI API key. OpenAlex is a separate service, and its key is not a Mistral key. GitHub and OpenAlex have their own terms and limits.

## Upload and activate

**Existing GREEN repository:** follow [`UPDATE-PDF.md`](UPDATE-PDF.md) for the targeted 23-file update. Preserve all existing `data/` and generated `output/`; only `output/README.md` is safe to replace from `output/`. The full-repository steps below are for a new installation.

### 1. Upload everything except `.github`

Create a new GitHub repository. A private repository is a sensible starting point because the commit history will accumulate source metadata.

Extract the ZIP. In GitHub, choose **Add file → Upload files** and upload everything from the `eu-source-monitor` folder **except `.github`**. Include the visible `github-workflows/` folder, which contains reference copies of `monitor.yml` and `test.yml`.

Upload the root `requirements.txt` with the code. Both workflow copies install and verify `pypdf==7.4.2` before testing or monitoring; no manual Actions package setup is needed. A missing or different parser version is a configuration execution error, not a silent HTML-only fallback.

Do not upload `OPENALEX_API_KEY`, any `.env` file, or a Mistral/API key. No AI-service key is used by this monitor.

### 2. Create the hidden monitor workflow through GitHub

1. Choose **Add file → Create new file**.
2. In the filename field, enter exactly `.github/workflows/monitor.yml`. The slashes create the hidden folders.
3. Copy the complete contents of the visible `github-workflows/monitor.yml` into the editor and commit the file.

### 3. Upload `test.yml` into that hidden `workflows` folder

Open the newly created `.github/workflows/` folder. Choose **Add file → Upload files**, select `test.yml` from the extracted visible `github-workflows/` folder, and commit it into `.github/workflows/test.yml`. Confirm that both hidden workflow files are present and byte-match the visible reference copies. When updating an existing repository, upload `.github/workflows/monitor.yml` separately as well as `github-workflows/monitor.yml`; omitting the hidden copy previously caused consistency-test failures.

### 4. Add the OpenAlex secret

In GitHub, open **Settings → Secrets and variables → Actions → New repository secret**:

- **Name:** `OPENALEX_API_KEY`
- **Secret:** your OpenAlex key

OpenAlex documents either an `api_key` query parameter or `Authorization: Bearer KEY`. This project uses the header so the key is not written into query URLs. See the [official authentication documentation](https://docs.openalex.org/how-to-use-the-api/rate-limits-and-authentication). This is an OpenAlex credential, not a Mistral or other AI-service credential.

### 5. Enable Actions and run once manually

1. Enable Actions if GitHub asks you to do so.
2. Open **Actions → EU source monitor → Run workflow**.
3. Inspect the run log and then `output/latest.md`, `output/eu-politics-brief.md`, and `output/eu-source-monitor-easy-read.docx` on the default branch.
4. Treat the first run of this PDF package as a **live dependency, real-parser, endpoint, recall, precision, document-yield, timing, and exit-code validation run**. Confirm that the pinned parser installs, all 147 tests run without the three local dependency skips, and the two previously skipped ECB PDF URLs are either read with `Official PDF scanned` statuses or remain explicit **NOT SCANNED** gaps. Inspect `pdf_documents_read`, `pdf_documents_failed`, `pdf_documents_partial`, `pdf_pages_read`, `pdf_bytes_read`, `pdf_content_stream_bytes`, and `pdf_parser_versions`, plus each PDF URL's page count and binary hash. If a feed or in-scope document fails, a ceiling leaves work unattempted, the collection budget is exhausted, or a quote exceeds the storage limit, the expected report is `Execution: COMPLETE. Coverage: INCOMPLETE`, not a successful coverage claim. Coverage gaps alone do not make Actions red; missing/wrong parser configuration, other execution errors, and test, DOCX, brief, commit, or push failures still do. The separate `deep_scan_discovery` status remains `disabled`: linked-only HTML pages and PDFs are outside scope.

The workflow needs permission to push `data/` and `output/`. If your repository or organization restricts this, allow **Settings → Actions → General → Workflow permissions → Read and write permissions**, or adapt the workflow to your branch-protection rules. Scheduled workflows run from the default branch and GitHub can delay them.

### 6. Read the outputs

| Path | Purpose |
| --- | --- |
| `output/latest.md` | New main finding records, collector/page status, inventory, and links to review |
| `output/stockpile.md` | Full reading view of all stored main finding records |
| `output/review.md` | Ambiguous candidates, official HTML/XHTML and PDF extracts, and quarantined numbers, with reasons and exact evidence |
| `output/archive/` | Dated run digests, including partial runs |
| `output/index.json` | Machine-readable run summary, per-collector counts, per-document coverage, PDF counters, parser versions, and binary hashes |
| `output/eu-source-monitor-easy-read.docx` | Cumulative compact Word index of all stored main/review records and run coverage history |
| `output/eu-source-monitor-easy-read.json` | DOCX manifest with record counts, run IDs, and SHA-256 |
| `output/eu-politics-brief.md` | Cumulative extractive reading brief with every main/review record and coverage gap |
| `output/eu-politics-brief.json` | Brief manifest with counts, run IDs, byte size, and SHA-256 |
| `data/findings.jsonl` | Append-only main evidence records |
| `data/review.jsonl` | Append-only review evidence records, including official-document excerpts |
| `data/feed-items.jsonl` | Append-only matched and unmatched feed-item inventory, plus retained legacy crawler-era records |
| `data/source-status.jsonl` | Append-only collector and per-page status history |
| `data/state.json` | Deduplication state, persistent source/topic/page cursors, excluded legacy backlog audit data, and up to 200 compact run summaries |

`new_findings` and `new_review` count **records**, not unique publications. Several query or numeric records can refer to one source item. `execution_status` says whether the monitor finished without a configuration or unexpected internal error. `coverage_status` and the legacy `status` field say whether the attempted scope had failures, truncation, skips, deferrals, cap omissions, or evidence limits. Green Actions means execution and the output builders finished, not comprehensive coverage. `deferred` always means **NOT SCANNED**. `skipped` means an attempted response was not read because its media type was unsupported or PDF support was disabled; it keeps coverage incomplete. Encrypted, malformed, oversized, thin, and scanned/image-only PDFs are explicit failed **NOT SCANNED** coverage gaps. A missing or wrong-version parser is instead an execution error and remains red. PDF-specific counters begin once a response is identified as `application/pdf`; earlier network/HTTP failures remain in the general `failed_pages` count and per-URL statuses. Direct-history-cap omissions are **NOT SCANNED**; evidence-limited matches are **NOT STORED** as review records. Recursive discovery is separately `disabled`. Full per-run statuses remain in `output/index.json` and append-only `data/source-status.jsonl`; compact copies in `state.json` omit duplicated status arrays.

## Cumulative easy-read DOCX

After every monitor attempt, GitHub Actions rebuilds `output/eu-source-monitor-easy-read.docx` from the complete append-only JSONL history. Earlier main findings, review records, and run coverage gaps remain listed; new appends appear on the next build. There is no record cap and rebuilding does not duplicate unchanged records.

The Word document includes every main record with all stored exact quotes and hashes. Review records are listed compactly with their reasons and record IDs; complete review evidence stays in `data/review.jsonl` and `output/review.md`. Official HTML/XHTML and PDF reviews are labeled as automatically normalized exact-phrase extracts, including cross-sentence matches, not complete-document copies or automatic main findings. PDF entries also identify the parser version, page count, normalized-text hash, and source-binary hash; no OCR or encryption bypass is claimed. Every non-ok collector/page status remains in the run history, including **NOT SCANNED**, **PARTIAL**, **ERROR**, **SKIPPED**, and **DISABLED** gaps. The companion `output/eu-source-monitor-easy-read.json` manifest records inventory/page counts, latest deep-scan totals, run IDs, and the DOCX SHA-256.

To rebuild locally after a monitor run:

```bash
python -m scripts.easy_read_docx --data-dir data --output-dir output
```

The workflow commits the DOCX and manifest with `data/` and `output/`. A DOCX-generation failure makes the run red after the output commit step. The document is a compact cumulative index, not independent source verification or a guarantee of comprehensive coverage.

## Cumulative EU politics reading brief

After every monitor attempt, the workflow separately runs `python -m scripts.politics_brief --data-dir data --output-dir output`. This brief is **not** produced by `python -m eu_monitor` itself and is separate from the existing evidence digest.

The brief is an **extractive reading aid, not an AI-written summary**. It preserves every stored main and review record, earlier runs, and every non-ok coverage status. Exact normalized source/metadata excerpts are shown in blockquotes. “In plain language” labels only explain the topic, query, source, and date navigation; they add no facts. OpenAlex abstracts are labeled abstract metadata and official feed summaries are labeled feed summaries. Official HTML/XHTML and PDF entries are exact extracts from automatically normalized text, not complete-document copies. PDF evidence is labeled `official_pdf_text`, distinct from HTML `official_page_text`. Abstract-only, cross-field, cross-sentence, and official-document matches remain in review with their reasons. Inventory, legacy-discovery exclusion, skip, deferral, scope, and rate-limit totals are shown in the run summaries and manifest.

To rebuild locally after a monitor run:

```bash
python -m scripts.politics_brief --data-dir data --output-dir output
```

The outputs are `output/eu-politics-brief.md` and `output/eu-politics-brief.json`. Invalid JSONL or brief-generation failure is returned visibly after the output commit step. Identical inputs and a fixed `--now` produce identical bytes.

## Offline demo and tests

Python 3.12 or newer is recommended. The core collector and HTML fixtures use the Python standard library; direct-feed PDF extraction requires the pinned `pypdf==7.4.2` in `requirements.txt`. The suite contains **147 tests**. The offline build environment passes 144 and skips three real-parser tests because that dependency is unavailable; install the requirements to run all 147 locally. Production rotation, HTML/XHTML scanning, and direct-feed PDF scanning are enabled in `config/settings.json`; recursive link discovery remains removed. The frozen demo deliberately disables rotation, its deadline, and official-document scanning so its reproducible 9-main/31-review example remains unchanged.

```bash
python -m pip install --disable-pip-version-check -r requirements.txt
python -m compileall -q eu_monitor scripts tests
python -m eu_monitor --validate-only
python -m unittest discover -s tests -v

rm -rf /tmp/eu-source-monitor-demo
python -m eu_monitor \
  --config-dir tests/fixtures/demo_config \
  --fixture-dir tests/fixtures \
  --data-dir /tmp/eu-source-monitor-demo/data \
  --output-dir /tmp/eu-source-monitor-demo/output \
  --now 2026-12-30T09:52:17Z

python -m scripts.easy_read_docx \
  --data-dir /tmp/eu-source-monitor-demo/data \
  --output-dir /tmp/eu-source-monitor-demo/output \
  --now 2026-12-30T10:00:00Z

python -m scripts.politics_brief \
  --data-dir /tmp/eu-source-monitor-demo/data \
  --output-dir /tmp/eu-source-monitor-demo/output \
  --now 2026-12-30T10:00:00Z
```

Run the same monitor command again with the same data and output directories. The second monitor run must report zero new findings and zero new review records. Rebuild both reading aids after that second run; their record counts must remain unchanged.

A frozen demo is included at:

- [`examples/demo-output/latest.md`](examples/demo-output/latest.md)
- [`examples/demo-output/review.md`](examples/demo-output/review.md)
- [`examples/demo-output/stockpile.md`](examples/demo-output/stockpile.md)
- [`examples/demo-data/`](examples/demo-data/)

The frozen run has 9 main finding records and 31 review records. Its fixtures contain exact excerpts from previously inspected official pages and OpenAlex records, but they are deliberately replayed offline. They are not evidence of what is new today.

## Evidence rules in one minute

- **Official feeds:** every required phrase group must occur in one normalized sentence. Item URLs must be HTTPS and allowlisted. Missing/unparsed/future dates and incomplete evidence go to review.
- **Official HTML/XHTML:** only explicit HTML/XHTML responses on allowlisted HTTPS hosts are read. Main/article scope is preferred when detectable. Body-only and cross-sentence exact-phrase matches always remain in review with no numeric promotion. Complete page text is not copied into JSONL. No links are followed. Unsupported media, missing-media-type, failed, deferred, and direct-history-cap-omitted work is explicitly not scanned. Overlong evidence that cannot be stored is labeled evidence-limited and makes the run incomplete.
- **Direct-feed PDFs:** explicit `application/pdf` responses on the same allowlisted current-feed/direct-history URLs are parsed with pinned pypdf. Page, byte, decompressed-content-stream, normalized-text, and deadline limits apply. Evidence is labeled `official_pdf_text` and stores exact normalized excerpts, page/parser metadata, normalized-text hash, and source-binary hash, not the complete PDF. Encrypted, malformed, oversized, thin, and scanned/image-only PDFs remain **NOT SCANNED**. OCR, password/encryption bypass, and discovery of PDFs linked only from HTML are not implemented.
- **OpenAlex:** OA and non-OA metadata are candidates, but main inclusion requires every group in the title plus explicit European context. Abstract-only or cross-field matches, datasets, software, data papers, retracted works, and pulled works go to review. Every entry is labeled metadata-only; the OpenAlex channel retrieves no publisher full text. Human promotions cannot bypass retraction, date, context, the configured OA rule, or exact-phrase rules.
- **Quotes:** HTML tags are removed, entities decoded once, and whitespace collapsed. PDF pages are extracted with pypdf, joined, and whitespace-collapsed without OCR or layout reconstruction. Each quote records its field, evidence scope, character span, field hash, quote hash, and substring verification against the normalized text. OpenAlex abstracts are reconstructed from the inverted index and labeled as metadata, not publisher full text. A cached exact-phrase prefilter only avoids unnecessary sentence work; the original exact matcher still decides every quote.
- **Numbers:** explicit unit scaling uses `Decimal`. A main numeric fact needs explicit geography and reference/comparison period. Multiple geographies, multiple periods, vague dates, `respectively`, conflicting price bases, and change-direction mapping go to review. No derived indicator is calculated.
- **Coverage failure:** fetch errors, rejected feed items, invalid metadata, truncated OpenAlex results, skipped pages, direct-history-cap omissions, and evidence-limited page matches keep the run visibly `incomplete`. When execution finished, these gaps alone do not make Actions red.
- **Execution failure:** missing runtime configuration, including missing or wrong-version pypdf, unexpected programming, storage, or output errors set `execution_status: error` and return exit code 2. Test, DOCX, brief, commit, and push failures also remain red. Item-level evidence ambiguity normally creates a review record instead.

See [`docs/EVIDENCE.md`](docs/EVIDENCE.md) for the precise rules and [`docs/QUERY_GUIDE.md`](docs/QUERY_GUIDE.md) for adding or testing phrases.

## Lawful publication access

The repository does not bypass paywalls, CAPTCHAs, logins, rate limits, bot controls, or PDF encryption. PDF OCR is not configured; a scanned/image-only PDF remains an explicit coverage gap.

```bash
# Inspect OpenAlex metadata and access routes; no full-text download
python scripts/openalex_access.py metadata W7250360099

# Download only an advertised OpenAlex cached PDF with recorded license metadata
python scripts/openalex_access.py download W7250360099

# Construct a Cellar request without network access
python scripts/cellar_access.py --dry-run resource celex 32014R0001

# Explicit live Cellar request only after endpoint validation
python scripts/cellar_access.py --enable-live resource celex 32014R0001
```

Downloads receive SHA-256 sidecars. GROBID XML is labeled machine-readable and is excluded from verbatim evidence unless a separate reviewed parser establishes exact provenance. Read [`docs/ACCESS.md`](docs/ACCESS.md) before using live access.

## Important limitations

- The 18 expansion queries have offline reference and synthetic precision checks, not live recall/precision validation. Each reference in `config/queries.json` records whether it was full-page inspected, snippet-only, blocked/unreadable, or returned 403. Blocked pages were not retried through mirrors or proxies. Inspect the first live review queue before trusting the expansion.
- Enabled does not mean live-verified. Check each source's `validation` note in `config/sources.json` and the collector banner after the first run.
- The rolling lookback is 183 days, approximating six calendar months. OpenAlex requests 100 candidates per page and up to 20 pages per leaf date slice (2,000 per slice). A multi-day slice reporting more than 2,000 candidates is split into disjoint smaller date ranges; a single day over that capacity remains **TRUNCATED**. Every leaf slice's reported/fetched counts are stored in `output/index.json`. The 20-minute budget can still leave work partial or **NOT SCANNED**. RSS feeds can omit older items without exposing a truncation flag, so the window is not a complete six-month backfill.
- Disabled Eurostat, CORDIS, and Cellar routes leave coverage gaps. Exact English phrases miss paraphrases, other languages, images, tables, scanned/image-only PDFs, linked-only documents, and text that automated extraction cannot isolate. Official-document scanning reads explicit HTML/XHTML and direct-feed PDF responses only; it does not execute JavaScript, follow article links, perform OCR, or bypass a challenge or PDF encryption.
- Earlier versions did not save every unmatched feed item. The simplified monitor uses current feeds and previously stored direct feed evidence; it cannot reconstruct items that were never saved. Crawler-era records remain preserved but do not build new page tasks.
- Document and direct-history caps, per-host waiting, timeouts, evidence limits, parser failures, and the 20-minute deadline can leave in-scope official documents unattempted, omitted, unread, or only partially scanned. The history ceiling is not a complete historical backfill. Round-robin source order improves fairness but does not prove comprehensive coverage. Inspection caps, omissions, legacy exclusions, PDF counters, and deferred samples remain visible in the run summary. Linked-only HTML pages and PDFs are outside the simplified scope.
- A source-bound quote verifies what the marked source or metadata record said, not whether the underlying claim is true. OpenAlex is an aggregator, and a repository name is not labeled as the publisher.
- Open-access and license fields are metadata, not legal advice. Check the actual source and license before reuse.
- Append-only history and dated archives grow over time. Active JSONL files rotate into verified compressed chunks at 40,000,000 bytes, but total history still grows. Review retention and repository size periodically; do not silently delete contrary or failed-run evidence.

## Documentation

- [`docs/EVIDENCE.md`](docs/EVIDENCE.md): inclusion, quarantine, hashes, storage, and deduplication
- [`docs/QUERY_GUIDE.md`](docs/QUERY_GUIDE.md): phrase groups, false positives, promotions, and query validation
- [`docs/SOURCES.md`](docs/SOURCES.md): source register and current validation notes
- [`docs/ACCESS.md`](docs/ACCESS.md): official-document limits, OpenAlex, open-access routes, Cellar REST/feeds/SPARQL
- [`docs/VALIDATION.md`](docs/VALIDATION.md): first-live-run checklist and validation log template
