# PDF update for the existing GREEN repository

Use this targeted update on the existing `vevirm/eutest` repository. It adds bounded text extraction for PDFs supplied directly by configured feeds. Keep the working GREEN version and all existing history until this update has been validated.

## Scope and limits

- Only current-feed URLs and direct feed-history URLs are scanned. The response must explicitly identify itself as `application/pdf`.
- A PDF linked only from an HTML article is **not discovered**. Recursive link discovery remains disabled.
- No OCR, password or encryption bypass, paywall bypass, login bypass, CAPTCHA bypass, rate-limit evasion, JavaScript-challenge bypass, or bot-control evasion is used.
- Encrypted, malformed, oversized, thin, unreadable, and scanned/image-only PDFs remain explicit **NOT SCANNED** coverage gaps.
- Missing or wrong-version `pypdf==7.4.2` is a configuration execution error and stays red.
- The 9 enabled feeds, 34 queries across 26 topics, 10 OpenAlex queries, 183-day lookback, four schedules, OpenAlex limits, 20-minute collection maximum, and 25-minute workflow timeout are preserved.

## Files in this update

The targeted ZIP contains **23 files**:

| Destination | Files |
| --- | --- |
| Repository root | `README.md`, `UPDATE-PDF.md`, `requirements.txt` |
| `config/` | `settings.json` |
| `eu_monitor/` | `pdf.py` (new), `config.py`, `deep_scan.py`, `digest.py`, `easy_read.py`, `http.py`, `politics_brief.py` |
| `docs/` | `ACCESS.md`, `EVIDENCE.md`, `QUERY_GUIDE.md`, `SOURCES.md`, `VALIDATION.md` |
| `tests/` | `test_pdf.py` (new), `test_deep_scan.py` |
| `.github/workflows/` | `monitor.yml`, `test.yml` |
| `github-workflows/` | `monitor.yml`, `test.yml` |
| `output/` | `README.md` only |

## Upload through GitHub

1. Extract the targeted ZIP. Do not upload it over a new or empty repository.
2. Preserve the existing `data/` directory and every generated file in `output/`. From this update, only `output/README.md` is safe to replace. Do not upload demo data, JSONL evidence, or any other generated output.
3. Through **Add file → Upload files**, upload everything in the update **except `.github`**, preserving the folder paths listed above. This includes the root `requirements.txt`, the changed `config/settings.json`, and both visible files in `github-workflows/`.
4. Update the hidden workflows separately in `.github/workflows/`: replace `monitor.yml` and `test.yml` with the copies from the ZIP. If the hidden folder is difficult to select in the file dialog, open that folder in GitHub and upload the visible `github-workflows/` copies there, or paste their complete contents into the corresponding hidden files.
5. Confirm that `.github/workflows/monitor.yml` byte-matches `github-workflows/monitor.yml`, and likewise for `test.yml`. Confirm that root `requirements.txt` contains exactly `pypdf==7.4.2`.
6. Do **not** follow `UPDATE-SIMPLIFIED.md` for this update. That document describes the earlier GREEN exit-code fix. The PDF update changes settings, requirements, tests, and both workflow copies.
7. Open **Actions → EU source monitor → Run workflow** and run it manually against the existing repository history.

## What to inspect after the run

1. Confirm that the workflow installed `pypdf==7.4.2` and ran all **147 tests without the three local dependency skips**.
2. Open `output/latest.md` and `output/index.json`. Inspect `execution_status`, `coverage_status`, `execution_errors`, and the `deep_scan` PDF fields:
   - `pdf_documents_read`
   - `pdf_documents_failed`
   - `pdf_documents_partial`
   - `pdf_pages_read`
   - `pdf_bytes_read`
   - `pdf_content_stream_bytes`
   - `pdf_parser_versions`
3. Find the per-URL statuses for the two ECB PDFs listed in `docs/SOURCES.md`. A successfully processed document shows `Official PDF scanned`, `official_pdf_text`, `pypdf_page_text`, page counts, and normalized-text/source-binary hashes. `read` means text extraction and the configured query scan finished; `partial` means the deadline interrupted processing.
4. Open any new PDF review record and verify that its exact excerpt occurs in the marked PDF. Complete PDF text and binaries are not copied into JSONL.
5. Expected source-access failures still produce `Execution: COMPLETE. Coverage: INCOMPLETE`, not a comprehensive-coverage claim. Missing/wrong parser configuration, unexpected internal errors, and test, DOCX, brief, commit, or push failures remain red.

## Validation boundary

The offline suite contains **147 tests**: 144 pass and three real-pypdf tests skip in the build environment because the pinned parser is unavailable there. Clean targeted application onto the GREEN baseline was byte-identical to the working tree and produced the same 144 passes and three skips. ZIP rebuilding was deterministic. The frozen demo produced 9 main and 31 review records, then zero new records on the second run; DOCX and brief rebuilds were byte-identical and preserved every record and gap ID. The companion validation JSON records the exact final hashes and compile, configuration, clean-extraction, demo, DOCX, and brief checks. Real `pypdf` integration and live ECB PDF extraction are **Actions-pending** until you run this exact update. Offline fixtures are not live evidence.
