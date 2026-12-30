import json
import shutil
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from eu_monitor.easy_read import DOCX_NAME, MANIFEST_NAME, _derive_run_summary, build_easy_read_docx, inspect_docx
from eu_monitor.util import read_json, read_jsonl, write_json
from scripts import easy_read_docx


ROOT = Path(__file__).resolve().parents[1]
FIRST_NOW = datetime(2026, 12, 30, 10, 0, 0, tzinfo=timezone.utc)
SECOND_NOW = datetime(2026, 12, 30, 11, 0, 0, tzinfo=timezone.utc)
NEW_RUN = "20261230T110000Z"


def append_jsonl(path: Path, record: dict) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")


def new_finding() -> dict:
    quote = "Horizon Europe supports the cumulative test finding."
    return {
        "record_type": "openalex_finding",
        "status": "source_bound",
        "record_id": "f" * 64,
        "source": {
            "id": "openalex",
            "metadata_provider": "OpenAlex",
            "repository_or_source": "Test repository",
            "publisher_status": "not asserted from OpenAlex repository/location metadata",
        },
        "item": {
            "title": "New cumulative test finding",
            "url": "https://example.org/cumulative-finding",
            "openalex_id": "https://openalex.org/W999",
            "publication_date": "2026-12-30",
        },
        "query": {"id": "research_horizon", "topic": "Research"},
        "evidence": {
            "quotes": [{
                "quote": quote,
                "evidence_scope": "openalex_title_metadata",
                "field": "title",
                "quote_sha256": "a" * 64,
                "field_sha256": "b" * 64,
            }]
        },
        "ingest": {"run_id": NEW_RUN, "mode": "offline_fixture"},
    }


def new_review() -> dict:
    return {
        "record_type": "openalex_candidate_review",
        "status": "review",
        "record_id": "r" * 64,
        "source": {"id": "openalex", "metadata_provider": "OpenAlex"},
        "item": {
            "title": "New cumulative review record",
            "url": "https://example.org/cumulative-review",
            "publication_date": "2026-12-30",
        },
        "query": {"id": "research_foresight", "topic": "Research and foresight"},
        "reasons": ["abstract_only_or_cross_field_match"],
        "evidence": {"quotes": []},
        "ingest": {"run_id": NEW_RUN, "mode": "offline_fixture"},
    }


class EasyReadTests(unittest.TestCase):
    def test_derived_run_with_deferred_or_skipped_status_is_incomplete(self):
        for state in ("deferred", "skipped"):
            with self.subTest(state=state):
                derived = _derive_run_summary(f"run-{state}", [
                    {"status": "ok", "recorded_at": "2026-12-30T10:00:00Z"},
                    {"status": state, "recorded_at": "2026-12-30T10:01:00Z"},
                ])
                self.assertEqual(derived["status"], "incomplete")

    def test_cumulative_docx_preserves_history_and_appends_without_duplicates(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data_dir = root / "data"
            output_dir = root / "output"
            shutil.copytree(ROOT / "examples" / "demo-data", data_dir)
            output_dir.mkdir()
            shutil.copy(ROOT / "examples" / "demo-output" / "index.json", output_dir / "index.json")

            first = build_easy_read_docx(data_dir=data_dir, output_dir=output_dir, now=FIRST_NOW)
            self.assertEqual(first["counts"]["main_records"], 9)
            self.assertEqual(first["counts"]["review_records"], 31)
            first_bytes = (output_dir / DOCX_NAME).read_bytes()
            first_text = inspect_docx(first_bytes)["text"]
            self.assertIn("Industrial production up by 0.2%", first_text)
            self.assertIn("Review queue: all 31 stored records", first_text)

            append_jsonl(data_dir / "findings.jsonl", new_finding())
            append_jsonl(data_dir / "review.jsonl", new_review())
            append_jsonl(data_dir / "source-status.jsonl", {
                "run_id": NEW_RUN,
                "id": "openalex:research_horizon",
                "status": "ok",
                "detail": "Processed 1/1 work(s)",
                "recorded_at": "2026-12-30T11:00:00Z",
                "counts": {"new_main": 1, "new_review": 1},
            })
            append_jsonl(data_dir / "source-status.jsonl", {
                "run_id": NEW_RUN,
                "id": "feed:test:security",
                "status": "deferred",
                "detail": "NOT SCANNED: internal collection budget exhausted before this task started",
                "recorded_at": "2026-12-30T11:00:00Z",
            })
            summary = {
                "run_id": NEW_RUN,
                "started_at": "2026-12-30T11:00:00Z",
                "completed_at": "2026-12-30T11:00:01Z",
                "status": "incomplete",
                "totals": {"new_findings": 1, "new_review": 1, "all_findings": 10, "all_review": 32},
                "lookback": {"start": "2026-06-30", "end": "2026-12-30", "days": 183},
                "rotation": {"elapsed_seconds": 12.5, "budget_exhausted": True},
                "statuses": [],
            }
            write_json(output_dir / "index.json", summary)
            state = read_json(data_dir / "state.json")
            state.setdefault("runs", []).append(summary)
            write_json(data_dir / "state.json", state)

            second = build_easy_read_docx(data_dir=data_dir, output_dir=output_dir, now=SECOND_NOW)
            second_bytes = (output_dir / DOCX_NAME).read_bytes()
            inspected = inspect_docx(second_bytes)
            text = inspected["text"]
            self.assertEqual(second["counts"]["main_records"], 10)
            self.assertEqual(second["counts"]["review_records"], 32)
            self.assertEqual(second["counts"]["runs"], 2)
            self.assertNotEqual(first_bytes, second_bytes)
            self.assertIn("Industrial production up by 0.2%", text)
            self.assertIn("New cumulative test finding", text)
            self.assertIn("New cumulative review record", text)
            self.assertIn("NOT SCANNED", text)
            self.assertIn("20261230T095217Z", text)
            self.assertIn(NEW_RUN, text)
            self.assertIn("OpenAlex metadata only; no full text was retrieved or read", text)
            for record in read_jsonl(data_dir / "findings.jsonl") + read_jsonl(data_dir / "review.jsonl"):
                self.assertIn(record["record_id"], text)

            third = build_easy_read_docx(data_dir=data_dir, output_dir=output_dir, now=SECOND_NOW)
            self.assertEqual(third["docx_sha256"], second["docx_sha256"])
            self.assertEqual((output_dir / DOCX_NAME).read_bytes(), second_bytes)
            self.assertEqual(read_json(output_dir / MANIFEST_NAME)["counts"], second["counts"])

    def test_empty_storage_builds_a_valid_explicitly_empty_docx(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            manifest = build_easy_read_docx(data_dir=root / "data", output_dir=root / "output", now=FIRST_NOW, document_label="OFFLINE DEMONSTRATION: fixture data only, not live results.")
            self.assertEqual(manifest["counts"]["main_records"], 0)
            self.assertEqual(manifest["counts"]["review_records"], 0)
            inspected = inspect_docx((root / "output" / DOCX_NAME).read_bytes())
            self.assertIn("OFFLINE DEMONSTRATION: fixture data only, not live results.", inspected["text"])
            self.assertIn("No run history is stored yet.", inspected["text"])
            self.assertIn("No main finding records are stored.", inspected["text"])
            self.assertIn("No review records are stored.", inspected["text"])

    def test_invalid_jsonl_is_not_silently_ignored(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data_dir = root / "data"
            data_dir.mkdir()
            (data_dir / "findings.jsonl").write_text("{not-json}\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                build_easy_read_docx(data_dir=data_dir, output_dir=root / "output", now=FIRST_NOW)
            self.assertFalse((root / "output" / DOCX_NAME).exists())
            self.assertEqual(easy_read_docx.main(["--data-dir", str(data_dir), "--output-dir", str(root / "output")]), 2)

    def test_workflow_rebuilds_after_every_monitor_outcome_and_preserves_schedule(self):
        hidden = (ROOT / ".github" / "workflows" / "monitor.yml").read_bytes()
        visible = (ROOT / "github-workflows" / "monitor.yml").read_bytes()
        self.assertEqual(hidden, visible)
        text = hidden.decode("utf-8")
        self.assertIn("id: easy_read", text)
        self.assertIn("python -m scripts.easy_read_docx --data-dir data --output-dir output", text)
        self.assertIn("steps.easy_read.outcome", text)
        self.assertIn("timeout-minutes: 25", text)
        self.assertEqual(text.count("- cron:"), 4)
        for cron in ('20 0 * * *', '20 6 * * *', '20 12 * * *', '20 18 * * *'):
            self.assertIn(f'cron: "{cron}"', text)


if __name__ == "__main__":
    unittest.main()
