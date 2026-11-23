# Planner v1 两阶段实现方案

本文是新工作树的实施设计。接口载荷以[数据契约](planner-v1-data-contracts.md)为准，业务规则以[设计原则](planner-v1-principles.md)为准，用例编号引用[首版验收表](planner-v1-acceptance.md)。第一批接入常规 literature_search。补检任务另有上下文与档数约定，在其契约确定前沿用现有路径。

## 1. 调用入口与职责

[Workflow 的任务规划节点](../backend/src/novelty_agent_framework/workflows/novelty.py)按任务并发调用 SearchPlanner.aplan，支持同步 planner，随后验证任务绑定、保存计划并投递 Researcher。当前 [SearchPlannerAgent._plan](../backend/src/novelty_agent_framework/agents/search_planner.py)在一次调用中请求整份 SearchPlanDraft，自行循环纠错，再调用 build_runtime_plan。现有 [PlannerRepairHarness](../backend/src/novelty_agent_framework/core/planner_repair.py)服务于旧输出的菜单、路径与补丁协议。

保留 Workflow 可见的 plan(point, task) / aplan(point, task) 门面。v1 的门面直接委托给新增 core/planner_harness.py 中的 PlannerHarness。一次调用创建一份局部状态。Agent 可跨任务共享模型与 Prompt 配置，Harness 可共享不可变规则定义；候选、冻结目录、repair、计数器和事件均归本次调用。LangGraph 仍只看到一次任务规划，恢复已有正式计划时直接走版本化读取。

| 代码位置 | v1 职责 |
| --- | --- |
| agents/search_planner.py | 对外门面与两个有名模型操作。分别组织 Prompt、输出 schema、单次模型调用和返回解析，英文材料需要补译时，另提供一次按字段翻译操作。 |
| core/planner_harness.py | 绑定输入、锁定规则快照、准备并校验目标语言输入、执行两个阶段、冻结与采纳、控制预算和终止。 |
| schemas/search_plan_draft.py、schemas/domain.py 或同包内的 planner_v1.py | 在独立的 v1 类型中实现已定契约。建议集中在 schemas/planner_v1.py，旧计划类型保留供读取。 |
| core/planner_validation.py | 纯函数。概念语义字段的可执行约束、骨架引用和结构、两对梯度的确定性判定。 |
| agents/search_plan_compiler.py | 在已有模块增加纯函数 compile_strategies，逐处展开词项，保留树形和配对。旧模板只服务于旧计划。 |
| config/schemas.py、config/factory.py、prompts/search_planner/ | 规则配置与组装、阶段 Prompt。工厂在构造期校验规则定义；Harness 在任务开始时选取并锁定已加载版本。 |

## 2. Agent 暴露的方法

| 方法 | 输入 → 输出 | 调用者 |
| --- | --- | --- |
| plan / aplan | NoveltyPoint、ResearchTask → 已验收计划 | Workflow 与独立脚本通过同一 SearchPlanner 端口获取正式计划。 |
| translate_inputs / atranslate_inputs | 有稳定来源键的待译字段 → 相同来源键的英文译文 | Harness 的语言准备步骤，仅在英文投影有待译内容时调用。 |
| generate_concepts / agenerate_concepts | ConceptStageInput → ConceptDraftSet | Harness 的概念阶段。 |
| generate_strategies / agenerate_strategies | StrategyStageInput → StrategyChoices | Harness 的策略阶段。 |

每组同步与异步变体共用请求构造、输出解析及错误映射。同步变体使用 ModelClient.complete；异步变体使用 acomplete，只有同步实现的兼容客户端通过 asyncio.to_thread 调用。翻译和两个规划阶段共用模型传输设施。两个规划操作各自选择 prompts/search_planner/concepts.md 或 strategies.md 和对应 schema。每个阶段方法每次只派发一次模型请求，语法或 schema 错误携原始返回及结构化 issues 交回 Harness。模型客户端内部的传输策略计入实际请求预算。支持结构化响应的配置使用本阶段 schema，其余沿用 JSON 响应、Prompt 内 schema 和本地严格验证。所有入口均执行本地验证。

Harness 在 ConceptStageInput / StrategyStageInput 上构建数据契约指定的 repair 字段。首次调用无此字段。可修正错误调用同一个生成方法，返回该阶段完整候选。当前任务的合法枚举、含义和约束来自规则快照；Prompt 只保留生成指令与插槽。复用现有 model registry、options、工具调用拒绝、截断识别和错误分类。

## 3. Harness 的成功路径与失败出口

同步与异步门面共用一份阶段编排。沿用现有单一异步运行函数的模式，门面选择对应的生成方法；同步入口在事件循环外驱动该函数。下图中的返回值和函数名表示业务职责。

```text
plan / aplan(point, task)
  检查任务与查新点绑定 → 锁定规则 → 准备任务语言快照
    英文内容有缺项时先补译；检查完整性与汉字残留，通过后固定快照
    两个规划阶段及其局部修正均引用这份快照
  概念循环
    generate_concepts(概念输入以及本阶段 repair)
    validate_concepts(candidate, rules)
    freeze_catalog(candidate, binding, rules.version) → catalog
  策略循环
    generate_strategies(策略输入、同一 catalog 以及本阶段 repair)
    validate_strategy_set(drafts, catalog, rules)
    compiled = compile_strategies(drafts, catalog)
    validate_gradient(compiled, rules)
  记录已采纳骨架 → 交付 SearchPlanV1(catalog, compiled)
```

freeze_catalog 由 Harness 在整份候选通过后调用，依顺序赋予 C1…Cn。目录节点及内部序列使用不可变表示，JSON 中仍输出数组。第二阶段复用同一对象，传给模型的是其只读序列化值。compile_strategies 按 strict、medium、broad 输出 S1、S2、S3。梯度验收前的编译结果只作为本次候选。

| 事件 | Harness 行为 |
| --- | --- |
| 模型输出无法解析、字段非法或策略逻辑错误 | 保留 previous_output；把本地问题映射到 code、JSON Pointer path、message。只在当前阶段重试，重新验收整份候选。从词项层发现的梯度问题定位回草稿中的档位。 |
| 英文准备未完成 | 将漏译、错键或残留汉字反馈给翻译操作。超出预算时记录 language_preparation 失败；概念与策略调用次数均为零。 |
| 已证明目录不能形成三档 | 以目录不足结束，记录冻结目录及证明原因。首版至少识别 G06。未证明的情况用真实终止原因，例如策略修正预算耗尽。 |
| 暂态超时、限流或传输失败 | 沿用现有分类及有界退避，重发同一输入和原 repair，独立记录传输重试。取消立即向上传播。 |
| 输入或规则错误、预算耗尽、同条件截断、内部编译不变量破坏 | 分类终止，由已有规划失败出口上抛。保留阶段、终止原因和已有目录。内部错误单独记录，避免误要求模型纠错。 |

一次成功规划包含两次首次生成；需要模型补译时，在此之前增加一次首次翻译。三次派发均计入同一任务与上游预算。首次翻译可把缺项合并为一次请求；翻译修正、阶段修正和传输重试独立计数。开始时若剩余预算不足以完成已知的必需派发，报告预算不足。沿用 current_runtime_artifacts().record_planner_event，事件记录运行上下文、point_id、task_id、task.attempt、规则版本、阶段和派发序号；正常成功路径能读到冻结目录、已采纳骨架与最终计划。

## 4. 校验与编译的接缝

校验函数返回结构化问题列表，空列表表示该项通过。内部故障或计算资源耗尽走独立错误分类。Harness 决定是否重试。编译器只接收通过骨架检查的输入。

1. **validate_concepts**。英文任务逐项检查 canonical_term 与 aliases 中的汉字残留，定位具体字段。检查必填字段、非空词项、规则枚举和至少一个 required；按 F01–F06 验证。按当前版本生成 schema 并在本地使用同一份枚举。旧规则中的 escape、importance 等字段只属于旧契约。
2. **validate_strategy_set**。Harness 先按冻结目录将每处 use_aliases 开关绑定到本概念的别名。校验器检查三档恰好各一、树形、ID 和绑定后的别名归属。递归计算保证命中的概念，叶取自身、AND 取并集、OR 取交集，每档根覆盖全部 required。角色检查可展平连续 OR；比较共同条件以外的直接替代项时使用概念 ID。对 S06 的共享 R，只在角色判定的临时视图中消去；S07/S08 的复合路线保留分组，模型决定是否可互替。S11 要求原树两处 R 的别名选择仍独立。实现以这些可执行案例为界，避免自行添加“整组角色集合必须相等”的限制。
3. **compile_strategies**。只读目录查表。叶无别名时输出单个 term，有别名时输出“规范词 OR 本处所选别名”。AND / OR 组递归保留子树。严禁跨分支合并同一 ID 的别名。例如 (R[x] AND A) OR (R AND C) 中，只有 x、C 的输入必须不命中。返回数据库无关词项树，供梯度校验和交付共用。
4. **validate_gradient**。对相邻的词项树 P、Q 检查两个布尔问题。P 且非 Q 有解表示方向错误；无解后，Q 且非 P 有解表示严格放宽，无解表示等价。内部求解中的取反只用于验证。首版建议实现有界的布尔赋值搜索，以字面词项为共享变量，对部分赋值进行短路求值和剪枝，返回实际反例或放宽见证。使用规则配置的树大小与求解工作量上限；达到求解上限返回“未完成判定”，单独记录，不能据此认定无解或目录不足。G01–G07 可用独立小规模真值表对照。此算法不需要新增外部依赖。

## 5. 从交付计划接到现有执行器

当前 [Workflow](../backend/src/novelty_agent_framework/workflows/novelty.py) 显式执行 SearchPlan.model_validate，TaskResearchRequest 与数据库检索请求也声明旧类型。当前 [QueryAdapter](../backend/src/novelty_agent_framework/tools/database_search/adapter.py) 解析 C 编号字符串并使用整档 use_alias。[StructuredSourceRetrieval](../backend/src/novelty_agent_framework/tools/database_search/structured_retrieval.py) 会构造 fallback 链并重建 SearchStrategy。上述位置需要共同完成 v1 接线。

- **统一读写。** 在现有 schema 与 persistence.py 边界提供一次计划反序列化和绑定校验。正常读取与恢复使用同一入口。SearchPlanV1 从 catalog 暴露只读任务标识和语言；JSON 仅存契约字段。已知历史格式集中读取，能证明语义与绑定等价时才迁移。缺少必要语义或含当前树无法表达的运算（例如排除条件）则保留原件及版本记录，可供历史查看；恢复为当前可执行计划时返回明确原因。未识别版本同样明确报错。迁移不得猜测 required、静默删去 NOT 或重新调用模型。
- **统一消费。** Workflow 和 Researcher 继续通过计划端口传递已验收计划，调度器仅选择本轮策略 ID。QueryAdapter.compile 继续返回 CompiledQuery；在适配层共用词项树遍历，provider 负责自己的字面值渲染、转义、字段和表达能力检查。报告格式化和数据库编译分别读取同一份词项树，保持分支与配对。版本识别集中在读写边界，业务消费者无需各自判断旧字段或重建 Planner 的语义。
- **独立保存执行记录。** 沿用现有运行存储与请求归因。正式计划按运行、查新点、任务和规划尝试绑定。完整验收后一次发布；相同尝试重试写入相同内容可复用，内容冲突应显式报告。聚合文件更新沿用运行隔离并采用单写者或并发保护与原子替换，防止交错覆盖。实际查询、执行子集、预算或适配层错误单独记录。恢复已发布计划时只校验和读取快照。
- **统一构造。** 字典与类型化配置入口共用 Planner 的组装步骤。配置加载语言准备和两阶段所需的 Prompt、规则版本与预算。业务规则和配置随下次规划加载。已交付计划只依赖持久化结构即可读取。

## 6. 实施与验收次序

| 顺序 | 可交付的改动 | 完成条件 |
| --- | --- | --- |
| 1 | 领域类型、持久化读写、规则加载、纯校验与编译 | F/S/G 通过；保存后在新进程读取，逐节点一致，保留 S11 的两处选词。 |
| 2 | 语言准备、两个生成操作与 Harness | 脚本客户端经 plan / aplan 验证：已有完整英文调用两次，需补译的正常路径调用三次。翻译失败止于准备步骤；策略重试沿用同一英文快照与目录。 |
| 3 | 两个工厂、Workflow、检索与报告 | 正常和恢复入口均校验版本及任务绑定；多个消费者读取同一计划；验证历史、补检与 demo 的现有入口，再启用常规任务新链路。 |
| 4 | 回归与样例验证 | 离线覆盖如下矩阵；M01–M05 继续由并行实验评估语义，翻译质量另对照源文。 |

## 7. 双语接线与消费面

[Coordinator](../backend/src/novelty_agent_framework/agents/coordinator.py) 已按启用语言独立派发任务。Harness 使用 task.language 准备同一查新点的中文或英文输入。上游保留原始材料；英文输入先完成第 8 节约定的覆盖与语言检查。核对实际发送的 system、user、schema 和修正反馈，包括现有中文说明包装器，确保英文规划上下文没有夹带中文。英文请求使用英文规则说明，枚举机器值与中文任务相同。[输入和产物契约](planner-v1-data-contracts.md)

| 消费面 | 实施范围 |
| --- | --- |
| 端口与工作流 | ports/interfaces.py、workflows/novelty.py、workflows/state.py、schemas/research.py 和 schemas/references.py 接入正式领域类型。正常调用和恢复早返回都校验任务、查新点及语言。 |
| 保存与回放 | persistence.py、单任务回放入口 scripts/run_single_research_task.py、当前使用的诊断工具共用计划读写入口。规则更换或模型离线时也能重读历史快照。 |
| Researcher 与检索调度 | workflows/research_task.py 生成阅读投影；research_reading_policy.py 用策略 ID 表示轮次，structured_retrieval.py 调度已选正式策略。完整计划保持不可变。 |
| 数据库编译 | 公共 QueryAdapter 遍历 AND / OR 并保存括号；arXiv、IEEE Xplore、Springer、ScienceDirect 和离线 null_catalog 接入统一的叶节点渲染接口。各平台在自己的实现内处理字段、长度和语法限制。通用计划、Harness 和 Workflow 均无需识别数据库。 |
| 报告与实际请求 | tools/renderer.py 从正式树生成可读表达式。CompiledQuery.query 继续流向 HTTP 执行器；命中解析、全文和证据处理继续使用已有接口。 |

### 7.1 平台保真验证

以 arXiv 为例，既有代码支持按角色选择字段以及拆分长英文短语。对只有 term 的通用叶，适配器使用统一默认检索字段和字面值短语渲染。Web 通道会再转换为高级检索槽位，超限时可能截断，部分括号语义尚待验证。将最终请求参数纳入适配器验收。平台无法表达一项已交付策略时，由该适配层记录可识别的能力错误；上游的目录、词项树及其他数据库执行均保持独立。

### 7.2 最小回归矩阵

- 英文已有完整输入、缺查新点译文、技术特征部分缺译、只有中文任务说明。检查准备步骤的派发数、逐字段来源绑定，以及两次规划请求使用同一份全英文内容。翻译失败不进入概念阶段。
- 英文候选的规范词或单个别名混入中文时，在冻结前拦截；修正请求仅包含英文反馈与定位，原始错误可在审计中追溯。中文任务可使用 GNN 等通用缩写。
- 保存含 Unicode、同词面、局部别名和配对分支的计划；新进程回读并再序列化，比较节点类型、字面值、子节点顺序、档位、策略标识和任务绑定。更换当前规则后读回同一快照。故障写入与并发写入不得产生半份计划或覆盖另一任务。
- 对同一份已读回计划执行报告展示和多个数据库离线编译，比较前后领域数据。某个适配器遇到能力限制时，其他适配器仍能独立消费。覆盖历史未标版本、未知版本和无法无损迁移的样本。
- 对四个实际 provider 和 null_catalog 验证词项字面值、分组、转义、长度以及执行失败归因。真实平台语法与实际召回另行验证。
