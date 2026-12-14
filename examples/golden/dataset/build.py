"""Build the small development release without importing the production package."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
VERSION = "0.2.0"
SAMPLES = {"0.1.0": ("s13", "s15", "s17"),
           "0.2.0": ("s06", "s13", "s15", "s16", "s17")}
LABELS = ("met", "omitted", "contradicted")


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(row):
    return json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def make(version=VERSION):
    tables = {name: [] for name in ("inputs/papers", "inputs/planner", "inputs/reading",
                                    "inputs/quiz", "keys/points", "keys/quiz", "keys/reading")}
    english = load(HERE/"planner_en.json")
    groups = []
    for name in SAMPLES[version]:
        sid = name.upper()
        folder = ROOT/name
        case = load(folder/"case.json")
        pdf = (folder/case["paper"]).resolve()
        require(sha(pdf.read_bytes()) == case["sha256"], sid + " PDF")
        cal = load(folder/"calibration.json")
        labels = {(r["point"], r["feature"]): r for r in cal}
        require(len(labels) == len(cal) == sum(len(p["required"]) for p in case["points"]), sid)
        if name == "s17":
            plan = load(folder/"trajectory.json")
            snap = load(folder/"snapshot.json")
            controls = load(folder/"academic.json")["by_point"]
            cutoff, target = case["cutoff_exclusive"], case["exclude"][0]
            pages = 74
            readings = [dict(point=r["novelty_point_id"], arxiv=r["arxiv_id"],
                             title=snap["candidates"][r["arxiv_id"]]["title"],
                             claim=r["main_contribution"], overlap=r["overlap"], limit=r["difference"],
                             origin="route_union", scope="abstract") for r in plan["readings"]]
        else:
            plan = load(folder/"plan.json")
            cutoff, target = plan["cutoff"], plan["target"]
            controls = case.get("controls_by_point", {"NP-1": plan["controls"]})
            require(set(controls) <= {p["id"] for p in case["points"]} and
                    sorted(u for ids in controls.values() for u in ids) == sorted(plan["controls"]),
                    sid + " controls")
            pages = case["pages"]
            readings = load(folder/"readings.json")
        groups.append(dict(sample=sid, group=sid, pages=pages, pdf_sha256=case["sha256"],
                           cutoff_exclusive=cutoff, same_study_arxiv=target))
        tables["inputs/papers"].append(dict(sample=sid, pdf=pdf.relative_to(ROOT.parent.resolve()).as_posix()))
        for p in case["points"]:
            pid = p["id"]
            uid = f"{sid}/{pid}"
            if name == "s17":
                en = snap["planner_inputs"][pid]
                claim, features = en["claim_en"], en["technical_features_en"]
                routes = p["routes"]
            else:
                claim, features = english[uid]
                routes = [r for r in plan["routes"] if r["point"] == pid]
            task = dict(id=uid, task_id="T-1", language="en", claim=claim, features=features)
            tables["inputs/planner"].append(task)
            required = []
            for i, fact in enumerate(p["required"], 1):
                feature = f"F{i}"
                row = labels[pid, feature]
                require(1 <= row["page"] <= pages and set(row["examples"]) == set(LABELS), uid)
                required.append(dict(feature=feature, fact=fact, page=row["page"], basis=row["basis"]))
                for label, text in row["examples"].items():
                    qid = sha(encode([uid, feature, text]).encode())[:16]
                    tables["inputs/quiz"].append(dict(id=qid, fact=fact, response=text))
                    tables["keys/quiz"].append(dict(id=qid, point=uid, feature=feature, label=label))
            refs = sorted((r for r in readings if r["point"] == pid), key=lambda r:r["arxiv"])
            require(len(routes) == 3 and len(features) == len(required) and refs, uid)
            tables["inputs/reading"].append(dict(id=uid, task_id="T-1", claim=p["claim"],
                references=[dict(arxiv=r["arxiv"], title=r["title"]) for r in refs]))
            for r in refs:
                tables["keys/reading"].append(dict(id=uid, **{k:r[k] for k in
                    ("arxiv", "origin", "scope", "claim", "overlap", "limit")}))
            tables["keys/points"].append(dict(id=uid, claim=p["claim"], required=required,
                trap=p["trap"], controls=controls.get(pid), routes=[{k:r[k] for k in
                    ("level", "concepts", "verify_on_read")} for r in routes]))
    out = {}
    for key, rows in tables.items():
        if key.endswith("/quiz"):
            rows.sort(key=lambda r:r["id"])
            require(len(set(r["id"] for r in rows)) == len(rows), "duplicate quiz ID")
        out[key+".jsonl"] = "".join(encode(r)+"\n" for r in rows).encode()
    manifest = dict(version=version, split="development", groups=groups,
                    files={k:dict(sha256=sha(v), rows=v.count(b"\n")) for k,v in out.items()})
    out["manifest.json"] = (json.dumps(manifest, indent=2, ensure_ascii=False)+"\n").encode()
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", choices=SAMPLES, default=VERSION)
    parser.add_argument("--export", type=Path, help="create a new directory, never overwrite a release")
    args = parser.parse_args()
    outputs = make(args.version)
    if args.export:
        args.export.mkdir(parents=True, exist_ok=False)
    for name, content in outputs.items():
        if args.export:
            path = args.export/name
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(content)
        else:
            require((HERE/("v"+args.version)/name).read_bytes() == content, "release drift: "+name)
    print("OK", args.version, len(outputs), "files")
