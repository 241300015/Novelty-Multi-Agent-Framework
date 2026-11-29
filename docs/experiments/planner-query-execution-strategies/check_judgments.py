"""Offline reading-check audit on the ranked and retrieved pools. No remote calls."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
EX = HERE / "execution"
READ = lambda p: json.loads(p.read_text())
STOP = set("check if whether verify this method methods paper used uses using include includes approach authors study compare data model models earlier work and or a an the in on for to by is are of with which as through from that between they explicitly how what any such other into use it so all two at also than feature features target concept".split())

def save(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True)+"\n")

def ident(*items):
    return sha256(json.dumps(items,ensure_ascii=False).encode()).hexdigest()[:16]

def tokens(text):
    return {s[:-1] if len(s)>4 and s.endswith("s") else s for s in re.findall(r"[a-z0-9]+",text.lower()) if s not in STOP and len(s)>1}

def quote_options(hit):
    return [hit["title"]] + [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\\])",hit["abstract"]) if s.strip()]

def read_tasks():
    source=READ(EX/"sources.json")
    docs={};tasks={}; rows=[]
    for path in READ(EX/"index.json"):
        run=READ(HERE/path)
        included=set(run["ranked_ids"])
        for r in run["routes"]:
            for q in r["queries"]:
                scoped = [("omitted", " OR ".join(r["groups"][j])) for j in q["check_indices"]]
                check = q.get("check","").strip() or (r.get("verify_on_read","") if not scoped else "")
                if check and check not in {s for _,s in scoped}:
                    scoped.append(("instruction",check))
                if not q["hits"] or not scoped:continue
                k=q["page_key"]
                if k not in docs:
                    docs[k]={h["id"]:h for h in READ(HERE/source[k])["hits"]}
                for kind,scope in scoped:
                    for wid in q["hits"]:
                        hit=docs[k][wid]
                        key=ident(run["case"],scope,wid)
                        opts=quote_options(hit)
                        if key in tasks and tasks[key]["sentences"] != opts:
                            key=ident(run["case"],scope,wid,opts)
                        if key not in tasks:
                            words=tokens(scope)
                            best=max(range(len(opts)),key=lambda i:(len(words&tokens(opts[i]))/max(len(words),1),i>0))
                            tasks[key]=dict(key=key,case=run["case"],scope=scope,id=wid,
                                            title=hit["title"],sentences=opts,best=best)
                        rows.append((path,r["level"],q["order"],kind,key,wid in included))
    return tasks,rows

def summary(stats, judgments):
    states = Counter(j["state"] for j in judgments.values())
    lines = ["# 候选摘要核查", "",
             f"本轮共有 {len(judgments)} 个不同的案例、核查条件与论文组合。"
             f"其中 {states['satisfied']} 个有满足证据，{states['not_satisfied']} 个有相反证据，"
             f"{states['unknown']} 个保留未知。全套逐条判断和所引原句见 [check-results.json](check-results.json)。", "",
             "下表使用系统级自然预算运行的前 20 名。每个单元对完全相同的案例、条件和论文去重。"
             "“省略组”按实际省下的词组核查，“阅读问题”按模型整句核查；同一候选可有多项问题。"
             "满足列下的两种独立相关性来自候选盲评。没有可核查候选的单元省略。", "",
             "| 模型 | 策略 | 核查类型 | 满足 | 不满足 | 未知 | 满足中直接可比 | 满足中部件相关 | 未知中直接可比或部件相关 |",
             "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for s in stats:
        if (s["cohort"],s["budget"],s["window"]) != ("system","natural","ranked"):continue
        grades=s["by_grade"]; good=grades.get("satisfied",{}); unknown=grades.get("unknown",{})
        vals=[s["model"],s["strategy"],"省略组" if s["kind"]=="omitted" else "阅读问题",
              *(s["states"].get(k,0) for k in ("satisfied","not_satisfied","unknown")),
              good.get("direct",0),good.get("component",0),unknown.get("direct",0)+unknown.get("component",0)]
        lines.append("| "+" | ".join(map(str,vals))+" |")
    lines.extend(["","固定草稿与系统级、等预算与自然预算、全查询窗口与最终阅读窗口的数据分别保存在结果文件中。"
                  "[按案例和路线分拆的状态](check-breakdown.json)可逐项核对。"
                  "分项统计间存在重复观测，不宜相加后作为独立样本。", "",
                  "实际检索仍按原排序合并。对核查状态的描述性观察不直接估计以它重排序后的收益。"
                  "判定口径与证据边界见 [摘要核查预案](check-method.md)。"])
    (HERE/"check-summary.md").write_text("\n".join(lines)+"\n")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prepare",action="store_true")
    ap.add_argument("--show",nargs=2,type=int)
    ap.add_argument("--full",nargs="+",type=int)
    ap.add_argument("--rate",nargs=2,metavar=("START","CODES"))
    ap.add_argument("--publish",action="store_true")
    a=ap.parse_args()
    dst=HERE/"check-review.json"; log=HERE/"check-codes.json"
    tasks,index=[],{}
    if dst.exists():tasks=READ(dst); index={t["key"]:t for t in tasks}
    if a.prepare:
        current,_=read_tasks()
        tasks.extend(sorted((t for k,t in current.items() if k not in index),
                     key=lambda t:(t["case"],t["scope"],t["key"])))
        save(dst,tasks)
    labels=READ(log) if log.exists() else {}
    if a.show:
        prev=""
        for i in range(a.show[0],min(len(tasks),a.show[1])+1):
            t=tasks[i-1]
            if prev!=t["scope"]: print(t["case"],t["scope"]);prev=t["scope"]
            print(i,t["title"][:92],"|",t["sentences"][t["best"]][:210])
    if a.full:
        for i in a.full:
            t=tasks[i-1];print(i,t["scope"],*enumerate(t["sentences"]),sep="\n")
    if a.rate:
        start,codes=a.rate
        for i,code in enumerate(codes.split(),int(start)):
            t=tasks[i-1]
            m=re.fullmatch(r"([yun])(\d+(?:,\d+)*)?",code)
            if not m:raise ValueError(code)
            state={"y":"satisfied","u":"unknown","n":"not_satisfied"}[m[1]]
            parts=([int(v) for v in m[2].split(",")] if m[2] else [t["best"]]) if state!="unknown" else []
            labels[t["key"]]={"state":state,"quotes":[t["sentences"][j] for j in parts]}
        save(log,labels)
    if a.publish:
        current,rows=read_tasks()
        assert set(current)<=set(labels),f"unreviewed {len(set(current)-set(labels))}"
        for key,t in current.items():
            assert all(quote in t["sentences"] for quote in labels[key]["quotes"]), key
        ratings=READ(HERE/"ratings.json"); groups=defaultdict(set); occurrences=Counter(); breakdown=defaultdict(set)
        for path,level,order,kind,key,in_rank in rows:
            runpath=Path(path);cohort,model=runpath.parent.parts[-2:]
            stem=runpath.stem.split("-");strategy,rep,budget=stem[-3:]
            for window in (["all","ranked"] if in_rank else ["all"]):
                cell=(cohort,model,strategy,budget,kind,window)
                groups[cell].add(key);occurrences[cell]+=1
                breakdown[(*cell,current[key]["case"],level)].add(key)
        stats=[]
        for cell,keys in sorted(groups.items()):
            count=Counter(); joint=defaultdict(Counter)
            for k in keys:
                t=current[k];state=labels[k]["state"];count[state]+=1
                grade=ratings.get(t["case"],{}).get(t["id"],{}).get("grade","unjudged")
                joint[state][grade]+=1
            stats.append(dict(zip(("cohort","model","strategy","budget","kind","window"),cell),
                              occurrences=occurrences[cell],unique=len(keys),states=count,by_grade=joint))
        fields=("cohort","model","strategy","budget","kind","window","case","level")
        save(HERE/"check-breakdown.json", [
            dict(zip(fields,cell), states=Counter(labels[k]["state"] for k in keys))
            for cell,keys in sorted(breakdown.items())])
        result={k:{"case":v["case"],"id":v["id"],"check":v["scope"],**labels[k]} for k,v in sorted(current.items())}
        save(HERE/"check-results.json",dict(stats=stats,judgments=result))
        summary(stats,result)
    print(len(labels),"graded /",len(tasks),"indexed")

if __name__=="__main__":main()
