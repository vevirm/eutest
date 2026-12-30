"""Bounded scanning of official URLs supplied by feeds and direct feed history.

Recursive link discovery is deliberately not part of this module. This keeps the
page queue small, deterministic, and easy to audit. Body-only discoveries always
remain in review.
"""

from __future__ import annotations

import time
from collections import deque
from typing import Any, Callable

from .execution import track_execution_error
from .feeds import FeedItem, html_to_article_text
from .http import FetchResult, SourceFetchError, decode_bytes, fetch_bytes
from .matching import group_matches, groups_present, matched_sentence_quotes
from .pdf import PdfExtraction, extract_pdf_text
from .pipeline import _feed_item_record, _finalize_record, _query_record, _source_record
from .rotation import DeadlineExceeded, RunDeadline, cursor_after_attempts, provisional_cursor, rotate_items
from .storage import Storage
from .util import (
    host_allowed,
    is_https,
    parse_datetime,
    redact,
    sha256_bytes,
    sha256_text,
    url_host,
)

PAGE_NORMALIZATION_VERSION = (
    "html-article-text-v1: entities decoded; script, style, navigation and footer "
    "content excluded where detectable; main/article preferred; whitespace collapsed"
)

PAGE_SCOPE = "current feed URLs and direct feed-history URLs only; recursive link discovery disabled"


def _page_key(source_id: str, url: str) -> str:
    return f"page:{source_id}:{sha256_text(url)[:24]}"


def _interleave_sources(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Round-robin sources so one large history cannot starve the other feeds."""
    groups: dict[str, deque[dict[str, Any]]] = {}
    for task in tasks:
        groups.setdefault(str(task["source"]["id"]), deque()).append(task)
    ordered: list[dict[str, Any]] = []
    while groups:
        for sid in list(groups):
            group = groups[sid]
            ordered.append(group.popleft())
            if not group:
                del groups[sid]
    return ordered


def _is_legacy_discovered_record(record: dict[str, Any]) -> bool:
    """Identify crawler-era records without deleting their append-only history."""
    item = record.get("item") or {}
    metadata = record.get("metadata") or {}
    return bool(
        item.get("discovery")
        or item.get("content_type") == "official_linked_page"
        or metadata.get("discovered_from")
    )


def _feed_item_from_record(record: dict[str, Any]) -> FeedItem | None:
    if _is_legacy_discovered_record(record):
        return None
    item = record.get("item") or {}
    url = item.get("url")
    if not is_https(str(url or "")):
        return None
    evidence_fields = (record.get("evidence") or {}).get("source_fields") or {}
    inventory_fields = record.get("fields") or {}

    def field_text(name: str) -> str:
        value = evidence_fields.get(name) or {}
        return str(value.get("text") or inventory_fields.get(name) or "")

    title = str(item.get("title") or field_text("title") or "")
    summary = str(field_text("summary") or item.get("summary") or "")
    published_raw = item.get("publication_date_raw") or item.get("publication_date")
    return FeedItem(
        item_id=str(item.get("item_id") or url),
        title=title,
        url=str(url),
        summary=summary,
        published_raw=str(published_raw) if published_raw else None,
        published=parse_datetime(str(published_raw)) if published_raw else None,
        fields={"title": title, "summary": summary},
        metadata=dict(record.get("metadata") or {}),
    )


def build_page_tasks(
    *,
    config: dict[str, Any],
    storage: Storage,
    feed_cache: dict[str, dict[str, Any]],
    source_order: list[dict[str, Any]],
    start: Any,
    audit: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Build unique current and direct-history tasks without rewriting records."""
    settings = config["settings"]
    deep_settings = settings.get("deep_scan", {})
    if audit is not None:
        audit.update({
            "history_urls_omitted": 0,
            "history_url_omission_sample": [],
            "legacy_discovered_urls_excluded": 0,
            "legacy_discovered_url_sample": [],
        })
    sources = {source["id"]: source for source in source_order if source.get("enabled", False)}
    tasks: dict[str, dict[str, Any]] = {}

    # Current feed items come first and retain their complete parsed feed fields.
    for source in source_order:
        sid = source["id"]
        cached = feed_cache.get(sid) or {}
        parsed = cached.get("parsed")
        if not parsed:
            continue
        for item in parsed.items:
            if not item.url or not is_https(item.url):
                continue
            if not host_allowed(item.url, set(source.get("allowed_item_hosts", []))):
                continue
            if item.published and item.published < start:
                continue
            key = _page_key(sid, item.url)
            tasks[key] = {
                "key": key,
                "source": source,
                "item": item,
                "url": item.url,
                "origin": "current_feed",
            }

    if not deep_settings.get("include_history", True):
        return list(tasks.values())

    # Filter first, then collapse duplicate URLs, then apply the history cap.
    # Crawler-era discoveries, OpenAlex and numeric duplicates never consume the
    # direct-history allowance. Append-only records themselves are not changed.
    records = (
        storage.all_records("findings")
        + storage.all_records("review")
        + storage.all_feed_items()
    )
    eligible: list[tuple[tuple[str, str], str, dict[str, Any], FeedItem]] = []
    legacy_excluded: dict[str, str] = {}
    feed_record_types = {"feed_finding", "candidate_review", "page_candidate_review"}
    for record in records:
        if not record.get("feed_item_version_id") and record.get("record_type") not in feed_record_types:
            continue
        source_record = record.get("source") or {}
        sid = str(source_record.get("id") or "")
        source = sources.get(sid)
        if not source:
            continue
        if _is_legacy_discovered_record(record):
            url = str((record.get("item") or {}).get("url") or "")
            if is_https(url) and host_allowed(url, set(source.get("allowed_item_hosts", []))):
                legacy_excluded[_page_key(sid, url)] = url
            continue
        item = _feed_item_from_record(record)
        if not item or not item.url:
            continue
        if item.published and item.published < start:
            continue
        if not host_allowed(item.url, set(source.get("allowed_item_hosts", []))):
            continue
        key = _page_key(sid, item.url)
        if key in tasks:
            continue
        sort_key = (
            str((record.get("ingest") or {}).get("run_id") or ""),
            str(record.get("record_id") or record.get("feed_item_version_id") or ""),
        )
        eligible.append((sort_key, key, source, item))
    eligible.sort(key=lambda entry: entry[0], reverse=True)
    unique_history: dict[str, tuple[dict[str, Any], FeedItem]] = {}
    for _, key, source, item in eligible:
        unique_history.setdefault(key, (source, item))
    history_limit = int(deep_settings.get("history_max_urls", 20000))
    history_entries = list(unique_history.items())
    if audit is not None:
        omitted = history_entries[history_limit:]
        audit["history_urls_omitted"] = len(omitted)
        audit["history_url_omission_sample"] = [item.url for _, (_, item) in omitted[:20]]
        audit["legacy_discovered_urls_excluded"] = len(legacy_excluded)
        audit["legacy_discovered_url_sample"] = sorted(legacy_excluded.values())[:20]
    for key, (source, item) in history_entries[:history_limit]:
        tasks[key] = {
            "key": key,
            "source": source,
            "item": item,
            "url": item.url,
            "origin": "append_only_history",
        }
    return list(tasks.values())


def _fixture_page(fixture_dir: Any, url: str) -> FetchResult:
    from pathlib import Path

    pages = Path(fixture_dir) / "pages"
    html_path = pages / f"{sha256_text(url)}.html"
    pdf_path = pages / f"{sha256_text(url)}.pdf"
    if html_path.exists():
        return FetchResult(
            content=html_path.read_bytes(),
            final_url=url,
            status=200,
            content_type="text/html; charset=utf-8",
        )
    if pdf_path.exists():
        return FetchResult(
            content=pdf_path.read_bytes(),
            final_url=url,
            status=200,
            content_type="application/pdf",
        )
    raise SourceFetchError(f"Missing offline page fixture: {html_path.name} or {pdf_path.name}")


def _page_quotes(
    text: str,
    query: dict[str, Any],
    maximum: int,
    *,
    normalization: str = PAGE_NORMALIZATION_VERSION,
    evidence_scope: str = "official_page_text",
) -> tuple[list[dict[str, Any]], bool, bool]:
    # Avoid sentence-by-sentence regex work when any required group is absent.
    # This is only a prefilter; the existing exact sentence matcher still decides.
    if not groups_present({"page_text": text}, query["required_groups"]):
        return [], False, False
    quotes, all_in_one, truncated = matched_sentence_quotes(
        {"page_text": text}, query["required_groups"], maximum=maximum
    )
    field_hash = sha256_text(text)
    for quote in quotes:
        quote["normalization"] = normalization
        quote["evidence_scope"] = evidence_scope
        quote["field_sha256"] = field_hash
        quote["source_substring_verified"] = quote.get("quote", "") in text
    return quotes, all_in_one, truncated


def _candidate_record(
    *,
    task: dict[str, Any],
    query: dict[str, Any],
    text: str,
    quotes: list[dict[str, Any]],
    reasons: list[str],
    fetched: FetchResult,
    extraction_scope: str,
    run_id: str,
    retrieved_at: str,
    mode: str,
    pdf: PdfExtraction | None = None,
) -> dict[str, Any]:
    normalization = pdf.normalization if pdf else PAGE_NORMALIZATION_VERSION
    evidence_scope = pdf.evidence_scope if pdf else "official_page_text"
    source_config = task["source"]
    item = task["item"]
    page_fields = {"page_text": text}
    _, per_group = group_matches(page_fields, query["required_groups"])
    source = _source_record(source_config, fixture=mode == "offline_fixture")
    source["retrieval_url"] = fetched.final_url
    if mode == "offline_fixture":
        source["ingest_channel"] = "offline_official_pdf_fixture" if pdf else "offline_official_page_fixture"
    else:
        source["ingest_channel"] = "live_https_official_pdf" if pdf else "live_https_official_page"
    item_record = _feed_item_record(item, retrieved_at)
    item_record.update({
        "page_final_url": fetched.final_url,
        "page_http_status": fetched.status,
        "page_content_type": fetched.content_type,
        "page_text_sha256": sha256_text(text),
        "page_text_characters": len(text),
        "page_binary_sha256": sha256_bytes(fetched.content),
        "page_binary_bytes": len(fetched.content),
    })
    if pdf:
        item_record.update({
            "pdf_page_count": pdf.page_count,
            "pdf_extracted_pages": pdf.extracted_pages,
            "pdf_content_stream_bytes": pdf.content_stream_bytes,
            "pdf_parser_version": pdf.parser_version,
        })
    text_hash = sha256_text(text)
    source_fields = {
        "page_text": {
            "sha256": text_hash,
            "characters": len(text),
            "normalization": normalization,
            "evidence_scope": evidence_scope,
            "complete_text_stored": False,
            "storage_boundary": (
                "Exact excerpts, the normalized-text hash, and the source-binary hash are stored; "
                "the complete HTML page or PDF is not copied into JSONL."
            ),
        }
    }
    record = {
        "record_type": "page_candidate_review",
        "status": "review",
        "source": source,
        "item": item_record,
        "query": _query_record(query, per_group, feed_context=source_config.get("publisher")),
        "reasons": reasons,
        "numbers": [],
        "evidence": {
            "quotes": quotes,
            "source_fields": source_fields,
            "page": {
                "requested_url": task["url"],
                "final_url": fetched.final_url,
                "http_status": fetched.status,
                "content_type": fetched.content_type,
                "extraction_scope": extraction_scope,
                "evidence_scope": evidence_scope,
                "normalization": normalization,
                "text_sha256": text_hash,
                "binary_sha256": sha256_bytes(fetched.content),
                "binary_bytes": len(fetched.content),
                "numeric_facts_promoted": False,
            },
        },
        "ingest": {"run_id": run_id, "mode": mode, "phase": "official_page_deep_scan"},
        "dedup_key": [
            "page_candidate_review",
            source_config["id"],
            item.item_id,
            query["id"],
            text_hash,
            sorted(reasons),
            [quote["quote_sha256"] for quote in quotes],
        ] + ([evidence_scope] if pdf else []),
    }
    if pdf:
        record["evidence"]["page"].update({
            "pdf_page_count": pdf.page_count,
            "pdf_extracted_pages": pdf.extracted_pages,
            "pdf_content_stream_bytes": pdf.content_stream_bytes,
            "pdf_parser_version": pdf.parser_version,
            "ocr_used": False,
            "encryption_bypass_used": False,
        })
    return _finalize_record(record)


def run_deep_scan(
    *,
    config: dict[str, Any],
    storage: Storage,
    feed_cache: dict[str, dict[str, Any]],
    source_order: list[dict[str, Any]],
    deadline: RunDeadline,
    run_id: str,
    retrieved_at: str,
    mode: str,
    fixture_dir: Any,
    start: Any,
    emit_status: Callable[..., None],
    store_review: Callable[[dict[str, Any]], bool],
    secrets: tuple[str, ...] = (),
    execution_errors: list[dict[str, str]] | None = None,
    sleep: Callable[[float], None] | None = None,
) -> dict[str, Any]:
    """Scan in-scope official pages until work or the safe deadline runs out."""
    if execution_errors is None:
        execution_errors = []
    settings = config["settings"]
    deep_settings = settings.get("deep_scan", {})
    enabled_queries = [
        query for query in config["queries"]
        if query.get("enabled", False) and "feed" in query.get("channels", ["feed"])
    ]
    started_elapsed = deadline.elapsed_seconds()
    task_audit: dict[str, Any] = {}
    tasks = build_page_tasks(
        config=config,
        storage=storage,
        feed_cache=feed_cache,
        source_order=source_order,
        start=start,
        audit=task_audit,
    )
    state = storage.state.setdefault("deep_scan", {"cursor": None})

    # One-time, non-destructive migration for crawler-era state. The old active
    # backlog is retained under an explicitly excluded name and never loaded.
    if "discovered_backlog" in state:
        retired = state.pop("discovered_backlog")
        previous = state.get("legacy_discovered_backlog_excluded") or []
        state["legacy_discovered_backlog_excluded"] = (
            previous + retired if isinstance(previous, list) and isinstance(retired, list) else retired
        )
    legacy_backlog = state.get("legacy_discovered_backlog_excluded") or []
    legacy_backlog_count = len(legacy_backlog) if isinstance(legacy_backlog, list) else 0

    emit_status(
        "deep_scan_discovery",
        "disabled",
        "Recursive link discovery is DISABLED. Page scope is current feed URLs and direct feed-history URLs only. "
        f"Linked-only pages are outside this scope; {legacy_backlog_count} legacy backlog entries are retained but excluded.",
        phase="deep_scan",
        legacy_backlog_entries_excluded=legacy_backlog_count,
    )

    rotated = rotate_items(tasks, state.get("cursor"), id_key="key")
    ordered = _interleave_sources(rotated)
    if ordered:
        state["cursor"] = provisional_cursor(ordered, id_key="key")
        storage.save_state()

    max_pages = int(deep_settings.get("max_pages_per_run", 2000))
    max_page_bytes = int(deep_settings.get("max_page_bytes", 3_000_000))
    pdf_enabled = bool(deep_settings.get("pdf_enabled", False))
    max_pdf_bytes = int(deep_settings.get("max_pdf_bytes", 50_000_000))
    max_pdf_pages = int(deep_settings.get("max_pdf_pages", 500))
    max_pdf_content_stream_bytes = int(deep_settings.get("max_pdf_content_stream_bytes", 100_000_000))
    min_text_characters = int(deep_settings.get("min_text_characters", 200))
    max_text_characters = int(deep_settings.get("max_text_characters", 500_000))
    max_quotes = int(deep_settings.get("max_quotes_per_query", 3))
    host_interval = float(deep_settings.get("min_seconds_between_host_fetches", 1.0))
    if fixture_dir:
        host_interval = 0.0
    sleeper = sleep or time.sleep
    http_timeout = int(settings.get("http_timeout_seconds", 45))
    user_agent = settings.get("user_agent", "EuSourceMonitor/0.2")

    summary: dict[str, Any] = {
        "enabled": True,
        "status": "complete",
        "page_scope": PAGE_SCOPE,
        "recursive_discovery": "disabled",
        "tasks_total": len(ordered),
        "initial_tasks": len(ordered),
        "current_feed_tasks": sum(task["origin"] == "current_feed" for task in ordered),
        "history_tasks": sum(task["origin"] == "append_only_history" for task in ordered),
        "history_urls_omitted": int(task_audit.get("history_urls_omitted", 0)),
        "history_url_omission_sample": list(task_audit.get("history_url_omission_sample") or []),
        "legacy_discovered_urls_excluded": int(task_audit.get("legacy_discovered_urls_excluded", 0)),
        "legacy_discovered_url_sample": list(task_audit.get("legacy_discovered_url_sample") or []),
        "legacy_backlog_entries_excluded": legacy_backlog_count,
        "attempted_pages": 0,
        "successful_pages": 0,
        "failed_pages": 0,
        "skipped_pages": 0,
        "deferred_pages": 0,
        "pdf_enabled": pdf_enabled,
        "pdf_documents_read": 0,
        "pdf_documents_failed": 0,
        "pdf_documents_partial": 0,
        "pdf_pages_read": 0,
        "pdf_bytes_read": 0,
        "pdf_content_stream_bytes": 0,
        "pdf_parser_versions": [],
        "body_only_candidates": 0,
        "new_review_records": 0,
        "already_feed_eligible_matches": 0,
        "evidence_limited_matches": 0,
        "budget_exhausted": False,
        "page_limit_exhausted": False,
        "rate_limit_wait_seconds": 0.0,
        "execution_errors": execution_errors,
        "attempted_sources": [],
        "deferred_sample": [],
        "deferred_url_sample": [],
        "next_cursor": None,
    }
    attempted: set[str] = set()
    attempted_sources: set[str] = set()
    last_host_fetch: dict[str, float] = {}
    stop = False
    index = 0

    def save_checkpoint() -> None:
        state["cursor"] = cursor_after_attempts(ordered, attempted, id_key="key")
        state["last_run_id"] = run_id
        storage.save_state()

    while index < len(ordered):
        task = ordered[index]
        index += 1
        if stop:
            break
        if summary["attempted_pages"] >= max_pages:
            summary["page_limit_exhausted"] = True
            stop = True
            break
        if deadline.expired():
            summary["budget_exhausted"] = True
            stop = True
            break

        key = task["key"]
        source = task["source"]
        sid = source["id"]
        item = task["item"]
        host = url_host(task["url"])
        try:
            last_fetch = last_host_fetch.get(host)
            if last_fetch is not None and host_interval > 0:
                wait = max(0.0, host_interval - (deadline.clock() - last_fetch))
                if wait > 0:
                    if deadline.enabled and wait >= deadline.remaining_seconds():
                        raise DeadlineExceeded("Rate-limit wait would exhaust the collection budget")
                    before_wait = deadline.clock()
                    sleeper(wait)
                    summary["rate_limit_wait_seconds"] += max(0.0, deadline.clock() - before_wait)
                    deadline.check()
            last_host_fetch[host] = deadline.clock()
        except DeadlineExceeded:
            summary["budget_exhausted"] = True
            stop = True
            break

        attempted.add(key)
        attempted_sources.add(sid)
        summary["attempted_pages"] += 1
        page_candidates = 0
        new_records = 0
        already_eligible = 0
        evidence_limited = 0
        content_type = ""
        pdf: PdfExtraction | None = None
        normalization = PAGE_NORMALIZATION_VERSION
        evidence_scope = "official_page_text"
        try:
            deadline.check()
            if fixture_dir:
                fetched = _fixture_page(fixture_dir, task["url"])
            else:
                fetched = fetch_bytes(
                    task["url"],
                    allowed_hosts=set(source.get("allowed_item_hosts", [])),
                    timeout_seconds=deadline.timeout_seconds(http_timeout),
                    max_bytes=max_page_bytes,
                    pdf_max_bytes=max_pdf_bytes if pdf_enabled else None,
                    user_agent=user_agent,
                    headers={
                        "Accept": (
                            "text/html, application/xhtml+xml, application/pdf"
                            if pdf_enabled else "text/html, application/xhtml+xml"
                        )
                    },
                    secrets=secrets,
                )
            deadline.check()
            content_type = fetched.content_type.split(";", 1)[0].strip().lower()
            is_html = content_type in {"text/html", "application/xhtml+xml"}
            is_pdf = content_type == "application/pdf" and pdf_enabled
            selected_max_bytes = max_pdf_bytes if is_pdf else max_page_bytes
            if len(fetched.content) > selected_max_bytes:
                raise SourceFetchError(
                    f"Response exceeded {selected_max_bytes} bytes for {content_type or 'missing Content-Type'}"
                )
            if not is_html and not is_pdf:
                summary["skipped_pages"] += 1
                returned_type = content_type or "missing Content-Type"
                if content_type == "application/pdf" and not pdf_enabled:
                    reason = "PDF support is disabled"
                else:
                    accepted = "HTML/XHTML and PDF" if pdf_enabled else "HTML/XHTML"
                    reason = f"the page scanner reads explicit {accepted} responses only"
                emit_status(
                    key,
                    "skipped",
                    redact(f"NOT SCANNED: official item returned {returned_type}; {reason}", secrets),
                    phase="deep_scan",
                    source_id=sid,
                    url=task["url"],
                    origin=task["origin"],
                    content_type=content_type,
                )
                continue
            if is_pdf:
                pdf = extract_pdf_text(
                    fetched.content,
                    max_pages=max_pdf_pages,
                    max_content_stream_bytes=max_pdf_content_stream_bytes,
                    max_text_characters=max_text_characters,
                    check_deadline=deadline.check,
                )
                text = pdf.text
                extraction_scope = pdf.extraction_scope
                normalization = pdf.normalization
                evidence_scope = pdf.evidence_scope
                source_label = "Official PDF"
            else:
                try:
                    html = decode_bytes(fetched.content, fetched.content_type)
                except UnicodeError as exc:
                    raise SourceFetchError(f"Invalid official-page text encoding: {exc}") from exc
                text, extraction_scope = html_to_article_text(html)
                source_label = "Official HTML/XHTML page"
            if len(text) < min_text_characters:
                raise SourceFetchError(
                    f"{source_label} yielded only {len(text)} readable characters; minimum is {min_text_characters}"
                )
            if len(text) > max_text_characters:
                raise SourceFetchError(
                    f"{source_label} yielded {len(text)} readable characters; limit is {max_text_characters}"
                )

            for query in enabled_queries:
                deadline.check()
                quotes, page_all_in_one, truncated = _page_quotes(
                    text,
                    query,
                    max_quotes,
                    normalization=normalization,
                    evidence_scope=evidence_scope,
                )
                if not quotes:
                    continue
                _, feed_all_in_one, _ = matched_sentence_quotes(
                    item.fields, query["required_groups"], maximum=1
                )
                if feed_all_in_one:
                    already_eligible += 1
                    continue
                reasons = ["official_pdf_body_only_match" if pdf else "official_page_body_only_match"]
                if not page_all_in_one:
                    reasons.append("required_phrases_do_not_share_one_sentence")
                if item.published is None:
                    reasons.append("publication_date_missing_or_unparsed")
                if truncated:
                    reasons.append("evidence_quote_limit_exceeded")
                usable_quotes = [
                    quote for quote in quotes
                    if len(quote.get("quote", "")) <= 2000
                    and quote.get("source_substring_verified")
                ]
                if len(usable_quotes) != len(quotes):
                    reasons.append("evidence_quote_exceeds_2000_characters")
                if not usable_quotes:
                    evidence_limited += 1
                    continue
                page_candidates += 1
                record = _candidate_record(
                    task=task,
                    query=query,
                    text=text,
                    quotes=usable_quotes,
                    reasons=sorted(set(reasons)),
                    fetched=fetched,
                    extraction_scope=extraction_scope,
                    run_id=run_id,
                    retrieved_at=retrieved_at,
                    mode=mode,
                    pdf=pdf,
                )
                if store_review(record):
                    new_records += 1

            summary["successful_pages"] += 1
            if pdf:
                summary["pdf_documents_read"] += 1
                summary["pdf_pages_read"] += pdf.page_count
                summary["pdf_bytes_read"] += len(fetched.content)
                summary["pdf_content_stream_bytes"] += pdf.content_stream_bytes
                if pdf.parser_version not in summary["pdf_parser_versions"]:
                    summary["pdf_parser_versions"].append(pdf.parser_version)
            summary["body_only_candidates"] += page_candidates
            summary["new_review_records"] += new_records
            summary["already_feed_eligible_matches"] += already_eligible
            summary["evidence_limited_matches"] += evidence_limited
            if pdf:
                detail = (
                    f"Official PDF scanned: {len(text)} normalized characters from {pdf.page_count} pages; "
                    f"text SHA-256 {sha256_text(text)}; binary SHA-256 {sha256_bytes(fetched.content)}; "
                    f"binary bytes={len(fetched.content)}; decompressed content-stream bytes={pdf.content_stream_bytes}; "
                    f"parser=pypdf {pdf.parser_version}; extraction={extraction_scope}; "
                    f"body-only candidates={page_candidates}; new review records={new_records}; "
                    f"already feed-eligible matches={already_eligible}; evidence-limited matches={evidence_limited}. "
                    "No links were followed, no OCR or encryption bypass was used, and the complete PDF was not copied into JSONL."
                )
            else:
                detail = (
                    f"Official page scanned: {len(text)} normalized characters; SHA-256 {sha256_text(text)}; "
                    f"extraction={extraction_scope}; body-only candidates={page_candidates}; "
                    f"new review records={new_records}; already feed-eligible matches={already_eligible}; "
                    f"evidence-limited matches={evidence_limited}. "
                    "No links were followed. Complete page text was not copied into JSONL."
                )
            if evidence_limited:
                detail += " Evidence-limited matches were NOT STORED as review records."
            status_metadata = {
                "content_type": content_type,
                "page_binary_sha256": sha256_bytes(fetched.content),
                "page_binary_bytes": len(fetched.content),
            }
            if pdf:
                status_metadata.update({
                    "pdf_page_count": pdf.page_count,
                    "pdf_extracted_pages": pdf.extracted_pages,
                    "pdf_content_stream_bytes": pdf.content_stream_bytes,
                    "pdf_parser_version": pdf.parser_version,
                    "evidence_scope": evidence_scope,
                })
            emit_status(
                key,
                "incomplete" if evidence_limited else "ok",
                redact(detail, secrets),
                phase="deep_scan",
                source_id=sid,
                url=task["url"],
                origin=task["origin"],
                page_sha256=sha256_text(text),
                page_characters=len(text),
                counts={
                    "body_only_candidates": page_candidates,
                    "new_review_records": new_records,
                    "already_feed_eligible_matches": already_eligible,
                    "evidence_limited_matches": evidence_limited,
                },
                **status_metadata,
            )
        except Exception as exc:
            # Preserve accounting for any review records appended before a failure.
            summary["body_only_candidates"] += page_candidates
            summary["new_review_records"] += new_records
            summary["already_feed_eligible_matches"] += already_eligible
            summary["evidence_limited_matches"] += evidence_limited
            if isinstance(exc, DeadlineExceeded):
                summary["budget_exhausted"] = True
                stop = True
                if content_type == "application/pdf" and pdf_enabled:
                    summary["pdf_documents_partial"] += 1
                emit_status(
                    key,
                    "incomplete",
                    "PARTIAL, NOT FULLY SCANNED: internal collection budget exhausted during official-page scanning.",
                    phase="deep_scan",
                    source_id=sid,
                    url=task["url"],
                    origin=task["origin"],
                    content_type=content_type,
                )
            else:
                track_execution_error(
                    execution_errors, exc, phase="deep_scan", context=task["url"], secrets=secrets
                )
                summary["failed_pages"] += 1
                if content_type == "application/pdf" and pdf_enabled:
                    summary["pdf_documents_failed"] += 1
                error_label = "OFFICIAL PDF NOT SCANNED" if content_type == "application/pdf" and pdf_enabled else "OFFICIAL PAGE NOT SCANNED"
                emit_status(
                    key,
                    "error",
                    redact(f"{error_label}: {exc}", secrets),
                    phase="deep_scan",
                    source_id=sid,
                    url=task["url"],
                    origin=task["origin"],
                    content_type=content_type,
                )
        finally:
            # Bound crash loss without rewriting state after every page.
            if summary["attempted_pages"] % 25 == 0:
                save_checkpoint()

    attempted_keys = set(attempted)
    deferred = [task for task in ordered if task["key"] not in attempted_keys]
    summary["tasks_total"] = len(ordered)
    summary["deferred_pages"] = len(deferred)
    summary["deferred_sample"] = [task["key"] for task in deferred[:20]]
    summary["deferred_url_sample"] = [task["url"] for task in deferred[:20]]
    summary["attempted_sources"] = sorted(attempted_sources)
    summary["rate_limit_wait_seconds"] = round(summary["rate_limit_wait_seconds"], 3)
    final_cursor = cursor_after_attempts(ordered, attempted_keys, id_key="key")
    state["cursor"] = final_cursor
    state["last_run_id"] = run_id
    storage.save_state()
    summary["next_cursor"] = final_cursor
    summary["elapsed_seconds"] = round(max(0.0, deadline.elapsed_seconds() - started_elapsed), 3)

    if (
        summary["budget_exhausted"]
        or summary["page_limit_exhausted"]
        or summary["failed_pages"]
        or summary["skipped_pages"]
        or summary["history_urls_omitted"]
        or summary["evidence_limited_matches"]
        or deferred
    ):
        summary["status"] = "incomplete"

    summary["pdf_parser_versions"] = sorted(summary["pdf_parser_versions"])
    parser_versions = ", ".join(summary["pdf_parser_versions"]) or "none"
    detail = (
        f"Official-page phase ({PAGE_SCOPE}): attempted={summary['attempted_pages']}, read={summary['successful_pages']}, "
        f"failed={summary['failed_pages']}, skipped unsupported/disabled={summary['skipped_pages']}, "
        f"deferred={summary['deferred_pages']}, body-only candidates={summary['body_only_candidates']}, "
        f"new review={summary['new_review_records']}, current tasks={summary['current_feed_tasks']}, "
        f"history tasks={summary['history_tasks']}, history URLs omitted at cap={summary['history_urls_omitted']}, "
        f"legacy discovered URLs excluded={summary['legacy_discovered_urls_excluded']}, "
        f"legacy backlog entries excluded={legacy_backlog_count}, "
        f"rate-limit wait seconds={summary['rate_limit_wait_seconds']}. "
        f"PDF support={'enabled' if pdf_enabled else 'disabled'}; PDF documents read={summary['pdf_documents_read']}, "
        f"failed={summary['pdf_documents_failed']}, partial={summary['pdf_documents_partial']}, "
        f"PDF pages read={summary['pdf_pages_read']}, PDF bytes read={summary['pdf_bytes_read']}, "
        f"decompressed content-stream bytes={summary['pdf_content_stream_bytes']}, parsers={parser_versions}. "
        "No links were followed. Body-only and cross-sentence matches remain in review. "
        "Complete HTML page or PDF text/binary content was not copied into JSONL. "
        "Encrypted, malformed, oversized, and scanned/image-only PDFs remain explicit coverage gaps; OCR and encryption bypass are not used."
    )
    coverage_notes: list[str] = []
    if summary["budget_exhausted"]:
        coverage_notes.append("Budget-exhausted page work is PARTIAL or NOT SCANNED.")
    if summary["failed_pages"] or summary["skipped_pages"] or deferred:
        coverage_notes.append("Failed, skipped, or deferred in-scope pages are NOT SCANNED.")
    if summary["history_urls_omitted"]:
        coverage_notes.append("Older direct-history URLs omitted at the configured history cap are NOT SCANNED.")
    if summary["evidence_limited_matches"]:
        coverage_notes.append("Evidence-limited matches were NOT STORED as review records.")
    if coverage_notes:
        detail += " Coverage gap: " + " ".join(coverage_notes)
    else:
        detail += " No in-scope page or direct-history URL was deferred, skipped, or omitted at configured caps."
    emit_status(
        "deep_scan",
        "ok" if summary["status"] == "complete" else ("deferred" if deferred else "incomplete"),
        redact(detail, secrets),
        phase="deep_scan",
        counts={key: value for key, value in summary.items() if isinstance(value, (int, float, str, bool))},
        pdf_parser_versions=summary["pdf_parser_versions"],
        deferred_sample=summary["deferred_sample"],
        deferred_url_sample=summary["deferred_url_sample"],
        history_url_omission_sample=summary["history_url_omission_sample"],
        legacy_discovered_url_sample=summary["legacy_discovered_url_sample"],
        next_cursor=final_cursor,
    )
    return summary
