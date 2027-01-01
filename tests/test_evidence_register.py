import gzip
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
import monitor as m
from evidence_register import (POLICY,Register,statement_candidates,citation_for_feed,
    citation_for_openalex,citation_for_cellar,iter_jsonl)
from audit_register import audit

class TestStrictRegister(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.scan=m.Monitor(self.root,SimpleNamespace(days=14,budget_minutes=20))
        self.raw=b'<rss version="2.0"><channel><item><title>A policy report</title><link>https://www.consilium.europa.eu/example</link><description>The Council approved additional state aid for the European industrial project in December.</description><pubDate>2026-12-30</pubDate></item></channel></rss>'
        self.item=m.feed_items(self.raw)[0]
        self.hash=m.sha(self.raw)
        (self.scan.client.snapshots/(self.hash+'.gz')).write_bytes(gzip.compress(self.raw))
        self.meta={"id":"feed:"+self.item["url"],"url":self.item["url"],"title":self.item["title"],"date":self.item["date"],"date_kind":"feed date","source":"council_press","publisher":"Council of the European Union"}
        self.meta["bibliography"]=citation_for_feed(self.item,self.meta["publisher"],self.meta["source"])
        self.meta["bibliography_refs"]={"catalogue":{"sha256":self.hash,"url":"https://www.consilium.europa.eu/en/rss/pressreleases.ashx"}}

    def write_record(self):
        self.scan.record(self.meta,[("official feed title",self.item["title"]),("official feed excerpt",self.item["summary"])],self.hash,self.meta["bibliography_refs"]["catalogue"]["url"])

    def test_exact_quote_with_bibliography_and_reaudit(self):
        self.write_record()
        rows=list(iter_jsonl(self.scan.register.facts))
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["statement"],self.item["summary"])
        self.assertEqual(rows[0]["bibliography"]["issuing_source"],"Council of the European Union")
        self.assertEqual(rows[0]["bibliography"]["date_kind"],"pubDate")
        self.assertEqual(rows[0]["assertion_status"],"source statement; not independent fact-check")
        self.scan.finish()
        self.assertEqual(audit(self.root),1)

    def test_compressed_ledger_roundtrip_and_next_scan(self):
        self.write_record()
        original=self.scan.register.facts.read_bytes()
        evidence=self.scan.evidence_file.read_bytes()
        self.scan.finish()
        packed=self.root/"data"/"facts.jsonl.gz"
        self.assertFalse(self.scan.register.facts.exists())
        self.assertEqual(gzip.decompress(packed.read_bytes()),original)
        self.assertEqual(gzip.decompress((self.root/"data"/(self.scan.evidence_file.name+".gz")).read_bytes()),evidence)
        self.assertEqual(audit(self.root),1)
        another=m.Monitor(self.root,SimpleNamespace(days=14,budget_minutes=20))
        another.run_id="20500101T010000Z"  # separate fixture run; no live date assumptions
        second=self.raw.replace(b"additional state aid for the European industrial project in December",b"new state aid for the industrial transition in January")
        item=m.feed_items(second)[0];h=m.sha(second)
        (another.client.snapshots/(h+".gz")).write_bytes(gzip.compress(second))
        meta=dict(self.meta);meta["bibliography"]=citation_for_feed(item,meta["publisher"],meta["source"])
        meta["bibliography_refs"]={"catalogue":{"sha256":h,"url":self.meta["bibliography_refs"]["catalogue"]["url"]}}
        another.record(meta,[("official feed title",item["title"]),("official feed excerpt",item["summary"])],h,meta["bibliography_refs"]["catalogue"]["url"])
        another.finish()
        self.assertTrue(gzip.decompress(packed.read_bytes()).startswith(original))
        self.assertEqual(len(list(iter_jsonl(packed))),2)
        self.assertEqual(audit(self.root),1)
        compressed=packed.read_bytes()
        third=m.Monitor(self.root,SimpleNamespace(days=14,budget_minutes=20))
        third.run_id="20500101T070000Z";third.finish()
        self.assertEqual(packed.read_bytes(),compressed)
        self.assertEqual(audit(self.root),0)

    def test_conflicting_plain_and_compressed_ledgers_are_not_overwritten(self):
        self.write_record();self.scan.finish()
        packed=self.root/"data"/"facts.jsonl.gz";before=packed.read_bytes()
        self.scan.register.facts.write_bytes(b"not the previous ledger")
        with self.assertRaisesRegex(ValueError,"conflicting compressed and plain ledgers"):
            m.Monitor(self.root,SimpleNamespace(days=14,budget_minutes=20))
        self.assertEqual(packed.read_bytes(),before)
        self.assertEqual(self.scan.register.facts.read_bytes(),b"not the previous ledger")

    def test_gzip_payload_tampering_blocks_audit(self):
        self.write_record();self.scan.finish()
        packed=self.root/"data"/"facts.jsonl.gz"
        packed.write_bytes(gzip.compress(gzip.decompress(packed.read_bytes())+b"\n"))
        with self.assertRaisesRegex(ValueError,"incorrect compressed ledger|compressed ledger payload changed"):
            audit(self.root)

    def test_altered_author_or_title_is_withheld(self):
        self.meta["bibliography"]["title"]="Different title"
        self.write_record()
        self.assertFalse(list(iter_jsonl(self.scan.register.facts)))
        self.assertEqual(self.scan.register.stats["withheld_records"],1)

    def test_altered_raw_response_is_withheld(self):
        (self.scan.client.snapshots/(self.hash+".gz")).write_bytes(gzip.compress(self.raw+b" "))
        self.write_record()
        self.assertFalse(list(iter_jsonl(self.scan.register.facts)))

    def test_duplicate_statement_not_accumulated_twice(self):
        self.write_record()
        another=m.Monitor(self.root,SimpleNamespace(days=14,budget_minutes=20))
        another.record(self.meta,[("official feed excerpt",self.item["summary"])],self.hash,self.meta["bibliography_refs"]["catalogue"]["url"])
        self.assertEqual(len(list(iter_jsonl(another.register.facts))),1)

    def test_fragment_and_pronoun_withheld(self):
        topics=m.compile_topics({"Industry":["state aid"]})
        for q in ["state aid was approved by the Council with conditions", "It approved state aid for the industry in the coming year.", "The Council discussed state aid."]:
            self.assertFalse(statement_candidates(q,topics))

    def test_research_sentence_word_cap(self):
        topics=m.compile_topics({"Industry":["state aid"]})
        q="The authors found that state aid increased investment in smaller industrial firms."
        self.assertTrue(statement_candidates(q,topics,research=True))
        self.assertFalse(statement_candidates("The authors found that state aid "+("was discussed by respondents in the context of many different policies "*3)+".",topics,research=True))

    def test_openalex_metadata_is_not_filled_by_guess(self):
        row={"id":"https://openalex.org/W123","title":"A study","publication_date":"2026-12-01",
             "publication_date_precision":"month","type":"article","doi":None,"authorships":[{"raw_author_name":"A. Example","author":{"display_name":"Alice Example"}}],
             "biblio":{"volume":"3","issue":None,"first_page":"4","last_page":"9"},
             "primary_location":{"source":{"display_name":"Example Journal","issn_l":"1234-5678"}}}
        b=citation_for_openalex(row)
        self.assertEqual(b["authors"][0]["name_as_supplied"],"A. Example")
        self.assertEqual(b["date_precision"],"month")
        self.assertIsNone(b["issue"])
        self.assertIsNone(b["doi"])

    def test_no_legacy_state_import(self):
        (self.root/"data"/"state.json").write_text(json.dumps({"seen":{},"docs":{},"pending":{}}))
        with self.assertRaises(ValueError):m.Monitor(self.root,SimpleNamespace(days=14,budget_minutes=20))

    def test_cellar_agent_is_direct_binding(self):
        d={"work_uri":"http://publications.europa.eu/resource/cellar/71da5a1a-04ba-11f2-ac06-01aa75ed71a1","url":"https://publications.europa.eu/resource/cellar/71da5a1a-04ba-11f2-ac06-01aa75ed71a1","source":"cellar:official_journal","title":"Regulation","date":"2026-12-31","date_kind":"OJ publication date"}
        row={"work":{"value":d["work_uri"]},"agent":{"value":"http://publications.europa.eu/resource/authority/corporate-body/COM"},"agentLabel":{"value":"European Commission"},"docDate":{"value":"2026-12-16"}}
        b=citation_for_cellar(d,[row])
        self.assertEqual(b["issuing_agents"][0]["label"],"European Commission")
        self.assertEqual(b["document_dates"],["2026-12-16"])
        self.assertEqual(b["date"],"2026-12-31")
        self.assertNotEqual(b["repository"],b["issuing_agents"][0]["label"])

class TestNewCellarFormatAudit(unittest.TestCase):
    def test_formex_captured_item_replayed_and_mismatch_withheld(self):
        from evidence_register import citation_for_cellar
        from verify import verify_record
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);scan=m.Monitor(root,SimpleNamespace(days=14,budget_minutes=20))
            work="http://publications.europa.eu/resource/cellar/001ef860-fec8-11f1-ac06-01aa75ed71a1"
            item=work+".0001.01/DOC_1"; direct=item.replace("http://","https://",1)
            row=lambda **kw:{k:{"value":v} for k,v in kw.items()}
            catalogue=[row(work=work,date="2026-12-30",title="A policy report",celex="32026R0001")]
            agents=[row(work=work,agent="http://publications.europa.eu/resource/authority/corporate-body/CONSIL",agentLabel="Council of the European Union")]
            resolution=[row(work=work,format="fmx4",item=item)]
            def snapshot(raw):
                h=m.sha(raw);(scan.client.snapshots/(h+".gz")).write_bytes(gzip.compress(raw));return h
            def ref(rows):
                return {"sha256":snapshot(json.dumps({"results":{"bindings":rows}}).encode()),"url":"https://publications.europa.eu/webapi/rdf/sparql"}
            meta={"id":"cellar:"+work.split("/")[-1],"url":work.replace("http://","https://",1),"work_uri":work,"source":"cellar:official_journal","title":"A policy report","date":"2026-12-30","date_kind":"OJ publication date","celex":"32026R0001","resolved_item_url":direct,"resolved_format":"fmx4"}
            meta["bibliography"]=citation_for_cellar(meta,agents)
            meta["bibliography_refs"]={"catalogue":ref(catalogue),"agents":ref(agents),"resolution":ref(resolution)}
            sentence="The Council approved additional state aid for the industrial project in December."
            raw=("<ACT>"+("<ALINEA>"+sentence+"</ALINEA>")*3+"</ACT>").encode();h=snapshot(raw)
            scan.record(meta,m.exact_item_fields(raw,"application/xml","fmx4"),h,direct)
            self.assertEqual(len(list(iter_jsonl(scan.register.facts))),1)
            scan.finish();self.assertEqual(audit(root),1)
            from evidence_register import validate_bibliography
            record=scan.new[0];record["document"]["resolved_format"]="docx"
            with self.assertRaisesRegex(ValueError,"format not proven"):
                validate_bibliography(record,scan.client.snapshots)

if __name__=="__main__":unittest.main()
