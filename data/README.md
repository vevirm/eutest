# Live monitor data

The GitHub Actions monitor writes append-only evidence here. Active JSONL files rotate at 40,000,000 bytes into deterministic gzip chunks under `history/<kind>/NNNNNNNN.jsonl.gz`. Rotation verifies uncompressed SHA-256 and byte count, and readers return oldest chunks first followed by the active file. Active files can therefore be empty after rotation without data loss. Interrupted `.rotating-NNNNNNNN.jsonl` staging files are recovered only after verification; the workflow refuses to commit incomplete recovery or any data file over 45 MiB. Use `Storage.all_records(kind)` for complete history:

- `findings.jsonl`: active main source-bound finding records, plus compressed chunks under `history/findings/`.
- `review.jsonl`: active ambiguous candidates, official-page exact-phrase extracts, and quarantined numeric records, plus compressed chunks under `history/review/`.
- `feed-items.jsonl`: append-only versions of matched and unmatched feed items, plus legacy crawler-era records retained unchanged for audit. Only direct feed-history URLs are reused by rotating page scans; linked-only legacy records are excluded. Inclusion is not a relevance decision.
- `source-status.jsonl`: complete collector and per-page status history, including failures, skipped non-HTML responses, disabled sources, and `deferred` tasks explicitly labeled **NOT SCANNED**.
- `state.json`: deduplication state, persistent ID-based source/topic/page cursors, excluded legacy backlog audit data, and up to 200 compact run summaries. Full status arrays are not duplicated here; they remain in `source-status.jsonl` and each run's `output/index.json`.

Do not edit these files to make a result look cleaner. Do not copy `examples/demo-data/` into this directory. Keep failed and partial-run history so later audits can see what happened.

The monitor is designed to redact the configured OpenAlex key from handled errors, but review generated files and commit diffs before making a repository public. Source metadata and downloaded sidecars can still contain information you may not want to publish.

See `../docs/EVIDENCE.md` for record structure, hashes, deduplication, and retention rules.
