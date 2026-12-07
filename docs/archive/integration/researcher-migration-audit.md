# Novelty 分支集成核查

2026-11-30 在 Ubuntu WSL 核查。用于验证和远端交付的临时分支为 `integration/researcher-migration-temp`，基线为 `f02f2ac2f7cf3a0434756f43c8501133aa2264d8`。开始时，本地 `main`、`origin/main` 和 GitHub 上的 `main` 同指该提交。任务书中本地 main 落后的描述已不适用于本机。基线中没有跟踪的 `AGENTS.md`。

通过 `git worktree list --porcelain` 盘点本地工作树，并检查 38 个 origin 分支引用和 52 个本地分支引用（包含本次临时分支）。本次核查聚焦相关实现和实验归档。独立的上下文管理工作树仍在 `experiment/context-management-tools@e5cc5f10bf41718730bffabb04960c937bb0fea9`，核查时 Git 工作树干净。其配置和实验状态由该工作树单独管理。

## main 已有能力

| 能力 | 本机核查结果 |
| --- | --- |
| Planner | `81b5fa42` 已是 main 祖先。`config/factory.py` 的 `build_search_planner` 和实际工作流注册选择 `IndependentSearchPlannerAgent`。普通规划提示默认使用 `independent_routes`，旧定制分层提示保留兼容路径。 |
| Reviewer | `485a0248`、`15911443` 均在 main 历史中。正式图调用 `NoveltyEvidenceReviewer`，现有模块包括 `reviewer_card.py`、`reviewer_choices.py`、`reviewer_evidence.py`、`reviewer_summary.py` 及 checkpoint。后续修复把证据定位限制在实际核验的读取范围。 |
| arXiv 与原件 | `ffd58b13` 已保留 HTML/PDF 原件并接通 Reader。`MaterialStore` 维护原件及解析产物关系，`ReaderTool` 读取材料。`workflows/research_task.py` 使用 `EvidenceCheckpointSession` 及循环后的 `acquire_card_full_texts`。 |
| Validator 与 DOI | 远端归档 `origin/experiment/validator-doi-api-mainland-probe@4cf8996b` 是 main 祖先，默认元数据服务列 `doi_org`、`crossref` 和 `datacite`。本机同名分支头 `5b7acf08` 与 main 历史中的 `278087b2` 文件树相同，稳定 patch ID 均为 `36a395ca28a79acaa5db7df20cd7351f46f7c664`。 |
| Springer | `tools/database_search/providers/springer.py` 实现 Meta API 搜索和可配置的 OA／TDM 全文途径。题录与全文凭据分别取得，JATS XML 使用结构化解析。本次核查证据来自代码。 |
| 报告与请求预算 | `workflows/novelty.py` 在 `_synthesize_report` 中传递已采纳证据，再串联 `validate_report_integrity` 与 `persist_report`。Gate B 保存报告哈希和观察结果。`278087b2` 已接入分阶段 Provider 物理请求预算。 |
| Coordinator 补检 | `fd74f791` 已在 main 历史，Coordinator 读取预算在 `core/coordinator_harness.py` 与 `core/coordinator_policy.py`。正式图的 `_plan_supplement` 按授权恢复动作生成补检任务。 |
| Luna 协议 | `d89963d0` 带入官方 Chat 协议适配，`81b5fa42` 处理 completion token 限制。 |

Researcher 示例配置以 arXiv 为活动来源，`candidate_limit_per_task=8`。基线已由可信读取绑定逐字引文、原件定位与证据恢复。旧 `_research` 仍在动作阶段后解析覆盖多篇作品的 `ResearchFinishDraft`，并在可修复时调用一次有界纠正。基线尚无逐作品选引句所需的 `core/research_card_harness.py`、`ResearchCardSelectionDraft` 或 `card_generation_audit`。

## 移植依据与后续候选

`ff87044dc52715bc070434844e18cd823afbc106` 与 main 的分叉结果为 29 个 main 独有提交和 7 个 Researcher 分支独有提交。七笔独有提交中，`832f9a9aac0a4aa4fa4d3c7945e230156b8969f3` 专门带入逐作品选引句与制卡。该历史提交还有文档和旧共享契约差异，本次以其中的组件和必要 Researcher 动作交接为移植范围。

`b292776e6a0fc892b652b3c7f5c1ef5390f49f0f` 是独立的 arXiv 版本身份修复。固定头 `2b4800f5722bc79ecba32dff5c0c1a29a2077b2e` 的归档显示，7 个历史误排除实例经 V1 通过身份校验，13 项负面边界得到预期处理。历史结果记录至 Validator。正式 Reviewer 最终采用尚无新证据。

同一归档的终局实验派发 12 次调用，路线信息恢复在 ViT 复现 V3 的局部收益。第二次重复在 `2008.00542` 产生 `whole_scene_label_not_observed` 错误，`assessment/gate.json` 为 `proceed=false`。DistDGL 历史引文将原文 `It` 改写为 `DistDGL`，现有逐字绑定拒绝与历史负例相符。

| 差异 | 独立处理依据 |
| --- | --- |
| Coordinator 报告装配 | `f58a4fab` 的专门差异是按点隔离模型合成、字段级修复与组装前落盘。main 已有报告采纳边界、完整性观察和最终持久化。 |
| 运行观测与 Luna 核算 | `b6416695` 仍有运行归档及用量核算差异，涉及供应商返回的 reasoning、迟到响应、cache write 与长输入计价档位。return-count 实验账本的响应消费者服务于实验，正式记录的消费边界需另行验证。 |
| Context 与历史调度 | `e5cc5f10` 是独立冻结实验。旧 `cff012be` 包含自动首轮搜索、空结果自动推进、共享 final 路由和预算裁剪。此次适配只取 Researcher 所需的交接与逐作品制卡。 |
| 旧检索实验 | 迭代检索、概念组消融、返回数及路线提示继续属于实验记录。正式 Planner 采用单阶段三路线，Researcher 示例配置使用 K=8。 |

## 核查复现

在仓库中执行下列只读命令。源码入口以原始 main 提交为准。

```bash
git rev-parse main origin/main
git worktree list --porcelain
git rev-list --left-right --count f02f2ac2f...ff87044d
git log --format='%h %s' f02f2ac2f..ff87044d
git merge-base --is-ancestor 4cf8996b f02f2ac2f
git show --format= 5b7acf08 | git patch-id --stable
git show --format= 278087b2 | git patch-id --stable
git diff --exit-code 278087b2 5b7acf08
git grep -n 'IndependentSearchPlannerAgent' f02f2ac2f -- backend/src/novelty_agent_framework/config/factory.py
git grep -n 'ResearchFinishDraft' f02f2ac2f -- backend/src/novelty_agent_framework/workflows/research_task.py
git show 2b4800f5:docs/experiments/evidence-loss-repair/assessment/gate.json
```
