# Green-run update for the simplified monitor

## What this fix changes

The monitor now separates **execution** from **coverage**:

- `execution_status: complete` means the monitor finished its collection and output phase without an unexpected internal error.
- `coverage_status` and the legacy `status` field still say `incomplete` when feeds, pages, history, deadlines, or evidence limits leave gaps.
- Ordinary source-access failures such as HTTP 403, timeouts, thin pages, non-HTML responses, skipped pages, and deferred work no longer make the CLI return exit code 2 by themselves. They remain explicit **INCOMPLETE / NOT SCANNED** results in `output/latest.md` and `output/index.json`.
- Missing runtime configuration, unexpected programming, storage, or output errors set `execution_status: error` and still return exit code 2. Test, DOCX, brief, commit, and push failures also still make GitHub Actions red.

A green Actions job therefore means **the monitor finished and its outputs were built and committed**. It does not mean comprehensive coverage. Recursive link discovery remains disabled; page scope remains current feed URLs plus direct feed-history URLs only.

The nine enabled official feeds, 34 queries across 26 topics, 10 OpenAlex queries, 183-day lookback, four schedules, OpenAlex limits, 20-minute collection maximum, 25-minute workflow timeout, evidence rules, numeric quarantine, and append-only history are unchanged.

## Upload this update

Use **`EU-source-monitor-GREEN-update.zip`**, not the earlier simplified update and not a full new-repository package.

1. Download and extract the GREEN update ZIP.
2. In `vevirm/eutest`, choose **Add file → Upload files**.
3. Upload all extracted `eu-source-monitor` folder contents while preserving the folder structure. Do not upload only `cli.py`; the code, tests, and documentation are a matched update.
4. Preserve every existing file under `data/` and every generated file under `output/`. The ZIP contains no `data/` files and no generated output. Its only `output/` file is `output/README.md`, which is safe to upload with the rest. It contains no evidence JSONL, secrets, examples, or workflow files.
5. Commit the update.
6. Open **Actions → EU source monitor → Run workflow** and choose **Run workflow**.
7. Inspect the log and then `output/latest.md` and `output/index.json`.

No workflow update is needed. The visible and hidden workflow copies remain byte-identical. `config/sources.json`, `config/queries.json`, `config/promotions.json`, and `config/settings.json` are unchanged by this GREEN fix.

## What to expect

The update passes **127 offline tests**, clean targeted-update installation, deterministic ZIP rebuilding, and the frozen offline demo. Live GitHub effectiveness is still pending until you run this exact update.

For a finished run with access gaps, the log should say `execution=complete; coverage=incomplete`, and Actions should be green if the DOCX, brief, commit, and push also succeed. The report must still show `Execution: COMPLETE. Coverage: INCOMPLETE` and the individual **NOT SCANNED** details.

If the log says `execution=error`, or if tests, DOCX generation, brief generation, commit, or push fails, the run should remain red. Do not delete history, disable failed sources silently, or bypass access controls to obtain a green run.
