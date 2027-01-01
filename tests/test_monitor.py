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

class TestExpandedDiscovery(unittest.TestCase):
    def test_exact_general_publications_query(self):
        from evidence_register import citation_for_cellar
        q=m.discovery_query("general_publications","2026-12-01","2027-01-01",100,0)
        self.assertIn("cdm:publication_general",q)
        self.assertIn("cdm:work_date_document",q)
        self.assertNotIn("cdm:act_preparatory",q)
        d={"work_uri":"http://publications.europa.eu/resource/cellar/001ef860-fec8-11f1-ac06-01aa75ed71a1","url":"https://publications.europa.eu/resource/cellar/001ef860-fec8-11f1-ac06-01aa75ed71a1","source":"cellar:general_publications","title":"A study","date":"2026-12-23","date_kind":"document date"}
        b=citation_for_cellar(d,[])
        self.assertEqual(b["kind"],"EU general publication (Cellar)")
        self.assertEqual(b["date"],d["date"])

    def test_config_venue_allowlist_and_feeds(self):
        journals=m.load_config("journals.json");feeds=m.load_config("feeds.json");queries=m.load_config("research_queries.json")
        self.assertEqual(len(journals),len({j["id"] for j in journals}))
        self.assertGreaterEqual(len(journals),69)
        self.assertGreaterEqual(len(feeds),35)
        self.assertEqual(len(feeds),len({f["id"] for f in feeds}))
        self.assertTrue(all(set(q["journal_ids"])<={j["id"] for j in journals} for q in queries.values()))
        self.assertTrue(all(m.safe_url(f["url"],{m.urlsplit(f["url"]).hostname}) for f in feeds))

    def test_existing_v3_state_preserved(self):
        from evidence_register import POLICY
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);data=root/"data";data.mkdir()
            (data/"state.json").write_text(json.dumps({"schema":POLICY,"seen":{"existing":"old-run"},"docs":{"a":"v1"},"pending":{}}))
            scanner=m.Monitor(root,SimpleNamespace(days=14,budget_minutes=20))
            self.assertEqual(scanner.state["seen"],{"existing":"old-run"})
            self.assertEqual(scanner.state["docs"],{"a":"v1"})
            self.assertEqual(scanner.state["discovery_backfill"],{})

    def test_backfill_intervals_and_no_repeat(self):
        import datetime as dt
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as d:
            args=SimpleNamespace(days=14,preparatory_days=14,research_days=21,budget_minutes=20,max_cellar_docs=1000,max_feed_pages=1000)
            scanner=m.Monitor(Path(d),args);scanner.today=dt.date(2026,12,31)
            plan=scanner.backfill_plan()
            for family,_,a,b in plan:
                self.assertLessEqual(a,b)
                if family=="cellar":self.assertLess(a,b)
                cutoff=scanner.today-dt.timedelta(days=14 if family=="cellar" else 21)
                self.assertLessEqual(dt.date.fromisoformat(b),cutoff)
            now=[0.0]
            scanner.budget=m.ScanBudget(1200,clock=lambda:now[0])
            visits=[]
            def collect(*,window,stage,**kw):
                visits.append((window,stage))
                scanner.report("test:"+stage,"ok")
                now[0]+=20
            def bodies():
                now[0]+=20
                scanner.stop_reason="eligible_body_work_attempted"
            scanner.discover_cellar=collect;scanner.openalex=collect;scanner.scan_bodies=bodies
            scanner.stop_reason="eligible_body_work_attempted"
            with patch.dict("os.environ",{"OPENALEX_API_KEY":"mock-only"}):
                scanner.backfill()
                self.assertGreater(len(visits),8)
                self.assertLess(len(visits),len(plan))
                self.assertEqual(scanner.stop_reason,"productive_discovery_deferred")
                for _ in range(3):
                    scanner.stop_reason="eligible_body_work_attempted"
                    scanner.budget=m.ScanBudget(1200,clock=lambda:now[0])
                    scanner.backfill()
                self.assertEqual(len(visits),len(plan))
                self.assertEqual(len(set(visits)),len(plan))
                self.assertEqual(scanner.stop_reason,"configured_discovery_attempted")

    def test_failed_items_not_repeated_within_run(self):
        with tempfile.TemporaryDirectory() as d:
            scanner=m.Monitor(Path(d),SimpleNamespace(days=14,budget_minutes=20))
            scanner.state["feed_pending"]={"https://example.test":{"meta":{"title":"A report"},"hosts":["example.test"],"version":"v"}}
            scanner.state["pending"]={"cellar:x":{"meta":{"id":"cellar:x","title":"A report","date":"2026-12-31"}}}
            scanner.body_feed_attempted.add("https://example.test")
            scanner.body_cellar_attempted.add("cellar:x")
            self.assertEqual(scanner.feed_queue(),[])
            self.assertEqual(scanner.cellar_queue(),[])
            self.assertEqual(len(scanner.state["pending"]),1)

    def test_single_work_resolution_retries_and_exact_provenance(self):
        from unittest.mock import patch,Mock
        with tempfile.TemporaryDirectory() as d:
            scanner=m.Monitor(Path(d),SimpleNamespace(days=14,budget_minutes=20))
            works=["http://publications.europa.eu/resource/cellar/001ef860-fec8-11f1-ac06-01aa75ed71a1","http://publications.europa.eu/resource/cellar/37755a66-fe81-11f1-b38b-01aa75ed71a1"]
            tasks=[]
            for w in works:
                meta={"work_uri":w,"id":"cellar:"+w.rsplit("/",1)[1],"url":w.replace("http://","https://"),"source":"cellar:general_publications","title":"A report","date":"2026-12-23","date_kind":"document date","bibliography_refs":{"catalogue":{"sha256":"a"*64,"url":"test"}}}
                task={"meta":meta,"version":"test"};tasks.append(task);scanner.state["pending"][meta["id"]]=task
            def item(w):
                return {"work":{"value":w},"item":{"value":w+".0001.01/DOC_1"},"format":{"value":"pdf"}}
            bib=[{"work":{"value":w},"agent":{"value":"http://publications.europa.eu/resource/authority/corporate-body/COM"},"agentLabel":{"value":"European Commission"}} for w in works]
            replies=[([item(works[0])],"b"*64,"batch"),(bib,"c"*64,"bib"),([item(works[1])],"d"*64,"single")]
            scanner.client.get=Mock(side_effect=lambda url,*a,**kw:(b"%PDF-x","application/pdf","e"*64,url))
            scanner.record=Mock()
            with patch.object(m,"sparql",side_effect=replies) as sp,patch.object(m,"document_fields",return_value=[("PDF page 1","The Council approved state aid for the industrial project.")]):
                result=scanner.read_cellar_batch(tasks)
            self.assertEqual(result["read"],2)
            self.assertEqual(sp.call_count,3)
            self.assertEqual(tasks[0]["meta"]["bibliography_refs"]["resolution"]["sha256"],"b"*64)
            self.assertEqual(tasks[1]["meta"]["bibliography_refs"]["resolution"]["sha256"],"d"*64)

class TestRetrievalRecovery(unittest.TestCase):
    def test_formats_and_identity(self):
        work="http://publications.europa.eu/resource/cellar/001ef860-fec8-11f1-ac06-01aa75ed71a1"
        row=lambda w,item,fmt:{"work":{"value":w},"item":{"value":item},"format":{"value":fmt}}
        good=work+".0001.01/DOC_1"
        self.assertEqual(m.candidate_items([row(work,good,"http://example.test/format/PDFA3"),row(work,"https://evil.test/file","pdf"),row(work,good,"rdf")],work),[(1,good,"pdfa3")])
        q=m.resolution_query([work],alternate=True)
        self.assertIn("^cdm:work_has_expression",q)
        self.assertIn("cdm:expression_uses_language",q)
        with self.assertRaises(ValueError):m.exact_item_fields(b"<html><body>Not PDF</body></html>","text/html","pdf")

    def test_docx_exact_blocks_and_zip_rejection(self):
        import io,zipfile
        body="The Council approved additional state aid for the industrial project in December."
        raw=io.BytesIO()
        with zipfile.ZipFile(raw,"w") as z:
            z.writestr("[Content_Types].xml","<Types/>")
            z.writestr("word/document.xml",'<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'+('<w:p><w:r><w:t>'+body+'</w:t></w:r></w:p>')*3+'</w:body></w:document>')
        fields=m.exact_item_fields(raw.getvalue(),"application/octet-stream","docx")
        self.assertEqual(fields[0],("DOCX paragraph 1",body))
        self.assertEqual(len(fields),3)
        with self.assertRaises(ValueError):m.docx_fields(b"PK\x03\x04invalid")

    def test_formex_leaf_and_reject_metadata(self):
        body="The Council approved additional state aid for the industrial project in December."
        raw=("<ACT>"+("<ALINEA>"+body+"</ALINEA>")*3+"</ACT>").encode()
        self.assertEqual(m.exact_item_fields(raw,"application/xml","fmx4")[0],("Formex text block 1",body))
        with self.assertRaises(ValueError):m.exact_item_fields(raw.replace(b"ACT",b"RDF"),"application/xml","fmx4")

    def test_large_pdf_bounded_pages_not_discarded(self):
        from unittest.mock import patch,Mock
        page=Mock();page.extract_text.return_value="A sufficiently long exact source page with no fabricated words. "*5
        reader=Mock();reader.is_encrypted=False;reader.pages=[page]*196
        with patch.object(m,"PdfReader",return_value=reader):
            self.assertRaisesRegex(ValueError,"180-page cap",m.document_fields,b"%PDF-","application/pdf")
            fields=m.exact_item_fields(b"%PDF-","application/pdf","pdf")
        self.assertEqual(len(fields),180)
        self.assertEqual(fields[-1][0],"PDF page 180")

    def test_required_agent_query_not_optional(self):
        work="http://publications.europa.eu/resource/cellar/001ef860-fec8-11f1-ac06-01aa75ed71a1"
        query=m.cellar_bibliography_query([work],require_agent=True)
        self.assertIn("?work cdm:work_created_by_agent ?agent .",query)
        self.assertNotIn("OPTIONAL { ?work cdm:work_created_by_agent",query)

    def test_body_slice_reserves_productive_time(self):
        from unittest.mock import Mock
        with tempfile.TemporaryDirectory() as d:
            scanner=m.Monitor(Path(d),SimpleNamespace(days=14,budget_minutes=20))
            now=[0.0];scanner.budget=m.ScanBudget(1200,clock=lambda:now[0])
            def consume():
                now[0]+=scanner.budget.remaining();scanner.stop_reason="time_budget"
            scanner.scan_bodies=Mock(side_effect=consume)
            scanner.scan_body_slice(0.55,600)
            self.assertEqual(scanner.stop_reason,"body_phase_deferred")
            self.assertGreater(scanner.budget.remaining(),500)

    def test_backoff_persists_without_removing_queue(self):
        with tempfile.TemporaryDirectory() as d:
            scanner=m.Monitor(Path(d),SimpleNamespace(days=14,budget_minutes=20))
            url="https://example.test/item"
            scanner.state["feed_pending"][url]={"meta":{"title":"A report"},"hosts":["example.test"],"version":"v"}
            scanner.defer_failed("feed_retry_after",url,"FetchError: HTTP 403")
            self.assertEqual(scanner.feed_queue(),[])
            self.assertIn(url,scanner.state["feed_pending"])
            scanner.save_state()
            self.assertIn(url,m.Monitor(Path(d),SimpleNamespace(days=14,budget_minutes=20)).state["feed_retry_after"])

    def test_expired_current_query_split_not_repeat(self):
        from unittest.mock import Mock
        with tempfile.TemporaryDirectory() as d:
            scanner=m.Monitor(Path(d),SimpleNamespace(days=14,budget_minutes=20))
            scanner.status=[{"source":"cellar:official_journal","status":"error","stage":"current","window_start":"2026-12-18","window_end_exclusive":"2027-01-02"}]
            scanner.discover_cellar=Mock();scanner.scan_bodies=Mock()
            scanner.retry_current_cellar()
            windows=[call.kwargs["window"] for call in scanner.discover_cellar.call_args_list]
            self.assertEqual(len(windows),8)
            self.assertEqual(len(set(windows)),8)
            self.assertEqual(windows[0][1],"2027-01-02")
            self.assertEqual(windows[-1][0],"2026-12-18")
            scanner.scan_bodies.assert_called_once()

if __name__=="__main__":unittest.main()
