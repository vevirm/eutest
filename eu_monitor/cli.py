from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from . import __version__
from .config import load_config
from .pipeline import run_pipeline
from .util import parse_datetime, redact


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="eu-monitor", description="Conservative source-bound EU policy monitor")
    parser.add_argument("--config-dir", type=Path, default=Path("config"))
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--fixture-dir", type=Path, help="Read offline RSS/OpenAlex fixtures instead of using the network")
    parser.add_argument("--now", help="ISO timestamp override for reproducible tests")
    parser.add_argument("--api-key-env", default="OPENALEX_API_KEY")
    parser.add_argument("--validate-only", action="store_true")
    parser.add_argument("--version", action="version", version=__version__)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    api_key = os.environ.get(args.api_key_env)
    try:
        if args.validate_only:
            config = load_config(args.config_dir)
            print(f"Configuration valid: {len(config['sources'])} sources, {len(config['queries'])} queries")
            return 0
        now = parse_datetime(args.now) if args.now else None
        if args.now and now is None:
            raise ValueError("--now must be an ISO or RFC 2822 timestamp")
        summary = run_pipeline(
            config_dir=args.config_dir,
            data_dir=args.data_dir,
            output_dir=args.output_dir,
            fixture_dir=args.fixture_dir,
            now=now,
            api_key=api_key,
        )
        execution_status = summary.get("execution_status")
        coverage_status = summary.get("coverage_status", summary["status"])
        print(
            f"Run {summary['run_id']}: execution={execution_status or 'not-recorded'}; "
            f"coverage={coverage_status}; new findings={summary['totals']['new_findings']}; "
            f"new review={summary['totals']['new_review']}"
        )
        # Older callers did not record execution separately; preserve their
        # original exit behavior. New runs fail only for execution errors.
        if execution_status is None:
            return 2 if summary["status"] != "complete" else 0
        return 0 if execution_status == "complete" else 2
    except Exception as exc:
        print(redact(str(exc), (api_key,)), file=sys.stderr)
        return 2
