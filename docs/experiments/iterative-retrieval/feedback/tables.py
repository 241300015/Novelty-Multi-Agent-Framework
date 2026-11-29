"""Render the fixed-budget and natural-execution descriptive tables."""
import json
from collections import defaultdict
from pathlib import Path

HERE=Path(__file__).resolve().parent
OUT=HERE/"results"
STEPS=[3,4,6,9,12]
CASES=["sketch-dbh","dsgnn","dev-01","dev-02"]


def records(file):
    return [json.loads(s) for s in (OUT/file).read_text().splitlines()]


def render():
    a=records("aggregates.jsonl")
    index={(r["cohort"],r["model"],r["case"],r["strategy"],r["cap"]):r for r in a}
    lines=["# 反馈执行策略明细","",
        "每格的成功数为最终前 20 名含至少一个已确认直接可比或部件相关候选的启动数。开发题 ViT、LoRA 分别记作 dev-01、dev-02。预算 1 至 12 及自然停止的完整分母、未知、逻辑调用、时长及逐案例结果见 `aggregates.jsonl`。同一草稿的不同预算只是截断。", ""]
    def table(head, rows):
        lines.extend(["| "+" | ".join(head)+" |","| "+" | ".join("---" for _ in head)+" |"])
        lines.extend("| "+" | ".join(map(str,row))+" |" for row in rows)
        lines.append("")
    for cohort in ("system","fixed"):
        lines.extend(["## "+("系统级" if cohort=="system" else "固定合法 B 草稿"),""])
        for model in ("luna","qwen"):
            lines.extend(["### "+model,""])
            ss=sorted({r['strategy'] for r in a if r['cohort']==cohort and r['model']==model})
            def get(strategy,cap,c="all"):
                return index[(cohort,model,c,strategy,cap)]
            table(["策略","启动数","预算 3","4","6","9","12","自然停止查询数","自然去重相关 / 候选","自然直接可比","已知部分 / 核心"],
                ([s,get(s,3)["starts"],*[get(s,k)["starts_positive"] for k in STEPS],
                  n["executed"],f'{n["pool_direct"]+n["pool_component"]}/{n["pool"]}',n["pool_direct"],
                  f'{n["pool_known_partial"]}/{n["pool_known_core"]}'] for s in ss for n in [get(s,"natural")]))
            table(["策略","自然首次相关查询数中位数（达到的启动数）","自然首次直接查询数中位数（达到的启动数）","排名位次中相关 / 已判定","启动时模型调用合计","输入 / 输出 token","源查询秒数合计","规划秒数合计"],
                ([s,f'{n["first_positive_median_if_reached"] or "—"}（{n["first_positive_reached"]}）',
                    f'{n["first_direct_median_if_reached"] or "—"}（{n["first_direct_reached"]}）',
                    f'{n["direct"]+n["component"]}/{n["direct"]+n["component"]+n["incidental"]}',n['model_calls'],
                    f'{n["input_tokens"]}/{n["output_tokens"]}',n["source_seconds"],n["plan_seconds"]] for s in ss for n in [get(s,"natural")]))
            table(["策略","预算","Sketch-DBH","DSGNN","ViT","LoRA","合法但至少一条路线未获得查询机会的启动"],
                ([s,k,*[index.get((cohort,model,c,s,k), {}).get("starts_positive","—") for c in CASES],get(s,k)["starts_with_unvisited_route"]] for s in ss for k in (4,"natural")))
    (OUT/"tables.md").write_text("\n".join(lines).rstrip()+"\n")


if __name__=="__main__":
    render()
