#!/usr/bin/env python3
"""Inspect OpenAlex access metadata or download an advertised OpenAlex cached PDF.

This script does not bypass publisher controls. A landing-page or PDF URL in metadata
is not evidence that the file was downloaded. Only content.openalex.org cached PDFs
with a recorded license are downloaded by the download subcommand.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from eu_monitor.openalex import OpenAlexClient, parse_work, sanitize_access  # noqa: E402
from eu_monitor.util import read_json, redact, write_json  # noqa: E402


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config-dir", type=Path, default=ROOT / "config")
    parser.add_argument("--api-key-env", default="OPENALEX_API_KEY")
    subparsers = parser.add_subparsers(dest="command", required=True)

    metadata = subparsers.add_parser("metadata", help="Fetch and label one work's metadata and access routes")
    metadata.add_argument("work_id", help="OpenAlex id, for example W7250360099")
    metadata.add_argument("--output", type=Path, help="Write labeled JSON here instead of printing it")

    download = subparsers.add_parser("download", help="Download only an advertised OpenAlex cached PDF")
    download.add_argument("work_id", help="OpenAlex id, for example W7250360099")
    download.add_argument("--output-dir", type=Path, default=Path("downloads/openalex"))
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    api_key = os.environ.get(args.api_key_env)
    try:
        settings = read_json(args.config_dir / "settings.json")
        client = OpenAlexClient(settings, api_key)
        work = client.fetch_work(args.work_id)
        parsed = parse_work(work)
        access = sanitize_access(parsed["access"])
        if args.command == "metadata":
            result = {
                "openalex_id": parsed["openalex_id"],
                "doi": parsed["doi"],
                "title": parsed["title"],
                "publication_date": parsed["publication_date"],
                "publication_date_precision": "day",
                "type": parsed["type"],
                "language": parsed["language"],
                "is_retracted": parsed["is_retracted"],
                "is_pulled": parsed["is_pulled"],
                "abstract_evidence_scope": "openalex_abstract_metadata_reconstructed_not_publisher_full_text",
                "abstract": parsed["abstract"],
                "abstract_errors": parsed["abstract_errors"],
                "access": access,
                "access_status": "metadata only; no full-text download was attempted",
            }
            if args.output:
                write_json(args.output, result)
                print(f"Wrote labeled metadata to {args.output}")
            else:
                print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
            return 0

        try:
            download = client.download_pdf(work, args.output_dir)
        except Exception as exc:
            failure = {
                "openalex_id": parsed["openalex_id"],
                "downloaded": False,
                "error": redact(str(exc), (api_key,)),
                "access": access,
                "note": "No successful full-text access is asserted. The error may reflect availability, license metadata, or endpoint validation.",
            }
            write_json(args.output_dir / f"{args.work_id}.download-error.json", failure)
            print(json.dumps(failure, ensure_ascii=False, indent=2, sort_keys=True), file=sys.stderr)
            return 2
        result = {
            "openalex_id": parsed["openalex_id"],
            "downloaded": True,
            "file": download["path"],
            "sha256": download["sha256"],
            "bytes": download["bytes"],
            "content_type": download["content_type"],
            "source_url": download["source_url"],
            "license_metadata": download["license"],
            "license_warning": "License is OpenAlex location metadata, not independent legal advice; check the source and license before reuse.",
            "access": access,
        }
        write_json(args.output_dir / f"{args.work_id}.download.json", result)
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except Exception as exc:
        print(redact(str(exc), (api_key,)), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
