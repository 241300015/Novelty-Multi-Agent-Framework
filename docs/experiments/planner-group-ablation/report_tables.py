"""Generate descriptive tables from the frozen outputs of both Planner models."""
from collections import Counter
from pathlib import Path
import json
from plan import HERE, load

def frac(n,d):
    return f"{n}/{d}" if d else "—"

def table(headers,rows):
    return "\n".join("| "+" | ".join(str(x) for x in row)+" |" for row in [headers,["---"]*len(headers),*rows])

def tables(model,d):
    m=load(d/"metrics.json")
    rows=m["runs"]
    def write(title,headers,records):
        return f"### {title}\n\n"+table(headers,records)+"\n"
    plan_rows=[]
    search_rows=[]
    for a,b in m["arms"].items():
        selected=[r for r in rows if r["arm"]==a]
        raw=b["group_distribution"]
        plan_rows.append([a,frac(b["valid"],b["total"]),frac(b["valid"],b["total"]),0,
                         ", ".join(f"{k}组×{v}" for k,v in sorted(raw.items())),
                         sum(r['malformed_routes'] for r in selected),b['tokens']['prompt_tokens'],
                         b['tokens']['completion_tokens']])
        search_rows.append([a,frac(b["zero"],b["ok"]),b["queries"]-b["ok"],b["raw_hits"],b["unique_hits"],
                            b["unique_pool"],frac(b["positive"],b["screened"]),
                            frac(b["new_vs_A_positive"],b["new_vs_A"]) if a!="A" else "基准"])
    out=f"## {model}\n\n"
    out+=write("规划",["组","首次合法","最终成功","修复","原始可辨认分组数","结构无法计数的路线","输入 tokens","输出 tokens"],plan_rows)
    out+="\n"+write("成功规划的实际检索",["组","零命中/成功查询","失败请求¹","返回条目","各计划去重数之和","跨重复唯一候选²","初筛相关/已筛排名项³","较 A 新增中相关/新增"],search_rows)
    labels=load(d/"screening.json")
    case_rows=[]
    for case in dict.fromkeys(r["case"] for r in rows):
        for arm in "ABCD":
            block=[r for r in rows if r["case"]==case and r["arm"]==arm]
            ids={work for r in block for work in r["ranking"]}
            grades=Counter(labels[case][work]["grade"] for work in ids)
            case_rows.append([case,arm,sum(r["valid"] for r in block),
                sum(r["positive"]>0 for r in block),len(ids),grades["direct"],grades["component"],grades["unclear"]])
    out+="\n"+write("每题三次运行及去重候选初筛",["案例","组","合法次数","找到相关候选次数","唯一候选",
         "直接可比","技术部件相关","证据不清"],case_rows)
    qualities=[]
    for a in "ABCD":
        for c in ("dev-01","dev-02"):
            subset=[r for r in rows if r['case']==c and r['arm']==a]
            hits=[x["known"] for x in subset]
            qualities.append([a,c,sum(x["valid"] for x in subset),sum(h["core_hits"] for h in hits),
                         sum(h["partial_hits"] for h in hits),
                         "/".join(str(h["first_core_rank"] or "—") for h in hits)])
    out+="\n"+write("冻结书目标注的命中次数",["组","案例","成功计划/3 的分子","核心命中","部分命中","三次首个核心排名"],qualities)
    pair_groups=[]
    for tag in ("first_two","leave_one"):
        for scope in ("current","historical"):
            prs=[r for r in m["pairs"] if r["comparable"] and
                (r["variant"]=="first_two" if tag=="first_two" else r["variant"].startswith("drop_"))
                and ((r["arm"]=="historical")== (scope=="historical"))]
            if not prs:continue
            n=len(prs)
            pair_groups.append([scope,tag,n,sum(r['before']==0 for r in prs),sum(r['after']==0 for r in prs),
                sum(r['before']==0 and r['after']>0 for r in prs),
                sum(r['after']==0 and r['before']>0 for r in prs),
                sum(r['positive_before'] for r in prs),sum(r['positive_after'] for r in prs),
                sum(r['known_before'] for r in prs),sum(r['known_after'] for r in prs)])
    out+="\n"+write("同一路线受控删组",["来源","变体","配对数","原式零","删后零","零转有","有转零","原式初筛相关","删后初筛相关","原式书目命中","删后书目命中"],pair_groups)
    return out

if __name__=="__main__":
    sections=[tables("OpenAI GPT-6 Luna",HERE/"data"),tables("本地端点 Qwen2.5-7B-Instruct",HERE/"local-data")]
    (HERE/"tables.md").write_text("# 概念组数量约束实验明细\n\n"+"\n".join(sections)+
        "\n¹ 失败请求不计为零命中。² 按案例和 arXiv 工作 ID 去重，每次规划最多保留 20 篇。³ 同一候选跨不同规划可以重复计数。书目采用 Benchmark 冻结的每题 1 篇核心、2 篇部分相关；失败规划按端到端零命中计。删组表中同一原式在不同删除位置重复出现，不作为独立样本推断。\n")
