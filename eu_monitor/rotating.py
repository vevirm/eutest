from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Callable

from .digest import render_latest, render_review, render_stockpile
from .execution import MonitorConfigurationError, execution_metadata, track_execution_error
from .feeds import parse_feed
from .http import SourceFetchError, fetch_bytes
from .openalex import OpenAlexClient
from .pipeline import (
    _feed_candidate,
    _feed_item_record,
    _openalex_candidate,
    _finalize_record,
    _source_record,
)
from .deep_scan import run_deep_scan
from .rotation import (
    DeadlineExceeded,
    RunDeadline,
    cursor_after_attempts,
    interleave_tasks,
    provisional_cursor,
    rotate_items,
    topic_name,
)
from .storage import Storage
from .util import (
    atomic_write_text,
    isoformat,
    redact,
    safe_component,
    sha256_text,
    stable_json,
    utc_now,
    write_json,
)


def _topic_slug(topic: str) -> str:
    return safe_component(topic, maximum=80).lower()


def _feed_inventory_record(
    item: Any,
    source: dict[str, Any],
    *,
    run_id: str,
    retrieved_at: str,
    mode: str,
) -> dict[str, Any]:
    """Store an exact feed-item version even when no query matched it."""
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
        "ingest": {"run_id": run_id, "mode": mode},
    }


def _empty_feed_counts() -> dict[str, int]:
    return {
        "items": 0,
        "processed_items": 0,
        "main": 0,
        "review": 0,
        "numeric_review": 0,
        "new_review": 0,
        "no_match": 0,
        "outside_lookback": 0,
        "new_main": 0,
        "inventory_items": 0,
        "new_inventory_items": 0,
    }


def _empty_openalex_counts() -> dict[str, int]:
    return {
        "reported": 0,
        "fetched": 0,
        "main": 0,
        "new_main": 0,
        "review": 0,
        "numeric_review": 0,
        "new_review": 0,
        "rejected": 0,
        "processed": 0,
        "date_slices": 0,
        "truncated_date_slices": 0,
    }


def run_rotating_pipeline(
    *,
    config: dict[str, Any],
    data_dir: Path,
    output_dir: Path,
    fixture_dir: Path | None = None,
    now: datetime | None = None,
    api_key: str | None = None,
    clock: Callable[[], float] | None = None,
) -> dict[str, Any]:
    """Run all enabled work in rotating order until the internal deadline.

    There is deliberately no fixed source or topic batch cap. Fast runs can finish
    everything. Slow runs save partial evidence and resume at the first unattempted
    source/topic on the next run.
    """
    settings = config["settings"]
    fixed_now = now is not None
    now = now or utc_now()
    retrieved_at = isoformat(now)
    mode = "offline_fixture" if fixture_dir else "live"
    storage = Storage(data_dir, max_jsonl_bytes=settings.get("storage_max_jsonl_bytes", 40_000_000))
    output_dir.mkdir(parents=True, exist_ok=True)
    archive_dir = output_dir / "archive"
    archive_dir.mkdir(parents=True, exist_ok=True)

    base_run_id = now.strftime("%Y%m%dT%H%M%SZ")
    run_id = base_run_id
    suffix = 2
    while (archive_dir / f"{run_id}.md").exists():
        run_id = f"{base_run_id}-{suffix}"
        suffix += 1

    rotation_state = storage.state.setdefault("rotation", {})
    enabled_sources = [source for source in config["sources"] if source.get("enabled", False)]
    enabled_queries = [query for query in config["queries"] if query.get("enabled", False)]
    topics = list(dict.fromkeys(topic_name(query) for query in enabled_queries))
    source_order = rotate_items(enabled_sources, rotation_state.get("source_cursor"), id_key="id")
    topic_order = rotate_items(topics, rotation_state.get("topic_cursor"), id_key=lambda value: value)

    # Save a provisional advance only after archive-name collision handling, so
    # last_run_id always matches the public run ID even after a hard stop.
    storage.advance_rotation(
        run_id=run_id,
        source_cursor=provisional_cursor(source_order, id_key="id"),
        topic_cursor=provisional_cursor(topic_order, id_key=lambda value: value),
    )

    deadline = RunDeadline(settings.get("run_budget_minutes", 20), clock=clock)
    statuses: list[dict[str, Any]] = []
    execution_errors: list[dict[str, str]] = []
    new_findings: list[dict[str, Any]] = []
    new_reviews: list[dict[str, Any]] = []
    new_feed_item_versions: list[dict[str, Any]] = []
    secrets = (api_key,) if api_key else ()

    def status(identifier: str, state: str, detail: str, **extra: Any) -> None:
        entry = {
            "run_id": run_id,
            "id": identifier,
            "status": state,
            "detail": redact(detail, secrets),
            "recorded_at": retrieved_at,
            **extra,
        }
        statuses.append(entry)
        storage.append_status(entry)

    def store_main(record: dict[str, Any], numeric_reviews: list[dict[str, Any]]) -> tuple[bool, int]:
        is_new = storage.append_record("findings", record)
        if is_new:
            new_findings.append(record)
        new_numeric_reviews = 0
        for review in numeric_reviews:
            review = _finalize_record(review)
            if storage.append_record("review", review):
                new_reviews.append(review)
                new_numeric_reviews += 1
        return is_new, new_numeric_reviews

    def store_review(record: dict[str, Any]) -> bool:
        is_new = storage.append_record("review", record)
        if is_new:
            new_reviews.append(record)
        return is_new

    def store_feed_item(record: dict[str, Any]) -> bool:
        is_new = storage.append_feed_item(record)
        if is_new:
            new_feed_item_versions.append(record)
        return is_new

    for source in config["sources"]:
        if not source.get("enabled", False):
            status(source["id"], "disabled", source.get("validation", "Disabled by configuration"))

    start = now - timedelta(days=int(settings.get("lookback_days", 2)))
    start_date = start.date().isoformat()
    end_date = now.date().isoformat()
    openalex_settings = settings.get("openalex", {})
    openalex_enabled = bool(openalex_settings.get("enabled", True))
    promotions = set(config.get("promotions", {}).get("openalex_ids", []))
    client = OpenAlexClient(settings, api_key, fixture_dir, deadline=deadline) if openalex_enabled else None

    feed_queries_by_topic: dict[str, list[dict[str, Any]]] = {}
    openalex_queries_by_topic: dict[str, list[dict[str, Any]]] = {}
    for topic in topics:
        feed_queries_by_topic[topic] = [
            query for query in enabled_queries
            if topic_name(query) == topic and "feed" in query.get("channels", ["feed"])
        ]
        openalex_queries_by_topic[topic] = [
            query for query in enabled_queries
            if topic_name(query) == topic
            and openalex_enabled
            and "openalex" in query.get("channels", [])
            and bool((query.get("openalex") or {}).get("enabled", False))
        ]

    tasks_by_topic: dict[str, list[dict[str, Any]]] = {}
    all_tasks: list[dict[str, Any]] = []
    for topic_index, topic in enumerate(topic_order):
        feed_tasks = [
            {
                "key": f"feed:{source['id']}:{_topic_slug(topic)}",
                "kind": "feed",
                "topic": topic,
                "source": source,
                "queries": feed_queries_by_topic[topic],
            }
            for source in source_order
            if feed_queries_by_topic[topic]
        ]
        openalex_tasks = [
            {
                "key": f"openalex:{query['id']}",
                "kind": "openalex",
                "topic": topic,
                "query": query,
            }
            for query in openalex_queries_by_topic[topic]
        ]
        mixed = interleave_tasks(feed_tasks, openalex_tasks, secondary_first=bool(topic_index % 2))
        tasks_by_topic[topic] = mixed
        all_tasks.extend(mixed)

    task_results: dict[str, dict[str, Any]] = {}
    attempted_tasks: set[str] = set()
    attempted_sources: set[str] = set()
    attempted_topics: set[str] = set()
    attempted_feed_queries: set[str] = set()
    attempted_openalex_queries: set[str] = set()
    feed_cache: dict[str, dict[str, Any]] = {}
    budget_exhausted = False
    stop = False

    def task_status(task: dict[str, Any], state: str, detail: str, **extra: Any) -> None:
        key = task["key"]
        if key in task_results:
            return
        identity = {
            "task_key": key,
            "topic": task["topic"],
            "source_id": task.get("source", {}).get("id"),
            "query_id": task.get("query", {}).get("id"),
        }
        entry = {"run_id": run_id, "id": key, "status": state, "detail": redact(detail, secrets), "recorded_at": retrieved_at, **identity, **extra}
        task_results[key] = entry
        statuses.append(entry)
        storage.append_status(entry)

    for topic in topic_order:
        if stop:
            break
        for task in tasks_by_topic[topic]:
            if deadline.expired():
                budget_exhausted = True
                stop = True
                break
            key = task["key"]
            if key in task_results:
                continue

            if task["kind"] == "feed":
                source = task["source"]
                sid = source["id"]
                cached = feed_cache.get(sid)
                if cached and cached.get("error"):
                    # The final deferred pass labels every unattempted topic task.
                    continue
                queries = task["queries"]
                attempted_tasks.add(key)
                attempted_sources.add(sid)
                attempted_topics.add(topic)
                attempted_feed_queries.update(query["id"] for query in queries)
                counts = _empty_feed_counts()
                try:
                    deadline.check()
                    if cached is None:
                        if fixture_dir:
                            fixture_path = fixture_dir / f"{sid}.xml"
                            if not fixture_path.exists():
                                raise SourceFetchError(f"Missing feed fixture: {fixture_path.name}")
                            content = fixture_path.read_bytes()
                        else:
                            result = fetch_bytes(
                                source["url"],
                                allowed_hosts=set(source["allowed_feed_hosts"]),
                                timeout_seconds=deadline.timeout_seconds(int(settings.get("http_timeout_seconds", 45))),
                                max_bytes=int(settings.get("max_feed_bytes", 4_000_000)),
                                user_agent=settings.get("user_agent", "EuSourceMonitor/0.2"),
                                headers={"Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml"},
                            )
                            content = result.content
                        deadline.check()
                        try:
                            parsed = parse_feed(content, allowed_item_hosts=set(source["allowed_item_hosts"]))
                        except ValueError as exc:
                            raise SourceFetchError(f"Invalid feed payload: {exc}") from exc
                        for item in parsed.items:
                            deadline.check()
                            if item.published and item.published < start:
                                continue
                            inventory = _feed_inventory_record(
                                item,
                                source,
                                run_id=run_id,
                                retrieved_at=retrieved_at,
                                mode=mode,
                            )
                            counts["inventory_items"] += 1
                            if store_feed_item(inventory):
                                counts["new_inventory_items"] += 1
                        feed_cache[sid] = {"parsed": parsed}
                    parsed = feed_cache[sid]["parsed"]
                    counts["items"] = len(parsed.items)
                    for item in parsed.items:
                        deadline.check()
                        if item.published and item.published < start:
                            counts["outside_lookback"] += 1
                            continue
                        counts["processed_items"] += 1
                        for query in queries:
                            deadline.check()
                            outcome, record, numeric_reviews = _feed_candidate(
                                item, source, query, run_id=run_id, retrieved_at=retrieved_at, mode=mode, now=now
                            )
                            if outcome == "no_match":
                                counts["no_match"] += 1
                                continue
                            if record is None:
                                continue
                            if outcome == "main":
                                counts["main"] += 1
                                is_new, new_numeric_reviews = store_main(record, numeric_reviews)
                                counts["numeric_review"] += len(numeric_reviews)
                                counts["review"] += len(numeric_reviews)
                                counts["new_review"] += new_numeric_reviews
                                if is_new:
                                    counts["new_main"] += 1
                            else:
                                counts["review"] += 1
                                if store_review(record):
                                    counts["new_review"] += 1
                    state = "incomplete" if parsed.rejections else "ok"
                    detail = (
                        f"Processed {counts['processed_items']}/{len(parsed.items)} item(s) for topic {topic}; "
                        f"main candidates={counts['main']}, new main={counts['new_main']}, "
                        f"review={counts['review']} (numeric={counts['numeric_review']}), "
                        f"new review={counts['new_review']}, outside lookback={counts['outside_lookback']}; "
                        f"inventory items={counts['inventory_items']}, new inventory versions={counts['new_inventory_items']}; "
                        f"rejected items={len(parsed.rejections)}."
                    )
                    task_status(task, state, detail, counts=counts, rejections=parsed.rejections)
                except DeadlineExceeded:
                    budget_exhausted = True
                    stop = True
                    task_status(
                        task,
                        "incomplete",
                        f"PARTIAL, NOT FULLY SCANNED: internal collection budget exhausted during source {sid}, topic {topic}. Counts are partial.",
                        counts=counts,
                    )
                except Exception as exc:
                    track_execution_error(
                        execution_errors, exc, phase="feed", context=f"{sid}:{topic}", secrets=secrets
                    )
                    feed_cache[sid] = {"error": redact(str(exc), secrets)}
                    task_status(task, "error", redact(str(exc), secrets), counts=counts)
                if stop:
                    break
                continue

            query = task["query"]
            qid = query["id"]
            attempted_tasks.add(key)
            attempted_topics.add(topic)
            attempted_openalex_queries.add(qid)
            counts = _empty_openalex_counts()
            try:
                deadline.check()
                assert client is not None
                payload = client.fetch_query(query, start_date, end_date)
                works = payload["works"]
                counts["reported"] = int(payload.get("count", len(works)))
                counts["fetched"] = len(works)
                slice_audit = payload.get("slices") or []
                counts["date_slices"] = len(slice_audit)
                counts["truncated_date_slices"] = sum(bool(item.get("truncated")) for item in slice_audit)
                for raw_work in works:
                    deadline.check()
                    outcome, record, numeric_reviews = _openalex_candidate(
                        raw_work,
                        query,
                        settings=settings,
                        promotions=promotions,
                        start_date=start_date,
                        end_date=end_date,
                        run_id=run_id,
                        retrieved_at=retrieved_at,
                        mode=mode,
                        now=now,
                    )
                    counts["processed"] += 1
                    if outcome == "main" and record is not None:
                        counts["main"] += 1
                        is_new, new_numeric_reviews = store_main(record, numeric_reviews)
                        counts["numeric_review"] += len(numeric_reviews)
                        counts["review"] += len(numeric_reviews)
                        counts["new_review"] += new_numeric_reviews
                        if is_new:
                            counts["new_main"] += 1
                    elif outcome == "review" and record is not None:
                        counts["review"] += 1
                        if store_review(record):
                            counts["new_review"] += 1
                    else:
                        counts["rejected"] += 1
                truncated = bool(payload.get("truncated", False)) or len(works) < int(payload.get("count", len(works)))
                state = "incomplete" if truncated else "ok"
                prefix = str(payload.get("detail", "")).rstrip(".")
                detail = (
                    prefix
                    + f". Processed {counts['processed']}/{len(works)} work(s); main candidates={counts['main']}, "
                    + f"new main={counts['new_main']}, review={counts['review']} "
                    + f"(numeric={counts['numeric_review']}), new review={counts['new_review']}, rejected={counts['rejected']}."
                )
                if truncated:
                    detail = "TRUNCATED: " + detail
                task_status(task, state, detail, counts=counts, openalex_slices=slice_audit)
            except DeadlineExceeded:
                budget_exhausted = True
                stop = True
                task_status(
                    task,
                    "incomplete",
                    f"PARTIAL, NOT FULLY SCANNED: internal collection budget exhausted during OpenAlex query {qid}. Counts are partial.",
                    counts=counts,
                )
            except Exception as exc:
                track_execution_error(execution_errors, exc, phase="openalex", context=qid, secrets=secrets)
                task_status(task, "error", redact(str(exc), secrets), counts=counts)
            if stop:
                break
        # Checkpoint once per topic, not once per record. Storage reconciles JSONL
        # after a hard stop, so intermediate appends remain recoverable.
        storage.save_state()

    # Every scheduled task receives an explicit outcome. Deferred never means ok.
    for task in all_tasks:
        key = task["key"]
        if key in task_results:
            continue
        cached_error = None
        if task["kind"] == "feed":
            cached_error = (feed_cache.get(task["source"]["id"]) or {}).get("error")
        if cached_error:
            detail = f"NOT SCANNED: feed fetch failed earlier in this run: {cached_error}"
        elif budget_exhausted or deadline.expired():
            budget_exhausted = True
            detail = "NOT SCANNED: internal collection budget exhausted before this task started"
        else:
            detail = "NOT SCANNED: rotation did not attempt this task"
        task_status(task, "deferred", detail)

    attempted_source_list = [source["id"] for source in source_order if source["id"] in attempted_sources]
    deferred_source_list = [source["id"] for source in source_order if source["id"] not in attempted_sources]
    attempted_topic_list = [topic for topic in topic_order if topic in attempted_topics]
    deferred_topic_list = [topic for topic in topic_order if topic not in attempted_topics]

    for sid in deferred_source_list:
        status(sid, "deferred", "NOT SCANNED: no feed task for this source was attempted", source_id=sid)
    for topic in deferred_topic_list:
        status(f"topic:{_topic_slug(topic)}", "deferred", "NOT SCANNED: no collector task in this topic was attempted", topic=topic)

    attempted_query_ids = attempted_feed_queries | attempted_openalex_queries
    deferred_query_list = [query["id"] for query in enabled_queries if query["id"] not in attempted_query_ids]
    for query in enabled_queries:
        if query["id"] in attempted_query_ids:
            continue
        status(
            f"query:{query['id']}",
            "deferred",
            "NOT SCANNED: no collector task applied this query",
            query_id=query["id"],
            topic=topic_name(query),
        )

    if not openalex_enabled:
        status("openalex", "disabled", "OpenAlex collector disabled by configuration")
    cellar_settings = settings.get("cellar", {})
    if cellar_settings.get("enabled", False):
        detail = "Cellar is enabled but no reviewed Cellar-to-evidence mapper is configured; use the standalone adapter only after live validation"
        track_execution_error(
            execution_errors, MonitorConfigurationError(detail), phase="cellar", context="configuration", secrets=secrets
        )
        status("cellar", "error", detail)
    else:
        status("cellar", "disabled", "Documented REST/SPARQL/notification adapter included; disabled pending live endpoint validation and a reviewed Cellar-to-evidence mapper")

    deep_settings = settings.get("deep_scan", {})
    deep_summary: dict[str, Any] = {
        "enabled": bool(deep_settings.get("enabled", False)),
        "status": "disabled",
        "tasks_total": 0,
        "attempted_pages": 0,
        "successful_pages": 0,
        "failed_pages": 0,
        "deferred_pages": 0,
        "body_only_candidates": 0,
        "new_review_records": 0,
        "budget_exhausted": False,
    }
    if deep_settings.get("enabled", False):
        if budget_exhausted or deadline.expired():
            deep_summary["status"] = "deferred"
            status(
                "deep_scan",
                "deferred",
                "NOT SCANNED: the base rotation exhausted the internal collection budget before official-page scanning started",
                phase="deep_scan",
            )
        else:
            deep_summary = run_deep_scan(
                config=config,
                storage=storage,
                feed_cache=feed_cache,
                source_order=source_order,
                deadline=deadline,
                run_id=run_id,
                retrieved_at=retrieved_at,
                mode=mode,
                fixture_dir=fixture_dir,
                start=start,
                emit_status=status,
                store_review=store_review,
                secrets=secrets,
                execution_errors=execution_errors,
            )
            if deep_summary.get("budget_exhausted"):
                budget_exhausted = True

    final_source_cursor = cursor_after_attempts(source_order, attempted_sources, id_key="id")
    final_topic_cursor = cursor_after_attempts(topic_order, attempted_topics, id_key=lambda value: value)
    storage.advance_rotation(run_id=run_id, source_cursor=final_source_cursor, topic_cursor=final_topic_cursor)

    incomplete = budget_exhausted or any(
        entry["status"] in {"error", "incomplete", "truncated", "deferred"} for entry in statuses
    ) or (
        bool(deep_summary.get("enabled"))
        and deep_summary.get("status") not in {"complete", "disabled"}
    )
    all_findings = storage.all_records("findings")
    all_reviews = storage.all_records("review")
    all_feed_items = storage.all_feed_items()
    totals = {
        "new_findings": len(new_findings),
        "new_review": len(new_reviews),
        "all_findings": len(all_findings),
        "all_review": len(all_reviews),
        "new_feed_item_versions": len(new_feed_item_versions),
        "all_feed_item_versions": len(all_feed_items),
        "all_feed_item_unique_source_items": len({
            (str((record.get("source") or {}).get("id") or ""), str((record.get("item") or {}).get("item_id") or ""))
            for record in all_feed_items
        }),
    }
    rotation_summary = {
        "enabled": True,
        "collection_budget_minutes": settings.get("run_budget_minutes", 20),
        "budget_exhausted": budget_exhausted,
        "elapsed_seconds": round(deadline.elapsed_seconds(), 3),
        "source_order": [source["id"] for source in source_order],
        "attempted_sources": attempted_source_list,
        "deferred_sources": deferred_source_list,
        "topic_order": topic_order,
        "attempted_topics": attempted_topic_list,
        "deferred_topics": deferred_topic_list,
        "attempted_feed_queries": [query["id"] for query in enabled_queries if query["id"] in attempted_feed_queries],
        "deferred_feed_queries": [query["id"] for query in enabled_queries if "feed" in query.get("channels", ["feed"]) and query["id"] not in attempted_feed_queries],
        "attempted_openalex_queries": [query["id"] for query in enabled_queries if query["id"] in attempted_openalex_queries],
        "deferred_openalex_queries": [query["id"] for query in enabled_queries if "openalex" in query.get("channels", []) and query["id"] not in attempted_openalex_queries],
        "deferred_queries": deferred_query_list,
        "next_source_cursor": final_source_cursor,
        "next_topic_cursor": final_topic_cursor,
        "deferred_meaning": "NOT SCANNED; no successful check is claimed",
        "deep_scan": deep_summary,
    }
    coverage_status = "incomplete" if incomplete else "complete"
    summary = {
        "run_id": run_id,
        "started_at": retrieved_at,
        "completed_at": isoformat(now if fixed_now else utc_now()),
        "mode": mode,
        # Legacy status remains unchanged for existing readers.
        "status": coverage_status,
        "statuses": statuses,
        "totals": totals,
        "lookback": {"start": start_date, "end": end_date, "days": int(settings.get("lookback_days", 2))},
        "rotation": rotation_summary,
        "deep_scan": deep_summary,
        **execution_metadata(execution_errors, coverage_status),
    }
    latest = render_latest(summary, new_findings, new_reviews, totals)
    atomic_write_text(output_dir / "latest.md", latest)
    atomic_write_text(archive_dir / f"{run_id}.md", latest)
    atomic_write_text(output_dir / "stockpile.md", render_stockpile(summary, all_findings))
    atomic_write_text(output_dir / "review.md", render_review(summary, all_reviews))
    write_json(output_dir / "index.json", summary)
    storage.finish_run(summary)
    return summary
