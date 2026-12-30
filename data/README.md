# Live monitor data

The GitHub Actions monitor writes append-only evidence here:

- `findings.jsonl`: main source-bound finding records.
- `review.jsonl`: ambiguous candidates, official-page exact-phrase extracts, and quarantined numeric records.
- `feed-items.jsonl`: append-only versions of matched, unmatched, and same-host discovered official items. This inventory lets later rotating page scans cover items that produced no finding or review record. Inclusion is not a relevance decision.
- `source-status.jsonl`: complete collector and per-page status history, including failures, skipped non-HTML responses, disabled sources, and `deferred` tasks explicitly labeled **NOT SCANNED**.
- `state.json`: deduplication state, persistent ID-based source/topic/page cursors, discovery backlog and retry state, and up to 200 compact run summaries. Full status arrays are not duplicated here; they remain in `source-status.jsonl` and each run's `output/index.json`.

Do not edit these files to make a result look cleaner. Do not copy `examples/demo-data/` into this directory. Keep failed and partial-run history so later audits can see what happened.

The monitor is designed to redact the configured OpenAlex key from handled errors, but review generated files and commit diffs before making a repository public. Source metadata and downloaded sidecars can still contain information you may not want to publish.

See `../docs/EVIDENCE.md` for record structure, hashes, deduplication, and retention rules.
