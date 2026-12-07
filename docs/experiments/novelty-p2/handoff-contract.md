# 结构化交接契约

Coordinator 继续交付 ResearchTask，Planner 继续交付 SearchPlan，Researcher 继续消费 TaskResearchRequest 且产出 TaskResearchResult。新增的运行回执由 Harness 记录，原有业务对象及权限模型继续作为执行依据。

| 实际流程 | 接收前校验 |
| --- | --- |
| Coordinator → SearchPlanner | 点与任务归属一致，绑定当前运行及任务 attempt。仅在实际调度 Planner 时登记。 |
| SearchPlanner → Researcher | 验证 SearchPlan 和 TaskResearchRequest 中的点、任务、运行绑定。实际复用恢复计划且跳过 Planner 时，回执发出方记 Coordinator。 |
| Researcher → SearchPlanner | 公共运行作用域、事件及引用可供后续扩展。现有补检仍由 Coordinator 授权。 |

`HandoffReceipt` 使用运行、点、任务、attempt、发件方、收件方和内容哈希得到稳定 ID。重发同一个逻辑交接返回原回执，保持状态版本和交接计数。引用包含类型、作用域和规范化记录 SHA-256。解析时按真实注册作用域和引用精确检查，返回副本，拒绝伪造、跨任务和跨运行引用。完整业务数据仍保留在原有任务、计划和归档中。

交接可带现有模型账本的只读保留额度快照，未知时留空。进入 Researcher 后，ToolCallHarness 使用原有局部的逐轮、工具及阅读计数维护调用前预算。交接不授予额度。交接计数属于任务，逻辑检索的研究轮次属于检索工具，模型次数由传输事件按调用 ID 去重，Planner 重试单独记录。

回执审计位于 `harness_state/`。测试覆盖重复投递、未知句柄、错误任务计划、Validator 阶段及预算快照。详见 [回归报告](regression-report.md)。
