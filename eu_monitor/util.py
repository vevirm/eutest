from __future__ import annotations

import gzip
import hashlib
import json
import os
import re
import tempfile
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urlsplit


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def as_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


def isoformat(value: datetime) -> str:
    return as_utc(value).isoformat(timespec="seconds").replace("+00:00", "Z")


def parse_datetime(value: str | None) -> datetime | None:
    if not value:
        return None
    text = value.strip()
    if not text:
        return None
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
        return as_utc(parsed)
    except ValueError:
        pass
    try:
        parsed = parsedate_to_datetime(text)
        return as_utc(parsed)
    except (TypeError, ValueError, OverflowError):
        return None


def normalize_space(value: str) -> str:
    return re.sub(r"\s+", " ", value or "").strip()


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def stable_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def record_id(*parts: Any) -> str:
    return sha256_text(stable_json(parts))


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    records = []
    opener = gzip.open if path.suffix == ".gz" else Path.open
    with opener(path, "rt", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSONL at {path}:{line_number}: {exc}") from exc
    return records


def read_jsonl_history(path: Path) -> list[dict[str, Any]]:
    """Read compressed rotated chunks followed by the active JSONL file."""
    chunk_dir = path.parent / "history" / path.stem
    staging = sorted(chunk_dir.glob(".rotating-*.jsonl")) if chunk_dir.exists() else []
    if staging:
        raise ValueError(f"Incomplete JSONL rotation needs recovery: {staging[0]}")
    chunks = sorted(chunk_dir.glob("[0-9]" * 8 + ".jsonl.gz")) if chunk_dir.exists() else []
    records = []
    for chunk in chunks:
        records.extend(read_jsonl(chunk))
    records.extend(read_jsonl(path))
    return records


def append_jsonl(path: Path, record: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())


def atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    finally:
        if os.path.exists(temporary_name):
            os.unlink(temporary_name)


def write_json(path: Path, value: Any) -> None:
    atomic_write_text(path, json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def redact(value: Any, secrets: Iterable[str | None]) -> Any:
    """Redact secrets and their URL-encoded forms from arbitrary text."""
    if not isinstance(value, str):
        return value
    result = value
    for secret in secrets:
        if not secret or len(secret) < 3:
            continue
        variants = {secret}
        try:
            from urllib.parse import quote
            variants.add(quote(secret, safe=""))
        except Exception:
            pass
        for variant in variants:
            result = result.replace(variant, "[REDACTED]")
    return result


def url_host(url: str) -> str:
    try:
        return (urlsplit(url).hostname or "").lower().rstrip(".")
    except ValueError:
        return ""


def is_https(url: str) -> bool:
    try:
        parts = urlsplit(url)
        return parts.scheme.lower() == "https" and bool(parts.hostname)
    except ValueError:
        return False


def host_allowed(url: str, allowed_hosts: Iterable[str]) -> bool:
    host = url_host(url)
    allowed = {item.lower().rstrip(".") for item in allowed_hosts}
    return bool(host) and host in allowed


def safe_component(value: str, maximum: int = 120) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_.-]+", "-", value).strip("-.")
    return cleaned[:maximum] or "item"
