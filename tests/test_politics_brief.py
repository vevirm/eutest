import json
import shutil
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from eu_monitor.politics_brief import BRIEF_NAME, BRIEF_MANIFEST_NAME, build_politics_brief, inspect_brief
from eu_monitor.util import read_json, read_jsonl, sha256_text, write_json
from scripts import politics_brief as politics_brief_script


ROOT = Path(__file__).resolve().parents[1]
FIRST_NOW = datetime(2026, 12, 30, 10, 0, 0, tzinfo=timezone.utc)
SECOND_NOW = datetime(2026, 12, 30, 11, 0, 0, tzinfo=timezone.utc)
NEW_RUN = "20261230T110000Z"


def append_jsonl(path: Path, record: dict) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")


def synthetic_finding() -> dict:
    quote = "Rule of Law Report remains visible in the cumulative brief."
    return {
        "record_type": "feed_finding",
        "status": "source_bound",
        "record_id": "f" * 64,
        "source": {"id": "council_press", "publisher": "Council of the European Union"},
        "item": {
            "title": "New cumulative politics finding",
            "url": "https://www.consilium.europa.eu/new-cumulative-finding",
            "publication_date": "2026-12-30",
        },
        "query": {
            "id": "democracy_rule_of_law",
            "topic": "Democracy and rule of law",
            "matched_phrases": [{"phrase": "Rule of Law Report"}],
        },
        "evidence": {
            "quotes": [{
                "quote": quote,
                "field": "title",
                "evidence_scope": "official_feed_title",
                "quote_sha256": sha256_text(quote),
                "field_sha256": sha256_text(quote),
            }],
            "source_fields": {
                "title": {"text": quote, "sha256": sha256_text(quote), "evidence_scope": "official_feed_title"}
            },
        },
        "ingest": {"run_id": NEW_RUN, "mode": "offline_fixture"},
    }


def synthetic_abstract_review() -> dict:
    abstract = "This source-provided abstract contains useful information but remains quarantined."
    return {
        "record_type": "openalex_candidate_review",
        "status": "review",
        "record_id": "r" * 64,
        "source": {"id": "openalex", "metadata_provider": "OpenAlex"},
        "item": {
            "title": "New cumulative abstract review",
            "url": "https://openalex.org/W999",
            "openalex_id": "https://openalex.org/W999",
            "publication_date": "2026-12-30",
        },
        "query": {"id": "research_foresight", "topic": "Research and foresight"},
        "reasons": ["abstract_only_or_cross_field_match"],
        "evidence": {
            "quotes": [],
            "source_fields": {
                "abstract": {
                    "text": abstract,
                    "sha256": sha256_text(abstract),
                    "evidence_scope": "openalex_abstract_metadata",
                }
            },
        },
        "ingest": {"run_id": NEW_RUN, "mode": "offline_fixture"},
    }


def demo_dirs(root: Path) -> tuple[Path, Path]:
    data_dir = root / "data"
    output_dir = root / "output"
    shutil.copytree(ROOT / "examples" / "demo-data", data_dir)
    output_dir.mkdir()
    shutil.copy(ROOT / "examples" / "demo-output" / "index.json", output_dir / "index.json")
    return data_dir, output_dir


class PoliticsBriefTests(unittest.TestCase):
    def test_cumulative_brief_preserves_records_abstracts_gaps_and_determinism(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data_dir, output_dir = demo_dirs(root)
            first = build_politics_brief(
                data_dir=data_dir,
                output_dir=output_dir,
                now=FIRST_NOW,
                document_label="OFFLINE DEMONSTRATION: fixture data only, not live results",
            )
            self.assertEqual(first["counts"]["main_records"], 9)
            self.assertEqual(first["counts"]["review_records"], 31)
            self.assertEqual(first["counts"]["record_entries"], 40)
            first_bytes = (output_dir / BRIEF_NAME).read_bytes()
            first_text = first_bytes.decode("utf-8")
            self.assertIn("OFFLINE DEMONSTRATION", first_text)
            self.assertIn("openalex_abstract_metadata", first_text)
            self.assertIn("official_feed_summary", first_text)
            self.assertIn("abstract_only_or_cross_field_match", first_text)
            self.assertIn("does not call an LLM", first_text)
            for record in read_jsonl(data_dir / "findings.jsonl") + read_jsonl(data_dir / "review.jsonl"):
                self.assertIn(record["record_id"], first_text)
                for quote in record.get("evidence", {}).get("quotes", []):
                    self.assertIn(quote["quote"], first_text)

            append_jsonl(data_dir / "findings.jsonl", synthetic_finding())
            append_jsonl(data_dir / "review.jsonl", synthetic_abstract_review())
            append_jsonl(data_dir / "source-status.jsonl", {
                "run_id": NEW_RUN,
                "id": "feed:test:democracy",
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
                "statuses": [],
            }
            write_json(output_dir / "index.json", summary)
            state = read_json(data_dir / "state.json")
            state.setdefault("runs", []).append(summary)
            write_json(data_dir / "state.json", state)

            second = build_politics_brief(data_dir=data_dir, output_dir=output_dir, now=SECOND_NOW)
            second_bytes = (output_dir / BRIEF_NAME).read_bytes()
            second_text = second_bytes.decode("utf-8")
            self.assertEqual(second["counts"]["main_records"], 10)
            self.assertEqual(second["counts"]["review_records"], 32)
            self.assertEqual(second["counts"]["runs"], 2)
            self.assertGreaterEqual(second["counts"]["complete_abstract_fields_rendered"], 1)
            self.assertNotEqual(first_bytes, second_bytes)
            self.assertIn("New cumulative politics finding", second_text)
            self.assertIn("New cumulative abstract review", second_text)
            self.assertIn("This source-provided abstract contains useful information but remains quarantined.", second_text)
            self.assertIn("Complete source-provided OpenAlex abstract metadata (not publisher full text)", second_text)
            self.assertIn("NOT SCANNED", second_text)
            self.assertIn("20261230T095217Z", second_text)
            self.assertIn(NEW_RUN, second_text)
            for record in read_jsonl(data_dir / "findings.jsonl") + read_jsonl(data_dir / "review.jsonl"):
                self.assertIn(record["record_id"], second_text)

            third = build_politics_brief(data_dir=data_dir, output_dir=output_dir, now=SECOND_NOW)
            self.assertEqual(third["brief_sha256"], second["brief_sha256"])
            self.assertEqual((output_dir / BRIEF_NAME).read_bytes(), second_bytes)
            self.assertEqual(read_json(output_dir / BRIEF_MANIFEST_NAME)["counts"], second["counts"])
            self.assertGreater(inspect_brief(second_text)["characters"], 0)

    def test_empty_storage_and_invalid_jsonl_are_explicit(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            manifest = build_politics_brief(
                data_dir=root / "data",
                output_dir=root / "output",
                now=FIRST_NOW,
                document_label="OFFLINE DEMONSTRATION: empty fixture",
            )
            self.assertEqual(manifest["counts"]["record_entries"], 0)
            text = (root / "output" / BRIEF_NAME).read_text(encoding="utf-8")
            self.assertIn("No run history is stored yet.", text)
            self.assertIn("No main finding records are stored.", text)
            self.assertIn("No review records are stored.", text)

            data_dir = root / "bad-data"
            data_dir.mkdir()
            (data_dir / "findings.jsonl").write_text("{not-json}\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                build_politics_brief(data_dir=data_dir, output_dir=root / "bad-output", now=FIRST_NOW)
            self.assertFalse((root / "bad-output" / BRIEF_NAME).exists())
            self.assertEqual(politics_brief_script.main(["--data-dir", str(data_dir), "--output-dir", str(root / "bad-output")]), 2)

    def test_workflow_rebuilds_brief_after_every_monitor_outcome(self):
        hidden = (ROOT / ".github" / "workflows" / "monitor.yml").read_bytes()
        visible = (ROOT / "github-workflows" / "monitor.yml").read_bytes()
        self.assertEqual(hidden, visible)
        text = hidden.decode("utf-8")
        self.assertIn("id: politics_brief", text)
        self.assertIn("python -m scripts.politics_brief --data-dir data --output-dir output", text)
        self.assertIn("steps.politics_brief.outcome", text)
        self.assertIn("timeout-minutes: 25", text)
        self.assertEqual(text.count("- cron:"), 4)
        for cron in ('20 0 * * *', '20 6 * * *', '20 12 * * *', '20 18 * * *'):
            self.assertIn(f'cron: "{cron}"', text)


if __name__ == "__main__":
    unittest.main()
