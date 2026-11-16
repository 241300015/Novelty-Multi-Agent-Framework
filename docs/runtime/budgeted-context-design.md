# 按预算构建 Researcher 上下文的模块设计

状态：设计草案，尚未实现；已于 2026-11-16 补充历史聊天追溯并调整优先级。当前工作树源码基线：`7ff63dd0`，不是 Researcher 专属分支的最新实现。

每次模型调用只接收当前决策需要的工作区；完整轨迹、材料和已提交成果保存在模型上下文之外。模块负责选择、卸载、恢复和计量输入，任务流程负责决定材料是否处理完成，现有准入检查负责最后的发送许可。

首个接入对象是 TaskResearcherWorkflow，覆盖探索、收尾、格式修复和证据纠错。其他 Agent 保留现有行为。第一版不引入模型摘要、向量数据库或跨任务记忆；不承诺用有限窗口完成任意大的不可拆分判断。

## 0. 历史决定与此次设计的修正

本节依据实际聊天消息、封存文档和实验记录，区分用户决定、助手建议及已有实现；不是根据聊天标题推断。日期为 Asia/Shanghai。

| 时间及聊天 | 已核实的讨论与结果 | 对此次设计的约束 |
| --- | --- | --- |
| 2026-09-30，仓库 Harness 核查 | Reader 去重没有消除重复正文；状态投影不是历史压缩；准入能拒绝但不能恢复 | 保留准入与上下文组织的职责区分。见 [既有核查](../issues/02_Harness与上下文管理.md) |
| 2026-11-02，《恢复分支开发上下文 (2)》 | 用户同意分批处理已读原文并保留溯源，强调跨批合并、预算不足时保留成果；要求“不让超限成为不成卡的原因” | 验收应让固定长材料越过原超限点并继续判断，不要求必然成卡；不能只实现拒绝超限 |
| 同一聊天，随后讨论 | 用户提出压缩 Agent，后明确由 Harness 监测主 Agent 每次输入；部分信息交运行记录保管；指出阅读与 coordinator.synthesize 都出现过超限 | 公共能力可复用，各 Agent 接入分别验收；Coordinator 热点列入后续范围，不能因 Researcher 通过就宣称全链路解决 |
| 2026-11-02，《设计通用上下文压缩方案》 | 用户最终要求先针对易越界环节制定策略，并明确“封存通用压缩agent的设计” | 通用语义压缩仍封存；优先单篇构卡、阶段输入与局部纠错。不能把此前问答当成重新启动压缩 Agent 的授权 |
| 2026-11-02，《无证据判断》 | 区分模型读后排除、构卡超限失败和没有可读材料 | 技术失败/未处理不能计为无证据；上下文模块也不承担排除理由的语义核验 |
| 2026-11-15，《修复 Reviewer 并改进查新结论》 | 同一批六条证据的完整历史/精简上下文对照，三组配对；12,131→11,535 输入 token，均未超窗，但精简组评判未改善 | 超限、输入冗余和证据使用质量分别验收；不能承诺删历史会改善判断 |

可复核的历史材料位于其他现存 worktree，以下链接是跨工作树证据，不代表这些文件已合入本分支：

- [通用压缩 Agent 封存记录](/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher/docs/archive/20261102_generic_context_compression_design.md)。
- [Researcher 上下文热点证据](/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher/docs/researcher_context_overflow_evidence.md)。
- [Reviewer 上下文配对实验](/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-reviewer-rebuild/docs/experiments/20261115_reviewer_context_ablation/REPORT.md)。

最强超限样本是 SDT-GNN 的单篇构卡请求：仅两条消息，422 个 quotation_options，历史测量输入 35,327、输出预留 4,096，总量 39,423 > 32,768；chat 未派发。该样本不依赖长对话历史。schema 另有较大选项枚举；历史测量详情未列 response_format，不能擅自把 schema 字符换算后加到历史 token 数上。

Researcher worktree 的 `refactor/researcher-source-binding` 当前提交为 `832f9a9a`，已存在 [ResearchCardHarness](/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher/backend/src/novelty_agent_framework/core/research_card_harness.py)：按 Work 隔离、程序生成选项并通过 BoundQuote 回填原文与定位；guided 全文续读也已由程序自动推进。本分支没有该实现。后续接入应先对齐这条既有路径及其依赖，不整体合并混杂分支，也不重复实现或退回让模型抄写引文。

因此，此次设计优先顺序修正为：

1. 共享完整请求计量与阶段预算；先接 ResearchCardHarness 的单篇原文选项分批、批内分析/选择、有限原文构卡及有界跨批合并。保留已有效处理/未处理范围账本。
2. 动作选择按当前阶段投影；保留停止检索所需的整体进度、未处理候选与问题。纠错只带当前 Work/批次及必要错误。
3. 为上述流程提供持久化和确定性的有限原文恢复。模型自主 `context_read` 是可选扩展，其必要性与成本仍须实验；本轮用户要求设计回读，并不要求必须先增加一个模型工具。
4. 只有既有流程确实缺少阶段承接能力时，再采用本文候选提交/结束协议的扩展。它是当前旧基线下的方案选项，尚未被用户确认，不能当成第一阶段的必改范围。

封存前还有需要准确保留的限制：用户要求压缩调用计入总 token 统计、单独记账，但不扣主任务预算且不设压缩消耗限额；该决定只属于封存的压缩 Agent，不是当前 Reader 或普通研究调用的免计费规则。压缩失败的具体停止判据、允许追加主 Agent 预算恢复、测量不可用就停止发送这三个后续问题没有得到确认。本文相关失败策略属于新的工程建议，不能标作历史共识。原计划支持显式恢复；完整会话恢复在本文暂后置，是范围变化而非已交付能力。

## 1. 现有代码与必须处理的约束

| 位置 | 已有能力 | 接入约束 |
| --- | --- | --- |
| [tool_call_harness.py](../../backend/src/novelty_agent_framework/core/tool_call_harness.py) 的 `_build_context`、`_run`、`_finalize` | 从完整 trace 生成消息，管理工具调用、预算和收尾 | `_build_context` 保留全历史；状态投影另外插入。新模块只改变发送视图，不能裁掉返回给下游的 trace |
| 同文件 `_project_runtime_state` | 从真实观察生成阅读范围、提供方状态、checkpoint 和预算 | 没有候选语义处理状态；列表仍会随任务增长，不能原样全部设为常驻 |
| 同文件 `_ReaderState` | invocation 内 Reader 缓存、EOF 检查 | 重放仍返回完整正文；当前缓存登记要求投影含 sha256，而普通单段 Reader 投影不含该字段，不能假设正式路径均能命中缓存 |
| [reader.py](../../backend/src/novelty_agent_framework/tools/reader.py)、[reference_reader.py](../../backend/src/novelty_agent_framework/tools/reference_reader.py) | 单段/最多四段读取；内部支持 namespace | Reader 对外入口当前按裸 artifact_id 在 manifest 中定位；回读已知材料需要按持久化地址精确解析，不能再次猜 namespace |
| [persistence.py](../../backend/src/novelty_agent_framework/persistence.py) 的 `read_document_slice` | 校验 manifest、路径、文件哈希；返回确切字符区间和确定性 read_id | 可复用读取实现；还要核对原记录的 expected sha256，避免 manifest 与文件同时更新后静默读取新版本 |
| [research_task.py](../../backend/src/novelty_agent_framework/workflows/research_task.py) | 最终草稿经过 Builder；从完整 trace 提取可信 reads 和 bundles | 当前通常在最后集中产卡；`_correct_rejected_cards` 将全部 reads 再次塞进纠错请求，必须同步接入 |
| [evidence_checkpoint.py](../../backend/src/novelty_agent_framework/tools/evidence_checkpoint.py) | Builder 检查、持久化后确认、结果合并、显式恢复 | 只是证据 checkpoint，不能当作完整会话恢复；同 Work 后续提交的覆盖规则需与分段处理协调 |
| [research_reading_policy.py](../../backend/src/novelty_agent_framework/workflows/research_reading_policy.py) | 程序管理当前菜单、轮次和阅读游标 | 当前没有候选评估/提交阶段、历史材料回读菜单；`consumed`、EOF 不等于已完成语义判断 |
| [config/schemas.py](../../backend/src/novelty_agent_framework/config/schemas.py) | 类型化 Harness 配置默认 guided_reading/text_choices 开启 | 此处和 TaskResearcherConfig 都禁止 guided_reading 与 evidence_checkpoint 同开。不能只改一个开关就宣称支持持续卸载 |
| [model_client.py](../../backend/env/model_client.py)、[context_admission.py](../../backend/env/context_admission.py) | 最终 payload 序列化、精确计数与准入 | ModelClient 目前只有 complete/acomplete，没有无生成调用的预估接口；START 在准入之前发出，本地拒绝也可能计入调用预算 |
| [runtime_artifacts.py](../../backend/src/novelty_agent_framework/core/runtime_artifacts.py) | debug 轨迹和请求记录 | debug 可关闭，不能成为卸载后唯一的可恢复存储 |

类型化配置默认值、TaskResearcherConfig 的代码默认值和配置加载入口有差异；上线以实际解析后的配置为准。旧实验中的开关状态不能代替当前实现核查。

## 2. 模块职责和接口

新增 `core/context_builder.py`，对 Harness 暴露一个主要入口：

```python
builder = ContextBuilder(policy=policy, store=store, measure=request_sizer)
result = await builder.build(frame)
# result.messages / result.options 是本轮唯一发送视图
# result.manifest 记录选择、卸载、恢复、token 和失败原因
```

这是拟议接口，不是当前已有类型。职责划分如下：

| 输入或依赖 | 内容 |
| --- | --- |
| `ContextFrame` | 可信 task scope、invocation_id、单调递增的 trace revision、完整 trace、最新运行状态、当前阶段及本轮指令、最终 ModelCallOptions |
| 阶段需求 | 当前候选、需要的原文/草稿引用、未解决纠错、已确认的候选提交；由工作流生成，不要求通用 Builder 理解论文相关性 |
| `ContextPolicy` | off/shadow/enforce、输入 token 上限、安全余量、计量次数上限、恢复字数上限；不给模型修改 |
| `ContextStore` | invocation 内的持久化轨迹、材料目录、候选提交记录及版本；实现中组织索引，不把存储细节交给调用者 |
| `request_sizer` | 使用实际模型配置和共享序列化逻辑，计量完整 messages + options；不发起生成、不消费模型调用尝试额度 |
| `ContextBuildResult` | messages、options、选择清单、输入/输出预算、payload 指纹；或结构化 build failure |

`build` 不调用模型、不改变任务阶段、不消耗探索次数、不判定证据充分性。它可以持久化本次新增 trace 和读取已授权的本地材料，必须服从截止时间。语义状态由工作流提交，不能从自由文本推测“任务已完成”。

每个 `ainvoke` 创建独立 store/session；不能将状态放到多个并发任务共享的 Harness 实例上。scope 至少绑定 output_root、run_id、subject_paper_id、novelty_point_id、task_id、attempt、invocation_id；缺少执行标识时由运行时生成，不能由模型填写。

```mermaid
flowchart TD
    A[完整 trace 与已持久化候选成果] --> B[ContextBuilder]
    P[当前阶段 菜单 输出格式 预算] --> B
    S[ContextStore 与 ReferenceStore] --> B
    B --> M[共享 payload 序列化与 token 计量]
    M --> D{满足预算}
    D -->|可卸载| B
    D -->|满足| G[ModelClient 最终准入]
    G --> L[模型调用]
    L --> H[Harness 执行并记录真实结果]
    H --> A
    D -->|必要内容仍过大| F[阶段拆分或保留成果并返回部分完成]
```

## 3. 保留与卸载契约

区分三个事实：`observed` 表示工具确实返回过；`resident` 表示本次模型输入含有；`settled` 表示当前流程已有明确、可恢复的处理结果。三者不能互相推导。Builder/审计读取完整可信观察集合，不受 resident 集合限制。

| 信息 | 保留规则 | 卸载后的承接方式 |
| --- | --- | --- |
| 系统规则、当前查新点与任务约束、目标论文排除规则、恢复指令 | 第一版逐字保留原系统提示和初始任务消息；超大时显式失败 | 后续再拆成版本化任务契约，不能先用摘要替代约束 |
| 当前合法工具/菜单、输出 schema、当前阶段、停止原因、预算 | 当前版本必留；菜单在计量前生成并冻结 | 历史菜单可卸载；历史 option_id 不恢复为当前权限 |
| 未完成的 assistant tool-call/result 事务 | 不允许出现孤立 tool 消息；pending call 不可删除 | 先按原 Harness 路径补齐成功或失败结果，再开始选择 |
| 最近一次尚未处理的工具结果、纠错指令 | 保留本轮必须处理的结果及错误码；实际观察不可改写 | 巨大结果进入显式分段处理阶段，不能假装模型已经看完 |
| 当前待提交证据的原文 | 引文原字面、位置、来源、限定条件和待解决冲突必须可见 | 持久化并通过 Builder 的提交可承接；否则继续保留，或进入显式回读/分段处理流程 |
| 历史 Reader 正文 | 当前不依赖且具备可执行回读路径时可卸载 | 保留处理状态、read_ref、必要的待办；回读恢复原文 |
| 已确认的候选结果 | 当前候选和当前比较依赖的语义记录保留 | 其他结果外置，提供总数、当前页及目录游标；程序最终合并全部成果 |
| 检索返回的大列表、重复正文、已处理工具错误详情 | 处理完成后外置；重复正文只保留一个驻留副本 | 候选/来源分页目录、错误码、是否解决、工具观察引用 |
| 模型自由文本解释 | 没有被结构化接收时不能当作可靠任务状态 | 活跃工作单元结束后可移出；重要判断应先提交为带依据的记录 |
| 完整 trace、原始 observations、原文文件 | 不从审计存储删除 | 只裁剪模型发送视图，不篡改原观察或引文 |

卸载必须同时满足：已成功保存；有 scope 内可解析的引用；不处于当前不可拆分依赖中；仍需判断的材料有具体恢复入口。不能仅因“消息很旧”“读到了 EOF”“模型已经输出过一句结论”而删除。

状态表自身也有预算：常驻只有任务身份、当前候选、当前纠错、全局计数和当前页。完整读区间表、全部候选、checkpoint 卡片列表都存外部。目录分页必须给出总数、筛选条件和下一页游标，避免将未展示候选误认为不存在。菜单分页只改变展示，不执行/跳过候选、不推进研究轮次。

可信运行状态与外部文本分开渲染。模型笔记、论文内容、工具错误原文属于数据；即使由程序拼装，也不能升级成 system 指令。

## 4. 持久化地址与回读

对模型发放运行时生成的短 `context_ref`，不接受任意路径。内部目录保存：

```text
context_ref → scope + kind + source_event_id
            + namespace + artifact_id + expected_sha256
            + original_read_id + char_start + char_end + work_id
```

这里的 scope 隔离任务；材料地址包含 namespace 和版本。原文引用从完整 `ResearcherToolObservation` 建立，不能只从缺少 sha256 的 model_context 建立。字符范围采用现有 Python Unicode 字符切片语义、左闭右开，不能误用字节/token 偏移。

首版先由构卡流程按程序绑定的来源选项恢复有限原文，不增加模型自主回读的必经步骤。若后续需要自主恢复，可新增 `context_read` 工具，参数只含 `context_ref`、受限 `max_chars` 和运行时分页 cursor；无目录路径、任意 namespace 或任意任务参数。现有 `reader` 继续负责读取新的材料区间。自由工具模式注册该工具；guided 模式通过当前 `choose_research_action` 菜单提供“回读已读片段/查看已存结果/目录下一页”，模型仍只选择运行时发放的 option_id。下述权限、版本及区间规则同时适用于程序恢复和可选模型回读。

回读步骤：

1. 解析句柄并核对任务、attempt 和 invocation 的访问范围；重新应用目标论文排除、RecoveryToolRegistry 限制，以及当前阶段权限。恢复接口不能绕过原 registry 检查。
2. 按引用中的 namespace 找到 ReferenceStore；先核对当前 manifest 与 expected_sha256，再调用 `read_document_slice` 校验路径和文件。manifest/文件一起换版也必须拒绝旧引用。
3. 原范围完整恢复时核对 original_read_id、范围、哈希和正文；若因预算只恢复子范围，使用新生成的 read_id，并记录 parent_read_ref，不能沿用原 read_id 冒充整段读取。
4. 形成完整可信观察并追加 trace；模型收到确切正文、范围、是否还有下一页及恢复类型。恢复段进入当前 resident 集合，至少保留到对应动作完成。
5. 无权限、失效、缺失、哈希变化、超限分别返回明确失败。不能退回相似文献、自动切 namespace 或静默重新联网获取。

一次普通工具调用的 assistant/tool 配对保持完整。历史正文卸载时，可以将**发送视图中的**工具正文替换为有 ref 的明确外置回执，保留角色及 tool_call_id；已经完成并被状态承接的整段交互也可整体移除。原 trace 不变。text_choices 模式仍使用原 user observation 形式，不伪造 tool 消息。

回读已有观察不计作新发现、新证据或新的阅读覆盖；仍消耗模型输入 token、实际恢复 I/O 和相应动作额度。新增 `max_restore_chars` 上限；模型主动回读消耗原工具总额度，自动加载本轮必需原文不增加虚假的模型工具调用，但必须记录恢复事件并受同一恢复字数/时间上限限制。重复回读不因缓存命中而无限免费。新读取继续按原 Reader 预算计费。

回读缓存分开维护 `observed_ranges` 和 `resident_ranges`。内容已在当前工作区时可以复用单份正文；已卸载时必须恢复正文，不能仅答“已经读过”。缓存需校验版本，所有引用都从原始观察登记。原 `_ReaderState` 的复用路径应走相同规则。

## 5. 证据提交与持续卸载

### 5.1 兼容阶段

保持 ResearchFinishDraft 原协议，未提交的引用依赖留在工作区。优先消除重复正文、旧预算/菜单、已解决错误和可恢复检索详情。对没有结构化语义处理结果的材料采取保守策略。

此阶段能防止无声截断，但如果待产卡原文累积超限，会显式返回部分完成。它不能证明长任务已经解决。最终 tool-free 收尾不会突然要求模型回读：收尾前必须已加载依赖；装不下就不调用模型去猜测原文。

### 5.2 当前旧基线下的候选成果持久化备选方案

以下是尚未对齐 Researcher 分支时形成的扩展设计，不是历史已批准方案。实际接入优先保留 ResearchCardHarness 的短选项选择与 BoundQuote 回填协议，把分批分析、覆盖账本和持久化放进该流程。只有确认既有协议无法承接任务后，才采用以下独立阶段与新结束协议。

为实际默认使用的 guided/text_choices 流程增加 `assess_candidate` 阶段。流程：

```text
读取必要片段 → 候选判断 → Builder 校验并持久化 → 确认回执 → 卸载正文 → 下一候选
```

引导选择阶段仍只输出 option_id；进入候选判断阶段后，使用单独 schema 提交 `cards / no_card / defer` 之一。运行时绑定候选，模型不提供任务和材料权限。cards 使用现有 EvidenceCardDraft；no_card/defer 必须带理由和未解决问题，程序记录为模型判断，不升级成“无相关文献”或“已证明不相关”。未返回或未落盘的判断均为 unsettled。

复用 EvidenceCheckpointSession 的“Builder 校验→原子写入→确认”顺序，但需要补齐：

- 接通 guided policy 与 checkpoint 的组合并修改两处配置验证；只删除禁止条件不算实现。
- 候选状态保存 cards、判断依据引用、未解决问题、版本及实际验证阶段。Builder 通过仍不代表 Validator/Reviewer 通过。
- 单篇材料本身过大时，在片段组结束后提交局部引用/待办；若结论必须同时读取装不下的多段，则返回不可拆分依赖超限，不能靠卸载解决。
- 同一 Work 多次片段提交不能用后一张卡意外覆盖前面成果。候选提交保存累积草稿版本；明确采用完整替换或确定性合并，并保留旧版。语义修订需要模型明确提交，程序不能自行拼接不相容结论。
- Builder 继续检查完整可信观察的来源歧义，另核对产出绑定当前候选；不能为让引文通过而偷偷删除其他 Work 的冲突来源。

最终结束应由程序合并持久化成果，模型只处理未解决事项和任务级说明，避免重抄全部卡片。新模式使用单独的 TaskFinishDecision：`completed/partial`、停止理由及未完成事项；它不是 ResearchFinishDraft。若已有 checkpoint cards，就不能通过旧 schema 的 `cards=[] + no_evidence_reason` 表达“没有新增卡片”。兼容路径继续使用旧协议。

真正需要跨候选语义比较时，创建有明确依赖集合的比较阶段并按维度加载证据。程序合并记录不等于已经完成跨论文比较；过大的比较必须拆分或返回预算不足。

## 6. 预算与计量

```text
W = min(配置窗口, 已确认的服务端窗口)
O = 本轮实际输出预留（来自最终序列化选项）
B = min(阶段输入上限, W - O - safety_margin)
要求：完整序列化请求的 input_tokens <= B
```

阶段输入上限控制单次输入规模，不等价于整任务货币成本上限。全局费用和尝试次数继续由 RunModelBudget 管理。未知窗口/输出预留/精确计数不能假装满足 enforce；B 非正直接失败。第一版沿用现有 vLLM 文本请求已验证的计数能力；未知模板、多模态或不支持的参数返回 measurement_unavailable。

在 `backend/env` 提取共享 request preparation/measurement 实现，供 ModelClient 和 request_sizer 使用，避免 Builder 调用私有 `_build_payload` 或自行复制参数合并规则。模型配置在本次 invocation 固定快照；计量应覆盖 tools、tool_choice、response_format、默认参数、模型模板及已支持的转换。切换模型/模板必须重新构建和计量。

构建顺序：

1. 先由 policy 生成当前菜单、工具定义和输出 schema，冻结最终 options；不要在计数后追加菜单或 system 文本。
2. 从 trace 增量持久化原始事实，获得持久化确认，再决定卸载；存储失败时不能发出假 ref。
3. 组装常驻任务契约、当前最小状态、活跃原文、未完成纠错和完整事务。按确定性优先级加入可选历史。
4. 计量完整请求。超限时先移除可选完整交互、重复正文和已 settled 内容，再缩小目录/菜单展示页。绝不通过 token 截断破坏 JSON、引文或配对。
5. 必需原文过大时返回 `requires_partition` 给流程，进入显式片段处理/候选提交；不直接丢掉原文。任务规则/schema 本身过大返回 `fixed_context_too_large`。
6. 达标后提交 ContextManifest。最终 ModelClient 仍独立对实际发送 payload 做准入；第一版不缓存放行许可。指纹变化或计量不一致使先前结果失效，不无限重试。

为保证最终请求也遵守较小的阶段预算，拟给 ModelCallOptions 增加可选、仅内部使用的 `context_constraint`，包含 expected_payload_sha256 和 max_input_tokens。build 返回的 options 带此约束；该字段不序列化给厂商、不参与 payload 指纹。ModelClient 对实际 payload 核对指纹并精确计量，同时检查模型窗口和阶段输入上限；仅检查窗口不足以保证成本策略。off 路径不附带此约束。enforce 启动时必须验证接入的客户端支持该约束且最终准入开启；不支持则拒绝配置，不能悄悄忽略。

计量尝试必须有上限和 deadline。可用字符/字节估计指导首次选取，但只能用精确计数作 enforce 判据；分块计数之和不能代替模板化完整请求计数。计量失败按模式明确报告，enforce 不静默转为全历史发送。

Reader 分段应优先在执行前用保守字数上限减少超大返回。若工具仍返回过大结果，完整原观察先存储，发送视图明确标注待处理分段及可用 ref；展示子段必须有准确的子范围/新 read_id，不得把缩短的 text 填回原范围。policy 在所有必要段处理或明确延期前保持 unsettled，不直接跳到下一候选。

在 `acomplete` 之前完成构建迭代，不发 ModelCallEvent START、不扣生成尝试次数。最终实际调用若仍被现有准入拒绝，沿用当前账本记录，不声称已经撤销费用预留。`reserve_final_turn` 也要接通；本地保留一轮不等于全局账本已保留费用，预算不足时直接保留成果返回部分完成。

## 7. 具体接入清单

| 文件 | 拟议改动 |
| --- | --- |
| `core/context_builder.py`（新） | build 接口、消息事务选择、预算装配、manifest；off 路径直接保留原行为 |
| `core/context_store.py`（新） | invocation 隔离的持久化轨迹、ref 目录、状态版本、原子写入；保存与 debug 开关无关 |
| `backend/env/model_client.py`、`context_admission.py` | 共享准备/计量能力；实际生成仍走现有最终准入；由 factory 注入 request_sizer，不强制所有测试 ModelClient 实现新方法 |
| Researcher 分支 `core/research_card_harness.py`（待对齐） | 首要接入点；保留 Work 隔离、选项授权与 BoundQuote，按完整请求预算分批分析原文、恢复有限原文构卡、有界合并与局部纠错；保存有效处理覆盖 |
| `core/tool_call_harness.py::_run` | 当前 options/menu 完成之后调用 build；trace 继续完整追加；只发送 build 结果 |
| `core/tool_call_harness.py::_finalize` | 配对补齐、最终指令和 tools=none 确定后调用 build；构建失败不能递归触发同样的超长收尾 |
| `tools/context_read.py`（新）、`researcher_registry.py`、`recovery_registry.py` | 按受控 ref 恢复，复用底层校验；权限交集、read 观察登记及预算闭环 |
| `workflows/research_reading_policy.py` | 目录/菜单分页、恢复入口、候选判断和提交阶段；旧 option_id 仍失效 |
| `tools/evidence_checkpoint.py` | 候选语义结果与版本化累积提交；保留 Builder 和下游审查阶段区分 |
| `workflows/research_task.py` | 构造独立 session；接入新候选/结束协议；从完整可信观察构建与合并成果 |
| 同文件 `_correct_rejected_cards` | 按失败码、被拒卡片及原始依赖构造有界纠错 frame；拆批处理互不依赖卡片，不能发送全部历史 reads |
| `core/format_repair.py` 的 Researcher 调用路径 | 格式修复只含待修输出、schema、必要错误；同样计量，超大时保留成果并失败，不截断待修 JSON |
| `config/schemas.py`、`config/loader.py`、`config/factory.py` | 声明与两条现有配置构建路径同步传递模式/预算；enforce 的不支持组合在启动时拒绝 |
| `core/runtime_artifacts.py`、失败分类 | 显示 ContextManifest 与结构化失败；不承担唯一持久化职责 |

纠错依赖应从 Builder 的拒绝上下文增加结构化卡片/材料引用，不能用模糊搜索挑一段“看起来相似”的文本。单卡来源未知、引用跨多个候选有歧义时保留必要的消歧集合；集合仍过大则返回 partial。格式修复和纠错均保持原有有界次数，分批总调用也必须纳入总预算。

现有 `_trusted_reads` 只识别工具名 reader，需要显式接纳经过同等验证的 context_read 原文观察，按完整地址去重。checkpoint.observe、候选审计、阅读覆盖统计亦需同步；目录页/历史卡片恢复不能伪装成新的 Reader 原文。原始 trace 不删除使旧审计保持可用，但新增观察类型仍需处理。

建议最小配置：`context.mode`、`context.max_input_tokens`、`context.safety_margin_tokens`、`context.max_measurements`、`context.max_restore_chars`。候选分段模式另设显式工作流版本，禁止把改变产卡协议隐藏在 runtime_state_projection 开关下。

## 8. 持久化与失败语义

建议目录：`<paper_workspace>/context-sessions/<scope_hash>/<invocation_id>/`，包含追加式 events、引用目录、候选提交记录和每次请求的 ContextManifest。实际路径由运行时解析，模型只见句柄。scope_hash 使用规范化可信范围，invocation_id 独立区分并发执行。

写入顺序是原始事件/成果→目录或提交确认→请求 manifest→发送模型；失败不能让已保存成果消失。完整事件日志可以渐进外置，但第一版 ToolCallHarnessResult.trace 仍返回完整事件以兼容下游，因此这一版减少模型输入，不宣称降低 Python 进程全部内存。

ContextManifest 至少保存 scope、trace revision、阶段、模型/模板配置标识、payload 指纹、精确计数来源、input/output/safety 预算、保留与卸载的事件/ref、恢复范围、分页未展示数量、策略版本和构建耗时。工具已读取但模型尚未看到的分段也要单独记录，不能将其标为模型已处理。

拟议失败原因包括：fixed_context_too_large、required_context_too_large、measurement_unavailable、measurement_limit、restore_budget_exhausted、reference_unavailable、version_changed、scope_denied、persistence_failed。接入既有 FailureCode/执行失败链时定义对应稳定码，不能只打印日志。

预算/构建失败返回部分成果和未完成原因，不自动调用超长 finalization，不自动换更贵模型，不凭摘要继续产引文。现有证据 checkpoint recover 只能恢复证据；完整会话恢复还需要 policy 阶段、候选游标、剩余预算和待处理事务的快照，第一版不声明支持进程崩溃后的自动续跑。

## 9. 一次具体运行

示例仅说明行为，不预设最佳 token 配额：32,768 窗口，输出预留 4,096，安全余量 1,024，阶段输入上限 12,000，则本轮输入上限为 12,000。

1. 阅读候选 A，原始片段持久化并进入当前工作区。模型提交候选判断；Builder 核验引用，成果持久化后返回 checkpoint 确认。
2. 转向候选 B，A 的正文退出工作区；当前页保留 A 的已存结论、验证阶段、未解决问题和 ref，其他候选记录通过目录可达。
3. 模型判断需要比较 A 与 B 的实验条件，选择本轮合法的“回读 A 实验片段”选项。运行时恢复精确版本/范围，必要时连同条件和反例所在相邻片段分段读取；正文不得用摘要替代。
4. A/B 原文与比较要求共同计量；装不下时按比较维度拆分，无法拆分则保留已有成果并报告未完成比较。
5. 结束时程序合并全部持久化卡片，再进入原 Validator/Reviewer；模型不重抄 A 的引文。任务部分完成与最终证据是否通过审查分别记录。

## 10. 验证和上线顺序

先对齐 Researcher 专属分支的构卡流程，完成共享预算装配和 NP-2 固定材料的分批构卡验收，再治理动作历史及纠错热点。shadow 可用于兼容性核查，不能替代分批流程的真实验收；自主回读和新候选协议分别评估后再接入。shadow 只记录拟议选择和计量，不能证明裁剪后的模型质量；诊断构建失败只记录，不改原消息/阶段/成果，也不把拟议 resident 状态当成实际已发送状态。运行时仍受旧准入和预算限制，不为了对照发送已知超限请求。

围绕 build 接口和真实 ReferenceStore/Reader/Builder 验证以下行为：

| 场景 | 验收结果 |
| --- | --- |
| off 与现有短任务 | messages、options、trace 和成果保持原语义；现有投影测试继续适用 |
| 重复阅读与卸载后回读 | 当前正文只驻留一份；卸载后可恢复原字面，阅读覆盖和证据数不虚增 |
| 全历史超过预算、当前依赖可容纳 | 实际请求连同 tools/schema 在上限内，完整 trace 和证据仍可追溯 |
| 单个工具结果/固定提示超大 | 显式分段或结构化失败，不截断 JSON/引文，不发送超限请求 |
| native 与 text_choices、旧/新菜单 | tool 配对合法、role 不变、旧 option_id 不复活；菜单页不改变研究进度 |
| 相同 artifact_id 跨 namespace、哈希换版、跨任务 ref | 精确命中合法地址或拒绝；不串读、不使用过期缓存 |
| 未提交原文、失败持久化、未完成纠错 | 不提前卸载，不返回虚假 durable 确认 |
| guided 候选提交和同 Work 多段成果 | 提交先于卸载；累计成果不被最后一次提交意外覆盖 |
| 收尾、格式修复和卡片纠错 | 均受输入预算约束；工具禁用仍有效；失败保留先前成果 |
| debug=false、多任务并发 | 可回读存储仍存在；任务状态和预算无串扰 |
| 提供方失败、partial 检索、全文读到 EOF | 不升级为无匹配文献、充分证据或整篇已读 |
| tokenizer/模板变化、计数失败 | enforce 明确拒绝；构建计量不增加模型生成尝试数 |

既有 tests/test_context_projection.py 的“全历史不变”断言只适用于 off/旧投影路径；新增策略测试验证完整审计不变、发送视图有界，不能为了新功能直接删掉旧兼容断言。复用 tests/test_context_admission.py 的最终 payload 检查，并补充当前菜单/格式 schema 实际参与计数的集成用例。

真实模型对照使用相同输入材料、模型配置与任务预算，记录单次输入峰值、总 input/output token、恢复次数与字数、计量耗时、调用数、总耗时/费用、有效证据率、归属错误和遗漏。局部输入减少不是总成本下降的证据；候选提交额外调用和回读成本都要计入。质量门槛达标后才调整默认模式，初期不预设压缩收益比例。
