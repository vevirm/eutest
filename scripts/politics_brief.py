from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from eu_monitor.politics_brief import BRIEF_NAME, build_politics_brief
from eu_monitor.util import parse_datetime


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Rebuild the cumulative extractive EU politics reading brief")
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--now", help="ISO timestamp override for reproducible offline validation")
    parser.add_argument("--document-label", help="Optional visible label, for example OFFLINE DEMONSTRATION")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    now = parse_datetime(args.now) if args.now else None
    if args.now and now is None:
        print("--now must be an ISO or RFC 2822 timestamp", file=sys.stderr)
        return 2
    try:
        manifest = build_politics_brief(
            data_dir=args.data_dir,
            output_dir=args.output_dir,
            now=now,
            document_label=args.document_label,
        )
    except Exception as exc:
        print(f"EU politics brief generation failed: {exc}", file=sys.stderr)
        return 2
    print(str(args.output_dir / BRIEF_NAME))
    print(json.dumps(manifest["counts"], sort_keys=True))
    print(f"SHA-256: {manifest['brief_sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
