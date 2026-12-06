# Harness 原生状态设计

`HarnessRunState` 在 NoveltyWorkflow 启动时绑定 run，随运行退出回收。直接调用 Planner 或 Researcher 时使用该调用自己的状态注册表。四层作用域由 run、point、task+attempt、invocation 的显式身份构成。LangGraph 中保留原有业务状态和并行调度，用任务上下文共享一次运行的注册表。状态引用只接受同执行作用域的句柄。

```mermaid
flowchart LR
    A[原有模型与工具回执] --> B[带作用域的增量状态]
    B --> C[角色字段白名单]
    C --> D[请求尾部的一份状态]
    D --> E[现有模型客户端]
    A --> F[Runtime Debug]
    B --> F
    C --> F
    E --> F
```

## 更新和来源

可信工具回执进入 Researcher 适配器。复用 SearchExecution 与 Reader Schema，保留 Provider 有界查询、候选、阅读片段和证据阶段。已返回的 Provider 对象、候选和阅读材料采用独立的身份字段。复用的回执仍可审计，未重复执行的逻辑事实不会因为展示旧结果再次累计。预算使用原 ToolCallHarness 计数，旧策略对缓存 DB 调用的局部配额行为照常执行。实际模型派发按 transport 事件和调用 ID 更新，原模型预算与 Runtime Debug 观察器保留。缺失的运行事实留空。

结构化事实以事件 ID 进行去重及版本更新。状态保持在各自的作用域内。语义线索保留上游来源和核验状态，由运行时确认的卡片和 Validator 事件各自推进证据阶段。作品身份沿现有材料和引用链传递。

## 投影与注入

`StatusInvocation` 从不可变的当前事实生成允许呈现的字段，保留结构版本、状态版本、角色、作用域和来源。模型请求的业务消息从原 trace 构造，状态只附加于当次请求。现有尾部 User 字符串保持原字节作为前缀，图像和已有文本部件保持原序。尾部在 native Tool 结果之后时追加独立 User 状态。连续请求只带一份由运行时管理的最新快照。外部文本同名标签按原样保留，不参与状态识别。

调用适配器在真实 `complete/acomplete` 前添加模型可见状态，同时记录投影和协议版本。独立路线 Planner、legacy Planner、Researcher 的探索与收尾、成卡与修复使用同一机制。Runtime Debug 开启时保存 `harness_state/` 中的更新和投影，以及既有 `llm_calls` 的真实序列化请求。关闭 Runtime Debug 的运行仍可生成状态，持久化诊断依现有 Debug 配置启用。

## 兼容和配置

| 模式 | 运行行为 |
| --- | --- |
| S0 | 原提交与原始配置。 |
| S1 | 显式设置 `harness_status.mode=off`。继续执行既有旧投影开关和 Reader/Budget 提示。 |
| S2 | 默认 `status_and_protocol`，启用本协议和末尾状态。原本由旧动态 System 状态栏承载的内容只按新的角色投影呈现。旧配置关闭时原有 Reader/Budget 提示继续保留。 |
| 仅作协议对照 | `status_only` 使用同一状态和末尾机制。 |

拆分设置路径为 `project.workflow.harness_status`。legacy 形状为 `workflow.harness_status`。字段白名单为 `planner_fields`、`researcher_fields`，可用组为 `progress`、`search`、`evidence`、`semantics`。只有选定的这两个角色消费新增投影，其他角色以原有接口运行。默认字段配置如下。Phase 2 的分组证据见 [字段准入报告](field-selection-report.md)。

```json
{
  "project": {
    "workflow": {
      "harness_status": {
        "mode": "status_and_protocol",
        "planner_fields": ["progress", "search"],
        "researcher_fields": ["progress", "search", "evidence"]
      }
    }
  }
}
```
