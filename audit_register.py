"""Audit the entire register's structure, plus every newly published statement against raw sources."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from evidence_register import canonical,digest,iter_jsonl,read_snapshot,validate_bibliography,POLICY,jsonl_paths,ledger_fingerprint,managed_ledger_name
from verify import verify_record

def audit(workspace):
    data=workspace/"data"; snapshots=workspace/"snapshots"
    status=json.loads((workspace/"output"/"status.json").read_text())
    if status.get("scan_version")!="3.0-strict-source-register":raise ValueError("not a strict v3 scan")
    run=status["run_id"]
    storage=status["verified_register"].get("ledger_storage")
    if storage is not None:
        if storage.get("format")!="gzip-jsonl-v1" or storage.get("roundtrip_verified") is not True:raise ValueError("unknown/unverified ledger compression")
        entries=storage["files"]
        names={entry["file"] for entry in entries}
        if len(names)!=len(entries) or not {"facts.jsonl.gz","sources.jsonl.gz"}<=names:raise ValueError("compressed register files missing or duplicated")
        for entry in entries:
            name=entry["file"]
            if not managed_ledger_name(name) or not name.endswith(".gz"):raise ValueError("unexpected compressed ledger name")
            path=data/name
            if path.with_suffix("").exists() or not path.is_file() or path.stat().st_size!=entry["gzip_bytes"]:raise ValueError("incorrect compressed ledger layout or size")
            if ledger_fingerprint(path)!=(entry["uncompressed_bytes"],entry["uncompressed_sha256"]):raise ValueError("compressed ledger payload changed")
        if any(p.suffix==".jsonl" and managed_ledger_name(p.name) for p in data.iterdir()):raise ValueError("uncompressed managed ledger remains")
    sources={}
    for s in iter_jsonl(data/"sources.jsonl"):
        bid=digest(canonical([s["source_id"],s["bibliography"]]))
        if bid!=s["bibliography_id"] or bid in sources:raise ValueError("invalid or duplicate bibliography")
        sources[bid]=s
    records={}
    for path in jsonl_paths(data,"evidence-*.jsonl"):
        for r in iter_jsonl(path):
            if r.get("run_id")==run:records[r["version_id"]]=r
    checked=set(); seen=set(); current=0
    for f in iter_jsonl(data/"facts.jsonl"):
        fid=digest(canonical([f["source_id"],f["statement"]]))
        source=sources.get(f["bibliography_id"])
        if not source or source["source_id"]!=f["source_id"] or source["bibliography"]!=f["bibliography"]:
            raise ValueError("fact has missing or incompatible bibliography")
        if fid!=f["fact_id"] or fid in seen or digest(f["statement"])!=f["statement_sha256"]:
            raise ValueError("duplicate or corrupted statement")
        seen.add(fid)
        if f["run_id"]!=run:continue
        current+=1
        r=records.get(f["record_version"])
        if not r or r["document"]["id"]!=f["source_id"] or r["source_sha256"]!=f["response_sha256"] or r["retrieval_url"]!=f["retrieval_url"] or r["document"].get("bibliography")!=f["bibliography"] or r["document"].get("bibliography_refs")!=f["metadata_provenance"]:
            raise ValueError("statement not linked to its exact recorded source")
        if not any((p["quote"],p["field"],p["start"],p["end"],p["field_sha256"])==(f["statement"],f["scope"],f["start"],f["end"],f["field_sha256"]) for p in r["evidence"]):
            raise ValueError("statement does not match archived evidence offsets")
        if r["version_id"] not in checked:
            validate_bibliography(r,snapshots)
            raw=read_snapshot(snapshots,{"sha256":r["source_sha256"]})
            verify_record(r,raw,strict=True)
            checked.add(r["version_id"])
    if len(seen)!=status["verified_register"]["cumulative_statements"] or current!=status["verified_register"].get("new_verified_statements",0):
        raise ValueError("register count mismatch")
    print(f"Register integrity: {len(seen)} cumulative statements, {len(sources)} bibliographies; {current} new statements independently rechecked against captured sources.")
    if not current:print("::notice::No new statements met the strict verification criteria.")
    return current

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--workspace",type=Path,required=True)
    audit(p.parse_args().workspace)
