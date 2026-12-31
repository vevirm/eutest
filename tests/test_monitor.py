import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
import monitor as m
from verify import verify_record

class TestEvidence(unittest.TestCase):
    def setUp(self):
        self.topics=m.compile_topics({"Defence":["European Defence Fund","defence procurement"],"Budget":["state aid"],"Research":["Horizon Europe"]})

    def test_exact_quote_in_source(self):
        text=m.norm("An introduction. The European Defence Fund allocated €20 million in 2026. Other matters.")
        p=m.passages(text,self.topics)[0]
        self.assertEqual(p["quote"],text[p["start"]:p["end"]])
        self.assertIn("€20 million",p["quote"])
        self.assertEqual(p["quote_sha256"],m.sha(p["quote"]))
    def test_number_not_required(self):
        self.assertTrue(m.passages("The Council debated defence procurement.",self.topics))
    def test_body_without_title(self):
        args=SimpleNamespace(days=14)
        with tempfile.TemporaryDirectory() as d:
            monitor=m.Monitor(Path(d),args)
            meta={"id":"doc","title":"A report","url":"https://publications.europa.eu/example","date":monitor.today.isoformat(),"publisher":"EU","source":"cellar:preparatory"}
            monitor.record(meta,[("Cellar document body","The European Defence Fund has been approved for the next financial year.")],"hash","https://publications.europa.eu/example")
            self.assertEqual(len(monitor.new),1)
            self.assertIn("Security & defence",monitor.new[0]["body_or_excerpt_only_topics"])
            monitor.record(meta,[("Cellar document body","The European Defence Fund has been approved for the next financial year.")],"hash","https://publications.europa.eu/example")
            self.assertEqual(len(monitor.new),1)
    def test_word_boundary(self):
        self.assertFalse(m.passages("The horizon europeans examined.",self.topics))
    def test_abstract_missing_position(self):
        self.assertEqual(m.abstract({"a":[0],"b":[2]}),"")
        self.assertEqual(m.abstract({"b":[1],"a":[0]}),"a b")
    def test_abstract_excerpt_word_cap(self):
        t=" ".join(["intro"]*40+["European","Defence","Fund"]+["context"]*40)
        for p in m.passages(t,self.topics,word_cap=24):
            self.assertLessEqual(len(p["quote"].split()),24)
            self.assertIn("European Defence Fund",p["quote"])
            self.assertEqual(t[p["start"]:p["end"]],p["quote"])
    def test_allowlist(self):
        self.assertFalse(m.safe_url("https://publications.europa.eu.evil.test/",{"publications.europa.eu"}))
        self.assertFalse(m.safe_url("https://someone@publications.europa.eu/",{"publications.europa.eu"}))
        self.assertTrue(m.safe_url("https://publications.europa.eu/resource/cellar/x",{"publications.europa.eu"}))
    def test_commission_public_pdf(self):
        u="https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2892"
        self.assertTrue(m.commission_pdf(u).endswith("/ip_26_2892/IP_26_2892_EN.pdf"))
        self.assertIsNone(m.commission_pdf("https://example.com/commission/presscorner/detail/en/ip_26_2892"))
    def test_unsafe_resolution_identifier_rejected(self):
        with self.assertRaises(ValueError):m.resolution_query(["http://bad.example/x"])
    def test_dates(self):
        self.assertEqual(m.parsedate("23/11/2026"),"2026-11-23")
        self.assertEqual(m.parsedate("Fri, 18 Dec 2026 09:00:00 GMT"),"2026-12-18")
        self.assertIsNone(m.parsedate("not a date"))
    def test_rss_summary_and_verify(self):
        raw=b'<rss version="2.0"><channel><item><title>A policy report</title><link>https://publications.europa.eu/report</link><description>The Council proposed state aid.</description><pubDate>2026-12-31</pubDate></item></channel></rss>'
        item=m.feed_items(raw)[0]
        self.assertEqual(item["summary"],"The Council proposed state aid.")
        scope="official feed excerpt";text=item["summary"]
        p=m.passages(text,self.topics)[0]
        record={"document":item,"source_sha256":m.sha(raw),"fields":[{"scope":scope,"sha256":m.sha(text),"characters":len(text)}],"evidence":[{"field":scope,"field_sha256":m.sha(text),**p}]}
        self.assertEqual(verify_record(record,raw),1)
        record["evidence"][0]["quote"]="The Council approved state aid."
        with self.assertRaises(ValueError):verify_record(record,raw)
    def test_html_article_not_navigation(self):
        raw=b'<html><body><nav>State aid</nav><main><article><p>'+b'This was discussed. '*20+b'</p></article></main></body></html>'
        f=m.document_fields(raw,"text/html")
        self.assertNotIn("State aid",f[0][1])
    def test_challenge_page_rejected(self):
        raw=b'<html><main>Verify you are human. '+b'Please wait. '*50+b'</main></html>'
        with self.assertRaises(ValueError):m.document_fields(raw,"text/html")
    def test_spaqrl_publication_date(self):
        q=m.discovery_query("official_journal","2026-12-01","2027-01-01",100,200)
        self.assertIn("official-journal-act_date_publication",q)
        self.assertIn("OFFSET 200",q)
        self.assertIn("expression_uses_language",q)


class TestTimeBudget(unittest.TestCase):
    def test_deadline_and_phase_with_fake_clock(self):
        now=[100.0]
        b=m.ScanBudget(1200,clock=lambda:now[0])
        self.assertEqual(b.remaining(),1140)
        b.phase(100)
        now[0]+=95
        self.assertEqual(b.remaining(),5)
        with self.assertRaises(m.BudgetExpired):b.check(5)
        b.phase()
        self.assertEqual(b.remaining(),1045)
        now[0]+=1045
        with self.assertRaises(m.BudgetExpired):b.check()

    def test_productive_batch_scheduler_goes_past_old_caps(self):
        from unittest.mock import Mock
        with tempfile.TemporaryDirectory() as d:
            args=SimpleNamespace(days=30,budget_minutes=20,max_feed_pages=1000,max_cellar_docs=1000)
            scanner=m.Monitor(Path(d),args)
            now=[0.0]
            scanner.budget=m.ScanBudget(1200,clock=lambda:now[0])
            feed=[f"feed-{n}" for n in range(200)]
            cellar=[f"cellar-{n}" for n in range(200)]
            scanner.state["feed_pending"]={x:{} for x in feed}
            scanner.state["pending"]={x:{} for x in cellar}
            scanner.feed_queue=lambda:feed
            scanner.cellar_queue=lambda:cellar
            scanner.save_state=Mock()
            scanner.report=Mock()
            tried=[]
            def process(batch,queue):
                now[0]+=50
                tried.extend(batch)
                for x in batch:queue.pop(x)
                return {"attempted":len(batch),"read":len(batch),"failed":0,"deferred":0,"failures":[]}
            scanner.read_feed_batch=lambda batch:process(batch,scanner.state["feed_pending"])
            scanner.read_cellar_batch=lambda batch:process(batch,scanner.state["pending"])
            with __import__("contextlib").redirect_stdout(__import__("io").StringIO()):scanner.scan_bodies()
            self.assertGreater(sum(x.startswith("feed-") for x in tried),45)
            self.assertGreater(sum(x.startswith("cellar-") for x in tried),40)
            self.assertEqual(len(tried),len(set(tried)))
            self.assertEqual(scanner.stop_reason,"time_budget")
            self.assertGreater(len(scanner.state["pending"]),0)
            self.assertGreater(scanner.save_state.call_count,1)
    def test_early_exit_when_no_eligible_body_work(self):
        from unittest.mock import Mock
        with tempfile.TemporaryDirectory() as d:
            scanner=m.Monitor(Path(d),SimpleNamespace(days=30,budget_minutes=20,max_feed_pages=1000,max_cellar_docs=1000))
            scanner.read_feed_batch=Mock()
            scanner.read_cellar_batch=Mock()
            scanner.scan_bodies()
            scanner.read_feed_batch.assert_not_called()
            scanner.read_cellar_batch.assert_not_called()
            self.assertEqual(scanner.stop_reason,"eligible_body_work_attempted")

if __name__=="__main__":unittest.main()
