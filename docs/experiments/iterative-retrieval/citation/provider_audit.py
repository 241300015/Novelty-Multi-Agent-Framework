"""Audit pinned local source digests, date gates, reference joins, and retrieval receipts."""
import argparse
import hashlib
import json
import re
from collections import Counter
from urllib.parse import urlsplit

from adapter import HERE, material_identity
from material_parser import parse_material, text, in_class
from transport import CACHE, read, save
from lxml import html


def audit(verify_bodies):
    receipts={p.stem:read(p) for p in (HERE/"receipts").glob("*.json")}
    counts=Counter((urlsplit(r["url"]).hostname,str(r.get("status")) if not r.get("error") else "transport_error") for r in receipts.values())
    bytes_total=sum(r.get("bytes",0) for r in receipts.values())
    papers=[read(f) for f in sorted((HERE/"papers").glob("*.json"))]
    identities=[read(f) for f in (HERE/"resolved-v2").glob("*.json")]
    used_v2={k for r in identities+papers for k in r["provenance"]}
    summary=[]
    anchor_examples=[]
    for p in papers:
        refs=p["references"]
        assert len({r["ref_id"] for r in refs})==len(refs), p["id"]
        methods=Counter(c["match_method"] for r in refs for c in r["contexts"])
        groups=Counter(c["text"] for r in refs for c in r["contexts"])
        if verify_bodies and p["materials_status"]=="available":
            d=(CACHE/p["sha256"]).read_bytes()
            assert hashlib.sha256(d).hexdigest()==p["sha256"]
            assert material_identity(d,p["format"],p["id"],p)==p["material_identity_proof"]
            assert refs==parse_material(d,p["format"])
            if p["format"]=="html":
                dom=html.fromstring(d)
                for r in refs:
                    if not r["contexts"]:continue
                    anchor=r["ref_id"]
                    node=dom.xpath('//*[@id=$x]',x=anchor)
                    assert len(node)==1 and "ltx_bibitem" in node[0].get("class","").split()
                    marked=[t for t in dom.xpath('//a[@href]') if t.get("href").rsplit("#",1)[-1]==anchor and
                            not t.xpath(f"ancestor::*[{in_class('ltx_bibliography')}]") and
                            t.xpath("ancestor::p[1] | ancestor::figcaption[1]")]
                    assert marked, (p["id"],anchor)
                    ctx=r["contexts"][0]
                    assert any(text(a)==ctx["marker"] for a in marked)
                    if sum(x["paper"]==p["id"] for x in anchor_examples)<1:
                        anchor_examples.append(dict(paper=p["id"],bibliography_id=r["ref_id"],marker=ctx["marker"],
                                                    section=ctx["section"],method=ctx["match_method"]))
        summary.append(dict(id=p["id"],status=p["materials_status"],version=p["version_url"],
                            proof=p.get("material_identity_proof"),references=len(refs),
                            entries_with_context=sum(bool(r["contexts"]) for r in refs),context_methods=dict(methods),
                            repeated_exact_window_instances=sum(max(n-1,0) for n in groups.values())))
    for r in identities+papers:
        assert all(k in receipts for k in r["provenance"])
    unknown_reasons=Counter()
    for r in identities:
        if r["identity_status"]=="unresolved":
            statuses={receipts[k].get("status") for k in r["provenance"]}
            if 429 in statuses:
                why="rate_limited_during_resolution"
            elif None in statuses or any(v is not None and v>=500 for v in statuses):
                why="transport_or_server_failure"
            elif any(v!=200 for v in statuses):
                why="non_success_response"
            else:
                why="no_unique_supported_identity"
            unknown_reasons[why]+=1
    seed=read(HERE/"seeds-input.json")
    ids={s["id"] for row in seed.values() for s in row["controlled"]+row["natural"]}
    total=Counter(d["status"] for d in summary if d["id"] in ids)
    strata={}
    for group,seed_flag in [("frozen_seeds",True),("intermediate",False)]:
        rows=[d for d in summary if (d["id"] in ids)==seed_flag]
        strata[group]=dict(papers=len(rows),**{k:sum(d[k] for d in rows)
            for k in ("references","entries_with_context","repeated_exact_window_instances")})
    assert all(r.get("resolver_revision")==3 for r in identities)
    result=dict(physical_requests=len(receipts),status_by_host={h+"/"+s:n for (h,s),n in sorted(counts.items())},
                response_body_bytes=bytes_total,keys_in_v2_resolutions_and_materials=len(used_v2),
                seeds=dict(total),material_totals=strata,materials=summary,html_target_spot_checks=anchor_examples,verified_local_bodies=verify_bodies,
                resolution_rows=len(identities),unresolved_breakdown=dict(unknown_reasons),identity_match_methods=dict(Counter(r.get("match_method","unresolved") for r in identities)))
    save(HERE/"provider-audit.json",result)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--verify-bodies",action="store_true",help="Read locally cached bodies, reparse, verify hashes and anchor targets")
    out=audit(parser.parse_args().verify_bodies)
    print(out["physical_requests"],out["status_by_host"],out["seeds"])
