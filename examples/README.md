# Offline examples

`demo-data/` and `demo-output/` are a frozen replay of the files in `tests/fixtures/`, not a live digest and not evidence of current publications.

The expected first run creates 9 main finding records and 31 review records. Repeating the identical run against the same state creates zero new records. The examples include exact source-field text and hashes so the evidence behavior can be inspected offline. This frozen demo deliberately disables production rotation and its deadline; separate tests cover rotating restarts, partial deadlines, and deferred/not-scanned reporting.

**Never copy `demo-data/` into live `data/`.** Use a fresh temporary directory for experiments:

```bash
rm -rf /tmp/eu-source-monitor-example
python -m eu_monitor \
  --config-dir tests/fixtures/demo_config \
  --fixture-dir tests/fixtures \
  --data-dir /tmp/eu-source-monitor-example/data \
  --output-dir /tmp/eu-source-monitor-example/output \
  --now 2026-12-30T09:52:17Z
```

`cellar-connectivity.rq` is only a minimal read-only SPARQL connectivity query. It is not a semantic Cellar policy query and has not been live-verified.
