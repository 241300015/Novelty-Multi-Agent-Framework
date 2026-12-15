# 成熟方案与自研边界

[审计摘要](README.md) · 基线 3543c4a1d1dd0ea6d34f0a0e466b4b17f4e119df。官方滚动文档查阅日期 2026-12-15。外部能力只代表所引接口，未指定版本的文档不能作为本地版本保证。除 LangGraph 合成对照外，未安装、运行或测速其他候选。

## 1. 已经付出的依赖成本

pyproject.toml 与 requirements.txt 直接依赖 langgraph>=1.0,<2.0、Pydantic 2 等。Novelty 环境实测为 Python 3.11.15、langgraph 1.2.10、langgraph-checkpoint 4.1.1、langgraph-prebuilt 1.1.0、langchain-core 1.5.3、langsmith 0.10.15、pydantic 2.13.4、httpx 0.28.1、tenacity 9.1.4。完整 langchain、openai-agents 和 pydantic-ai 未列为项目直接依赖。环境中存在某个包并不意味着已在正式运行中启用。

对已跟踪 backend 搜索 langgraph/langchain 的显式 import，命中 workflows/novelty.py:18–19 的 StateGraph 和 Send。图层已复用，模型仍由 backend/env/model_client.py:529 用 urllib 发出。不能把 langchain-core 的存在推算为 middleware 已可直接导入，也不能把全部 Python 工具循环归为重复代码。

## 2. 逐项取舍

分类可在同一行并存。**①直接复用**指已有或可直接使用的组件，**②适配**需要桥接现有契约，**③缺口**指所查原生接口不足以单独满足约束，**④业务**应由项目定义，**⑤可省**指未观察到当前需求。成本按需重验的边界估计，性能方向均为待测假设。

|能力和现有位置|可复用部分与来源|保留、缺口与可省项|迁移、性能与可观测性影响|
|---|---|---|---|
|Agent 循环，core/tool_call_harness.py:172、261|①现有 [LangGraph 图](https://docs.langchain.com/oss/python/langgraph/use-graph-api)。② [Agents SDK Runner](https://openai.github.io/openai-agents-python/running_agents/) 执行模型、工具和交接，支持 max_turns|③唯一动作免模型、探索与调用分计、保留最终轮及部分收尾。④成卡、裁定条件。⑤全角色常驻|完整替换高。若一次自动动作被转成模型轮，费用、缓存前缀、trace 父子关系都会变。先比相同脚本下模型请求序列|
|Tool Runtime，tools/researcher_registry.py:68–241|② [LangChain ToolRuntime](https://docs.langchain.com/oss/python/langchain/tools) 注入上下文、状态与存储，工具 schema 可沿用 Pydantic|④目标排除、目录授权、双库引用与投影。③注入上下文本身无法证明授权|中。可省参数拼接，需保留执行前拒绝、受信回执和序列化开销测量。禁用不符合菜单版本的并行执行|
|Model Client，backend/env/model_client.py:353–529|② [Agents SDK Models](https://openai.github.io/openai-agents-python/models/) 支持多种模型集成及 Chat Completions；先接现有客户端|③切换须批准、计量用 payload 与发送一致、取消后迟到 usage、Luna 包装。④价格表及本地服务配置|高。协议转换、SDK 自动重试可能改变物理请求。锁定重试并核对 call_id、usage 和超时，兼容接口不保证功能一致|
|Context，backend/env/context_admission.py、core/harness_status.py|② [LangChain 中间件](https://docs.langchain.com/oss/python/langchain/middleware/built-in) 可控制消息与压缩；[SDK Sessions](https://openai.github.io/openai-agents-python/sessions/) 管理会话历史|③最终 wire 计数与不可变前缀。④按 Work 展示。⑤无证据支持跨角色共享完整对话、常规语义压缩|中高。合并历史可能重复输入，摘要可能增加调用、丢失引文或破坏前缀。记录首个差异位置与缓存命中|
|State，workflows/state.py:39、core/harness_state.py:213|①现有 reducer。② [LangGraph checkpointer 与 store](https://docs.langchain.com/oss/python/langgraph/persistence) 分别适配线程状态和跨线程存储|④任务复合键、证据引用、投影视图。③同事件不同事实拒绝。⑤再建覆盖所有数据的状态总表|中。避免保存大段正文与不可序列化对象，测每步写量和恢复完整性。状态快照不能充当费用账本|
|Budget，core/runtime_artifacts.py:460、567–630|② [LangChain 调用上限](https://docs.langchain.com/oss/python/langchain/middleware/built-in) 和 [Pydantic AI UsageLimits](https://pydantic.dev/docs/ai/core-concepts/agent/) 可限制模型请求或工具等用量|③模型与物理请求不同单位，另有并发预留、独立汇总、人民币保守占位。④报告收尾策略|局部中，整套高。两层限制可能提前停止或重复预留。只保留一个最终扣减者，旁路先只对账|
|Trace，runtime_trace.py:21、64|② [OpenTelemetry Python](https://opentelemetry.io/docs/languages/python/instrumentation/) 建立父子 span；[SDK tracing](https://openai.github.io/openai-agents-python/tracing/) 可记录生成和工具|③本地增量请求重建、哈希、来源链及晚到结算。⑤默认双写完整输入输出|轻量旁路低，替换高。默认关闭候选 SDK 外发及敏感内容捕获；只比较阶段、耗时、状态和不含正文的关联 ID。观测采样不得改变预算|
|Retry / Recovery，core/recovery_policy.py:15|② [LangGraph RetryPolicy](https://docs.langchain.com/oss/python/langgraph/use-graph-api) 和 [工具退避](https://docs.langchain.com/oss/python/langchain/middleware/built-in) 适合可安全重试的瞬时故障|④换检索路线、缺口补检、拒绝伪造计划。③外部动作去重。⑤无差别图节点重试|单个只读动作低，节点级高。已有 Provider 重试时不能再叠乘。分开记录逻辑操作和物理尝试|
|Structured Output，schemas/search_routes.py:44|① Pydantic 校验。② [LangChain ProviderStrategy / ToolStrategy](https://docs.langchain.com/oss/python/langchain/structured-output) 或 Runner 类型输出|③动态菜单和稳定 wire schema 共存。④可信来源绑定、判定规则与 Gate A/B|中。策略自动切换可多发消息或纠错请求，必须固定模式并比较错误分类。JSON 合法不保证引用成立|
|Persistence，report_inputs.py:125、159|② [LangGraph 持久化](https://docs.langchain.com/oss/python/langgraph/persistence) 支持保存线程进度；Sessions 更适合会话历史|④证据快照、引用版本、封存后无模型渲染。③跨外部调用与文件写入的原子提交。⑤另建会话数据库仅为重渲染|中高。新增存储、保留期、升级与恢复测试。内存 saver 不跨进程。先用句柄引用现有产物，测落盘字节和重复动作|

## 3. 候选组合与长期维护成本

|组合|能消除什么维护工作|仍需自行承担、绑定风险|建议|
|---|---|---|---|
|LangGraph 原图加局部能力|图执行和状态合并已有。检查点可能省去自行保存成功分支的代码|绑定图状态序列化与 saver 版本。变更节点名、恢复边界要做兼容测试|恢复需求明确时优先，已有[运行对照](verification.md)|
|LangChain create_agent 加中间件|普通原生工具轮、标准重试与结构输出|需引入完整依赖并维护消息和工具适配。与现有 LangGraph 同生态，跨模型仍需逐个验证|先选不涉及付费切换的脚本化路径，若只是在外层再次调用现有循环则停止|
|OpenAI Agents SDK Runner|标准 agent loop、工具、会话和追踪|模型选择并非锁死，但 Runner 的事件、输入项、会话和默认追踪有迁移成本。官方说明 tracing 默认开启且 span 可能含输入输出|离线 stub 对照，外发关闭且不加载真实论文。只有明确能删除旧行为分支才推广|
|Pydantic AI 或单独采用 OpenTelemetry|前者可试类型化依赖和用量约束，后者可单独提供跨服务时延观测|Pydantic AI 带来第二种运行模型，OTel 需维护字段、采样和导出策略。二者都不能代替证据验证|若问题只是诊断跨服务耗时，单试 OTel，无需同时引入 Agent 框架|
|继续维护现有实现|无 wire、历史回放与数据迁移成本；保留自动动作和领域失败语义|自行维护传输、上下文、并发与兼容矩阵。每次模型协议变化都需回归|当前优选，前提是修正 F1 并明确每个共享对象的生命周期|

没有用同名功能、源文件行数或函数个数估算重复率。值得替换的单位是**在保持验收行为时能实际退役的一段责任**。如果仍需并行运行旧循环、二次序列化和双重记账，优先保留现状。
