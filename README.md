# EU evidence-preserving monitor — v2 (time-budget edition)

**The EU monitor is an evidence-preserving monitor.** It retrieves public European policy material four times per day, captures actual passages and their source coordinates, and never generates political claims, summaries, facts, or conclusions with an LLM.

## v2: scan productively for approximately 20 minutes

The previous replacement used fixed defaults of 45 linked articles and 40 Cellar bodies. This version does not stop at those small per-run limits. Instead:

- The GitHub workflow invokes `python monitor.py --budget-minutes 20`, with a 30-minute outer job timeout.
- Discovery and research each get their own bounded opportunity. The unused time goes to alternating batches of official feed bodies and English Cellar full texts.
- Batches keep running until the budget is used, eligible body work has been attempted, or a generous safety cap of 1,000 attempted candidates per family is reached. The last minute is reserved for output/state persistence. This is a soft collection budget: slow downloads, PDF extraction and finalization can add time. No artificial wait is inserted to reach 20 minutes.
- The queue is checkpointed after each batch; failed or unattempted items remain pending for future runs. Research resumes unfinished paging within the same date/query scope on the same UTC day, and starts by refreshing the newest page.
- The official lookback is now 30 days and preparatory metadata uses at least 60 days; newly read older documents are explicitly new acquisitions, not necessarily new publications.
- `output/status.json` includes `scan_version`, collection elapsed seconds, network requests, stop reason, remaining feed and Cellar backlogs, plus counts of attempted/read/failed/deferred records. Rate-limited hosts are deferred and requests are paced per host.

**Do not run the old `python -m eu_monitor` workflow.** This replacement uses `python monitor.py`. A log showing "Validate, test, and run monitor", 161 tests, or DOCX-generation steps is from the old scanner. Extract this archive into a separate GitHub repository (recommended); do not upload the ZIP as a single file or mix different monitor data schemas. If you have an existing v1 replacement repository, update the code/workflows and keep its existing `data/` and secret. Do not copy old `eutest` state into the replacement.

## Why this differs from a headline scanner

1. **Acquire actual documents:** official institutional feeds, five additional domain-specific EU feeds, the Publications Office Cellar SPARQL catalogue, and selected academic journals through OpenAlex.
2. **Read the document, not only its title:** find recent Official Journal acts and preparatory documents by date; resolve the English manifestation and download public XHTML or PDF files directly from Cellar. Also try the Commission's public print PDF for Press Corner items. Failed retrieval is recorded, never silently replaced by knowledge or search snippets.
3. **Search all topics per run:** an editable vocabulary of named instruments and policy terms is applied to the source passages themselves. Neither a headline match nor a number is required. Unmatched documents stay in the discovery inventory, and unscanned Cellar and feed bodies stay queued.
4. **Preserve evidence:** publisher, title, source URL, date/type, precise retrieval URL, normalized-source SHA-256, source-response SHA-256, exact excerpt, matched term, character offsets (or PDF page), and retrieval time.
5. **Be honest about yield:** distinguish newly acquired/changed evidence, previously read material, metadata-only discoveries, failed/deferred collections and undated items. A quiet night is allowed; a broken collector is not described as an empty political world.

## Install on GitHub (private repository recommended)

This is a repository-ready project. Extract it and open a terminal in its root. With GitHub CLI installed and signed into your account:

```bash
git init -b main
git add .
git commit -m "Initial evidence-preserving EU monitor"
gh repo create eu-evidence-monitor --private --source=. --remote=origin --push
gh secret set OPENALEX_API_KEY
```

The last command prompts for your key without placing the key in your source files. Alternatively use GitHub **Settings → Secrets and variables → Actions → New repository secret**, name it `OPENALEX_API_KEY`. Never commit the key, paste it into configuration, or share it in a report.

In **Actions → Evidence-preserving EU monitor v2 (20-minute budget) → Run workflow**, start the first scan. The scheduled job runs at **00:20, 06:20, 12:20, 18:20 UTC** every day. GitHub may delay scheduled jobs. Enable Actions, allow workflow write permissions if organization settings require it, and keep the workflow on the default branch. The workflow commits the outputs; source-response snapshots are separate downloadable Actions artifacts and expire after 14 days.

## Read the results

| File | Meaning |
|---|---|
| `output/latest.md` | New document versions / newly obtained matching passages; acquisition time is not publication time |
| `output/recent.md` | Rolling reading file, including previously acquired evidence |
| `output/status.json` | Every source's status, counters, partial/capped results, failed document links and backlog |
| `data/evidence-YYYY-MM.jsonl` | Durable machine-readable evidence archive, exact quotations and coordinates |
| `data/inventory-YYYY-MM.jsonl` | Metadata-only or no-match items; a title is not a conclusion |
| `data/runs-YYYY-MM.jsonl` | Run-by-run provenance and coverage |
| `data/state.json` | Dedup state, outstanding body queues, retry rotation and recent-check tracking |
| Actions artifact `source-responses-*` | Compressed exact fetched payloads named by SHA-256; retained 14 days |

Each topic section in the reading file is bounded to 20 passages so it remains readable; the archive retains all selected passages (up to three per topic per document-field version, one per topic for academic abstracts). Several passages from a document are not several independent events. Source status is not a guarantee of complete EU coverage. Publication and preparatory-document dates are explicitly separate; old material can be newly acquired.

## Local run, tests and audit

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
export OPENALEX_API_KEY='your-secret'  # or load it from a secure local environment
python monitor.py
python verify.py
```

Avoid putting the key in a shell history; use an environment manager or GitHub Actions secret. Without a key, official sources still run and OpenAlex is explicitly reported missing. For a one-page, free research connectivity test **only**, use `--public-openalex-probe`. The public probe is not a complete scan.

To audit a specific run, download the source-responses artifact from GitHub Actions, extract it, and run `python verify.py --run-id RUN_ID --snapshots PATH_TO_EXTRACTED_GZ_FILES`. The verifier independently reconstructs normalized source fields, recomputes SHA-256, and asserts every displayed quote is an exact substring at its stored offsets. Missing expired raw snapshots are reported as missing, not verified.

A smaller first test: `python monitor.py --budget-minutes 2 --max-feed-pages 12 --max-cellar-docs 12 --cellar-pages 3 --public-openalex-probe`. For production, leave the 20-minute budget and default safety caps in place.

## Configure the monitoring

- `config/feeds.json`: fixed source and hostname allowlists.
- `config/topics.json`: editable phrases across 12 policy areas; not a list of predictions.
- `config/journals.json`: curated journal IDs verified against ISSN lookups in OpenAlex.
- `config/research_queries.json`: real queries in the API's search syntax and venue-first collection. The final local matching still uses retrieved title/abstract and explicit Europe context.
- Default **30-day** overlapping official scan, **60-day** preparatory scan, **90-day** academic publication window. The overlap prevents gaps for recent late-published or newly discovered material, but is not a complete creation/update-date sync. Limits are explicit; increase only after observing request volumes and service terms.

## Scope, public access, and limitations

English-language EU-institutional evidence and EU-relevant research, not a pan-European national-government or general-news monitor. The academic channel is separate: even a reputable journal is not automatically proof of what its authors assert. OpenAlex supplies title and author abstract metadata; recorded OA links are pointers, not claims that full text was read. Abstract excerpts are reconstructed only when token positions are complete.

Public HTML, machine-readable metadata, and legitimate publisher-provided alternate PDF/XHTML formats are supported. No login wall, CAPTCHA, paywall or access-control bypass; no unrelated crawling, search-result snippets or generated fill. PDF extraction is limited to textual PDFs of up to 180 pages; no OCR or embedded image/table interpretation. Some article pages remain blocked, even where feeds work. Source term matches are discovery heuristics, not semantic judgments; they can miss unusual wording and create false positives. Use source links to interpret context. The 20-minute target is not a guarantee of discoveries or an obligation to refetch already-known documents. See `docs/SOURCES.md` and `docs/VALIDATION.md`.

Keep the repository private unless you have checked reuse conditions for all included material. Respect publisher terms, citation requirements and rate limits. Snapshots can contain public text and personal details; they are time-limited, not committed to Git. Long-term archival of raw responses is a separate decision.
