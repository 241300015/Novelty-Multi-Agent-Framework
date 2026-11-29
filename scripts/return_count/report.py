"""Rebuild paired return-count analyses strictly from frozen inputs and observed outcomes."""
import argparse
import csv
from collections import Counter, defaultdict
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile


CASES = {"dev-01": "ViT", "dev-02": "LoRA", "sketch-dbh": "Sketch-DBH", "dsgnn": "DSGNN"}
TOKENS = ("input_tokens", "output_tokens", "cached_input_tokens",
          "cache_write_input_tokens", "reasoning_tokens")
POSITIVE = {"supported_full", "supported_component"}


def read(path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def lines(path):
    if not path.is_file():
        return []
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def index(rows, key):
    result = {}
    for row in rows:
        value = row[key]
        if value in result:
            raise ValueError(f"Duplicate {key}: {value}")
        result[value] = row
    return result


def group(rows, key):
    result = defaultdict(list)
    for row in rows:
        result[row[key]].append(row)
    return result


def save_csv(path, rows):
    fields = list(dict.fromkeys(k for r in rows for k in r))
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (list,dict)) else v
                             for k, v in row.items()})


def canonical(value):
    return re.sub(r"(?<=\d)v\d+$", "", str(value).lower().removeprefix("arxiv:"))


def cash_sum(items):
    return sum((Decimal(str(value)) for value in items if value is not None), Decimal("0"))


def usage(rows):
    dispatched = [r for r in rows if r["transport_invoked"] is True]
    result = dict(calls_dispatched=len(dispatched),
                  calls_prevented=sum(r["transport_invoked"] is False for r in rows),
                  retries=sum(bool(r.get("retry_of")) for r in dispatched),
                  known_charge_rmb=cash_sum(r.get("usage_estimated_charge") for r in dispatched),
                  unpriced_calls=sum(r.get("usage_estimated_charge") is None for r in dispatched),
                  reserved_rmb=cash_sum(r.get("reserved_charge") for r in rows),
                  billed_rmb=None)
    for field in TOKENS:
        reported = [r[field] for r in dispatched if r.get(field) is not None]
        result[field + "_known"] = sum(reported) if reported or not dispatched else None
        result[field + "_unreported_calls"] = len(dispatched) - len(reported)
    return result


def cost_sources(root):
    pools = read(root/"freeze"/"pools.json", {})
    planner = [pool["historical_planner_cost"] for strategies in pools.values() for pool in strategies.values()]
    receipts = [read(path) for path in sorted((root/"materials"/"receipts").glob("*.json"))]
    historical = {k:sum(p[k] for p in planner) for k in ("model_calls","input_tokens","output_tokens","historical_auth_retries")}
    materials = read(root/"materials"/"index.json",{}).get("works",{})
    return historical, Counter(r["origin"] for r in receipts), Counter(r["body_status"] for r in materials.values())


def read_metrics(raw_dir, metrics):
    result = read(raw_dir/"research-result.json")
    adjudication = read(raw_dir/"adjudication.json")
    metrics = dict(metrics)
    if result is None:
        return metrics
    aliases = {}
    for bundle in result.get("research_bundles", []):
        for work in bundle["works"]:
            for ident in work["identifiers"]:
                if ident["namespace"].lower() == "arxiv":
                    aliases[work["work_id"]] = canonical(ident["value"])
    def work(w):
        return aliases.get(w, canonical(w))
    records = [r for r in result["read_results"] if r["char_end"] > r["char_start"]]
    def ids(roles):
        return sorted({work(r["work_id"]) for r in records if r["role"] in roles})
    metrics.update(researcher_abstract_read_ids=ids({"abstract"}), researcher_body_read_ids=ids({"full_text","extracted_text"}),
                   researcher_read_work_ids=sorted({work(r["work_id"]) for r in records}),
                   researcher_read_segments=len(records), researcher_read_chars=sum(r["char_end"]-r["char_start"] for r in records),
                   built_cards=len(result["evidence_cards"]), researcher_status=result["status"],
                   researcher_steps=result["steps_used"])
    if adjudication is not None:
        metrics.update(adjudication["metrics"])
        for field in ("reviewer_read_work_ids", "reviewer_adopted_work_ids","gate_accepted_adopted_work_ids"):
            if field in metrics:
                metrics[field] = sorted({work(w) for w in metrics[field]})
    return metrics


def public_readings(root, runs):
    """Export IDs/counts from private Reader receipts; standalone public replay uses the same projection."""
    path = root/"reading-metrics.jsonl"
    exported = index(lines(path),"physical_run_id")
    for rid,run in runs.items():
        raw = root/run.get("raw_dir","raw/"+rid)
        if not (raw/"research-result.json").exists():
            continue
        measured = read_metrics(raw,run.get("metrics",{}))
        hashes = {name:hashlib.sha256((raw/name).read_bytes()).hexdigest()
                  for name in ("research-result.json","adjudication.json") if (raw/name).is_file()}
        exported[rid] = {"physical_run_id":rid,"source_sha256":hashes,"metrics":measured}
    if exported:
        encoded = "".join(json.dumps(exported[k],ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n"
                          for k in sorted(exported))
        if not path.exists() or path.read_text(encoding="utf-8")!=encoded:
            path.write_text(encoded,encoding="utf-8")
    return exported


def observed(run, cells, calls, audit, supports, completeness, rejected, losses, readings):
    rid = run["physical_run_id"]
    case = run["case_id"]
    status = run["status"]
    selected = set(map(canonical, cells[0]["selected_ids"]))
    metrics = readings.get(rid, {}).get("metrics", run.get("metrics", {}))
    base = dict(status=status, stop_reason=run.get("stop_reason"), elapsed_seconds=run.get("elapsed_seconds"), **usage(calls))
    metric_fields = ("draft_cards", "correction_draft_cards", "built_cards", "validator_accepted_cards", "reviewer_adopted_cards",
                     "researcher_steps", "researcher_status", "researcher_read_segments", "researcher_read_chars",
                     "reviewer_status","reviewer_incomplete_reason","reviewer_adoption_status",
                     "reviewer_read_segments","reviewer_read_chars")
    base.update({k:metrics.get(k) for k in metric_fields})
    for name in ("researcher_abstract_read_ids","researcher_body_read_ids","reviewer_read_work_ids",
                 "gate_accepted_adopted_work_ids"):
        values = metrics.get(name)
        base[name] = values
        base[name.removesuffix("_ids")+"_n"] = len(values) if values is not None else None
    adopted = base["gate_accepted_adopted_work_ids"]
    accepted_rows = [r for r in audit if r.get("adopted")]
    verified = [r for r in accepted_rows if r["audit_status"] in POSITIVE and r.get("locator_verified") is True]
    supported = sorted({canonical(r["work_id"]) for r in verified})
    if adopted is not None and not set(supported) <= set(adopted):
        raise ValueError(f"{rid} audit supports a work outside final adoption")
    if not set(supported) <= selected:
        raise ValueError(f"{rid} audited work outside K")
    # A missing claim review is pending even when the run finished successfully.
    audited_adopted = {canonical(r["work_id"]) for r in accepted_rows}
    decided = (metrics.get("reviewer_adoption_status") == "complete"
               or metrics.get("validator_accepted_cards") == 0)
    adjudicated = (decided and adopted is not None
                      and set(adopted) <= audited_adopted
                      and (not adopted or completeness.get(rid, {}).get("complete") is True)
                      and all(bool(r.get("audit_status")) for r in accepted_rows))
    audit_complete = status == "completed" and adjudicated
    base.update(reviewed_supported_ids=supported if audit_complete or verified else None,
                bounded_valid_works_n=len(supported) if adjudicated else None,
                verified_works_lower_bound=len(supported) if audit_complete or verified else None,
                valid_works_n=len(supported) if audit_complete else None,
                verified_features=sorted({f for r in verified for f in r["supported_features"]})
                                  if audit_complete or verified else None,
                verified_partial_features=sorted({f for r in verified for f in r.get("partial_features",[])})
                                  if audit_complete or verified else None,
                audit_complete=audit_complete, audited_adopted_claims=len(accepted_rows) if audit_complete or accepted_rows else None,
                unsupported_adopted_claims=sum(r["audit_status"] in {"unsupported","contradiction"} for r in accepted_rows)
                                          if audit_complete else None,
                unknown_adopted_claims=sum(r["audit_status"]=="unknown" for r in accepted_rows) if audit_complete else None)
    independent = {canonical(r["work_id"]):r for r in supports if r["case_id"] == case and r["audited"]}
    potential = {w for w,r in independent.items() if r["grade"] in {"full_support","submechanism"}}
    reads = metrics.get("researcher_read_work_ids")
    reviewer_reads = metrics.get("reviewer_read_work_ids")
    base["audited_pool_n"] = len(selected & independent.keys())
    base["audited_positive_outside_pool"] = sorted(potential - selected)
    base["audited_positive_unread"] = None
    base["audited_positive_read_without_verified_adoption"] = None
    base["verified_incorrect_rejections"] = sorted({canonical(r["work_id"]) for r in rejected if r["incorrect"] is True})
    base["verified_technical_false_exclusions"] = sorted({canonical(r["work_id"]) for r in rejected
                                                         if r.get("confirmed_technical_false_exclusion") is True})
    base["unresolved_rejections"] = sorted({canonical(r["work_id"]) for r in rejected if r["incorrect"] is None})
    base["confirmed_support_read_no_card_ids"] = (sorted({canonical(r["work_id"]) for r in losses
        if r["status"]=="independent_passage_read_no_card"}) if losses else None)
    if reads is not None and reviewer_reads is not None:
        seen = set(reads) | set(reviewer_reads)
        base["audited_positive_unread"] = sorted(potential & selected - seen)
        if audit_complete:
            base["audited_positive_read_without_verified_adoption"] = sorted((potential & selected & seen) - set(supported))
    return base


def verify_cells(cells):
    index(cells, "nominal_cell_id")
    expected = {(c, s, k, r) for c in CASES for s in ("A", "FB4") for k in (4, 8, 16) for r in (1, 2)}
    actual = {(r["case_id"],r["strategy"],r["requested_K"],r["downstream_repeat"]) for r in cells}
    if actual != expected or len(cells) != len(expected):
        raise ValueError("Main matrix must include four cases, two strategies, three K values and two repeats")
    for physical, shared in group(cells, "physical_run_id").items():
        specimen = shared[0]
        for row in shared:
            ids = row["selected_ids"]
            if len(ids) != row["actual_n"] or len(set(ids)) != len(ids) or len(ids) > row["requested_K"]:
                raise ValueError(f"{physical} invalid candidate count")
            for key in ("case_id","strategy","downstream_repeat","selected_ids"):
                if row[key] != specimen[key]:
                    raise ValueError(f"{physical} invalid shared input: {key}")


def pairs(rows):
    keys = {(r["case_id"],r["strategy"],r["downstream_repeat"],r["requested_K"]):r for r in rows}
    records = []
    for (case,strategy,repeat,k),a in keys.items():
        candidates = []
        if k < 16:
            candidates.append(("within_strategy_K",(case,strategy,repeat,2*k)))
        if strategy == "A":
            candidates.append(("strategy_A_to_FB4",(case,"FB4",repeat,k)))
        if repeat == 1:
            candidates.append(("repeat_1_to_2",(case,strategy,2,k)))
        for kind,kb in candidates:
            b = keys.get(kb)
            if b is None:
                continue
            same = a["physical_run_id"] == b["physical_run_id"]
            state = ("same_physical_input" if same else
                     "pending_or_technical" if any(r["status"] != "completed" for r in (a,b)) else
                     "audit_pending" if any(r.get("valid_works_n") is None for r in (a,b)) else "comparable")
            d = dict(case_id=case,pair=kind,left=a["nominal_cell_id"],right=b["nominal_cell_id"],
                     left_strategy=strategy,left_k=k,repeat=repeat,left_actual=a["actual_n"],right_actual=b["actual_n"],
                     added_candidates=[w for w in b["selected_ids"] if w not in a["selected_ids"]],comparison_status=state)
            for metric in ("valid_works_n","researcher_body_read_n","calls_dispatched","input_tokens_known","output_tokens_known","known_charge_rmb"):
                av,bv = a.get(metric),b.get(metric)
                d["delta_"+metric] = bv-av if av is not None and bv is not None else None
            av,bv = a.get("bounded_valid_works_n"),b.get("bounded_valid_works_n")
            if av is not None and bv is not None:
                d["bounded_observed_delta_works"] = bv-av
                d["bounded_gained_ids"] = sorted(set(b.get("reviewed_supported_ids") or [])-set(a.get("reviewed_supported_ids") or []))
                d["bounded_lost_ids"] = sorted(set(a.get("reviewed_supported_ids") or [])-set(b.get("reviewed_supported_ids") or []))
            if state == "comparable":
                added = sorted(set(b["reviewed_supported_ids"])-set(a["reviewed_supported_ids"]))
                d.update(gained_evidence=added,lost_evidence=sorted(set(a["reviewed_supported_ids"])-set(b["reviewed_supported_ids"])),
                         gained_evidence_from_new_candidates=sorted(set(added)&set(d["added_candidates"])),
                         gained_features=sorted(set(b["verified_features"])-set(a["verified_features"])),
                         gained_partial_features=sorted(set(b["verified_partial_features"])-set(a["verified_partial_features"])))
            records.append(d)
    return records



def display(value):
    if value is None:
        return "—"
    if isinstance(value, Decimal):
        return format(value, "f")
    return str(value)


def reference_table(rows):
    out = ["| 案例 | 策略 | K | 实际候选数 | 正常完成 / 两次重复 | 摘要实际读取数¹ | 正文实际读取数¹ | 有效采用作品数¹ | 已知估价（元）¹ |",
           "| --- | --- | ---: | ---: | ---: | --- | --- | --- | --- |"]
    for case in CASES:
        for strategy in ("A","FB4"):
            for k in (4,8,16):
                group_rows = sorted((r for r in rows if (r["case_id"],r["strategy"],r["requested_K"]) == (case,strategy,k)),
                                    key=lambda r:r["downstream_repeat"])
                if not group_rows:
                    continue
                n = group_rows[0]["actual_n"]
                finished = sum(r["status"]=="completed" for r in group_rows)
                values = [" / ".join(display(r.get(key)) for r in group_rows) for key in ("researcher_abstract_read_n","researcher_body_read_n","valid_works_n")]
                money = " / ".join(format(r["known_charge_rmb"],".4f") if r.get("known_charge_rmb") is not None else "—" for r in group_rows)
                out.append(f"| {CASES[case]} | {strategy} | {k} | {n} | {finished} / {len(group_rows)} | " + " | ".join(values+[money]) + " |")
    return out


def repeat_disagreement(comparisons):
    decisions = defaultdict(dict)
    for pair in comparisons:
        if pair["pair"] in {"within_strategy_K","strategy_A_to_FB4"}:
            key = (pair["case_id"],pair["pair"],pair["left_strategy"],pair["left_k"])
            decisions[key][pair["repeat"]] = pair["delta_valid_works_n"]
    flipped = []
    for key, repeats in decisions.items():
        if 1 in repeats and 2 in repeats and repeats[1]*repeats[2]<0:
            flipped.append({"case_id":key[0],"pair":key[1],"left_strategy":key[2],"left_K":key[3],
                            "repeat1_effect":repeats[1],"repeat2_effect":repeats[2]})
    return flipped


def calibration(root, cells, runs, calls):
    protocol = read(root/"budget_protocol.json", {})
    archived = protocol.get("calibration",{}) or {}
    pilot = set(archived.get("pilot",{})) or {c["physical_run_id"] for c in cells if c["batch"]=="pilot"}
    primary_n = len({c["physical_run_id"] for c in cells})
    completed = [r for r in pilot if r in runs and runs[r]["status"]=="completed"]
    by_run = group(calls,"physical_run_id")
    totals = usage(calls)
    out = ["# ViT 首批校准","",f"首批有 {len(pilot)} 个冻结物理输入，{len(completed)} 个正常完成。总预留及估价均以人民币计。","",
           "| 物理运行 | K | 状态 | 已派发调用 | 输入 / 输出已知 tokens | 已知估价（元） | 未计价调用 | 保守预留（元） |",
           "| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |"]
    for rid in sorted(pilot):
        a = usage(by_run[rid])
        k = runs[rid]["requested_K"] if rid in runs else next(c["requested_K"] for c in cells if c["physical_run_id"]==rid)
        out.append(f"| {rid} | {k} | {runs.get(rid,{}).get('status','not_started')} | {a['calls_dispatched']} | "
                   f"{display(a['input_tokens_known'])} / {display(a['output_tokens_known'])} | {a['known_charge_rmb']} | "
                   f"{a['unpriced_calls']} | {a['reserved_rmb']} |")
    out += ["","预留与用量估价分别计算。迟到、失败及缺用量的派发按唯一 call_id 登账；各保留条目见 [模型调用账本](calls.jsonl)。",
            "",f"工程系数为 1.25。预跑工程上限字段为 `{protocol.get('pilot_reservation_cap','见预算协议')}`，账户账单未取得。"]
    if len(completed)==len(pilot) and pilot:
        a = [usage(by_run[rid]) for rid in completed]
        rest = archived.get("remaining_runs",primary_n-len(pilot))
        remaining_reserved = Decimal("1.25") * rest * max(x["reserved_rmb"] for x in a)
        remaining_cost = Decimal("1.25") * rest * max(x["known_charge_rmb"] for x in a)
        out += ["",f"以六次正常完成的最高值估算后续 {rest} 个物理输入，剩余保守预留估算 {remaining_reserved} 元，"
                f"剩余已知估价口径估算 {remaining_cost} 元。若存在未知费用，后者仅代表已知部分。"]
        for k in (4,8,16):
            kruns = {rid for rid in pilot if runs[rid]["requested_K"]==k}
            best = max(usage(by_run[x])["known_charge_rmb"] for x in kruns)
            out.append(f"- K={k} 两次预跑最高已知估价 {best} 元。")
    else:
        out += ["","尚无六份正常完成的首批结果可校准后续运行。后两批费用预测、跨 K 瓶颈比较与是否追加重复仍待定。"]
    if archived:
        out += ["",f"实际推进时的全程预测按协议纳入所有失败预留、未知费用敞口与既有消耗。含 1.25 余量，"
                f"用量口径 {archived['predicted_total_usage_rmb']} 元，保守预留口径 {archived['predicted_total_reservations_rmb']} 元；"
                f"后续可执行：{archived['can_continue']}。见 [冻结预算协议](budget_protocol.json)。"]
    out += ["",f"截至这份快照，全实验已派发 {totals['calls_dispatched']} 次，保守预留 {totals['reserved_rmb']} 元，"
            f"含已知估价 {totals['known_charge_rmb']} 元，另有 {totals['unpriced_calls']} 次派发未计价。"]
    (root/"calibration.md").write_text("\n".join(out)+"\n",encoding="utf-8")


def render(root, rows, runs, calls, pairs_data, audit, supports, block):
    total = usage(calls)
    historical, prep, bodies = cost_sources(root)
    plans = {r["physical_run_id"] for r in rows}
    finished = [r for r in runs.values() if r["status"]=="completed"]
    observed_once = {r["physical_run_id"]:r for r in rows if r["status"]=="completed"}
    comparisons = [p for p in pairs_data if p["comparison_status"]=="comparable"]
    identifiable = Counter((p["left_k"],p["repeat"]) for p in pairs_data
                           if p["pair"]=="within_strategy_K" and p["left_actual"]!=p["right_actual"])
    def tally(kind):
        return sum(r["pair"]==kind for r in comparisons)
    out = ["# 返回文献数与下游证据收益","",
           f"主矩阵包含 {len(rows)} 个名义单元，对应 {len(plans)} 个预登记的独立输入。实际留下 {len(runs)} 份物理尝试记录，"
           f"其中 {len(finished)} 份正常完成。当前主矩阵有 {len(observed_once)} 个正常完成的独立输入，"
           f"其余终止状态另列。全实验记录 {total['calls_dispatched']} 次模型派发。",
           "",f"策略内两个 K 之间已有 {tally('within_strategy_K')} 对完成运行且通过证据复核、实际执行不同的比较。"
           f"同 K 的 A/FB4 对照中有 {tally('strategy_A_to_FB4')} 对达到这一条件。"]
    introduction = out
    status_labels = {"completed":"正常完成","no_candidates":"冻结池为空","budget_truncated":"预算截断",
                     "provider_failure":"服务传输失败","not_started":"尚未启动","started":"运行中"}
    selected = {r["physical_run_id"]:r for r in rows}
    status_counts = Counter(status_labels.get(r["status"],r["status"]) for r in selected.values())
    out = ["","主矩阵最终所用的物理输入按状态分布为 " + "，".join(f"{k} {v} 次" for k,v in sorted(status_counts.items())) + "。"]
    probes = lines(root/"amendment"/"restored1"/"probes.jsonl")
    if probes:
        success = sum(r.get("http_status")==200 and r.get("returned_id")=="gpt-6-luna" for r in probes)
        out += ["",f"传输恢复检查单列了 {len(probes)} 次模型元数据请求，{success} 次 GET 返回 HTTP 200 和预期的 Luna 标识。"
                "GET 成功能确认该时刻可访问模型元数据。能否完成长请求的证据来自随后真实的付费 POST 及其用量回执。"
                "[传输检查回执](amendment/restored1/probes.jsonl)"]
    failures = [r for r in runs.values() if r["status"] not in {"completed","no_candidates","started"}]
    if failures:
        failed_ids = {r["physical_run_id"] for r in failures}
        spent = usage([c for c in calls if c["physical_run_id"] in failed_ids])
        out += ["",f"{len(failures)} 次物理尝试因技术问题终止，已派发 {spent['calls_dispatched']} 次、"
                f"保守预留 {spent['reserved_rmb']} 元、已知估价 {spent['known_charge_rmb']} 元，另有 {spent['unpriced_calls']} 次派发未计价。"
                "这些费用已计入全实验总额。可归因的技术重试使用新编号，原尝试留存于运行账本。"]
    superseded = {r["physical_run_id"] for r in finished if r["physical_run_id"] not in plans}
    if superseded:
        historical_cost = usage([c for c in calls if c["physical_run_id"] in superseded])
        out += ["",f"署名修订后，另有 {len(superseded)} 次旧材料版本下正常完成的物理运行列为校准，"
                f"已知估价 {historical_cost['known_charge_rmb']} 元、预留 {historical_cost['reserved_rmb']} 元。"
                "其数据与真实费用保留在账本，最终材料上的策略比较只使用当前分配的物理运行。"
                "署名修订涉及两种 ViT 的 K=16 视图及 Sketch-DBH FB4 的 K=16 视图。"]
    selected_technical = [r for r in rows if r["status"] not in {"completed","not_started","started","no_candidates"}]
    if selected_technical:
        selected_counts = Counter((r["status"],r["stop_reason"]) for r in {r["physical_run_id"]:r for r in selected_technical}.values())
        out += ["","最终映射中仍有技术截断或异常的条件。其可读范围、读取片段和已知卡数保留在逐单元表中：",""]
        for (state,reason),n in sorted(selected_counts.items(),key=str):
            out.append(f"- {state}：{n} 次物理尝试。记录的停止原因：{reason}。")
        surviving = {r["physical_run_id"]:r["reviewed_supported_ids"] for r in selected_technical if r.get("reviewed_supported_ids")}
        for rid,ids in surviving.items():
            out.append(f"- 截断尝试 {rid} 仍保留了可核验的已采用作品 {', '.join(ids)}，在正常完成配对外单列。")
    exclusion_rows = {(r["physical_run_id"],w) for r in rows for w in r.get("verified_technical_false_exclusions",[])}
    if exclusion_rows:
        ids = ", ".join(sorted({w for _,w in exclusion_rows}))
        out += ["",f"最终映射里经独立核对的元数据技术性误排除共有 {len(exclusion_rows)} 个作品–运行实例，涉及 {ids}。"
                "原件支持仍需与作者、题名和版本身份对应核验。这里单列 Validator 身份匹配损失，与 Reviewer 的语义裁定区分。"
                "[逐项拒绝审计](evaluation/rejection-audit.jsonl)"]
    operational_notes = out
    out = introduction
    if not comparisons:
        out += ["","**当前没有足够的配对证据调整正式 K 或选择 FB4。** 候选数描述的是可供下游读取的范围。"
                "缺少实际运行、阅读和终审复核的条件，其有效证据收益与遗漏率均不可估计。"]
    else:
        out += ["","两次重复、不同 K 的嵌套前缀和同输入共享都按配对呈现。差异须结合下方的来源、运行状态和技术特征逐项解释。"]
        for k in (4,8):
            k_pairs = [p for p in comparisons if p["pair"]=="within_strategy_K" and p["left_k"]==k]
            if k_pairs:
                delta = [p["delta_valid_works_n"] for p in k_pairs]
                costs = [p["delta_known_charge_rmb"] for p in k_pairs if p["delta_known_charge_rmb"] is not None]
                out += ["",f"**K={k}→{2*k}**：在 {len(delta)} 份可比配对中，采用的有效作品数增加 "
                        f"{sum(d>0 for d in delta)} 次、持平 {sum(d==0 for d in delta)} 次、减少 {sum(d<0 for d in delta)} 次。"
                        f"这些配对的已知估价差额合计 {sum(costs,Decimal('0'))} 元。仅含两端均完成且已审的配对。"]
    interpretation = read(root/"scientific-conclusions.json",{})
    snapshot = interpretation.get("snapshot")
    if interpretation and (not snapshot or snapshot=={"physical_attempts":len(runs),"call_rows":len(calls)}):
        out += ["","## 默认值及后续决策",""] + [f"- {entry}" for entry in interpretation["decisions"]]
        out += ["","[执行基线的 Researcher 示例配置](../../../backend/src/novelty_agent_framework/config/agents/researcher.example.json) · "
                "[独立抽审范围与规则](evaluation/README.md)"]
    out += ["",f"就冻结输入而言，八个「案例 × 策略」中，每次重复的 4→8 只有 {identifiable[4,1]} 个扩大了候选集合，"
            f"8→16 只有 {identifiable[8,1]} 个。LoRA 的两种规划各自只给出两篇，无法用本题估计扩大返回数的收益。"]
    out += ["","## 候选上限、实际阅读与有效证据",""] + reference_table(rows)
    out += ["","¹ 斜线两侧分别为下游重复 1 和 2，摘要与正文数分别按 Researcher 的非空读取回执去重。每次已知估价保留四位小数，"
            "完整精度、预留和未知费用另存 CSV。"
            "有效采用为最终采用、引用可定位且经语义复核成立的唯一作品数。破折号表示缺测。"
            "相邻 K 共享同一物理输入时，本表仍展示名义行；费用与样本总数各计一次。",
            "","## 配对增量与关键遗漏",""]
    for case,label in CASES.items():
        both = [r for r in rows if r["case_id"]==case]
        if not both:
            continue
        pools = {}
        for strategy in ("A","FB4"):
            seq = sorted((r for r in both if r["strategy"]==strategy and r["downstream_repeat"]==1),key=lambda r:r["requested_K"])
            pools[strategy] = "→".join(str(r["actual_n"]) for r in seq)
        complete = [p for p in comparisons if p["case_id"]==case and p["pair"]=="within_strategy_K"]
        cross = [p for p in comparisons if p["case_id"]==case and p["pair"]=="strategy_A_to_FB4"]
        out.append(f"- **{label}**：实际 n（K=4、8、16）为 A {pools['A']}、FB4 {pools['FB4']}。"
                   f"可比较的 K 增量 {len(complete)} 对、跨策略 {len(cross)} 对。")
        for p in complete+cross:
            out.append(f"  - {p['left']} → {p['right']}：有效作品差 {p['delta_valid_works_n']}，"
                       f"新增候选首次提供的有效作品 {', '.join(p['gained_evidence_from_new_candidates']) or '无'}，"
                       f"此前已在池中的新增有效作品 {', '.join(sorted(set(p['gained_evidence'])-set(p['gained_evidence_from_new_candidates']))) or '无'}，"
                       f"不再采用 {', '.join(p['lost_evidence']) or '无'}，新覆盖特征 {', '.join(p['gained_features']) or '无'}，"
                       f"新增部分特征支持 {', '.join(p['gained_partial_features']) or '无'}。")
    assessed = [r for r in supports if r["audited"]]
    known = read(root/"evaluation"/"benchmark-known.json",{}).get("cases",{})
    if known:
        out += ["","既有 Benchmark 前作只在此处核对。将每份规划的完整冻结候选池与预标前作取交集，"
                "可区分排序窗口已遗漏的目标与后续可能漏提的证据。",""]
        for case,labels in known.items():
            for strategy in ("A","FB4"):
                row = next(r for r in rows if (r["case_id"],r["strategy"],r["requested_K"])==(case,strategy,16))
                selected = set(row["selected_ids"])
                core = sorted(selected.intersection(labels["core"]))
                partial = sorted(selected.intersection(labels["partial"]))
                out.append(f"- {CASES[case]} {strategy}：核心 {len(core)}/{len(labels['core'])}；部分相关 "
                           f"{len(partial)}/{len(labels['partial'])}（{', '.join(partial) or '无'}）。")
    if assessed:
        out += ["","### 扩大的候选前缀提供了什么可读材料","",
                "以下只计入事先抽样并定位到历史原文的作品。每个数字表示已确认提供完整或部分机制支持的作品数，"
                "分母为该前缀内已抽审的作品数。此表不衡量 Agent 实际读到或正确采用的收益。","",
                "| 案例 | 策略 | K=4 | K=8 | K=16 | 4→8 新入池的已审正例 | 8→16 新入池的已审正例 |",
                "| --- | --- | ---: | ---: | ---: | --- | --- |"]
        for case,label in CASES.items():
            audited = {canonical(r["work_id"]):r for r in assessed if r["case_id"] == case}
            positive = {i for i,r in audited.items() if r["grade"] in {"full_support","submechanism"}}
            for strategy in ("A","FB4"):
                seq = sorted((r for r in rows if r["case_id"]==case and r["strategy"]==strategy and r["downstream_repeat"]==1),
                             key=lambda r:r["requested_K"])
                sets = [set(r["selected_ids"]) for r in seq]
                counts = [f"{len(s & positive)} / {len(s & audited.keys())}" for s in sets]
                adds = [", ".join(sorted((b-a) & positive)) or "无" for a,b in zip(sets,sets[1:])]
                out.append("| " + " | ".join([label,strategy,*counts,*adds]) + " |")
    if observed_once:
        complete = list(observed_once.values())
        stages = [("draft_cards","原始草稿卡"), ("built_cards","正式构建卡"), ("validator_accepted_cards","Validator 通过"),
                  ("reviewer_adopted_cards","Reviewer 采用"), ("valid_works_n","终审证据经复核成立的唯一作品")]
        out += ["","### 证据在哪一步损失","",
                "下列统计按正常完成的物理运行各计一次。同一作品在不同运行中再次得到证据，分别计入这些运行，"
                "不将跨重复的总和解释为不同论文数。","",
                "| 阶段 | 各次运行的已观测数量之和 | 有数值的物理运行 / 正常完成数 |",
                "| --- | ---: | ---: |"]
        for key,label in stages:
            values = [r[key] for r in complete if r.get(key) is not None]
            out.append(f"| {label} | {sum(values) if values else '—'} | {len(values)} / {len(complete)} |")
        n_body = sum(bool(r.get("researcher_body_read_ids")) for r in complete)
        n_abstract = sum(bool(r.get("researcher_abstract_read_ids")) for r in complete)
        observed_none = sum(r.get("draft_cards")==0 for r in complete)
        unique_works = {(r["case_id"],w) for r in complete if r.get("valid_works_n") is not None for w in r["reviewed_supported_ids"]}
        missed = [r["confirmed_support_read_no_card_ids"] for r in complete if r.get("confirmed_support_read_no_card_ids") is not None]
        out += ["",f"{n_abstract} 次正常运行有明确摘要读取，{n_body} 次有明确 Researcher 正文读取，"
                f"{observed_none} 次形成零张初稿卡。某段材料可获取、曾被读取与形成可采用证据分别计数。"
                f"正常完成且已终审的证据合并去重，涉及 {len(unique_works)} 个案例–作品。"
                "下游对空卡返回的 evidence 不足状态，不证明候选正文无法取得。"]
        if missed:
            out += ["",f"独立抽样审核已有 {len(missed)} 份正常运行的遗漏记录。可核验的相关原文短句实际出现在读取回执中、"
                    f"同一作品仍未产卡，共 {sum(map(len,missed))} 次作品–运行事件。"
                    "逐项原句、读取边界、未读及池外情况见[遗漏审计](evaluation/loss-audit.jsonl)。"]
    out += ["",f"独立支持表已审核 {len(assessed)} 个案例–作品组合，其中有 {sum(r['grade'] in {'full_support','submechanism'} for r in assessed)} 个"
            f"达到完整或子机制支持。最终主张审计表存有 {len(audit)} 条映射。已读未采用的作品有多种原因，"
            "只有在原文和拒绝理由逐项审定后才能确认错误拒绝。未抽样或证据缺失的作品保留未知。",
            "","[逐单元阅读、卡片、已知成本与遗漏](results.csv) · [K、策略与重复的逐对增量](comparisons.csv)"]
    out += ["","## 用量与执行状态"] + operational_notes + ["",
            f"按唯一调用计数，已派发 {total['calls_dispatched']} 次，派发前阻止 {total['calls_prevented']} 次，"
            f"调用账本中同次运行内带 retry_of 的请求 {total['retries']} 次；整次运行失败后另起物理编号的恢复记录 "
            f"{len(lines(root/'recovery.jsonl'))} 条。"
            f"已报告输入 / 输出 {display(total['input_tokens_known'])} / {display(total['output_tokens_known'])} tokens；"
            f"对应未报告调用数 {total['input_tokens_unreported_calls']} / {total['output_tokens_unreported_calls']}。"
            f"保守预留 {total['reserved_rmb']} 元，按 usage 计的已知估价 {total['known_charge_rmb']} 元，"
            f"{total['unpriced_calls']} 次派发缺估价。实际账单未知。缓存读、写均是输入细分，reasoning 是输出细分。",
            "",f"实际运行状态计数：{json.dumps(dict(Counter(r['status'] for r in runs.values())),ensure_ascii=False)}。"
            "阶段分项在 [阶段账本](usage-by-phase.csv)，六次预跑见[校准记录](calibration.md)。",
            "",f"原先的八份规划共 {historical['model_calls']} 次模型调用，{historical['input_tokens']} / {historical['output_tokens']} 输入 / 输出 tokens，"
            f"另有 {historical['historical_auth_retries']} 次历史认证重试记录。本轮重新规划为零次。正文登记状态"
            f" {json.dumps(dict(sorted(bodies.items())),ensure_ascii=False)}；一次性材料回执来源"
            f" {json.dumps(dict(sorted(prep.items())),ensure_ascii=False)}。收据跨 K 和重复共用。"
            "独立材料评价为 agent-reviewed，未取得交互式评阅者的模型用量和账户账单。",
            "","## 决策范围","",
            "四题中的两次独立下游重复用于检验工程波动。相同 K 下 A 与 FB4 比较的是两套历史规划及其候选，"
            "两份规划间的差异无法归为单一概念组或查询顺序。"
            "第一份规划池最多 16 篇，无法据此估计超过 16 篇的额外收益。"
            "F 需要自己的冻结规划与独立的同预算运行，当前结果只支持讨论主矩阵所覆盖的方案。"]
    flips = repeat_disagreement(comparisons)
    out += ["",f"在两次重复均可比较且完成语义复核的配对中，有效采用论文数的正负方向翻转 {len(flips)} 处。"
            "持平与正增量交替单独体现为重复差异。是否因关键技术判断分歧需要第三次重复，还须结合逐条原文审计。"]
    for f in flips:
        out.append(f"- {CASES[f['case_id']]} {f['pair']}，{f['left_strategy']}，K={f['left_K']}："
                   f"第一次 {f['repeat1_effect']:+}，第二次 {f['repeat2_effect']:+}。")
    (root/"REPORT.md").write_text("\n".join(out)+"\n",encoding="utf-8")


def generate(root):
    cells = lines(root/"cells.jsonl")
    if not cells:
        raise ValueError("Freeze the nominal cell mapping first")
    # Exclude invalidated v1 material from final comparisons even while its replacement is pending.
    proposals = index(lines(root/"amendment"/"proposed-cells.jsonl"),"nominal_cell_id")
    selected_cells = []
    for c in cells:
        key = c["nominal_cell_id"]
        if key in proposals and c.get("amendment")!=proposals[key]["amendment"]:
            c = {**c,**proposals[key]}
        selected_cells.append(c)
    cells = selected_cells
    verify_cells(cells)
    runs = index(lines(root/"runs.jsonl"),"physical_run_id")
    calls = lines(root/"calls.jsonl")
    index(calls,"call_id")
    support = lines(root/"evaluation"/"support.jsonl")
    audits = lines(root/"evidence-audit.jsonl")
    block = read(root/"dispatch-status.json",{})
    grouped_calls = group(calls,"physical_run_id")
    grouped_audits = group(audits,"physical_run_id")
    shared = group(cells,"physical_run_id")
    completeness = read(root/"evaluation"/"audit-completeness.json",{})
    rejections = group(lines(root/"evaluation"/"rejection-audit.jsonl"),"physical_run_id")
    losses = group(lines(root/"evaluation"/"loss-audit.jsonl"),"physical_run_id")
    readings = public_readings(root,runs)
    outcomes = {rid:observed(run,shared[rid],grouped_calls[rid],grouped_audits[rid],support,completeness,rejections[rid],losses[rid],readings)
                for rid,run in runs.items() if rid in shared}
    rows = []
    for c in cells:
        rid = c["physical_run_id"]
        row = {k:c[k] for k in ("nominal_cell_id","physical_run_id","case_id","strategy","planner_rep","downstream_repeat",
                                 "batch","requested_K","actual_n","selected_ids")}
        row["planned_physical_run_id"] = c.get("planned_physical_run_id",rid)
        row["physical_attempt"] = c.get("physical_attempt",1)
        row["nominal_cells_sharing_run"] = len(shared[rid])
        row.update(outcomes.get(rid,{"status":"not_started","stop_reason":block.get("reason")}))
        rows.append(row)
    # Fixed columns allow downstream tools to distinguish missing measurements even on wholly unrun matrices.
    for row in rows:
        for field in ("researcher_abstract_read_n","researcher_body_read_n","valid_works_n","verified_features","built_cards",
                      "validator_accepted_cards","reviewer_adopted_cards","known_charge_rmb","reserved_rmb"):
            row.setdefault(field,None)
    comparisons = pairs(rows)
    by_phase = group(calls,"phase")
    attempts = []
    for rid,run in sorted(runs.items()):
        item = dict(physical_run_id=rid, nominal_cell_ids=run.get("nominal_cell_ids",[]),
                    case_id=run["case_id"], strategy=run["strategy"], downstream_repeat=run["downstream_repeat"],
                    selected_in_current_matrix=rid in shared,status=run["status"],stop_reason=run.get("stop_reason"),
                    elapsed_seconds=run.get("elapsed_seconds"),**usage(grouped_calls[rid]))
        item["analysis_role"] = ("selected" if rid in shared else
                                 "superseded_material_calibration" if run["status"]=="completed" else
                                 "retained_technical_attempt")
        item["amendment"] = run.get("amendment")
        item["supersedes_physical_run_id"] = run.get("supersedes_physical_run_id")
        attempts.append(item)
    if attempts:
        save_csv(root/"physical-attempts.csv",attempts)
    save_csv(root/"usage-by-phase.csv",[dict(phase=k,**usage(v)) for k,v in sorted(by_phase.items())] +
             [dict(phase="ALL",**usage(calls))])
    save_csv(root/"results.csv",rows)
    save_csv(root/"comparisons.csv",comparisons)
    calibration(root,cells,runs,calls)
    render(root,rows,runs,calls,comparisons,audits,support,block)
    return {"nominal_cells":len(rows),"planned_physical":len(shared),"recorded_runs":len(runs),"calls":len(calls)}


def verify_public(root):
    """Recompute without private run snapshots, cached originals, API credentials or a model client."""
    primary = ["cells.jsonl","runs.jsonl","calls.jsonl","dispatch-status.json","budget_protocol.json","reading-metrics.jsonl",
               "evidence-audit.jsonl","evaluation/support.jsonl","evaluation/rejection-audit.jsonl",
               "evaluation/loss-audit.jsonl","evaluation/audit-completeness.json","evaluation/benchmark-known.json",
               "freeze/pools.json","materials/index.json","amendment/proposed-cells.jsonl","amendment/v1-cells.jsonl",
               "scientific-conclusions.json","recovery.jsonl","amendment/restored1/probes.jsonl"]
    documents = ["REPORT.md","calibration.md","results.csv","comparisons.csv","usage-by-phase.csv","physical-attempts.csv"]
    with tempfile.TemporaryDirectory() as tmp:
        public = Path(tmp)
        for name in primary:
            source = root/name
            if source.is_file():
                (public/name).parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(source,public/name)
        shutil.copytree(root/"materials/receipts",public/"materials/receipts")
        counts = generate(public)
        hashes = {}
        for name in documents:
            if (root/name).exists() or (public/name).exists():
                expected = (root/name).read_bytes()
                if (public/name).read_bytes()!=expected:
                    raise ValueError(f"Standalone public replay differs in {name}")
                hashes[name] = hashlib.sha256(expected).hexdigest()
        record = dict(matrix=counts,compared_outputs_sha256=hashes,private_raw_files_used=0)
        (root/"public-replay.json").write_text(json.dumps(record,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("docs/experiments/retrieval-return-count"))
    parser.add_argument("--verify-public",action="store_true",help="repeat the report in an isolated public-only directory")
    args = parser.parse_args()
    print(json.dumps(generate(args.root),ensure_ascii=False))
    if args.verify_public:
        verify_public(args.root)
