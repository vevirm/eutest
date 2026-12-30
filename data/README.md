# Live monitor data

The GitHub Actions monitor writes append-only evidence here:

- `findings.jsonl`: main source-bound finding records.
- `review.jsonl`: ambiguous candidates and quarantined numeric records.
- `source-status.jsonl`: collector task history, including failures, disabled sources, and `deferred` tasks explicitly labeled **NOT SCANNED**.
- `state.json`: deduplication state, persistent ID-based source/topic rotation cursors with `last_run_id`, and recent run summaries.

Do not edit these files to make a result look cleaner. Do not copy `examples/demo-data/` into this directory. Keep failed and partial-run history so later audits can see what happened.

The monitor is designed to redact the configured OpenAlex key from handled errors, but review generated files and commit diffs before making a repository public. Source metadata and downloaded sidecars can still contain information you may not want to publish.

See `../docs/EVIDENCE.md` for record structure, hashes, deduplication, and retention rules.
