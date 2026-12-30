from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from .openalex import validate_search
from .util import is_https, read_json, url_host


BANNED_BARE_PHRASES = {"ai", "security", "industry", "money", "research", "digital", "energy", "politics", "europe"}


def load_config(config_dir: Path) -> dict[str, Any]:
    settings = read_json(config_dir / "settings.json")
    sources = read_json(config_dir / "sources.json")["sources"]
    queries = read_json(config_dir / "queries.json")["queries"]
    promotions_path = config_dir / "promotions.json"
    promotions = read_json(promotions_path) if promotions_path.exists() else {"openalex_ids": []}
    config = {"settings": settings, "sources": sources, "queries": queries, "promotions": promotions}
    validate_config(config)
    return config


def validate_config(config: dict[str, Any]) -> None:
    settings = config["settings"]
    if settings.get("numeric_mode") != "strict":
        raise ValueError("Only numeric_mode=strict is supported")
    if not isinstance(settings.get("lookback_days"), int) or settings["lookback_days"] < 1:
        raise ValueError("lookback_days must be a positive integer")
    storage_max = settings.get("storage_max_jsonl_bytes", 40_000_000)
    if type(storage_max) is not int or not 1024 <= storage_max <= 45_000_000:
        raise ValueError("storage_max_jsonl_bytes must be an integer from 1024 to 45000000")
    rotation = settings.get("rotation", {"enabled": False})
    if not isinstance(rotation, dict) or type(rotation.get("enabled", False)) is not bool:
        raise ValueError("rotation.enabled must be a boolean")
    workflow_timeout = settings.get("workflow_timeout_minutes", 25)
    default_budget = 20 if rotation.get("enabled", False) else 0
    run_budget = settings.get("run_budget_minutes", default_budget)
    if type(workflow_timeout) is not int or not 1 <= workflow_timeout <= 360:
        raise ValueError("workflow_timeout_minutes must be an integer from 1 to 360")
    if type(run_budget) is not int or not 0 <= run_budget < workflow_timeout:
        raise ValueError("run_budget_minutes must be an integer from 0 up to workflow_timeout_minutes - 1")
    if rotation.get("enabled", False):
        if run_budget < 1:
            raise ValueError("Enabled rotation needs a positive run_budget_minutes")
        if workflow_timeout - run_budget < 5:
            raise ValueError("Enabled rotation must reserve at least 5 minutes for tests, output, and commit")
    openalex_settings = settings.get("openalex", {})
    if openalex_settings.get("enabled", True):
        per_page = openalex_settings.get("per_page", 25)
        max_pages = openalex_settings.get("max_pages", 2)
        if type(per_page) is not int or not 1 <= per_page <= 100:
            raise ValueError("openalex.per_page must be an integer from 1 to 100")
        if type(max_pages) is not int or not 1 <= max_pages <= 20:
            raise ValueError("openalex.max_pages must be an integer from 1 to 20 per date slice")
    deep_scan = settings.get("deep_scan", {"enabled": False})
    if not isinstance(deep_scan, dict) or type(deep_scan.get("enabled", False)) is not bool:
        raise ValueError("deep_scan.enabled must be a boolean")
    if deep_scan.get("enabled", False):
        if not rotation.get("enabled", False):
            raise ValueError("deep_scan.enabled requires rotation.enabled so inventory and page work cannot be ignored")
        integer_limits = {
            "max_pages_per_run": (1, 2000),
            "max_page_bytes": (1024, 20_000_000),
            "min_text_characters": (80, 10_000),
            "max_text_characters": (1000, 2_000_000),
            "history_max_urls": (0, 100_000),
            "max_quotes_per_query": (1, 5),
            "max_discovered_links_per_page": (0, 100),
            "max_discovered_tasks_per_run": (0, 5000),
            "max_stored_backlog_tasks": (1, 10_000),
            "max_discovery_depth": (1, 3),
        }
        defaults = {
            "max_pages_per_run": 2000,
            "max_page_bytes": 3_000_000,
            "min_text_characters": 200,
            "max_text_characters": 500_000,
            "history_max_urls": 20000,
            "max_quotes_per_query": 3,
            "max_discovered_links_per_page": 25,
            "max_discovered_tasks_per_run": 600,
            "max_stored_backlog_tasks": 2000,
            "max_discovery_depth": 1,
        }
        for key, (minimum, maximum) in integer_limits.items():
            value = deep_scan.get(key, defaults[key])
            if type(value) is not int or not minimum <= value <= maximum:
                raise ValueError(f"deep_scan.{key} must be an integer from {minimum} to {maximum}")
        minimum_text = deep_scan.get("min_text_characters", 200)
        maximum_text = deep_scan.get("max_text_characters", 500_000)
        if minimum_text >= maximum_text:
            raise ValueError("deep_scan.min_text_characters must be smaller than max_text_characters")
        for key in ("include_history", "discover_article_links"):
            if type(deep_scan.get(key, True)) is not bool:
                raise ValueError(f"deep_scan.{key} must be a boolean")
        if type(deep_scan.get("discover_from_history", False)) is not bool:
            raise ValueError("deep_scan.discover_from_history must be a boolean")
        if deep_scan.get("discover_article_links", True) and not deep_scan.get("include_history", True):
            raise ValueError("deep_scan.discover_article_links requires include_history so no-match discoveries are not repeatedly rediscovered")
        if (
            deep_scan.get("max_discovery_depth", 1) > 1
            or deep_scan.get("discover_from_history", False)
        ) and not deep_scan.get("discover_article_links", True):
            raise ValueError("Recursive or history discovery requires deep_scan.discover_article_links")
        host_interval = deep_scan.get("min_seconds_between_host_fetches", 1.0)
        if isinstance(host_interval, bool) or not isinstance(host_interval, (int, float)) or not 0 <= host_interval <= 60:
            raise ValueError("deep_scan.min_seconds_between_host_fetches must be a number from 0 to 60")
    if not any(source.get("enabled", False) for source in config["sources"]):
        raise ValueError("At least one source must be enabled")
    if not any(query.get("enabled", False) for query in config["queries"]):
        raise ValueError("At least one query must be enabled")
    source_ids: set[str] = set()
    for source in config["sources"]:
        sid = source["id"]
        if not isinstance(sid, str) or not re.fullmatch(r"[a-z][a-z0-9_]*", sid):
            raise ValueError(f"Invalid source id: {sid!r}")
        if sid in source_ids:
            raise ValueError(f"Duplicate source id: {sid}")
        source_ids.add(sid)
        if not source.get("enabled", False):
            continue
        if source.get("kind") not in {"rss", "atom"}:
            raise ValueError(f"Enabled source {sid} must have kind rss or atom")
        if not is_https(source.get("url", "")):
            raise ValueError(f"Enabled source {sid} needs an HTTPS URL")
        if url_host(source["url"]) not in set(source.get("allowed_feed_hosts", [])):
            raise ValueError(f"Source {sid} feed host is not in allowed_feed_hosts")
        if not source.get("allowed_item_hosts"):
            raise ValueError(f"Source {sid} needs allowed_item_hosts")
    query_ids: set[str] = set()
    for query in config["queries"]:
        qid = query["id"]
        if not isinstance(qid, str) or not re.fullmatch(r"[a-z][a-z0-9_]*", qid):
            raise ValueError(f"Invalid query id: {qid!r}")
        if qid in query_ids:
            raise ValueError(f"Duplicate query id: {qid}")
        query_ids.add(qid)
        groups = query.get("required_groups", [])
        if not groups or any(not group for group in groups):
            raise ValueError(f"Query {qid} needs non-empty required_groups")
        for group in groups:
            for phrase in group:
                if not isinstance(phrase, str) or not phrase.strip():
                    raise ValueError(f"Query {qid} contains an empty or non-string phrase")
                if phrase.strip().casefold() in BANNED_BARE_PHRASES:
                    raise ValueError(f"Query {qid} uses banned bare phrase: {phrase}")
        channels = set(query.get("channels", ["feed"]))
        if not channels <= {"feed", "openalex"}:
            raise ValueError(f"Query {qid} has unsupported channels")
        openalex = query.get("openalex") or {}
        if query.get("enabled", False):
            if not channels:
                raise ValueError(f"Enabled query {qid} needs at least one channel")
            if "openalex" in channels:
                if not openalex.get("enabled", False):
                    raise ValueError(f"Query {qid} enables the OpenAlex channel but openalex.enabled is false")
                validate_search(openalex.get("search", ""))
            elif openalex.get("enabled", False):
                raise ValueError(f"Query {qid} has openalex.enabled=true but no OpenAlex channel")
    promotions = config.get("promotions", {})
    promotion_ids = promotions.get("openalex_ids", [])
    if not isinstance(promotion_ids, list):
        raise ValueError("promotions.openalex_ids must be a list")
    for work_id in promotion_ids:
        if not isinstance(work_id, str) or not re.fullmatch(r"https://openalex\.org/W\d+", work_id):
            raise ValueError(f"Invalid promoted OpenAlex id: {work_id!r}")
