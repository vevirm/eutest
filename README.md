# EU strict evidence register v3

A clean, deterministic monitor for European politics broadly understood: security, public finance, economics, research, industry, trade, foreign affairs, technology, energy, institutions, society and infrastructure.

**Evidence preserving, not AI summarizing.** No model calls, paraphrases, speculative connections, or independently unverified claims presented as true. The register accumulates attributed, exact normalized source statements. A quote can be accurately attributed yet factually incorrect, conditional, a forecast, or a contested claim. The program does not adjudicate those matters.

## Install on GitHub

1. Extract the repository ZIP and upload its contents into the repository root, maintaining the `config/` and `tests/` directories. This package contains no previous scan results/state.
2. Extract the separate workflows ZIP. Replace **both** files inside `.github/workflows/` in GitHub; that directory is normally hidden in desktop file browsers. Do not upload the YAML files at the root.
3. Set or retain the repository Actions secret `OPENALEX_API_KEY`; do not commit the key.
4. Open Actions → **EU strict evidence register v3** → Run workflow → main. On the first run, leave **remove_legacy_results** checked if you want to delete the old scanner's `data/`, `output/` and `evidence-v2/` directories from the current branch; otherwise uncheck it. Cleanup occurs only after the new audit passes. Old Git history is not erased. The new scanner never reads those old locations, even if they are retained.
5. The schedule runs four times daily (00:20, 06:20, 12:20, 18:20 UTC, subject to GitHub scheduling). Runs may finish early if eligible work is exhausted; no artificial delays are introduced.

## Read the results

All new files go under **`evidence-v3/`**, never the old result directories. Initial discovery is a new backfill from the last 14 days of official documents / preparatory documents and 21 days of research, not a replay of earlier scanner data.

| Path | Meaning |
|---|---|
| `output/daily.md` | Read this once a day: newly verified statements in the last 24 hours (UTC), up to 12 sources, one statement each. |
| `output/latest.md` | Statements newly added in the last run, up to 12 sources, one statement each. |
| `output/recent.md` | Wider recent selection, up to 40 sources, two statements each. |
| `data/facts.jsonl.gz` | Cumulative append-only, deduplicated source-statement register (not independently established factual truth). |
| `data/sources.jsonl.gz` | Cumulative append-only bibliographic records, with metadata provenance and bibliography IDs. |
| `output/status.json` | Source counts, collection limits, withheld candidates, coverage and verified-register counts. |
| `data/evidence-YYYY-MM.jsonl.gz` | Candidate source extracts, including withheld items; NOT the trusted ledger. |
| `data/inventory-YYYY-MM.jsonl.gz` | Discovery records without an eligible statement; NOT evidence or findings. |
| `data/state.json` | Discovery state with explicit v3 schema; legacy state is rejected. |

The register and monthly evidence/inventory are stored as lossless gzip-compressed JSONL. The next scan automatically opens these ledgers, appends newly verified records, checks the exact prior bytes, compresses them, verifies the round-trip hash, and publishes only after the independent audit. Existing plain JSONL is automatically migrated; do not delete, replace or upload any data yourself. Download and decompress the `.gz` files for a normal JSONL copy. Run diagnostics, readable Markdown, and state remain uncompressed. Prior Git history is not rewritten.

The concise report deliberately omits many statements. It is not a completeness or relevance ranking and not an event summary. Check the cumulative ledger when you want more detail.

## Verification rule

A statement enters the register only if:
- it is an exact, contiguous normalized source sentence-like span with a topic match and an explicit predicate;
- there is a stable source identifier and title, a supplied date and identified institution or authors/journal;
- the statement matches the source response, normalized field hash, and exact start/end offsets;
- the bibliography is reconstructed from captured official metadata or the OpenAlex response;
- a Cellar body is tied to the exact resolved work/item in the metadata response;
- official web/PDF body retrieval has the same source identity and a matching title; known explicit Commission feed/PDF date conflicts are withheld;
- the exact statement has not already been accumulated for that source ID.

Research uses short standalone result-like excerpts of up to 24 words; many articles have no supplied abstract or no qualifying excerpt. Title-only or incomplete information is not promoted. OpenAlex supplies names, dates, precision, volume, issue, pages, DOI, journal/ISSN; missing values are not invented. The issuing agents of Cellar works are separate from the repository. RSS bylines are preserved only when supplied; the institutional feed label is not a guessed individual author.

An additional audit step reopens the raw source snapshots for **every newly published fact**; a failed audit blocks publication of the register. A SHA-256 digest proves identity against the captured bytes, not real-world truth or semantic completeness. The sentence rules are intentionally conservative and can miss relevant information or admit a context-dependent sentence.

## Sources and scope

21 tested RSS/Atom endpoints, EU Cellar Official Journal and preparatory documents, and 20 curated journal IDs via OpenAlex. See `docs/SOURCES.md` and the editable `config/` lists. These are institutional and research sources, not an exhaustive map of all European national, media or think-tank sources.

Primary source full text is preferred. The official Press Corner PDF publication route and Cellar's public work/item interface are used where available. 403 errors, empty pages, unsupported formats, large/image-only PDFs and incomplete metadata are reported rather than bypassed or guessed. Resolved Cellar PDF extraction is bounded to the first 180 pages; every accepted passage retains its exact page.

Raw source responses are used transiently for the current run’s audit. The configured scanner workflow does not upload a raw-content archive. Cumulative statement records, full bibliographic fields, exact source URLs, locators/offsets and hashes remain in Git unless deleted. This means older raw content cannot necessarily be re-audited byte-for-byte later. This repository does not accumulate entire raw publications in Git.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -p test_monitor.py -v
python -m unittest discover -s tests -p test_evidence_register.py -v
python monitor.py --workspace evidence-v3 --budget-minutes 20
python audit_register.py --workspace evidence-v3
```

Set `OPENALEX_API_KEY` in the environment. The optional `--public-openalex-probe` is a limited test without a key, not production coverage. The scan budget is 20 minutes, job timeout 30 minutes. Strict verification consumes part of the useful scanning time.
