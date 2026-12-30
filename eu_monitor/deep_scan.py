"""Resumable official-page scanning after the base feed and OpenAlex rotation.

The phase performs real additional work: it reads current feed pages and a bounded
history of official feed URLs, then looks for exact query matches that were not
already eligible from feed metadata. Body-only discoveries always remain in review.
"""

from __future__ import annotations

import time
from collections import deque
from typing import Any, Callable
from urllib.parse import urldefrag, urljoin, urlsplit

from .feeds import FeedItem, html_to_article_content
from .http import FetchResult, SourceFetchError, decode_bytes, fetch_bytes
from .matching import group_matches, groups_present, matched_sentence_quotes
from .pipeline import _feed_item_record, _finalize_record, _query_record, _source_record
from .rotation import DeadlineExceeded, RunDeadline, cursor_after_attempts, provisional_cursor, rotate_items
from .storage import Storage
from .util import (
    host_allowed,
    is_https,
    normalize_space,
    parse_datetime,
    redact,
    sha256_text,
    stable_json,
    url_host,
)

PAGE_NORMALIZATION_VERSION = (
    "html-article-text-v1: entities decoded; script, style, navigation and footer "
    "content excluded where detectable; main/article preferred; whitespace collapsed"
)


DISCOVERED_ORIGIN = "discovered_official_link"
NON_HTML_EXTENSIONS = {
    ".csv", ".doc", ".docx", ".gif", ".jpeg", ".jpg", ".js", ".json",
    ".pdf", ".png", ".ppt", ".pptx", ".rss", ".svg", ".tsv", ".txt",
    ".xls", ".xlsx", ".xml", ".zip",
}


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


def _discovered_url(href: str, base_url: str, allowed_hosts: set[str]) -> str | None:
    """Resolve one article link without leaving the source's HTTPS allowlist."""
    try:
        absolute = urldefrag(urljoin(base_url, href.strip())).url
        parts = urlsplit(absolute)
        if parts.username or parts.password:
            return None
    except (TypeError, ValueError):
        return None
    if not is_https(absolute) or not host_allowed(absolute, allowed_hosts):
        return None
    return absolute


def _obvious_non_html_url(url: str) -> bool:
    try:
        path = urlsplit(url).path.lower()
    except ValueError:
        return True
    return any(path.endswith(extension) for extension in NON_HTML_EXTENSIONS)


def _new_discovered_task(
    *,
    source: dict[str, Any],
    parent_url: str,
    url: str,
    link_text: str,
    depth: int = 1,
) -> dict[str, Any]:
    if type(depth) is not int or depth < 1:
        raise ValueError("Discovered-page depth must be a positive integer")
    title = normalize_space(link_text) or url
    item = FeedItem(
        item_id="discovered-" + sha256_text(url)[:24],
        title=title,
        url=url,
        summary="",
        published_raw=None,
        published=None,
        fields={"title": title, "summary": ""},
        metadata={"discovered_from": parent_url, "link_text": title, "depth": depth},
    )
    return {
        "key": _page_key(source["id"], url),
        "source": source,
        "item": item,
        "url": url,
        "origin": DISCOVERED_ORIGIN,
        "depth": depth,
        "discovered_from": parent_url,
        "link_text": title,
    }


def _discovered_inventory_record(
    task: dict[str, Any], *, run_id: str, retrieved_at: str, mode: str
) -> dict[str, Any]:
    """Persist a discovered official item even when no query ever matches it."""
    source = task["source"]
    item = task["item"]
    identity = [source["id"], item.item_id]
    version = [
        *identity,
        item.url or "",
        item.title,
        item.summary,
        item.published_raw or "",
        item.fields.get("title", ""),
        item.fields.get("summary", ""),
        item.metadata,
    ]
    return {
        "feed_item_id": sha256_text(stable_json(identity)),
        "feed_item_version_id": sha256_text(stable_json(version)),
        "source": _source_record(source, fixture=mode == "offline_fixture"),
        "item": _feed_item_record(item, retrieved_at),
        "fields": dict(item.fields),
        "metadata": dict(item.metadata),
        "ingest": {
            "run_id": run_id,
            "mode": mode,
            "phase": "official_page_link_discovery",
        },
    }


def _discovered_state(task: dict[str, Any]) -> dict[str, Any]:
    return {
        "key": task["key"],
        "source_id": task["source"]["id"],
        "url": task["url"],
        "title": task["item"].title,
        "link_text": str(task.get("link_text") or task["item"].title),
        "discovered_from": str(task.get("discovered_from") or ""),
        "depth": int(task.get("depth", 1)),
    }


def _load_discovered_backlog(
    state: dict[str, Any],
    sources: dict[str, dict[str, Any]],
) -> tuple[list[dict[str, Any]], int]:
    entries = state.get("discovered_backlog") or []
    if not isinstance(entries, list):
        return [], 1
    tasks: list[dict[str, Any]] = []
    invalid = 0
    for entry in entries:
        if not isinstance(entry, dict):
            invalid += 1
            continue
        sid = str(entry.get("source_id") or "")
        source = sources.get(sid)
        url = str(entry.get("url") or "")
        if (
            not source
            or not is_https(url)
            or not host_allowed(url, set(source.get("allowed_item_hosts", [])))
            or entry.get("key") != _page_key(sid, url)
        ):
            invalid += 1
            continue
        parent_url = str(entry.get("discovered_from") or url)
        depth = entry.get("depth", 1)
        if type(depth) is not int or not 1 <= depth <= 100:
            invalid += 1
            continue
        task = _new_discovered_task(
            source=source,
            parent_url=parent_url,
            url=url,
            link_text=str(entry.get("title") or entry.get("link_text") or url),
            depth=depth,
        )
        task["link_text"] = str(entry.get("link_text") or task["link_text"])
        tasks.append(task)
    return tasks, invalid


def _feed_item_from_record(record: dict[str, Any]) -> FeedItem | None:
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
        metadata={
            **dict(record.get("metadata") or {}),
            **({
                "depth": item.get("discovery", {}).get("depth", 1),
                "discovered_from": item.get("discovery", {}).get("from_url", ""),
                "link_text": item.get("discovery", {}).get("link_text", title),
            } if item.get("discovery") else {}),
        },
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
    """Build unique current and historical tasks without rewriting stored records."""
    settings = config["settings"]
    deep_settings = settings.get("deep_scan", {})
    if audit is not None:
        audit.update({"history_urls_omitted": 0, "history_url_omission_sample": []})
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
        for task in tasks.values():
            task.setdefault("depth", 0)
        return list(tasks.values())

    # Filter first, then collapse duplicate URLs, then apply the history cap.
    # OpenAlex and numeric duplicates must never consume the official-page allowance.
    records = (
        storage.all_records("findings")
        + storage.all_records("review")
        + storage.all_feed_items()
    )
    eligible: list[tuple[tuple[str, str], str, dict[str, Any], FeedItem]] = []
    feed_record_types = {"feed_finding", "candidate_review", "page_candidate_review"}
    for record in records:
        if not record.get("feed_item_version_id") and record.get("record_type") not in feed_record_types:
            continue
        source_record = record.get("source") or {}
        sid = str(source_record.get("id") or "")
        source = sources.get(sid)
        if not source:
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
    for key, (source, item) in history_entries[:history_limit]:
        raw_depth = item.metadata.get("depth", 0)
        depth = raw_depth if type(raw_depth) is int and raw_depth >= 0 else 0
        tasks[key] = {
            "key": key,
            "source": source,
            "item": item,
            "url": item.url,
            "origin": "append_only_history",
            "depth": depth,
        }
    for task in tasks.values():
        task.setdefault("depth", 0)
    return list(tasks.values())


def _fixture_page(fixture_dir: Any, url: str) -> FetchResult:
    from pathlib import Path

    path = Path(fixture_dir) / "pages" / f"{sha256_text(url)}.html"
    if not path.exists():
        raise SourceFetchError(f"Missing offline page fixture: {path.name}")
    return FetchResult(
        content=path.read_bytes(),
        final_url=url,
        status=200,
        content_type="text/html; charset=utf-8",
    )


def _page_quotes(text: str, query: dict[str, Any], maximum: int) -> tuple[list[dict[str, Any]], bool, bool]:
    # Avoid sentence-by-sentence regex work when any required group is absent.
    # This is only a prefilter; the existing exact sentence matcher still decides.
    if not groups_present({"page_text": text}, query["required_groups"]):
        return [], False, False
    quotes, all_in_one, truncated = matched_sentence_quotes(
        {"page_text": text}, query["required_groups"], maximum=maximum
    )
    field_hash = sha256_text(text)
    for quote in quotes:
        quote["normalization"] = PAGE_NORMALIZATION_VERSION
        quote["evidence_scope"] = "official_page_text"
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
) -> dict[str, Any]:
    source_config = task["source"]
    item = task["item"]
    page_fields = {"page_text": text}
    _, per_group = group_matches(page_fields, query["required_groups"])
    source = _source_record(source_config, fixture=mode == "offline_fixture")
    source["retrieval_url"] = fetched.final_url
    source["ingest_channel"] = "offline_official_page_fixture" if mode == "offline_fixture" else "live_https_official_page"
    item_record = _feed_item_record(item, retrieved_at)
    item_record.update(
        {
            "page_final_url": fetched.final_url,
            "page_http_status": fetched.status,
            "page_content_type": fetched.content_type,
            "page_text_sha256": sha256_text(text),
            "page_text_characters": len(text),
        }
    )
    if task.get("origin") == DISCOVERED_ORIGIN:
        item_record["content_type"] = "official_linked_page"
        item_record["discovery"] = {
            "from_url": str(task.get("discovered_from") or ""),
            "link_text": str(task.get("link_text") or item.title),
            "depth": int(task.get("depth", 1)),
            "publication_date_source": "not asserted from the linking page",
        }
    text_hash = sha256_text(text)
    source_fields = {
        "page_text": {
            "sha256": text_hash,
            "characters": len(text),
            "normalization": PAGE_NORMALIZATION_VERSION,
            "evidence_scope": "official_page_text",
            "complete_text_stored": False,
            "storage_boundary": "Exact excerpts and the normalized-text hash are stored; the complete page is not copied into JSONL.",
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
                "text_sha256": text_hash,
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
        ],
    }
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
    store_feed_item: Callable[[dict[str, Any]], bool] | None = None,
    secrets: tuple[str, ...] = (),
    sleep: Callable[[float], None] | None = None,
) -> dict[str, Any]:
    """Scan official pages until work or the safe internal deadline runs out."""
    settings = config["settings"]
    deep_settings = settings.get("deep_scan", {})
    enabled_queries = [
        query for query in config["queries"]
        if query.get("enabled", False) and "feed" in query.get("channels", ["feed"])
    ]
    started_elapsed = deadline.elapsed_seconds()
    task_audit: dict[str, Any] = {}
    fresh_tasks = build_page_tasks(
        config=config,
        storage=storage,
        feed_cache=feed_cache,
        source_order=source_order,
        start=start,
        audit=task_audit,
    )
    state = storage.state.setdefault("deep_scan", {"cursor": None, "discovered_backlog": []})
    state.setdefault("discovered_backlog", [])
    sources = {
        source["id"]: source
        for source in source_order
        if source.get("enabled", False)
    }
    backlog_tasks, invalid_backlog_entries = _load_discovered_backlog(state, sources)
    tasks_by_key = {task["key"]: task for task in fresh_tasks}
    for task in backlog_tasks:
        existing = tasks_by_key.get(task["key"])
        # A current feed item has richer metadata. Otherwise preserve the
        # discovered origin and parent when a retry is also present in history.
        if existing is None or existing.get("origin") != "current_feed":
            tasks_by_key[task["key"]] = task
    tasks = list(tasks_by_key.values())
    rotated = rotate_items(tasks, state.get("cursor"), id_key="key")
    ordered = _interleave_sources(rotated)
    if ordered:
        state["cursor"] = provisional_cursor(ordered, id_key="key")
        storage.save_state()

    max_pages = int(deep_settings.get("max_pages_per_run", 2000))
    max_page_bytes = int(deep_settings.get("max_page_bytes", 3_000_000))
    min_text_characters = int(deep_settings.get("min_text_characters", 200))
    max_text_characters = int(deep_settings.get("max_text_characters", 500_000))
    max_quotes = int(deep_settings.get("max_quotes_per_query", 3))
    discover_links = bool(deep_settings.get("discover_article_links", True))
    max_links_per_page = int(deep_settings.get("max_discovered_links_per_page", 25))
    max_discovered_tasks = int(deep_settings.get("max_discovered_tasks_per_run", 600))
    max_stored_backlog = int(deep_settings.get("max_stored_backlog_tasks", 2000))
    max_discovery_depth = int(deep_settings.get("max_discovery_depth", 1))
    discover_from_history = bool(deep_settings.get("discover_from_history", False))
    host_interval = float(deep_settings.get("min_seconds_between_host_fetches", 1.0))
    if fixture_dir:
        host_interval = 0.0
    sleeper = sleep or time.sleep
    http_timeout = int(settings.get("http_timeout_seconds", 45))
    user_agent = settings.get("user_agent", "EuSourceMonitor/0.2")

    summary: dict[str, Any] = {
        "enabled": True,
        "status": "complete",
        "tasks_total": len(ordered),
        "initial_tasks": len(ordered),
        "current_feed_tasks": sum(task["origin"] == "current_feed" for task in ordered),
        "history_tasks": sum(task["origin"] == "append_only_history" for task in ordered),
        "history_urls_omitted": int(task_audit.get("history_urls_omitted", 0)),
        "history_url_omission_sample": list(task_audit.get("history_url_omission_sample") or []),
        "discovered_link_tasks": sum(task["origin"] == DISCOVERED_ORIGIN for task in ordered),
        "stored_backlog_tasks": len(backlog_tasks),
        "max_discovery_depth": max_discovery_depth,
        "discover_from_history": discover_from_history,
        "discovered_tasks": 0,
        "new_discovered_inventory_items": 0,
        "discovered_backlog_tasks": 0,
        "retry_backlog_tasks": 0,
        "discovery_links_not_followed": 0,
        "discovery_depth_links_not_followed": 0,
        "discovered_non_html_links": 0,
        "invalid_backlog_entries": invalid_backlog_entries,
        "attempted_pages": 0,
        "successful_pages": 0,
        "failed_pages": 0,
        "skipped_pages": 0,
        "deferred_pages": 0,
        "body_only_candidates": 0,
        "new_review_records": 0,
        "already_feed_eligible_matches": 0,
        "evidence_limited_matches": 0,
        "budget_exhausted": False,
        "page_limit_exhausted": False,
        "rate_limit_wait_seconds": 0.0,
        "attempted_sources": [],
        "deferred_sample": [],
        "deferred_url_sample": [],
        "next_cursor": None,
    }
    attempted: set[str] = set()
    attempted_sources: set[str] = set()
    retry_discovered: set[str] = set()
    known_keys = set(tasks_by_key)
    pending_discovered = sum(task["origin"] == DISCOVERED_ORIGIN for task in ordered)
    last_host_fetch: dict[str, float] = {}
    stop = False
    index = 0
    if invalid_backlog_entries:
        emit_status(
            "deep_scan_backlog",
            "error",
            f"INVALID DISCOVERED-PAGE BACKLOG: {invalid_backlog_entries} entr(y/ies) failed source, URL, or key validation and were NOT SCANNED",
            phase="deep_scan",
        )

    def pending_discovered_tasks() -> list[dict[str, Any]]:
        return [
            task for task in ordered
            if task["origin"] == DISCOVERED_ORIGIN
            and (task["key"] not in attempted or task["key"] in retry_discovered)
        ]

    def save_checkpoint() -> None:
        state["discovered_backlog"] = [
            _discovered_state(task) for task in pending_discovered_tasks()
        ]
        state["cursor"] = cursor_after_attempts(
            ordered, attempted - retry_discovered, id_key="key"
        )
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
        if task["origin"] == DISCOVERED_ORIGIN:
            pending_discovered -= 1
        summary["attempted_pages"] += 1
        page_candidates = 0
        page_discovered = 0
        page_discovery_omitted = 0
        page_depth_omitted = 0
        new_records = 0
        already_eligible = 0
        evidence_limited = 0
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
                    user_agent=user_agent,
                    headers={"Accept": "text/html, application/xhtml+xml"},
                    secrets=secrets,
                )
            deadline.check()
            content_type = fetched.content_type.split(";", 1)[0].strip().lower()
            if content_type not in {"text/html", "application/xhtml+xml"}:
                summary["skipped_pages"] += 1
                returned_type = content_type or "missing Content-Type"
                emit_status(
                    key,
                    "skipped",
                    redact(f"NOT SCANNED: official item returned {returned_type}; the page scanner reads explicit HTML/XHTML responses only", secrets),
                    phase="deep_scan",
                    source_id=sid,
                    url=task["url"],
                    origin=task["origin"],
                    content_type=content_type,
                )
                continue
            html = decode_bytes(fetched.content, fetched.content_type)
            text, extraction_scope, article_links = html_to_article_content(html)
            if len(text) < min_text_characters:
                raise SourceFetchError(
                    f"Official page yielded only {len(text)} readable characters; minimum is {min_text_characters}"
                )
            if len(text) > max_text_characters:
                raise SourceFetchError(
                    f"Official page yielded {len(text)} readable characters; limit is {max_text_characters}"
                )

            origin = task["origin"]
            origin_enabled = (
                origin == "current_feed"
                or origin == DISCOVERED_ORIGIN
                or (origin == "append_only_history" and discover_from_history)
            )
            if discover_links and origin_enabled:
                depth_capped = task.get("depth", 0) >= max_discovery_depth
                accepted_links = 0
                allowed_hosts = set(source.get("allowed_item_hosts", []))
                for link in article_links:
                    deadline.check()
                    url = _discovered_url(str(link.get("href") or ""), fetched.final_url, allowed_hosts)
                    if not url:
                        continue
                    if _obvious_non_html_url(url):
                        summary["discovered_non_html_links"] += 1
                        continue
                    discovered_key = _page_key(sid, url)
                    if discovered_key in known_keys:
                        continue
                    if depth_capped:
                        summary["discovery_links_not_followed"] += 1
                        summary["discovery_depth_links_not_followed"] += 1
                        page_discovery_omitted += 1
                        page_depth_omitted += 1
                        continue
                    if (
                        accepted_links >= max_links_per_page
                        or summary["discovered_tasks"] >= max_discovered_tasks
                        or pending_discovered >= max_stored_backlog
                    ):
                        summary["discovery_links_not_followed"] += 1
                        page_discovery_omitted += 1
                        continue
                    discovered = _new_discovered_task(
                        source=source,
                        parent_url=task["url"],
                        url=url,
                        link_text=str(link.get("text") or ""),
                        depth=int(task.get("depth", 0)) + 1,
                    )
                    inventory = _discovered_inventory_record(
                        discovered, run_id=run_id, retrieved_at=retrieved_at, mode=mode
                    )
                    store_inventory = store_feed_item or storage.append_feed_item
                    if store_inventory(inventory):
                        summary["new_discovered_inventory_items"] += 1
                    ordered.append(discovered)
                    known_keys.add(discovered_key)
                    pending_discovered += 1
                    accepted_links += 1
                    page_discovered += 1
                    summary["discovered_tasks"] += 1

            for query in enabled_queries:
                deadline.check()
                quotes, page_all_in_one, truncated = _page_quotes(text, query, max_quotes)
                if not quotes:
                    continue
                _, feed_all_in_one, _ = matched_sentence_quotes(
                    item.fields, query["required_groups"], maximum=1
                )
                if feed_all_in_one:
                    already_eligible += 1
                    continue
                reasons = ["official_page_body_only_match"]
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
                )
                if store_review(record):
                    new_records += 1

            summary["successful_pages"] += 1
            summary["body_only_candidates"] += page_candidates
            summary["new_review_records"] += new_records
            summary["already_feed_eligible_matches"] += already_eligible
            summary["evidence_limited_matches"] += evidence_limited
            detail = (
                f"Official page scanned: {len(text)} normalized characters; SHA-256 {sha256_text(text)}; "
                f"extraction={extraction_scope}; body-only candidates={page_candidates}; "
                f"new review records={new_records}; already feed-eligible matches={already_eligible}; "
                f"evidence-limited matches={evidence_limited}; discovered links queued={page_discovered}; "
                f"discovery links omitted at caps={page_discovery_omitted}. "
                "Complete page text was not copied into JSONL."
            )
            if evidence_limited:
                detail += " Evidence-limited matches were NOT STORED as review records."
            if page_discovery_omitted:
                detail += " Eligible discovered links omitted at configured caps were NOT SCANNED."
            emit_status(
                key,
                "incomplete" if evidence_limited or page_discovery_omitted else "ok",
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
                    "discovered_links_queued": page_discovered,
                    "discovery_links_not_followed": page_discovery_omitted,
                    "discovery_depth_links_not_followed": page_depth_omitted,
                },
            )
        except Exception as exc:
            # Preserve accounting for any review records appended before a failure.
            summary["body_only_candidates"] += page_candidates
            summary["new_review_records"] += new_records
            summary["already_feed_eligible_matches"] += already_eligible
            summary["evidence_limited_matches"] += evidence_limited
            if task["origin"] == DISCOVERED_ORIGIN:
                retry_discovered.add(key)
            if isinstance(exc, DeadlineExceeded):
                summary["budget_exhausted"] = True
                stop = True
                emit_status(
                    key,
                    "incomplete",
                    "PARTIAL, NOT FULLY SCANNED: internal collection budget exhausted during official-page scanning.",
                    phase="deep_scan",
                    source_id=sid,
                    url=task["url"],
                    origin=task["origin"],
                )
            else:
                summary["failed_pages"] += 1
                emit_status(
                    key,
                    "error",
                    redact(f"OFFICIAL PAGE NOT SCANNED: {exc}", secrets),
                    phase="deep_scan",
                    source_id=sid,
                    url=task["url"],
                    origin=task["origin"],
                )
        finally:
            # Bound crash loss without rewriting state after every page.
            if summary["attempted_pages"] % 25 == 0:
                save_checkpoint()

    attempted_keys = set(attempted)
    deferred = [task for task in ordered if task["key"] not in attempted_keys]
    remaining_discovered = pending_discovered_tasks()
    state["discovered_backlog"] = [_discovered_state(task) for task in remaining_discovered]
    summary["retry_backlog_tasks"] = len(retry_discovered)
    summary["tasks_total"] = len(ordered)
    summary["current_feed_tasks"] = sum(task["origin"] == "current_feed" for task in ordered)
    summary["history_tasks"] = sum(task["origin"] == "append_only_history" for task in ordered)
    summary["discovered_link_tasks"] = sum(task["origin"] == DISCOVERED_ORIGIN for task in ordered)
    summary["discovered_backlog_tasks"] = len(remaining_discovered)
    summary["deferred_pages"] = len(deferred)
    summary["deferred_sample"] = [task["key"] for task in deferred[:20]]
    summary["deferred_url_sample"] = [task["url"] for task in deferred[:20]]
    summary["attempted_sources"] = sorted(attempted_sources)
    summary["rate_limit_wait_seconds"] = round(summary["rate_limit_wait_seconds"], 3)
    final_cursor = cursor_after_attempts(
        ordered, attempted_keys - retry_discovered, id_key="key"
    )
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
        or summary["discovery_links_not_followed"]
        or summary["history_urls_omitted"]
        or summary["evidence_limited_matches"]
        or summary["invalid_backlog_entries"]
        or deferred
    ):
        summary["status"] = "incomplete"

    detail = (
        f"Official-page phase: attempted={summary['attempted_pages']}, read={summary['successful_pages']}, "
        f"failed={summary['failed_pages']}, skipped non-HTML={summary['skipped_pages']}, "
        f"deferred={summary['deferred_pages']}, body-only candidates={summary['body_only_candidates']}, "
        f"new review={summary['new_review_records']}, current tasks={summary['current_feed_tasks']}, "
        f"history tasks={summary['history_tasks']}, history URLs omitted at cap={summary['history_urls_omitted']}, "
        f"discovered tasks={summary['discovered_link_tasks']}, "
        f"newly queued={summary['discovered_tasks']}, new discovered inventory={summary['new_discovered_inventory_items']}, "
        f"saved backlog={summary['discovered_backlog_tasks']}, "
        f"retry backlog={summary['retry_backlog_tasks']}, "
        f"eligible links not followed at configured caps={summary['discovery_links_not_followed']}, "
        f"links beyond depth cap={summary['discovery_depth_links_not_followed']}, "
        f"obvious non-HTML links skipped={summary['discovered_non_html_links']}, "
        f"rate-limit wait seconds={summary['rate_limit_wait_seconds']}. "
        "Body-only and cross-sentence matches remain in review. Complete page text was not copied into JSONL."
    )
    coverage_notes: list[str] = []
    if summary["budget_exhausted"]:
        coverage_notes.append("Budget-exhausted page work is PARTIAL or NOT SCANNED.")
    if summary["failed_pages"] or summary["skipped_pages"] or deferred:
        coverage_notes.append("Failed, skipped, or deferred pages are NOT SCANNED.")
    if summary["history_urls_omitted"]:
        coverage_notes.append("Older history URLs omitted at the configured history cap are NOT SCANNED.")
    if summary["discovery_links_not_followed"]:
        coverage_notes.append("Eligible discovered links omitted at configured caps are NOT SCANNED.")
    if summary["discovery_depth_links_not_followed"]:
        coverage_notes.append("Eligible links beyond the maximum discovery depth are NOT SCANNED.")
    if summary["evidence_limited_matches"]:
        coverage_notes.append("Evidence-limited matches were NOT STORED as review records.")
    if summary["invalid_backlog_entries"]:
        coverage_notes.append("Invalid discovery-backlog entries are NOT SCANNED.")
    if coverage_notes:
        detail += " Coverage gap: " + " ".join(coverage_notes)
    else:
        detail += " No page or history URL was deferred, skipped, or omitted at configured caps."
    emit_status(
        "deep_scan",
        "ok" if summary["status"] == "complete" else ("deferred" if deferred else "incomplete"),
        redact(detail, secrets),
        phase="deep_scan",
        counts={key: value for key, value in summary.items() if isinstance(value, (int, float, str, bool))},
        deferred_sample=summary["deferred_sample"],
        deferred_url_sample=summary["deferred_url_sample"],
        history_url_omission_sample=summary["history_url_omission_sample"],
        next_cursor=final_cursor,
    )
    return summary
