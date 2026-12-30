# Evidence, quarantine, and storage rules

This document describes the code's actual default behavior. The configuration files are the source of truth for sources, phrases, languages, lookback, and page limits.

## 1. Evidence labels

| Label | Meaning | What it does not mean |
| --- | --- | --- |
| `source_bound` | An exact normalized substring passed the configured inclusion rules | Independent verification of the underlying claim |
| `review` | A candidate or number failed a rule, or its mapping is ambiguous | Proof that the item is irrelevant or false |
| `official_feed_title` / `official_feed_summary` | Text normalized from the marked official feed field | Full article text or a live page fetched after the feed |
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

### OpenAlex

1. The API candidate search uses `search.title_and_abstract` and publication-date bounds. The delivered configuration sets `require_oa` to `false`, so OA and non-OA metadata are candidates; setting it to `true` adds the `is_oa:true` filter. Neither setting grants full-text access.
2. OpenAlex may stem terms and return abstract-only or otherwise noisy candidates. Inclusion is decided afterward by local exact phrase matching, not by API relevance.
3. Titles are used as returned. Abstracts are reconstructed from `abstract_inverted_index` and whitespace-collapsed.
4. Missing positions, conflicts, invalid positions, and malformed indexes produce explicit `metadata_errors` and review reasons. Reconstruction never silently fills a gap.
5. JSON text decoding is strict; invalid encoded text is not silently replaced with Unicode replacement characters.

### Stored audit material

Every main or candidate-review record stores the complete normalized fields used for matching under:

```text
evidence.source_fields.<field>.text
evidence.source_fields.<field>.sha256
evidence.source_fields.<field>.characters
evidence.source_fields.<field>.normalization
evidence.source_fields.<field>.evidence_scope
```

Each quote stores its field, normalized character span, exact text, quote hash, field hash, matched phrase spans, evidence scope, and `source_substring_verified`.

You can recompute hashes without network access:

```python
import hashlib
import json

record = json.loads(open("data/findings.jsonl", encoding="utf-8").readline())
quote = record["evidence"]["quotes"][0]
field = record["evidence"]["source_fields"][quote["field"]]

assert quote["quote"] in field["text"]
assert hashlib.sha256(quote["quote"].encode("utf-8")).hexdigest() == quote["quote_sha256"]
assert hashlib.sha256(field["text"].encode("utf-8")).hexdigest() == field["sha256"]
assert quote["field_sha256"] == field["sha256"]
```

A main record may not contain a source field longer than 50,000 characters. Larger fields go to review with `source_field_exceeds_50000_characters`; their bounded-by-input-limit text is still preserved for inspection. Main quotes are limited to five selected sentences and 2,000 characters each.

Numeric review records link to their parent main record with `parent_record_id`. The parent holds the complete normalized source fields, avoiding duplicate copies of large text.

## 3. Official-feed inclusion

A feed item becomes a main finding only when all of these hold:

- Every required phrase group has at least one exact, case-insensitive, word-boundary match in the title or summary.
- One complete normalized sentence contains every required group. If groups occur only in different sentences or fields, the item goes to review.
- Complete sentences are preferred. Partial sentences are shown only when no complete sentence exists, so review still has inspectable evidence.
- The item has a title and an allowlisted HTTPS URL.
- Its publication timestamp is present, parseable, not in the future, and inside the lookback window.
- Quote count, quote length, source-field length, and substring verification pass.

Numeric extraction runs only on the selected evidence quotes, not on an entire article or fields that did not match.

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
- `error`: the collector failed. The run is incomplete.
- `incomplete` / `truncated`: results are partial. The run is incomplete.
- `COMPLETE (collectors finished)`: in the non-rotating demo, no enabled collector reported failure or truncation.
- `COMPLETE (attempted collectors finished)`: in a rotating run, no attempted collector reported failure or truncation. Neither complete label is a comprehensiveness guarantee.

Feed rejections, response-level metadata failures, fetch errors, OpenAlex leaf-slice truncation or reported/fetched mismatch, and internal budget exhaustion make the run incomplete. Item-level evidence ambiguity normally creates a review record instead. The workflow commits full or partial `data/` and `output/` before returning a failure.

Production uses a 25-minute Actions job timeout and a 20-minute internal collection budget. Rotation has no fixed source/topic batch cap. ID-based cursors persist in `data/state.json`; a provisional advance is saved before collection, and a partial run resumes at the first unattempted source or topic. Feed and OpenAlex tasks are interleaved, with deadline checks during items, date slices, pages, and works. OpenAlex splits multi-day result sets into disjoint inclusive date slices when a leaf would exceed 2,000 works; each slice audit is preserved in `output/index.json`. Deferred tasks, truncated slices, and partial counts remain visible in `output/latest.md` and `output/index.json`.

`main`, `new_main`, `review`, and `new_review` are record counts. Numeric reviews are included in collector review counts and in the run totals.

## 7. Append-only storage and deduplication

- `data/findings.jsonl` and `data/review.jsonl` are append-only.
- A record ID is SHA-256 over a stable JSON deduplication key.
- Exact repeated records are not appended again.
- Changed evidence can produce a new record version; older evidence is not silently rewritten.
- State is checkpointed at rotation boundaries and run finish; production rotation also checkpoints after each topic. It is not rewritten after every record. On restart, JSONL is reconciled into deduplication state to recover from a stop between a JSONL append and the next checkpoint.
- `data/state.json` keeps the last 200 run summaries and the persistent source/topic rotation cursors with `last_run_id`.
- Run archive name collisions receive a numeric suffix before the rotation cursor's `last_run_id` is saved.
- GitHub Actions concurrency prevents overlapping monitor runs on the same ref.

Deduplication is evidence-based, not a claim that two different works or claims are semantically equivalent.

## 8. Cumulative easy-read DOCX

- After every monitor attempt, the workflow runs `python -m scripts.easy_read_docx --data-dir data --output-dir output`, including after an incomplete monitor run. A DOCX-generation failure is returned only after the output commit step.
- The DOCX is rebuilt from the complete append-only `data/findings.jsonl`, `data/review.jsonl`, and `data/source-status.jsonl` inputs. Rebuilding the binary document does not replace history: old records remain because their JSONL records remain, and new appends appear on the next build. No record cap or silent review truncation is applied.
- Every main record is listed with all of its stored exact evidence quotes and hashes. Every review record is listed compactly with its type, query, reasons, parent where applicable, and record ID. Complete review quotes, numeric context, access metadata, and hashes remain in `data/review.jsonl` and `output/review.md`; the DOCX is a compact index, not a replacement for those evidence files.
- Run coverage history comes from append-only collector statuses, not only the last 200 summaries in `state.json`. Every non-ok status is repeated with its detail, including **NOT SCANNED**, **PARTIAL**, **ERROR**, and **DISABLED** coverage gaps. Successful collector outcomes are summarized by count.
- `output/eu-source-monitor-easy-read.json` records the latest run, record/run/status counts, hyperlink count, byte size, and DOCX SHA-256. Invalid JSONL fails visibly instead of being skipped. Identical inputs and a fixed `--now` produce identical DOCX bytes, which makes accumulation and deduplication testable.
- The DOCX does not independently verify sources, establish comprehensive coverage, retrieve full text, or bypass paywalls, logins, CAPTCHAs, rate limits, or bot controls.

## 9. Cumulative EU politics reading brief

- After every monitor attempt, a separate workflow step runs `python -m scripts.politics_brief --data-dir data --output-dir output`. The brief is not generated by `python -m eu_monitor` itself and does not replace `latest.md`, `stockpile.md`, or `review.md`.
- `output/eu-politics-brief.md` is rebuilt from the complete append-only JSONL history. Every main and review record is listed, earlier runs remain visible, and every non-ok collector status is repeated with its detail. There is no record cap or silent review truncation.
- The brief is **extractive**, not an AI-written factual summary. Blockquotes contain exact normalized source/metadata excerpts. “In plain language” labels identify the topic, query, source, and date to help navigation; they add no facts, context, numbers, or relevance decisions.
- All stored exact quotes are rendered. Source-provided OpenAlex abstracts are labeled `abstract metadata`, never publisher full text. Official feed summaries are labeled `feed summary`, never full article text. When an abstract-only/cross-field review record has no stored abstract quote, its complete normalized abstract field is rendered with that same metadata label so useful source-provided information is not discarded.
- Review reasons, parent links, record IDs, and audit links remain visible. Complete normalized fields, hashes, access metadata, and numeric context remain in `data/findings.jsonl`, `data/review.jsonl`, `output/stockpile.md`, and `output/review.md`.
- `output/eu-politics-brief.json` records counts, run IDs, byte size, and SHA-256. Invalid JSONL fails visibly. Identical inputs and a fixed `--now` produce identical bytes.
- The brief does not independently verify sources, establish comprehensive coverage, retrieve full text, or bypass paywalls, logins, CAPTCHAs, rate limits, or bot controls.
