# Live validation, 31 December 2026

This is acquisition and evidence verification, not a measurement of newly published events per night. Both runs were bounded initial backfills with a public, one-page-per-query OpenAlex probe (no secret). They were executed in the build environment, not yet on GitHub Actions.

## First proof-of-concept

- 546 version records, 532 document IDs (includes inventory/title-only records).
- 97 distinct document IDs with 269 extracted source passages.
- 12 of 12 selected Cellar full documents downloaded and parsed.
- 66 document IDs had at least one topic whose matching passage was not signalled by the title, including abstracts and feed excerpts.
- Independent verification: 546 records and all 269 passages; zero missing snapshots, zero failures.
- Coverage partial: capped Official Journal query, 341 pending Cellar documents, blocked HTML, first-page-only research.

## Second live test (Commission PDF alternate, bounded passages)

- 405 version records; 105 evidence-bearing versions from 100 distinct document IDs.
- 226 matched source passages, with 21 evidence-bearing full-text versions (others were feed excerpts or academic abstracts).
- 16 of 16 selected Cellar documents downloaded, and 8 of 24 selected page/PDF retrievals succeeded.
- 65 document IDs had at least one body/abstract/feed-excerpt topic match absent from the title.
- 147 Official Journal result rows and 55 preparatory result rows, no cap in that run; 185 unresolved/deferred Cellar works remained.
- Independent verification: 405 records and all 226 passages; zero missing snapshots, zero failures.
- See examples/live-smoke/first-run-status.json and first-run-reading.md for actual output (this is historical validation evidence, not the next scheduled scan).
- The subsequent source expansion added five independently fetched official feeds and nine extra ISSN-verified journals. The subsequent bounded incremental test is recorded separately.

## Offline verification

```bash
python -m unittest discover -s tests -v
python verify.py --workspace examples/replay
```

The sample includes several exact evidence records and their actual compressed source response files to demonstrate reproducibility. Raw source snapshots for production scans are stored as short-lived workflow artifacts. Do not equate exact substring verification with independent verification of a publisher's claims, accurate PDF reading order, or semantic relevance.

## Acceptance checks for deployment

1. Set the key as a GitHub secret, not a file. Run the workflow manually; verify that the Actions job produces and commits outputs.
2. Check status and source counts, especially Cellar pagination, pending queue, OpenAlex key, and blocked sources.
3. Download the run's source-response artifact and run the independent verifier for the exact run ID.
4. Trigger a second run and confirm old unchanged records are not presented as new; backlog should continue producing newly obtained body evidence.
5. Collect at least a week of run logs before claiming sustained overnight yield. Check actual relevance, new documents, full-text read rate, duplicate cross-channel stories, and not only passage count. A one-item night may be real if nothing new is published; distinguish it from zero coverage or restrictive matching.

## Third live test — incremental after source expansion

Run 20261231T114112Z used the persisted state from the second run plus the five verified official feeds, expanded journal allowlist and explicit Europe-context check for research. The run saw 442 source-field versions, but only 120 were newly recorded. 22 new evidence-bearing versions from 19 distinct document IDs yielded 102 newly obtained exact passages. Six of six selected Cellar bodies and seven of eight selected feed body/PDF retrievals worked. DG Energy, GROW and FISMA produced real evidence in this test; the JRC newsroom parsed but no item fell within the current date window. This does **not** establish that the 19 documents were published during the one-minute interval.

The independent verifier checked both successive runs together: 525 stored records and all 328 exact passages, zero missing source snapshots and zero failures. See examples/live-smoke/incremental-status.json and incremental-reading.md. Full overnight cadence still requires the user's GitHub repository and secret.

## v2 productive time-budget validation

A short live 1.5-minute budget smoke test on 31 December 2026 reached its collection deadline at 81.0 seconds (9-second finalization reserve). It completed and saved partial results rather than restarting or marking unresolved sources complete.

- 58 network requests; 656 recorded source-field versions (including metadata inventory).
- 26 full bodies read: 11 of 16 feed articles and all 15 Cellar document bodies attempted.
- 111 evidence-bearing records, 103 distinct evidence-bearing document IDs, 245 exact extracted passages.
- Independent verification: 656 records and 245 passages, zero missing snapshots and zero verification failures.
- 142 feed items and 385 Cellar works remained queued (including failures for retry). Stop reason: time_budget.
- Test used a public one-page OpenAlex probe, not the user's secret. This was a bounded backfill, not a daily new-publications count. Subsequent refinement reserves a share of the discovery phase for each metadata mode and research query.
- Actual status: examples/live-smoke/budget-v2-status.json.

New deterministic tests use a synthetic clock and large work queues to verify that the scheduler exceeds the former 45/40 document caps, alternates source families, checkpoints progress, stops for time, and exits immediately when no eligible body work exists. They do not prove a 20-minute GitHub-hosted live run. Production uses a 20-minute budget and 30-minute outer job limit; a genuinely exhausted queue can finish earlier. Confirm the GitHub step actually runs python monitor.py --budget-minutes 20, not the older python -m eu_monitor command.
