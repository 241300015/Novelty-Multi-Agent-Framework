# Novelty 运行问题与架构讨论归档

2026-12-14 · 历史记录，供排查与后续讨论使用。架构讨论已暂停，本文不构成实现规范或启动重构的授权。当前规范见 [AGENTS.md](../../../AGENTS.md) 和 [开发文档](../../agent/architecture-and-harness.md)。

## 1. 当时的目标与范围

基线阶段以正式入口找到论文、生成可核验的正式查新报告为目标。能生成报告、任务是否全部执行、证据是否足够分别记录。质量评价等 benchmark 建立后再做。保留来源核验、两道完整性检查和封存后渲染。保持 reference_search 未接入引导式菜单。后续工作不以运行时重构为前置条件。

审计对照 main 在 a5bdc71ae 的状态、[PR #47](https://github.com/241300015/Novelty-Multi-Agent-Framework/pull/47) 候选 dc1b448ac 和本地 FB4 修复 2333e89b7。以下行号按 2333e89b7，后续请按函数名查找。旧版本结果不可当作新版本验收。

## 2. 实跑快照

两篇 PaperInput，隔离本地配置，最多两轮，并发 4，设置 max_model_calls=210。秒数取整。下列 ID 为本地 outputs/baseline-20261214/ 下的运行目录名，每次见 0001/run.json。原始轨迹和论文未纳入此档。

|运行|版本|论文|模型|秒|Work|通过卡片|交付|
|---|---|---|---|---:|---:|---:|---|
|gate4|dc1b448ac|MF2033k6lC|4B|353|16|0|报告|
|gate9|dc1b448ac|MF2033k6lC|9B|416|15|2|报告|
|land4|dc1b448ac|01-Land-Use|4B|280|8|0|报告|
|land9|dc1b448ac|01-Land-Use|9B|31|—|—|规划失败|
|recheck4|2333e89b7|01-Land-Use|4B|22|—|—|规划失败|
|recheck9|2333e89b7|01-Land-Use|9B|403|28|0|报告|

四份报告均通过两道门控及封存核验。六次包含混合版本和重复样本，不能用于估算总体成功率。9B 的检索词在不同 AND 操作数组中部分重合，原实现整条路线拒绝。2333e89b7 保持分组与词序，回放此前 15 份成功计划结果不变。4B 复跑时却将数组分隔符和字段名写入词项，且出现冗余组。不可把这种内容猜成可用检索计划。两次失败均观察到并行请求被取消。此前 2,583 项离线测试通过仍未防止整篇失败。

另一次 Luna 运行 compactL（86b96bf1b，MF2033k6lC）耗时 714 秒，208 次模型请求，2,985,515 tokens，估约 1.72 元。39 个 Work，8 张卡，三点均证据不足。208 次请求指纹回放一致，增量事件相对同批完整展开节省 41.0%，仅指事件流。详见[基线记录](../../baseline-20261214.md)。

## 3. 问题索引

源码路径相对 backend/src/novelty_agent_framework/，另有标注的除外。实跑现象和静态风险分列，避免把可能性当作事故。

|主题|现象与影响|定位与当时状态|
|---|---|---|
|可靠性|单任务输出错误取消同级任务，阻止整篇交付|workflows/novelty.py 的 _plan_research_task、_require_complete_search_plans，tests/test_planner_recovery.py 当时明确测试取消语义。已有综合预留停止路径|
|可靠性|补检出现 coordinator.task.duplicate，部分缺口未解决|core/recovery_planning.py、workflows/novelty.py。需区分历史 ID 冲突和同类型重复，未确认每一例的具体原因|
|模块耦合|固定请求 16,000 字符，剩余 14,202，被拒绝|workflows/research_reading_policy.py 的 _read 与 core/tool_call_harness.py 的请求检查。未改预算策略|
|模块耦合|静态发现关闭运行记录会绕过部分模型调用、预留、物理检索请求检查|core/runtime_artifacts.py 的 _guard_model_start、reserve_provider_request 等。未实测关闭，不代表 Web 费用账本也失效|
|模块耦合|Luna 将结构化响应能力混同顶层参数，曾触发 HTTP 400|backend/env/model_client.py 与 profile，候选分支已修复|
|模块耦合|旧诊断依赖目录，历史摘要显示 0 次 Reviewer 阅读，回放实际为 34 次、2 轮|diagnostics/reader_records.py 与 scripts/*diagnostics.py 已兼容，历史摘要未改写|
|模块耦合|工具注册、菜单可选和实际使用并不等价|reference_search 已注册但菜单未暴露，按决定保持原状。正文解码复用与工具结果回放分别管理|
|信息流|静态发现同名材料在普通读取中优先研究库，在 Reviewer 多项匹配时被拒|tools/reference_reader.py 的 locate、tools/reader.py 的 _material_catalog 和 ainvoke。两库同 ID 合法，尚无实际错读证据|
|信息流|相同切片可有相同 read_id，读取成功后策略仍可能改写消息|persistence.py、tools/material_reader.py、core/tool_call_harness.py。材料版本、读取次数、实际入模、引用及采纳需要区分|
|信息流|检索有命中但可能零卡，观察到元数据不匹配、无覆盖等多类事件|需要按 Work 追踪获取、验证、阅读和采用，不能据此推断校验过严，也不能把未执行写成零命中|

## 4. 已讨论的方向，尚未批准实施

- 关注三个专题。执行系统处理失败范围、并发、取消和收尾。抽象系统处理职责归属、资源访问和接口演进。信息系统处理上下文、跨角色交接和材料复用。
- 主要工程参照为 Linux。讨论过把任务运行、资源计量、材料访问等共同职责从领域策略中分离，优先稳定面向应用的契约，允许内部实现演进。曾提出定义、任务、执行实例、资源、句柄、操作、事件等概念，尚未冻结。没有决定新建框架、替换 LangGraph 或采用操作系统进程隔离。
- 执行方面讨论过每个已派发任务有明确去向，保留成功同级任务，取消后迟到结果不能覆盖已采纳版本，实际已发生成本仍需结算。部分交付状态与报告标准尚未形成新协议。
- 信息方面讨论过共享已验证正文、保持角色独立进度和判断，采用有范围的材料引用区分同名资源。稳定请求前缀与 KV 复用存在条件限制，未决定跨阶段拼接缓存或共享完整对话。
- 多人协作方面讨论过子系统维护范围、独立分支、合入前集成验证和兼容性反例。切换追踪格式不应改变预算行为，切换缓存不应改变来源，材料变更不能继承旧授权。未改变仓库流程。
- 停止点为讨论最小运行时究竟需要哪些能力。此问题留待后续另行决定。本轮只允许当前工作流的最小可运行修复。

## 5. 资料入口

- [李博杰原书及版本说明](../../reference/README.md)，重点为上下文工程、工具、可观测性和多 Agent 协作。
- Linux v6.12 的 [退出与回收](https://github.com/torvalds/linux/blob/v6.12/kernel/exit.c)、[层级计量](https://github.com/torvalds/linux/blob/v6.12/mm/page_counter.c)、[打开](https://github.com/torvalds/linux/blob/v6.12/fs/open.c)、[读取](https://github.com/torvalds/linux/blob/v6.12/fs/read_write.c)、[页缓存](https://github.com/torvalds/linux/blob/v6.12/mm/filemap.c)、[结构兼容](https://github.com/torvalds/linux/blob/v6.12/include/linux/uaccess.h)。
- [Linux 开发和集成流程](https://docs.kernel.org/process/2.Process.html)及[内部接口演进说明](https://docs.kernel.org/process/stable-api-nonsense.html)。
