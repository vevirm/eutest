import unittest
from urllib.parse import parse_qs, urlsplit

from eu_monitor.cellar import (
    CellarClient,
    build_notification_url,
    build_resource_url,
    build_sparql_url,
    resource_headers,
)
from eu_monitor.http import SourceFetchError


class CellarUrlTests(unittest.TestCase):
    def test_resource_url_and_headers(self):
        url = build_resource_url("cellar", "abc-123", "eng")
        self.assertEqual(url, "https://publications.europa.eu/resource/cellar/abc-123?language=eng")
        headers = resource_headers("application/pdf", "eng", 1000)
        self.assertEqual(headers["Accept"], "application/pdf")
        self.assertEqual(headers["Accept-Language"], "eng")
        self.assertEqual(headers["Accept-Max-Cs-Size"], "1000")

    def test_resource_validation(self):
        for args in (("../cellar", "abc", "eng"), ("cellar", "../abc", "eng"), ("cellar", "abc", "english")):
            with self.subTest(args=args), self.assertRaises(ValueError):
                build_resource_url(*args)

    def test_notification_url(self):
        url = build_notification_url(
            "2026-12-29T00:00:00.000Z",
            "2026-12-30T00:00:00.000Z",
            channel="ingestion",
            wemi_classes=["work", "expression"],
            page=2,
            action_type="CREATE",
        )
        params = parse_qs(urlsplit(url).query)
        self.assertEqual(params["startDate"], ["2026-12-29T00:00:00.000Z"])
        self.assertEqual(params["endDate"], ["2026-12-30T00:00:00.000Z"])
        self.assertEqual(params["wemiClasses"], ["work,expression"])
        self.assertEqual(params["page"], ["2"])
        self.assertEqual(params["type"], ["CREATE"])

    def test_notification_validation(self):
        with self.assertRaises(ValueError):
            build_notification_url("yesterday")
        with self.assertRaises(ValueError):
            build_notification_url("2026-12-29", channel="unknown")
        with self.assertRaises(ValueError):
            build_notification_url("2026-12-29", page=0)
        with self.assertRaises(ValueError):
            build_notification_url("2026-12-29", action_type="MERGE")
        with self.assertRaises(ValueError):
            build_notification_url("2026-12-29", wemi_classes=["unknown"])

    def test_read_only_sparql_and_limit(self):
        url = build_sparql_url("select * where { ?s ?p ?o } limit 10", max_rows=100)
        params = parse_qs(urlsplit(url).query)
        self.assertIn("select * where", params["query"][0])
        self.assertEqual(params["format"], ["application/sparql-results+json"])
        with self.assertRaises(ValueError):
            build_sparql_url("SELECT * WHERE { ?s ?p ?o }")
        with self.assertRaises(ValueError):
            build_sparql_url("SELECT * WHERE { ?s ?p ?o } LIMIT 101", max_rows=100)

    def test_sparql_updates_and_service_are_rejected(self):
        for query in (
            "INSERT DATA { <s> <p> <o> }",
            "SELECT * WHERE { SERVICE <https://evil.example> { ?s ?p ?o } } LIMIT 1",
            "DELETE WHERE { ?s ?p ?o }",
        ):
            with self.subTest(query=query), self.assertRaises(ValueError):
                build_sparql_url(query)

    def test_client_is_disabled_by_default(self):
        client = CellarClient({"cellar": {"enabled": False}})
        with self.assertRaises(SourceFetchError):
            client.fetch_resource("cellar", "abc")
        with self.assertRaises(SourceFetchError):
            client.fetch_notifications("2026-12-29")


if __name__ == "__main__":
    unittest.main()
