# Generated monitor output

The monitor writes:

- `latest.md`: new main records and collector status for the latest run.
- `stockpile.md`: the accumulated main-record reading view.
- `review.md`: ambiguous candidates and quarantined numbers with exact evidence and reasons.
- `index.json`: latest machine-readable run summary and collector counts.
- `archive/`: dated run digests, including partial runs.

These files are generated; do not hand-edit them. Read `latest.md` together with `review.md`, the collector banner, and the rotation/time-budget section. `COMPLETE (collectors finished)` in the offline demo and `COMPLETE (attempted collectors finished)` in a rotating run do not mean comprehensive coverage. `deferred` always means **NOT SCANNED**; budget exhaustion produces an incomplete run with partial output.

The workflow commits this directory and `data/` before returning a monitor failure. A committed digest can therefore be partial. See `../docs/VALIDATION.md` for audit steps.
