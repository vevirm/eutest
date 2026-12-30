import copy
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from eu_monitor.config import load_config, validate_config
from eu_monitor.easy_read import DOCX_NAME, build_easy_read_docx
from eu_monitor.http import decode_bytes
from eu_monitor.politics_brief import BRIEF_NAME, build_politics_brief
from eu_monitor.storage import Storage
from eu_monitor.util import (
    append_jsonl,
    host_allowed,
    is_https,
    parse_datetime,
    read_json,
    read_jsonl,
    redact,
    safe_component,
)


ROOT = Path(__file__).resolve().parents[1]
DEMO_CONFIG = ROOT / "tests" / "fixtures" / "demo_config"


class ConfigTests(unittest.TestCase):
    def setUp(self):
        self.config = load_config(DEMO_CONFIG)

    def test_production_and_demo_configs_are_valid(self):
        production = load_config(ROOT / "config")
        self.assertEqual(len(production["queries"]), 34)
        self.assertEqual(len(self.config["sources"]), 3)
        self.assertEqual(len(production["sources"]), 14)
        self.assertEqual(sum(bool(source.get("enabled")) for source in production["sources"]), 9)
        settings = production["settings"]
        self.assertEqual(settings["lookback_days"], 183)
        self.assertEqual(settings["workflow_timeout_minutes"], 25)
        self.assertEqual(settings["run_budget_minutes"], 20)
        self.assertEqual(settings["openalex"]["per_page"], 100)
        self.assertEqual(settings["openalex"]["max_pages"], 20)
        self.assertEqual(settings["max_openalex_bytes"], 20_000_000)
        self.assertFalse(settings["openalex"]["require_oa"])

    def test_banned_bare_phrase_is_rejected(self):
        config = copy.deepcopy(self.config)
        config["queries"][0]["required_groups"] = [["industry"]]
        with self.assertRaisesRegex(ValueError, "banned bare phrase"):
            validate_config(config)

    def test_duplicate_and_unsafe_ids_are_rejected(self):
        duplicate = copy.deepcopy(self.config)
        duplicate["sources"][1]["id"] = duplicate["sources"][0]["id"]
        with self.assertRaisesRegex(ValueError, "Duplicate source id"):
            validate_config(duplicate)
        unsafe = copy.deepcopy(self.config)
        unsafe["queries"][0]["id"] = "../escape"
        with self.assertRaisesRegex(ValueError, "Invalid query id"):
            validate_config(unsafe)

    def test_openalex_channel_cannot_be_silently_disabled(self):
        config = copy.deepcopy(self.config)
        query = next(item for item in config["queries"] if item["id"] == "research_foresight")
        query["openalex"]["enabled"] = False
        with self.assertRaisesRegex(ValueError, "openalex.enabled is false"):
            validate_config(config)

    def test_promotion_requires_full_openalex_url(self):
        config = copy.deepcopy(self.config)
        config["promotions"]["openalex_ids"] = ["W123"]
        with self.assertRaisesRegex(ValueError, "Invalid promoted OpenAlex id"):
            validate_config(config)
        config["promotions"]["openalex_ids"] = ["https://openalex.org/W123"]
        validate_config(config)

    def test_at_least_one_source_and_query_must_be_enabled(self):
        config = copy.deepcopy(self.config)
        for source in config["sources"]:
            source["enabled"] = False
        with self.assertRaisesRegex(ValueError, "At least one source"):
            validate_config(config)

    def test_recursive_discovery_and_storage_limits_are_validated(self):
        production = load_config(ROOT / "config")
        self.assertEqual(production["settings"]["storage_max_jsonl_bytes"], 40_000_000)
        self.assertEqual(production["settings"]["deep_scan"]["max_discovery_depth"], 2)
        self.assertTrue(production["settings"]["deep_scan"]["discover_from_history"])
        production["settings"]["deep_scan"]["discover_article_links"] = False
        with self.assertRaisesRegex(ValueError, "Recursive or history discovery"):
            validate_config(production)

        invalid_storage = load_config(ROOT / "config")
        invalid_storage["settings"]["storage_max_jsonl_bytes"] = 50_000_000
        with self.assertRaisesRegex(ValueError, "storage_max_jsonl_bytes"):
            validate_config(invalid_storage)


class StorageTests(unittest.TestCase):
    def test_deduplication_and_crash_reconciliation(self):
        with tempfile.TemporaryDirectory() as temporary:
            data_dir = Path(temporary)
            storage = Storage(data_dir)
            first = {"record_id": "a", "ingest": {"run_id": "run-1"}, "value": 1}
            self.assertTrue(storage.append_record("findings", first))
            self.assertFalse(storage.append_record("findings", {"record_id": "a", "value": 2}))
            self.assertEqual(len(storage.all_records("findings")), 1)

            # Simulate a crash after JSONL append but before state.json was saved.
            append_jsonl(storage.paths["findings"], {"record_id": "b", "ingest": {"run_id": "run-1"}})
            recovered = Storage(data_dir)
            self.assertFalse(recovered.append_record("findings", {"record_id": "b"}))
            recovered.save_state()
            state = read_json(recovered.state_path)
            self.assertTrue(state["seen"]["findings"]["b"]["recovered"])
            self.assertEqual(len(read_jsonl(recovered.paths["findings"])), 2)

    def test_feed_item_inventory_deduplicates_and_recovers_after_crash(self):
        with tempfile.TemporaryDirectory() as temporary:
            data_dir = Path(temporary)
            storage = Storage(data_dir)
            first = {"feed_item_version_id": "feed-a", "ingest": {"run_id": "run-1"}}
            self.assertTrue(storage.append_feed_item(first))
            self.assertFalse(storage.append_feed_item({"feed_item_version_id": "feed-a"}))
            append_jsonl(storage.paths["feed_items"], {"feed_item_version_id": "feed-b", "ingest": {"run_id": "run-1"}})
            recovered = Storage(data_dir)
            self.assertFalse(recovered.append_feed_item({"feed_item_version_id": "feed-b"}))
            self.assertEqual(len(recovered.all_feed_items()), 2)
            recovered.save_state()
            state = read_json(recovered.state_path)
            self.assertTrue(state["seen"]["feed_items"]["feed-b"]["recovered"])

    def test_finish_run_compacts_state_but_preserves_full_status_history(self):
        with tempfile.TemporaryDirectory() as temporary:
            data_dir = Path(temporary)
            storage = Storage(data_dir)
            statuses = [
                {"run_id": "run-1", "id": f"page:{index}", "status": "ok", "detail": "x" * 500}
                for index in range(100)
            ]
            for status in statuses:
                storage.append_status(status)
            summary = {"run_id": "run-1", "status": "complete", "statuses": statuses}
            storage.finish_run(summary)
            state = read_json(storage.state_path)
            self.assertNotIn("statuses", state["runs"][0])
            self.assertEqual(state["runs"][0]["status_records"], 100)
            self.assertEqual(len(summary["statuses"]), 100)
            self.assertEqual(len(read_jsonl(storage.paths["status"])), 100)

    def test_record_append_does_not_rewrite_state_and_still_recovers(self):
        with tempfile.TemporaryDirectory() as temporary:
            data_dir = Path(temporary)
            storage = Storage(data_dir)
            record = {"record_id": "checkpointless", "ingest": {"run_id": "run-1"}}
            with patch.object(storage, "save_state", side_effect=AssertionError("unexpected per-record state write")):
                self.assertTrue(storage.append_record("findings", record))
            recovered = Storage(data_dir)
            self.assertFalse(recovered.append_record("findings", record))
            self.assertEqual(len(recovered.all_records("findings")), 1)

    def test_invalid_jsonl_is_not_silently_ignored(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "bad.jsonl"
            path.write_text("{not json}\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Invalid JSONL"):
                read_jsonl(path)

    def test_compressed_rotation_preserves_order_and_deduplication(self):
        with tempfile.TemporaryDirectory() as temporary:
            data_dir = Path(temporary)
            storage = Storage(data_dir, max_jsonl_bytes=256)
            expected = []
            for index in range(30):
                record = {
                    "record_id": f"record-{index:02d}",
                    "ingest": {"run_id": "rotation-run"},
                    "value": "x" * 40,
                }
                expected.append(record["record_id"])
                self.assertTrue(storage.append_record("review", record))
            chunks = sorted((data_dir / "history" / "review").glob("*.jsonl.gz"))
            self.assertGreaterEqual(len(chunks), 2)
            self.assertLessEqual(storage.paths["review"].stat().st_size, 256)
            self.assertEqual([r["record_id"] for r in storage.all_records("review")], expected)

            recovered = Storage(data_dir, max_jsonl_bytes=256)
            self.assertFalse(recovered.append_record("review", {"record_id": "record-00"}))
            for index in range(30, 40):
                record = {
                    "record_id": f"record-{index:02d}",
                    "ingest": {"run_id": "rotation-run-2"},
                    "value": "y" * 40,
                }
                expected.append(record["record_id"])
                self.assertTrue(recovered.append_record("review", record))
            self.assertEqual([r["record_id"] for r in recovered.all_records("review")], expected)
            self.assertEqual(list((data_dir / "history" / "review").glob(".rotating-*.jsonl")), [])

    def test_interrupted_rotation_recovers_without_loss_or_duplicates(self):
        with tempfile.TemporaryDirectory() as temporary:
            data_dir = Path(temporary)
            storage = Storage(data_dir, max_jsonl_bytes=10_000)
            for index in range(2):
                storage.append_record("review", {"record_id": f"r{index}", "ingest": {"run_id": "run"}})
            chunk_dir = data_dir / "history" / "review"
            chunk_dir.mkdir(parents=True)
            staging = chunk_dir / ".rotating-00000001.jsonl"
            os.replace(storage.paths["review"], staging)

            recovered = Storage(data_dir, max_jsonl_bytes=10_000)
            self.assertEqual([r["record_id"] for r in recovered.all_records("review")], ["r0", "r1"])
            self.assertTrue((chunk_dir / "00000001.jsonl.gz").exists())
            self.assertFalse(staging.exists())
            recovered.append_record("review", {"record_id": "r2", "ingest": {"run_id": "run"}})

            second_staging = chunk_dir / ".rotating-00000002.jsonl"
            os.replace(recovered.paths["review"], second_staging)
            recovered._compress_staging("review", 2, second_staging)
            self.assertTrue(second_staging.exists())
            self.assertTrue((chunk_dir / "00000002.jsonl.gz").exists())

            again = Storage(data_dir, max_jsonl_bytes=10_000)
            self.assertEqual([r["record_id"] for r in again.all_records("review")], ["r0", "r1", "r2"])
            self.assertFalse(second_staging.exists())
            self.assertFalse(again.append_record("review", {"record_id": "r0"}))

    def test_rotated_demo_history_rebuilds_complete_docx_and_brief(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data_dir = root / "data"
            output_dir = root / "output"
            shutil.copytree(ROOT / "examples" / "demo-data", data_dir)
            output_dir.mkdir()
            shutil.copy(ROOT / "examples" / "demo-output" / "index.json", output_dir / "index.json")
            storage = Storage(data_dir, max_jsonl_bytes=1024)
            self.assertTrue(list((data_dir / "history" / "findings").glob("*.jsonl.gz")))
            self.assertTrue(list((data_dir / "history" / "review").glob("*.jsonl.gz")))
            records = storage.all_records("findings") + storage.all_records("review")
            self.assertEqual(len(records), 40)

            now = parse_datetime("2026-12-30T10:00:00Z")
            brief = build_politics_brief(data_dir=data_dir, output_dir=output_dir, now=now)
            docx = build_easy_read_docx(data_dir=data_dir, output_dir=output_dir, now=now)
            self.assertEqual(brief["counts"]["record_entries"], 40)
            self.assertEqual(docx["counts"]["main_records"], 9)
            self.assertEqual(docx["counts"]["review_records"], 31)
            text = (output_dir / BRIEF_NAME).read_text(encoding="utf-8")
            for record in records:
                self.assertIn(record["record_id"], text)
            self.assertTrue((output_dir / DOCX_NAME).exists())


class SafetyTests(unittest.TestCase):
    def test_secret_and_url_encoded_secret_are_redacted(self):
        secret = "s3cr3t/+"
        result = redact(f"raw={secret}; encoded=s3cr3t%2F%2B", (secret,))
        self.assertNotIn(secret, result)
        self.assertNotIn("s3cr3t%2F%2B", result)
        self.assertEqual(result.count("[REDACTED]"), 2)

    def test_https_and_exact_host_validation(self):
        self.assertTrue(is_https("https://example.org/path"))
        self.assertFalse(is_https("http://example.org/path"))
        self.assertTrue(host_allowed("https://example.org./path", {"example.org"}))
        self.assertFalse(host_allowed("https://sub.example.org/path", {"example.org"}))
        self.assertFalse(host_allowed("https://example.org@evil.example/path", {"example.org"}))

    def test_safe_component_and_strict_decoding(self):
        self.assertEqual(safe_component("../a b/"), "a-b")
        with self.assertRaises(UnicodeDecodeError):
            decode_bytes(b"\xff", "application/json; charset=utf-8")
        with self.assertRaises(UnicodeError):
            decode_bytes(b"{}", "application/json; charset=no-such-charset")


if __name__ == "__main__":
    unittest.main()
