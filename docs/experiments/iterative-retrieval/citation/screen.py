"""Offline case/work screening; no retrieval, strategy inputs, or frozen core labels."""
import argparse
import hashlib
import json
import re
import subprocess
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = "7892cacb79f12e5cd9ba8f0471a7cafa9ac664a6"
OLD = "docs/experiments/planner-group-ablation/"
OLD2 = "docs/experiments/planner-query-execution-strategies/"


def old_json(file):
    raw = subprocess.check_output(["git","show",f"{PREVIOUS}:{file}"],cwd=HERE)
    return json.loads(raw)


def key_for(case, identifier):
    return hashlib.sha256(f"citation-blind-1/{case}/{identifier}".encode()).hexdigest()[:20]


def read(path):
    return json.loads(path.read_text())


def save(path, value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    tmp = path.with_suffix(".tmp")
    tmp.write_text(raw)
    tmp.replace(path)


def title_key(s):
    return "".join(c for c in unicodedata.normalize("NFKC", s).casefold() if c.isalnum())


def arxiv(row):
    for val in (row.get("arxiv_id"), row.get("work_id"), row.get("doi")):
        match = re.fullmatch(r"(?:arxiv:|https?://arxiv\.org/abs/|(?:https?://doi\.org/)?10\.48550/arxiv\.)?(\d{4}\.\d{4,5})(?:v\d+)?", str(val).strip(), re.I)
        if match:
            return match[1]
    return None


def evidence_digest(row):
    fields = [row.get(k) or "" for k in ("title","abstract","evidence_version","abstract_date")]
    return hashlib.sha256(json.dumps(fields,ensure_ascii=False).encode()).hexdigest()


def screen(input_path, limit, decisions, full):
    rows = read(input_path)
    pool = {}
    for row in rows:
        case, work = row["case"], row["work_id"]
        key = key_for(case, work)
        if key in pool:
            raise ValueError(f"non-unique case/work {key}")
        pool[key] = row
    old_labels = old_json(OLD2+"ratings.json")
    old_versions = old_json(OLD2+"metadata-versions.json")
    old_papers = {(r["case"],r["id"]):r for r in old_json(OLD+"blind-index.json")}
    extra_path = HERE / "blind-decisions.json"
    extras = read(extra_path) if extra_path.exists() else {}
    known = {}
    for key, row in pool.items():
        case, wid = row["case"], arxiv(row)
        old_doc = old_papers.get((case,wid))
        old_rating = old_labels.get(case,{}).get(wid)
        title = row.get("title") or ""
        abstract = row.get("abstract") or ""
        old_version = old_versions.get(case,{}).get(wid, {})
        supplied_version = row.get("evidence_version") or "unspecified"
        dated_text = bool(row.get("abstract_date") and row.get("cutoff")
                          and row["abstract_date"] <= row["cutoff"])
        can_reuse = old_version.get("v1_within_cutoff") and (
            not old_version["post_cutoff_revision"] or (supplied_version == "arxiv_v1" and abstract.strip() and dated_text))
        if can_reuse and old_doc and old_rating and title_key(title)==title_key(old_doc["title"]) and (
                not abstract or title_key(abstract)==title_key(old_doc["abstract"])):
            known[key] = dict(grade=old_rating["grade"],reason=old_rating["reason"],
                              quote=old_rating["quote"],source="frozen_case_work_title_match",
                              metadata_source=PREVIOUS,profile="archived_title_abstract")
        elif supplied_version in {"post_cutoff_revision","metadata_only"} or not dated_text:
            known[key] = dict(grade="unclear",reason="No verified technical content for the dated candidate version",
                              quote="",source="historical_evidence_missing",profile="metadata_only")
        elif not abstract.strip():
            known[key] = dict(grade="unclear",reason="No cached abstract or matching archived abstract",
                              quote="",source="missing_metadata",profile="title_only" if title else "missing")
    for key, grade, reason, quote in decisions or []:
        if key in known:
            raise ValueError("Frozen and metadata-only entries are not open for manual edits")
        if grade not in {"direct","component","incidental","unclear"} or not reason or not quote:
            raise ValueError("Need a rubric grade, reason, and exact evidence quote")
        row = pool[key]
        if quote not in row["title"]+" "+row["abstract"]:
            raise ValueError(f"Invalid quote for {key}")
        extras[key] = dict(grade=grade,reason=reason,quote=quote,
                           source="blinded_metadata_review",profile="title_abstract",evidence_sha256=evidence_digest(row))
    if decisions:
        save(extra_path,extras)
    active = {k:v for k,v in extras.items() if k in pool and v.get("evidence_sha256")==evidence_digest(pool[k])}
    for key in sorted(set(pool)-set(known)-set(active))[:limit]:
        r = pool[key]
        print(key,r["case"],r["title"],r["abstract"] if full else r["abstract"][:1000],sep=" | ")
    ratings = {}
    for key,row in pool.items():
        grade = known.get(key, active.get(key))
        if grade:
            ratings.setdefault(row["case"],{})[row["work_id"]] = dict(**grade,
                evidence_version=row.get("evidence_version") or "display_version_unspecified")
    save(HERE/"ratings.json",ratings)
    print("pool",len(pool),"rated",sum(map(len,ratings.values())),
          "to_review",len(set(pool)-set(known)-set(active)))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=HERE/"screen-input.json")
    p.add_argument("--show",type=int,default=0)
    p.add_argument("--full",action="store_true")
    p.add_argument("--label",nargs=4,metavar=("KEY","GRADE","REASON","QUOTE"),action="append")
    a=p.parse_args()
    screen(a.input,a.show,a.label,a.full)
