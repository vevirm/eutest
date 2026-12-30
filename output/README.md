# Generated monitor output

The monitor writes:

- `latest.md`: new main records and collector status for the latest run.
- `stockpile.md`: the accumulated main-record reading view.
- `review.md`: ambiguous candidates and quarantined numbers with exact evidence and reasons.
- `index.json`: latest machine-readable run summary and collector counts.
- `eu-source-monitor-easy-read.docx`: cumulative compact Word index of every stored main and review record plus run coverage history.
- `eu-source-monitor-easy-read.json`: DOCX manifest with counts, run IDs, byte size, and SHA-256.
- `archive/`: dated run digests, including partial runs.

These files are generated; do not hand-edit them. The easy-read DOCX is rebuilt after every monitor attempt from the complete append-only JSONL history. It lists every main and review record and preserves non-ok run history; review entries are compact, so use `review.md` and the JSONL files for complete exact evidence. The manifest supports count and SHA-256 checks.

Read `latest.md` together with `review.md`, the collector banner, and the rotation/time-budget section. `COMPLETE (collectors finished)` in the offline demo and `COMPLETE (attempted collectors finished)` in a rotating run do not mean comprehensive coverage. `deferred` always means **NOT SCANNED**; budget exhaustion produces an incomplete run with partial output.

The workflow commits this directory and `data/` before returning a monitor failure. A committed digest can therefore be partial. See `../docs/VALIDATION.md` for audit steps.
