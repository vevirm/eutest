"""EU evidence-preserving monitor. No model calls, no inferred facts."""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import gzip
import hashlib
import io
import json
import os
import re
import time
import threading
from collections import Counter
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit, urlunsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler
from lxml import etree, html
from pypdf import PdfReader
from evidence_register import (POLICY, Register, statement_candidates, pick_statements,
    citation_for_feed, citation_for_openalex, citation_for_cellar)

ROOT = Path(__file__).resolve().parent
CELLAR = "https://publications.europa.eu/webapi/rdf/sparql"
CDM = "http://publications.europa.eu/ontology/cdm#"
WORK_RE = re.compile(r"https?://publications\.europa\.eu/resource/cellar/[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$", re.I)
ITEM_RE = re.compile(r"https?://publications\.europa\.eu/resource/cellar/[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\.\d+\.\d+/DOC_\d+$", re.I)
BLOCK = re.compile(r"access denied|verify (?:that )?you are human|enable javascript|request blocked|attention required|checking your browser|captcha|temporary unavailability of services", re.I)
EU_CONTEXT = re.compile(r"(?<!\w)(?:European Union|European|Europe|EU|euro area|eurozone|Horizon Europe|ECB|European Commission)(?!\w)",re.I)
SELECT = "id,doi,title,publication_date,type,language,primary_location,abstract_inverted_index,is_retracted,open_access,best_oa_location,authorships,biblio,publication_date_precision"
UA = "EU-Evidence-Preserving-Monitor/3.1 (public document retrieval)"
MAX_BYTES = 20_000_000
SUPPORTED_FORMATS={"xhtml","html","pdf","pdfa1a","pdfa1b","pdfa2a","pdfa2b","pdfx"}


def load_config(name):
    return json.loads((ROOT / "config" / name).read_text())


def sha(value):
    return hashlib.sha256(value.encode() if isinstance(value, str) else value).hexdigest()


def norm(text):
    return re.sub(r"\s+", " ", text or "").strip()


def timestamp():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def parsedate(raw):
    if not raw:
        return None
    try:
        return dt.date.fromisoformat(raw[:10]).isoformat()
    except ValueError:
        pass
    try:
        return parsedate_to_datetime(raw).date().isoformat()
    except (ValueError, TypeError, OverflowError):
        pass
    for fmt in ("%d/%m/%Y", "%d-%m-%Y"):
        try:
            return dt.datetime.strptime(raw, fmt).date().isoformat()
        except ValueError:
            pass
    return None


def safe_url(url, hosts):
    try:
        p = urlsplit(url)
        return p.scheme == "https" and p.hostname in hosts and not p.username and not p.password and p.port in (None, 443)
    except ValueError:
        return False


class SafeRedirect(HTTPRedirectHandler):
    def __init__(self, hosts):
        self.hosts = hosts

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not safe_url(newurl, self.hosts):
            raise ValueError("redirect outside source allowlist")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class FetchError(Exception):
    pass


class BudgetExpired(Exception):
    """No more network/body work should start in this phase."""


class ScanBudget:
    def __init__(self, seconds, *, clock=time.monotonic):
        self.clock=clock
        self.started=clock()
        self.total=float(seconds)
        # Keep a small reserve to persist the queue and build the output.
        self.reserve=min(60.0, self.total*0.1)
        self.deadline=self.started+self.total-self.reserve
        self.phase_deadline=self.deadline

    def remaining(self):
        return max(0.0,min(self.deadline,self.phase_deadline)-self.clock())

    def elapsed(self):
        return max(0.0,self.clock()-self.started)

    def check(self, minimum=0):
        if self.remaining()<=minimum:
            raise BudgetExpired("scan time budget reached")

    def phase(self, seconds=None):
        self.phase_deadline=self.deadline if seconds is None else min(self.deadline,self.clock()+seconds)


class Client:
    def __init__(self, snapshots, budget=None):
        self.snapshots = snapshots
        snapshots.mkdir(parents=True, exist_ok=True)
        self.budget = budget
        self.lock=threading.Lock()
        self.next_request={}
        self.cooldown={}
        self.requests=0

    def wait_for_host(self, host):
        # Pace requests per host across workers and respect rate-limit backoffs.
        # This is not a delay to pad the runtime.
        with self.lock:
            now=time.monotonic()
            if now<self.cooldown.get(host,0):
                raise FetchError("host rate limited; deferred")
            due=max(now,self.next_request.get(host,0))
            self.next_request[host]=due+0.35
        delay=max(0,due-time.monotonic())
        if self.budget:self.budget.check(delay+0.1)
        if delay:time.sleep(delay)
        with self.lock:
            if time.monotonic()<self.cooldown.get(host,0):
                raise FetchError("host rate limited; deferred")

    def get(self, url, hosts, accept="*/*", max_bytes=MAX_BYTES, snapshot=True, secret=None):
        if not safe_url(url, hosts):
            raise FetchError("URL outside source allowlist")
        opener = build_opener(SafeRedirect(hosts))
        host=urlsplit(url).hostname
        for attempt in range(2):
            if self.budget:self.budget.check(0.1)
            self.wait_for_host(host)
            timeout=20 if self.budget is None else max(0.1,min(20,self.budget.remaining()))
            try:
                with self.lock:self.requests+=1
                with opener.open(Request(url, headers={"User-Agent": UA, "Accept": accept}), timeout=timeout) as r:
                    final = r.geturl()
                    if not safe_url(final, hosts):
                        raise FetchError("final URL outside source allowlist")
                    chunks=[];size=0
                    while True:
                        if self.budget:self.budget.check()
                        chunk=r.read(min(65536,max_bytes+1-size))
                        if not chunk:break
                        size+=len(chunk)
                        if size>max_bytes:raise FetchError("response exceeds byte cap")
                        chunks.append(chunk)
                    raw=b"".join(chunks)
                    ctype = r.headers.get("Content-Type", "")
                    if not raw:
                        raise FetchError("empty response")
                    if secret and secret.encode() in raw:
                        raise FetchError("response reflects secret; refused to store")
                    digest = sha(raw)
                    if snapshot:
                        path = self.snapshots / (digest + ".gz")
                        # Serialize writes for the same digest, including duplicate feeds.
                        with self.lock:
                            if not path.exists():
                                tmp=path.with_suffix(".tmp")
                                tmp.write_bytes(gzip.compress(raw, mtime=0))
                                tmp.replace(path)
                    return raw, ctype, digest, final
            except HTTPError as e:
                if e.code==429:
                    try:
                        delay=max(60,float(e.headers.get("Retry-After","120")))
                    except (ValueError,TypeError):
                        try:delay=max(60,parsedate_to_datetime(e.headers["Retry-After"]).timestamp()-time.time())
                        except Exception:delay=120
                    with self.lock:self.cooldown[host]=time.monotonic()+delay
                    raise FetchError("HTTP 429; host deferred") from None
                if e.code in (502,503,504) and attempt==0:
                    if self.budget:self.budget.check(2.1)
                    time.sleep(2)
                    continue
                raise FetchError(f"HTTP {e.code}") from None
            except (URLError, TimeoutError, ValueError, OSError) as e:
                if self.budget:self.budget.check(0.1)
                if attempt:
                    raise FetchError(type(e).__name__) from None
        raise FetchError("request failed")


def element_text(el):
    """Preserve text order; remove known non-content markup; whitespace only."""
    for node in el.xpath(".//*[local-name()='script' or local-name()='style' or local-name()='nav' or local-name()='footer' or local-name()='header' or local-name()='aside' or local-name()='noscript']"):
        parent = node.getparent()
        if parent is not None:
            parent.remove(node)
    return norm(" ".join(el.itertext()))


def clean_fragment(value):
    if not value:
        return ""
    if "<" in value and ">" in value:
        try:
            return element_text(html.fragment_fromstring(value, create_parent="div"))
        except (etree.Error, ValueError):
            return norm(value)
    return norm(value)


def get_field(item, *names):
    for name in names:
        for el in item:
            if etree.QName(el).localname.lower() == name.lower():
                if el.text:
                    return el.text
                if len(el):
                    return " ".join(el.itertext())
    return ""


def feed_items(raw):
    xml = etree.fromstring(raw, parser=etree.XMLParser(resolve_entities=False, no_network=True, recover=False))
    if etree.QName(xml).localname.lower() not in ("rss", "feed", "rdf"):
        raise ValueError("not RSS/Atom")
    result = []
    for item in xml.xpath("//*[local-name()='item' or local-name()='entry']"):
        link = get_field(item, "link").strip()
        if not link:
            options = item.xpath("./*[local-name()='link'][@href]")
            link = next((e.get("href") for e in options if e.get("rel", "alternate") == "alternate"), "")
        title = clean_fragment(get_field(item, "title"))
        summary = clean_fragment(get_field(item, "description", "summary", "encoded", "content"))
        date_field = next((name for name in ("pubDate", "published", "date", "updated") if get_field(item,name)),None)
        date_raw = get_field(item,date_field) if date_field else ""
        author = clean_fragment(get_field(item,"creator","author"))
        if link and (title or summary):
            result.append(dict(url=link, title=title, summary=summary, date=parsedate(date_raw), date_raw=date_raw, date_field=date_field, author=author))
    return result


def document_fields(raw, ctype, *, cellar=False):
    if raw.startswith(b"%PDF-"):
        reader = PdfReader(io.BytesIO(raw))
        if reader.is_encrypted:
            raise ValueError("encrypted PDF")
        if len(reader.pages) > 180:
            raise ValueError("PDF exceeds 180-page cap")
        result = []
        for i, page in enumerate(reader.pages):
            t = norm(page.extract_text() or "")
            if t:
                result.append((f"PDF page {i+1}", t))
        if sum(len(t) for _, t in result) < 200:
            raise ValueError("PDF has no sufficient extractable text; OCR not performed")
        return result
    if "html" not in ctype and b"<html" not in raw[:2000].lower():
        raise ValueError("not a supported HTML or PDF document")
    parser = html.HTMLParser(no_network=True, recover=True)
    tree = html.fromstring(raw, parser=parser)
    if cellar:
        candidates = tree.xpath("//body")
    else:
        candidates = tree.xpath("//main//article|//article")
        if not candidates:
            candidates = tree.xpath("//main|//*[@role='main']")
    if not candidates:
        raise ValueError("no article/main content")
    section = max(candidates, key=lambda a: len(" ".join(a.itertext())))
    t = element_text(section)
    if len(t) < 200 or BLOCK.search(t[:300]):
        raise ValueError("empty, short or verification page")
    return [("Cellar document body" if cellar else "official article body", t)]


def commission_pdf(url):
    p = urlsplit(url)
    if p.hostname != "ec.europa.eu":
        return None
    match = re.fullmatch(r"/commission/presscorner/detail/en/([a-z]+_\d{2}_\d+)", p.path, re.I)
    if not match:
        return None
    ident = match.group(1).lower()
    return f"https://ec.europa.eu/commission/presscorner/api/files/document/print/en/{ident}/{ident.upper()}_EN.pdf"


def compile_topics(config):
    return {topic: [(word, re.compile(r"(?<!\w)" + re.escape(word).replace(r"\ ", r"\s+") + r"(?!\w)", re.I)) for word in phrases]
            for topic, phrases in config.items()}


def matched_topics(text, topics):
    return {k for k, patterns in topics.items() if any(p.search(text) for _, p in patterns)}


def passages(text, topics, cap=2, word_cap=None):
    """Take contiguous normalized-source spans, favor sentence context over fragments."""
    result = []
    for topic, patterns in topics.items():
        matches = sorted((m.start(), m.end(), word) for word,p in patterns for m in p.finditer(text))
        used = []
        # Favor a sentence with an exact number/action word, not a glossary-only mention.
        def score(m):
            center = text[max(0, m[0]-130):min(len(text), m[1]+130)]
            return (bool(re.search(r"\b(?:adopted|approved|allocated|awarded|proposed|disbursed|will|shall|establishes|increased|decreased|found|estimated|concluded|agreed|reported|requires)\b",center,re.I)),
                    bool(re.search(r"\d",center)), -m[0])
        for a,b,word in sorted(matches, key=score, reverse=True):
            if any(lo <= a < hi for lo,hi in used):
                continue
            # Sentence-like boundaries. Never manufacture ellipses or punctuation.
            starts = [m.end() for m in re.finditer(r"[.!?]\s+", text[max(0,a-330):a])]
            lo = max(0,a-330) + starts[-1] if starts else max(0,a-200)
            m = re.search(r"[.!?](?=\s|$)", text[b:min(len(text),b+330)])
            hi = b+m.end() if m else min(len(text),b+200)
            if hi-lo>420:
                lo=max(0,a-140);hi=min(len(text),b+210)
            if lo and not text[lo-1].isspace():
                lo = text.find(" ",lo,a)+1 or a
            if hi<len(text) and not text[hi].isspace():
                stop = text.rfind(" ",b,hi)
                hi = stop if stop>b else b
            while lo<hi and text[lo].isspace():lo+=1
            while hi>lo and text[hi-1].isspace():hi-=1
            if word_cap:
                tokens = list(re.finditer(r"\S+",text[lo:hi]))
                if len(tokens)>word_cap:
                    hit = next((i for i,t in enumerate(tokens) if lo+t.end()>a),0)
                    start=max(0, min(hit-7,len(tokens)-word_cap))
                    orig=lo
                    lo=orig+tokens[start].start()
                    hi=orig+tokens[start+word_cap-1].end()
                    if hi<b:
                        lo=a; hi=min(b,hi) if hi>a else b
            quote = text[lo:hi]
            if not (lo<=a<b<=hi and text[a:b].strip()):
                continue
            assert quote == text[lo:hi]
            result.append({"topic":topic,"search_phrase":word,"matched_text":text[a:b],"start":lo,"end":hi,
                           "quote":quote,"quote_sha256":sha(quote)})
            used.append((lo,hi))
            if len(used)>=cap:
                break
    return result


def sparql_url(query):
    return CELLAR + "?" + urlencode({"query":query,"format":"application/sparql-results+json"})


def discovery_query(mode, start, end, limit, offset):
    date_pred = "cdm:official-journal-act_date_publication" if mode == "official_journal" else "cdm:work_date_document"
    subtype = {"official_journal":"","preparatory":"?work a cdm:act_preparatory .",
               "general_publications":"?work a cdm:publication_general ."}[mode]
    return f"""PREFIX cdm: <{CDM}>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT DISTINCT ?work ?date ?title ?celex WHERE {{
  {subtype}
  ?work {date_pred} ?date .
  ?expr cdm:expression_belongs_to_work ?work ;
    cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/ENG> ;
    cdm:expression_title ?title .
  OPTIONAL {{ ?work cdm:resource_legal_id_celex ?celex }}
  FILTER (?date >= "{start}"^^xsd:date && ?date < "{end}"^^xsd:date)
}}
ORDER BY DESC(?date) ?work ?title ?celex
LIMIT {limit} OFFSET {offset}"""


def resolution_query(works):
    if not works or any(not WORK_RE.fullmatch(w) for w in works):
        raise ValueError("Invalid Cellar work identifier")
    values = " ".join("<"+w+">" for w in works)
    return f"""PREFIX cdm: <{CDM}>
SELECT DISTINCT ?work ?format ?item WHERE {{
 VALUES ?work {{ {values} }}
 ?expr cdm:expression_belongs_to_work ?work ;
  cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/ENG> .
 ?manif cdm:manifestation_manifests_expression ?expr ; cdm:manifestation_type ?format .
 ?item cdm:item_belongs_to_manifestation ?manif .
}} ORDER BY ?work ?format ?item LIMIT 500"""


def cellar_bibliography_query(works):
    if not works or any(not WORK_RE.fullmatch(w) for w in works):
        raise ValueError("Invalid Cellar work identifier")
    values = " ".join("<"+w+">" for w in works)
    return f"""PREFIX cdm: <{CDM}>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
SELECT DISTINCT ?work ?agent ?agentLabel ?type ?typeLabel ?docDate WHERE {{
 VALUES ?work {{ {values} }}
 OPTIONAL {{ ?work cdm:work_created_by_agent ?agent .
   OPTIONAL {{ ?agent skos:prefLabel ?agentLabel FILTER(lang(?agentLabel) = "en") }} }}
 OPTIONAL {{ ?work cdm:resource_legal_type ?type .
   OPTIONAL {{ ?type skos:prefLabel ?typeLabel FILTER(lang(?typeLabel) = "en") }} }}
 OPTIONAL {{ ?work cdm:work_date_document ?docDate }}
}} ORDER BY ?work ?agent ?type ?docDate"""


def binding(row, key):
    return row.get(key, {}).get("value", "")


def sparql(client, query):
    url = sparql_url(query)
    raw, _, digest, _ = client.get(url, {"publications.europa.eu"}, "application/sparql-results+json")
    rows = json.loads(raw)["results"]["bindings"]
    if not isinstance(rows,list):
        raise ValueError("invalid SPARQL response")
    return rows, digest, url


def abstract(index):
    if not isinstance(index, dict) or not index:
        return ""
    words = {}
    for word, positions in index.items():
        for i in positions:
            if not isinstance(i,int) or i<0 or i>100000 or i in words:
                return ""
            words[i] = word
    if not words or len(words) != max(words)+1:
        return ""  # Don't invent missing words or bridge holes.
    return norm(" ".join(words[i] for i in range(len(words))))


def markdown(s):
    # Prevent remote content from introducing Markdown links/HTML.
    return re.sub(r"([\\`*_[\]<>|])", r"\\\1", norm(s))


class Monitor:
    def __init__(self, workspace, args):
        self.workspace = workspace
        self.args = args
        self.data = workspace / "data"
        self.output = workspace / "output"
        self.data.mkdir(parents=True, exist_ok=True)
        self.output.mkdir(parents=True, exist_ok=True)
        self.now = dt.datetime.now(dt.timezone.utc)
        self.run_id = self.now.strftime("%Y%m%dT%H%M%SZ")
        self.today = self.now.date()
        self.start = (self.today-dt.timedelta(days=args.days)).isoformat()
        self.end = (self.today+dt.timedelta(days=1)).isoformat()
        self.budget = ScanBudget(getattr(args,"budget_minutes",20)*60)
        self.client = Client(workspace / "snapshots", self.budget)
        self.stop_reason = "interrupted"
        self.config = load_config("topics.json")
        self.topics = compile_topics(self.config)
        self.vocab_hash = sha(json.dumps([POLICY,self.config],sort_keys=True))
        self.state_file = self.data/"state.json"
        self.state = json.loads(self.state_file.read_text()) if self.state_file.exists() else {"schema":POLICY,"seen":{},"docs":{},"pending":{}}
        if self.state.get("schema")!=POLICY:
            raise ValueError("This is not a blank/strict-v3 state. Use a new workspace, never migrate legacy results.")
        self.state.setdefault("feed_attempts",{})
        self.state.setdefault("feed_pending",{})
        self.state.setdefault("doc_checked",{})
        self.state.setdefault("research_cursors",{})
        self.state.setdefault("discovery_backfill",{})
        self.body_feed_attempted=set()
        self.body_cellar_attempted=set()
        self.body_stage="current"
        self.status = []
        self.new = []
        self.current = {}
        self.counts = Counter()
        self.month = self.now.strftime("%Y-%m")
        self.evidence_file = self.data / f"evidence-{self.month}.jsonl"
        self.inventory_file = self.data / f"inventory-{self.month}.jsonl"
        self.register = Register(self.data, self.client.snapshots)

    def report(self, source, status, **details):
        self.status.append({"source":source,"status":status,**details})
        print(source,status,json.dumps(details,ensure_ascii=False)[:400],flush=True)

    def record(self, item, fields, source_hash, retrieval_url, *, research=False, metadata_only=False):
        """One record per item/evidence-scope/content version. No model summary."""
        fields = [(scope,norm(t)) for scope,t in fields if norm(t)]
        if not fields:
            return
        field_data = [{"scope":scope,"characters":len(text),"sha256":sha(text)} for scope,text in fields]
        version = sha(json.dumps([item["id"],item.get("date"),field_data,self.vocab_hash,item.get("bibliography")], sort_keys=True))
        if version in self.current:
            return
        evidence = []
        if not metadata_only:
            for scope,text in fields:
                if scope in ("official feed title","Cellar metadata title","OpenAlex title","dataset metadata title"):
                    continue
                evidence.extend({"field":scope,"field_sha256":sha(text),**p}
                    for p in statement_candidates(text,self.topics,research=research))
        evidence = pick_statements(evidence,limit=1 if research else 3)
        title_tags = sorted(matched_topics(item.get("title",""), self.topics))
        tags = sorted(set(title_tags) | {p["topic"] for p in evidence})
        record = {"run_id":self.run_id,"retrieved_at":timestamp(),"version_id":version,
                  "document":item,"topics":tags,"title_topic_matches":title_tags,
                  "evidence":evidence,"fields":field_data,
                  "source_sha256":source_hash,"retrieval_url":retrieval_url,
                  "statement_policy":POLICY, "normalization":"v1: whitespace collapsed; HTML text extracted; OpenAlex inverted token index reconstructed only when complete",
                  "status":"source_passage" if evidence and not metadata_only else "discovery_metadata_only",
                  "body_or_excerpt_only_topics":sorted(set(p["topic"] for p in evidence)-set(title_tags)),
                  "tier":"research_venue" if research else "official_primary"}
        self.current[version] = record
        self.counts["records_seen"] += 1
        self.counts["with_passages"] += bool(evidence)
        self.counts["title_only_or_unmatched"] += not bool(evidence)
        accepted_before=len(self.register.new)
        if evidence:
            import shutil
            ref=item.get("bibliography_refs",{}).get("catalogue",{}).get("sha256","")
            if re.fullmatch(r"[a-f0-9]{64}",ref):
                cached=self.data/"pending_catalogues"/(ref+".gz")
                target=self.client.snapshots/(ref+".gz")
                if not target.exists() and cached.exists():shutil.copyfile(cached,target)
            self.register.ingest(record)
        if version not in self.state["seen"] or len(self.register.new)>accepted_before:
            file = self.evidence_file if evidence else self.inventory_file
            with file.open("a",encoding="utf-8") as f:
                f.write(json.dumps(record,ensure_ascii=False)+"\n")
            self.state["seen"].setdefault(version,self.run_id)
            self.new.append(record)

    def discover_feeds(self):
        def collect(source):
            try:
                raw, _, h, final = self.client.get(source["url"],{urlsplit(source["url"]).hostname})
                return source,feed_items(raw),h,final,None
            except BudgetExpired:
                return source,[],None,None,"time budget: deferred"
            except Exception as e:
                return source,[],None,None,type(e).__name__+": "+str(e)[:150]
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
            batches=list(pool.map(collect,load_config("feeds.json")))
        pending={}
        for src,items,h,final,error in batches:
            sid=src["id"]
            if error:
                self.report(sid,"partial" if error.startswith("time budget") else "error",error=error)
                continue
            valid=0; ignored=0; undated=0; unique=set()
            for item in items:
                url=item["url"]
                if not safe_url(url,set(src["allowed_item_hosts"])) or (item["date"] and not self.start<=item["date"]<self.end):
                    ignored+=1;continue
                key=sha(json.dumps([url,item["title"],item["summary"],item["date"]]))
                if key in unique:continue
                unique.add(key);valid+=1;undated+=not bool(item["date"])
                meta={"id":"feed:"+url,"url":url,"title":item["title"] or "(no title supplied)",
                      "publisher":src["publisher"],"date":item["date"],"date_raw":item["date_raw"],"date_kind":"feed date","source":sid}
                meta["bibliography"]=citation_for_feed(item,src["publisher"],sid)
                meta["bibliography_refs"]={"catalogue":{"sha256":h,"url":final}}
                fields=[("official feed title",item["title"])]
                if src.get("dataset_metadata_only"):
                    fields=[("dataset metadata title",item["title"])]
                else:
                    fields.append(("official feed excerpt",item["summary"]))
                self.record(meta, fields,h,final,metadata_only=src.get("dataset_metadata_only",False))
                if not src.get("dataset_metadata_only"):
                    version=sha(json.dumps([{k:v for k,v in meta.items() if k!="bibliography_refs"},item["summary"],self.vocab_hash],sort_keys=True))
                    self.state["feed_pending"][url]={"meta":meta,"hosts":src["allowed_item_hosts"],"version":version}
            self.report(sid,"ok" if valid else "no_in_window",received=len(items),unique_in_window=valid,undated=undated,excluded=ignored,source_sha256=h)
    def feed_queue(self):
        """Persist pending URLs and defer unchanged, recently-read versions."""
        tasks=[]
        for url, entry in list(self.state["feed_pending"].items()):
            if url in self.body_feed_attempted:continue
            meta,hosts,version=entry["meta"],entry["hosts"],entry["version"]
            if self.state["docs"].get("feed:"+url)==version and self.state["doc_checked"].get("feed:"+url,"") >= (self.today-dt.timedelta(days=7)).isoformat():
                self.state["feed_pending"].pop(url,None)
                continue
            tasks.append((url,meta,hosts,version))
        tasks.sort(key=lambda t:(self.state["feed_attempts"].get(t[0],""),not bool(matched_topics(t[1]["title"],self.topics)),t[0]))
        return tasks

    def read_feed_batch(self,batch):
        def page(task):
            url,meta,hosts,version=task
            try:
                self.budget.check()
                alt=commission_pdf(url)
                if alt:
                    try:
                        raw,ctype,h,final=self.client.get(alt,set(hosts),"application/pdf")
                        if raw.startswith(b"%PDF-"):
                            return task,document_fields(raw,ctype),h,final,None
                    except BudgetExpired:raise
                    except Exception:pass
                raw,ctype,h,final=self.client.get(url,set(hosts))
                return task,document_fields(raw,ctype),h,final,None
            except BudgetExpired:
                return task,[],None,None,"__budget__"
            except Exception as e:
                return task,[],None,None,type(e).__name__+": "+str(e)[:100]
        result={"attempted":0,"read":0,"failed":0,"deferred":0,"failures":[]}
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            for task,fields,h,final,err in pool.map(page,batch):
                url,meta,_,version=task
                if err=="__budget__":
                    result["deferred"]+=1
                    continue
                result["attempted"]+=1
                self.state["feed_attempts"][url]=self.run_id
                if err:
                    result["failed"]+=1
                    result["failures"].append({"url":url,"reason":err})
                    continue
                self.record(meta,fields,h,final)
                self.state["docs"]["feed:"+url]=version
                self.state["doc_checked"]["feed:"+url]=self.today.isoformat()
                self.state["feed_pending"].pop(url,None)
                result["read"]+=1
        return result

    def discover_cellar(self, modes=None, window=None, stage="current"):
        modes=modes or ("official_journal","preparatory","general_publications")
        parent_deadline=self.budget.phase_deadline
        for index,mode in enumerate(modes):
            self.budget.phase_deadline=parent_deadline
            self.budget.phase(self.budget.remaining()/(len(modes)-index))
            start=self.start if mode=="official_journal" else (self.today-dt.timedelta(days=getattr(self.args,"preparatory_days",14))).isoformat()
            end=self.end
            if window:start,end=window
            report_source="cellar:"+mode+("" if stage=="current" else ":"+stage)
            seen_pages=set(); received=0; valid=0; bad=0; partial=False
            try:
                for p in range(self.args.cellar_pages):
                    rows,h,url=sparql(self.client,discovery_query(mode,start,end,100,p*100))
                    received+=len(rows)
                    signature=sha(json.dumps(rows,sort_keys=True))
                    if signature in seen_pages and rows:
                        partial=True;break
                    seen_pages.add(signature)
                    for row in rows:
                        work=binding(row,"work"); date=binding(row,"date"); title=norm(binding(row,"title"))
                        if not WORK_RE.fullmatch(work) or not parsedate(date) or not start<=date[:10]<end or not title:
                            bad+=1;continue
                        valid+=1
                        meta={"id":"cellar:"+work.rsplit("/",1)[1],"url":work.replace("http://","https://",1),"title":title,
                              "publisher":"EU Publications Office (Cellar)","date":date[:10],"date_kind":"OJ publication date" if mode=="official_journal" else "document date (not necessarily upload date)",
                              "source":"cellar:"+mode,"celex":binding(row,"celex"),"work_uri":work}
                        meta["bibliography_refs"]={"catalogue":{"sha256":h,"url":url}}
                        self.record(meta,[("Cellar metadata title",title)],h,url,metadata_only=True)
                        # Persistent queue: body candidates survive the lookback window and capped runs.
                        version=sha(json.dumps([{k:v for k,v in meta.items() if k!="bibliography_refs"},self.vocab_hash],sort_keys=True))
                        if meta["id"] in self.body_cellar_attempted:continue
                        if self.state["docs"].get(meta["id"])!=version or self.state["doc_checked"].get(meta["id"],"") < (self.today-dt.timedelta(days=7)).isoformat():
                            prev=self.state["pending"].get(meta["id"],{})
                            # For works in more than one category prefer the source-native OJ or preparatory date.
                            existing=prev.get("meta",{})
                            if existing and existing.get("source") in ("cellar:official_journal","cellar:preparatory") and mode=="general_publications":continue
                            self.state["pending"][meta["id"]]={"meta":meta,"version":version,"last_failed_run":prev.get("last_failed_run","")}
                    if len(rows)<100:break
                else:partial=True
                self.report(report_source,"partial" if partial or bad else "ok",rows=received,valid=valid,rejected=bad,pagination_capped=partial,window_start=start,window_end_exclusive=end,stage=stage)
            except BudgetExpired:
                self.report(report_source,"partial",rows=received,valid=valid,rejected=bad,stop_reason="time_budget",window_start=start,window_end_exclusive=end,stage=stage)
            except Exception as e:
                self.report(report_source,"error",rows=received,error=type(e).__name__+": "+str(e)[:150],window_start=start,window_end_exclusive=end,stage=stage)
        self.budget.phase_deadline=parent_deadline

    def cellar_queue(self):
        pending=[p for p in self.state["pending"].values() if p["meta"]["id"] not in self.body_cellar_attempted]
        # Fresh relevant titles first, then oldest deferred items. Never discard an unmatched title.
        pending.sort(key=lambda t:(t.get("last_failed_run",""),not bool(matched_topics(t["meta"]["title"],self.topics)),-(dt.date.fromisoformat(t["meta"]["date"]).toordinal()),t["meta"]["id"]))
        # Interleave unknown/weak title matches so bodies, not title keywords, determine yield.
        matched=[p for p in pending if matched_topics(p["meta"]["title"],self.topics)]
        unmatched=[p for p in pending if not matched_topics(p["meta"]["title"],self.topics)]
        from collections import deque
        m,u=deque(matched),deque(unmatched)
        ordered=[]
        while m or u:
            for _ in range(3):
                if m:ordered.append(m.popleft())
            if u:ordered.append(u.popleft())
        return ordered

    def read_cellar_batch(self,batch):
        result={"attempted":0,"read":0,"failed":0,"deferred":0,"failures":[]}
        try:
            rows,resolution_sha,resolution_url=sparql(self.client,resolution_query([p["meta"]["work_uri"] for p in batch]))
        except BudgetExpired:
            result["deferred"]=len(batch)
            return result
        except Exception as e:
            result["attempted"]=result["failed"]=len(batch)
            result["failures"]=[{"id":p["meta"]["id"],"reason":"resolution failed: "+type(e).__name__} for p in batch]
            for p in batch:
                self.state["pending"][p["meta"]["id"]]["last_failed_run"]=self.run_id
            return result
        formats={}
        try:
            bib_rows,bib_sha,bib_url=sparql(self.client,cellar_bibliography_query([p["meta"]["work_uri"] for p in batch]))
            for p in batch:
                meta=p["meta"]
                meta["bibliography"]=citation_for_cellar(meta,bib_rows)
                meta["bibliography_refs"]["agents"]={"sha256":bib_sha,"url":bib_url}
                meta["bibliography_refs"]["resolution"]={"sha256":resolution_sha,"url":resolution_url}
        except BudgetExpired:
            result["deferred"]=len(batch)
            return result
        except Exception as e:
            result["attempted"]=result["failed"]=len(batch)
            result["failures"]=[{"id":p["meta"]["id"],"url":p["meta"]["url"],"reason":"bibliography retrieval failed: "+type(e).__name__} for p in batch]
            return result
        for r in rows:
            work=binding(r,"work"); item=binding(r,"item"); fmt=binding(r,"format")
            if ITEM_RE.fullmatch(item) and item.startswith(work+".") and fmt in SUPPORTED_FORMATS:
                formats.setdefault(work,[]).append((0 if fmt in ("xhtml","html") else 1,item))
        def read_doc(p):
            meta=p["meta"]; reason="no supported English manifestation returned"
            candidates=formats.get(meta["work_uri"],[])
            if not candidates:
                try:
                    rr,rr_sha,rr_url=sparql(self.client,resolution_query([meta["work_uri"]]))
                    candidates=[]
                    for row in rr:
                        item=binding(row,"item");fmt=binding(row,"format")
                        if binding(row,"work")==meta["work_uri"] and ITEM_RE.fullmatch(item) and item.startswith(meta["work_uri"]+".") and fmt in SUPPORTED_FORMATS:
                            candidates.append((0 if fmt in ("xhtml","html") else 1,item))
                    if candidates:
                        meta["bibliography_refs"]["resolution"]={"sha256":rr_sha,"url":rr_url}
                except BudgetExpired:return p,[],None,None,"__budget__"
                except Exception as e:reason="single-work resolution failed: "+type(e).__name__
            for _,item in sorted(set(candidates)):
                direct=item.replace("http://","https://",1)
                try:
                    self.budget.check()
                    raw,ctype,h,final=self.client.get(direct,{"publications.europa.eu"})
                    fields=document_fields(raw,ctype,cellar=True)
                    meta["resolved_item_url"]=direct
                    return p,fields,h,final,None
                except BudgetExpired:return p,[],None,None,"__budget__"
                except Exception as e:reason=type(e).__name__+": "+str(e)[:120]
            return p,[],None,None,reason
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            for p,fields,h,final,err in pool.map(read_doc,batch):
                meta=p["meta"]
                if err=="__budget__":
                    result["deferred"]+=1
                    continue
                result["attempted"]+=1
                if err:
                    result["failed"]+=1
                    result["failures"].append({"id":meta["id"],"url":meta["url"],"reason":err})
                    self.state["pending"][meta["id"]]["last_failed_run"]=self.run_id
                    continue
                self.record(meta,fields,h,final)
                if not meta.get("bibliography",{}).get("issuing_agents"):
                    result["failed"]+=1
                    result["failures"].append({"id":meta["id"],"url":meta["url"],"reason":"issuing agent not supplied; held back"})
                    self.state["pending"][meta["id"]]["last_failed_run"]=self.run_id
                    continue
                self.state["docs"][meta["id"]]=p["version"]
                self.state["doc_checked"][meta["id"]]=self.today.isoformat()
                self.state["pending"].pop(meta["id"],None)
                result["read"]+=1
        return result

    def scan_bodies(self):
        """Alternate source families until eligible work is exhausted, capped or time expires."""
        feeds=self.feed_queue()
        cellar=self.cellar_queue()
        f_limit=min(len(feeds),max(0,self.args.max_feed_pages-len(self.body_feed_attempted)))
        c_limit=min(len(cellar),max(0,self.args.max_cellar_docs-len(self.body_cellar_attempted)))
        f=0;c=0
        totals={k:{"attempted":0,"read":0,"failed":0,"deferred":0,"failures":[]} for k in ("official_article_bodies","cellar:full_text")}
        def update(key,result):
            for name in ("attempted","read","failed","deferred"):
                totals[key][name]+=result[name]
            totals[key]["failures"].extend(result["failures"])
        while (f<f_limit or c<c_limit) and self.budget.remaining()>1:
            if f<f_limit:
                batch=feeds[f:min(f+8,f_limit)]
                result=self.read_feed_batch(batch)
                update("official_article_bodies",result)
                # The batch was attempted or deferred; never hammer the same URL again within a run.
                if not result["deferred"]:self.body_feed_attempted.update(t[0] if isinstance(t,tuple) else t for t in batch)
                else:self.body_feed_attempted.update(t[0] for t in batch if self.state["feed_attempts"].get(t[0])==self.run_id)
                f+=len(batch)
            if c<c_limit and self.budget.remaining()>1:
                batch=cellar[c:min(c+12,c_limit)]
                result=self.read_cellar_batch(batch)
                update("cellar:full_text",result)
                if not result["deferred"]:self.body_cellar_attempted.update(t["meta"]["id"] if isinstance(t,dict) else t for t in batch)
                else:
                    self.body_cellar_attempted.update(t["meta"]["id"] for t in batch if t["meta"]["id"] not in self.state["pending"] or self.state["pending"][t["meta"]["id"]].get("last_failed_run")==self.run_id)
                c+=len(batch)
            print("body progress",json.dumps({"elapsed_seconds":round(self.budget.elapsed()),"remaining_seconds":round(self.budget.remaining()),"feed_attempted":totals["official_article_bodies"]["attempted"],"cellar_attempted":totals["cellar:full_text"]["attempted"],"feed_pending":len(self.state["feed_pending"]),"cellar_pending":len(self.state["pending"])}),flush=True)
            self.save_state()
        for key,all_tasks,pending in (("official_article_bodies",feeds,self.state["feed_pending"]),("cellar:full_text",cellar,self.state["pending"])):
            result=totals[key]
            result["deferred"]=len(all_tasks)-result["attempted"]
            result["pending"]=len(pending)
            result["eligible_at_start"]=len(all_tasks)
            self.report(key+("" if self.body_stage=="current" else ":"+self.body_stage),"partial" if result["failed"] or result["deferred"] else "ok",stage=self.body_stage,**result)
        if self.budget.remaining()<=1 or any(x["deferred"] for x in totals.values()) and (f<f_limit or c<c_limit):
            self.stop_reason="time_budget"
        elif f_limit<len(feeds) or c_limit<len(cellar):
            self.stop_reason="safety_cap"
        else:
            self.stop_reason="eligible_body_work_attempted"

    def openalex(self, window=None, stage="current", venue_only=False):
        key=os.getenv("OPENALEX_API_KEY","").strip()
        public_probe=self.args.public_openalex_probe and not key
        if not key and not public_probe:
            self.report("openalex","missing_secret",detail="Set GitHub Actions secret OPENALEX_API_KEY")
            return
        venues={v["id"]:v for v in load_config("journals.json")}
        queries=[(name,cfg) for name,cfg in load_config("research_queries.json").items() if not venue_only or not cfg["search"]]
        parent_deadline=self.budget.phase_deadline
        for index,(name,cfg) in enumerate(queries):
            self.budget.phase_deadline=parent_deadline
            self.budget.phase(self.budget.remaining()/(len(queries)-index))
            ids=cfg["journal_ids"] or list(venues)
            start=(self.today-dt.timedelta(days=getattr(self.args,"research_days",21))).isoformat()
            end=self.today.isoformat()
            if window:start,end=window
            report_source="openalex:"+name+("" if stage=="current" else ":"+stage)
            state_key=name if stage=="current" else name+":"+start+":"+end
            cursor="*"; total=0; valid=0; rejected=0; complete=False; pages=0
            cursor_key=sha(json.dumps([name,cfg,start,end],sort_keys=True))
            saved=self.state["research_cursors"].get(state_key,{})
            resume=saved.get("cursor") if saved.get("key")==cursor_key else None
            try:
                for page_number in range(1 if public_probe else self.args.openalex_pages):
                    params={"filter":f"from_publication_date:{start},to_publication_date:{end},is_retracted:false,type:article|review,language:en,primary_location.source.id:"+ "|".join(ids),
                            "per_page":50,"cursor":cursor,"select":SELECT,"sort":"publication_date:desc"}
                    if cfg["search"]:params["search"]=cfg["search"]
                    safe="https://api.openalex.org/works?"+urlencode(params)
                    url=safe+("&"+urlencode({"api_key":key}) if key else "")
                    raw,_,h,_=self.client.get(url,{"api.openalex.org"},"application/json",secret=key)
                    response=json.loads(raw);rows=response["results"];pages+=1;total+=len(rows)
                    for row in rows:
                        title=norm(row.get("title"))
                        wid=row.get("id","");date=row.get("publication_date") or ""
                        src=(row.get("primary_location") or {}).get("source") or {}
                        jid=(src.get("id") or "").rsplit("/",1)[-1]
                        # Server-side search result ≠ sufficient evidence. Enforce locally.
                        if (not re.fullmatch(r"https://openalex.org/W\d+",wid) or jid not in ids or row.get("is_retracted") is not False
                            or row.get("type") not in ("article","review") or row.get("language")!="en" or not start<=date<=end
                            or not title):
                            rejected+=1;continue
                        abstract_text=abstract(row.get("abstract_inverted_index"))
                        geo=next(((scope,m.group()) for scope,t in (("OpenAlex title",title),("OpenAlex abstract",abstract_text))
                                  if (m:=EU_CONTEXT.search(t))),None)
                        if not geo:
                            rejected+=1;continue
                        valid+=1
                        meta={"id":wid,"url":wid,"title":title,"publisher":venues[jid]["name"],"date":date,"date_kind":"publication date supplied by OpenAlex",
                              "source":"openalex","doi":row.get("doi"),"work_type":row.get("type"),
                              "oa_status":(row.get("open_access") or {}).get("oa_status"),"best_oa_location":row.get("best_oa_location"),
                              "europe_context":{"field":geo[0],"exact_match":geo[1]},
                              "trust_note":"Curated journal listing; not a government statement or independent validation of article claims."}
                        meta["bibliography"]=citation_for_openalex(row)
                        meta["bibliography_refs"]={"catalogue":{"sha256":h,"url":safe}}
                        self.record(meta,[("OpenAlex title",title),("OpenAlex reconstructed author abstract",abstract_text)],
                                    h,safe,research=True)
                    next_cursor=(response.get("meta") or {}).get("next_cursor")
                    if not rows or not next_cursor or next_cursor==cursor:
                        complete=not rows or not next_cursor;break
                    # Refresh newest page every run, then resume prior unfinished deep paging.
                    if page_number==0 and resume and resume not in ("*",next_cursor) and not public_probe:
                        cursor=resume
                    else:
                        cursor=next_cursor
                    if not public_probe:
                        self.state["research_cursors"][state_key]={"key":cursor_key,"cursor":cursor}
                if complete and not public_probe:
                    self.state["research_cursors"].pop(state_key,None)
                self.report(report_source,"ok" if complete and not public_probe else "partial",received=total,valid=valid,rejected=rejected,pages=pages,
                            public_probe=public_probe,pagination_capped=not complete or public_probe,window_start=start,window_end_inclusive=end,stage=stage)
            except BudgetExpired:
                self.report(report_source,"partial",received=total,valid=valid,rejected=rejected,pages=pages,stop_reason="time_budget",window_start=start,window_end_inclusive=end,stage=stage)
            except Exception as e:
                # Invalid/expired cursors start fresh next run. Do not log the key or cursor.
                self.state["research_cursors"].pop(state_key,None)
                self.report(report_source,"error",error=type(e).__name__,received=total,valid=valid,pages=pages,window_start=start,window_end_inclusive=end,stage=stage)
        self.budget.phase_deadline=parent_deadline

    def backfill_plan(self):
        """Finite productive lookback for late-indexed documents; no repeated query loops.
        Windows are fixed calendar weeks. Complete windows refresh after seven days;
        incomplete windows may be retried after one day, not repeatedly in the same run.
        """
        latest=self.today-dt.timedelta(days=max(self.args.days,getattr(self.args,"preparatory_days",14)))
        cutoff=latest-dt.timedelta(days=latest.weekday())
        plan=[]
        for i in range(3):
            end=cutoff-dt.timedelta(days=7*i);start=end-dt.timedelta(days=7)
            label="archive_cellar_"+start.isoformat()
            plan.append(("cellar",label,start.isoformat(),end.isoformat()))
        latest=self.today-dt.timedelta(days=getattr(self.args,"research_days",21))
        cutoff=latest-dt.timedelta(days=latest.weekday())
        for i in range(5):
            end=cutoff-dt.timedelta(days=7*i);start=end-dt.timedelta(days=7)
            label="archive_research_"+start.isoformat()
            plan.append(("research",label,start.isoformat(),(end-dt.timedelta(days=1)).isoformat()))
        # Alternate families starting with the nearest older bands.
        return sorted(plan,key=lambda x:(x[2],x[0]),reverse=True)

    def backfill(self):
        if getattr(self.args,"public_openalex_probe",False) or self.budget.remaining()<75:
            return
        schedule=self.state["discovery_backfill"]
        plan=self.backfill_plan()
        key_for=lambda x:":".join(x)
        upcoming={key_for(x) for x in plan}
        for key in list(schedule):
            if key not in upcoming:schedule.pop(key,None)
        self.backfill_due=0
        self.backfill_attempted=0
        for task in plan:
            key=key_for(task);prior=schedule.get(key,{})
            try:
                elapsed=(self.today-dt.date.fromisoformat(prior["date"])).days
            except (ValueError,TypeError,KeyError):elapsed=999
            if elapsed >= (7 if prior.get("complete") else 1):self.backfill_due+=1
        for family,label,start,end in plan:
            if self.budget.remaining()<75:break
            key=key_for((family,label,start,end));prior=schedule.get(key,{})
            try:elapsed=(self.today-dt.date.fromisoformat(prior["date"])).days
            except (ValueError,TypeError,KeyError):elapsed=999
            if elapsed < (7 if prior.get("complete") else 1):continue
            if family=="research" and not os.getenv("OPENALEX_API_KEY","").strip():continue
            if family=="cellar" and len(self.body_cellar_attempted)>=self.args.max_cellar_docs:continue
            # Reserve substantial time for reading the newly discovered work.
            self.budget.phase(min(120,self.budget.remaining()*0.4))
            before=len(self.status)
            if family=="cellar":self.discover_cellar(window=(start,end),stage=label)
            else:self.openalex(window=(start,end),stage=label,venue_only=True)
            statuses=self.status[before:]
            complete=bool(statuses) and all(x["status"]=="ok" for x in statuses)
            schedule[key]={"date":self.today.isoformat(),"complete":complete}
            self.backfill_attempted+=1
            self.save_state()
            self.budget.phase()
            self.body_stage=label
            # Process new queue only, never restart an already-attempted work in this run.
            self.scan_bodies()
            if self.stop_reason in ("time_budget","safety_cap"):break
        self.budget.phase()
        if self.stop_reason=="eligible_body_work_attempted":
            self.stop_reason=("configured_discovery_attempted" if self.backfill_attempted==self.backfill_due
                              else "productive_discovery_deferred")
        self.report("discovery_backfill","partial" if self.backfill_attempted<self.backfill_due else "ok",
                    bands_due=self.backfill_due,bands_attempted=self.backfill_attempted,
                    productive_seconds_remaining=round(self.budget.remaining(),1))

    def save_state(self):
        # Keep only catalog responses referenced by pending tasks between ephemeral runners.
        # Full source responses remain in the per-run artifact.
        import shutil
        catalogue=self.data/"pending_catalogues"
        catalogue.mkdir(exist_ok=True)
        keep=set()
        for queue in (self.state["feed_pending"],self.state["pending"]):
            for entry in queue.values():
                ref=entry.get("meta",{}).get("bibliography_refs",{}).get("catalogue",{}).get("sha256","")
                if not re.fullmatch(r"[a-f0-9]{64}",ref):continue
                name=ref+".gz";keep.add(name)
                src=self.client.snapshots/name;dst=catalogue/name
                if src.exists() and not dst.exists():shutil.copyfile(src,dst)
        for f in catalogue.glob("*.gz"):
            if f.name not in keep:f.unlink()
        state_tmp=self.state_file.with_suffix(".tmp")
        state_tmp.write_text(json.dumps(self.state,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
        state_tmp.replace(self.state_file)

    def finish(self):
        self.save_state()
        result={"run_id":self.run_id,"finished_at":timestamp(),"new_records":len(self.new),"counts":dict(self.counts),
                "scan_version":"3.0-strict-source-register","discovery_version":"3.1-expanded-discovery","budget_minutes":self.args.budget_minutes,
                "collection_elapsed_seconds":round(self.budget.elapsed(),1),
                "collection_stop_reason":self.stop_reason,"network_requests":self.client.requests,
                "remaining_feed_queue":len(self.state["feed_pending"]),"remaining_cellar_queue":len(self.state["pending"]),
                "coverage":"partial" if any(s["status"] in ("partial","error","missing_secret") for s in self.status) else "ok",
                "statuses":self.status}
        result["verified_register"]=self.register.report(self.output,self.run_id,self.start)
        if result["verified_register"].get("withheld_records"):
            result["coverage"]="partial"
        (self.output/"status.json").write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf-8")
        with (self.data/f"runs-{self.month}.jsonl").open("a",encoding="utf-8") as f:
            f.write(json.dumps(result,ensure_ascii=False)+"\n")
        print(json.dumps({k:v for k,v in result.items() if k!="statuses"},ensure_ascii=False),flush=True)

    def run(self):
        try:
            # Give discovery and research independent opportunities before body processing.
            # Unused time is available to later phases; don't idle to hit a time target.
            for phase,fraction in ((self.discover_feeds,0.12),(self.discover_cellar,0.23),(self.openalex,0.23)):
                self.budget.phase(self.budget.total*fraction)
                phase()
                self.save_state()
            self.budget.phase()
            self.scan_bodies()
            if self.stop_reason=="eligible_body_work_attempted":
                self.backfill()
        finally:
            self.finish()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace",type=Path,default=ROOT/"evidence-v3")
    parser.add_argument("--days",type=int,default=14)
    parser.add_argument("--preparatory-days",type=int,default=14)
    parser.add_argument("--research-days",type=int,default=21)
    parser.add_argument("--budget-minutes",type=float,default=20,help="Productive scan budget, including discovery; early exit if eligible work is exhausted")
    parser.add_argument("--max-feed-pages",type=int,default=1000)
    parser.add_argument("--max-cellar-docs",type=int,default=1000)
    parser.add_argument("--cellar-pages",type=int,default=20)
    parser.add_argument("--openalex-pages",type=int,default=20)
    parser.add_argument("--public-openalex-probe",action="store_true",help="One free page per query; test only, never a full scan")
    args=parser.parse_args()
    if not 1<=args.days<=60 or not 1<=args.preparatory_days<=60 or not 1<=args.research_days<=90 or not 1<=args.cellar_pages<=20 or not 1<=args.openalex_pages<=20 or not 0<=args.max_cellar_docs<=2000 or not 0<=args.max_feed_pages<=2000 or not 0.2<=args.budget_minutes<=25:
        parser.error("invalid scan bounds")
    Monitor(args.workspace,args).run()


if __name__=="__main__":
    main()
