# Evidence, quarantine, and storage rules

This document describes the code's actual default behavior. The configuration files are the source of truth for sources, phrases, languages, lookback, and page limits.

## 1. Evidence labels

| Label | Meaning | What it does not mean |
| --- | --- | --- |
| `source_bound` | An exact normalized substring passed the configured inclusion rules | Independent verification of the underlying claim |
| `review` | A candidate or number failed a rule, or its mapping is ambiguous | Proof that the item is irrelevant or false |
| `official_feed_title` / `official_feed_summary` | Text normalized from the marked official feed field | Full article text or a live page fetched after the feed |
| `official_page_text` | Exact excerpt from automatically normalized, allowlisted HTTPS HTML/XHTML | Complete page text, independent verification, or automatic main-digest eligibility |
| `official_pdf_text` | Exact excerpt from a direct-feed `application/pdf` response, extracted with pinned `pypdf==7.4.2` and normalized | Complete PDF text, OCR, independent verification, or automatic main-digest eligibility |
| `openalex_title_metadata` | Title returned by OpenAlex | Publisher full text |
| `openalex_abstract_metadata` | Abstract reconstructed from OpenAlex's inverted index | Publisher full text or independently checked abstract prose |
| Metadata-only access route | OpenAlex advertised a landing page, PDF, or cached-content URL | That the monitor downloaded or read that content |
| Recorded download | Bytes were saved and a SHA-256 sidecar was written | Independent verification of content, license, or reuse rights |

No LLM-generated factual summary is used in any evidence record, Markdown digest, DOCX, or politics reading brief. The brief's plain-language labels are navigational only.

## 2. Normalization and exact substrings

### Official feeds

1. Only HTTPS URLs with exact allowlisted hosts are fetched. Redirects must remain on those hosts.
2. Response byte limits and timeouts are enforced. DTD and entity declarations are rejected.
3. RSS and Atom XML are parsed with the standard library. Item links must be HTTPS and allowlisted; rejected items make the run incomplete.
4. HTML tags are removed, script/style/noscript/SVG content is ignored, entities are decoded once, and whitespace is collapsed.
5. Sentence boundaries are a heuristic. A quote is accepted only when it is an exact substring of the normalized field.

### Official HTML/XHTML pages and direct-feed PDFs

1. After feed and OpenAlex collection, the document phase builds unique tasks from current feed items and recent direct feed-history records. Crawler-era linked-only records, OpenAlex records, and numeric duplicates do not consume the official-document history allowance. No article links are extracted or followed, so linked-only HTML pages and PDFs are outside scope.
2. Every request remains on the source's exact HTTPS item-host allowlist, including redirects. Only explicit `text/html`, `application/xhtml+xml`, and, when enabled, `application/pdf` responses are read. Other media types and missing `Content-Type` values are `skipped` / **NOT SCANNED**, not parsed by another route.
3. For HTML/XHTML, script, style, navigation, and footer content are excluded where detectable; main/article scope is preferred. HTML responses are capped at 8,000,000 bytes. The extraction scope, normalized character count, and normalized-text SHA-256 are recorded.
4. For PDFs, the response must have a `%PDF-` header and is parsed with strictly pinned `pypdf==7.4.2`. Production limits are 50,000,000 source bytes, 500 pages, 100,000,000 decompressed content-stream bytes, and 500,000 normalized-text characters. These are defensive ceilings, not a guarantee against every parser resource-exhaustion case. Page extraction is joined and whitespace-collapsed without OCR or layout reconstruction.
5. Encrypted, malformed, oversized, thin, unreadable, and scanned/image-only PDFs are explicit failed **NOT SCANNED** coverage gaps. No password or encryption bypass and no OCR are attempted. Missing or wrong-version pypdf is instead a configuration execution error and remains red. PDF-specific failure counters begin after a response is identified as `application/pdf`; earlier network/HTTP failures remain in general failed-page counts.
6. A cached exact-phrase prefilter avoids sentence scanning when a required group is absent. The original exact matcher still decides every quote and phrase boundary.
7. Body-only and cross-sentence matches remain review records. Exact excerpts, normalized-text hashes, source-binary hashes, and PDF page/parser metadata are stored, but complete page/PDF text and binaries are not copied into JSONL. No document record is automatically promoted and no numeric fact is promoted from document text.
8. Page, direct-history, source, and deadline limits remain explicit coverage limits. Legacy crawler-era records and backlog entries are retained for audit but excluded from future tasks.

### OpenAlex

1. The API candidate search uses `search.title_and_abstract` and publication-date bounds. The delivered configuration sets `require_oa` to `false`, so OA and non-OA metadata are candidates; setting it to `true` adds the `is_oa:true` filter. Neither setting grants full-text access.
2. OpenAlex may stem terms and return abstract-only or otherwise noisy candidates. Inclusion is decided afterward by local exact phrase matching, not by API relevance.
3. Titles are used as returned. Abstracts are reconstructed from `abstract_inverted_index` and whitespace-collapsed.
4. Missing positions, conflicts, invalid positions, and malformed indexes produce explicit `metadata_errors` and review reasons. Reconstruction never silently fills a gap.
5. JSON text decoding is strict; invalid encoded text is not silently replaced with Unicode replacement characters.

### Stored audit material

Every feed/OpenAlex main or candidate-review record stores the complete normalized fields used for matching under:

```text
evidence.source_fields.<field>.text
evidence.source_fields.<field>.sha256
evidence.source_fields.<field>.characters
evidence.source_fields.<field>.normalization
evidence.source_fields.<field>.evidence_scope
```

Official HTML/XHTML and PDF review records are deliberately different: they store each exact excerpt, its span and hashes, plus the complete normalized document text's SHA-256, character count, normalization, extraction scope, and source-binary SHA-256/byte count. PDF records also store page counts, decompressed content-stream bytes, and the parser version. `complete_text_stored: false` makes the boundary explicit; complete page/PDF text and binaries are not copied into JSONL.

Each quote stores its field, normalized character span, exact text, quote hash, field hash, matched phrase spans, evidence scope, and `source_substring_verified`. For an official HTML/XHTML or PDF quote, `field_sha256` is the hash of the complete normalized document text even though that complete text is not embedded in the record. HTML evidence uses `official_page_text`; direct-feed PDF evidence uses `official_pdf_text` and `pypdf_page_text`.

You can recompute hashes without network access:

```python
import hashlib
from pathlib import Path

from eu_monitor.storage import Storage

record = Storage(Path("data")).all_records("findings")[0]
quote = record["evidence"]["quotes"][0]
field = record["evidence"]["source_fields"][quote["field"]]

assert quote["quote"] in field["text"]
assert hashlib.sha256(quote["quote"].encode("utf-8")).hexdigest() == quote["quote_sha256"]
assert hashlib.sha256(field["text"].encode("utf-8")).hexdigest() == field["sha256"]
assert quote["field_sha256"] == field["sha256"]
```

A main record may not contain a source field longer than 50,000 characters. Larger fields go to review with `source_field_exceeds_50000_characters`; their bounded-by-input-limit text is still preserved for inspection. Main quotes are limited to five selected sentences and 2,000 characters each.

Numeric review records link to their parent main record with `parent_record_id`. The parent holds the complete normalized source fields, avoiding duplicate copies of large text.

Active JSONL files rotate at 40,000,000 bytes into deterministic gzip chunks under `data/history/`. Rotation verifies the uncompressed SHA-256 and byte count before replacing the active file. Readers use `Storage.all_records(kind)` to return every chunk oldest first and then the active file. Do not infer data loss from an empty or smaller active file. Interrupted staging files must be verified and recovered before the workflow will commit.

## 3. Official-feed inclusion

A feed item becomes a main finding only when all of these hold:

- Every required phrase group has at least one exact, case-insensitive, word-boundary match in the title or summary.
- One complete normalized sentence contains every required group. If groups occur only in different sentences or fields, the item goes to review.
- Complete sentences are preferred. Partial sentences are shown only when no complete sentence exists, so review still has inspectable evidence.
- The item has a title and an allowlisted HTTPS URL.
- Its publication timestamp is present, parseable, not in the future, and inside the lookback window.
- Quote count, quote length, source-field length, and substring verification pass.

Numeric extraction runs only on the selected feed evidence quotes, not on an entire article or fields that did not match.

### Official-document review boundary

An official HTML/XHTML or direct-feed PDF exact-phrase match becomes `page_candidate_review`, never an automatic main finding. This applies even when one document sentence contains every required group; document evidence is not independently promoted, and matches already eligible from feed fields are not duplicated. HTML reasons use `official_page_body_only_match`; PDF reasons use `official_pdf_body_only_match`. Cross-sentence matches retain partial exact quotes and the additional reason `required_phrases_do_not_share_one_sentence`. Missing feed-item dates and quote-limit truncation remain explicit review reasons. An overlong quote that cannot be stored within the evidence limit is counted as evidence-limited and makes the document and run incomplete rather than silently disappearing. Document scanning performs no numeric extraction or promotion.

## 4. OpenAlex inclusion

By default, an OpenAlex work becomes a main finding only when:

- Every required phrase group matches locally in the returned metadata.
- Every group occurs in the **title**. Abstract-only and cross-field matches go to review.
- One complete sentence in the title or reconstructed abstract contains every group.
- Explicit European context occurs in the title or reconstructed abstract. The context list is in `eu_monitor/matching.py`; it includes EU institutions, `EU`, `Europe`, `euro area`, Member States, and named European countries. It is a conservative identifier list, not semantic inference.
- If the context is not already inside a selected quote, a context quote is added and labeled with its own field and evidence scope.
- The work has an allowed recorded language, valid ISO publication date, no future date, and a calendar date inside the lookback window.
- It is not retracted or pulled, satisfies the open-access requirement only when `require_oa` is `true`, and is not a configured review type such as dataset, software, paratext, or data paper. The delivered configuration allows non-OA metadata but still labels it metadata-only.
- Abstract reconstruction, quote, and source-field checks pass.

Date-only OpenAlex values are compared as calendar dates, not midnight UTC timestamps. `published_at_utc` is therefore `null` for these records; `publication_date` and `publication_date_precision: day` preserve the actual precision.

Repository and source names from OpenAlex locations are labeled `repository_or_source`. They are not relabeled as the publisher.

### Human promotions

`config/promotions.json` accepts full OpenAlex URLs:

```json
{
  "openalex_ids": [
    "https://openalex.org/W7250360099"
  ]
}
```

A promotion suppresses only:

- `abstract_only_or_cross_field_match`
- `publication_type_requires_review:<type>`

It does **not** bypass exact phrases, European context, same-sentence evidence, language, the configured open-access rule, retraction, pulled-work, date, abstract-integrity, quote, or source-field rules. The record is marked `human_promotion`.

Review records are append-only. Promoting an item can create a main record on a later run, but it does not erase the earlier review history.

## 5. Numeric evidence

### Recognized raw forms

- Percent: `3.7%`, `3,7%`
- Percentage points and basis points
- EUR prefixes such as `€1.5 million` and `EUR 2 billion`
- EUR suffixes with an explicit scale, such as `1.5 million euros`

Other units and currencies are not guessed. Failure to recognize a number is a coverage limitation, not a zero value.

### Normalization

- `Decimal` is used instead of binary floating point.
- Explicit scales are applied: thousand, million, billion/`bn`, and trillion.
- Negative signs are preserved.
- Basis points remain basis points; they are not silently converted into percent.
- A single three-digit separator group is treated as ambiguous and quarantined. Repeated separators are accepted only when the grouping is consistent. Mixed separators must have a coherent decimal/thousands interpretation.
- No growth rate, difference, average, share, or other derived indicator is calculated.

### Main numeric facts

A main numeric fact requires:

- An explicit, uniquely associated geography in the value clause.
- An explicit reference period for a level, or comparison period for a comparison level.
- No unresolved separator, period, geography, price-base, or mapping reason.

Multiple distinct geography labels always go to review, even when one value has a plausible preposition. Multiple periods, `respectively`, vague or relative periods, missing years, and multiple price bases also go to review.

Every `change_by` magnitude is quarantined with `change_period_direction_requires_human_review`. Word order alone is not considered proof of which period is the baseline. If two explicit periods are not present, `change_requires_exactly_two_explicit_periods` is added as well.

The raw number, normalized value, unit, scale, metric type, geography, periods, sentence, and sentence hash remain available in the review record.

## 6. Run status and counts

- `ok`: the collector task finished without a reported truncation or rejected item.
- `disabled`: intentionally not collected; this is a coverage gap, not a successful scan of that source.
- `deferred`: **NOT SCANNED**. This is not a successful check and must not be counted as one.
- `error`: the collector, document fetch, or document parser failed. The run is incomplete.
- `skipped`: an attempted official-document response was not read because its media type was unsupported, it lacked `Content-Type`, or PDF support was disabled. Its content is **NOT SCANNED**, and the document phase is incomplete. Encrypted, malformed, oversized, thin, unreadable, and scanned/image-only PDFs instead increment PDF/general failure counters as explicit errors.
- `incomplete` / `truncated`: results are partial. The run is incomplete.
- `execution_status: complete`: the monitor finished without a configuration or unexpected internal error. This is the field used by the CLI for its exit code.
- `execution_status: error`: a configuration, programming, storage, or other internal error was recorded in `execution_errors`. The CLI returns exit code 2. Unhandled output failures also return exit code 2.
- `coverage_status` and legacy `status`: preserve whether the attempted scope was complete or incomplete. A collector-status `error` can be an ordinary source-access failure and does not by itself set `execution_status: error`.

Feed rejections, response-level metadata failures, fetch or PDF parsing errors, skipped documents, OpenAlex leaf-slice truncation or reported/fetched mismatch, document/direct-history caps that leave in-scope work unattempted, and internal budget exhaustion keep coverage incomplete. When execution finished, these gaps alone do not make Actions red; they remain visible as **INCOMPLETE / NOT SCANNED** results. Missing or wrong-version pypdf and unexpected internal errors instead make execution fail. Item-level evidence ambiguity normally creates a review record instead. The workflow commits full or partial `data/` and `output/` before returning an execution, DOCX, brief, commit, or push failure. Green Actions is not a comprehensiveness guarantee.

Production uses a 25-minute Actions job timeout and a 20-minute internal collection budget. Rotation has no fixed source/topic batch cap. ID-based source, topic, and document cursors persist in `data/state.json`; a provisional advance is saved before collection, and a partial run resumes at the first unattempted item. Feed and OpenAlex tasks are interleaved. After those collectors, official-document tasks are round-robined across sources so one large history cannot starve other feeds. The document phase can attempt up to 2,000 URLs, draw on current feed URLs plus up to 20,000 recent unique direct feed-history URLs, read HTML/XHTML responses up to 8,000,000 bytes, and read direct-feed PDFs up to 50,000,000 source bytes, 500 pages, 100,000,000 decompressed content-stream bytes, and 500,000 normalized-text characters. It never follows links. The history ceiling selects newest eligible unique URLs first; older omitted URLs are reported **NOT SCANNED**, with a count and sample. These are defensive ceilings, not coverage guarantees, a complete historical backfill, or a guarantee against every parser resource-exhaustion case.

Deadline checks occur during feed items, OpenAlex date slices/pages/works, document fetches, between PDF pages, and query matching. Network timeouts are capped by the remaining budget. Document cursors are checkpointed every 25 attempts and at phase end. The monitor does not sleep or repeat work merely to fill 20 minutes; honest early completion is allowed. OpenAlex splits multi-day result sets into disjoint inclusive date slices when a leaf would exceed 2,000 works; each slice audit is preserved in `output/index.json`. Deferred tasks, skipped or failed documents, truncated slices, history-cap omissions, legacy exclusions, PDF counters, and partial counts remain visible in `output/latest.md` and `output/index.json`.

`main`, `new_main`, `review`, and `new_review` are record counts. Numeric reviews are included in collector review counts and in the run totals.

## 7. Append-only storage and deduplication

- `data/findings.jsonl`, `data/review.jsonl`, `data/feed-items.jsonl`, and `data/source-status.jsonl` are append-only.
- A record ID is SHA-256 over a stable JSON deduplication key. Feed-item inventory versions have their own stable identity and version hashes.
- Exact repeated records or inventory versions are not appended again. Unmatched feed items are retained so later direct-history document scans are not limited to items that already produced a finding. Legacy crawler-era records are also retained unchanged but excluded from document tasks. PDF deduplication includes the `official_pdf_text` evidence scope, so PDF evidence alone does not collapse into an HTML evidence record.
- Changed evidence can produce a new record or inventory version; older evidence is not silently rewritten. Inventory inclusion is not a relevance decision.
- State is checkpointed at rotation boundaries and run finish; production rotation also checkpoints after each topic, and page cursors checkpoint every 25 attempts and at phase end. It is not rewritten after every record. On restart, JSONL is reconciled into deduplication state to recover from a stop between a JSONL append and the next checkpoint.
- `data/state.json` keeps up to 200 compact run summaries and the persistent source/topic/page cursors with `last_run_id`. Full status arrays are not duplicated in state; they remain in `source-status.jsonl` and each run's `output/index.json`.
- Run archive name collisions receive a numeric suffix before the rotation cursor's `last_run_id` is saved.
- GitHub Actions concurrency prevents overlapping monitor runs on the same ref.

Deduplication is evidence-based, not a claim that two different works or claims are semantically equivalent.

## 8. Cumulative easy-read DOCX

- After every monitor attempt, the workflow runs `python -m scripts.easy_read_docx --data-dir data --output-dir output`, including after an incomplete monitor run. A DOCX-generation failure is returned only after the output commit step.
- The DOCX is rebuilt from the complete append-only `data/findings.jsonl`, `data/review.jsonl`, `data/feed-items.jsonl`, and `data/source-status.jsonl` inputs. Rebuilding the binary document does not replace history: old records remain because their JSONL records remain, and new appends appear on the next build. No record cap or silent review truncation is applied.
- Every main record is listed with all of its stored exact evidence quotes and hashes. Every review record is listed compactly with its type, query, reasons, parent where applicable, and record ID. Official HTML/XHTML and PDF reviews are labeled as normalized exact-phrase extracts, not complete-document copies or automatic main findings. PDF entries identify the parser version, page count, normalized-text hash, and source-binary hash. Complete review quotes, numeric context, access metadata, and hashes remain in `data/review.jsonl` and `output/review.md`; the DOCX is a compact index, not a replacement for those evidence files.
- Run coverage history comes from append-only collector and per-document statuses, not only the compact summaries in `state.json`. Every non-ok status is repeated with its detail, including **NOT SCANNED**, **PARTIAL**, **ERROR**, **SKIPPED**, and **DISABLED** coverage gaps. Successful collector and document outcomes are summarized by count. Inventory, legacy-discovery exclusion, skip, deferral, scope, and PDF totals are shown.
- `output/eu-source-monitor-easy-read.json` records the latest run, record/run/status/inventory counts, latest document-scan and PDF totals, hyperlink count, byte size, and DOCX SHA-256. Invalid JSONL fails visibly instead of being skipped. Identical inputs and a fixed `--now` produce identical DOCX bytes, which makes accumulation and deduplication testable.
- The DOCX builder does not independently verify sources, establish comprehensive coverage, retrieve documents, perform OCR, or bypass paywalls, logins, CAPTCHAs, rate limits, bot controls, or PDF encryption.

## 9. Cumulative EU politics reading brief

- After every monitor attempt, a separate workflow step runs `python -m scripts.politics_brief --data-dir data --output-dir output`. The brief is not generated by `python -m eu_monitor` itself and does not replace `latest.md`, `stockpile.md`, or `review.md`.
- `output/eu-politics-brief.md` is rebuilt from the complete append-only findings, review, feed-item inventory, and status JSONL history. Every main and review record is listed, earlier runs remain visible, and every non-ok collector/document status is repeated with its detail. There is no record cap or silent review truncation.
- The brief is **extractive**, not an AI-written factual summary. Blockquotes contain exact normalized source/metadata excerpts. “In plain language” labels identify the topic, query, source, and date to help navigation; they add no facts, context, numbers, or relevance decisions.
- All stored exact quotes are rendered. Source-provided OpenAlex abstracts are labeled `abstract metadata`, never publisher full text. Official feed summaries are labeled `feed summary`, never full article text. Official HTML/XHTML quotes are labeled as automatically normalized HTML/XHTML excerpts. Direct-feed PDF quotes are labeled `official_pdf_text`, extracted with pypdf, and include page/parser metadata. Neither is a complete-document copy. When an abstract-only/cross-field review record has no stored abstract quote, its complete normalized abstract field is rendered with the abstract-metadata label so useful source-provided information is not discarded.
- Review reasons, parent links, record IDs, and audit links remain visible. Complete normalized feed/OpenAlex fields, exact HTML/PDF excerpts, normalized-text and source-binary hashes, access metadata, and numeric context remain in `data/findings.jsonl`, `data/review.jsonl`, `output/stockpile.md`, and `output/review.md`. Complete page/PDF text and binaries are not copied into JSONL.
- `output/eu-politics-brief.json` records record/run/status/inventory counts, latest document-scan and PDF totals, run IDs, byte size, and SHA-256. Invalid JSONL fails visibly. Identical inputs and a fixed `--now` produce identical bytes.
- The brief builder does not independently verify sources, establish comprehensive coverage, retrieve documents, perform OCR, or bypass paywalls, logins, CAPTCHAs, rate limits, bot controls, or PDF encryption.
