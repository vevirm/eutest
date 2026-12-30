#!/usr/bin/env python3
"""Use documented EU Cellar REST, notification, and read-only SPARQL interfaces.

Live access is disabled unless --enable-live is explicitly supplied after endpoint
validation. --dry-run only constructs a URL. No paywall, CAPTCHA, login, or bot
control is bypassed. Saved responses receive a SHA-256 sidecar.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from eu_monitor.cellar import (  # noqa: E402
    ALLOWED_HOSTS,
    CellarClient,
    build_notification_url,
    build_resource_url,
    build_sparql_url,
)
from eu_monitor.feeds import parse_feed  # noqa: E402
from eu_monitor.http import SourceFetchError, decode_bytes  # noqa: E402
from eu_monitor.util import read_json, safe_component, sha256_bytes, sha256_text, write_json  # noqa: E402


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config-dir", type=Path, default=ROOT / "config")
    parser.add_argument("--output-dir", type=Path, default=Path("downloads/cellar"))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Print the documented request URL without network access")
    mode.add_argument("--enable-live", action="store_true", help="Explicitly enable the documented live endpoint after validation")
    subparsers = parser.add_subparsers(dest="command", required=True)

    resource = subparsers.add_parser("resource", help="Request a Cellar resource using content negotiation")
    resource.add_argument("ps_name")
    resource.add_argument("ps_id")
    resource.add_argument("--language", default="eng")
    resource.add_argument("--mime", default="application/pdf")

    notifications = subparsers.add_parser("notifications", help="Request a Cellar ingestion notification Atom feed")
    notifications.add_argument("start")
    notifications.add_argument("end", nargs="?")
    notifications.add_argument("--channel", default="ingestion")
    notifications.add_argument("--wemi-classes", default="work", help="Comma-separated WEMI classes")
    notifications.add_argument("--page", type=int, default=1)

    sparql = subparsers.add_parser("sparql", help="Run a short read-only SPARQL GET request")
    sparql.add_argument("query_file", type=Path)
    sparql.add_argument("--max-rows", type=int, default=100)
    return parser


def _save_bytes(path: Path, content: bytes) -> bool:
    """Save without overwriting; return False when an identical file already exists."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() == content:
            return False
        raise SourceFetchError(f"Refusing to overwrite different existing content: {path.name}")
    with path.open("xb") as handle:
        handle.write(content)
    return True


def _emit(sidecar: dict, output_dir: Path, stem: str, content: bytes) -> None:
    digest = sha256_bytes(content)
    sidecar["sha256"] = digest
    sidecar["bytes"] = len(content)
    write_json(output_dir / f"{stem}-{digest[:12]}.sidecar.json", sidecar)
    print(json.dumps(sidecar, ensure_ascii=False, indent=2, sort_keys=True))


def _resource(args: argparse.Namespace, settings: dict) -> int:
    url = build_resource_url(args.ps_name, args.ps_id, args.language)
    if args.dry_run:
        print(url)
        return 0
    result = CellarClient(settings).fetch_resource_result(
        args.ps_name, args.ps_id, mime_type=args.mime, language=args.language
    )
    content_type = result.content_type.split(";", 1)[0].strip().lower()
    if args.mime == "application/pdf":
        matches = result.content.startswith(b"%PDF-")
        extension = ".pdf" if matches else ".bin"
    elif "xml" in args.mime:
        matches = "xml" in content_type or result.content.lstrip().startswith(b"<")
        extension = ".xml" if matches else ".bin"
    else:
        matches = content_type == args.mime.lower()
        extension = ".bin"
    stem = f"{safe_component(args.ps_name)}-{safe_component(args.ps_id)}-{safe_component(args.language)}"
    path = args.output_dir / f"{stem}-{sha256_bytes(result.content)[:12]}{extension}"
    created = _save_bytes(path, result.content)
    sidecar = {
        "interface": "cellar_rest_resource",
        "ps_name": args.ps_name,
        "ps_id": args.ps_id,
        "language": args.language,
        "request_url": url,
        "final_url": result.final_url,
        "requested_mime": args.mime,
        "content_type": result.content_type,
        "content_matches_request": matches,
        "file": path.name,
        "file_created": created,
        "note": "Retrieved bytes are recorded, but content and reuse rights still require human inspection.",
    }
    _emit(sidecar, args.output_dir, stem, result.content)
    return 0 if matches else 2


def _notifications(args: argparse.Namespace, settings: dict) -> int:
    classes = [item.strip() for item in args.wemi_classes.split(",") if item.strip()]
    url = build_notification_url(
        args.start, args.end, channel=args.channel, wemi_classes=classes, page=args.page
    )
    if args.dry_run:
        print(url)
        return 0
    settings["cellar"]["channel"] = args.channel
    settings["cellar"]["wemi_classes"] = classes
    result = CellarClient(settings).fetch_notification_result(args.start, args.end, args.page)
    stem = f"notifications-{safe_component(args.channel)}-{args.page}"
    path = args.output_dir / f"{stem}-{sha256_bytes(result.content)[:12]}.xml"
    created = _save_bytes(path, result.content)
    parsed = None
    parse_error = None
    try:
        parsed = parse_feed(result.content, allowed_item_hosts=ALLOWED_HOSTS)
    except Exception as exc:
        parse_error = str(exc)
    more_entries = parsed.metadata.get("more_entries") if parsed else None
    pagination_complete = more_entries is False
    sidecar = {
        "interface": "cellar_notification_atom",
        "request_url": url,
        "final_url": result.final_url,
        "content_type": result.content_type,
        "file": path.name,
        "file_created": created,
        "feed_valid": parse_error is None,
        "parse_error": parse_error,
        "more_entries_raw": parsed.metadata.get("more_entries_raw") if parsed else None,
        "more_entries": more_entries,
        "pagination_complete": pagination_complete,
        "item_count": len(parsed.items) if parsed else 0,
        "rejections": parsed.rejections if parsed else [],
        "note": "Raw notification bytes are saved before parsing; rejections or moreEntries=true make this result partial. Absence of an explicit false flag is not treated as complete.",
    }
    _emit(sidecar, args.output_dir, stem, result.content)
    return 0 if parsed and not parsed.rejections and pagination_complete else 2


def _sparql(args: argparse.Namespace, settings: dict) -> int:
    query = args.query_file.read_text(encoding="utf-8")
    url = build_sparql_url(query, max_rows=args.max_rows)
    if args.dry_run:
        print(url)
        return 0
    result = CellarClient(settings).fetch_sparql(query, max_rows=args.max_rows)
    json_valid = True
    payload = None
    try:
        payload = json.loads(decode_bytes(result.content, result.content_type))
        if not isinstance(payload, dict):
            json_valid = False
    except (json.JSONDecodeError, UnicodeError):
        json_valid = False
    digest = sha256_text(query)
    stem = f"sparql-{digest[:12]}"
    path = args.output_dir / f"{stem}-{sha256_bytes(result.content)[:12]}.{'json' if json_valid else 'bin'}"
    created = _save_bytes(path, result.content)
    bindings = ((payload or {}).get("results") or {}).get("bindings")
    sidecar = {
        "interface": "cellar_read_only_sparql_get",
        "request_url": url,
        "final_url": result.final_url,
        "content_type": result.content_type,
        "query": query,
        "query_sha256": digest,
        "json_syntax_valid": json_valid,
        "row_count_if_select_bindings": len(bindings) if isinstance(bindings, list) else None,
        "file": path.name,
        "file_created": created,
        "note": "JSON syntax validation is not independent verification of the SPARQL result.",
    }
    _emit(sidecar, args.output_dir, stem, result.content)
    return 0 if json_valid else 2


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        settings = read_json(args.config_dir / "settings.json")
        settings.setdefault("cellar", {})
        if not args.dry_run:
            if not args.enable_live:
                raise SourceFetchError("Live Cellar access is disabled; use --dry-run or explicitly pass --enable-live after validation")
            settings["cellar"]["enabled"] = True
        if args.command == "resource":
            return _resource(args, settings)
        if args.command == "notifications":
            return _notifications(args, settings)
        if args.command == "sparql":
            return _sparql(args, settings)
        raise ValueError("Unknown command")
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
