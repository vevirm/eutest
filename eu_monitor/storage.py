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
        state.setdefault("seen", {"findings": {}, "review": {}})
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

    def save_state(self) -> None:
        write_json(self.state_path, self.state)

    def all_records(self, kind: str) -> list[dict[str, Any]]:
        return read_jsonl(self.paths[kind])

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
        self.state.setdefault("runs", []).append(summary)
        self.state["runs"] = self.state["runs"][-200:]
        self.save_state()
