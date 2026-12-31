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

if __name__=="__main__":unittest.main()
