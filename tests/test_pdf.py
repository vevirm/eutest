import builtins
import importlib.util
import sys
import tempfile
import types
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from eu_monitor.deep_scan import run_deep_scan
from eu_monitor.execution import MonitorConfigurationError
from eu_monitor.feeds import FeedItem, ParseResult
from eu_monitor.http import FetchResult, SourceFetchError, fetch_bytes
from eu_monitor.pdf import (
    PDF_EVIDENCE_SCOPE,
    PDF_EXTRACTION_SCOPE,
    PDF_NORMALIZATION_VERSION,
    PDF_PARSER_PIN,
    _open_pdf,
    extract_pdf_text,
)
from eu_monitor.rotation import DeadlineExceeded, RunDeadline
from eu_monitor.storage import Storage
from eu_monitor.util import isoformat, sha256_bytes


class FakeContents:
    def __init__(self, data=b"stream"):
        self.data = data
        self.calls = 0

    def get_data(self):
        self.calls += 1
        return self.data


class FakePage:
    def __init__(self, text="Readable text", stream=b"stream"):
        self.text = text
        self.contents = FakeContents(stream)
        self.extract_calls = 0

    def get_contents(self):
        return self.contents

    def extract_text(self):
        self.extract_calls += 1
        if isinstance(self.text, Exception):
            raise self.text
        return self.text


class FakeReader:
    def __init__(self, pages, *, encrypted=False):
        self.pages = pages
        self.is_encrypted = encrypted


def make_pdf(text):
    """Build a small, valid one-page PDF without a third-party dependency."""

    def literal(value):
        raw = value.encode("latin-1", "replace")
        return raw.replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")

    stream = b"BT /F1 12 Tf 72 720 Td (" + literal(text) + b") Tj ET"
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
        b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length " + str(len(stream)).encode("ascii") + b" >>\nstream\n" + stream + b"\nendstream",
    ]
    result = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = []
    for number, value in enumerate(objects, start=1):
        offsets.append(len(result))
        result.extend(f"{number} 0 obj\n".encode("ascii"))
        result.extend(value)
        result.extend(b"\nendobj\n")
    xref = len(result)
    result.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    result.extend(b"0000000000 65535 f \n")
    for offset in offsets:
        result.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    result.extend(
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
        f"startxref\n{xref}\n%%EOF\n".encode("ascii")
    )
    return bytes(result)


class FakeResponse:
    def __init__(self, content, content_type):
        self.content = content
        self.headers = {"Content-Type": content_type}
        self.status = 200
        self.requested = None

    def geturl(self):
        return "https://www.ecb.europa.eu/report.pdf"

    def read(self, maximum):
        self.requested = maximum
        return self.content[:maximum]

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class FakeOpener:
    def __init__(self, response):
        self.response = response
        self.request = None

    def open(self, request, timeout):
        self.request = request
        return self.response


class PdfExtractionTests(unittest.TestCase):
    def test_extracts_and_normalizes_pages_with_metadata(self):
        pages = [
            FakePage("  The Rule of Law Report\n was discussed.  ", b"abc"),
            FakePage("Ministers   agreed.", b"defg"),
        ]
        with patch("eu_monitor.pdf._open_pdf", return_value=(FakeReader(pages), "7.4.2")):
            result = extract_pdf_text(
                b"%PDF-1.4 synthetic",
                max_pages=2,
                max_content_stream_bytes=100,
                max_text_characters=1000,
            )
        self.assertEqual(result.text, "The Rule of Law Report was discussed. Ministers agreed.")
        self.assertEqual(result.page_count, 2)
        self.assertEqual(result.extracted_pages, 2)
        self.assertEqual(result.content_stream_bytes, 7)
        self.assertEqual(result.parser_version, "7.4.2")
        self.assertEqual(result.normalization, PDF_NORMALIZATION_VERSION)
        self.assertEqual(result.evidence_scope, PDF_EVIDENCE_SCOPE)
        self.assertEqual(result.extraction_scope, PDF_EXTRACTION_SCOPE)

    def test_invalid_header_is_source_gap_before_parser(self):
        with patch("eu_monitor.pdf._open_pdf") as opener:
            with self.assertRaisesRegex(SourceFetchError, "Invalid PDF header"):
                extract_pdf_text(b"not a pdf")
        opener.assert_not_called()

    def test_encrypted_pdf_is_not_scanned_without_password_bypass(self):
        page = FakePage()
        reader = FakeReader([page], encrypted=True)
        with patch("eu_monitor.pdf._open_pdf", return_value=(reader, "7.4.2")):
            with self.assertRaisesRegex(SourceFetchError, "Encrypted PDF"):
                extract_pdf_text(b"%PDF-1.4 synthetic")
        self.assertEqual(page.extract_calls, 0)

    def test_page_limit_is_explicit_source_gap(self):
        pages = [FakePage(), FakePage()]
        with patch("eu_monitor.pdf._open_pdf", return_value=(FakeReader(pages), "7.4.2")):
            with self.assertRaisesRegex(SourceFetchError, "configured limit is 1"):
                extract_pdf_text(b"%PDF-1.4 synthetic", max_pages=1)
        self.assertTrue(all(page.extract_calls == 0 for page in pages))

    def test_content_stream_and_text_limits_are_explicit_source_gaps(self):
        page = FakePage(stream=b"12345")
        with patch("eu_monitor.pdf._open_pdf", return_value=(FakeReader([page]), "7.4.2")):
            with self.assertRaisesRegex(SourceFetchError, "content streams exceed"):
                extract_pdf_text(
                    b"%PDF-1.4 synthetic",
                    max_content_stream_bytes=4,
                )
        self.assertEqual(page.extract_calls, 0)

        with patch(
            "eu_monitor.pdf._open_pdf",
            return_value=(FakeReader([FakePage("abcdefgh")]), "7.4.2"),
        ):
            with self.assertRaisesRegex(SourceFetchError, "raw extracted text exceeded"):
                extract_pdf_text(b"%PDF-1.4 synthetic", max_text_characters=3)

        with patch(
            "eu_monitor.pdf._open_pdf",
            return_value=(FakeReader([FakePage("abcde fgh")]), "7.4.2"),
        ):
            with self.assertRaisesRegex(SourceFetchError, "normalized characters; limit is 5"):
                extract_pdf_text(b"%PDF-1.4 synthetic", max_text_characters=5)

    def test_empty_text_is_explicit_scanned_pdf_gap(self):
        with patch("eu_monitor.pdf._open_pdf", return_value=(FakeReader([FakePage("  \n")]), "7.4.2")):
            with self.assertRaisesRegex(SourceFetchError, "scanned/image-only"):
                extract_pdf_text(b"%PDF-1.4 synthetic")

    def test_parser_failure_is_source_gap_but_memory_error_remains_execution_error(self):
        with patch(
            "eu_monitor.pdf._open_pdf",
            return_value=(FakeReader([FakePage(ValueError("bad xref"))]), "7.4.2"),
        ):
            with self.assertRaisesRegex(SourceFetchError, "PDF parsing failed with ValueError"):
                extract_pdf_text(b"%PDF-1.4 synthetic")
        with patch(
            "eu_monitor.pdf._open_pdf",
            return_value=(FakeReader([FakePage(MemoryError("parser memory"))]), "7.4.2"),
        ):
            with self.assertRaises(MemoryError):
                extract_pdf_text(b"%PDF-1.4 synthetic")

    def test_deadline_is_not_reclassified_as_source_gap(self):
        def expired():
            raise DeadlineExceeded("budget expired")

        with patch("eu_monitor.pdf._open_pdf", return_value=(FakeReader([FakePage()]), "7.4.2")):
            with self.assertRaises(DeadlineExceeded):
                extract_pdf_text(b"%PDF-1.4 synthetic", check_deadline=expired)

    def test_missing_parser_is_configuration_error(self):
        real_import = builtins.__import__

        def blocked_import(name, *args, **kwargs):
            if name == "pypdf" or name.startswith("pypdf."):
                raise ModuleNotFoundError("No module named 'pypdf'")
            return real_import(name, *args, **kwargs)

        with patch("builtins.__import__", side_effect=blocked_import):
            with self.assertRaisesRegex(MonitorConfigurationError, "requirements.txt"):
                _open_pdf(b"%PDF-1.4 synthetic")

    def test_untested_parser_version_is_configuration_error(self):
        fake_pypdf = types.ModuleType("pypdf")
        fake_pypdf.__version__ = "0.0.0"
        fake_pypdf.PdfReader = lambda *args, **kwargs: self.fail("untested parser must not be opened")
        with patch.dict(sys.modules, {"pypdf": fake_pypdf}):
            with self.assertRaisesRegex(MonitorConfigurationError, "requires pypdf==7.4.2"):
                _open_pdf(b"%PDF-1.4 synthetic")

    @unittest.skipUnless(importlib.util.find_spec("pypdf"), "pypdf is not installed locally")
    def test_actual_pypdf_extracts_generated_pdf(self):
        result = extract_pdf_text(
            make_pdf("The Rule of Law Report was discussed by ministers."),
            max_pages=2,
            max_content_stream_bytes=10000,
            max_text_characters=10000,
        )
        self.assertIn("The Rule of Law Report was discussed by ministers.", result.text)
        self.assertEqual(result.page_count, 1)
        self.assertEqual(result.extracted_pages, 1)
        self.assertEqual(result.parser_version, PDF_PARSER_PIN)
        self.assertGreater(result.content_stream_bytes, 0)

    @unittest.skipUnless(importlib.util.find_spec("pypdf"), "pypdf is not installed locally")
    def test_actual_pypdf_rejects_generated_pdf_without_text(self):
        with self.assertRaisesRegex(SourceFetchError, "no extractable text"):
            extract_pdf_text(make_pdf(""), max_content_stream_bytes=10000)


class PdfPipelineIntegrationTests(unittest.TestCase):
    NOW = datetime(2026, 12, 30, 9, 52, 17, tzinfo=timezone.utc)
    URL = "https://www.ecb.europa.eu//press/key/date/2026/html/ecb.sp261221~52c73f342b.en.pdf"
    SOURCE = {
        "id": "ecb_press",
        "publisher": "European Central Bank",
        "trust_tier": "primary_official",
        "kind": "rss",
        "url": "https://www.ecb.europa.eu/rss/press.xml",
        "enabled": True,
        "allowed_feed_hosts": ["www.ecb.europa.eu"],
        "allowed_item_hosts": ["www.ecb.europa.eu"],
    }
    QUERY = {
        "id": "democracy_rule_of_law",
        "topic": "Democracy and rule of law",
        "enabled": True,
        "channels": ["feed"],
        "required_groups": [["Rule of Law Report"]],
    }

    @unittest.skipUnless(importlib.util.find_spec("pypdf"), "pypdf is not installed locally")
    def test_actual_pdf_scanner_evidence_and_second_run_deduplication(self):
        binary = make_pdf(
            "The Rule of Law Report was discussed by ministers. "
            "Additional PDF context provides enough readable text for the integration fixture."
        )
        item = FeedItem(
            item_id="actual-pdf-integration",
            title="ECB speech",
            url=self.URL,
            summary="Routine procedural update.",
            published_raw=isoformat(self.NOW),
            published=self.NOW,
            fields={"title": "ECB speech", "summary": "Routine procedural update."},
        )
        config = {
            "settings": {
                "http_timeout_seconds": 45,
                "user_agent": "EuSourceMonitor/test",
                "deep_scan": {
                    "enabled": True,
                    "max_pages_per_run": 20,
                    "max_page_bytes": 3_000_000,
                    "pdf_enabled": True,
                    "max_pdf_bytes": 100_000,
                    "max_pdf_pages": 5,
                    "max_pdf_content_stream_bytes": 10_000,
                    "min_text_characters": 80,
                    "max_text_characters": 10_000,
                    "max_quotes_per_query": 3,
                    "include_history": False,
                    "history_max_urls": 100,
                    "min_seconds_between_host_fetches": 0.0,
                },
            },
            "sources": [self.SOURCE],
            "queries": [self.QUERY],
        }
        cache = {
            "ecb_press": {
                "parsed": ParseResult(items=[item], rejections=[], feed_title="Offline ECB fixture")
            }
        }

        with tempfile.TemporaryDirectory() as temporary:
            storage = Storage(Path(temporary) / "data")

            def run(run_id):
                statuses = []

                def emit(identifier, state, detail, **extra):
                    statuses.append({"id": identifier, "status": state, "detail": detail, **extra})

                with patch(
                    "eu_monitor.deep_scan.fetch_bytes",
                    return_value=FetchResult(
                        content=binary,
                        final_url=self.URL,
                        status=200,
                        content_type="application/pdf",
                    ),
                ):
                    summary = run_deep_scan(
                        config=config,
                        storage=storage,
                        feed_cache=cache,
                        source_order=config["sources"],
                        deadline=RunDeadline(20, clock=lambda: 1.0),
                        run_id=run_id,
                        retrieved_at=isoformat(self.NOW),
                        mode="live",
                        fixture_dir=None,
                        start=self.NOW - timedelta(days=1),
                        emit_status=emit,
                        store_review=lambda record: storage.append_record("review", record),
                    )
                return summary, statuses

            first, first_statuses = run("actual-pdf-first")
            self.assertEqual(first["status"], "complete", first_statuses)
            self.assertEqual(first["pdf_documents_read"], 1)
            self.assertEqual(first["pdf_pages_read"], 1)
            self.assertEqual(first["pdf_documents_failed"], 0)
            self.assertEqual(first["new_review_records"], 1)
            self.assertEqual(first["execution_errors"], [])
            records = storage.all_records("review")
            self.assertEqual(len(records), 1)
            record = records[0]
            page = record["evidence"]["page"]
            self.assertEqual(page["evidence_scope"], PDF_EVIDENCE_SCOPE)
            self.assertEqual(page["pdf_parser_version"], PDF_PARSER_PIN)
            self.assertEqual(page["pdf_page_count"], 1)
            self.assertEqual(page["binary_sha256"], sha256_bytes(binary))
            self.assertTrue(any(
                "The Rule of Law Report was discussed by ministers." in quote.get("quote", "")
                for quote in record["evidence"]["quotes"]
            ))
            self.assertTrue(any(
                "Official PDF scanned" in status["detail"] and PDF_PARSER_PIN in status["detail"]
                for status in first_statuses
            ))

            second, second_statuses = run("actual-pdf-second")
            self.assertEqual(second["status"], "complete", second_statuses)
            self.assertEqual(second["body_only_candidates"], 1)
            self.assertEqual(second["new_review_records"], 0)
            self.assertEqual(len(storage.all_records("review")), 1)


class PdfHttpTests(unittest.TestCase):
    def fetch(self, content, content_type, *, max_bytes, pdf_max_bytes):
        response = FakeResponse(content, content_type)
        opener = FakeOpener(response)
        with patch("eu_monitor.http.build_opener", return_value=opener):
            result = fetch_bytes(
                "https://www.ecb.europa.eu/report.pdf",
                allowed_hosts={"www.ecb.europa.eu"},
                timeout_seconds=5,
                max_bytes=max_bytes,
                pdf_max_bytes=pdf_max_bytes,
                user_agent="EuSourceMonitor/test",
            )
        return result, response, opener

    def test_pdf_uses_its_own_byte_limit(self):
        result, response, _ = self.fetch(
            b"12345", "application/pdf", max_bytes=3, pdf_max_bytes=5
        )
        self.assertEqual(result.content, b"12345")
        self.assertEqual(response.requested, 6)

    def test_pdf_over_limit_and_html_limit_remain_explicit(self):
        with self.assertRaisesRegex(SourceFetchError, "exceeded 5 bytes for application/pdf"):
            self.fetch(b"123456", "application/pdf", max_bytes=3, pdf_max_bytes=5)
        with self.assertRaisesRegex(SourceFetchError, "exceeded 3 bytes for text/html"):
            self.fetch(b"1234", "text/html", max_bytes=3, pdf_max_bytes=50)


if __name__ == "__main__":
    unittest.main()
