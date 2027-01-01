"""Recompute field and quote hashes/offsets from archived source responses."""
from __future__ import annotations
import argparse
import gzip
import json
from pathlib import Path
from evidence_register import iter_jsonl,jsonl_paths
from monitor import ROOT, sha, norm, feed_items, document_fields, abstract, binding, exact_item_fields

def source_fields(record, raw):
    d=record["document"]
    scopes={f["scope"] for f in record["fields"]}
    out=[]
    if scopes & {"official feed title","official feed excerpt","dataset metadata title"}:
        for i in feed_items(raw):
            if i["url"] != d["url"]:continue
            out.extend([("official feed title",i["title"]),("dataset metadata title",i["title"]),("official feed excerpt",i["summary"])])
    elif "Cellar metadata title" in scopes:
        for row in json.loads(raw)["results"]["bindings"]:
            if binding(row,"work")==d["work_uri"]:
                out.append(("Cellar metadata title",norm(binding(row,"title"))))
    elif "OpenAlex title" in scopes or "OpenAlex reconstructed author abstract" in scopes:
        for row in json.loads(raw)["results"]:
            if row["id"]==d["id"]:
                out.extend([("OpenAlex title",norm(row["title"])),("OpenAlex reconstructed author abstract",abstract(row.get("abstract_inverted_index")))])
    elif d["source"].startswith("cellar:") and d.get("resolved_format"):
        # Reconstruct new item formats through exactly the same deterministic parser.
        out=exact_item_fields(raw,"application/octet-stream",d["resolved_format"])
    else:
        out=document_fields(raw,"application/pdf" if raw.startswith(b"%PDF-") else "text/html",cellar=d["source"].startswith("cellar:"))
    return [(scope,norm(text)) for scope,text in out if text]

def verify_record(r, raw, *, strict=False):
    if sha(raw)!=r["source_sha256"]:
        raise ValueError("raw response hash mismatch")
    lookup={(scope,sha(text)):text for scope,text in source_fields(r,raw)}
    for f in r["fields"]:
        text=lookup.get((f["scope"],f["sha256"]))
        if text is None or len(text)!=f["characters"]:
            raise ValueError("normalized field hash/length mismatch")
    policy_lookup={}
    if strict:
        from monitor import compile_topics,load_config
        from evidence_register import statement_candidates,POLICY
        if r.get("statement_policy")!=POLICY:raise ValueError("unapproved statement policy")
        topics=compile_topics(load_config("topics.json"))
        for key,text in lookup.items():
            if key[0] in ("official feed title","Cellar metadata title","OpenAlex title","dataset metadata title"):continue
            policy_lookup[key]={(p["start"],p["end"],p["quote"],p["topic"],p["search_phrase"]) for p in statement_candidates(text,topics,research=r["tier"]=="research_venue")}
    for q in r["evidence"]:
        text=lookup.get((q["field"],q["field_sha256"]))
        if text is None or not 0<=q["start"]<q["end"]<=len(text) or text[q["start"]:q["end"]]!=q["quote"] or sha(q["quote"])!=q["quote_sha256"]:
            raise ValueError("quote is not the exact claimed source substring")
        if q["matched_text"] not in q["quote"]:
            raise ValueError("matched text not located in excerpt")
        if strict and (q["start"],q["end"],q["quote"],q["topic"],q["search_phrase"]) not in policy_lookup.get((q["field"],q["field_sha256"]),set()):
            raise ValueError("excerpt does not satisfy strict statement selection")
    return len(r["evidence"])

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--workspace",type=Path,default=ROOT)
    p.add_argument("--snapshots",type=Path,help="Directory containing extracted Actions artifact .gz files")
    p.add_argument("--run-id",help="Verify only records from this run")
    a=p.parse_args()
    directory=a.snapshots or a.workspace/"snapshots"
    verified=0;passages=0;missing=0;failed=0
    for glob in ("evidence-*.jsonl","inventory-*.jsonl"):
        for path in jsonl_paths(a.workspace/"data",glob):
            for r in iter_jsonl(path):
                if a.run_id and r["run_id"]!=a.run_id:continue
                try:
                    raw=gzip.decompress((directory/(r["source_sha256"]+".gz")).read_bytes())
                except FileNotFoundError:
                    missing+=1;continue
                try:
                    passages+=verify_record(r,raw);verified+=1
                except Exception as e:
                    failed+=1
                    print("FAIL",r["version_id"],type(e).__name__,str(e))
    print(f"Verified records={verified} exact passages={passages}; missing snapshots={missing}; failed={failed}")
    if failed or missing or not verified:
        raise SystemExit(1)
if __name__=="__main__":main()
