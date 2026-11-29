"""Readable tables from primary outcomes and costs. No online requests."""
from collections import Counter
from metrics import HERE, OUT, read


def mdtable(header, rows):
    return "\n".join("| " + " | ".join(map(str, line)) + " |" for line in [header, ["---"]*len(header), *rows])


def totals(r):
    p,d = r["model_cost"]["planner"], r["model_cost"]["decision"]
    return [p[k]+d[k] for k in ("calls","prompt_tokens","completion_tokens","seconds")]


def build():
    blocks = read(OUT/"aggregates.json")
    lines = ["# 检索策略结果明细",
             "固定草稿只计入通过 B 原始校验的规划。系统级计入每次启动，复用的同一条记录在不同表中展示。等预算每次最多 4 条查询，自然预算最多 12 条。每次最多阅读 20 篇。"]
    for cohort,label in (("fixed","固定草稿"),("system","系统级")):
        lines += ["## "+label]
        for budget,bname in (("equal","等预算"),("natural","自然执行")):
            selected = [r for r in blocks if (r["cohort"],r["case"],r["budget"])==(cohort,"all",budget)]
            outcomes = []
            resource = []
            for r in selected:
                pool,rt = r["pooled"],r["routes"]
                p,d = r["model_cost"]["planner"],r["model_cost"]["decision"]
                _,it,ot,sec = totals(r)
                k = r["top"]["20"]
                outcomes.append([r["model"],r["strategy"],r["attempts"],r["first_planner_valid"],
                                 r["final_valid"],r["starts_with_positive"],r["starts_empty"],r["unique_pool"],
                                 pool.get("direct",0),pool.get("component",0),pool.get("unclear",0),pool.get("unjudged",0),
                                 str(pool.get("positive",0))+"/"+str(r["unique_pool"]),
                                 str(k["known_core"])+"/"+str(k["known_partial"])])
                resource.append([r["model"],r["strategy"],p["calls"],d["calls"],
                                 f'{r["decision_valid"]}/{r["decision_expected"]}' if r["decision_expected"] else "—",
                                 it,ot,round(sec,1),rt["queries"],rt["zero"],rt["errors"],
                                 f'{rt["recovered"]}/{rt["first_zero"]}',r["raw_hits"],k["returned"]])
            lines+=[f"### {bname}",mdtable(["模型","策略","启动","规划合法","决策阶段通过¹","有初筛相关","空排名",
                 "去重候选","直接","部件","证据不清","未评","确认相关/全部候选²","冻结核心/部分命中次数"],outcomes),
                 mdtable(["模型","策略","规划调用","额外调用","有效决策/应决策","输入 token","输出 token","模型耗时合计秒³",
                          "逻辑请求","零查询","出错查询","追加查询恢复/首式零⁴","原始条目","实际排名阅读项"],resource)]
        lines += ["### 逐题覆盖与排名质量"]
        cases=[]
        for r in blocks:
            if r["cohort"]!=cohort or r["case"]=="all": continue
            top=r["top"]
            cases.append([r["model"],r["budget"],r["case"],r["strategy"],
                          f'{r["starts_with_positive"]}/{r["attempts"]}',
                          f'{r["conservative_starts_with_positive"]}/{r["attempts"]}',
                          r["unique_pool"],*[f'{top[str(k)]["positive"]}/{top[str(k)]["returned"]}' for k in (5,10,20)],
                          r["pooled"].get("known_core",0),r["pooled"].get("known_partial",0)])
        lines += [mdtable(["模型","预算","案例","策略","相关启动","排除后修订版本","独立候选","前5相关/占位","前10相关/占位",
                           "前20相关/占位","唯一核心","唯一部分相关"],cases)]
    lines += ["## 同草稿三组路线的配对"]
    prs=read(OUT/"paired-routes.json")
    losses=read(OUT/"displacement.json")
    pairs=[]
    for model in ("luna","qwen"):
        for budget in ("equal","natural"):
            for st in ("C","D","E","G"):
                trial=[p for p in prs if p["model"]==model and p["budget"]==budget and p["strategy"]==st and p["groups"]==3]
                basezero=[p for p in trial if p["b_query_ok"] and p["b_zero"]]
                if not trial:continue
                dropped=[w for row in losses if row["model"]==model and row["budget"]==budget and row["strategy"]==st for w in row["lost"]]
                pairs.append([model,budget,st,len(trial),len(basezero),sum(p["comparable_route"] for p in basezero),
                              sum(p["found"] for p in basezero),sum(p["positive"] for p in basezero),
                              sum(w["grade"]=="direct" for w in dropped),
                              sum(w["grade"] in {"direct","component"} for w in dropped),
                              sum(w["retrieved_by_strategy"] for w in dropped)])
    lines+=[mdtable(["模型","预算","策略","三组路线","B 原式零","其中实查成功","恢复候选","恢复相关","B 的直接文献跌出次数",
                     "B 的相关文献跌出次数","所有跌出中仍由该策略检出的次数"],pairs),
            "配对恢复按路线计，分母包含策略未能执行的路线。最后三列按同草稿前 20 名的跨启动出现次数计，单列仍被检出却排在窗口外的文献，以区别查询替换造成的丢失。"]
    lines += ["¹ 通过指基础规划有效，且需要的额外决策成功。G 的决策失败时保留已取得的主查询结果。",
              "² 确认相关/全部候选是保守比例。证据不清和未评分别列出。排除未决项的比例及上下界见 aggregates.json；只有有冻结标注的题目可以解释冻结命中。",
              "³ 同一计划在不同组和预算中重复使用。此处是模拟该策略需要的逻辑调用总量及源调用时间，不能跨行相加当作实际账单。Provider 时间在 JSON 中按同样规则提供。",
              "⁴ 以每个策略自己首个查询零命中的路线为分母，恢复指后续出现至少一篇候选。C 和 D 的同草稿 B 原式零命中恢复见 paired-routes.json。候选去重按案例及 arXiv 工作标识。"]
    (OUT/"tables.md").write_text("\n\n".join(lines)+"\n")


if __name__=="__main__":
    build()
