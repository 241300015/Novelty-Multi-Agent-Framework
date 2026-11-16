# Researcher Standards／架构审查

审查对象：`832f9a9aac0a4aa4fa4d3c7945e230156b8969f3`；main：`7ff63dd061db0470cd15462e85d20ae3af40c180`。重点为 `f60436e2..832f9a9a` 及 `cff012be` 的 Researcher 依赖，排除上下文管理与其他 Agent 质量。

**裁定：核心模块分工成立；整体结果生命周期尚部分实现。** 未发现应单独阻止合并的硬规范违规，不以命名或代码气味代替运行缺陷。

- **职责与来源边界成立。** `backend/src/novelty_agent_framework/core/research_card_harness.py:87–122` 按 namespace/work_id 隔离选项并绑定实际读取与位置；`workflows/research_task.py:279–310` 统一正常、预算收尾和恢复调用的结果入口。Reader 保持通用，Builder 负责确定性编译，native/checkpoint 兼容路径明确保留。
- **单篇失败与预算隔离成立。** `core/research_card_harness.py:131–164` 保留其他文献成果、逐篇记录错误，模型预算耗尽后后续篇标记 not_run。
- **运行状态缺口，参见代码正确性审查。** 主代理补测确认：新增 `card_generation_audit` 的无证据终态未接入 `candidate_audit`，一篇 RuntimeError、另一篇明确 no_evidence 时，后者会因任务 partial 被误标 interrupted；另有 main 继承问题：`TaskResearcherWorkflow.ainvoke` 末尾追加工具失败后未重算状态，Reader 全失败仍可能 completed。这些是结果生命周期缺陷，不是架构风格违规。
- **取消恢复边界。** 取消正确透传，但已完成 Card 仍在内存。`core/research_card_harness.py:238–245` 逐篇 Runtime 输出只有 audit/card_ids，完整任务结果需到 `workflows/novelty.py:591` 才落盘，不能声称支持取消后的成果恢复。当前文档明确 guided checkpoint 不支持，故未单列硬规范违规。
- **P3 文档陈旧。** `docs/error-and-supplement-codes.md:377` 仍称菜单为空／预算收尾恢复草稿契约，应说明仅适用于兼容路径。

架构启发判断：Harness 调用 Builder 私有来源方法（95、108 行）存在耦合，但未找到实际故障或足够强的重构必要性，不列阻塞项。

只读 `git merge-tree` 对固定 main/HEAD 未发现文本冲突；没有合并后行为验证，不能据此保证安全整合。未修改业务文件。主代理报告沙箱外回归 308 项：307 通过、1 项已知随机 ID 断言失败；沙箱内异步关闭挂起未在沙箱外复现。本审查未重复该测试。
