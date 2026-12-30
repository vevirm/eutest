import copy
import json
import math
import shutil
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from eu_monitor.config import load_config, validate_config
from eu_monitor.http import SourceFetchError
from eu_monitor.pipeline import run_pipeline
from eu_monitor.rotation import (
    DeadlineExceeded,
    RunDeadline,
    cursor_after_attempts,
    rotate_items,
    select_rotation,
)
from eu_monitor.util import read_json


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
DEMO_CONFIG = FIXTURES / "demo_config"
NOW = datetime(2026, 12, 30, 9, 52, 17, tzinfo=timezone.utc)


class ManualClock:
    def __init__(self, value=0.0):
        self.value = float(value)

    def __call__(self):
        return self.value


class StepClock:
    def __init__(self):
        self.calls = 0

    def __call__(self):
        self.calls += 1
        return 0.0 if self.calls == 1 else 61.0


def rotating_config(root: Path, *, budget: int = 20) -> Path:
    config_dir = root / "config"
    shutil.copytree(DEMO_CONFIG, config_dir)
    path = config_dir / "settings.json"
    settings = read_json(path)
    settings["rotation"]["enabled"] = True
    settings["run_budget_minutes"] = budget
    path.write_text(json.dumps(settings), encoding="utf-8")
    return config_dir


def run_fixture(config_dir: Path, root: Path, *, clock=None):
    return run_pipeline(
        config_dir=config_dir,
        fixture_dir=FIXTURES,
        data_dir=root / "data",
        output_dir=root / "output",
        now=NOW,
        clock=clock if clock is not None else lambda: 1.0,
    )


class RotationTests(unittest.TestCase):
    def test_circular_wraparound_and_no_default_cap(self):
        items = [{"id": "a"}, {"id": "b"}, {"id": "c"}]
        self.assertEqual([item["id"] for item in rotate_items(items, "b")], ["b", "c", "a"])
        self.assertEqual(len(select_rotation(items, "b")), 3)
        self.assertEqual([item["id"] for item in select_rotation(items, "b", limit=2)], ["b", "c"])
        with self.assertRaises(ValueError):
            select_rotation(items, "b", limit=0)

    def test_changed_config_and_attempt_cursors_are_id_based(self):
        items = [{"id": "a"}, {"id": "new"}, {"id": "b"}, {"id": "c"}]
        self.assertEqual([item["id"] for item in rotate_items(items, "b")], ["b", "c", "a", "new"])
        self.assertEqual([item["id"] for item in rotate_items(items, "removed")], ["a", "new", "b", "c"])
        ordered = rotate_items(items, "a")
        self.assertEqual(cursor_after_attempts(ordered, {"a", "new"}), "b")
        self.assertEqual(cursor_after_attempts(ordered, {"a", "new", "b", "c"}), "new")
        self.assertEqual(cursor_after_attempts(ordered, set()), "new")

    def test_monotonic_deadline_and_network_timeout_cap(self):
        clock = ManualClock(10)
        deadline = RunDeadline(1, clock=clock)
        self.assertEqual(deadline.remaining_seconds(), 60)
        clock.value = 30
        self.assertEqual(deadline.remaining_seconds(), 40)
        self.assertEqual(deadline.timeout_seconds(45), 40)
        clock.value = 71
        self.assertTrue(deadline.expired())
        with self.assertRaises(DeadlineExceeded):
            deadline.check()
        disabled = RunDeadline(0, clock=clock)
        self.assertTrue(math.isinf(disabled.remaining_seconds()))
        self.assertEqual(disabled.timeout_seconds(45), 45)

    def test_invalid_rotation_budget_is_rejected(self):
        config = load_config(DEMO_CONFIG)
        config["settings"]["rotation"]["enabled"] = True
        config["settings"]["run_budget_minutes"] = 0
        with self.assertRaisesRegex(ValueError, "positive run_budget_minutes"):
            validate_config(config)
        config["settings"]["run_budget_minutes"] = 24
        with self.assertRaisesRegex(ValueError, "reserve at least 5 minutes"):
            validate_config(config)
        config["settings"]["rotation"]["enabled"] = "yes"
        with self.assertRaisesRegex(ValueError, "rotation.enabled must be a boolean"):
            validate_config(config)

    def test_workflow_timeout_schedule_and_visible_copies(self):
        hidden = (ROOT / ".github" / "workflows" / "monitor.yml").read_bytes()
        visible = (ROOT / "github-workflows" / "monitor.yml").read_bytes()
        self.assertEqual(hidden, visible)
        self.assertEqual(
            (ROOT / ".github" / "workflows" / "test.yml").read_bytes(),
            (ROOT / "github-workflows" / "test.yml").read_bytes(),
        )
        text = hidden.decode("utf-8")
        self.assertIn("timeout-minutes: 25", text)
        for cron in ('20 0 * * *', '20 6 * * *', '20 12 * * *', '20 18 * * *'):
            self.assertIn(f'cron: "{cron}"', text)
        self.assertEqual(text.count("- cron:"), 4)
        self.assertIn("JSONL rotation recovery is incomplete", text)
        self.assertIn("find data -type f -size +45M", text)


class RotatingPipelineTests(unittest.TestCase):
    def test_full_rotation_persists_across_restarts_and_deduplicates(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config = rotating_config(root)
            first = run_fixture(config, root)
            self.assertEqual(first["status"], "complete")
            self.assertEqual(first["totals"]["new_findings"], 9)
            self.assertEqual(first["totals"]["new_review"], 31)
            self.assertEqual(len(first["rotation"]["attempted_sources"]), 3)
            self.assertEqual(len(first["rotation"]["attempted_topics"]), 5)
            self.assertEqual(first["rotation"]["deferred_sources"], [])
            second = run_fixture(config, root)
            self.assertEqual(second["status"], "complete")
            self.assertEqual(second["totals"]["new_findings"], 0)
            self.assertEqual(second["totals"]["new_review"], 0)
            self.assertEqual(second["rotation"]["source_order"][0], first["rotation"]["source_order"][1])
            self.assertEqual(second["rotation"]["topic_order"][0], first["rotation"]["topic_order"][1])
            self.assertNotEqual(second["run_id"], first["run_id"])
            state = read_json(root / "data" / "state.json")
            self.assertEqual(state["rotation"]["last_run_id"], second["run_id"])
            self.assertIn("Rotation and time budget", (root / "output" / "latest.md").read_text(encoding="utf-8"))

    def test_deadline_before_collection_saves_output_and_provisional_cursors(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config = rotating_config(root, budget=1)
            summary = run_fixture(config, root, clock=StepClock())
            self.assertEqual(summary["status"], "incomplete")
            self.assertTrue(summary["rotation"]["budget_exhausted"])
            self.assertEqual(summary["totals"]["new_findings"], 0)
            self.assertEqual(summary["rotation"]["attempted_sources"], [])
            self.assertEqual(len(summary["rotation"]["deferred_sources"]), 3)
            deferred = [item for item in summary["statuses"] if item["status"] == "deferred"]
            self.assertTrue(deferred)
            self.assertTrue(all(item["detail"].startswith("NOT SCANNED") for item in deferred))
            latest = (root / "output" / "latest.md").read_text(encoding="utf-8")
            self.assertIn("Execution: COMPLETE. Coverage: INCOMPLETE", latest)
            self.assertIn("NOT SCANNED", latest)
            self.assertEqual(summary["execution_status"], "complete")
            self.assertEqual(summary["coverage_status"], "incomplete")
            self.assertTrue((root / "output" / "index.json").exists())
            self.assertTrue((root / "output" / "archive" / f"{summary['run_id']}.md").exists())
            state = read_json(root / "data" / "state.json")
            self.assertEqual(state["rotation"]["last_run_id"], summary["run_id"])
            self.assertIsNotNone(state["rotation"]["source_cursor"])
            self.assertIsNotNone(state["rotation"]["topic_cursor"])

    def test_deadline_during_feed_saves_partial_then_restarts(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config = rotating_config(root, budget=1)
            clock = ManualClock()
            import eu_monitor.rotating as rotating
            original = rotating._feed_candidate

            def slow_candidate(*args, **kwargs):
                result = original(*args, **kwargs)
                clock.value = 61
                return result

            with patch("eu_monitor.rotating._feed_candidate", side_effect=slow_candidate):
                first = run_fixture(config, root, clock=clock)
            self.assertEqual(first["status"], "incomplete")
            self.assertTrue(first["rotation"]["budget_exhausted"])
            self.assertGreater(first["totals"]["new_findings"] + first["totals"]["new_review"], 0)
            self.assertTrue(any(item["status"] == "incomplete" and "PARTIAL" in item["detail"] for item in first["statuses"]))
            self.assertTrue(any(item["status"] == "deferred" and item["detail"].startswith("NOT SCANNED") for item in first["statuses"]))
            self.assertTrue((root / "output" / "latest.md").exists())
            self.assertEqual(read_json(root / "data" / "state.json")["rotation"]["last_run_id"], first["run_id"])

            second = run_fixture(config, root)
            self.assertEqual(second["status"], "complete")
            self.assertEqual(second["rotation"]["deferred_sources"], [])
            third = run_fixture(config, root)
            self.assertEqual(third["totals"]["new_findings"], 0)
            self.assertEqual(third["totals"]["new_review"], 0)

    def test_deadline_during_openalex_marks_partial_and_deferred(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config = rotating_config(root, budget=1)
            clock = ManualClock()
            import eu_monitor.rotating as rotating
            original = rotating._openalex_candidate

            def slow_candidate(*args, **kwargs):
                result = original(*args, **kwargs)
                clock.value = 61
                return result

            with patch("eu_monitor.rotating._openalex_candidate", side_effect=slow_candidate):
                summary = run_fixture(config, root, clock=clock)
            self.assertEqual(summary["status"], "incomplete")
            self.assertTrue(summary["rotation"]["budget_exhausted"])
            self.assertTrue(any(item["id"].startswith("openalex:") and item["status"] == "incomplete" for item in summary["statuses"]))
            self.assertTrue(summary["rotation"]["deferred_openalex_queries"])
            self.assertIn("NOT SCANNED", (root / "output" / "latest.md").read_text(encoding="utf-8"))

    def test_failures_advance_cursors_and_do_not_pin_first_batch(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config = rotating_config(root)
            with patch("eu_monitor.rotating.fetch_bytes", side_effect=SourceFetchError("offline failure")), patch(
                "eu_monitor.openalex.fetch_bytes", side_effect=SourceFetchError("offline failure")
            ):
                summary = run_pipeline(
                    config_dir=config,
                    data_dir=root / "data",
                    output_dir=root / "output",
                    now=NOW,
                    clock=lambda: 1.0,
                )
            self.assertEqual(summary["status"], "incomplete")
            self.assertEqual(summary["execution_status"], "complete")
            self.assertEqual(summary["coverage_status"], "incomplete")
            self.assertEqual(summary["execution_errors"], [])
            self.assertEqual(len(summary["rotation"]["attempted_sources"]), 3)
            self.assertNotEqual(summary["rotation"]["next_source_cursor"], summary["rotation"]["source_order"][0])
            self.assertNotEqual(summary["rotation"]["next_topic_cursor"], summary["rotation"]["topic_order"][0])
            self.assertEqual(read_json(root / "data" / "state.json")["rotation"]["last_run_id"], summary["run_id"])
            self.assertTrue((root / "output" / "latest.md").exists())


if __name__ == "__main__":
    unittest.main()
