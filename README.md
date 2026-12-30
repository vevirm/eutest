# EU Source Monitor

A conservative, source-bound European politics and policy monitor for GitHub Actions. It scans official feed candidates and OpenAlex metadata four times per day, stores exact evidence, separates uncertain matches and numbers into a review queue, and builds cumulative reading aids for a general reader.

> **No AI-written factual summaries.** The monitor does not call an LLM. Main findings contain exact normalized substrings from the marked feed field or OpenAlex metadata field. The separate reading brief uses exact excerpts and navigational plain-language labels only. It does not infer relevance, fill in missing context, or turn a metadata link into a claim that full text was read.

> **Validation status.** The 18-query expansion has offline phrase/reference checks, but its live recall, precision, endpoints, and collection time still require validation in your GitHub environment. Several older live feed endpoints and all live Cellar routes also remain subject to validation. The included example is an offline fixture run, not a live current-awareness digest. Cellar is disabled in the main pipeline.

## What is included

- Four scheduled runs per day: **00:20, 06:20, 12:20, and 18:20 UTC**, plus manual dispatch.
- Nine enabled official-feed candidates and five disabled/unverified source candidates in `config/sources.json`. New endpoints remain subject to live validation.
- **34 exact query rules across 26 topics**: the original 16 queries plus 18 feed-only expansion queries for democracy/rule of law, migration/asylum, jobs/social rights, public health, agriculture/food/fisheries, regions/cohesion, trade/economic security, foreign policy/sanctions, justice/home affairs, tax/competition, transport/infrastructure, environment/circular economy, education/youth, institutions/citizens, consumer rights, data protection/rights, media/culture, and civil protection/preparedness.
- The original 16 query objects, all 10 OpenAlex-enabled queries, sources, schedules, lookback, and collection settings are unchanged. The expansion adds official-feed candidate phrases only; it does not add new OpenAlex queries.
- OpenAlex title/abstract candidate search followed by local exact matching. API stemming does not decide inclusion.
- OA and non-OA OpenAlex metadata, including reconstructed abstracts, with every entry labeled metadata-only. Source-provided abstracts and official feed summaries can be read as labeled excerpts; no publisher full text is retrieved by the main pipeline.
- Advertised locations and OpenAlex cached-content links labeled as metadata until an actual download is recorded.
- Documented EU Cellar REST, notification, and read-only SPARQL utilities, disabled by default pending live validation.
- Append-only JSONL evidence, deduplication state, collector status, dated Markdown archives, and a separate quarantine file.
- A cumulative easy-read DOCX and a separate cumulative EU politics reading brief, both rebuilt from complete history after every monitor attempt.
- **95 offline tests** covering false-positive fixtures, ambiguous numbers, secret redaction, failed collectors, second-run deduplication, accumulation, and deterministic output.

## Runtime limit and persistent rotation

- The GitHub Actions **job timeout is 25 minutes**. The internal collection budget is **20 minutes maximum**, reserving about 5 minutes for preflight tests, output, state, and commit. It is not a required duration: a run can finish earlier. The internal cutoff is designed to finish and commit before GitHub's hard job limit.
- There is **no fixed 3-source or 4-topic cap**. A fast run can attempt all 9 enabled sources across all 26 topics: 234 feed tasks plus the unchanged 10 OpenAlex tasks, before disabled/run statuses. Feed and OpenAlex tasks are interleaved within each topic, and each feed is fetched at most once per run. More tasks can increase collection time; deferred work remains **NOT SCANNED**.
- ID-based source and topic cursors persist in `data/state.json`. A provisional cursor advance is saved before collection so a hard stop cannot pin the same batch. A partial run resumes at the first unattempted item; after a full scan, the starting order rotates.
- Deadline checks occur before collectors and during feed items, OpenAlex pages, and OpenAlex works. Network timeouts are capped by the remaining collection budget.
- `deferred` always means **NOT SCANNED**, never a successful check. Budget exhaustion makes the run `incomplete` while still saving partial evidence, output, and cursors. GitHub's 25-minute limit remains the hard backstop.
- **No AI service or Mistral connection.** The collector makes no LLM, Vibe, or Mistral API calls and needs no AI API key. OpenAlex is a separate service, and its key is not a Mistral key. GitHub and OpenAlex have their own terms and limits.

## Upload and activate

### 1. Upload everything except `.github`

Create a new GitHub repository. A private repository is a sensible starting point because the commit history will accumulate source metadata.

Extract the ZIP. In GitHub, choose **Add file → Upload files** and upload everything from the `eu-source-monitor` folder **except `.github`**. Include the visible `github-workflows/` folder, which contains reference copies of `monitor.yml` and `test.yml`.

Do not upload `OPENALEX_API_KEY`, any `.env` file, or a Mistral/API key. No AI-service key is used by this monitor.

### 2. Create the hidden monitor workflow through GitHub

1. Choose **Add file → Create new file**.
2. In the filename field, enter exactly `.github/workflows/monitor.yml`. The slashes create the hidden folders.
3. Copy the complete contents of the visible `github-workflows/monitor.yml` into the editor and commit the file.

### 3. Upload `test.yml` into that hidden `workflows` folder

Open the newly created `.github/workflows/` folder. Choose **Add file → Upload files**, select `test.yml` from the extracted visible `github-workflows/` folder, and commit it into `.github/workflows/test.yml`. Confirm that both hidden workflow files are present and match the visible reference copies.

### 4. Add the OpenAlex secret

In GitHub, open **Settings → Secrets and variables → Actions → New repository secret**:

- **Name:** `OPENALEX_API_KEY`
- **Secret:** your OpenAlex key

OpenAlex documents either an `api_key` query parameter or `Authorization: Bearer KEY`. This project uses the header so the key is not written into query URLs. See the [official authentication documentation](https://docs.openalex.org/how-to-use-the-api/rate-limits-and-authentication). This is an OpenAlex credential, not a Mistral or other AI-service credential.

### 5. Enable Actions and run once manually

1. Enable Actions if GitHub asks you to do so.
2. Open **Actions → EU source monitor → Run workflow**.
3. Inspect the run log and then `output/latest.md`, `output/eu-politics-brief.md`, and `output/eu-source-monitor-easy-read.docx` on the default branch.
4. Treat the first expansion run as a **live endpoint, recall, precision, and timing validation run**. An `INCOMPLETE RUN` banner is expected if an unverified feed fails or the 20-minute collection budget is exhausted. Failed and deferred collectors are listed explicitly; partial output is committed before the workflow returns failure. The earlier approximately 3-minute run did not test this expansion.

The workflow needs permission to push `data/` and `output/`. If your repository or organization restricts this, allow **Settings → Actions → General → Workflow permissions → Read and write permissions**, or adapt the workflow to your branch-protection rules. Scheduled workflows run from the default branch and GitHub can delay them.

### 6. Read the outputs

| Path | Purpose |
| --- | --- |
| `output/latest.md` | New main finding records, collector status, and links to review |
| `output/stockpile.md` | Full reading view of all stored main finding records |
| `output/review.md` | Ambiguous candidates and quarantined numbers, with reasons and exact evidence |
| `output/archive/` | Dated run digests, including partial runs |
| `output/index.json` | Machine-readable run summary and per-collector counts |
| `output/eu-source-monitor-easy-read.docx` | Cumulative compact Word index of all stored main/review records and run coverage history |
| `output/eu-source-monitor-easy-read.json` | DOCX manifest with record counts, run IDs, and SHA-256 |
| `output/eu-politics-brief.md` | Cumulative extractive reading brief with every main/review record and coverage gap |
| `output/eu-politics-brief.json` | Brief manifest with counts, run IDs, byte size, and SHA-256 |
| `data/findings.jsonl` | Append-only main evidence records |
| `data/review.jsonl` | Append-only review evidence records |
| `data/source-status.jsonl` | Append-only collector status history |
| `data/state.json` | Deduplication state, persistent source/topic cursors, and the last 200 run summaries |

`new_findings` and `new_review` count **records**, not unique publications. Several query or numeric records can refer to one source item. `COMPLETE (collectors finished)` in the non-rotating offline demo and `COMPLETE (attempted collectors finished)` in a rotating run mean no attempted collector reported a failure or truncation; neither means comprehensive coverage. `deferred` always means **NOT SCANNED**.

## Cumulative easy-read DOCX

After every monitor attempt, GitHub Actions rebuilds `output/eu-source-monitor-easy-read.docx` from the complete append-only JSONL history. Earlier main findings, review records, and run coverage gaps remain listed; new appends appear on the next build. There is no record cap and rebuilding does not duplicate unchanged records.

The Word document includes every main record with all stored exact quotes and hashes. Review records are listed compactly with their reasons and record IDs; complete review evidence stays in `data/review.jsonl` and `output/review.md`. Every non-ok collector status remains in the run history, including **NOT SCANNED**, **PARTIAL**, **ERROR**, and **DISABLED** gaps. The companion `output/eu-source-monitor-easy-read.json` manifest records counts and the DOCX SHA-256.

To rebuild locally after a monitor run:

```bash
python -m scripts.easy_read_docx --data-dir data --output-dir output
```

The workflow commits the DOCX and manifest with `data/` and `output/`. A DOCX-generation failure makes the run red after the output commit step. The document is a compact cumulative index, not independent source verification or a guarantee of comprehensive coverage.

## Cumulative EU politics reading brief

After every monitor attempt, the workflow separately runs `python -m scripts.politics_brief --data-dir data --output-dir output`. This brief is **not** produced by `python -m eu_monitor` itself and is separate from the existing evidence digest.

The brief is an **extractive reading aid, not an AI-written summary**. It preserves every stored main and review record, earlier runs, and every non-ok coverage status. Exact normalized source/metadata excerpts are shown in blockquotes. “In plain language” labels only explain the topic, query, source, and date navigation; they add no facts. OpenAlex abstracts are labeled abstract metadata, official feed summaries are labeled feed summaries, and neither is called publisher full text. Abstract-only and cross-field matches remain in review with their reasons.

To rebuild locally after a monitor run:

```bash
python -m scripts.politics_brief --data-dir data --output-dir output
```

The outputs are `output/eu-politics-brief.md` and `output/eu-politics-brief.json`. Invalid JSONL or brief-generation failure is returned visibly after the output commit step. Identical inputs and a fixed `--now` produce identical bytes.

## Offline demo and tests

Python 3.12 or newer is recommended. The monitor and tests use only the Python standard library. The current package passes **95 offline tests**. Production rotation is enabled in `config/settings.json`; the frozen demo deliberately disables rotation and its deadline so its reproducible 9-main/31-review example remains unchanged.

```bash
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
- **OpenAlex:** OA and non-OA metadata are candidates, but main inclusion requires every group in the title plus explicit European context. Abstract-only or cross-field matches, datasets, software, data papers, retracted works, and pulled works go to review. Every entry is labeled metadata-only; the main pipeline retrieves no full text. Human promotions cannot bypass retraction, date, context, the configured OA rule, or exact-phrase rules.
- **Quotes:** HTML tags are removed, entities decoded once, and whitespace collapsed. Each quote records its field, evidence scope, character span, field hash, quote hash, and substring verification. OpenAlex abstracts are reconstructed from the inverted index and labeled as metadata, not publisher full text.
- **Numbers:** explicit unit scaling uses `Decimal`. A main numeric fact needs explicit geography and reference/comparison period. Multiple geographies, multiple periods, vague dates, `respectively`, conflicting price bases, and change-direction mapping go to review. No derived indicator is calculated.
- **Failure:** fetch errors, rejected feed items, invalid metadata, and truncated OpenAlex results make the run visibly incomplete.
- **Failure scope:** response-level metadata failures make the run incomplete; item-level evidence ambiguity normally creates a review record instead.

See [`docs/EVIDENCE.md`](docs/EVIDENCE.md) for the precise rules and [`docs/QUERY_GUIDE.md`](docs/QUERY_GUIDE.md) for adding or testing phrases.

## Lawful publication access

The repository does not bypass paywalls, CAPTCHAs, logins, rate limits, or bot controls.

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
- Disabled Eurostat, CORDIS, and Cellar routes leave coverage gaps. Exact English phrases miss paraphrases, other languages, images, and PDFs that are not exposed through the configured metadata.
- A source-bound quote verifies what the marked source or metadata record said, not whether the underlying claim is true. OpenAlex is an aggregator, and a repository name is not labeled as the publisher.
- Open-access and license fields are metadata, not legal advice. Check the actual source and license before reuse.
- Append-only history and dated archives grow over time. Review retention and repository size periodically; do not silently delete contrary or failed-run evidence.

## Documentation

- [`docs/EVIDENCE.md`](docs/EVIDENCE.md): inclusion, quarantine, hashes, storage, and deduplication
- [`docs/QUERY_GUIDE.md`](docs/QUERY_GUIDE.md): phrase groups, false positives, promotions, and query validation
- [`docs/SOURCES.md`](docs/SOURCES.md): source register and current validation notes
- [`docs/ACCESS.md`](docs/ACCESS.md): OpenAlex, open-access routes, Cellar REST/feeds/SPARQL
- [`docs/VALIDATION.md`](docs/VALIDATION.md): first-live-run checklist and validation log template
