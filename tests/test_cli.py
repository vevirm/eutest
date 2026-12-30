import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

from eu_monitor.cli import main
from eu_monitor.execution import MonitorConfigurationError, track_execution_error
from eu_monitor.http import SourceFetchError
from eu_monitor.rotation import DeadlineExceeded


def run_summary(**overrides):
    summary = {
        "run_id": "20261230T120000Z",
        "status": "incomplete",
        "execution_status": "complete",
        "coverage_status": "incomplete",
        "execution_errors": [],
        "totals": {"new_findings": 0, "new_review": 0},
    }
    summary.update(overrides)
    return summary


class CliExitTests(unittest.TestCase):
    def invoke(self, *, summary=None, side_effect=None):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch("eu_monitor.cli.run_pipeline", return_value=summary, side_effect=side_effect):
            with redirect_stdout(stdout), redirect_stderr(stderr):
                code = main([])
        return code, stdout.getvalue(), stderr.getvalue()

    def test_incomplete_coverage_returns_success_after_finished_execution(self):
        code, stdout, stderr = self.invoke(summary=run_summary())
        self.assertEqual(code, 0)
        self.assertIn("execution=complete", stdout)
        self.assertIn("coverage=incomplete", stdout)
        self.assertEqual(stderr, "")

    def test_complete_coverage_returns_success(self):
        code, _, _ = self.invoke(
            summary=run_summary(status="complete", coverage_status="complete")
        )
        self.assertEqual(code, 0)

    def test_execution_error_returns_two(self):
        code, _, _ = self.invoke(
            summary=run_summary(
                execution_status="error",
                execution_errors=[{"phase": "feed", "context": "source", "error": "RuntimeError: bug"}],
            )
        )
        self.assertEqual(code, 2)

    def test_unhandled_output_or_storage_failure_returns_two(self):
        code, _, stderr = self.invoke(side_effect=OSError("disk full"))
        self.assertEqual(code, 2)
        self.assertIn("disk full", stderr)

    def test_legacy_incomplete_summary_keeps_old_exit_behavior(self):
        legacy = run_summary()
        del legacy["execution_status"]
        del legacy["coverage_status"]
        code, _, _ = self.invoke(summary=legacy)
        self.assertEqual(code, 2)


class ExecutionErrorTests(unittest.TestCase):
    def test_access_gaps_are_coverage_errors_but_internal_errors_are_tracked(self):
        errors = []
        self.assertFalse(
            track_execution_error(errors, SourceFetchError("HTTP 403"), phase="feed", context="source")
        )
        self.assertFalse(
            track_execution_error(errors, DeadlineExceeded("deadline"), phase="feed", context="source")
        )
        self.assertFalse(
            track_execution_error(errors, SourceFetchError("invalid source charset"), phase="page", context="url")
        )
        self.assertEqual(errors, [])
        storage_encoding_errors = []
        self.assertTrue(
            track_execution_error(
                storage_encoding_errors, UnicodeError("storage encoding"), phase="storage", context="findings"
            )
        )
        self.assertEqual(storage_encoding_errors[0]["error_type"], "UnicodeError")
        configuration_errors = []
        self.assertTrue(
            track_execution_error(
                configuration_errors,
                MonitorConfigurationError("OPENALEX_API_KEY is missing"),
                phase="openalex",
                context="configuration",
            )
        )
        self.assertEqual(configuration_errors[0]["error_type"], "MonitorConfigurationError")
        self.assertTrue(
            track_execution_error(
                errors,
                RuntimeError("failed with secret"),
                phase="storage",
                context="findings",
                secrets=("secret",),
            )
        )
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0]["error_type"], "RuntimeError")
        self.assertNotIn("secret", errors[0]["error"])
        self.assertIn("[REDACTED]", errors[0]["error"])


if __name__ == "__main__":
    unittest.main()
