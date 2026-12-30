from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from .easy_read import _derive_run_summary, _gap_label, _is_gap, _read_optional_json, _run_sort_key
from .util import atomic_write_text, is_https, isoformat, normalize_space, read_jsonl, sha256_bytes, sha256_text, utc_now, write_json

BRIEF_NAME = "eu-politics-brief.md"
BRIEF_MANIFEST_NAME = "eu-politics-brief.json"


def _text(value: Any, default: str = "-") -> str:
    if value is None or value == "":
        return default
    return normalize_space(str(value)) or default


def _md(value: Any, default: str = "-") -> str:
    return _text(value, default).replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def _link(label: str, url: Any) -> str:
    label = _md(label)
    if not is_https(str(url or "")):
        return label
    return f"[{label}](<{url}>)"


def _run_id(record: dict[str, Any]) -> str:
    return _text(record.get("ingest", {}).get("run_id"), "unassigned")


def _source_label(record: dict[str, Any]) -> str:
    source = record.get("source") or {}
    return _text(source.get("publisher") or source.get("repository_or_source") or source.get("metadata_provider") or source.get("id"), "not recorded")


def _query_label(record: dict[str, Any]) -> str:
    query = record.get("query") or {}
    return f"{_text(query.get('topic'), 'Uncategorized')} / {_text(query.get('id'), 'not recorded')}"


def _item_title(record: dict[str, Any]) -> str:
    return _text((record.get("item") or {}).get("title"), "Untitled source item")


def _is_main(record: dict[str, Any]) -> bool:
    return record.get("status") == "source_bound" or str(record.get("record_type", "")).endswith("_finding")


def _quote_text(quote: dict[str, Any]) -> str:
    return str(quote.get("quote") or "")


def _blockquote(value: str) -> list[str]:
    return ["> " + line for line in value.splitlines()] or ["> "]


def _matched_phrases(record: dict[str, Any]) -> list[str]:
    phrases: list[str] = []
    query = record.get("query") or {}
    for match in query.get("matched_phrases") or []:
        if isinstance(match, dict) and match.get("phrase"):
            phrases.append(str(match["phrase"]))
    for quote in (record.get("evidence") or {}).get("quotes") or []:
        for match in quote.get("matched_phrases") or []:
            if isinstance(match, dict) and match.get("phrase"):
                phrases.append(str(match["phrase"]))
    return sorted(set(phrases))


def _field_text(record: dict[str, Any], field: str) -> tuple[str, dict[str, Any]] | None:
    source_field = ((record.get("evidence") or {}).get("source_fields") or {}).get(field)
    if not isinstance(source_field, dict):
        return None
    value = source_field.get("text")
    if not value:
        return None
    return str(value), source_field


def _reading_lines(record: dict[str, Any]) -> tuple[list[str], dict[str, int]]:
    """Render stored exact excerpts, never a generated factual summary.

    All stored quotes are rendered. For an abstract-only/cross-field review with
    no abstract quote, the complete normalized abstract field is rendered instead
    so that useful source-provided abstract text is not hidden by quarantine.
    """
    lines: list[str] = []
    counts = {"quotes": 0, "abstract_fields": 0, "summary_fields": 0, "complete_abstract_fields": 0}
    evidence = record.get("evidence") or {}
    quotes = evidence.get("quotes") or []
    abstract_field = _field_text(record, "abstract")
    summary_field = _field_text(record, "summary")
    if abstract_field:
        counts["abstract_fields"] = 1
    if summary_field:
        counts["summary_fields"] = 1
    if quotes:
        lines.append("**Extractive summary and source-provided reading text (exact normalized excerpts; no added facts):**")
        lines.append("")
        for quote in quotes:
            scope = _text(quote.get("evidence_scope"), "evidence scope not recorded")
            field = _text(quote.get("field"), "field not recorded")
            digest = _text(quote.get("quote_sha256"), "not recorded")
            lines.append(f"- **Scope:** `{_md(scope)}`; **field:** `{_md(field)}`; **quote SHA-256:** `{_md(digest)}`.")
            lines.append("")
            lines.extend(_blockquote(_quote_text(quote)))
            lines.append("")
            counts["quotes"] += 1
    else:
        lines.append("- **No exact reading excerpt is stored in this record.** Inspect the complete evidence file before relying on it.")
        lines.append("")

    reasons = set(record.get("reasons") or [])
    abstract_review = any("abstract" in str(reason) for reason in reasons)
    quoted_fields = {quote.get("field") for quote in quotes}
    if abstract_field and ((abstract_review and "abstract" not in quoted_fields) or not quotes):
        value, source_field = abstract_field
        lines.append("**Complete source-provided OpenAlex abstract metadata (not publisher full text):**")
        lines.append("")
        lines.extend(_blockquote(value))
        lines.append("")
        lines.append(f"Abstract field SHA-256: `{_md(source_field.get('sha256') or sha256_text(value))}`.")
        lines.append("")
        counts["complete_abstract_fields"] = 1
    elif summary_field and not quotes:
        value, source_field = summary_field
        lines.append("**Complete source-provided official feed summary (not full article text):**")
        lines.append("")
        lines.extend(_blockquote(value))
        lines.append("")
        lines.append(f"Summary field SHA-256: `{_md(source_field.get('sha256') or sha256_text(value))}`.")
        lines.append("")
    return lines, counts


def _record_lines(record: dict[str, Any]) -> tuple[list[str], dict[str, int]]:
    item = record.get("item") or {}
    query = record.get("query") or {}
    title = _item_title(record)
    url = item.get("url") or item.get("openalex_id") or item.get("doi")
    lines = [f"### {_link(title, url)}", ""]
    lines.append(f"- **Topic/query:** {_md(_query_label(record))}; **source:** {_md(_source_label(record))}; **published:** {_md(item.get('publication_date'))}; **run:** `{_md(_run_id(record))}`.")
    lines.append(f"- **Record ID:** `{_md(record.get('record_id'))}`; **status:** `{_md(record.get('status'))}`; **type:** `{_md(record.get('record_type'))}`.")
    lines.append(f"- **In plain language:** This entry is filed under {_md(_text(query.get('topic'), 'Uncategorized'))} with query `{_md(query.get('id'), 'not recorded')}`. It comes from {_md(_source_label(record))} and is dated {_md(item.get('publication_date'))}. This label only aids navigation. Read the exact wording below; the monitor has not inferred what it means or independently verified it.")
    phrases = _matched_phrases(record)
    if phrases:
        lines.append(f"- **Exact matched phrase(s):** {_md(', '.join(phrases))}.")
    reasons = record.get("reasons") or []
    if reasons:
        lines.append(f"- **Review reasons (not silently promoted):** {_md(', '.join(str(reason) for reason in reasons))}.")
    if record.get("parent_record_id"):
        lines.append(f"- **Parent main record:** `{_md(record.get('parent_record_id'))}`.")
    if (record.get("source") or {}).get("metadata_provider") == "OpenAlex":
        lines.append("- **Access/evidence boundary:** OpenAlex metadata only. No publisher full text was retrieved or read by the main pipeline; abstract wording is metadata, not publisher full text.")
    elif (record.get("evidence") or {}).get("source_fields"):
        lines.append("- **Access/evidence boundary:** Official feed title/summary metadata only; the main pipeline did not fetch the full article page.")
    lines.append("")
    reading, counts = _reading_lines(record)
    lines.extend(reading)
    lines.append(f"- **Audit links:** [complete main evidence](../data/findings.jsonl) · [complete review evidence](../data/review.jsonl) · [full review view](review.md) · [full main stockpile](stockpile.md).")
    lines.append("")
    return lines, counts


def _status_banner(summary: dict[str, Any]) -> list[str]:
    status = _text(summary.get("status"), "unknown")
    if status == "complete":
        return ["> **Latest reported status: COMPLETE.** This means attempted collectors finished without a reported failure or truncation; it is not a guarantee of comprehensive coverage.", ""]
    return ["> **Latest reported status: INCOMPLETE OR UNKNOWN.** Treat this brief as partial. Deferred, disabled, failed, and truncated work is not a successful scan.", ""]


def build_politics_brief(*, data_dir: Path, output_dir: Path, now=None, document_label: str | None = None) -> dict[str, Any]:
    """Rebuild a cumulative, extractive reading brief from all append-only history.

    There is no record cap. Every stored main and review record gets an entry and
    every non-ok collector status remains visible. The brief deliberately uses
    exact source/metadata excerpts rather than inventing a plain-language claim.
    """
    now = now or utc_now()
    output_dir.mkdir(parents=True, exist_ok=True)
    findings = read_jsonl(data_dir / "findings.jsonl")
    reviews = read_jsonl(data_dir / "review.jsonl")
    statuses = read_jsonl(data_dir / "source-status.jsonl")
    state = _read_optional_json(data_dir / "state.json")
    current = _read_optional_json(output_dir / "index.json")
    summaries = {
        _text(item.get("run_id"), ""): item
        for item in state.get("runs", [])
        if isinstance(item, dict) and item.get("run_id")
    }
    if current.get("run_id"):
        summaries[_text(current["run_id"])] = current

    statuses_by_run: dict[str, list[dict[str, Any]]] = defaultdict(list)
    findings_by_run: dict[str, list[dict[str, Any]]] = defaultdict(list)
    reviews_by_run: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for status in statuses:
        statuses_by_run[_text(status.get("run_id"), "unassigned")].append(status)
    for record in findings:
        findings_by_run[_run_id(record)].append(record)
    for record in reviews:
        reviews_by_run[_run_id(record)].append(record)
    run_ids = set(statuses_by_run) | set(findings_by_run) | set(reviews_by_run) | set(summaries)
    derived = {run_id: _derive_run_summary(run_id, statuses_by_run.get(run_id, [])) for run_id in run_ids}
    ordered_run_ids = sorted(run_ids, key=lambda run_id: _run_sort_key(run_id, summaries.get(run_id) or derived[run_id], statuses_by_run.get(run_id, [])), reverse=True)
    latest_run_id = ordered_run_ids[0] if ordered_run_ids else _text(current.get("run_id"), "no-run")
    latest = summaries.get(latest_run_id) or derived.get(latest_run_id) or _derive_run_summary(latest_run_id, [])

    lines = [
        "# EU politics reading brief",
        "",
        f"Generated: {isoformat(now)} | Latest run: `{_md(latest_run_id)}`",
        "",
    ]
    if document_label:
        lines.extend([f"> **{_md(document_label)}**", ""])
    lines.extend(_status_banner(latest))
    lines.extend([
        "## How to read this brief",
        "",
        "This is a **cumulative, extractive reading aid** for a general reader. It keeps all stored main findings and review records, including earlier runs and NOT SCANNED gaps. It does not call an LLM and does not invent facts, context, numbers, or relevance.",
        "",
        "The **In plain language** label explains how to read an entry. The blockquotes are exact normalized source or metadata excerpts, not model-written summaries. OpenAlex abstracts are labeled as abstract metadata, never publisher full text. Official feed summaries are not full article text.",
        "",
        "Review entries remain visible with their reasons. An abstract-only or cross-field match is not silently promoted. Complete normalized fields, hashes, access metadata, and numeric context remain in the linked JSONL and Markdown evidence files.",
        "",
        "## Latest run at a glance",
        "",
    ])
    totals = latest.get("totals") or {}
    rotation = latest.get("rotation") or {}
    lines.extend([
        f"- **Run ID:** `{_md(latest_run_id)}`; **status:** `{_md(latest.get('status'))}`.",
        f"- **Started:** {_md(latest.get('started_at'))}; **completed:** {_md(latest.get('completed_at'))}.",
        f"- **New main records:** {_md(totals.get('new_findings'), '0')}; **new review records:** {_md(totals.get('new_review'), '0')}.",
        f"- **All stored main records:** {len(findings)}; **all stored review records:** {len(reviews)}.",
        f"- **Collection seconds:** {_md(rotation.get('elapsed_seconds'), 'not recorded')}; **budget exhausted:** {_md(rotation.get('budget_exhausted'), 'not recorded')}.",
        "",
        "## Run and coverage history",
        "",
        "Every run found in append-only status history is included. Successful collector outcomes are summarized; every non-ok status is repeated with its detail.",
        "",
    ])
    if not ordered_run_ids:
        lines.extend(["No run history is stored yet.", ""])
    for run_id in ordered_run_ids:
        summary = summaries.get(run_id) or derived[run_id]
        run_statuses = statuses_by_run.get(run_id, [])
        state_counts = Counter(_text(item.get("status"), "unknown") for item in run_statuses)
        run_totals = summary.get("totals") or {}
        lines.extend([
            f"### Run `{run_id}`: {_md(summary.get('status'), 'unknown')}",
            "",
            f"New main: {_md(run_totals.get('new_findings'), '0')} | New review: {_md(run_totals.get('new_review'), '0')} | Started: {_md(summary.get('started_at'))} | Completed: {_md(summary.get('completed_at'))}",
            "",
            "Collector outcomes: " + (", ".join(f"{state}={count}" for state, count in sorted(state_counts.items())) if state_counts else "no collector statuses stored"),
            "",
        ])
        gaps = [item for item in run_statuses if _is_gap(item)]
        if not gaps:
            lines.extend(["- No disabled, deferred, error, incomplete, or truncated collector status is recorded for this run.", ""])
        for gap in gaps:
            lines.append(f"- **{_md(_gap_label(gap))}:** `{_md(gap.get('id'))}` [{_md(gap.get('status'))}]. {_md(gap.get('detail'))}")
        if gaps:
            lines.append("")

    aggregate = {"quotes": 0, "abstract_fields": 0, "summary_fields": 0, "complete_abstract_fields": 0}
    for heading, records_by_run, records, empty_message in (
        ("Main findings: every stored record", findings_by_run, findings, "No main finding records are stored."),
        ("Review queue: every stored record", reviews_by_run, reviews, "No review records are stored."),
    ):
        lines.extend([f"## {heading} ({len(records)})", ""])
        lines.append("Entries are grouped by first ingest run. All stored exact quotes are shown; no record cap or silent review truncation is applied. Complete source fields remain in the linked evidence files.")
        lines.append("")
        if not records:
            lines.extend([empty_message, ""])
        for run_id in ordered_run_ids:
            run_records = records_by_run.get(run_id, [])
            if not run_records:
                continue
            lines.extend([f"### Run `{run_id}`: {len(run_records)} record(s)", ""])
            ordered_records = sorted(run_records, key=lambda record: (_query_label(record), _item_title(record), _text(record.get("record_id"))))
            for record in ordered_records:
                record_lines, counts = _record_lines(record)
                lines.extend(record_lines)
                for key in aggregate:
                    aggregate[key] += counts.get(key, 0)

    lines.extend([
        "## Evidence and access boundaries",
        "",
        "- [Latest run digest](latest.md) · [full main stockpile](stockpile.md) · [full review view](review.md) · [cumulative easy-read DOCX](eu-source-monitor-easy-read.docx).",
        "- [Complete main JSONL](../data/findings.jsonl) · [complete review JSONL](../data/review.jsonl) · [collector status history](../data/source-status.jsonl).",
        "- No paywall, login, CAPTCHA, rate-limit, or bot-control bypass is used. Inaccessible material remains NOT SCANNED or review material, not guessed content.",
        "",
    ])
    content = "\n".join(lines).rstrip() + "\n"
    atomic_write_text(output_dir / BRIEF_NAME, content)
    digest = sha256_bytes(content.encode("utf-8"))
    manifest = {
        "generated_at": isoformat(now),
        "latest_run_id": latest_run_id,
        "latest_status": _text(latest.get("status"), "unknown"),
        "document_label": _text(document_label) if document_label else None,
        "brief_file": BRIEF_NAME,
        "brief_sha256": digest,
        "brief_bytes": len(content.encode("utf-8")),
        "counts": {
            "main_records": len(findings),
            "review_records": len(reviews),
            "record_entries": len(findings) + len(reviews),
            "runs": len(ordered_run_ids),
            "status_records": len(statuses),
            "gap_status_records": sum(_is_gap(item) for item in statuses),
            "exact_reading_quotes": aggregate["quotes"],
            "records_with_abstract_metadata": aggregate["abstract_fields"],
            "records_with_feed_summary_metadata": aggregate["summary_fields"],
            "complete_abstract_fields_rendered": aggregate["complete_abstract_fields"],
        },
        "run_ids_newest_first": ordered_run_ids,
        "accumulation": "Rebuilt from complete append-only JSONL inputs; every main/review record and every non-ok status is retained; identical inputs and fixed now produce identical bytes.",
        "summary_method": "Extractive source wording only. Plain-language labels are navigational and add no facts; no LLM or generated factual summary is used.",
        "complete_evidence_files": ["data/findings.jsonl", "data/review.jsonl", "data/source-status.jsonl", "output/stockpile.md", "output/review.md"],
    }
    write_json(output_dir / BRIEF_MANIFEST_NAME, manifest)
    return manifest


def inspect_brief(content: str) -> dict[str, Any]:
    """Return simple integrity facts for tests and offline validation."""
    if not content.endswith("\n"):
        raise ValueError("Brief must end with a newline")
    return {"characters": len(content), "lines": len(content.splitlines()), "record_headings": content.count("\n### ")}
