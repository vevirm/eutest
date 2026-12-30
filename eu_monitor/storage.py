from __future__ import annotations

from pathlib import Path
from typing import Any

from .util import append_jsonl, isoformat, read_json, read_jsonl, utc_now, write_json


class Storage:
    def __init__(self, data_dir: Path):
        self.data_dir = data_dir
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.paths = {
            "findings": self.data_dir / "findings.jsonl",
            "review": self.data_dir / "review.jsonl",
            "status": self.data_dir / "source-status.jsonl",
            "feed_items": self.data_dir / "feed-items.jsonl",
        }
        self.state_path = self.data_dir / "state.json"
        self.state = self._load_state()
        self._reconcile()

    def _load_state(self) -> dict[str, Any]:
        if self.state_path.exists():
            state = read_json(self.state_path)
        else:
            state = {}
        state.setdefault("version", 1)
        state.setdefault("seen", {"findings": {}, "review": {}, "feed_items": {}})
        state["seen"].setdefault("feed_items", {})
        state.setdefault("runs", [])
        state.setdefault("rotation", {"source_cursor": None, "topic_cursor": None, "last_run_id": None})
        return state

    def _reconcile(self) -> None:
        """Recover dedup state if a process stopped after JSONL append."""
        for kind in ("findings", "review"):
            seen = self.state["seen"].setdefault(kind, {})
            for record in read_jsonl(self.paths[kind]):
                rid = record.get("record_id")
                if rid and rid not in seen:
                    seen[rid] = {"first_run_id": record.get("ingest", {}).get("run_id", "recovered"), "recovered": True}
        feed_item_seen = self.state["seen"].setdefault("feed_items", {})
        for record in read_jsonl(self.paths["feed_items"]):
            version_id = record.get("feed_item_version_id")
            if version_id and version_id not in feed_item_seen:
                feed_item_seen[version_id] = {
                    "first_run_id": record.get("ingest", {}).get("run_id", "recovered"),
                    "recovered": True,
                }

    def save_state(self) -> None:
        write_json(self.state_path, self.state)

    def all_records(self, kind: str) -> list[dict[str, Any]]:
        return read_jsonl(self.paths[kind])

    def all_feed_items(self) -> list[dict[str, Any]]:
        return read_jsonl(self.paths["feed_items"])

    def append_feed_item(self, record: dict[str, Any]) -> bool:
        """Append one exact feed-item version, including unmatched items."""
        version_id = record.get("feed_item_version_id")
        if not version_id:
            raise ValueError("feed_item_version_id is required")
        seen = self.state["seen"].setdefault("feed_items", {})
        if version_id in seen:
            return False
        append_jsonl(self.paths["feed_items"], record)
        seen[version_id] = {
            "first_run_id": record.get("ingest", {}).get("run_id"),
            "first_seen_at": isoformat(utc_now()),
        }
        return True

    def append_record(self, kind: str, record: dict[str, Any]) -> bool:
        """Append and deduplicate in memory; rotation checkpoints persist state.

        A hard stop can leave the JSONL ahead of state.json. The next Storage
        instance reconciles those records before accepting new work.
        """
        if kind not in {"findings", "review"}:
            raise ValueError(kind)
        rid = record.get("record_id")
        if not rid:
            raise ValueError("record_id is required")
        seen = self.state["seen"].setdefault(kind, {})
        if rid in seen:
            return False
        append_jsonl(self.paths[kind], record)
        seen[rid] = {"first_run_id": record.get("ingest", {}).get("run_id"), "first_seen_at": isoformat(utc_now())}
        return True

    def append_status(self, status: dict[str, Any]) -> None:
        append_jsonl(self.paths["status"], status)

    def advance_rotation(self, *, run_id: str, source_cursor: str | None, topic_cursor: str | None) -> None:
        """Persist ID-based cursors before and after collection."""
        rotation = self.state.setdefault("rotation", {})
        rotation["source_cursor"] = source_cursor
        rotation["topic_cursor"] = topic_cursor
        rotation["last_run_id"] = run_id
        self.save_state()

    def finish_run(self, summary: dict[str, Any]) -> None:
        # output/index.json keeps the full run. The state file is a compact
        # cursor/dedup cache; append-only source-status.jsonl remains the complete
        # status history even when a run attempts thousands of pages.
        runs = [*self.state.setdefault("runs", []), summary][-200:]
        compact_runs = []
        for run in runs:
            compact = {key: value for key, value in run.items() if key != "statuses"}
            compact["status_records"] = len(run.get("statuses") or [])
            compact["status_history_file"] = "data/source-status.jsonl"
            compact_runs.append(compact)
        self.state["runs"] = compact_runs
        self.save_state()
