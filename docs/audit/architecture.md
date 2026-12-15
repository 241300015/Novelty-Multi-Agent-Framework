# 执行边界与数据归属

[返回审计摘要](README.md) · 基线 3543c4a1d1dd0ea6d34f0a0e466b4b17f4e119df。短路径相对 backend/src/novelty_agent_framework/。以下按正式 PaperInput 与 Web 主链还原，跳过演示入口 cli.py:26 的 default() 和历史实验快照。

## 1. 谁决定下一步

```mermaid
flowchart TD
    A[PaperInput] --> B[Extractor 提取并绑定来源]
    B --> C[Coordinator 生成 Brief 和任务]
    C --> D{派发}
    D -->|每个点和任务一个 Send| E[plan_and_research]
    E --> F[FB4 规划并校验任务绑定]
    F -->|有效| G[研究与成卡]
    F -->|限定草稿错误| H[本任务失败并标记未检索]
    G --> I[分支汇合与 Validator]
    H --> I
    D -->|无任务| I
    I -->|首次计划全无效| J[停止]
    I -->|可继续| K[Reviewer 分卡与分点]
    K --> L[Gate A 候选完整性]
    L --> M{充分性和恢复决策}
    M -->|补检| N[Coordinator 补检]
    N -->|有任务| D
    N -->|无任务| O[叙述草稿和确定性组装]
    M -->|收尾| O
    O --> P[Gate B 审计]
    P --> Q[持久化并核对封存输入]
    Q --> R[渲染两种报告]
```

依据 [NoveltyWorkflow._build_graph](../../backend/src/novelty_agent_framework/workflows/novelty.py#L248) 及同文件 305–333、492–536、656–662、1069–1163、1206–1324、1396–1444。图中 F/G 是同一分支内的两个被记录阶段，并非两个独立图节点。下游可以看到阶段 Trace，但图级恢复不能自动停在二者之间。

- **构造**。Web 在 services/workflow_service.py:368–434 构建服务，按任务深拷贝配置，设置输出目录和可选限额，校验源文件，保存启动快照，再调用 config/factory.py:561–593。标准入口要求 Reviewer。config/experiment.py:365–395 在已有清单时重新比对有效配置、输入与源快照。两次调用有不同职责。workflows/state.py:88、116 分别定义配置和服务依赖。
- **执行**。workflows/novelty.py:1445–1460 的非阻塞锁阻止同一对象重入。1514–1572 按运行激活记录器、进度回调、可选状态注册表和 Validator，向 graph.ainvoke 传 max_concurrency。元数据初始化失败可降级并写明原因。1591–1609 区分中断、失败、成功并释放资源。一个服务对象能被多个分支使用，整体没有一个常驻 Agent 进程表。
- **派发**。_dispatch_planning_tasks 拒绝未知点、重复点、重复复合键。Send 携带当前点、任务、论文 ID、run、目标论文身份和恢复信息。_plan_and_research 校验单一计划及其归属，直接进入研究。workflows/state.py:54–59、73 使用 add 归并计划、失败任务、研究结果、证据和问题；这是累加机制，不能替代重复投递去重。
- **角色差异**。core/extractor_harness.py:138 负责提取与来源绑定。agents/coordinator.py:97、126、178 负责首轮任务、补检和报告草稿。agents/independent_search_planner.py:44–115 在一次调用后校验并通过 draft_schema.bind(task) 绑定三条 FB4 路线，失败记录阶段和错误码。检索工具不反调 Planner。core/coordinator_harness.py:174–224 的补检使用同一个串行工具循环。
- **汇合后**。workflows/novelty.py:758–956 使用信号量和两层 gather 调度点与卡，卡阶段保存中间状态，点阶段可独立限额。workflows/review_reuse.py:14、47 提供卡与点的指纹，复用卡还需通过 novelty.py:820 的完整性复核。没有适用两阶段输入时仍可走 review(request)。不同阶段的并发上限不等同于全局 HTTP 限流器。

## 2. 一次受控阅读如何发生

```mermaid
sequenceDiagram
    participant W as TaskResearcherWorkflow
    participant H as ToolCallHarness
    participant P as ResearchReadingPolicy
    participant M as ModelClient
    participant T as Registry 和 Reader
    participant S as ReferenceStore
    W->>H: request 和调用选项
    H->>P: 生成本轮合法动作
    alt 唯一且允许自动首读
        P-->>H: 返回唯一动作
    else 模型选择
        H->>M: 稳定前缀与动态菜单
        M-->>H: option_id
    end
    H->>P: 解析并绑定真实参数
    H->>T: 校验参数
    H->>H: 检查复用和预算
    H->>T: 新执行时传入可信 scope
    T->>S: 检查目标排除和材料定位
    S-->>T: 受限正文及来源
    T-->>H: 工具观察
    H->>P: 更新菜单状态和投影
    H-->>W: trace 与完成或中止原因
    W->>W: 从可信读取构建证据
```

图示新执行的成功路径。命中复用、拒绝或工具失败会提前返回。源码锚点如下。

1. config/factory.py:693–747 构造 Reviewer 和 Researcher 各自的工具注册表。Researcher 可注册 reference_search、结构化检索、Reader 及配置允许的 Web/Browser。tools/database_search/factory.py:16–73 注册来源；structured_retrieval.py:282–306、504 经确定性适配后调用提供方。Provider 选择、工具注册、模型可见菜单和实际执行分别检查。
2. workflows/research_task.py:115–185 注入客户端、工具表、构建器和配置。每次执行可叠加检查点或恢复包装。workflows/research_reading_policy.py:24–67、165–209 维护轮次和版本化动作。core/tool_call_harness.py:413–471 在规定条件下自动选择唯一首读，仍走常规执行门，不能把探索轮次当作模型次数。
3. 同一 Harness:571–616、697–796 解析动作、决定执行作用域、校验参数、处理复用及预算。tools/researcher_registry.py:102–171 校验工具类型，在有目标身份和运行上下文时检查目标论文排除，再执行 ainvoke。Reviewer 另按 tools/reader.py:229–233、355–361 的授权目录判定。仅隐藏菜单不足以保护直接调用路径。
4. Harness:796–883 调用工具投影、policy.observe、可选策略投影和读取记忆。workflows/research_task.py:207–235、327–375、511–575 从 trace 取可信读取和检索包，core/research_card_harness.py:137、269 按 Work 决定选段，tools/evidence_card_builder.py:60、210、231 绑定清单与真实读取。后续还可补取全文（research_task.py:182–200）。检索命中、读到、进入本次模型输入、成卡和被采纳是不同事实。
5. agents/evidence_validator.py:50、129、186 与 core/integrity_gates.py:136 核对任务、材料、范围、引文及元数据。Gate A（285）分开候选和丢弃池，错误引用不能静默改写。Gate B（694，调用处 novelty.py:1396–1419）记录报告一致性结果，审计判定本身不阻止输出。report_inputs.py:125、159 及 tools/renderer.py:108、163 核验 run、哈希和依赖版本，封存不一致会阻止重渲染。重渲染无需模型。

## 3. 模型、上下文与 Trace 的真实顺序

```text
角色 Prompt + response_language.py:17 + 可信事实投影
  → Harness 稳定前缀、动态菜单及选项，或 Planner 直接调用
  → ModelRegistry.client_for(alias) → acomplete / complete → _complete_once
  → 冻结 wire payload → START 守卫 → 可选 Web 账本 → 运行记录
  → 上下文测量与准入 → 取消检查 → Chat HTTP → 响应和 usage
  → 角色 schema 校验、语义校验或修复 → 工作流更新
```

- backend/env/model_client.py:824–846 缓存别名客户端；674–704 复制 Context 到后台线程，20 ms 轮询 Future。协程取消时同步请求可能继续，晚到记录仍使用 call_id。353–394 只对限定传输、凭据和 HTTP 类错误进入切换会话，不能自动同意付费回退。backend/env/luna_chat.py:15、62、80、92、116 隔离结果包装、缓存边界与解包。
- model_client.py:395–463、529 和 169–188 表明 START 发生在最终上下文准入之前。START、模型实际联网、收到可用结果和有 usage 的账单不可互换。观察器自身异常可能变成 ModelTraceError。core/runtime_artifacts.py:631–706 以调用 ID 保留已知道的用量，runtime_trace.py:21、64 追加与恢复事件。Compact 的可重建请求不等于可恢复执行栈。
- services/workflow_service.py:212–218、414–439 在启用时安装另一个预算回调，services/model_budget.py:56–109 以金额和可选次数做预留与结算。普通运行次数、独立汇总、工具次数、读取字符和物理请求分别消耗。具体冲突见[证据台账](findings.md)。

## 4. 生命周期与异常去向

|状态所有者|寿命与写入者|不能据此推出|
|---|---|---|
|NoveltyState|一次图运行，各节点返回增量，图归并|进程崩溃可自动恢复，当前 compile() 未传 checkpointer|
|HarnessRunState|novelty.py:1528 按开关创建。core/harness_state.py:213–268 按 run、point、task、attempt、invocation 登记，锁内同事件同事实去重，冲突报错|它是所有资源的总账。关闭状态投影与关闭 runtime_debug 是两个开关|
|菜单、ReaderState、局部 trace|工具循环每次初始化，见 tool_call_harness.py:261–301、901；core/harness_status.py:168、314 生成角色可见视图|模型看到全部原始结果或有权直接修改记录|
|注册表、别名客户端|工厂装配后可跨分支共享，实例数据不随 ContextVar 自动复制|每个分支都持有独立缓存|
|RuntimeArtifactManager|一次运行，ContextVar 选择当前运行、阶段和任务，锁保护共享计数；835、887、924 记录阶段|日志开关始终只影响磁盘|
|workspace、检查点、封存清单|文件跨调用保留。tools/evidence_checkpoint.py:143 显式恢复，research_task.py:202 不重启任务也不提升判定|旧成果天然适用于新版本或新授权|

**故障边界**。novelty.py:558–585 只把身份匹配的 FB4 草稿 JSON/schema 失败转成任务失败，模型传输等错误仍可能上抛。659 附近保护无有效首轮计划。research_task.py:215 起能从 Harness 错误中提取部分结果，novelty.py:618 起对未分类研究异常产生失败结果。评审卡失败写行，点失败生成 review_failed（788–850），随后由完整性和充分性逻辑处理。core/recovery_policy.py:15、core/recovery_planning.py:60–130 与 novelty.py:1206–1322 决定补检及新任务绑定。流程成功、任务覆盖、证据充分和论文质量须分别报告。
