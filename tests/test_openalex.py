import hashlib
import json
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from eu_monitor.execution import MonitorConfigurationError
from eu_monitor.http import FetchResult, SourceFetchError
from eu_monitor.openalex import (
    OpenAlexClient,
    build_query_url,
    build_work_url,
    is_openalex_content_url,
    reconstruct_abstract,
    validate_search,
)
from eu_monitor.util import read_json


ROOT = Path(__file__).resolve().parents[1]
SETTINGS = read_json(ROOT / "config" / "settings.json")


class AbstractTests(unittest.TestCase):
    def test_reconstructs_inverted_index(self):
        result = reconstruct_abstract({"Hello": [0], "world": [1], "again": [2]})
        self.assertEqual(result, {"text": "Hello world again", "errors": []})

    def test_gaps_conflicts_and_invalid_positions_remain_errors(self):
        gap = reconstruct_abstract({"a": [0], "c": [2]})
        self.assertIn("abstract_position_gaps", gap["errors"])
        conflict = reconstruct_abstract({"a": [0], "b": [0]})
        self.assertIn("conflicting_abstract_position", conflict["errors"])
        invalid = reconstruct_abstract({"a": [-1], "b": [True]})
        self.assertIn("invalid_abstract_position", invalid["errors"])
        self.assertIn("abstract_empty", invalid["errors"])
        malformed = reconstruct_abstract({"a": 1})
        self.assertIn("abstract_positions_invalid", malformed["errors"])

    def test_huge_position_does_not_allocate_huge_range(self):
        result = reconstruct_abstract({"a": [0], "b": [10**12]})
        self.assertEqual(result["text"], "a b")
        self.assertIn("abstract_position_gaps", result["errors"])


class QueryAndAccessTests(unittest.TestCase):
    def test_query_url_has_date_bounds_select_and_no_key(self):
        query = {"openalex": {"search": '"Horizon Europe" OR "ERA Act"'}}
        url = build_query_url(query, SETTINGS, "2026-06-30", "2026-12-30", 2)
        parts = urlsplit(url)
        params = parse_qs(parts.query)
        self.assertEqual(parts.hostname, "api.openalex.org")
        self.assertEqual(params["page"], ["2"])
        self.assertIn("from_publication_date:2026-06-30", params["filter"][0])
        self.assertIn("to_publication_date:2026-12-30", params["filter"][0])
        self.assertNotIn("is_oa:true", params["filter"][0])
        self.assertIn("abstract_inverted_index", params["select"][0])
        self.assertNotIn("api_key", params)
        self.assertNotIn("OPENALEX_API_KEY", url)

    def test_oa_filter_is_added_only_when_required(self):
        query = {"openalex": {"search": '"Horizon Europe"'}}
        settings = read_json(ROOT / "config" / "settings.json")
        settings["openalex"]["require_oa"] = True
        url = build_query_url(query, settings, "2026-06-30", "2026-12-30", 1)
        params = parse_qs(urlsplit(url).query)
        self.assertIn("is_oa:true", params["filter"][0])

    def test_single_work_url_validates_id(self):
        self.assertIn("/works/W123?", build_work_url("W123", SETTINGS))
        for value in ("123", "W123/extra", "https://openalex.org/W123"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                build_work_url(value, SETTINGS)

    def test_boolean_operator_limit(self):
        validate_search(" OR ".join(f'"phrase{i}"' for i in range(6)))
        with self.assertRaises(ValueError):
            validate_search(" OR ".join(f'"phrase{i}"' for i in range(7)))
        with self.assertRaises(ValueError):
            validate_search(" ")

    def test_cached_content_url_validation(self):
        self.assertTrue(is_openalex_content_url("https://content.openalex.org/works/W123.pdf", "pdf"))
        self.assertTrue(is_openalex_content_url("https://content.openalex.org/works/W123.grobid-xml", "grobid_xml"))
        bad = [
            ("http://content.openalex.org/works/W123.pdf", "pdf"),
            ("https://evil.example/works/W123.pdf", "pdf"),
            ("https://content.openalex.org/works/W123.pdf?sig=x", "pdf"),
            ("https://content.openalex.org/works/../W123.pdf", "pdf"),
            ("https://content.openalex.org/works/W123.pdf", "grobid_xml"),
            ("https://content.openalex.org/works/W123.txt", "other"),
        ]
        for url, kind in bad:
            with self.subTest(url=url, kind=kind):
                self.assertFalse(is_openalex_content_url(url, kind))

    def test_cached_pdf_download_returns_relative_filename_and_hash(self):
        work = {
            "id": "https://openalex.org/W123",
            "content_urls": {"pdf": "https://content.openalex.org/works/W123.pdf"},
            "best_oa_location": {"license": "cc-by"},
            "locations": [],
        }
        client = OpenAlexClient(SETTINGS, "secret-key")
        response = FetchResult(b"%PDF-1.7\ncontent", "https://content.openalex.org/works/W123.pdf", 200, "application/pdf")
        with tempfile.TemporaryDirectory() as temporary:
            with patch("eu_monitor.openalex.fetch_bytes", return_value=response) as fetch:
                result = client.download_pdf(work, Path(temporary))
            self.assertEqual(result["path"], "W123.pdf")
            self.assertFalse(Path(result["path"]).is_absolute())
            self.assertEqual(result["sha256"], hashlib.sha256(response.content).hexdigest())
            self.assertEqual((Path(temporary) / "W123.pdf").read_bytes(), response.content)
            self.assertEqual(fetch.call_args.kwargs["headers"]["Authorization"], "Bearer secret-key")
            self.assertNotIn("secret-key", fetch.call_args.args[0])

    def test_non_pdf_download_is_not_saved(self):
        work = {
            "id": "https://openalex.org/W123",
            "content_urls": {"pdf": "https://content.openalex.org/works/W123.pdf"},
            "best_oa_location": {"license": "cc-by"},
            "locations": [],
        }
        client = OpenAlexClient(SETTINGS, None)
        response = FetchResult(b"<html>not pdf</html>", "https://content.openalex.org/works/W123.pdf", 200, "text/html")
        with tempfile.TemporaryDirectory() as temporary:
            with patch("eu_monitor.openalex.fetch_bytes", return_value=response):
                with self.assertRaises(SourceFetchError):
                    client.download_pdf(work, Path(temporary))
            self.assertEqual(list(Path(temporary).iterdir()), [])

    def test_single_work_response_must_match_requested_id(self):
        client = OpenAlexClient(SETTINGS, "test-key")
        payload = {"id": "https://openalex.org/W999"}
        response = FetchResult(json.dumps(payload).encode(), "https://api.openalex.org/works/W123", 200, "application/json")
        with patch("eu_monitor.openalex.fetch_bytes", return_value=response):
            with self.assertRaises(SourceFetchError):
                client.fetch_work("W123")


class DateSliceTests(unittest.TestCase):
    def setUp(self):
        self.settings = read_json(ROOT / "config" / "settings.json")
        self.settings["openalex"]["per_page"] = 2
        self.settings["openalex"]["max_pages"] = 2
        self.query = {"id": "slice_test", "openalex": {"search": '"Horizon Europe"'}}

    def fetch(self, works, start_date, end_date):
        calls = []

        def fake_fetch(url, **kwargs):
            params = parse_qs(urlsplit(url).query)
            filters = dict(item.split(":", 1) for item in params["filter"][0].split(","))
            slice_start = filters["from_publication_date"]
            slice_end = filters["to_publication_date"]
            page = int(params["page"][0])
            per_page = int(params["per_page"][0])
            selected = sorted(
                (work for work in works if slice_start <= work["publication_date"] <= slice_end),
                key=lambda work: (work["publication_date"], work["id"]),
                reverse=True,
            )
            offset = (page - 1) * per_page
            payload = {
                "meta": {"count": len(selected), "page": page, "per_page": per_page},
                "results": selected[offset:offset + per_page],
            }
            calls.append({"start": slice_start, "end": slice_end, "page": page, "per_page": per_page})
            return FetchResult(json.dumps(payload).encode(), url, 200, "application/json")

        client = OpenAlexClient(self.settings, "test-key")
        with patch("eu_monitor.openalex.fetch_bytes", side_effect=fake_fetch):
            payload = client.fetch_query(self.query, start_date, end_date)
        return payload, calls

    def test_large_window_is_split_into_complete_disjoint_date_slices(self):
        works = [
            {
                "id": f"https://openalex.org/W{index}",
                "publication_date": (date(2026, 1, 1) + timedelta(days=index - 1)).isoformat(),
            }
            for index in range(1, 11)
        ]
        payload, calls = self.fetch(works, "2026-01-01", "2026-01-10")
        self.assertEqual(payload["count"], 10)
        self.assertEqual(payload["fetched"], 10)
        self.assertFalse(payload["truncated"])
        self.assertEqual({work["id"] for work in payload["works"]}, {work["id"] for work in works})
        slices = payload["slices"]
        self.assertGreater(len(slices), 1)
        self.assertEqual(sum(item["reported"] for item in slices), 10)
        self.assertEqual(slices[0]["start"], "2026-01-01")
        self.assertEqual(slices[-1]["end"], "2026-01-10")
        for left, right in zip(slices, slices[1:]):
            self.assertEqual(
                date.fromisoformat(right["start"]),
                date.fromisoformat(left["end"]) + timedelta(days=1),
            )
        for item in slices:
            self.assertLessEqual(item["reported"], 4)
            self.assertEqual(item["fetched"], item["reported"])
            self.assertLessEqual(item["pages"], 2)
            self.assertFalse(item["truncated"])
        self.assertTrue(all(call["page"] <= 2 for call in calls))
        self.assertTrue(all(call["per_page"] == 2 for call in calls))

    def test_single_day_over_capacity_remains_explicitly_truncated(self):
        works = [
            {"id": f"https://openalex.org/W{index}", "publication_date": "2026-01-01"}
            for index in range(1, 6)
        ]
        payload, calls = self.fetch(works, "2026-01-01", "2026-01-01")
        self.assertEqual(payload["count"], 5)
        self.assertEqual(payload["fetched"], 4)
        self.assertTrue(payload["truncated"])
        self.assertEqual(len(payload["slices"]), 1)
        self.assertTrue(payload["slices"][0]["truncated"])
        self.assertEqual(payload["slices"][0]["pages"], 2)
        self.assertIn("Truncated date slice(s): 2026-01-01..2026-01-01", payload["detail"])
        self.assertEqual(max(call["page"] for call in calls), 2)

    def test_reversed_date_bounds_are_rejected_before_fetching(self):
        client = OpenAlexClient(self.settings, "test-key")
        with patch("eu_monitor.openalex.fetch_bytes") as fetch:
            with self.assertRaisesRegex(MonitorConfigurationError, "end date is before"):
                client.fetch_query(self.query, "2026-01-10", "2026-01-01")
        fetch.assert_not_called()


if __name__ == "__main__":
    unittest.main()
