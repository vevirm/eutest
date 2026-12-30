import copy
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from eu_monitor.config import load_config, validate_config
from eu_monitor.deep_scan import _discovered_url, _page_key, build_page_tasks, run_deep_scan
from eu_monitor.feeds import FeedItem, ParseResult, html_to_article_content, html_to_article_text
from eu_monitor.http import FetchResult, SourceFetchError
from eu_monitor.easy_read import DOCX_NAME, build_easy_read_docx, inspect_docx
from eu_monitor.pipeline import run_pipeline
from eu_monitor.politics_brief import BRIEF_NAME, build_politics_brief
from eu_monitor.rotation import RunDeadline
from eu_monitor.storage import Storage
from eu_monitor.util import isoformat, read_jsonl, sha256_text, write_json


ROOT = Path(__file__).resolve().parents[1]
NOW = datetime(2026, 12, 30, 9, 52, 17, tzinfo=timezone.utc)
URL = "https://www.consilium.europa.eu/en/press/example-official-page/"
SECOND_URL = "https://www.consilium.europa.eu/en/press/second-official-page/"
THIRD_URL = "https://www.consilium.europa.eu/en/press/third-official-page/"
SOURCE = {
    "id": "council_press",
    "publisher": "Council of the European Union",
    "trust_tier": "primary_official",
    "kind": "rss",
    "url": "https://www.consilium.europa.eu/en/rss/pressreleases.ashx",
    "enabled": True,
    "allowed_feed_hosts": ["www.consilium.europa.eu"],
    "allowed_item_hosts": ["www.consilium.europa.eu"],
}
QUERY = {
    "id": "democracy_rule_of_law",
    "topic": "Democracy and rule of law",
    "enabled": True,
    "channels": ["feed"],
    "required_groups": [["Rule of Law Report"]],
}
PAGE_HTML = b"""<!doctype html><html><head><title>Council update</title></head>
<body><header>Site header</header><nav>Rule of Law Report navigation link</nav>
<main><p>The Rule of Law Report was discussed by ministers.</p>
<p>Additional context should remain only on the official page and provides enough readable article text for this fixture.</p>
</main><footer>Footer text</footer><script>Script text</script></body></html>"""
NO_MATCH_HTML = b"""<html><body><nav>Navigation</nav><main><p>Routine procedural update with no matching phrase.</p>
<p>This additional article text makes the offline page long enough to satisfy the readable-text threshold used by the scanner.</p>
</main></body></html>"""
LINK_PAGE_HTML = b"""<!doctype html><html><head><title>Council update</title></head><body>
<nav><a href="/navigation">Rule of Law Report navigation link</a></nav>
<main><p>Routine procedural update with no matching phrase in the feed or article body.</p>
<p>This additional article text makes the offline page long enough to satisfy the readable-text threshold used by the scanner.</p>
<p><a href="/en/press/second-official-page/">Related Council update</a></p>
<p><a href="/en/press/third-official-page/">Third Council update</a></p>
<p><a href="https://evil.example/offsite">External link</a></p>
<p><a href="/en/press/download.pdf">PDF download</a></p>
</main><footer>Footer text</footer></body></html>"""


def settings(**overrides):
    deep = {
        "enabled": True,
        "max_pages_per_run": 20,
        "max_page_bytes": 3_000_000,
        "min_text_characters": 80,
        "max_text_characters": 10_000,
        "max_quotes_per_query": 3,
        "include_history": False,
        "history_max_urls": 100,
        "discover_article_links": False,
        "max_discovered_links_per_page": 25,
        "max_discovered_tasks_per_run": 600,
        "max_stored_backlog_tasks": 2000,
        "min_seconds_between_host_fetches": 0.0,
    }
    deep.update(overrides)
    return {
        "version": 1,
        "workflow_timeout_minutes": 25,
        "run_budget_minutes": 20,
        "rotation": {"enabled": True},
        "deep_scan": deep,
        "lookback_days": 183,
        "numeric_mode": "strict",
        "languages": ["en"],
        "http_timeout_seconds": 45,
        "max_feed_bytes": 4_000_000,
        "max_openalex_bytes": 8_000_000,
        "user_agent": "EuSourceMonitor/test",
        "openalex": {"enabled": False},
    }


def config(**overrides):
    return {
        "settings": settings(**overrides),
        "sources": [copy.deepcopy(SOURCE)],
        "queries": [copy.deepcopy(QUERY)],
        "promotions": {"openalex_ids": []},
    }


def item(url=URL, summary="Routine procedural update."):
    return FeedItem(
        item_id="fixture-" + sha256_text(url)[:12],
        title="Council update",
        url=url,
        summary=summary,
        published_raw=isoformat(NOW),
        published=NOW,
        fields={"title": "Council update", "summary": summary},
    )


def feed_cache(*items):
    return {
        "council_press": {
            "parsed": ParseResult(items=list(items), rejections=[], feed_title="Offline fixture")
        }
    }


def fetched(html=PAGE_HTML, url=URL):
    return FetchResult(content=html, final_url=url, status=200, content_type="text/html; charset=utf-8")


class ManualClock:
    def __init__(self):
        self.value = 0.0

    def __call__(self):
        return self.value


class DeepScanTests(unittest.TestCase):
    def direct_run(
        self, root, config_value, cache, clock=None, html=PAGE_HTML,
        sleep=None, html_by_url=None, run_id="test-run", fetcher=None,
        budget_minutes=20,
    ):
        storage = Storage(root / "data")
        statuses = []

        def emit(identifier, state, detail, **extra):
            statuses.append({"id": identifier, "status": state, "detail": detail, **extra})

        deadline = RunDeadline(budget_minutes, clock=clock or (lambda: 1.0))
        pages = html_by_url or {}
        default_fetcher = lambda url, **kwargs: fetched(pages.get(url, html), url)
        with patch(
            "eu_monitor.deep_scan.fetch_bytes",
            side_effect=fetcher or default_fetcher,
        ):
            summary = run_deep_scan(
                config=config_value,
                storage=storage,
                feed_cache=cache,
                source_order=config_value["sources"],
                deadline=deadline,
                run_id=run_id,
                retrieved_at=isoformat(NOW),
                mode="live",
                fixture_dir=None,
                start=NOW - timedelta(days=1),
                emit_status=emit,
                store_review=lambda record: storage.append_record("review", record),
                sleep=sleep,
            )
        return summary, statuses, storage

    def test_article_extraction_prefers_main_and_excludes_navigation(self):
        text, scope = html_to_article_text(PAGE_HTML.decode("utf-8"))
        self.assertEqual(scope, "main_or_article")
        self.assertIn("The Rule of Law Report was discussed by ministers.", text)
        self.assertNotIn("navigation link", text)
        self.assertNotIn("Site header", text)
        self.assertNotIn("Footer text", text)
        self.assertNotIn("Script text", text)
        fallback, fallback_scope = html_to_article_text(NO_MATCH_HTML.decode("utf-8"))
        self.assertEqual(fallback_scope, "main_or_article")
        self.assertNotIn("Navigation", fallback)

    def test_body_only_match_is_review_with_exact_excerpt_and_no_full_page_copy(self):
        with tempfile.TemporaryDirectory() as temporary:
            summary, statuses, storage = self.direct_run(Path(temporary), config(), feed_cache(item()))
            self.assertEqual(summary["status"], "complete")
            self.assertEqual(summary["attempted_pages"], 1)
            self.assertEqual(summary["successful_pages"], 1)
            self.assertEqual(summary["body_only_candidates"], 1)
            self.assertEqual(summary["new_review_records"], 1)
            records = storage.all_records("review")
            self.assertEqual(len(records), 1)
            record = records[0]
            self.assertEqual(record["record_type"], "page_candidate_review")
            self.assertEqual(record["status"], "review")
            self.assertEqual(record["reasons"], ["official_page_body_only_match"])
            self.assertEqual(record["numbers"], [])
            quote = record["evidence"]["quotes"][0]
            self.assertEqual(quote["evidence_scope"], "official_page_text")
            self.assertEqual(quote["quote"], "The Rule of Law Report was discussed by ministers.")
            self.assertTrue(quote["source_substring_verified"])
            self.assertFalse(record["evidence"]["source_fields"]["page_text"]["complete_text_stored"])
            raw = (Path(temporary) / "data" / "review.jsonl").read_text(encoding="utf-8")
            self.assertNotIn("Additional context should remain only on the official page", raw)
            self.assertEqual(statuses[-1]["id"], "deep_scan")
            self.assertEqual(statuses[-1]["status"], "ok")

    def test_article_link_extraction_uses_text_scope_and_allowlist(self):
        text, scope, links = html_to_article_content(LINK_PAGE_HTML.decode("utf-8"))
        self.assertEqual(scope, "main_or_article")
        self.assertGreaterEqual(len(text), 80)
        hrefs = [link["href"] for link in links]
        self.assertIn("/en/press/second-official-page/", hrefs)
        self.assertIn("/en/press/third-official-page/", hrefs)
        self.assertNotIn("/navigation", hrefs)
        allowed = set(SOURCE["allowed_item_hosts"])
        self.assertEqual(
            _discovered_url("/en/press/second-official-page/#section", URL, allowed),
            SECOND_URL,
        )
        self.assertIsNone(_discovered_url("https://evil.example/offsite", URL, allowed))
        self.assertIsNone(_discovered_url("https://www.consilium.europa.eu@evil.example/offsite", URL, allowed))

    def test_discovers_only_same_host_article_links_and_keeps_body_matches_in_review(self):
        with tempfile.TemporaryDirectory() as temporary:
            summary, statuses, storage = self.direct_run(
                Path(temporary),
                config(include_history=True, discover_article_links=True),
                feed_cache(item()),
                html_by_url={URL: LINK_PAGE_HTML, SECOND_URL: PAGE_HTML, THIRD_URL: PAGE_HTML},
            )
            self.assertEqual(summary["status"], "complete", statuses)
            self.assertEqual(summary["attempted_pages"], 3)
            self.assertEqual(summary["successful_pages"], 3)
            self.assertEqual(summary["discovered_tasks"], 2)
            self.assertEqual(summary["discovered_link_tasks"], 2)
            self.assertEqual(summary["discovered_non_html_links"], 1)
            self.assertEqual(summary["discovered_backlog_tasks"], 0)
            attempted_urls = {
                status.get("url") for status in statuses
                if str(status.get("id", "")).startswith("page:") and status.get("url")
            }
            self.assertEqual(attempted_urls, {URL, SECOND_URL, THIRD_URL})
            self.assertNotIn("https://evil.example/offsite", attempted_urls)
            records = storage.all_records("review")
            self.assertEqual(len(records), 2)
            self.assertEqual({record["item"]["url"] for record in records}, {SECOND_URL, THIRD_URL})
            for record in records:
                self.assertEqual(record["record_type"], "page_candidate_review")
                self.assertEqual(record["item"]["discovery"]["from_url"], URL)
                self.assertIn("publication_date_missing_or_unparsed", record["reasons"])
                self.assertEqual(record["numbers"], [])

    def test_bounded_second_level_discovery_preserves_depth_and_stops_at_cap(self):
        fourth = "https://www.consilium.europa.eu/en/press/fourth-official-page/"
        fifth = "https://www.consilium.europa.eu/en/press/fifth-official-page/"
        second_html = b"""<html><body><main><p>Routine second-level update with enough readable article text for this fixture.</p>
<p><a href="/en/press/fourth-official-page/">Fourth update</a></p></main></body></html>"""
        fourth_html = b"""<html><body><main><p>Routine fourth-level update with enough readable article text for this fixture.</p>
<p><a href="/en/press/fifth-official-page/">Must not be followed at depth two</a></p></main></body></html>"""
        with tempfile.TemporaryDirectory() as temporary:
            summary, statuses, storage = self.direct_run(
                Path(temporary),
                config(
                    include_history=True,
                    discover_article_links=True,
                    max_discovery_depth=2,
                ),
                feed_cache(item()),
                html_by_url={
                    URL: LINK_PAGE_HTML,
                    SECOND_URL: second_html,
                    THIRD_URL: NO_MATCH_HTML,
                    fourth: fourth_html,
                    fifth: NO_MATCH_HTML,
                },
            )
            self.assertEqual(summary["attempted_pages"], 4)
            self.assertEqual(summary["successful_pages"], 4)
            self.assertEqual(summary["discovered_tasks"], 3)
            self.assertEqual(summary["tasks_total"], 4)
            self.assertEqual(summary["max_discovery_depth"], 2)
            self.assertEqual(summary["discovery_depth_links_not_followed"], 1)
            self.assertEqual(summary["status"], "incomplete")
            depth_status = next(
                status for status in statuses
                if status.get("url") == fourth and str(status.get("id", "")).startswith("page:")
            )
            self.assertEqual(depth_status["status"], "incomplete")
            self.assertIn("NOT SCANNED", depth_status["detail"])
            self.assertEqual(statuses[-1]["status"], "incomplete")
            inventory = storage.all_feed_items()
            self.assertEqual(len(inventory), 3)
            self.assertEqual(sorted(record["metadata"]["depth"] for record in inventory), [1, 1, 2])
            self.assertNotIn(fifth, {record["item"]["url"] for record in inventory})

    def test_discovery_cap_omissions_are_incomplete_and_visible(self):
        with tempfile.TemporaryDirectory() as temporary:
            summary, statuses, _ = self.direct_run(
                Path(temporary),
                config(
                    include_history=True,
                    discover_article_links=True,
                    max_discovered_links_per_page=1,
                ),
                feed_cache(item()),
                html_by_url={URL: LINK_PAGE_HTML, SECOND_URL: PAGE_HTML},
            )
            self.assertEqual(summary["discovered_tasks"], 1)
            self.assertEqual(summary["discovery_links_not_followed"], 1)
            self.assertEqual(summary["status"], "incomplete")
            parent_status = next(
                item for item in statuses
                if item.get("url") == URL and str(item.get("id", "")).startswith("page:")
            )
            self.assertEqual(parent_status["status"], "incomplete")
            self.assertIn("NOT SCANNED", parent_status["detail"])
            self.assertEqual(statuses[-1]["status"], "incomplete")

    def test_overlong_page_quote_is_not_silently_dropped(self):
        long_sentence = "The Rule of Law Report " + ("context " * 400) + "was discussed."
        html = f"<html><body><main><p>{long_sentence}</p></main></body></html>".encode()
        with tempfile.TemporaryDirectory() as temporary:
            summary, statuses, storage = self.direct_run(
                Path(temporary), config(), feed_cache(item()), html=html
            )
            self.assertEqual(summary["successful_pages"], 1)
            self.assertEqual(summary["evidence_limited_matches"], 1)
            self.assertEqual(summary["new_review_records"], 0)
            self.assertEqual(summary["status"], "incomplete")
            self.assertEqual(storage.all_records("review"), [])
            self.assertTrue(any(
                item["status"] == "incomplete" and "NOT STORED" in item["detail"]
                for item in statuses
            ))

    def test_existing_feed_eligible_match_is_not_duplicated(self):
        with tempfile.TemporaryDirectory() as temporary:
            feed_item = item(summary="The Rule of Law Report was discussed by ministers.")
            summary, _, storage = self.direct_run(Path(temporary), config(), feed_cache(feed_item))
            self.assertEqual(summary["body_only_candidates"], 0)
            self.assertEqual(summary["already_feed_eligible_matches"], 1)
            self.assertEqual(storage.all_records("review"), [])

    def test_page_fetch_failure_is_explicit_not_scanned(self):
        with tempfile.TemporaryDirectory() as temporary:
            storage = Storage(Path(temporary) / "data")
            statuses = []

            def emit(identifier, state, detail, **extra):
                statuses.append({"id": identifier, "status": state, "detail": detail, **extra})

            with patch("eu_monitor.deep_scan.fetch_bytes", side_effect=SourceFetchError("HTTP 403 for official page")):
                summary = run_deep_scan(
                    config=config(),
                    storage=storage,
                    feed_cache=feed_cache(item()),
                    source_order=[SOURCE],
                    deadline=RunDeadline(20, clock=lambda: 1.0),
                    run_id="test-run",
                    retrieved_at=isoformat(NOW),
                    mode="live",
                    fixture_dir=None,
                    start=NOW - timedelta(days=1),
                    emit_status=emit,
                    store_review=lambda record: storage.append_record("review", record),
                )
            self.assertEqual(summary["status"], "incomplete")
            self.assertEqual(summary["failed_pages"], 1)
            self.assertTrue(any(item["status"] == "error" and "NOT SCANNED" in item["detail"] for item in statuses))

    def test_page_limit_saves_cursor_and_resumes_at_next_page(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            cache = feed_cache(item(URL), item(SECOND_URL))
            first, first_statuses, storage = self.direct_run(root, config(max_pages_per_run=1), cache, html=NO_MATCH_HTML)
            self.assertTrue(first["page_limit_exhausted"])
            self.assertEqual(first["deferred_pages"], 1)
            self.assertEqual(first["next_cursor"], _page_key("council_press", SECOND_URL))
            second_statuses = []

            def emit(identifier, state, detail, **extra):
                second_statuses.append({"id": identifier, "status": state, "detail": detail, **extra})

            with patch("eu_monitor.deep_scan.fetch_bytes", side_effect=lambda url, **kwargs: fetched(NO_MATCH_HTML, url)):
                second = run_deep_scan(
                    config=config(max_pages_per_run=1),
                    storage=storage,
                    feed_cache=cache,
                    source_order=[SOURCE],
                    deadline=RunDeadline(20, clock=lambda: 1.0),
                    run_id="second-run",
                    retrieved_at=isoformat(NOW),
                    mode="live",
                    fixture_dir=None,
                    start=NOW - timedelta(days=1),
                    emit_status=emit,
                    store_review=lambda record: storage.append_record("review", record),
                )
            self.assertEqual(second["attempted_pages"], 1)
            page_status = next(item for item in second_statuses if item["id"].startswith("page:"))
            self.assertEqual(page_status["url"], SECOND_URL)

    def test_discovered_backlog_survives_page_limit_and_resumes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config_value = config(max_pages_per_run=1, include_history=True, discover_article_links=True)
            cache = feed_cache(item())
            first, _, storage = self.direct_run(
                root, config_value, cache, html=LINK_PAGE_HTML,
            )
            self.assertTrue(first["page_limit_exhausted"])
            self.assertEqual(first["attempted_pages"], 1)
            self.assertEqual(first["discovered_tasks"], 2)
            self.assertEqual(first["deferred_pages"], 2)
            self.assertEqual(first["discovered_backlog_tasks"], 2)
            self.assertEqual(len(storage.state["deep_scan"]["discovered_backlog"]), 2)

            second, second_statuses, storage = self.direct_run(
                root, config_value, cache, html=NO_MATCH_HTML, run_id="second-run",
            )
            self.assertEqual(second["attempted_pages"], 1)
            self.assertEqual(second["stored_backlog_tasks"], 2)
            self.assertEqual(second["discovered_backlog_tasks"], 1)
            self.assertEqual(second["deferred_pages"], 2)
            page_status = next(
                status for status in second_statuses
                if str(status.get("id", "")).startswith("page:")
            )
            self.assertIn(page_status["url"], {SECOND_URL, THIRD_URL})
            self.assertEqual(len(storage.state["deep_scan"]["discovered_backlog"]), 1)

    def test_host_rate_limit_uses_deadline_clock(self):
        with tempfile.TemporaryDirectory() as temporary:
            clock = ManualClock()
            waits = []

            def sleep(seconds):
                waits.append(seconds)
                clock.value += seconds

            summary, _, _ = self.direct_run(
                Path(temporary),
                config(min_seconds_between_host_fetches=5.0),
                feed_cache(item(URL), item(SECOND_URL)),
                clock=clock,
                html=NO_MATCH_HTML,
                sleep=sleep,
            )
            self.assertEqual(summary["attempted_pages"], 2)
            self.assertEqual(waits, [5.0])
            self.assertEqual(summary["rate_limit_wait_seconds"], 5.0)

    def test_deadline_after_fetch_marks_partial_page(self):
        with tempfile.TemporaryDirectory() as temporary:
            clock = ManualClock()
            storage = Storage(Path(temporary) / "data")
            statuses = []

            def emit(identifier, state, detail, **extra):
                statuses.append({"id": identifier, "status": state, "detail": detail, **extra})

            def slow_fetch(url, **kwargs):
                clock.value = 61
                return fetched(PAGE_HTML, url)

            with patch("eu_monitor.deep_scan.fetch_bytes", side_effect=slow_fetch):
                summary = run_deep_scan(
                    config=config(),
                    storage=storage,
                    feed_cache=feed_cache(item()),
                    source_order=[SOURCE],
                    deadline=RunDeadline(1, clock=clock),
                    run_id="test-run",
                    retrieved_at=isoformat(NOW),
                    mode="live",
                    fixture_dir=None,
                    start=NOW - timedelta(days=1),
                    emit_status=emit,
                    store_review=lambda record: storage.append_record("review", record),
                )
            self.assertTrue(summary["budget_exhausted"])
            self.assertEqual(summary["status"], "incomplete")
            self.assertTrue(any(item["status"] == "incomplete" and "PARTIAL" in item["detail"] for item in statuses))

    def test_history_cap_filters_openalex_and_duplicates_before_limiting_urls(self):
        with tempfile.TemporaryDirectory() as temporary:
            storage = Storage(Path(temporary) / "data")

            def append_record(kind, record_id, record_type, source_id, url, run_id):
                record = {
                    "record_id": record_id,
                    "record_type": record_type,
                    "source": {"id": source_id},
                    "item": {
                        "item_id": record_id,
                        "title": "Official item",
                        "url": url,
                        "publication_date_raw": isoformat(NOW),
                        "publication_date": NOW.date().isoformat(),
                    },
                    "evidence": {"source_fields": {}},
                    "ingest": {"run_id": run_id},
                }
                self.assertTrue(storage.append_record(kind, record))

            # Newest records are deliberately irrelevant or duplicate. The old
            # slice-before-filter bug let these consume the entire history window.
            for index in range(5):
                append_record(
                    "findings", f"openalex-{index}", "openalex_finding", "openalex",
                    f"https://openalex.org/W{index}", f"run-9{index}",
                )
            append_record(
                "review", "numeric-duplicate", "numeric_review", "council_press",
                "https://www.consilium.europa.eu/en/press/numeric-duplicate/", "run-99",
            )
            first_url = "https://www.consilium.europa.eu/en/press/first-history/"
            second_url = "https://www.consilium.europa.eu/en/press/second-history/"
            third_url = "https://www.consilium.europa.eu/en/press/third-history/"
            append_record("findings", "first-a", "feed_finding", "council_press", first_url, "run-01")
            append_record("review", "first-b", "candidate_review", "council_press", first_url, "run-98")
            append_record("findings", "second", "feed_finding", "council_press", second_url, "run-02")
            storage.append_feed_item({
                "feed_item_version_id": "inventory-third",
                "source": {"id": "council_press"},
                "item": {
                    "item_id": "third",
                    "title": "Unmatched inventory item",
                    "url": third_url,
                    "publication_date_raw": isoformat(NOW),
                },
                "fields": {"title": "Unmatched inventory item", "summary": "No query match"},
                "ingest": {"run_id": "run-03"},
            })

            audit = {}
            tasks = build_page_tasks(
                config=config(include_history=True, history_max_urls=2),
                storage=storage,
                feed_cache={},
                source_order=[SOURCE],
                start=NOW - timedelta(days=1),
                audit=audit,
            )
            self.assertEqual(len(tasks), 2)
            self.assertEqual({task["url"] for task in tasks}, {first_url, third_url})
            self.assertTrue(all(task["origin"] == "append_only_history" for task in tasks))
            self.assertNotIn(second_url, {task["url"] for task in tasks})
            self.assertEqual(audit["history_urls_omitted"], 1)
            self.assertEqual(audit["history_url_omission_sample"], [second_url])

            statuses = []

            def emit(identifier, state, detail, **extra):
                statuses.append({"id": identifier, "status": state, "detail": detail, **extra})

            with patch(
                "eu_monitor.deep_scan.fetch_bytes",
                side_effect=lambda url, **kwargs: fetched(NO_MATCH_HTML, url),
            ):
                summary = run_deep_scan(
                    config=config(include_history=True, history_max_urls=2),
                    storage=storage,
                    feed_cache={},
                    source_order=[SOURCE],
                    deadline=RunDeadline(20, clock=lambda: 1.0),
                    run_id="history-cap-run",
                    retrieved_at=isoformat(NOW),
                    mode="offline_fixture",
                    fixture_dir=None,
                    start=NOW - timedelta(days=1),
                    emit_status=emit,
                    store_review=lambda record: storage.append_record("review", record),
                )
            self.assertEqual(summary["attempted_pages"], 2)
            self.assertEqual(summary["history_urls_omitted"], 1)
            self.assertEqual(summary["status"], "incomplete")
            self.assertIn("NOT SCANNED", statuses[-1]["detail"])

    def test_non_html_and_missing_content_type_are_explicitly_not_scanned(self):
        with tempfile.TemporaryDirectory() as temporary:
            def fetcher(url, **kwargs):
                content_type = "application/pdf" if url == URL else ""
                return FetchResult(
                    content=b"%PDF-1.4 synthetic fixture",
                    final_url=url,
                    status=200,
                    content_type=content_type,
                )

            summary, statuses, storage = self.direct_run(
                Path(temporary),
                config(),
                feed_cache(item(URL), item(SECOND_URL)),
                fetcher=fetcher,
            )
            self.assertEqual(summary["attempted_pages"], 2)
            self.assertEqual(summary["successful_pages"], 0)
            self.assertEqual(summary["skipped_pages"], 2)
            self.assertEqual(summary["status"], "incomplete")
            self.assertEqual(storage.all_records("review"), [])
            skipped = [item for item in statuses if item["status"] == "skipped"]
            self.assertEqual(len(skipped), 2)
            self.assertTrue(all("NOT SCANNED" in item["detail"] for item in skipped))
            self.assertTrue(any("application/pdf" in item["detail"] for item in skipped))
            self.assertTrue(any("missing Content-Type" in item["detail"] for item in skipped))
            aggregate = [item for item in statuses if item["id"] == "deep_scan"]
            self.assertEqual(aggregate[-1]["status"], "incomplete")

    def test_cross_sentence_page_match_stays_in_review_with_partial_quotes(self):
        cross_field_query = copy.deepcopy(QUERY)
        cross_field_query["required_groups"] = [["Rule of Law Report"], ["ministers"]]
        html = b"""<html><body><main><p>The Rule of Law Report was published.</p>
<p>Ministers discussed priorities.</p><p>Additional official context makes this article long enough for the scanner fixture.</p>
</main></body></html>"""
        with tempfile.TemporaryDirectory() as temporary:
            config_value = config()
            config_value["queries"] = [cross_field_query]
            summary, _, storage = self.direct_run(
                Path(temporary), config_value, feed_cache(item()), html=html
            )
            self.assertEqual(summary["body_only_candidates"], 1)
            records = storage.all_records("review")
            self.assertEqual(len(records), 1)
            record = records[0]
            self.assertIn("required_phrases_do_not_share_one_sentence", record["reasons"])
            self.assertEqual(record["numbers"], [])
            self.assertGreaterEqual(len(record["evidence"]["quotes"]), 2)
            self.assertTrue(all(
                not quote["all_required_groups_in_quote"]
                for quote in record["evidence"]["quotes"]
            ))

    def test_page_queue_round_robins_sources(self):
        second_source = copy.deepcopy(SOURCE)
        second_source.update({
            "id": "ecb_press",
            "publisher": "European Central Bank",
            "url": "https://www.ecb.europa.eu/rss/press.xml",
            "allowed_feed_hosts": ["www.ecb.europa.eu"],
            "allowed_item_hosts": ["www.ecb.europa.eu"],
        })
        council_urls = [URL, SECOND_URL, THIRD_URL]
        ecb_urls = [f"https://www.ecb.europa.eu/press/{index}/" for index in range(3)]
        config_value = config(max_pages_per_run=4)
        config_value["sources"].append(second_source)
        cache = feed_cache(*(item(url) for url in council_urls))
        cache["ecb_press"] = {"parsed": ParseResult(
            items=[item(url) for url in ecb_urls], rejections=[], feed_title="ECB fixture"
        )}
        with tempfile.TemporaryDirectory() as temporary:
            summary, statuses, _ = self.direct_run(
                Path(temporary), config_value, cache, html=NO_MATCH_HTML
            )
            self.assertEqual(summary["attempted_pages"], 4)
            self.assertEqual(set(summary["attempted_sources"]), {"council_press", "ecb_press"})
            page_statuses = [
                item for item in statuses
                if str(item.get("id", "")).startswith("page:") and item["status"] == "ok"
            ]
            self.assertEqual(
                [item["source_id"] for item in page_statuses],
                ["council_press", "ecb_press", "council_press", "ecb_press"],
            )

    def test_deadline_stops_real_page_work_and_marks_remainder_deferred(self):
        clock = ManualClock()
        urls = [f"https://www.consilium.europa.eu/en/press/page-{index}/" for index in range(40)]

        def slow_fetch(url, **kwargs):
            clock.value += 2.0
            return fetched(NO_MATCH_HTML, url)

        with tempfile.TemporaryDirectory() as temporary:
            summary, statuses, _ = self.direct_run(
                Path(temporary),
                config(max_pages_per_run=2000),
                feed_cache(*(item(url) for url in urls)),
                clock=clock,
                fetcher=slow_fetch,
                budget_minutes=1,
            )
            self.assertEqual(summary["attempted_pages"], 30)
            self.assertEqual(summary["successful_pages"], 29)
            self.assertEqual(summary["deferred_pages"], 10)
            self.assertTrue(summary["budget_exhausted"])
            self.assertEqual(summary["status"], "incomplete")
            self.assertTrue(any(
                item["status"] == "incomplete" and "PARTIAL" in item["detail"]
                for item in statuses
            ))

    def test_failed_discovered_page_is_retried_from_inventory_without_rediscovery(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config_value = config(include_history=True, discover_article_links=True)
            cache = feed_cache(item())

            def fail_second(url, **kwargs):
                if url == SECOND_URL:
                    raise SourceFetchError("synthetic failure")
                pages = {URL: LINK_PAGE_HTML, THIRD_URL: NO_MATCH_HTML}
                return fetched(pages.get(url, NO_MATCH_HTML), url)

            first, _, storage = self.direct_run(
                root, config_value, cache, fetcher=fail_second, run_id="first-run"
            )
            self.assertEqual(first["failed_pages"], 1)
            self.assertEqual(first["retry_backlog_tasks"], 1)
            self.assertEqual(first["discovered_backlog_tasks"], 1)
            self.assertEqual(first["new_discovered_inventory_items"], 2)
            self.assertEqual(len(storage.all_feed_items()), 2)

            second, second_statuses, storage = self.direct_run(
                root,
                config_value,
                cache,
                html_by_url={URL: LINK_PAGE_HTML, SECOND_URL: PAGE_HTML, THIRD_URL: NO_MATCH_HTML},
                run_id="second-run",
            )
            attempted_urls = [
                item["url"] for item in second_statuses
                if str(item.get("id", "")).startswith("page:") and item.get("url")
            ]
            self.assertEqual(attempted_urls.count(SECOND_URL), 1)
            self.assertEqual(attempted_urls.count(THIRD_URL), 1)
            self.assertEqual(second["new_discovered_inventory_items"], 0)
            self.assertEqual(second["discovered_tasks"], 0)
            self.assertEqual(second["retry_backlog_tasks"], 0)
            self.assertEqual(len(storage.all_feed_items()), 2)

    def test_production_config_and_invalid_deep_scan_limits(self):
        production = load_config(ROOT / "config")
        self.assertTrue(production["settings"]["deep_scan"]["enabled"])
        self.assertEqual(production["settings"]["deep_scan"]["max_pages_per_run"], 2000)
        self.assertEqual(production["settings"]["deep_scan"]["history_max_urls"], 20000)
        self.assertTrue(production["settings"]["deep_scan"]["discover_article_links"])
        self.assertEqual(production["settings"]["deep_scan"]["min_seconds_between_host_fetches"], 1.0)
        self.assertEqual(production["settings"]["openalex"]["per_page"], 100)
        self.assertEqual(production["settings"]["openalex"]["max_pages"], 20)
        invalid = copy.deepcopy(production)
        invalid["settings"]["rotation"]["enabled"] = False
        with self.assertRaisesRegex(ValueError, "requires rotation.enabled"):
            validate_config(invalid)
        invalid = copy.deepcopy(production)
        invalid["settings"]["deep_scan"]["max_pages_per_run"] = 0
        with self.assertRaisesRegex(ValueError, "max_pages_per_run"):
            validate_config(invalid)
        invalid = copy.deepcopy(production)
        invalid["settings"]["deep_scan"]["min_text_characters"] = 10_000
        invalid["settings"]["deep_scan"]["max_text_characters"] = 1_000
        with self.assertRaisesRegex(ValueError, "smaller than"):
            validate_config(invalid)
        invalid = copy.deepcopy(production)
        invalid["settings"]["deep_scan"]["discover_article_links"] = "yes"
        with self.assertRaisesRegex(ValueError, "discover_article_links"):
            validate_config(invalid)
        invalid = copy.deepcopy(production)
        invalid["settings"]["deep_scan"]["include_history"] = False
        with self.assertRaisesRegex(ValueError, "requires include_history"):
            validate_config(invalid)
        invalid = copy.deepcopy(production)
        invalid["settings"]["deep_scan"]["min_seconds_between_host_fetches"] = -1
        with self.assertRaisesRegex(ValueError, "min_seconds_between_host_fetches"):
            validate_config(invalid)
        invalid = copy.deepcopy(production)
        invalid["settings"]["deep_scan"]["max_stored_backlog_tasks"] = 0
        with self.assertRaisesRegex(ValueError, "max_stored_backlog_tasks"):
            validate_config(invalid)

    def test_end_to_end_offline_run_accumulates_without_duplicates(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config_dir = root / "config"
            fixture_dir = root / "fixtures"
            data_dir = root / "data"
            output_dir = root / "output"
            write_json(config_dir / "settings.json", settings(include_history=False))
            write_json(config_dir / "sources.json", {"version": 1, "sources": [SOURCE]})
            write_json(config_dir / "queries.json", {"version": 1, "queries": [QUERY]})
            write_json(config_dir / "promotions.json", {"openalex_ids": []})
            fixture_dir.mkdir(parents=True)
            (fixture_dir / "council_press.xml").write_text(
                """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>Offline Council fixture</title>
<item><guid>council-page-fixture</guid><title>Council update</title>
<link>https://www.consilium.europa.eu/en/press/example-official-page/</link>
<pubDate>Wed, 30 Dec 2026 09:52:17 GMT</pubDate>
<description>Routine procedural update.</description></item>
</channel></rss>""",
                encoding="utf-8",
            )
            page_dir = fixture_dir / "pages"
            page_dir.mkdir()
            (page_dir / f"{sha256_text(URL)}.html").write_bytes(PAGE_HTML)

            first = run_pipeline(
                config_dir=config_dir,
                fixture_dir=fixture_dir,
                data_dir=data_dir,
                output_dir=output_dir,
                now=NOW,
                clock=lambda: 1.0,
            )
            self.assertEqual(first["status"], "complete")
            self.assertEqual(first["totals"]["new_findings"], 0)
            self.assertEqual(first["totals"]["new_review"], 1)
            self.assertEqual(first["totals"]["new_feed_item_versions"], 1)
            self.assertEqual(first["totals"]["all_feed_item_versions"], 1)
            inventory = read_jsonl(data_dir / "feed-items.jsonl")
            self.assertEqual(len(inventory), 1)
            self.assertEqual(inventory[0]["fields"]["summary"], "Routine procedural update.")
            self.assertEqual(first["deep_scan"]["successful_pages"], 1)
            self.assertEqual(first["deep_scan"]["body_only_candidates"], 1)
            self.assertIn("Official-page deep scan", (output_dir / "latest.md").read_text(encoding="utf-8"))

            second = run_pipeline(
                config_dir=config_dir,
                fixture_dir=fixture_dir,
                data_dir=data_dir,
                output_dir=output_dir,
                now=NOW,
                clock=lambda: 1.0,
            )
            self.assertEqual(second["status"], "complete")
            self.assertEqual(second["totals"]["new_review"], 0)
            self.assertEqual(second["totals"]["all_review"], 1)
            self.assertEqual(second["totals"]["new_feed_item_versions"], 0)
            self.assertEqual(second["totals"]["all_feed_item_versions"], 1)
            self.assertEqual(second["deep_scan"]["body_only_candidates"], 1)
            self.assertEqual(second["deep_scan"]["new_review_records"], 0)

            manifest = build_politics_brief(data_dir=data_dir, output_dir=output_dir, now=NOW)
            self.assertEqual(manifest["counts"]["review_records"], 1)
            text = (output_dir / BRIEF_NAME).read_text(encoding="utf-8")
            self.assertIn("page_candidate_review", text)
            self.assertIn("official_page_text", text)
            self.assertIn("Official HTML/XHTML page text was retrieved and automatically normalized", text)
            self.assertNotIn("**NOT SCANNED:** `deep_scan` [ok]", text)
            self.assertEqual(manifest["counts"]["feed_item_versions"], 1)
            self.assertEqual(manifest["counts"]["official_page_reading_quotes"], 1)
            self.assertEqual(manifest["latest_deep_scan"]["attempted_pages"], 1)
            self.assertIn("The Rule of Law Report was discussed by ministers.", text)
            self.assertEqual(len(read_jsonl(data_dir / "review.jsonl")), 1)

            docx_manifest = build_easy_read_docx(data_dir=data_dir, output_dir=output_dir, now=NOW)
            inspected = inspect_docx((output_dir / DOCX_NAME).read_bytes())
            self.assertIn("Official-page exact-phrase match held for review", inspected["text"])
            self.assertEqual(docx_manifest["counts"]["feed_item_versions"], 1)
            self.assertEqual(docx_manifest["counts"]["page_review_records"], 1)
            self.assertEqual(docx_manifest["latest_deep_scan"]["successful_pages"], 1)


if __name__ == "__main__":
    unittest.main()
