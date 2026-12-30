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
