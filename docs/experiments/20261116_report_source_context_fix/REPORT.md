# 报告来源与补检上下文修复验收

日期：2026-11-16（Asia/Shanghai）。两处修复已完成，Reader 仅提供方案，没有改动读取或上下文策略。

## 修改后的行为

- 完整和简洁报告分别展示文献检索来源和元数据核验来源。实际使用的 Crossref、DataCite 等仍出现在正式报告中，失败或未命中的查询来源不因无结果而消失；未实际执行的来源不根据配置补写。简洁报告的整体总结只将文献发现来源称为检索来源。
- 补检任务 description 保留 Coordinator 的用户可读任务说明。工作流把 decision、count_gaps、previous_attempts 放在独立 supplement_context 中，随完整任务 JSON 传给 SearchPlanner 和 Researcher。
- 新字段沿原有 retrieval-plans.json 和 recovery/<run_id>/round-*-coordinator.json 落盘，继续受 report-inputs 版本与哈希校验保护。不创建平行任务数据源，不迁移历史目录。
- 旧 description 内嵌上下文在模型读取时拆分；非对象或损坏 JSON 的原始后缀完整保存在 legacy_raw_context。新旧字段冲突时拒绝，防止丢失或覆盖事实。Renderer 对旧记录只投影可读说明，不改写已封存文件。

## 验证

扩大后的离线回归：**777 passed、3 skipped，21.74 秒**。跳过的是未随仓库分发的历史 Reviewer 原文归档。日志：`outputs/report-source-context-fix-20261116/offline-r2.log`。

范围包括两种报告、来源历史与无结果/失败查询、旧/新上下文、损坏历史负载、冲突拒绝、上下文落盘及 Planner/Researcher 接收、补检工作流、Reviewer 分池和 Gate、报告组装与封存。

本次扩大回归发现三条上轮遗留测试的旧契约：一条从 review_summary_attempts 推导局部核验，两条 mock 只覆盖旧 synthesize 入口。已在修改前冻结源码 baseline-r2 上复现相同失败；只更新测试输入/替身到现有 review_card_results、汇总失败状态及 synthesize_draft 契约，没有恢复重复的数据读取路径。另将本轮受影响的测试断言改为读取 supplement_context，并以新章节边界提取检索式。

真实材料离线重渲染：读取上一轮 `full-runs/0002` 的原封存材料，两份报告写到新目录 `outputs/report-source-context-fix-20261116/replay/`，没有模型或网络调用。

- 8 项核对全部通过；arXiv 列作文献检索来源，Crossref 和 DataCite 列作元数据核验来源。
- 两份报告均无内部补检 JSON；3 条历史补检任务均可恢复完整结构化上下文。
- 已核验的输入文件、版本索引和原两份 Markdown 的 hash 保持不变。

详见 [复核结果](replay-result.json)、[可复现脚本](replay.py)。

复现命令：

```bash
PYTHONDONTWRITEBYTECODE=1 python docs/experiments/20261116_report_source_context_fix/replay.py
PYTHONDONTWRITEBYTECODE=1 python -m pytest -p no:cacheprovider \
  tests/test_task_supplement_context.py tests/test_recovery_closure.py \
  tests/test_supplement_coordinator.py tests/test_planning_task_gate.py \
  tests/test_planner_recovery.py tests/test_search_planner.py \
  tests/test_task_researcher_workflow.py tests/test_research_agent_tools.py \
  tests/test_review_pools.py tests/test_report*.py tests/test_renderer*.py \
  tests/test_integrity_gates.py tests/test_workflow_reviewer.py tests/test_reviewer*.py \
  tests/test_novelty_point_reviewer.py tests/test_evidence_reviewer.py \
  tests/test_persistence.py tests/test_reference_persistence.py \
  tests/test_coordinator_json_robustness.py tests/test_validator_review_boundary.py \
  tests/test_workflow.py tests/test_runtime_artifacts.py tests/test_run_full_workflow_live.py -ra
```

## Reader 后续方案

[Reader 上下文管理方案](../../reader-context-management-proposal.md) 建议复用精确容量准入、按阶段分配输出预算、完整保存原文及回执、逐段分析并保存出处、显式交接 checkpoint、成卡时回到原文核验。段落笔记不能代替原始证据；交接有信息遗漏风险，必须额外验证。方案尚未实施，本轮没有截断读取内容、调整读取块大小或打开新的模型配置。
