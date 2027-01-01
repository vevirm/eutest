"""Conservative, source-attributed statement register. No generated summaries."""
from __future__ import annotations
import gzip
import hashlib
import datetime as dt
import json
import re
import shutil
import tempfile
import os
from collections import Counter
from pathlib import Path

POLICY = "strict-exact-statement-v3"
ACTION = re.compile(r"\b(?:adopted|approved|agreed|allocated|awarded|disbursed|decided|announced|published|proposed|established|establishes|requires|required|shall|will|found|finds|shows|showed|estimates|estimated|increased|decreased|rose|fell|declined|reported|concluded|introduced|launched|signed|entered into force|reached|recommends|recommend|demonstrates|indicates|provides|committed|commits|expected|suggests|reveals|identifies|identified|supports)\b", re.I)
RESEARCH_RESULT = re.compile(r"\b(?:find|finds|found|show|shows|showed|document|documents|suggest|suggests|demonstrate|demonstrates|argue|argues|estimate|estimates|result is|results are|is associated with|was associated with|increased|decreased|reduces|increases|yield|yields|reveals|indicates)\b",re.I)
BOILERPLATE = re.compile(r"^(?:\(?\d+\)?\s*[.)]?\s*(?:Having|Whereas|OJ\b)|having regard|whereas\b|article \d+\b|chapter [IVX\d]+\b|council decision\b|commission regulation\b|regulation \(EU\)|for the purposes of\b|see also\b|see \b|source:|table \d+|figure \d+|©)", re.I)
START = re.compile(r"^(?:[A-ZÀ-ÖØ-Þ0-9]|[‘“\"'])")
BOUNDARY = re.compile(r"(?<=[.!?])\s+(?=[A-ZÀ-ÖØ-Þ0-9‘“\"])")

def digest(value):
    return hashlib.sha256(value if isinstance(value,bytes) else value.encode()).hexdigest()

def canonical(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"))

def textnorm(s):
    return re.sub(r"\s+"," ",s or "").strip()

def statement_candidates(text, topics, *, research=False):
    """Only contiguous, bounded, sentence-like spans with explicit predicates.
    Conservative screening, not a proof of semantic relevance or truth.
    """
    boundaries=[0]+[m.end() for m in BOUNDARY.finditer(text)]+[len(text)]
    result=[]
    # Distinct exact statements, not repeated windows around multiple keywords.
    for lo,hi in zip(boundaries,boundaries[1:]):
        while lo<hi and text[lo].isspace():lo+=1
        while hi>lo and text[hi-1].isspace():hi-=1
        # A known Commission feed header is not part of the actual statement.
        header=re.match(r"European Commission (?:Press release|Statement|Speech|Daily News) Brussels, \d{1,2} [A-Za-z]+ \d{4}\s+",text[lo:hi],re.I)
        if header:lo+=header.end()
        quote=text[lo:hi]
        if not quote or not START.match(quote) or re.match(r"^(?:It|They|This|These|Those|Such|He|She|Both|However|Therefore|Moreover|And|But|In this respect|Based on that|On that basis|The former|The latter)\b",quote) or not re.search(r'[.!?][”"’\']?$',quote) or re.search(r"[?][”\"’']?$|\.\.\.[”\"’']?$",quote):
            continue
        if not research and re.match(r"^We\b",quote):continue
        words=quote.split()
        if not 9<=len(words)<=(24 if research else 70) or len(quote)>650 or not (RESEARCH_RESULT if research else ACTION).search(quote):
            continue
        if BOILERPLATE.search(quote) or re.search(r"\bOJ [LC],? \d|\bISBN\b|\bISSN\b|\bDOI:\b",quote,re.I):
            continue
        for topic,patterns in topics.items():
            hits=[(phrase,pat.search(quote)) for phrase,pat in patterns]
            hits=[(p,m) for p,m in hits if m]
            if not hits:continue
            phrase,hit=max(hits,key=lambda x:len(x[0].split()))
            result.append({"topic":topic,"search_phrase":phrase,"matched_text":hit.group(),
                           "start":lo,"end":hi,"quote":quote,"quote_sha256":digest(quote),
                           "selection":"sentence-boundary/predicate/topic screening"})
    return result

def statement_score(p):
    q=p["quote"]
    strong=bool(re.search(r"\b(?:adopted|approved|agreed|allocated|awarded|disbursed|decided|proposed|found|estimated|increased|decreased|signed|launched|entered into force)\b",q,re.I))
    return (strong,bool(re.search(r"\d",q)),len(p["search_phrase"].split()),len(q.split()))

def pick_statements(candidates, limit=3):
    """Bound each retrieved version; preserve topic links for exact same statement."""
    grouped={}
    for p in candidates:grouped.setdefault(p["quote_sha256"],[]).append(p)
    ordered=sorted(grouped.values(),key=lambda g:max(statement_score(p) for p in g),reverse=True)
    return [p for group in ordered[:limit] for p in group]

def citation_for_feed(item, publisher, source_id):
    return {"kind":"official feed item","title":item["title"],"issuing_source":publisher,
            "byline":item.get("author") or None,"date":item.get("date"),
            "date_kind":item.get("date_field") or "date not supplied",
            "date_as_supplied":item.get("date_raw") or None,
            "url":item["url"],"feed_id":source_id}

def citation_for_openalex(row):
    location=row.get("primary_location") or {}
    journal=location.get("source") or {}
    authors=[]
    for a in row.get("authorships") or []:
        x=a.get("author") or {}
        authors.append({"name_as_supplied":a.get("raw_author_name"),"indexed_name":x.get("display_name"),
                        "openalex_author_id":x.get("id"),"orcid":x.get("orcid")})
    biblio=row.get("biblio") or {}
    return {"kind":"research "+str(row.get("type") or "work"),"title":row.get("title"),
            "authors":authors,"journal":journal.get("display_name"),"issn":journal.get("issn_l"),
            "journal_id":journal.get("id"),"publisher":journal.get("host_organization_name"),
            "date":row.get("publication_date"),"date_kind":"OpenAlex publication date",
            "date_precision":row.get("publication_date_precision"),
            "volume":biblio.get("volume"),"issue":biblio.get("issue"),
            "first_page":biblio.get("first_page"),"last_page":biblio.get("last_page"),
            "doi":row.get("doi"),"url":location.get("landing_page_url") or row["id"],
            "openalex_id":row["id"]}

def binding(row,name):
    return row.get(name,{}).get("value","")

def citation_for_cellar(meta,rows):
    agents=set();types=set();dates=set()
    for r in rows:
        if binding(r,"work")!=meta["work_uri"]:continue
        if binding(r,"agent"):agents.add((binding(r,"agent"),binding(r,"agentLabel")))
        if binding(r,"type"):types.add((binding(r,"type"),binding(r,"typeLabel")))
        if binding(r,"docDate"):dates.add(binding(r,"docDate"))
    return {"kind":{"cellar:official_journal":"Official Journal entry","cellar:preparatory":"EU preparatory document",
                    "cellar:general_publications":"EU general publication (Cellar)"}[meta["source"]],
            "title":meta["title"],"issuing_agents":[{"uri":a,"label":b or None} for a,b in sorted(agents)],
            "document_types":[{"uri":a,"label":b or None} for a,b in sorted(types)],
            "document_dates":sorted(dates),"date":meta["date"],"date_kind":meta["date_kind"],
            "celex":meta.get("celex") or None,"cellar_work":meta["work_uri"],"url":meta["url"],
            "repository":"EU Publications Office (Cellar)"}

def read_snapshot(directory,ref):
    sha=ref.get("sha256","")
    if not re.fullmatch(r"[a-f0-9]{64}",sha):raise ValueError("invalid metadata hash")
    raw=gzip.decompress((directory/(sha+".gz")).read_bytes())
    if digest(raw)!=sha:raise ValueError("metadata response hash mismatch")
    return raw

def header_date(text):
    match=re.search(r"Brussels,\s+(\d{1,2} [A-Za-z]+ \d{4})",text[:250])
    if not match:return None
    for fmt in ("%d %B %Y","%d %b %Y"):
        try:return dt.datetime.strptime(match.group(1),fmt).date().isoformat()
        except ValueError:pass
    return None

def validate_bibliography(record, snapshots):
    """Reconstruct bibliography from independently re-opened captured API/feed responses.
    Missing source fields are not filled from guesses.
    """
    from monitor import feed_items, parsedate, norm, load_config, commission_pdf, document_fields, candidate_items
    d=record["document"]; b=d.get("bibliography"); refs=d.get("bibliography_refs",{})
    if not isinstance(b,dict) or not b.get("title") or not b.get("date"):
        raise ValueError("bibliographic title or dated source missing")
    raw=read_snapshot(snapshots,refs["catalogue"])
    if d["source"]=="openalex":
        rows=json.loads(raw)["results"]
        expected=[citation_for_openalex(r) for r in rows if r.get("id")==d["id"]]
        if refs["catalogue"]["sha256"]!=record["source_sha256"]:
            raise ValueError("research evidence is not from its bibliographic response")
        if b not in expected or not b["authors"] or not all(a["name_as_supplied"] or a["indexed_name"] for a in b["authors"]) or not b["journal"]:
            raise ValueError("research bibliographic identity incomplete or mismatch")
        if norm(b["title"])!=d["title"] or b["openalex_id"]!=d["id"] or b["date"]!=d["date"]:
            raise ValueError("research title, ID or date mismatch")
        if not b.get("date_precision"):
            raise ValueError("research publication date precision missing")
    elif d["source"].startswith("cellar:"):
        rows=json.loads(raw)["results"]["bindings"]
        found=any(binding(r,"work")==d["work_uri"] and norm(binding(r,"title"))==d["title"] and
                  parsedate(binding(r,"date"))==d["date"] and binding(r,"celex")==d.get("celex","") for r in rows)
        if not found:raise ValueError("Cellar title/date/identifier mismatch")
        rows=json.loads(read_snapshot(snapshots,refs["agents"]))["results"]["bindings"]
        if b!=citation_for_cellar(d,rows) or not b["issuing_agents"]:
            raise ValueError("Cellar issuing-agent metadata missing or mismatch")
        resolution=json.loads(read_snapshot(snapshots,refs["resolution"]))["results"]["bindings"]
        direct=d.get("resolved_item_url")
        if direct!=record["retrieval_url"] or not any(binding(r,"work")==d["work_uri"] and
                binding(r,"item").replace("http://","https://",1)==direct for r in resolution):
            raise ValueError("Cellar retrieved document is not the resolved work item")
        if d.get("resolved_format") and not any(item.replace("http://","https://",1)==direct and fmt==d["resolved_format"] for _,item,fmt in candidate_items(resolution,d["work_uri"])):
            raise ValueError("Cellar format not proven by resolved English item metadata")
    else:
        config=next((x for x in load_config("feeds.json") if x["id"]==d["source"]),None)
        if not config or config["publisher"]!=d["publisher"]:raise ValueError("unapproved feed source")
        matches=[i for i in feed_items(raw) if i["url"]==d["url"]]
        expected=[citation_for_feed(i,config["publisher"],config["id"]) for i in matches]
        if b not in expected or b["title"]!=d["title"] or b["date"]!=d["date"]:
            raise ValueError("feed title/date/identity mismatch")
        if d["source"]=="commission_presscorner" and b["date_kind"] in ("pubDate","published"):
            supplied_dates={header_date(i["summary"]) for i in matches if citation_for_feed(i,config["publisher"],config["id"])==b}
            if any(x and x!=b["date"] for x in supplied_dates):
                raise ValueError("explicit feed header date differs from feed publication date")
        is_excerpt=all(f["scope"].startswith("official feed") for f in record["fields"])
        if is_excerpt and refs["catalogue"]["sha256"]!=record["source_sha256"]:
            raise ValueError("feed excerpt did not come from its metadata response")
        if not is_excerpt:
            if record["retrieval_url"] not in (d["url"],commission_pdf(d["url"])):
                raise ValueError("body redirect does not establish exact item identity")
            body=read_snapshot(snapshots,{"sha256":record["source_sha256"]})
            # For normal websites, insist the feed title is explicitly present in page title or heading.
            key=lambda t: re.sub(r"[^\w]+"," ",norm(t).casefold()).strip()
            title=key(d["title"])
            if body.startswith(b"%PDF-"):
                fields=document_fields(body,"application/pdf")
                if not fields or title not in key(fields[0][1]):
                    raise ValueError("PDF first page does not match the feed title")
                explicit=header_date(fields[0][1])
                if explicit and b["date_kind"] in ("pubDate","published") and explicit!=b["date"]:
                    raise ValueError("explicit PDF header date differs from feed publication date")
            else:
                from lxml import html
                tree=html.fromstring(body)
                headings=[key(" ".join(el.itertext())) for el in tree.xpath("//title|//h1")]
                if not title or not any(title in h for h in headings):
                    raise ValueError("article title cannot be matched to the feed")
    return b,refs

def gzip_path(path):
    return path.with_name(path.name+".gz")


def stream_fingerprint(stream):
    h=hashlib.sha256(); size=0
    for chunk in iter(lambda:stream.read(1024*1024),b""):
        h.update(chunk);size+=len(chunk)
    return size,h.hexdigest()


def ledger_fingerprint(path):
    opener=gzip.open if path.suffix==".gz" else open
    with opener(path,"rb") as stream:return stream_fingerprint(stream)


def prepare_jsonl(path):
    """Restore a writable working copy; leave the last committed gzip untouched.
    A conflicting pair is never silently merged, truncated, or overwritten.
    """
    packed=gzip_path(path)
    if not packed.exists():return
    if path.exists():
        if ledger_fingerprint(path)!=ledger_fingerprint(packed):
            raise ValueError(f"conflicting compressed and plain ledgers: {path.name}")
        return
    temp=None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent,prefix=".ledger-",delete=False) as out:
            temp=Path(out.name)
            with gzip.open(packed,"rb") as source:shutil.copyfileobj(source,out,1024*1024)
        os.replace(temp,path)
    finally:
        if temp is not None:temp.unlink(missing_ok=True)


def assert_previous_prefix(path,packed):
    """The decompressed previous version must be the exact prefix of the new ledger."""
    if not packed.exists():return
    with gzip.open(packed,"rb") as previous,path.open("rb") as current:
        for chunk in iter(lambda:previous.read(1024*1024),b""):
            if current.read(len(chunk))!=chunk:
                raise ValueError(f"existing compressed ledger is not an exact prefix: {path.name}")


def pack_jsonl(path):
    """Deterministic, streamed, lossless gzip; remove plain only after round-trip check."""
    packed=gzip_path(path);temp=None
    assert_previous_prefix(path,packed)
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent,prefix=".ledger-",delete=False) as out:
            temp=Path(out.name)
            with path.open("rb") as source,gzip.GzipFile(filename="",fileobj=out,mode="wb",compresslevel=6,mtime=0) as zipped:
                h=hashlib.sha256();size=0
                for chunk in iter(lambda:source.read(1024*1024),b""):
                    zipped.write(chunk);h.update(chunk);size+=len(chunk)
        with gzip.open(temp,"rb") as check:
            if stream_fingerprint(check)!=(size,h.hexdigest()):
                raise ValueError(f"gzip round-trip verification failed: {path.name}")
        os.replace(temp,packed)
        path.unlink()
        return {"file":packed.name,"uncompressed_bytes":size,"gzip_bytes":packed.stat().st_size,"uncompressed_sha256":h.hexdigest()}
    finally:
        if temp is not None:temp.unlink(missing_ok=True)


def managed_ledger_name(name):
    return bool(re.fullmatch(r"(?:facts|sources|(?:evidence|inventory)-\d{4}-\d{2})\.jsonl(?:\.gz)?",name))


def pack_register_ledgers(data):
    # Only the cumulative ledgers and monthly evidence/inventory. Keep run diagnostics readable.
    paths=sorted(p for p in data.iterdir() if p.is_file() and p.suffix==".jsonl" and managed_ledger_name(p.name))
    return [pack_jsonl(p) for p in paths]


def jsonl_paths(data,pattern):
    """Find both storage formats, refuse double reading of an ambiguous ledger."""
    plain=set(data.glob(pattern));packed=set(data.glob(pattern+".gz"))
    if any(gzip_path(p) in packed for p in plain):raise ValueError("duplicate plain and gzip ledger paths")
    return sorted(plain|packed)


def iter_jsonl(path):
    if path.suffix!=".gz" and not path.exists():path=gzip_path(path)
    if path.exists():
        opener=gzip.open if path.suffix==".gz" else open
        with opener(path,"rt",encoding="utf-8") as f:
            for line in f:
                if line.strip():yield json.loads(line)

def append(path,row):
    with path.open("a",encoding="utf-8") as f:f.write(canonical(row)+"\n")

class Register:
    def __init__(self,data,snapshots):
        self.data=data;self.snapshots=snapshots
        self.facts=data/"facts.jsonl";self.sources=data/"sources.jsonl"
        prepare_jsonl(self.facts);prepare_jsonl(self.sources)
        self.facts.touch(exist_ok=True);self.sources.touch(exist_ok=True)
        self.fact_ids={r["fact_id"] for r in iter_jsonl(self.facts)}
        self.source_keys={r["bibliography_id"] for r in iter_jsonl(self.sources)}
        self.stats=Counter()
        self.withheld_reasons=Counter()
        self.new=[]
    def ingest(self,record):
        """Strict promotion gate. Nothing is published as a verified statement unless
        the exact text AND bibliographic data are re-read from captured responses.
        """
        from verify import verify_record
        if not record.get("evidence") or record.get("statement_policy")!=POLICY:return
        self.stats["candidate_records"]+=1
        if all(digest(canonical([record["document"]["id"],p["quote"]])) in self.fact_ids for p in record["evidence"]):
            self.stats["deduplicated_candidate_records"]+=1
            return
        try:
            b,refs=validate_bibliography(record,self.snapshots)
            raw=read_snapshot(self.snapshots,{"sha256":record["source_sha256"]})
            verify_record(record,raw,strict=True)
        except (ValueError,TypeError,KeyError,OSError) as exc:
            self.stats["withheld_records"]+=1
            self.stats["withheld_"+type(exc).__name__]+=1
            self.withheld_reasons[str(exc)[:150] if isinstance(exc,ValueError) else type(exc).__name__]+=1
            return
        self.stats["verified_records"]+=1
        d=record["document"]
        bid=digest(canonical([d["id"],b]))
        if bid not in self.source_keys:
            append(self.sources,{"bibliography_id":bid,"source_id":d["id"],"bibliography":b,
                                 "metadata_provenance":refs,"first_observed":record["retrieved_at"]})
            self.source_keys.add(bid)
        groups={}
        for p in record["evidence"]:groups.setdefault(p["quote_sha256"],[]).append(p)
        for qhash,ps in groups.items():
            p=ps[0]; fid=digest(canonical([d["id"],p["quote"]]))
            if fid in self.fact_ids:
                self.stats["already_known_statements"]+=1
                continue
            row={"fact_id":fid,"source_id":d["id"],"bibliography_id":bid,"bibliography":b,
                 "statement":p["quote"],"assertion_status":"source statement; not independent fact-check",
                 "topics":sorted({v["topic"] for v in ps}),"matching_terms":sorted({v["search_phrase"] for v in ps}),
                 "scope":p["field"],"start":p["start"],"end":p["end"],"field_sha256":p["field_sha256"],
                 "statement_sha256":qhash,"response_sha256":record["source_sha256"],
                 "retrieval_url":record["retrieval_url"],"first_observed":record["retrieved_at"],"run_id":record["run_id"],
                 "record_version":record["version_id"],"verification":"raw response hash, normalized field, exact substring and bibliographic identity checked",
                 "metadata_provenance":refs}
            append(self.facts,row);self.fact_ids.add(fid);self.new.append(row)
            self.stats["new_verified_statements"]+=1
    def report(self,output,run_id,start):
        all_rows=list(iter_jsonl(self.facts))
        new_rows=[r for r in all_rows if r["run_id"]==run_id]
        recent=[r for r in all_rows if (r["bibliography"].get("date") or "")>=start]
        cutoff=(dt.datetime.now(dt.timezone.utc)-dt.timedelta(hours=24)).isoformat(timespec="seconds")
        daily=[r for r in all_rows if r["first_observed"]>=cutoff]
        self.render(output/"latest.md",new_rows,"New verified source statements",12,1)
        self.render(output/"daily.md",daily,"Last 24 hours: newly verified source statements (UTC)",12,1)
        self.render(output/"recent.md",recent,"Recent verified source statements (includes earlier observations)",40,2)
        packed=pack_register_ledgers(self.data)
        return {**self.stats,"ledger_storage":{"format":"gzip-jsonl-v1","roundtrip_verified":True,"files":packed},"cumulative_statements":len(self.fact_ids),"cumulative_bibliographies":len(self.source_keys),
                "new_source_ids":len({r["source_id"] for r in new_rows}),"withheld_reasons":dict(self.withheld_reasons)}
    @staticmethod
    def render(path,rows,title,limit,per_source):
        from monitor import markdown
        groups={}
        for r in rows:groups.setdefault(r["source_id"],[]).append(r)
        # One document entry with limited statements; no claim that excluded records are irrelevant.
        ordered=sorted(groups.values(),key=lambda g:(max(r["bibliography"].get("date") or "" for r in g),
                     max(r["first_observed"] for r in g)),reverse=True)
        # Keep the concise digest broad: reserve a place for each available document family,
        # then prefer documents that add not-yet-represented topics. The archive is unaffected.
        if len(ordered)>limit:
            selected=[];remaining=ordered[:];families=set();covered=set()
            for group in ordered:
                kind=group[0]["bibliography"]["kind"]
                family="research" if kind.startswith("research") else "Cellar" if group[0]["source_id"].startswith("cellar:") else "feed"
                if family in families:continue
                families.add(family);selected.append(group);remaining.remove(group)
                covered.update(t for r in group for t in r["topics"])
                if len(selected)>=limit:break
            while remaining and len(selected)<limit:
                g=max(remaining,key=lambda group:len({t for r in group for t in r["topics"]}-covered))
                selected.append(g);remaining.remove(g);covered.update(t for r in g for t in r["topics"])
            ordered=selected+remaining
        lines=[f"# {title}","",f"{len(rows)} exact source statements from {len(groups)} distinct source IDs. Showing up to {limit} sources, {per_source} statement(s) each. The complete ledger is not truncated.",
               "", "Statements are verified against the captured source text and bibliography, not independently established as true. No LLM-generated text. Date meanings and unavailable metadata are explicit. [Coverage](status.json). Complete cumulative records: [facts (gzip)](../data/facts.jsonl.gz) and [bibliographies (gzip)](../data/sources.jsonl.gz).",""]
        for i,g in enumerate(ordered[:limit],1):
            # Prefer full body over feed excerpt, and concrete statements over repeated windows.
            g=sorted(g,key=lambda r:(r["scope"]!="official feed excerpt",bool(re.search(r"\d",r["statement"]))),reverse=True)
            b=g[0]["bibliography"]
            lines += [f"## {i}. {markdown(b['title'])}","",f"**Source type:** {markdown(b['kind'])}."]
            if b.get("authors"):
                authors="; ".join(a["name_as_supplied"] or a["indexed_name"] for a in b["authors"])
                lines.append(f"**Authors (OpenAlex):** {markdown(authors)}.")
                lines.append(f"**Journal:** {markdown(b['journal'])}; ISSN {markdown(b.get('issn') or 'not supplied')}; volume {markdown(b.get('volume') or 'not supplied')}, issue {markdown(b.get('issue') or 'not supplied')}, pages {markdown(b.get('first_page') or 'not supplied')}–{markdown(b.get('last_page') or 'not supplied')}.")
                lines.append(f"**DOI:** {markdown(b.get('doi') or 'not supplied')} · **OpenAlex:** {markdown(b['openalex_id'])}.")
            elif b.get("issuing_agents"):
                lines.append("**Issuing agents (Cellar):** "+"; ".join(markdown(a['label'] or a['uri']) for a in b["issuing_agents"])+".")
                lines.append(f"**CELEX:** {markdown(b.get('celex') or 'not supplied')} · **Cellar work:** {markdown(b['cellar_work'])}.")
                if b["document_dates"]:lines.append("**Document date(s):** "+", ".join(markdown(d) for d in b["document_dates"])+".")
                if b["document_types"]:lines.append("**Document types (Cellar):** "+"; ".join(markdown(x["label"] or x["uri"]) for x in b["document_types"])+".")
            else:
                lines.append(f"**Issuing feed:** {markdown(b.get('issuing_source','not supplied'))} · **Byline:** {markdown(b.get('byline') or 'not supplied')}.")
            precision=b.get("date_precision")
            date=b["date"][:4] if precision=="year" else b["date"][:7] if precision=="month" else b["date"]
            lines += [f"**Date:** {markdown(date)} ({markdown(b['date_kind'])}{', '+markdown(precision)+' precision' if precision else ''}). [Source]({b['url']})","", "**What the source states (exact normalized excerpts):**",""]
            for r in g[:per_source]:
                lines += [f"- “{markdown(r['statement'])}”",f"  - {markdown(r['scope'])} · [retrieved source]({r['retrieval_url']}) · statement ID `{r['fact_id'][:16]}` · SHA-256 `{r['response_sha256'][:16]}`."]
            if len(g)>per_source:lines.append(f"- {len(g)-per_source} additional statements retained in the cumulative ledger.")
            lines.append("")
        if not rows:lines.append("No newly verified statements met the strict selection rules. This does not establish that no publications or political developments occurred.")
        if len(ordered)>limit:lines.append(f"{len(ordered)-limit} additional sources in the cumulative ledger.")
        path.write_text("\n".join(lines)+"\n",encoding="utf-8")
