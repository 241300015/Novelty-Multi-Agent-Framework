"""Independent case/work evidence audit. Assessment inputs are distinct from downstream inputs.

Use 'inspect WORK' for version-pinned method passages and 'build' to bind assessments to
dated source excerpts. The parser for this independent audit uses no generated summaries.
"""
import argparse
import hashlib
import json
import os

from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = HERE.parent / "materials" / "index.json"
CACHE = Path(os.environ.get("NOVELTY_CT_BODY_CACHE", Path.home()/".cache/novelty-citation-study-v1"))
CUTOFF = {"dev-01":"2020-10-21", "dev-02":"2021-06-16", "dsgnn":"2023-04-07","sketch-dbh":"2023-04-07"}
CUES = {"dev-01":("patch","pixel","attention","linear","token","classif","transformer"),
        "dev-02":("adapt","weight","fine-tun","low-rank","frozen","linear","matrix","transformer"),
        "dsgnn":("graph","worker","gradient","batch","partition","attention","sketch","simhash"),
        "sketch-dbh":("partition","stream","sketch","heavy hitter","degree","balance","heap","replica")}
def load_json(path):
    return json.loads(path.read_text())
def sha(data):
    return hashlib.sha256(data).hexdigest()
def norm(s):
    return " ".join(s.replace("\xad","").split())
def paragraphs(m):
    from lxml import html
    import pymupdf
    key = m.get("sha256")
    if not key or not (CACHE/key).is_file():
        return []
    data = (CACHE/key).read_bytes()
    if sha(data) != key:
        raise ValueError("Body hash mismatch")
    out = []
    if str(m["format"]).lower() == "html":
        tree = html.fromstring(data)
        for el in tree.xpath("//article//p[not(ancestor::*[contains(@class,'ltx_bibliography')])]"):
            s = norm(el.text_content())
            if s:
                out.append((el.getroottree().getpath(el),s))
    elif str(m["format"]).lower() == "pdf":
        with pymupdf.open(stream=data, filetype="pdf") as doc:
            for i,page in enumerate(doc,1):
                # Retain physical page and block index; restrict to text blocks.
                for j,block in enumerate(page.get_text("blocks",sort=True),1):
                    if block[6] == 0:
                        out.append((f"page {i} block {j}",norm(block[4])))
    return out

def sources(work, case):
    s = []
    if work.get("abstract_date") and work["abstract_date"] <= CUTOFF[case] and work.get("abstract"):
        s.append(("abstract", norm(work["abstract"])))
    if work.get("body_date") and work["body_date"] <= CUTOFF[case]:
        s.extend(paragraphs(work))
    return s

def main():
    cmd = argparse.ArgumentParser()
    cmd.add_argument("mode",choices=["show","build"])
    cmd.add_argument("work",nargs="*")
    args = cmd.parse_args()
    works = load_json(INDEX)["works"]
    sample = load_json(HERE/"sample.json")["works"]
    if args.mode=="show":
        for obs in sample:
            case, wid = obs["case_id"],obs["work_id"]
            if not obs["audited"] or args.work and wid not in args.work:
                continue
            w = works[wid]
            print(case,wid,w["title"])
            text = sources(w,case)
            if text and text[0][0]=="abstract":
                print("abstract",text[0][1][:2300])
            selected = sorted((s for s in text if s[0]!="abstract"),
                key=lambda e: sum(1 for cue in CUES[case] if cue in e[1].lower()),reverse=True)
            for loc,s in selected[:4]:
                print(loc,s[:1200])
        return
    decisions = load_json(HERE/"decisions.json")
    features = load_json(HERE/"rubric.json")["features"]
    rows = []
    for obs in sample:
        case,wid = obs["case_id"],obs["work_id"]
        w = works[wid]
        row = {**obs, "version":w.get("version_url"), "body_sha256":w.get("sha256"),
               "abstract_date":w.get("abstract_date"),"body_date":w.get("body_date"),
               "grade":"unknown","supported_features":[],"partial_features":[],
               "passages":[],"review_source":"not_sampled"}
        if obs["audited"]:
            verdict=decisions[f"{case}/{wid}"]
            assert set(verdict["supported_features"]+verdict["partial_features"]) <= set(features[case])
            available = dict(sources(w,case))
            for locator,quote in verdict["anchors"]:
                if locator == "body":
                    matches = [key for key, text in available.items() if key != "abstract" and quote in text]
                    if not matches:
                        raise ValueError(f"Missing body anchor: {wid} {quote}")
                    locator = matches[0]
                source = available[locator]
                assert quote and source.count(quote)==1, f"Unbound quote {case}/{wid} {locator} {quote}"
                start = source.index(quote)
                row["passages"].append({"locator":locator,"quote":quote,"normalized_start":start,
                    "normalized_end":start+len(quote),"passage_sha256":sha(source.encode())})
            if verdict["grade"] != "unknown" and not row["passages"]:
                raise ValueError("Substantive assessment missing a bound passage")
            row.update({k:verdict[k] for k in ("grade","supported_features","partial_features","reason")})
            row["review_source"]="agent-reviewed"
        rows.append(row)
    (HERE/"support.jsonl").write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in rows))

if __name__=="__main__":
    main()
