"""Build a blinded key-claim queue; prove quotes were in historical material actually read.

Run with private raw inputs before publishing the redacted archive. A missing assessment is
pending. An attributed correct descriptive fact need not support a target technical feature.
"""
import gzip
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
POS = {"supported_full", "supported_component"}

def read(path):
    return json.loads(path.read_text())
def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line] if path.exists() else []
def physical_cells():
    return {r["physical_run_id"]:r for r in [*rows(EXP/"cells.jsonl"), *rows(EXP/"runs.jsonl")]}
def write_rows(path, items):
    path.write_text("".join(json.dumps(r, ensure_ascii=False)+"\n" for r in items))
def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()
def digest(item):
    return sha(json.dumps(item, sort_keys=True,ensure_ascii=False))
def objects(tree):
    if isinstance(tree, dict):
        yield tree
        for v in tree.values():
            yield from objects(v)
    elif isinstance(tree, list):
        for v in tree:
            yield from objects(v)

def read_index(result, directory):
    data = {r["read_id"]:r for r in result.get("read_results",[])}
    trace = directory / "tools.jsonl.gz"
    if trace.exists():
        with gzip.open(trace, "rt", encoding="utf8") as fh:
            for line in fh:
                row=json.loads(line)
                if row["tool"] != "reader": continue
                for r in objects(row["observation"]):
                    if {"read_id","work_id","artifact_id","char_start","char_end","text"} <= r.keys():
                        data[r["read_id"]]=r
    # Reviewer receipts can reference a read without duplicating its body in the tool stream.
    # Reconstruct only its observed slice, after matching BOTH the complete parsed blob and the
    # exact bytes of the receipt. The source can be larger than the recorded read.
    f=directory/"adjudication.json"
    if f.exists():
        adj=read(f)
        store=EXP.parents[2]/"outputs/return-count-stores"/directory.name
        for observation in objects(adj):
            if not {"read_id","artifact_id","artifact_hash","text_sha256","work_id","char_start","char_end"} <= observation.keys():
                continue
            rid=observation["read_id"]
            if rid in data: continue
            candidates=list(store.glob("*/references/documents/"+observation["work_id"]+"/parsed/"+observation["artifact_id"]+".txt"))
            if len(candidates)!=1: continue
            blob=candidates[0].read_bytes()
            if hashlib.sha256(blob).hexdigest()!=observation["artifact_hash"]: continue
            segment=blob.decode()[observation["char_start"]:observation["char_end"]]
            if sha(segment)!=observation["text_sha256"]:continue
            data[rid]={**observation,"text":segment,"sha256":observation["artifact_hash"],"role":"extracted_text"}
    return data

def verify_evidence(e, reads, width, w, vr):
    quote=e.get("exact_quote", e.get("quote", ""))
    read_id=e.get("read_id") or e.get("provenance",{}).get("read_id")
    r=reads.get(read_id,{})
    pos=e.get("locator") or e
    a,b=pos.get("char_start"), pos.get("char_end")
    artifact_hash=e.get("artifact_hash") or r.get("sha256")
    actual_extract=""
    if (isinstance(a,int) and isinstance(b,int) and r.get("char_start",1)<=a<b<=r.get("char_end",-1)
            and (r.get("work_id"),r.get("artifact_id"))==(e["work_id"],e["artifact_id"])):
        actual_extract=r["text"][a-r["char_start"]:b-r["char_start"]]
    folded=lambda s:" ".join(s.split())
    verbatim=bool(quote) and quote == actual_extract
    normalized=bool(quote) and folded(quote) == folded(actual_extract)
    body=bool(artifact_hash and artifact_hash==vr.get("parsed_sha256") and w.get("body_status")=="available")
    abstract=bool(folded(quote) and folded(quote) in folded(w.get("abstract",""))
                  and w.get("metadata_status")=="available")
    verified=normalized and (body or abstract)
    excerpt=" ".join(quote.split()[:width])
    return {"evidence_id":e["evidence_id"],"work_handle":e["work_id"],"artifact_id":e["artifact_id"],
            "artifact_sha256":artifact_hash,"read_id":read_id,"char_start":a,"char_end":b,"verified":verified,
            "match":"exact" if verbatim else ("whitespace_normalized" if normalized else "unbound"),
            "version":w["version"], "source_date":w.get("body_date" if body else "abstract_date"),
            "extent":"body" if body else "abstract" if abstract else "unverified",
            "quote_sha256":sha(quote),"excerpt":excerpt,
            "context":r.get("text","")[max(0,(a or 0)-r.get("char_start",0)-170):
                                   max(0,(b or 0)-r.get("char_start",0)+170)] if r else "",
            "full_quote":quote}

def extract(cell, directory, pools, materials, vr):
    adj=read(directory/"adjudication.json")
    result=read(directory/"research-result.json")
    case=cell["case_id"]
    mapping={work["work_id"]:wid for wid,work in pools[case][cell["strategy"]]["works"].items()}
    index=read_index(result,directory)
    evidence={e["evidence_id"]:e for e in result["evidence"]}
    for stage in [*adj["point_reviews"],*[r.get("review") or {} for r in adj["review_card_results"]]]:
        for e in stage.get("review_evidence",[]):
            evidence[e["evidence_id"]]=e
    cards={c["card_id"]:c for c in adj["validator_accepted_cards"]}
    adopted=adj["metrics"]["gate_accepted_adopted_card_ids"]
    handles=set(adj["metrics"]["gate_accepted_adopted_work_ids"])
    records=[]
    def add(handle, kind, claim, ref_ids, path, adopted=True):
        wid=mapping[handle]
        certified=[]
        for eid in dict.fromkeys(ref_ids):
            if eid not in evidence or evidence[eid]["work_id"]!=handle:continue
            anchor=verify_evidence(evidence[eid],index,18,materials[wid],vr.get(wid,{}))
            if anchor["source_date"] and anchor["source_date"]>pools[case][cell["strategy"]]["last_day"]:
                anchor["verified"]=False
            certified.append(anchor)
        key=digest((case,wid,kind,claim,[(s["quote_sha256"],s["verified"],s["extent"]) for s in certified]))
        records.append(dict(key=key,case_id=case,work_id=wid,kind=kind,claim=claim,
                            locator_verified=any(s["verified"] for s in certified),anchors=certified,
                            physical_run_id=cell["physical_run_id"],path=path,adopted=adopted))
    for card_id in adopted:
        card=cards[card_id]
        ids=card["evidence_ids"]
        for handle in dict.fromkeys(evidence[i]["work_id"] for i in ids):
            add(handle,"card_contribution",card["main_contribution"],ids,card_id)
            for key in ("overlaps", "differences"):
                for number, statement in enumerate(card[key],1):
                    add(handle,"card_"+key,statement,ids,f"{card_id}:{key}:{number}")
    for point in adj["point_reviews"]:
        for matter in point["highly_relevant_works"]:
            if matter["work_id"] in handles:
                add(matter["work_id"],"retention_reason",matter["relevance_reason"],matter["evidence_ids"],
                    "point:highly_relevant_works")
        for comp in point["feature_comparisons"]:
            if comp["work_id"] in handles:
                claim={k:comp[k] for k in ("feature_id","relation","source_context","reason")}
                add(comp["work_id"],"feature_comparison",claim,comp["evidence_refs"],"point:feature_comparisons")
        if point.get("verdict_reason") and (handles or point.get("status")=="reviewed"):
            anchors={s["evidence_id"]:s for r in records for s in r["anchors"]}
            claim={"status":point["status"],"verdict":point["verdict"],"reason":point["verdict_reason"]}
            key=digest((case,"point",claim,sorted((s["quote_sha256"],s["verified"]) for s in anchors.values())))
            records.append(dict(key=key,case_id=case,work_id=None,kind="point_verdict",claim=claim,
                                locator_verified=any(s["verified"] for s in anchors.values()),anchors=list(anchors.values()),
                                physical_run_id=cell["physical_run_id"],path="point:verdict",adopted=False))
    return records,adj["metrics"]["reviewer_adoption_status"],adj["point_reviews"]

def main():
    mats=read(EXP/"materials/index.json")["works"]
    vr=read(EXP/"materials/reader-verification.json")
    pools=read(EXP/"freeze/pools.json")
    cells=physical_cells()
    decisions={}
    for log in sorted(HERE.glob("claim-decisions*.json")):
        patch=read(log)
        if decisions.keys() & patch.keys():
            raise ValueError("Duplicate blinded decision key across files")
        decisions.update(patch)
    if not (EXP/"raw").is_dir():
        raise SystemExit("Private raw receipts are required; keeping the published audit.")
    out=[];queue={};stats={}
    for pid, cell in cells.items():
        d=EXP/"raw"/pid
        if not (d/"adjudication.json").exists():
            stats[pid]=dict(required=None,checked=0,complete=False,stage="no_final_adjudication")
            continue
        records, stage, points=extract(cell,d,pools,mats,vr)
        checked=0
        for rec in records:
            key=rec["key"]
            content={k:rec[k] for k in ("key","case_id","work_id","kind","claim","locator_verified","anchors")}
            queue[key]=content
            dec=decisions.get(key)
            if dec:
                checked+=1
                if dec["audit_status"] in POS and not rec["locator_verified"]:
                    raise ValueError(f"Supported claim lacks a dated, recorded read: {key}")
            item={**rec,**(dec or {"audit_status":"pending","supported_features":[]})}
            item["review_source"]="agent-reviewed" if dec else "pending"
            item["anchors"]=[{k:v for k,v in s.items() if k not in {"full_quote","context"}} for s in rec["anchors"]]
            out.append(item)
        stats[pid]=dict(required=len(records),checked=checked,complete=stage=="complete" and len(records)==checked,
                        stage=stage, final_point_status=[p["status"] for p in points])
    scratch=EXP.parents[2]/"outputs/return-count-assessment"
    scratch.mkdir(parents=True,exist_ok=True)
    write_rows(scratch/"blinded-claims.jsonl",(queue[k] for k in sorted(queue)))
    write_rows(EXP/"evidence-audit.jsonl",out)
    (HERE/"audit-completeness.json").write_text(json.dumps(stats,indent=2)+"\n")
    print(f"{len(queue)} unique claims, {len(out)} run mappings, {len(decisions)} decisions")
if __name__=="__main__":
    main()
