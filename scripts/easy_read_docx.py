from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from eu_monitor.easy_read import DOCX_NAME, build_easy_read_docx
from eu_monitor.util import parse_datetime


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Rebuild the cumulative easy-read DOCX from append-only monitor history")
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--now", help="ISO timestamp override for reproducible offline validation")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    now = parse_datetime(args.now) if args.now else None
    if args.now and now is None:
        print("--now must be an ISO or RFC 2822 timestamp", file=sys.stderr)
        return 2
    try:
        manifest = build_easy_read_docx(data_dir=args.data_dir, output_dir=args.output_dir, now=now)
    except Exception as exc:
        print(f"Cumulative DOCX generation failed: {exc}", file=sys.stderr)
        return 2
    print(str(args.output_dir / DOCX_NAME))
    print(json.dumps(manifest["counts"], sort_keys=True))
    print(f"SHA-256: {manifest['docx_sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
