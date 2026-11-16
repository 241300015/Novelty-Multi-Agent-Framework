# Researcher 分支并行验收 — 2026-11-16

**结论：不能认定“除上下文管理外，已经正式完整实现”。** 来源绑定重构的核心机制已经实现；结果状态整合仍有确定性缺陷，真实模型输出的技术比较与无证据理由仍未通过验收。这不等于需要推倒现有架构，也不等于必须新增自动语义裁判。

## 对象与边界

- 分支：`refactor/researcher-source-binding`，固定 HEAD `832f9a9aac0a4aa4fa4d3c7945e230156b8969f3`。
- 目标工作区：`/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher`。
- main：`7ff63dd061db0470cd15462e85d20ae3af40c180`；共同祖先 `85ee6a8458dcfbf5d98423e6df9d7436f49767b0`。
- 重点检查来源绑定提交及 Researcher 阶段拆分依赖。相对 main 还包含其他 Agent 的未合并提交，因此不把整个分支差异都归因于 Researcher。
- 排除上下文溢出、压缩、卸载和预算构建作为否决理由。未重新执行完整检索到最终报告的端到端实验；本轮新增真实实验是固定材料构卡复跑。
- 业务代码、正式提示词和原始实验材料未修改。补测、日志和报告写入当前 context-management-tools 工作区；完整性核验见 `source-integrity.json`。

## 实现状态

| 层面 | 已成立 | 尚未闭环 |
| --- | --- | --- |
| 代码 | 按 namespace/work_id 隔离；模型选择 quotation option；程序恢复原文和位置；Builder 校验；逐篇纠正与失败隔离；预算耗尽后 not_run | 构卡逐篇终态未完整进入候选审计；追加工具失败后任务终态未重算 |
| 结果 | 历史两组结果25/25引句精确绑定；本次新增3/3引句精确绑定 | 比较出现无依据断言；部分无证据理由依赖目标名称/完整机制，不能支持排除 |
| 架构 | 工具执行、逐篇构卡、确定性编译职责清晰；正常/预算收尾/恢复调用共用构卡入口 | 整体结果生命周期只部分闭环；不能声称支持 guided 路径取消后的已成卡恢复 |

## 需要解决的发现

### P1：来源绑定正确，但比较判断仍可能错误

历史 EDI 卡把候选论文的贪婪粗化和 EDI 约束归给目标论文，同一卡的 differences 又正确归给候选，形成内部矛盾。本次固定短材料复跑未复现这句倒置，但生成了“目标使用动态图数据、候选使用静态数据”的无依据判断。历史 SpLPG 也存在归属倒置和把“最高约80%”改成“约80%”的问题。

这些都是 Researcher 原始卡的内容，并非 Reviewer 后加工。历史 EDI 输入1031 token；本次 EDI 输入1035 token，均远低于32768窗口。因此上下文管理不是这些错误的解释。来源绑定只保证引用来自哪里，不能证明比较结论由材料支持。

### P1：无证据理由不足，存在错误排除风险

HERALD 与 ABC 的摘要有可比较的局部技术，却因未点名目标模型、未直接比较目标性能或缺少完整目标机制被排除。本次两案再次出现这种过窄理由。历史另一组13个 no_evidence 理由甚至全部为“未”。

不能据此断言这些论文必须全部成卡；可以确定的是，现有理由不足以支持排除，也无法把未读到的特征当成不存在。应验收局部重合、明确差异和未知信息的正确表达，而不只验收 JSON 合法性。

### P2：独立完成的 no_evidence 被另一篇失败误标为 interrupted（新增整合缺口）

位置：目标仓库 `backend/src/novelty_agent_framework/workflows/research_task.py:154–156`，及 `workflows/candidate_audit.py:100–103`。

补测让 A 构卡抛出普通 RuntimeError、B 正常返回 no_evidence。构卡审计正确记录 `[failed, no_evidence]`，但候选审计只接收任务级 partial，最终把 B 也记为 `read_task_interrupted`。这会污染持久化候选审计和下游报告输入；复现不涉及上下文错误。

应让候选审计优先消费每篇最终状态与理由，对真正未完成的来源再应用任务中断兜底。

### P2：Reader 全部失败，任务仍可 completed（main 已有问题）

位置：目标仓库 `backend/src/novelty_agent_framework/workflows/research_task.py:150–153`。

两次 Reader 均返回 FileNotFoundError 后，结果没有阅读、没有卡片，记录两个 `material.unavailable`，但 status 仍为 completed。工具失败在任务状态算出后才追加，未重新归并状态。该逻辑在 main 已存在，不能归责为本次新增，但它阻止对当前实现作整体完成承诺。

## Standards 与 Spec 分开裁定

- **Standards：** 未发现独立的架构硬规范阻塞项；核心职责划分成立。P3：`docs/error-and-supplement-codes.md:377` 的收尾描述未区分新 guided 路径与兼容路径。Builder 私有方法耦合只作为观察，不夸大成缺陷。详见 `architecture/standards-review.md`。
- **Spec：** 来源绑定契约未发现已确证的新增硬缺项。技术比较、选段与无证据理由的质量未完成验收。没有充分依据将“自动语义裁判”或“自动输出续写”规定为已获批准的必需功能。详见 `spec/spec-review.md`。
- 取消时已生成卡片仍只在内存、阶段记录仅存 audit/card_ids，完整任务结果尚未持久化；这是明确能力边界。现有文档没有承诺 guided checkpoint，因此未把它独立列为此次需求违约。

## 验证与证据强度

| 验证 | 结果 | 解释 |
| --- | --- | --- |
| 17组相关文件回归 | 308项：307通过、1失败，5.30秒 | 失败在 `test_context_projection.py:92`：比较两次独立运行的整个工具消息，包含不同的随机 receipt/call/invocation ID。未声称全绿；未修改测试消除失败 |
| 离线补测 | 3通过，0真实模型调用 | 断言复现上述两项状态缺陷及取消持久化边界；通过代表现状被复现，不代表缺陷修复 |
| 历史原始产物独立复核 | 25/25引句精确；444个选项对应来源正确 | 当前分支0003样本及历史固定材料样本；不计入错误导入的0001和测量失败的0002 |
| 本轮固定材料本地实验 | 3次生成、0纠正，1卡3引文、2 no_evidence | 使用未改的 Harness、Builder、提示词与真实 ReferenceStore；Qwen2.5-7B，温度0，严格token准入，无fallback |
| 本轮生成量 | prompt2728 + completion616 = 3344 tokens | 0检索、0付费API调用；不是全流程新实验，也不能推断普遍失败率 |

沙箱内两次回归在异步关闭阶段挂起；相同主要测试在获准的主机环境5.30秒结束，故不把挂起归为分支缺陷。详细记录保留在 regression*.log、reviewer-test-timeout.log。主回归 JUnit 为 `regression-host.xml`，补测 JUnit 与精确导入来源在 `code/`。

本地实验首次因未设置仓库文档规定的本地无鉴权占位值而在生成前停止，原始记录保留；续跑独立保存在 `live/documented-local-key/`。总计实际生成仍只有3次。详见 `live/REPORT.md` 和 `live/aggregate-summary.json`。

## 完成判据

1. 修复并覆盖逐篇结果到候选审计的映射，以及工具失败到任务状态的归并。
2. 对技术归属、必要限定、部分重合和未知信息建立预期明确的验收材料集；修复后复跑，不能仅以 quote exact 或模型正常 stop 判定通过。
3. 在可容纳上下文的材料范围内完成一次覆盖正常、无证据、单篇失败及读取失败的完整流程验收。跨主题验证用于避免只修正 EDI/HERALD/ABC 三个样例。

当前适合标记为：**来源绑定核心实现完成；Researcher 整体验收未完成。**

## 报告索引

- `baseline.json`、`source-integrity.json`：固定版本、初始状态及最终完整性。
- `architecture/standards-review.md`：Standards／架构独立报告。
- `spec/spec-review.md`：需求追溯与 Spec 独立报告。
- `results/RESULTS_REVIEW.md`、`results/artifact-audit.json`：历史真实结果与逐项核验。
- `code/run_independent_correctness.py`：离线缺陷复现入口。
- `live/REPORT.md`、`live/aggregate-summary.json`：本轮真实本地实验。
