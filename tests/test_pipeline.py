import json
import shutil
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from eu_monitor.digest import render_stockpile
from eu_monitor.feeds import FeedItem
from eu_monitor.http import SourceFetchError
from eu_monitor.pipeline import _feed_candidate, _openalex_candidate, run_pipeline
from eu_monitor.util import read_json, read_jsonl, sha256_text


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
DEMO_CONFIG = FIXTURES / "demo_config"
NOW = datetime(2026, 12, 30, 9, 52, 17, tzinfo=timezone.utc)


def run_demo(data_dir: Path, output_dir: Path, *, fixture_dir: Path = FIXTURES, api_key: str | None = None):
    return run_pipeline(
        config_dir=DEMO_CONFIG,
        fixture_dir=fixture_dir,
        data_dir=data_dir,
        output_dir=output_dir,
        now=NOW,
        api_key=api_key,
    )


class PipelineTests(unittest.TestCase):
    def test_demo_evidence_review_and_second_run_deduplication(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data_dir = root / "data"
            output_dir = root / "output"
            first = run_demo(data_dir, output_dir)
            self.assertEqual(first["status"], "complete")
            self.assertEqual(first["started_at"], first["completed_at"])
            self.assertEqual(first["totals"]["new_findings"], 9)
            self.assertGreaterEqual(first["totals"]["new_review"], 31)
            self.assertEqual(
                sum((status.get("counts") or {}).get("new_review", 0) for status in first["statuses"]),
                first["totals"]["new_review"],
            )

            findings = read_jsonl(data_dir / "findings.jsonl")
            reviews = read_jsonl(data_dir / "review.jsonl")
            main_openalex = {record["item"]["openalex_id"] for record in findings if record["record_type"] == "openalex_finding"}
            self.assertIn("https://openalex.org/W7250360099", main_openalex)
            self.assertNotIn("https://openalex.org/W7247612655", main_openalex)
            self.assertNotIn("https://openalex.org/W7249387974", main_openalex)

            for record in findings:
                self.assertEqual(record["status"], "source_bound")
                self.assertTrue(record["evidence"]["quotes"])
                for quote in record["evidence"]["quotes"]:
                    self.assertTrue(quote["source_substring_verified"])
                    self.assertTrue(quote["all_required_groups_in_quote"])
                    self.assertTrue(quote["evidence_scope"])
                    self.assertEqual(len(quote["quote_sha256"]), 64)
                    self.assertEqual(len(quote["field_sha256"]), 64)
                    source_field = record["evidence"]["source_fields"][quote["field"]]
                    self.assertIn(quote["quote"], source_field["text"])
                    self.assertEqual(source_field["sha256"], sha256_text(source_field["text"]))
                    self.assertEqual(quote["field_sha256"], source_field["sha256"])
                    self.assertEqual(quote["quote_sha256"], sha256_text(quote["quote"]))
                    self.assertLessEqual(source_field["characters"], 50_000)
                for number in record["numbers"]:
                    self.assertEqual(number["status"], "source_bound")
                    self.assertNotEqual(number["metric_type"], "change_by")
                    self.assertTrue(number["geography"])
                    self.assertTrue(number["reference_period"] or number["comparison_period"])

            foresight_reviews = [record for record in reviews if record.get("item", {}).get("openalex_id") == "https://openalex.org/W7247612655"]
            self.assertTrue(any("abstract_only_or_cross_field_match" in record["reasons"] for record in foresight_reviews))
            dataset_reviews = [record for record in reviews if record.get("item", {}).get("openalex_id") == "https://openalex.org/W7249387974"]
            self.assertTrue(any("publication_type_requires_review:dataset" in record["reasons"] for record in dataset_reviews))
            self.assertTrue(all(record["reasons"] for record in reviews))
            findings_by_id = {record["record_id"]: record for record in findings}
            for record in reviews:
                if record["record_type"] == "numeric_review":
                    parent = findings_by_id[record["parent_record_id"]]
                    for quote in record["evidence"]["quotes"]:
                        self.assertIn(quote["quote"], parent["evidence"]["source_fields"][quote["field"]]["text"])
                else:
                    for quote in record["evidence"]["quotes"]:
                        source_field = record["evidence"]["source_fields"][quote["field"]]
                        self.assertIn(quote["quote"], source_field["text"])
                        self.assertEqual(source_field["sha256"], sha256_text(source_field["text"]))

            latest = (output_dir / "latest.md").read_text(encoding="utf-8")
            self.assertIn("Execution: COMPLETE. Coverage: COMPLETE", latest)
            self.assertIn("not a guarantee of comprehensive EU coverage", latest)
            self.assertEqual(first["execution_status"], "complete")
            self.assertEqual(first["coverage_status"], "complete")
            self.assertEqual(first["execution_errors"], [])
            self.assertIn("exact normalized source substrings only", latest)
            self.assertIn("OpenAlex cached GROBID XML", latest)
            self.assertIn("excluded from verbatim evidence", latest)
            self.assertIn("publisher:** not asserted from OpenAlex repository/location metadata", latest)
            self.assertIn("OpenAlex metadata only; no full text was retrieved or read", latest)
            self.assertIn("Advertised landing page", latest)
            self.assertNotIn("Open-access landing page", latest)
            self.assertIn("field SHA-256", latest)
            review_markdown = (output_dir / "review.md").read_text(encoding="utf-8")
            self.assertIn("OpenAlex metadata only; no full text was retrieved or read", review_markdown)
            self.assertIn("Parent main record", review_markdown)
            self.assertIn("Type:** `numeric_review`", review_markdown)

            finding_lines = (data_dir / "findings.jsonl").read_bytes()
            review_lines = (data_dir / "review.jsonl").read_bytes()
            second = run_demo(data_dir, output_dir)
            self.assertEqual(second["status"], "complete")
            self.assertEqual(second["totals"]["new_findings"], 0)
            self.assertEqual(second["totals"]["new_review"], 0)
            self.assertEqual(second["totals"]["all_findings"], first["totals"]["all_findings"])
            self.assertEqual(second["totals"]["all_review"], first["totals"]["all_review"])
            self.assertEqual((data_dir / "findings.jsonl").read_bytes(), finding_lines)
            self.assertEqual((data_dir / "review.jsonl").read_bytes(), review_lines)
            self.assertNotEqual(second["run_id"], first["run_id"])
            self.assertTrue((output_dir / "archive" / f"{second['run_id']}.md").exists())

    def test_missing_collectors_make_run_visibly_incomplete(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            empty_fixtures = root / "empty"
            empty_fixtures.mkdir()
            summary = run_demo(root / "data", root / "output", fixture_dir=empty_fixtures)
            self.assertEqual(summary["status"], "incomplete")
            self.assertEqual(summary["execution_status"], "complete")
            self.assertEqual(summary["coverage_status"], "incomplete")
            self.assertEqual(summary["execution_errors"], [])
            self.assertEqual(summary["totals"]["new_findings"], 0)
            self.assertTrue(any(status["status"] == "error" for status in summary["statuses"]))
            latest = (root / "output" / "latest.md").read_text(encoding="utf-8")
            self.assertIn("Execution: COMPLETE. Coverage: INCOMPLETE", latest)
            self.assertIn("Actions can be green", latest)
            self.assertIn("NOT SCANNED", latest)

    def test_truncated_openalex_fixture_makes_run_incomplete(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            fixtures = root / "fixtures"
            shutil.copytree(FIXTURES, fixtures)
            path = fixtures / "research_foresight.openalex.json"
            payload = read_json(path)
            payload["meta"]["count"] = len(payload["results"]) + 1
            path.write_text(json.dumps(payload), encoding="utf-8")
            summary = run_demo(root / "data", root / "output", fixture_dir=fixtures)
            self.assertEqual(summary["status"], "incomplete")
            status = next(item for item in summary["statuses"] if item["id"] == "openalex:research_foresight")
            self.assertEqual(status["status"], "incomplete")
            self.assertIn("Coverage: INCOMPLETE", (root / "output" / "latest.md").read_text(encoding="utf-8"))

    def test_live_fetch_errors_are_redacted_and_committed_to_status_output(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            secret = "super-secret-key"
            with patch("eu_monitor.pipeline.fetch_bytes", side_effect=SourceFetchError("failed " + secret)), patch(
                "eu_monitor.openalex.fetch_bytes", side_effect=SourceFetchError("failed " + secret)
            ):
                summary = run_pipeline(
                    config_dir=DEMO_CONFIG,
                    data_dir=root / "data",
                    output_dir=root / "output",
                    now=NOW,
                    api_key=secret,
                )
            self.assertEqual(summary["status"], "incomplete")
            combined = (root / "output" / "latest.md").read_text(encoding="utf-8") + (root / "data" / "source-status.jsonl").read_text(encoding="utf-8")
            self.assertNotIn(secret, combined)
            self.assertIn("[REDACTED]", combined)

    def test_unexpected_collector_error_is_an_execution_error(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with patch("eu_monitor.pipeline.fetch_bytes", side_effect=RuntimeError("collector bug")), patch(
                "eu_monitor.openalex.fetch_bytes", side_effect=SourceFetchError("offline failure")
            ):
                summary = run_pipeline(
                    config_dir=DEMO_CONFIG,
                    data_dir=root / "data",
                    output_dir=root / "output",
                    now=NOW,
                )
            self.assertEqual(summary["status"], "incomplete")
            self.assertEqual(summary["execution_status"], "error")
            self.assertEqual(summary["coverage_status"], "incomplete")
            self.assertTrue(any(error["phase"] == "feed" for error in summary["execution_errors"]))
            latest = (root / "output" / "latest.md").read_text(encoding="utf-8")
            self.assertIn("EXECUTION ERROR", latest)
            self.assertIn("Actions job must remain red", latest)

    def test_oversized_source_field_is_review_not_main(self):
        long_summary = "x" * 50_001
        item = FeedItem(
            item_id="item-1",
            title="Moldova disbursed",
            url="https://www.consilium.europa.eu/item-1",
            summary=long_summary,
            published_raw="2026-12-30T09:52:17Z",
            published=NOW,
            fields={"title": "Moldova disbursed", "summary": long_summary},
        )
        outcome, record, _ = _feed_candidate(
            item,
            {"id": "council_press", "publisher": "Council of the European Union"},
            {"id": "money_moldova_demo", "topic": "Money", "required_groups": [["Moldova"], ["disbursed"]]},
            run_id="run",
            retrieved_at="2026-12-30T09:52:17Z",
            mode="offline_fixture",
            now=NOW,
        )
        self.assertEqual(outcome, "review")
        self.assertIn("source_field_exceeds_50000_characters", record["reasons"])
        self.assertEqual(record["evidence"]["source_fields"]["summary"]["characters"], 50_001)

    def test_non_oa_metadata_is_allowed_but_still_labeled_metadata_only(self):
        settings = read_json(DEMO_CONFIG / "settings.json")
        settings["openalex"]["require_oa"] = False
        query = {
            "id": "research_horizon",
            "topic": "Research",
            "required_groups": [["Horizon Europe"]],
            "openalex": {"search": '"Horizon Europe"'},
        }
        work = {
            "id": "https://openalex.org/W124",
            "doi": "https://doi.org/10.1000/example",
            "title": "Horizon Europe in Finland",
            "publication_date": "2026-12-30",
            "type": "article",
            "language": "en",
            "open_access": {"is_oa": False},
            "best_oa_location": None,
            "locations": [{
                "landing_page_url": "https://publisher.example/article",
                "pdf_url": "https://publisher.example/article.pdf",
                "license": None,
                "version": None,
                "is_oa": False,
                "source": {"display_name": "Publisher", "type": "publisher"},
            }],
            "abstract_inverted_index": {"Abstract": [0], "snippet": [1]},
            "has_content": {},
            "content_urls": None,
            "is_retracted": False,
            "is_pulled": False,
            "authorships": [],
        }

        def candidate():
            return _openalex_candidate(
                work,
                query,
                settings=settings,
                promotions=set(),
                start_date="2026-06-30",
                end_date="2026-12-30",
                run_id="run",
                retrieved_at="2026-12-30T09:52:17Z",
                mode="offline_fixture",
                now=NOW,
            )

        outcome, record, _ = candidate()
        self.assertEqual(outcome, "main")
        self.assertEqual(record["evidence"]["source_fields"]["abstract"]["evidence_scope"], "openalex_abstract_metadata")
        markdown = render_stockpile({"run_id": "run", "status": "complete"}, [record])
        self.assertIn("OpenAlex metadata only; no full text was retrieved or read", markdown)
        self.assertIn("Advertised landing page", markdown)
        self.assertIn("OpenAlex OA flag: no", markdown)
        self.assertNotIn("Open-access landing page", markdown)

        settings["openalex"]["require_oa"] = True
        restricted_outcome, restricted_record, _ = candidate()
        self.assertEqual(restricted_outcome, "review")
        self.assertIn("open_access_requirement_not_met", restricted_record["reasons"])

    def test_non_oa_abstract_only_match_stays_in_review(self):
        settings = read_json(DEMO_CONFIG / "settings.json")
        settings["openalex"]["require_oa"] = False
        query = {
            "id": "research_horizon_open_science",
            "topic": "Research",
            "required_groups": [["Horizon Europe"], ["open science"]],
            "openalex": {"search": '"Horizon Europe" AND "open science"'},
        }
        work = {
            "id": "https://openalex.org/W125",
            "doi": None,
            "title": "Horizon Europe in Finland",
            "publication_date": "2026-12-30",
            "type": "article",
            "language": "en",
            "open_access": {"is_oa": False},
            "best_oa_location": None,
            "locations": [],
            "abstract_inverted_index": {
                "Open": [0], "science": [1], "for": [2], "Horizon": [3],
                "Europe": [4], "in": [5], "Finland.": [6],
            },
            "has_content": {},
            "content_urls": None,
            "is_retracted": False,
            "is_pulled": False,
            "authorships": [],
        }
        outcome, record, _ = _openalex_candidate(
            work,
            query,
            settings=settings,
            promotions=set(),
            start_date="2026-06-30",
            end_date="2026-12-30",
            run_id="run",
            retrieved_at="2026-12-30T09:52:17Z",
            mode="offline_fixture",
            now=NOW,
        )
        self.assertEqual(outcome, "review")
        self.assertIn("abstract_only_or_cross_field_match", record["reasons"])
        self.assertNotIn("open_access_requirement_not_met", record["reasons"])
        abstract_quotes = [quote for quote in record["evidence"]["quotes"] if quote["field"] == "abstract"]
        self.assertTrue(abstract_quotes)
        self.assertTrue(all(quote["evidence_scope"] == "openalex_abstract_metadata" for quote in abstract_quotes))

    def test_openalex_date_only_lookback_uses_calendar_dates(self):
        settings = read_json(DEMO_CONFIG / "settings.json")
        settings["lookback_days"] = 2
        query = {
            "id": "research_horizon",
            "topic": "Research",
            "required_groups": [["Horizon Europe"]],
            "openalex": {"search": '"Horizon Europe"'},
        }

        def work(publication_date):
            return {
                "id": "https://openalex.org/W123",
                "doi": None,
                "title": "Horizon Europe in Finland",
                "publication_date": publication_date,
                "type": "report",
                "language": "en",
                "open_access": {"is_oa": True},
                "best_oa_location": None,
                "locations": [],
                "abstract_inverted_index": None,
                "has_content": {},
                "content_urls": None,
                "is_retracted": False,
                "is_pulled": False,
                "authorships": [],
            }

        def candidate(publication_date):
            return _openalex_candidate(
                work(publication_date),
                query,
                settings=settings,
                promotions=set(),
                start_date="2026-12-28",
                end_date="2026-12-30",
                run_id="run",
                retrieved_at="2026-12-30T09:52:17Z",
                mode="offline_fixture",
                now=NOW,
            )

        outcome, record, _ = candidate("2026-12-28")
        self.assertEqual(outcome, "main")
        self.assertEqual(record["item"]["publication_date"], "2026-12-28")
        self.assertIsNone(record["item"]["published_at_utc"])
        self.assertEqual(candidate("2026-12-27")[0], "outside_lookback")
        future = candidate("2026-12-31")
        self.assertEqual(future[0], "review")
        self.assertIn("future_publication_date", future[1]["reasons"])
        invalid = candidate("28/12/2026")
        self.assertEqual(invalid[0], "review")
        self.assertIn("publication_date_unparsed", invalid[1]["reasons"])


if __name__ == "__main__":
    unittest.main()
