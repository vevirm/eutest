from __future__ import annotations

from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Callable

from .config import load_config
from .digest import render_latest, render_review, render_stockpile
from .execution import MonitorConfigurationError, execution_metadata, track_execution_error
from .feeds import NORMALIZATION_VERSION, FeedItem, parse_feed
from .http import SourceFetchError, fetch_bytes
from .matching import context_matches, flatten_matches, group_matches, groups_match_in_text, matched_sentence_quotes
from .numbers import extract_numeric_facts
from .openalex import OpenAlexClient, build_query_url, parse_work, sanitize_access
from .storage import Storage
from .util import (
    atomic_write_text,
    is_https,
    isoformat,
    record_id as make_record_id,
    redact,
    sha256_text,
    utc_now,
    write_json,
)


def _source_record(source: dict[str, Any], *, fixture: bool) -> dict[str, Any]:
    kind = source.get("kind")
    return {
        "id": source["id"],
        "publisher": source.get("publisher"),
        "trust_tier": source.get("trust_tier", "official_primary"),
        "feed_url": source.get("url") if kind in {"rss", "atom"} and not fixture else None,
        "retrieval_url": source.get("url"),
        "fixture_not_live_endpoint": bool(fixture and source.get("validation")),
        "context_rule": source.get("context_rule", "official_eu_publisher_allowlist"),
        "ingest_channel": "offline_seed_fixture" if fixture else "live_https_feed",
    }


def _feed_item_record(item: FeedItem, retrieved_at: str) -> dict[str, Any]:
    return {
        "item_id": item.item_id,
        "title": item.title,
        "url": item.url,
        "publication_date": item.published.date().isoformat() if item.published else item.published_raw,
        "publication_date_raw": item.published_raw,
        "published_at_utc": isoformat(item.published) if item.published else None,
        "retrieved_at": retrieved_at,
        "language": "en",
        "content_type": "feed_item",
    }


def _query_record(query: dict[str, Any], per_group: list[list[Any]], contexts: list[Any] | None = None, *, feed_context: str | None = None) -> dict[str, Any]:
    return {
        "id": query["id"],
        "topic": query.get("topic", "Uncategorized"),
        "matched_phrases": flatten_matches(per_group),
        "context_matches": [match.as_dict() for match in (contexts or [])],
        "feed_context": feed_context,
        "rationale": query.get("rationale"),
    }


MAX_SOURCE_FIELD_CHARACTERS = 50_000


def _field_details(field: str, scope: str) -> tuple[str, str]:
    if scope.startswith("openalex"):
        normalization = "openalex-metadata-v1: title as returned; abstract reconstructed from inverted index; whitespace collapsed"
        evidence_scope = "openalex_title_metadata" if field == "title" else "openalex_abstract_metadata"
    else:
        normalization = NORMALIZATION_VERSION
        evidence_scope = "official_feed_title" if field == "title" else "official_feed_summary"
    return normalization, evidence_scope


def _enrich_quotes(quotes: list[dict[str, Any]], fields: dict[str, str], scope: str) -> list[dict[str, Any]]:
    enriched = []
    for quote in quotes:
        item = dict(quote)
        field = item["field"]
        normalization, evidence_scope = _field_details(field, scope)
        item["field_sha256"] = sha256_text(fields.get(field, ""))
        item["normalization"] = normalization
        item["evidence_scope"] = evidence_scope
        enriched.append(item)
    return enriched


def _evidence(fields: dict[str, str], quotes: list[dict[str, Any]], scope: str) -> dict[str, Any]:
    source_fields = {}
    for field, text in fields.items():
        normalization, evidence_scope = _field_details(field, scope)
        source_fields[field] = {
            "text": text,
            "sha256": sha256_text(text),
            "characters": len(text),
            "normalization": normalization,
            "evidence_scope": evidence_scope,
        }
    return {"quotes": quotes, "source_fields": source_fields}


def _numeric_records_for_quotes(
    quotes: list[dict[str, Any]],
    *,
    source: dict[str, Any],
    item: dict[str, Any],
    query: dict[str, Any],
    parent_record_id: str,
    run_id: str,
    mode: str,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    facts: list[dict[str, Any]] = []
    reviews: list[dict[str, Any]] = []
    for quote in quotes:
        extracted = extract_numeric_facts(quote["quote"])
        for fact in extracted["facts"]:
            value = dict(fact)
            value["evidence_quote_sha256"] = quote["quote_sha256"]
            facts.append(value)
        for number in extracted["review"]:
            record = {
                "record_type": "numeric_review",
                "status": "review",
                "parent_record_id": parent_record_id,
                "source": source,
                "item": item,
                "query": {"id": query["id"], "topic": query.get("topic")},
                "reasons": number.get("reasons", []),
                "number": number,
                "evidence": {"quotes": [quote]},
                "ingest": {"run_id": run_id, "mode": mode},
                "dedup_key": ["numeric_review", parent_record_id, number.get("character_start"), number.get("raw_text"), number.get("reasons")],
            }
            reviews.append(record)
    return facts, reviews


def _finalize_record(record: dict[str, Any]) -> dict[str, Any]:
    dedup_key = record.pop("dedup_key")
    record["record_id"] = make_record_id(dedup_key)
    return record


def _feed_candidate(
    item: FeedItem,
    source_config: dict[str, Any],
    query: dict[str, Any],
    *,
    run_id: str,
    retrieved_at: str,
    mode: str,
    now: datetime,
) -> tuple[str, dict[str, Any] | None, list[dict[str, Any]]]:
    fields = item.fields
    all_match, per_group = group_matches(fields, query["required_groups"])
    if not all_match:
        return "no_match", None, []
    source = _source_record(source_config, fixture=mode == "offline_fixture")
    item_record = _feed_item_record(item, retrieved_at)
    query_record = _query_record(query, per_group, feed_context=source_config.get("publisher"))
    quotes, all_in_one, truncated = matched_sentence_quotes(fields, query["required_groups"])
    quotes = _enrich_quotes(quotes, fields, "official_feed")
    reasons: list[str] = []
    if not item.url:
        reasons.append("item_url_missing")
    if not item.title:
        reasons.append("title_missing")
    if item.published is None:
        reasons.append("publication_date_missing_or_unparsed")
    elif item.published > now:
        reasons.append("future_publication_date")
    if not all_in_one:
        reasons.append("required_phrases_do_not_share_one_sentence")
    if truncated:
        reasons.append("evidence_quote_limit_exceeded")
    if any(len(quote["quote"]) > 2000 for quote in quotes):
        reasons.append("evidence_quote_exceeds_2000_characters")
    if any(not quote.get("source_substring_verified") for quote in quotes):
        reasons.append("evidence_substring_verification_failed")
    if any(len(text) > MAX_SOURCE_FIELD_CHARACTERS for text in fields.values()):
        reasons.append("source_field_exceeds_50000_characters")
    base = {
        "source": source,
        "item": item_record,
        "query": query_record,
        "evidence": _evidence(fields, quotes, "official_feed"),
        "ingest": {"run_id": run_id, "mode": mode},
    }
    if reasons:
        record = {
            "record_type": "candidate_review",
            "status": "review",
            **base,
            "reasons": reasons,
            "dedup_key": ["candidate_review", source["id"], item.item_id, query["id"], reasons, [quote["quote_sha256"] for quote in quotes]],
        }
        return "review", _finalize_record(record), []
    record = {
        "record_type": "feed_finding",
        "status": "source_bound",
        **base,
        "numbers": [],
        "dedup_key": ["feed_finding", source["id"], item.item_id, query["id"], [quote["quote_sha256"] for quote in quotes]],
    }
    record = _finalize_record(record)
    facts, numeric_reviews = _numeric_records_for_quotes(
        quotes,
        source=source,
        item=item_record,
        query=query,
        parent_record_id=record["record_id"],
        run_id=run_id,
        mode=mode,
    )
    record["numbers"] = facts
    return "main", record, numeric_reviews


def _openalex_source(work: dict[str, Any], query: dict[str, Any], settings: dict[str, Any], start_date: str, end_date: str) -> dict[str, Any]:
    access = work["access"]
    best = access.get("best_oa_location") or {}
    locations = access.get("locations") or []
    repository_or_source = best.get("source_name") or next((location.get("source_name") for location in locations if location and location.get("source_name")), None)
    return {
        "id": "openalex",
        "publisher": None,
        "publisher_status": "not asserted from OpenAlex repository/location metadata",
        "repository_or_source": repository_or_source,
        "metadata_provider": "OpenAlex",
        "trust_tier": "aggregated_metadata_with_local_exact_match",
        "feed_url": build_query_url(query, settings, start_date, end_date, 1),
        "retrieval_url": work["openalex_id"],
        "context_rule": "exact_european_context_phrase_in_title_or_abstract",
        "ingest_channel": "openalex_api_metadata",
    }


def _openalex_item(work: dict[str, Any], retrieved_at: str) -> dict[str, Any]:
    access = work["access"]
    best = access.get("best_oa_location") or {}
    candidates = [work.get("doi"), best.get("landing_page_url"), work.get("openalex_id")]
    url = next((candidate for candidate in candidates if candidate and is_https(candidate)), work.get("openalex_id"))
    return {
        "item_id": work["openalex_id"],
        "openalex_id": work["openalex_id"],
        "doi": work.get("doi"),
        "title": work["title"],
        "url": url,
        "publication_date": work.get("publication_date"),
        "publication_date_raw": work.get("publication_date"),
        "publication_date_precision": "day",
        "published_at_utc": None,
        "retrieved_at": retrieved_at,
        "language": work.get("language"),
        "content_type": work.get("type"),
        "authorships": work.get("authorships", []),
    }


def _openalex_candidate(
    raw_work: dict[str, Any],
    query: dict[str, Any],
    *,
    settings: dict[str, Any],
    promotions: set[str],
    start_date: str,
    end_date: str,
    run_id: str,
    retrieved_at: str,
    mode: str,
    now: datetime,
) -> tuple[str, dict[str, Any] | None, list[dict[str, Any]]]:
    work = parse_work(raw_work)
    language = work.get("language")
    allowed_languages = set(settings.get("languages", ["en"]))
    fields = work["fields"]
    all_match, per_group = group_matches(fields, query["required_groups"])
    if not all_match:
        return "rejected_no_exact_match", None, []
    contexts = context_matches(fields)
    if not contexts:
        return "rejected_no_european_context", None, []
    if language and language not in allowed_languages:
        return "ignored_language", None, []
    source = _openalex_source(work, query, settings, start_date, end_date)
    source["ingest_channel"] = "offline_seed_fixture_openalex" if mode == "offline_fixture" else "live_openalex_api"
    item = _openalex_item(work, retrieved_at)
    query_record = _query_record(query, per_group, contexts)
    quotes, all_in_one, truncated = matched_sentence_quotes(fields, query["required_groups"])
    context_phrase = contexts[0].phrase
    context_already_quoted = any(groups_match_in_text(quote["quote"], quote["field"], [[context_phrase]])[0] for quote in quotes)
    if not context_already_quoted:
        context_quotes, _, _ = matched_sentence_quotes(fields, [[context_phrase]], maximum=5)
        if context_quotes:
            if len(quotes) >= 5:
                truncated = True
            else:
                quotes.append(context_quotes[0])
    quotes = _enrich_quotes(quotes, fields, "openalex")
    access = sanitize_access(work["access"])
    title_complete, _ = groups_match_in_text(work["title"], "title", query["required_groups"])
    promoted = work["openalex_id"] in promotions
    reasons: list[str] = []
    if not title_complete and not promoted:
        reasons.append("abstract_only_or_cross_field_match")
    if work["type"] in set(settings["openalex"].get("review_types", [])) and not promoted:
        reasons.append("publication_type_requires_review:" + str(work["type"]))
    if work["is_retracted"]:
        reasons.append("retracted_work")
    if work["is_pulled"]:
        reasons.append("pulled_work")
    if settings["openalex"].get("require_oa", True) and not (raw_work.get("open_access") or {}).get("is_oa", False):
        reasons.append("open_access_requirement_not_met")
    if not work.get("publication_date"):
        reasons.append("publication_date_missing")
    else:
        try:
            published_day = date.fromisoformat(work["publication_date"])
        except (TypeError, ValueError):
            published_day = None
        if published_day is None:
            reasons.append("publication_date_unparsed")
        elif published_day > now.date():
            reasons.append("future_publication_date")
        elif published_day < (now - timedelta(days=int(settings.get("lookback_days", 2)))).date():
            return "outside_lookback", None, []
    if not language:
        reasons.append("language_not_recorded")
    abstract_errors = [error for error in work["abstract_errors"] if error != "abstract_missing"]
    if abstract_errors:
        reasons.extend(abstract_errors)
    if not all_in_one:
        reasons.append("required_phrases_do_not_share_one_sentence")
    if truncated:
        reasons.append("evidence_quote_limit_exceeded")
    if any(len(quote["quote"]) > 2000 for quote in quotes):
        reasons.append("evidence_quote_exceeds_2000_characters")
    if any(len(text) > MAX_SOURCE_FIELD_CHARACTERS for text in fields.values()):
        reasons.append("source_field_exceeds_50000_characters")
    if promoted:
        query_record["human_promotion"] = "Listed in config/promotions.json; only abstract-only/cross-field and publication-type reasons may be waived; all other rules still apply"
    base = {
        "source": source,
        "item": item,
        "query": query_record,
        "evidence": _evidence(fields, quotes, "openalex"),
        "access": access,
        "ingest": {"run_id": run_id, "mode": mode},
    }
    base["evidence"]["metadata_errors"] = work["abstract_errors"]
    if reasons:
        record = {
            "record_type": "openalex_candidate_review",
            "status": "review",
            **base,
            "reasons": sorted(set(reasons)),
            "dedup_key": ["openalex_review", work["openalex_id"], query["id"], sorted(set(reasons)), [quote["quote_sha256"] for quote in quotes]],
        }
        return "review", _finalize_record(record), []
    record = {
        "record_type": "openalex_finding",
        "status": "source_bound",
        **base,
        "numbers": [],
        "dedup_key": ["openalex_finding", work["openalex_id"], query["id"], [quote["quote_sha256"] for quote in quotes]],
    }
    record = _finalize_record(record)
    facts, numeric_reviews = _numeric_records_for_quotes(
        quotes,
        source=source,
        item=item,
        query=query,
        parent_record_id=record["record_id"],
        run_id=run_id,
        mode=mode,
    )
    record["numbers"] = facts
    return "main", record, numeric_reviews


def _run_unrotated_pipeline(
    *,
    config_dir: Path,
    data_dir: Path,
    output_dir: Path,
    fixture_dir: Path | None = None,
    now: datetime | None = None,
    api_key: str | None = None,
) -> dict[str, Any]:
    config = load_config(config_dir)
    settings = config["settings"]
    fixed_now = now is not None
    now = now or utc_now()
    run_id = now.strftime("%Y%m%dT%H%M%SZ")
    retrieved_at = isoformat(now)
    mode = "offline_fixture" if fixture_dir else "live"
    storage = Storage(data_dir, max_jsonl_bytes=settings.get("storage_max_jsonl_bytes", 40_000_000))
    output_dir.mkdir(parents=True, exist_ok=True)
    archive_dir = output_dir / "archive"
    archive_dir.mkdir(parents=True, exist_ok=True)
    suffix = 2
    base_run_id = run_id
    while (archive_dir / f"{run_id}.md").exists():
        run_id = f"{base_run_id}-{suffix}"
        suffix += 1
    statuses: list[dict[str, Any]] = []
    execution_errors: list[dict[str, str]] = []
    new_findings: list[dict[str, Any]] = []
    new_reviews: list[dict[str, Any]] = []
    secrets = (api_key,) if api_key else ()

    def status(identifier: str, state: str, detail: str, **extra: Any) -> None:
        entry = {"run_id": run_id, "id": identifier, "status": state, "detail": redact(detail, secrets), "recorded_at": retrieved_at, **extra}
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

    start = now - timedelta(days=int(settings.get("lookback_days", 2)))
    start_date = start.date().isoformat()
    end_date = now.date().isoformat()
    enabled_queries = [query for query in config["queries"] if query.get("enabled", False)]

    for source in config["sources"]:
        sid = source["id"]
        if not source.get("enabled", False):
            status(sid, "disabled", source.get("validation", "Disabled by configuration"))
            continue
        try:
            if fixture_dir:
                fixture_path = fixture_dir / f"{sid}.xml"
                if not fixture_path.exists():
                    raise SourceFetchError(f"Missing feed fixture: {fixture_path.name}")
                content = fixture_path.read_bytes()
            else:
                result = fetch_bytes(
                    source["url"],
                    allowed_hosts=set(source["allowed_feed_hosts"]),
                    timeout_seconds=int(settings.get("http_timeout_seconds", 45)),
                    max_bytes=int(settings.get("max_feed_bytes", 4_000_000)),
                    user_agent=settings.get("user_agent", "EuSourceMonitor/0.2"),
                    headers={"Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml"},
                )
                content = result.content
            try:
                parsed = parse_feed(content, allowed_item_hosts=set(source["allowed_item_hosts"]))
            except ValueError as exc:
                raise SourceFetchError(f"Invalid feed payload: {exc}") from exc
            counts = {"items": len(parsed.items), "main": 0, "review": 0, "numeric_review": 0, "new_review": 0, "no_match": 0, "outside_lookback": 0, "new_main": 0}
            for item in parsed.items:
                if item.published and item.published < start:
                    counts["outside_lookback"] += 1
                    continue
                for query in enabled_queries:
                    if "feed" not in query.get("channels", ["feed"]):
                        continue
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
            detail = f"Parsed {len(parsed.items)} item(s); main candidates={counts['main']}, new main={counts['new_main']}, review={counts['review']} (numeric={counts['numeric_review']}), new review={counts['new_review']}, outside lookback={counts['outside_lookback']}; rejected items={len(parsed.rejections)}."
            status(sid, state, detail, counts=counts, rejections=parsed.rejections)
        except Exception as exc:
            track_execution_error(execution_errors, exc, phase="feed", context=sid, secrets=secrets)
            status(sid, "error", redact(str(exc), secrets))

    openalex_settings = settings.get("openalex", {})
    if openalex_settings.get("enabled", True):
        client = OpenAlexClient(settings, api_key, fixture_dir)
        promotions = set(config.get("promotions", {}).get("openalex_ids", []))
        for query in enabled_queries:
            openalex_query = query.get("openalex") or {}
            if "openalex" not in query.get("channels", []) or not openalex_query.get("enabled", False):
                continue
            qid = query["id"]
            try:
                payload = client.fetch_query(query, start_date, end_date)
                works = payload["works"]
                counts = {"reported": payload.get("count", len(works)), "fetched": len(works), "main": 0, "new_main": 0, "review": 0, "numeric_review": 0, "new_review": 0, "rejected": 0}
                slice_audit = payload.get("slices") or []
                counts["date_slices"] = len(slice_audit)
                counts["truncated_date_slices"] = sum(bool(item.get("truncated")) for item in slice_audit)
                for raw_work in works:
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
                detail = prefix + f". Main candidates={counts['main']}, new main={counts['new_main']}, review={counts['review']} (numeric={counts['numeric_review']}), new review={counts['new_review']}, rejected={counts['rejected']}."
                if truncated:
                    detail = "TRUNCATED: " + detail
                status("openalex:" + qid, state, detail, counts=counts, openalex_slices=slice_audit)
            except Exception as exc:
                track_execution_error(execution_errors, exc, phase="openalex", context=qid, secrets=secrets)
                status("openalex:" + qid, "error", redact(str(exc), secrets))
    else:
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

    incomplete = any(entry["status"] in {"error", "incomplete", "truncated"} for entry in statuses)
    all_findings = storage.all_records("findings")
    all_reviews = storage.all_records("review")
    totals = {
        "new_findings": len(new_findings),
        "new_review": len(new_reviews),
        "all_findings": len(all_findings),
        "all_review": len(all_reviews),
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


def run_pipeline(
    *,
    config_dir: Path,
    data_dir: Path,
    output_dir: Path,
    fixture_dir: Path | None = None,
    now: datetime | None = None,
    api_key: str | None = None,
    clock: Callable[[], float] | None = None,
) -> dict[str, Any]:
    """Use persistent time-budgeted rotation only when configuration enables it."""
    config = load_config(config_dir)
    rotation = config["settings"].get("rotation", {})
    if rotation.get("enabled", False):
        # Lazy import avoids a module cycle: rotating reuses the evidence helpers above.
        from .rotating import run_rotating_pipeline

        return run_rotating_pipeline(
            config=config,
            data_dir=data_dir,
            output_dir=output_dir,
            fixture_dir=fixture_dir,
            now=now,
            api_key=api_key,
            clock=clock,
        )
    return _run_unrotated_pipeline(
        config_dir=config_dir,
        data_dir=data_dir,
        output_dir=output_dir,
        fixture_dir=fixture_dir,
        now=now,
        api_key=api_key,
    )
