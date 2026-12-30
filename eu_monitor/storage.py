import gzip
import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any

from .util import (
    append_jsonl,
    atomic_write_text,
    isoformat,
    read_json,
    read_jsonl_history,
    utc_now,
    write_json,
)


DEFAULT_MAX_JSONL_BYTES = 40_000_000
CHUNK_NAME = re.compile(r"^(\d{8})\.jsonl\.gz$")
STAGING_NAME = re.compile(r"^\.rotating-(\d{8})\.jsonl$")


def _file_hash(path: Path, *, compressed: bool = False) -> tuple[str, int]:
    digest = hashlib.sha256()
    size = 0
    opener = gzip.open if compressed else Path.open
    with opener(path, "rb") as handle:
        while True:
            block = handle.read(1024 * 1024)
            if not block:
                break
            digest.update(block)
            size += len(block)
    return digest.hexdigest(), size


class Storage:
    """Append-only JSONL with crash-recoverable compressed history chunks.

    Active files keep their existing names. When a chunk reaches the configured
    byte ceiling, its exact bytes are compressed into data/history/<kind>/ and
    a new active file starts. Readers return older chunks first, then active.
    """

    def __init__(self, data_dir: Path, *, max_jsonl_bytes: int = DEFAULT_MAX_JSONL_BYTES):
        if type(max_jsonl_bytes) is not int or max_jsonl_bytes < 1:
            raise ValueError("max_jsonl_bytes must be a positive integer")
        self.data_dir = data_dir
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.max_jsonl_bytes = max_jsonl_bytes
        self.paths = {
            "findings": self.data_dir / "findings.jsonl",
            "review": self.data_dir / "review.jsonl",
            "status": self.data_dir / "source-status.jsonl",
            "feed_items": self.data_dir / "feed-items.jsonl",
        }
        self.state_path = self.data_dir / "state.json"
        self._recover_rotations()
        self._rotate_oversize_active()
        self.state = self._load_state()
        self._reconcile()

    def _chunk_dir(self, kind: str) -> Path:
        return self.data_dir / "history" / self.paths[kind].stem

    def _numbered_files(self, kind: str, pattern: re.Pattern[str]) -> list[tuple[int, Path]]:
        directory = self._chunk_dir(kind)
        if not directory.exists():
            return []
        numbered = []
        for path in directory.iterdir():
            match = pattern.fullmatch(path.name)
            if path.is_file() and match:
                numbered.append((int(match.group(1)), path))
        return sorted(numbered)

    def _next_sequence(self, kind: str) -> int:
        sequences = [
            sequence
            for sequence, _ in (
                self._numbered_files(kind, CHUNK_NAME)
                + self._numbered_files(kind, STAGING_NAME)
            )
        ]
        sequence = max(sequences, default=0) + 1
        if sequence > 99_999_999:
            raise ValueError(f"JSONL chunk sequence exhausted for {kind}")
        return sequence

    def _compress_staging(self, kind: str, sequence: int, staging: Path) -> Path:
        directory = self._chunk_dir(kind)
        final = directory / f"{sequence:08d}.jsonl.gz"
        temporary = directory / f".{sequence:08d}.tmp"
        if temporary.exists():
            temporary.unlink()
        source_hash = hashlib.sha256()
        source_size = 0
        try:
            with staging.open("rb") as source, temporary.open("wb") as raw_target:
                with gzip.GzipFile(
                    filename="",
                    mode="wb",
                    fileobj=raw_target,
                    compresslevel=9,
                    mtime=0,
                ) as target:
                    while True:
                        block = source.read(1024 * 1024)
                        if not block:
                            break
                        source_hash.update(block)
                        source_size += len(block)
                        target.write(block)
                raw_target.flush()
                os.fsync(raw_target.fileno())
            checked_hash, checked_size = _file_hash(temporary, compressed=True)
            if checked_hash != source_hash.hexdigest() or checked_size != source_size:
                raise ValueError(f"Compressed JSONL verification failed for {staging}")
            os.replace(temporary, final)
        except Exception:
            if temporary.exists():
                temporary.unlink()
            raise
        return final

    def _recover_rotations(self) -> None:
        for kind in self.paths:
            directory = self._chunk_dir(kind)
            for sequence, staging in self._numbered_files(kind, STAGING_NAME):
                final = directory / f"{sequence:08d}.jsonl.gz"
                if final.exists():
                    if _file_hash(staging) != _file_hash(final, compressed=True):
                        raise ValueError(f"JSONL rotation recovery hash mismatch: {staging}")
                else:
                    self._compress_staging(kind, sequence, staging)
                staging.unlink()
            if directory.exists():
                # A stop can happen after the old active file was moved but
                # before the new empty active file was created.
                self.paths[kind].touch(exist_ok=True)
            for temporary in directory.glob(".*.tmp") if directory.exists() else []:
                temporary.unlink()

    def _rotate_active(self, kind: str) -> bool:
        path = self.paths[kind]
        if not path.exists() or path.stat().st_size == 0:
            return False
        directory = self._chunk_dir(kind)
        directory.mkdir(parents=True, exist_ok=True)
        sequence = self._next_sequence(kind)
        staging = directory / f".rotating-{sequence:08d}.jsonl"
        os.replace(path, staging)
        # If compression stops, staging remains for deterministic recovery.
        self._compress_staging(kind, sequence, staging)
        staging.unlink()
        atomic_write_text(path, "")
        return True

    def _rotate_oversize_active(self) -> None:
        for kind, path in self.paths.items():
            if path.exists() and path.stat().st_size > self.max_jsonl_bytes:
                self._rotate_active(kind)

    def _prepare_append(self, kind: str, record: dict[str, Any]) -> None:
        encoded = (json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
        if len(encoded) > self.max_jsonl_bytes:
            raise ValueError(f"One {kind} record exceeds the JSONL chunk byte limit")
        path = self.paths[kind]
        if path.exists() and path.stat().st_size and path.stat().st_size + len(encoded) > self.max_jsonl_bytes:
            self._rotate_active(kind)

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
            for record in read_jsonl_history(self.paths[kind]):
                rid = record.get("record_id")
                if rid and rid not in seen:
                    seen[rid] = {"first_run_id": record.get("ingest", {}).get("run_id", "recovered"), "recovered": True}
        feed_item_seen = self.state["seen"].setdefault("feed_items", {})
        for record in read_jsonl_history(self.paths["feed_items"]):
            version_id = record.get("feed_item_version_id")
            if version_id and version_id not in feed_item_seen:
                feed_item_seen[version_id] = {
                    "first_run_id": record.get("ingest", {}).get("run_id", "recovered"),
                    "recovered": True,
                }

    def save_state(self) -> None:
        write_json(self.state_path, self.state)

    def all_records(self, kind: str) -> list[dict[str, Any]]:
        if kind not in {"findings", "review"}:
            raise ValueError(kind)
        return read_jsonl_history(self.paths[kind])

    def all_feed_items(self) -> list[dict[str, Any]]:
        return read_jsonl_history(self.paths["feed_items"])

    def all_statuses(self) -> list[dict[str, Any]]:
        return read_jsonl_history(self.paths["status"])

    def append_feed_item(self, record: dict[str, Any]) -> bool:
        """Append one exact feed-item version, including unmatched items."""
        version_id = record.get("feed_item_version_id")
        if not version_id:
            raise ValueError("feed_item_version_id is required")
        seen = self.state["seen"].setdefault("feed_items", {})
        if version_id in seen:
            return False
        self._prepare_append("feed_items", record)
        append_jsonl(self.paths["feed_items"], record)
        seen[version_id] = {
            "first_run_id": record.get("ingest", {}).get("run_id"),
            "first_seen_at": isoformat(utc_now()),
        }
        return True

    def append_record(self, kind: str, record: dict[str, Any]) -> bool:
        """Append and deduplicate in memory; rotation checkpoints persist state."""
        if kind not in {"findings", "review"}:
            raise ValueError(kind)
        rid = record.get("record_id")
        if not rid:
            raise ValueError("record_id is required")
        seen = self.state["seen"].setdefault(kind, {})
        if rid in seen:
            return False
        self._prepare_append(kind, record)
        append_jsonl(self.paths[kind], record)
        seen[rid] = {"first_run_id": record.get("ingest", {}).get("run_id"), "first_seen_at": isoformat(utc_now())}
        return True

    def append_status(self, status: dict[str, Any]) -> None:
        self._prepare_append("status", status)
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
        # cursor/dedup cache; active plus compressed status chunks retain history.
        runs = [*self.state.setdefault("runs", []), summary][-200:]
        compact_runs = []
        for run in runs:
            compact = {key: value for key, value in run.items() if key != "statuses"}
            compact["status_records"] = len(run.get("statuses") or [])
            compact["status_history_file"] = "data/source-status.jsonl plus data/history/source-status/"
            compact_runs.append(compact)
        self.state["runs"] = compact_runs
        self.save_state()
