"""Verify saved response provenance, joins, and matched-model input parity offline."""
import json
import gzip
import hashlib
from pathlib import Path
from plan import HERE, P, CASES, load, save
from novelty_agent_framework.tools.database_search.providers.arxiv_web import parse_search_page

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def check():
    counts={}
    base=HERE/"data"
    for data in (base,HERE/"local-data"):
        plans=sorted((data/"plans").glob("*.json"))
        assert len(plans)==48
        for f in plans:
            r=load(f)
            assert r["arm"] in P["caps"] and r["case"] in CASES and r["replicate"] in (1,2,3)
            assert r["messages"]==load(base/"plans"/f.name)["messages"]
            assert r["repairs"]==0
            assert r["response"]["model"]==(P["model"] if data==base else P["local_control"]["model"])
        routes=load(data/"routes.json")
        keys={r["page"] for r in routes}
        files=sorted((data/"pages").glob("*.json"))
        assert keys=={p.stem for p in files}
        errors=[]
        for p in files:
            row=load(p)
            assert hashlib.sha256(json.dumps(row["params"],sort_keys=True).encode()).hexdigest()[:24]==p.stem
            if "error" in row:
                errors.append(p.stem);continue
            raw=(HERE/row["cache_source"] if row.get("cache_source") else p).with_suffix(".html.gz")
            hits=parse_search_page(gzip.decompress(raw.read_bytes()).decode(),limit=P["per_query_limit"])
            assert [h.document_id for h in hits]==[v["id"] for v in row["hits"]],p
            assert row["http_status"]==200
        labels=load(data/"screening.json")
        for p in files:
            row=load(p)
            assert all(h["id"] in labels[row["case"]] for h in row.get("hits",[]))
        counts[data.name]=dict(plans=len(plans),cached_pages=len(files),retrieval_errors=errors,
            logical_primary_queries=sum(r["primary"] for r in routes),screened=sum(map(len,labels.values())))
    save(HERE/"verification.json",dict(checked=counts,protocol_sha256=digest(HERE/"protocol.json"),
        inputs_sha256=digest(HERE/"inputs/fixed.json"),judgments_sha256=digest(HERE/"inputs/judgments.json")))
if __name__=="__main__":
    check()
