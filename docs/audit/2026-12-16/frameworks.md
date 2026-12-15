# 成熟框架能接管哪些执行职责

本次审计以 `eb8a6006eb34cd96b1dfb92bf1a7548a33516571` 为准。短路径相对 `backend/src/novelty_agent_framework/`。外部资料于 2026-12-16 查阅。固定标签用于核对具体实现，滚动文档用于发现现有选项。不同版本的行为分开讨论。

**建议保留 LangGraph 主图。若需要新增恢复能力，先试检查点。若要替换现有行为，最窄的候选是普通原生工具调用的参数注入与双通道结果封装。** 已安装的组件在合成单动作上能保留可见投影与内部对象。对于一次返回多个动作、必须只执行第一个的情况，单纯把图并发上限设成 1 不能保留原语义。若替换后仍要保留所有原生消息转换代码，建议停止迁移。

## 1. 先核对实际依赖

`pyproject.toml:9–33` 与 `requirements.txt` 声明 LangGraph 1.x、Pydantic 2.x 等。`git grep -n -E '^\s*(from|import) (langgraph|langchain|agents|openai|pydantic_ai|tenacity)' -- backend/` 的显式导入只命中 `workflows/novelty.py:18–19` 的 StateGraph、端点和 Send。搜索不覆盖动态导入。正式图 `novelty.py:333` 调用 `compile()` 没有传入检查点。

在 Novelty 环境用 `importlib.metadata.version` 核实，已安装 langgraph 1.2.10、langgraph-prebuilt 1.1.0、langgraph-checkpoint 4.1.1、langchain-core 1.5.3、langsmith 0.10.15、pydantic 2.13.4、httpx 0.28.1、tenacity 9.1.4。未找到 langchain、openai、openai-agents、pydantic-ai、opentelemetry-api 这些发行包。切换到完整 LangChain 或 Agents SDK 要引入和管理新增依赖。本轮只运行本机已有组件，未安装候选 SDK。

## 2. 两个会改变替换决策的实验

在 Novelty 环境从仓库根运行 [framework_probe.py](framework_probe.py)。脚本关闭运行进程内的 LangSmith 追踪，使用合成工具、脚本模型和 MockTransport，不读取用户材料、不联网。

~~~bash
PYTHONPATH=backend/src:. python -B docs/audit/2026-12-16/framework_probe.py
~~~

### 实验一　原生工具调用的语义等价范围

`framework_probe.py:74–112、158 起` 将相同的一个或两个动作分别交给真实 ToolCallHarness 和图内的一个 ToolNode。两边均保留项目的 ResearcherToolRegistry 和同一合成工具实现。节点适配器使用 `ToolRuntime[Scope]` 与 `content_and_artifact`，只让 `value` 出现在参数 schema 中。断言检查作用域、已执行动作、并发峰值、返回 ID、可见内容和丢弃记录。图调用均设 `max_concurrency=1`。

|输入|执行方式|实际工具执行数|工具内并发峰值|对模型返回的 ID|记录丢弃|
|---|---|---:|---:|---|---|
|单动作|原 Harness、ToolNode、加选择规则的 ToolNode|各 1|各 1|id-0|无|
|双动作|原 Harness|1|1|id-0|id-1|
|双动作|直接将消息送入 ToolNode|2|2|id-0、id-1|无|
|双动作|入图前仅保留首个并单独记录其余 ID|1|1|id-0|id-1|

**实测解释**　图只调度一个工具节点，节点内部仍可并发执行多个调用。[prebuilt 1.1.0 的 ToolNode._afunc](https://github.com/langchain-ai/langgraph/blob/prebuilt%3D%3D1.1.0/libs/prebuilt/langgraph/prebuilt/tool_node.py) 为每个调用构造运行上下文，随后使用 asyncio.gather。已安装模块的 `_afunc` 起于第 828 行，本轮另行用 inspect 核对过方法体。项目 `core/tool_call_harness.py:533–563` 截取首个调用并将其余 ID 写入审计，`tests/test_tool_call_harness.py:394–426` 还检查下一轮历史不包含丢弃 ID。`git show a0b0b7571 -- backend/src/novelty_agent_framework/core/tool_call_harness.py` 可追溯此规则对调用与回复配对的修复。

**限制**　调整候选方案后，表中几项可局部等价，丢弃记录来自适配器，未证明整个请求历史、错误码、Trace、缓存或成本等价。工具内部原始对象仍可能进入图状态和持久化。模型可见内容分离不自动提供存储隔离。实验没有用真实 Reader，也没有用正式引导式菜单。文本选择路径本来就会拒绝原生调用（`core/tool_call_harness.py:165–171、480–493`）。

### 实验二　重试归谁，决定一次失败发出多少请求

`framework_probe.py:119–155` 构造只读 GET 节点，调用项目 `ResilientHttpClient.request` 及 `raise_for_provider_status`。所有 HTTP 模拟响应均为 503。退避时间为零，不安装运行预算管理器，最终错误保持 ProviderRequestError。候选图显式配置只针对该异常的重试。统计的是 MockTransport 收到的调用，不是真实 HTTP 流量。

|Provider 允许额外重试数|图节点最多总尝试数|实际节点执行数|模拟 HTTP 次数|
|---:|---:|---:|---:|
|2|1|1|3|
|2|2|2|6|
|0|2|2|2|

**源码与边界**　`tools/database_search/providers/common.py:100–164` 在每轮独立限速和预留，针对部分响应状态重试，还处理 Retry-After。网络传输异常与 HTTP 响应状态走不同路径。`doi_common.py:170`、`ieee_xplore.py:239` 等使用该客户端。`tests/test_provider_common.py:81` 覆盖已有物理配额。上游 [LangGraph 1.2.10 RetryPolicy](https://github.com/langchain-ai/langgraph/blob/1.2.10/libs/langgraph/langgraph/types.py#L382-L400) 的 max_attempts 含首次尝试。发生 6 次的组模拟的是额外套上外层重试的方案。生产主图未配置这一组合，实际配额可能更早截断。此结果不适用于所有数据库和所有异常。

**决策**　选择离实际请求最近的一层处理同一类瞬时故障。若要验证替代，先令上层与下层总尝试都为 3，分别注入 429、503、凭据拒绝、超时和最后一次成功，比较实际请求数、服务端退避、配额耗尽前的最后一次派发及错误脱敏。仅在不损失这些行为时才删除旧循环。图级任务重放与检索策略补检另行定义。

## 3. 逐项判断与代价

① 直接复用，② 需要适配，③ 对指定约束有实质缺口，④ 项目领域能力，⑤ 当前可不建设。分类针对单项能力，可在同一模块并存。迁移成本低代表无需改变跨角色契约，中代表要更新适配器和回归，高代表还涉及跨角色状态、线协议或历史数据兼容。除上面两组实测外，性能与维护影响是待验证判断，未用行数估算重复率。

|职责及项目锚点|候选能力与分类|仍需项目掌握或可以省略|迁移、长期维护和观测影响|
|---|---|---|---|
|执行循环 `core/tool_call_harness.py:172、455–525`|① StateGraph 调度。② [LangChain create_agent 1.0.0](https://github.com/langchain-ai/langchain/blob/langchain%3D%3D1.0.0/libs/langchain_v1/langchain/agents/factory.py#L1310-L1345) 或 [OpenAI Runner](https://openai.github.io/openai-agents-python/running_agents/) 的普通工具轮|③ 强制首读可免模型、预留收尾和部分结果接管。④ 何时成卡。⑤ 额外常驻进程|高。两个循环并存需同步轮次、日志和工具消息。应先比较相同轨迹上的模型调用数|
|工具执行 `tools/researcher_registry.py:68–171、241`|② [ToolRuntime](https://docs.langchain.com/oss/python/langchain/tools) 注入与 [双通道工具返回](https://reference.langchain.com/python/langchain-core/tools/base/BaseTool/response_format) 已局部实测|③ 首动作规则。④ 目标论文排除、菜单选择授权、材料命名空间和来源绑定|中。通用包装可能减少手写字段传递，但新增消息类型和状态序列化。比较单次执行及内部载荷存储量|
|模型客户端 `backend/env/model_client.py:353–463、674–704`|② [Agents SDK 模型接口](https://openai.github.io/openai-agents-python/models/) 可接其他提供商或自定义模型，保留项目传输作第一步|③ 付费切换同意、精确计量所用载荷与发送一致、取消后迟到用量。④ 项目价格与本地模型配置|高。需逐提供商维护能力协商。追踪 SDK 尝试与 HTTP 实发数，防止重试叠加|
|上下文 `backend/env/context_admission.py`、`core/harness_status.py:168`|② [LangChain 中间件](https://docs.langchain.com/oss/python/langchain/middleware/built-in) 摘要、动态修改消息|③ 不变前缀和最终请求准入。④ 单 Work 可见。⑤ 没有证据表明需要跨角色共享完整历史|中高。摘要可能多一次生成，需比较载荷哈希、缓存、读入证据及输出质量|
|状态 `workflows/state.py:39–81`、`core/harness_state.py:213–268`|① 图的归并与分派。② [LangGraph Store](https://docs.langchain.com/oss/python/langgraph/persistence) 保存跨线程资料|③ 重放同一事件与冲突检测。④ 复合任务身份。⑤ 重建覆盖所有图数据的第二个总状态|中。减少跨线程复制的同时要定义键、保留期和版本，监测重复归并|
|预算 `core/runtime_artifacts.py:460–491、567–630`|② [LangChain 工具上限 1.0.0](https://raw.githubusercontent.com/langchain-ai/langchain/langchain%3D%3D1.0.0/libs/langchain_v1/langchain/agents/middleware/tool_call_limit.py)、[Pydantic AI UsageLimits](https://pydantic.dev/docs/ai/core-concepts/agent/) 的请求、工具和 Token 上限|③ 多并发预留、物理派发与费用保守结算。④ 综合预留、点级独立汇总|局部中，整体高。先并行计算并对账，只有一方实际扣减。分别记录普通调用、汇总和人民币金额|
|Trace `runtime_trace.py:21、64`|② [OpenTelemetry](https://opentelemetry.io/docs/languages/python/instrumentation/) 阶段 span、[SDK tracing](https://openai.github.io/openai-agents-python/tracing/) 生成与函数调用|③ 本地增量重建、来源与费用关联。⑤ 双写全量模型内容|旁路低，替换高。SDK 默认追踪可含敏感输入输出，离线试验须关外发。只导出标识、耗时和事件类型，核对丢失和开销|
|重试与恢复 `tools/database_search/providers/common.py:118–164`、`core/recovery_policy.py:15`|② [RetryPolicy](https://docs.langchain.com/oss/python/langgraph/use-graph-api) 适合明确可重放的原子步骤|③ 缺少外部副作用原子提交。④ 替换检索策略与缺口补检。⑤ 重复重试层|局部低，节点高。第二组实验显示请求数可以倍增，必须区分逻辑操作和物理尝试|
|结构化输出 `agents/independent_search_planner.py:67–99`|① Pydantic 校验已有。② [ProviderStrategy 与 ToolStrategy](https://docs.langchain.com/oss/python/langchain/structured-output) 适配输出|③ 选择机制切换会改变消息与修复机会。④ 真实引用、任务归属、门控。保留 `backend/env/luna_chat.py:80–116`|中。为 FB4 固定响应策略，核对单次调用与终止码，不把功能工具形式当作无成本格式转换|
|持久化 `report_inputs.py:125、159`、`tools/evidence_checkpoint.py:143`|② [检查点](https://docs.langchain.com/oss/python/langgraph/persistence) 维护图进度，[SDK Sessions](https://openai.github.io/openai-agents-python/sessions/) 仅在需要会话延续时考虑|④ 快照、文件版本、引文及重渲染。⑤ 仅为渲染另建对话库|中高。需设计 saver 升级与回收、迟到事件和重复写入检测。核对每轮写入字节、重启恢复与报告哈希|

## 4. 谁最可能减少维护工作

- **LangGraph 现有依赖**。保留图的任务调度，新增可恢复执行时先试用 saver。图的生命周期一旦成为持久契约，节点名、状态格式和 saver 版本就有迁移成本。把大对象交给存储层并保留可信引用可以控制写量，仍需验证读取授权。
- **LangChain 完整代理**。固定源码的 create_agent 会对未回复的工具动作逐个构造 Send。实验一只测了单 ToolNode 的异步路径，不能据此宣称完整代理会有同样并发峰值。正式试验必须同时观察调度方式和已执行集合。若业务继续选择文本菜单，采用完整代理意味着同时维护两种模型消息协议。第一轮优先试依赖较少的工具组件。
- **OpenAI Agents SDK**。固定 [v0.6.0 Runner](https://github.com/openai/openai-agents-python/blob/v0.6.0/src/agents/run.py#L538-L557) 有轮次上限，[_run_impl.py](https://github.com/openai/openai-agents-python/blob/v0.6.0/src/agents/_run_impl.py#L938-L952) 可对一批函数工具并发调度。滚动文档另提供错误收尾与可选模型重试。支持多提供商仍需适配其输入项、事件、会话和导出。若要评估 Runner，应关掉可选重试、会话回填和外部追踪，仅用脚本模型重放上述正反例。没有验证这些固定版本可直接与当前依赖并装。
- **Pydantic AI 与 OTel**。Pydantic AI [v1.0.0 用量检查](https://github.com/pydantic/pydantic-ai/blob/v1.0.0/pydantic_ai_slim/pydantic_ai/usage.py#L284-L319) 可借鉴请求前、响应后和工具前的分时检查。仅为少量计数而引入另一套运行模型收益有限。若目的仅是比较各阶段的等待时间，独立导出脱敏 span 的绑定较低，但仍要维护标识、采样和数据去向。

**下次替代试验的退出条件**　先在隔离夹具把 `core/tool_call_harness.py:981` 的原生定义构建和 `796–825` 的可见结果封装映射到候选组件，保留注册表授权和策略。给定固定模型轨迹，比较默认参数、非法参数、失效选项、工具异常、取消和多动作。若必须保留原有封装、再加双向转换，或动作数、合法作用域、可见载荷、来源与终止原因任一不一致，停止迁移。只有明确可以移除旧责任且性能与审计不退化，才扩大范围。

[返回决策摘要](README.md) · [验证与复现](verification.md)
