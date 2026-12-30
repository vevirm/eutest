import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from eu_monitor.http import FetchResult
from scripts import cellar_access, openalex_access


ROOT = Path(__file__).resolve().parents[1]


class ScriptTests(unittest.TestCase):
    def test_cellar_dry_run_builds_urls_without_live_opt_in(self):
        output = io.StringIO()
        with redirect_stdout(output):
            result = cellar_access.main(["--dry-run", "resource", "cellar", "abc-123"])
        self.assertEqual(result, 0)
        self.assertEqual(output.getvalue().strip(), "https://publications.europa.eu/resource/cellar/abc-123?language=eng")

    def test_cellar_live_requires_explicit_opt_in(self):
        errors = io.StringIO()
        with redirect_stderr(errors):
            result = cellar_access.main(["resource", "cellar", "abc-123"])
        self.assertEqual(result, 2)
        self.assertIn("disabled", errors.getvalue())

    def test_openalex_metadata_is_labeled_as_metadata_only(self):
        work = {
            "id": "https://openalex.org/W123",
            "doi": None,
            "title": "Horizon Europe in Finland",
            "publication_date": "2026-12-30",
            "type": "report",
            "language": "en",
            "open_access": {"is_oa": True},
            "best_oa_location": None,
            "locations": [],
            "abstract_inverted_index": {"Abstract": [0], "text": [1]},
            "has_content": {},
            "content_urls": None,
            "is_retracted": False,
            "is_pulled": False,
            "authorships": [],
        }
        output = io.StringIO()
        with patch.object(openalex_access.OpenAlexClient, "fetch_work", return_value=work), redirect_stdout(output):
            result = openalex_access.main(["metadata", "W123"])
        self.assertEqual(result, 0)
        payload = json.loads(output.getvalue())
        self.assertEqual(payload["access_status"], "metadata only; no full-text download was attempted")
        self.assertIn("not_publisher_full_text", payload["abstract_evidence_scope"])
        self.assertEqual(payload["abstract"], "Abstract text")

    def test_cellar_pdf_response_and_sidecar(self):
        content = b"%PDF-1.7\ntest"
        url = "https://publications.europa.eu/resource/cellar/abc-123?language=eng"
        response = FetchResult(content, url, 200, "application/pdf")
        with tempfile.TemporaryDirectory() as temporary:
            output_dir = Path(temporary)
            with patch.object(cellar_access.CellarClient, "fetch_resource_result", return_value=response), redirect_stdout(io.StringIO()):
                result = cellar_access.main(["--enable-live", "--output-dir", str(output_dir), "resource", "cellar", "abc-123"])
            self.assertEqual(result, 0)
            sidecars = list(output_dir.glob("*.sidecar.json"))
            self.assertEqual(len(sidecars), 1)
            sidecar = json.loads(sidecars[0].read_text(encoding="utf-8"))
            self.assertTrue(sidecar["content_matches_request"])
            self.assertEqual((output_dir / sidecar["file"]).read_bytes(), content)
            self.assertTrue(sidecar["file"].endswith(".pdf"))

    def test_cellar_mismatched_resource_is_not_labeled_pdf(self):
        url = "https://publications.europa.eu/resource/cellar/abc-123?language=eng"
        response = FetchResult(b"<html>blocked</html>", url, 200, "text/html")
        with tempfile.TemporaryDirectory() as temporary:
            output_dir = Path(temporary)
            with patch.object(cellar_access.CellarClient, "fetch_resource_result", return_value=response), redirect_stdout(io.StringIO()):
                result = cellar_access.main(["--enable-live", "--output-dir", str(output_dir), "resource", "cellar", "abc-123"])
            self.assertEqual(result, 2)
            sidecar = json.loads(next(output_dir.glob("*.sidecar.json")).read_text(encoding="utf-8"))
            self.assertFalse(sidecar["content_matches_request"])
            self.assertTrue(sidecar["file"].endswith(".bin"))

    def test_cellar_notification_raw_feed_and_parse_status(self):
        content = b"""<feed xmlns='http://www.w3.org/2005/Atom'><title>Notifications</title><moreEntries>false</moreEntries>
        <entry><id>tag:1</id><title>Item</title><link href='https://publications.europa.eu/resource/cellar/abc'/>
        <updated>2026-12-30T00:00:00Z</updated></entry></feed>"""
        url = "https://publications.europa.eu/webapi/notification/ingestion?startDate=2026-12-30"
        response = FetchResult(content, url, 200, "application/atom+xml")
        with tempfile.TemporaryDirectory() as temporary:
            output_dir = Path(temporary)
            with patch.object(cellar_access.CellarClient, "fetch_notification_result", return_value=response), redirect_stdout(io.StringIO()):
                result = cellar_access.main(["--enable-live", "--output-dir", str(output_dir), "notifications", "2026-12-30"])
            self.assertEqual(result, 0)
            sidecar = json.loads(next(output_dir.glob("*.sidecar.json")).read_text(encoding="utf-8"))
            self.assertTrue(sidecar["feed_valid"])
            self.assertTrue(sidecar["pagination_complete"])
            self.assertEqual(sidecar["item_count"], 1)
            self.assertEqual((output_dir / sidecar["file"]).read_bytes(), content)

    def test_cellar_sparql_json_sidecar_counts_only_explicit_bindings(self):
        payload = {"head": {"vars": ["s"]}, "results": {"bindings": [{"s": {"value": "x"}}]}}
        content = json.dumps(payload).encode()
        url = "https://publications.europa.eu/webapi/rdf/sparql?query=..."
        response = FetchResult(content, url, 200, "application/sparql-results+json")
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            query = root / "query.rq"
            query.write_text("SELECT * WHERE { ?s ?p ?o } LIMIT 10", encoding="utf-8")
            output_dir = root / "out"
            with patch.object(cellar_access.CellarClient, "fetch_sparql", return_value=response), redirect_stdout(io.StringIO()):
                result = cellar_access.main(["--enable-live", "--output-dir", str(output_dir), "sparql", str(query), "--max-rows", "10"])
            self.assertEqual(result, 0)
            sidecar = json.loads(next(output_dir.glob("*.sidecar.json")).read_text(encoding="utf-8"))
            self.assertTrue(sidecar["json_syntax_valid"])
            self.assertEqual(sidecar["row_count_if_select_bindings"], 1)
            self.assertEqual((output_dir / sidecar["file"]).read_bytes(), content)


if __name__ == "__main__":
    unittest.main()
