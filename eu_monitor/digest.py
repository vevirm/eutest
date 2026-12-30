from __future__ import annotations

from collections import defaultdict
from typing import Any, Iterable

from .util import normalize_space


def _text(value: Any, default: str = "-") -> str:
    if value is None or value == "":
        return default
    return normalize_space(str(value))


def _md(value: Any) -> str:
    return _text(value).replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def _link(label: str, url: str | None) -> str:
    if not url:
        return _md(label)
    return f"[{label}](<{url}>)"


def _quote_block(quote: str) -> list[str]:
    return ["> " + line for line in quote.splitlines()]


def _status_banner(summary: dict[str, Any]) -> str:
    status = summary.get("coverage_status", summary.get("status", "unknown"))
    execution = summary.get("execution_status")
    rotation = summary.get("rotation") or {}
    rotating = bool(rotation.get("enabled", False))
    if execution == "error":
        lines = [
            "> **EXECUTION ERROR.** The monitor hit a configuration, internal, storage, or output failure. The Actions job must remain red; any preserved output is partial.",
            "",
        ]
    elif status == "complete":
        if execution == "complete":
            return (
                "> **Execution: COMPLETE. Coverage: COMPLETE for the attempted scope.** Green Actions means the monitor and output builders finished. "
                "This is still not a guarantee of comprehensive EU coverage.\n"
            )
        if rotating:
            return (
                "> **Run status: COMPLETE (attempted collectors finished).** No attempted collector reported a truncation or fetch failure. "
                "This is not a guarantee of comprehensive coverage.\n"
                "> **Rotation:** deferred items are **NOT SCANNED**, not successful checks; see the rotation and collector-status sections.\n"
            )
        return "> **Run status: COMPLETE (collectors finished).** No enabled collector reported a truncation or fetch failure. This is not a guarantee of comprehensive coverage.\n"
    elif execution == "complete":
        lines = [
            "> **Execution: COMPLETE. Coverage: INCOMPLETE.** The monitor finished and wrote its outputs, so Actions can be green. "
            "This is not comprehensive coverage: failed, skipped, deferred, capped, or evidence-limited work remains **NOT SCANNED** or explicitly limited below.",
            "",
        ]
    elif rotating:
        lines = ["> **INCOMPLETE RUN.** Collection failed, was truncated, or exhausted its internal time budget. Treat this digest as partial, not as evidence that no relevant items existed.", ""]
    else:
        lines = ["> **INCOMPLETE RUN.** One or more enabled collectors failed or was truncated. Treat this digest as partial, not as evidence that no relevant items existed.", ""]
    failures = [item for item in summary.get("statuses", []) if item.get("status") in {"error", "incomplete", "truncated"}]
    for item in failures:
        lines.append(f"> - {_md(item.get('id'))}: {_md(item.get('status'))}, {_md(item.get('detail'))}")
    deferred = [item for item in summary.get("statuses", []) if item.get("status") == "deferred"]
    if deferred:
        lines.extend(["", f"> **{len(deferred)} deferred status(es): NOT SCANNED.** No successful check is claimed for them."])
    execution_errors = summary.get("execution_errors") or []
    if execution_errors:
        lines.extend(["", f"> **{len(execution_errors)} internal execution error(s): the Actions job must be red.**"])
        for error in execution_errors:
            lines.append(
                f"> - {_md(error.get('phase'))} / {_md(error.get('context'))}: {_md(error.get('error'))}"
            )
    lines.append("")
    return "\n".join(lines)


def _rotation_lines(summary: dict[str, Any]) -> list[str]:
    rotation = summary.get("rotation") or {}
    if not rotation.get("enabled", False):
        return []

    def joined(key: str) -> str:
        values = rotation.get(key) or []
        return _md(", ".join(str(value) for value in values) if values else "none")

    lines = [
        "## Rotation and time budget",
        "",
        f"- **Internal collection budget:** {_md(rotation.get('collection_budget_minutes'))} minutes; **budget exhausted:** {_md(rotation.get('budget_exhausted'))}; **elapsed:** {_md(rotation.get('elapsed_seconds'))} seconds.",
        f"- **Sources attempted:** {joined('attempted_sources')}.",
        f"- **Sources NOT SCANNED:** {joined('deferred_sources')}.",
        f"- **Topics attempted:** {joined('attempted_topics')}.",
        f"- **Topics NOT SCANNED:** {joined('deferred_topics')}.",
        f"- **Feed queries NOT SCANNED:** {joined('deferred_feed_queries')}.",
        f"- **OpenAlex queries NOT SCANNED:** {joined('deferred_openalex_queries')}.",
        f"- **Next source cursor:** `{_md(rotation.get('next_source_cursor'))}`; **next topic cursor:** `{_md(rotation.get('next_topic_cursor'))}`.",
        "- There is no fixed source-count or topic-count cap. Fast runs attempt everything; slow runs save partial output and resume from the first unattempted item. **Deferred always means NOT SCANNED.**",
        "",
    ]
    deep = summary.get("deep_scan") or rotation.get("deep_scan") or {}
    if deep:
        def deep_value(key: str, default: str = "0") -> str:
            return _md(_text(deep.get(key), default))

        parsers = ", ".join(str(value) for value in deep.get("pdf_parser_versions") or []) or "none"
        lines.extend([
            "### Official-page deep scan",
            "",
            f"- **Status:** {deep_value('status')}; **tasks:** {deep_value('tasks_total')}; **attempted:** {deep_value('attempted_pages')}; **read:** {deep_value('successful_pages')}; **skipped:** {deep_value('skipped_pages')}; **failed:** {deep_value('failed_pages')}; **deferred (NOT SCANNED):** {deep_value('deferred_pages')}.",
            f"- **PDF support:** {deep_value('pdf_enabled', 'not recorded')}; **documents read:** {deep_value('pdf_documents_read')}; **failed:** {deep_value('pdf_documents_failed')}; **partial:** {deep_value('pdf_documents_partial')}; **PDF pages read:** {deep_value('pdf_pages_read')}; **PDF bytes read:** {deep_value('pdf_bytes_read')}; **decompressed content-stream bytes:** {deep_value('pdf_content_stream_bytes')}; **parsers:** {_md(parsers)}.",
            f"- **Current-feed tasks:** {deep_value('current_feed_tasks')}; **direct feed-history tasks:** {deep_value('history_tasks')}; **history URLs omitted at cap:** {deep_value('history_urls_omitted')}; **body-only candidates:** {deep_value('body_only_candidates')}; **new review records:** {deep_value('new_review_records')}.",
            f"- **Scope:** {deep_value('page_scope', 'not recorded')}. **Legacy discovered URLs excluded:** {deep_value('legacy_discovered_urls_excluded')}; **legacy backlog entries excluded:** {deep_value('legacy_backlog_entries_excluded')}; **per-host wait seconds:** {deep_value('rate_limit_wait_seconds')}.",
            f"- **Phase seconds:** {deep_value('elapsed_seconds', 'not recorded')}; **next page cursor:** `{_md(deep.get('next_cursor'))}`.",
            "- No links are followed. Official HTML/XHTML and PDF body-only or cross-sentence matches remain in review with exact excerpts, normalized-text hashes, and source-binary hashes. Complete page/PDF text and binary content are not copied into JSONL. PDF extraction uses pypdf without OCR or encryption bypass; unreadable and scanned/image-only PDFs remain NOT SCANNED. Deferred, skipped, and history-capped in-scope work is NOT SCANNED. Crawler-era records remain in append-only history but are excluded from page tasks.",
            "",
        ])
    return lines


def _group_findings(records: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    groups: dict[str, dict[str, Any]] = {}
    for record in records:
        source = record.get("source", {})
        item = record.get("item", {})
        key = source.get("id", "") + "|" + (item.get("url") or item.get("openalex_id") or item.get("title") or record.get("record_id", ""))
        group = groups.setdefault(key, {
            "title": item.get("title") or "Untitled source item",
            "url": item.get("url"),
            "openalex_id": item.get("openalex_id"),
            "doi": item.get("doi"),
            "publisher": source.get("publisher"),
            "publisher_status": source.get("publisher_status"),
            "metadata_provider": source.get("metadata_provider"),
            "repository_or_source": source.get("repository_or_source"),
            "source_id": source.get("id"),
            "published": item.get("publication_date"),
            "retrieved": item.get("retrieved_at"),
            "queries": [],
            "quotes": {},
            "numbers": {},
            "access": [],
            "record_ids": [],
        })
        query = record.get("query", {})
        query_label = f"{query.get('id', 'unknown')} ({query.get('topic', 'unknown')})"
        if query_label not in group["queries"]:
            group["queries"].append(query_label)
        for quote in record.get("evidence", {}).get("quotes", []):
            group["quotes"][quote.get("quote_sha256") or quote.get("quote")] = quote
        for number in record.get("numbers", []):
            key_number = (number.get("sentence_sha256"), number.get("character_start"), number.get("raw_text"))
            group["numbers"][key_number] = number
        if record.get("access"):
            group["access"].append(record["access"])
        group["record_ids"].append(record.get("record_id"))
    return sorted(groups.values(), key=lambda group: (group.get("published") or "", group.get("title") or ""), reverse=True)


def _render_number(number: dict[str, Any]) -> list[str]:
    normalized = number.get("normalized_value")
    normalized_text = f"{normalized} {number.get('unit')}" if normalized is not None else "not normalized"
    lines = [
        f"- **Raw:** `{_md(number.get('raw_text'))}`; **normalized:** {_md(normalized_text)}.",
        f"  Geography: {_md(number.get('geography'))} (raw: {_md(number.get('geography_raw'))}); reference period: {_md(number.get('reference_period'))}; comparison period: {_md(number.get('comparison_period'))}; type: {_md(number.get('metric_type'))}.",
    ]
    return lines


def _render_access(access: list[dict[str, Any]]) -> list[str]:
    lines: list[str] = []
    seen: set[str] = set()
    for collection in access:
        locations = ([collection.get("best_oa_location")] if collection.get("best_oa_location") else []) + list(collection.get("locations", []))
        for location in locations:
            if not location:
                continue
            license_name = location.get("license") or "license not recorded"
            version = location.get("version") or "version not recorded"
            oa_flag = location.get("is_oa")
            oa_label = "yes" if oa_flag is True else "no" if oa_flag is False else "not recorded"
            for field, label in (("landing_page_url", "Advertised landing page"), ("pdf_url", "Advertised PDF")):
                url = location.get(field)
                if not url:
                    continue
                marker = f"{url}|{license_name}|{version}|{label}|{oa_label}"
                if marker in seen:
                    continue
                seen.add(marker)
                lines.append(f"- {_link(label, url)}; OpenAlex OA flag: {_md(oa_label)}; license: {_md(license_name)}; version: {_md(version)}; status: metadata only unless a download is explicitly recorded. Access was not verified.")
        content_urls = collection.get("content_urls") or {}
        for kind, url in content_urls.items():
            marker = f"{url}|openalex-cache"
            if marker in seen:
                continue
            seen.add(marker)
            if kind == "grobid_xml":
                lines.append(f"- {_link('OpenAlex cached GROBID XML', url)}; machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.")
            else:
                lines.append(f"- {_link('OpenAlex cached ' + kind, url)}; status: advertised by OpenAlex metadata, not downloaded in this run.")
        for download in collection.get("downloads", []):
            lines.append(f"- Download recorded: {_md(download.get('path'))}; SHA-256: `{_md(download.get('sha256'))}`; license: {_md(download.get('license'))}; source: {_link('downloaded file URL', download.get('source_url'))}.")
        for error in collection.get("download_errors", []):
            lines.append(f"- **Full-text download not completed:** {_md(error)}. No full-text claim is made from that failed route.")
    return lines


def _render_group(group: dict[str, Any], *, include_numbers: bool = True) -> list[str]:
    title = _text(group.get("title"), "Untitled source item")
    lines = [f"### {_link(title, group.get('url'))}", ""]
    if group.get("openalex_id"):
        lines.append(f"- **OpenAlex:** {_link(_text(group['openalex_id']), group['openalex_id'])}")
    if group.get("doi"):
        lines.append(f"- **DOI:** {_link(_text(group['doi']), group['doi'])}")
    if group.get("metadata_provider"):
        publisher = group.get("publisher") or group.get("publisher_status") or "not recorded"
        lines.append(f"- **Metadata provider:** {_md(group.get('metadata_provider'))}; **publisher:** {_md(publisher)}; **repository/source:** {_md(group.get('repository_or_source'))}; **source ID:** `{_md(group.get('source_id'))}`.")
        lines.append("- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.")
    else:
        lines.append(f"- **Publisher:** {_md(group.get('publisher'))}; **source ID:** `{_md(group.get('source_id'))}`.")
    lines.extend([
        f"- **Published:** {_md(group.get('published'))}; **retrieved:** {_md(group.get('retrieved'))}.",
        f"- **Queries:** {_md(', '.join(group.get('queries', [])))}.",
        "- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.",
        "",
    ])
    for quote in group["quotes"].values():
        lines.append(f"**Exact normalized substring; evidence scope: `{quote.get('evidence_scope')}`; field: `{quote.get('field')}`; all required groups in this quote: `{quote.get('all_required_groups_in_quote')}`.**")
        lines.append("")
        lines.extend(_quote_block(quote.get("quote", "")))
        lines.append("")
        phrases = sorted({match.get("phrase", "") for match in quote.get("matched_phrases", [])})
        lines.append(f"Matched phrase(s): {_md(', '.join(phrases))}. Quote SHA-256: `{_md(quote.get('quote_sha256'))}`; field SHA-256: `{_md(quote.get('field_sha256'))}`.")
        lines.append("")
    if include_numbers and group["numbers"]:
        lines.append("**Structured numbers (explicit labels only):**")
        lines.append("")
        for number in group["numbers"].values():
            lines.extend(_render_number(number))
        lines.append("")
    access_lines = _render_access(group.get("access", []))
    if access_lines:
        lines.append("**Access routes:**")
        lines.append("")
        lines.extend(access_lines)
        lines.append("")
    return lines


def render_latest(summary: dict[str, Any], new_findings: list[dict[str, Any]], new_reviews: list[dict[str, Any]], totals: dict[str, int]) -> str:
    lines = [
        "# EU Source Monitor: latest run",
        "",
        f"- **Run ID:** `{_md(summary.get('run_id'))}`",
        f"- **Started:** {_md(summary.get('started_at'))}; **completed:** {_md(summary.get('completed_at'))}.",
        f"- **Mode:** {_md(summary.get('mode'))}.",
        f"- **New main findings:** {totals.get('new_findings', 0)}; **new review records:** {totals.get('new_review', 0)}; **total stockpiled findings:** {totals.get('all_findings', 0)}.",
        f"- **New feed-item inventory versions:** {totals.get('new_feed_item_versions', 0)}; **all inventory versions:** {totals.get('all_feed_item_versions', 0)}; **distinct source/item IDs:** {totals.get('all_feed_item_unique_source_items', 0)}.",
        "",
        _status_banner(summary),
        "The main digest contains exact normalized source substrings only. It does not contain model-written summaries. Ambiguous matches and numbers are in [review.md](review.md); the full append-only reading view is [stockpile.md](stockpile.md). Complete normalized feed fields and their hashes are preserved in [data/findings.jsonl](../data/findings.jsonl) and earlier compressed chunks under `data/history/findings/`. Official HTML/XHTML and PDF scans store exact excerpts, normalized-text hashes, and source-binary hashes, not complete page/PDF text or binary content. Unmatched feed items and legacy crawler-era records are preserved in [data/feed-items.jsonl](../data/feed-items.jsonl); only direct feed-history URLs are reused as page tasks.",
        "",
        "## Collector status",
        "",
    ]
    for status in summary.get("statuses", []):
        lines.append(f"- **{_md(status.get('id'))}:** `{_md(status.get('status'))}`. {_md(status.get('detail'))}")
    lines.append("")
    lines.extend(_rotation_lines(summary))
    lines.extend(["## New main findings", ""])
    groups = _group_findings(new_findings)
    if not groups:
        lines.extend(["No new main findings passed the exact-match and evidence rules in this run. This is not proof that nothing relevant was published.", ""])
    for group in groups:
        lines.extend(_render_group(group))
    lines.extend(["## New review records", "", f"{len(new_reviews)} new review record(s). See [review.md](review.md) for exact evidence and quarantine reasons.", ""])
    return "\n".join(lines).rstrip() + "\n"


def render_stockpile(summary: dict[str, Any], findings: list[dict[str, Any]]) -> str:
    lines = [
        "# EU Source Monitor: full finding stockpile",
        "",
        f"Generated by run `{_md(summary.get('run_id'))}`. {len(findings)} stored finding record(s); repeated displays of the same item are merged here by source and item URL.",
        "",
        _status_banner(summary),
        "Every entry is source-bound. Quotes are exact substrings after HTML removal, entity decoding and whitespace collapsing. No model-written summary is substituted for source text.",
        "",
    ]
    by_topic: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in findings:
        by_topic[record.get("query", {}).get("topic", "Uncategorized")].append(record)
    for topic in sorted(by_topic):
        lines.extend([f"## {_md(topic)}", ""])
        for group in _group_findings(by_topic[topic]):
            lines.extend(_render_group(group))
    return "\n".join(lines).rstrip() + "\n"


def render_review(summary: dict[str, Any], reviews: list[dict[str, Any]]) -> str:
    lines = [
        "# EU Source Monitor: quarantine and review",
        "",
        f"Generated by run `{_md(summary.get('run_id'))}`. {len(reviews)} stored review record(s).",
        "",
        _status_banner(summary),
        "These records did not pass a main-digest rule. Reasons are explicit. A review record is not a rejection of the source; it means the monitor will not silently guess the missing mapping or context.",
        "",
    ]
    ordered = sorted(reviews, key=lambda record: (record.get("ingest", {}).get("run_id", ""), record.get("record_id", "")), reverse=True)
    for record in ordered:
        item = record.get("item", {})
        source = record.get("source", {})
        lines.append(f"### {_link(_text(item.get('title'), 'Review record'), item.get('url'))}")
        lines.append("")
        if source.get("metadata_provider"):
            publisher = source.get("publisher") or source.get("publisher_status") or "not recorded"
            lines.append(f"- **Type:** `{_md(record.get('record_type'))}`; **metadata provider:** {_md(source.get('metadata_provider'))}; **publisher:** {_md(publisher)}; **repository/source:** {_md(source.get('repository_or_source'))}; **source ID:** `{_md(source.get('id'))}`.")
            lines.append("- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.")
        else:
            lines.append(f"- **Type:** `{_md(record.get('record_type'))}`; **publisher:** {_md(source.get('publisher'))}; **source ID:** `{_md(source.get('id'))}`.")
        if record.get("record_type") == "page_candidate_review":
            quote_scopes = {
                quote.get("evidence_scope")
                for quote in record.get("evidence", {}).get("quotes", [])
            }
            page_evidence = record.get("evidence", {}).get("page", {})
            if "official_pdf_text" in quote_scopes or page_evidence.get("evidence_scope") == "official_pdf_text":
                lines.append("- **Official-PDF evidence boundary:** Text extracted with pypdf and automatically normalized; exact-phrase body-only or cross-sentence match held for review. No OCR, encryption bypass, or numeric-fact promotion was used. Exact excerpts, normalized-text and source-binary hashes, page counts, and parser metadata are stored, not the complete PDF.")
            else:
                lines.append("- **Official-page evidence boundary:** Automatically normalized HTML/XHTML text; exact-phrase body-only or cross-sentence match held for review. No numeric facts were promoted. Exact excerpts and hashes are stored, not the complete page.")
        if record.get("parent_record_id"):
            lines.append(f"- **Parent main record:** `{_md(record.get('parent_record_id'))}`; its complete normalized source fields are in `data/findings.jsonl` and earlier chunks under `data/history/findings/`.")
        lines.append(f"- **Published:** {_md(item.get('publication_date'))}; **retrieved:** {_md(item.get('retrieved_at'))}.")
        lines.append(f"- **Reasons:** {_md(', '.join(record.get('reasons', [])))}.")
        query = record.get("query")
        if query:
            lines.append(f"- **Query:** `{_md(query.get('id'))}` ({_md(query.get('topic'))}).")
        for quote in record.get("evidence", {}).get("quotes", []):
            lines.append("")
            lines.append(f"**Review evidence; exact normalized substring; scope: `{quote.get('evidence_scope')}`; field: `{quote.get('field')}`; all required groups in quote: `{quote.get('all_required_groups_in_quote')}`.**")
            lines.append("")
            lines.extend(_quote_block(quote.get("quote", "")))
            lines.append("")
            lines.append(f"Quote SHA-256: `{_md(quote.get('quote_sha256'))}`; field SHA-256: `{_md(quote.get('field_sha256'))}`.")
            lines.append("")
        number = record.get("number")
        if number:
            lines.append(f"- **Quarantined raw number:** `{_md(number.get('raw_text'))}`; normalized value: {_md(number.get('normalized_value'))}.")
            lines.append("")
            lines.extend(_quote_block(number.get("sentence", "")))
            lines.append("")
        access_lines = _render_access([record["access"]]) if record.get("access") else []
        if access_lines:
            lines.extend(access_lines)
            lines.append("")
    if not reviews:
        lines.append("No review records are stored.")
    return "\n".join(lines).rstrip() + "\n"
