# 后端数据链、索引传递与文献分类

本文描述当前源码中的数据通路、索引含义和实现限制。产物已落盘不代表下游按索引重新读取。

Reviewer 单卡默认执行“材料初评 → 阅读决策 → 实际读取 → 重评 → 单卡说明”，
返回材料支撑性结果，点级结论仍由后续汇总负责。阶段、预算、读取事实与证据身份归程序管理；
材料可用性和语义支持仍由模型判断。详见[单卡受控阅读与证据账本](reviewer-controlled-reading.md)。

## 1. 当前完整数据链

```text
PDF → PaperProcessor（MinerU，失败/质量不足时转文本层/OCR）
    → PaperDocument → PaperInput → paper-input/ 文件
或直接读取已有 paper.json → PaperInput
    ↓
build_paper_digest(PaperInput) → Extractor → NoveltyPoints
    ↓
Coordinator.plan → NoveltyBrief / ResearchTasks → 首轮/补检共用任务合法性门控
    ↓
Planner 按任务并行 → SearchPlans → 完整性检查、落盘 → 分发屏障
    ↓
TaskResearchRequest（本任务的 NP、Task、Plan）→ Researcher / Harness
    ↓
database_search → Provider → Work / SourceRecord / Artifact
    → 原文文件 + references/list.json
    → 工具返回候选信息与来源、制品索引
    ↓
按需获取全文：source_record_id → 已有或新取得的正文 artifact_id
    ↓
Reader：artifact_id → 命名空间、Manifest、文件 → ReferenceReadResult
    → 原文片段和读取索引进入模型上下文，并进入工具执行轨迹
    ↓
模型输出 ResearchFinishDraft（语义说明、逐字引文；不自行填写来源 ID）
    ↓
EvidenceCardBuilder：quote → 可信读取 → Work / Artifact / 字符范围
    → Evidence + EvidenceCard → TaskResearchResult
    ↓
并行结果收集 → Validator → 接受/拒绝 Card，落盘
    ↓
Reviewer：单卡并行 → NP 内屏障 → NP 汇总 → Reviews，落盘
    ↓
Gate A：Review 合法性与引用/新增读取证据核验
    ↓
数量检查、恢复决策 → 补检任务回到 Planner / Researcher，或继续汇总
    ↓
Coordinator.synthesize_draft → assemble_report 绑定 Reviews / 来源快照与执行事实 → NoveltyReport
    ↓
Gate B → report.json → Renderer 读取工作区文件 → Markdown 报告
```

### 各边界实际传什么

| 边界 | 当前传递方式 | 主要落盘产物与限制 |
| --- | --- | --- |
| PDF → 工作流 | 解析为对象；PaperInput 入口从 JSON 加载对象 | `paper-input/full.md`、`content-list.json`、`others/paper.json`、`images/` |
| PaperInput → Extractor | 内存中的 PaperDigest，包含摘要和有界正文摘录 | 不是只传论文文件索引让模型自主读取 |
| Extractor → Coordinator.plan | 内存 NoveltyPoint 列表 | `novelty-points.json`；下游仍直接使用 state 对象 |
| Coordinator → Planner | 当前 NP、Task；Planner 制定检索策略 | ResearchTasks 随 brief/state 传递 |
| Planner → Researcher | 屏障检查任务与计划完整性后，构造 TaskResearchRequest | 分发前写 `retrieval-plans.json`；执行仍传对象，不是让 Researcher 重载文件 |
| 数据库工具 → Researcher | 候选元数据、`source_record_id`、`artifact_ids`、`full_text_artifact_ids` | Work/SourceRecord/Artifact 持久化在文献 Manifest |
| Reader → 模型 | 读取结果含原文 text、范围及身份字段 | 底层按文件索引读取；返回后正文片段进入内存和模型对话，不是纯索引通道 |
| Reader → Builder | 本次工具轨迹中成功、可信的 ReferenceReadResult | 模型草稿只有 quote；Builder 在读取结果中匹配并确定来源 |
| Researcher → Validator | TaskResearchResult 的 Evidence、Cards 在 state 收集；Validator 同时核验存储 | `research-runs/<NP>/<Task>/attempt-N.json`；Validator 在评审前写 `evidence-cards.json` |
| Validator → Reviewer | 当前 NP / Task / Cards / Evidence 对象 | 不重新读取 evidence-cards.json；回读原文仍经过 Reader |
| 单卡 Reviewer → NP 汇总 | 模型默认只看单卡判断和已选证据句柄；程序保留完整账本，定向复核才展示已选原文 | 单卡记录及汇总 checkpoint；汇总保留增量证据与读取观察，包括供审计的未采用卡记录 |
| Reviewer → Gate A | 原始 Reviews、接受的 Cards、原始 Evidence；按采用选择分池 | 原始记录和两池独立落盘；Gate A 只审计候选，写正式 `novelty-reviews.json` 与审计 |
| Reviews → synthesize | 内存对象；组装代码绑定 Reviews、失败事件、恢复决策 | 并非统一按阶段产物路径重载 |
| report.json → Renderer | 按工作区路径重新读取 JSON 文件 | 已经是磁盘读取；不是整条后端都通过内存传递 |

Renderer 先通过 `report-inputs.json` 校验本次运行、文件哈希及依赖版本，再解析同一批已核验字节。
必需业务文件是 paper.json、novelty-points.json、retrieval-plans.json、evidence-cards.json、report.json；
可选文件包括 novelty-reviews.json、references/list.json、subject_references/list.json、
candidate-audit.json 和 paper-input/content-list.json。可选表示允许未产生，不表示可以忽略已存在但未登记的文件。
正式裁定和新报告的单卡展示来自 report.json 的 conclusions / sources；只有缺少 sources 的历史报告按旧合同读取同次 novelty-reviews.json。新增池与 Gate 审计文件详见第 7 节。
详见下方[Reviewer 下游与落盘目录](#7-reviewer-下游与落盘目录2026-11-16-核对)。

源码入口：[工作流](../backend/src/novelty_agent_framework/workflows/novelty.py)、
[Extractor 输入](../backend/src/novelty_agent_framework/agents/point_extractor.py)、
[Renderer 文件加载](../backend/src/novelty_agent_framework/tools/renderer.py)。

### Planner 内部的受控修复

首次模型只输出 SearchPlanDraft；任务/查新点身份、概念及策略编号、布尔表达式由编译器组装。
首轮与补检在 Coordinator → Planner 入口复用任务合法性门控。Planner 内部发现草稿错误后，
[PlannerRepairHarness](../backend/src/novelty_agent_framework/core/planner_repair.py) 按错误码及结构化字段位置
给出当前允许的修复动作、修改范围和选项 ID。模型一次响应选择修复/停止并提交完整草稿；
程序依次核验选择、字段改动范围，再运行原 schema 与编译器检查。

若修复越界，程序拒绝该响应，在总预算内最多纠正一次协议：模型只返回当前选项 ID 和字段编号对应的新值，
字段路径与替换/删除操作由程序固定，从最初失败的原稿组装，未授权字段保持不变，再执行相同复核。
越界草稿不会成为组装底本，旧选项失效；纠正后仍无效即停止。

修复协议只在本任务内有效，异步任务分别持有状态。临时服务失败最多原请求重试一次，草稿最多修复一次，
越界协议最多纠正一次，全部受原总尝试上限（默认 3）约束；最终失败直接抛出，本批 Researcher 不派发。
普通规划保持原草稿响应格式，修复阶段使用包含当前选项枚举与草稿的 JSON Schema，
越界纠正阶段改用程序发放的字段编号及对应类型；不支持该请求的服务按调用错误停止，不静默改回自由输出。
Planner 没有工具读取阶段，因此采用独立的局部 Harness；没有迁入 Researcher 的工具循环。

这实现了确定的控制流程与修改边界，不能保证模型一定修复成功，也不把既有结构/词项规则当成全面语义核验。
除脚本化回归外，2026-10-18 首批用本机 `qwen2.5-7b-instruct` 完成 22 次真实调用，
13 个场景检查符合预期：两篇论文固定查新点的正常规划、补检、5 次受控草稿修复、
越界拒绝和两任务并发派发门控（当时策略为越界即终止）。错误在真实模型响应上显式注入，修复由真实模型完成；
成功批派发 2 项，失败批派发 0 项，峰值规划并发为 2。
原始响应、注入记录与运行轨迹保存在本地实验分支 `experiment/planner-live-20261018`，
不进入 main；未运行下游检索/评审，未测自然错误率或相对成本收益，结论不能外推到完整链路。

同日新增越界协议纠正验证：最终版本实际调用本机模型 23 次，7 个场景检查符合预期。
标量、数组元素、额外字段删除、概念集合重建四种受限修复通过；再次提交非法字段编号时按预期终止。
生产规划图中，成功批和失败批各调用 4 次，分别派发 2 项和 0 项，峰值规划并发均为 2。
此前探索另调用 15 次，发现一次概念重建返回空数组，已被确定性校验拦截；补清数组提交说明后复测通过。
这次失败样本及全部 38 次调用记录保留在本地分支 `experiment/planner-scope-correction-20261018`，
不合入或推送 main。上述结果仍是显式故障注入下的固定任务验证，不能保证所有模型都能修复成功。
具体码、动作边界与审计字段见[错误码与恢复机制](error-and-supplement-codes.md)。

## 2. 索引各自代表什么

| 索引 | 指向对象 | 不能替代什么 |
| --- | --- | --- |
| paper_id + 本次 output_root/run_id | 被查新论文及本次运行工作区 | paper_id 本身不能区别两次运行 |
| novelty_point_id + task_id + attempt | 查新点下的任务和轮次 | 不同 NP 可同时存在 T-1，不能只用 task_id 寻址 |
| work_id | 一篇文献的逻辑身份 | 不指定摘要/正文文件，也不指定获取渠道 |
| source_record_id | 文献在某个来源中的记录 | 用于按需获取全文，不能直接给 Reader 读文件 |
| namespace + artifact_id | 某份摘要、正文等制品 | 不能用 source_record_id 改前缀来构造 |
| Artifact.relative_path + sha256 | Manifest 内的文件位置与校验值 | 文件存在不等于 Manifest 索引有效 |
| read_id + 字符范围 | 对具体制品内容的一次确定性读取 | 不是文献 ID；同一文件、范围和哈希重复读取可得到相同 read_id |
| evidence_id | 绑定任务、NP、Work、Artifact、引文位置的证据 | Card 需通过它继续追溯，不是只凭显示标题 |
| card_id | 某任务中针对某篇文献形成的证据卡 | 不是全仓库唯一的一文一卡；生成 ID 包含论文、NP、Task、namespace 和 Work |
| Reviewer 的 review_evidence / reader_observations | 新增读取的引文登记与实际读取记录 | 汇总不能只传新增证据、丢掉用于复核的读取记录 |

索引链：

```text
Card.evidence_ids → Evidence → (namespace, artifact_id)
                            → Work / SourceRecord
                            → Manifest.relative_path → 原文文件
                            → locator.char_start / char_end → 引文
```

目前 Researcher 的 Reader 请求主要传裸 artifact_id，由工具依次查询 research 与 subject 两个
Manifest 推断 namespace。返回结果包含 namespace，但这不等于输入已经采用完整 ArtifactHandle。
若将来两个命名空间出现相同裸 ID，当前优先查 research 的行为需要明确处理。

## 3. 索引与数据传递边界

- **工具返回与磁盘资源可能不完全一致。** 普通检索 bundle 主要反映本次结果，不保证重新列出磁盘已有的全文；按需获取分支可重用已有正文。
- **受控模式的材料索引由运行时填写。** 模型只选择当前菜单的编号，不能自行拼写 source_record_id、artifact_id 或读取偏移。旧自由工具模式仍保留。
- **摘要与正文分别判定读取进度。** 摘要的 has_more=false 只表示该摘要读完；正文续读使用上一段的 char_end。受控模式不再提供已经读完的摘要。
- **修复输入保留文献分组。** 引文纠错传递完整 reader_results，包括 Work、Artifact、范围和原文；修复卡数不得超过已经观察到的来源作品数。Builder 重新核验，来源唯一的混合草稿可以按文献拆分，歧义来源仍拒绝。
- **跨阶段主要传递对象。** Extractor、Planner、Researcher、Reviewer 与 synthesize 仍大量通过 state/内存传递，尚未统一为阶段产物索引。
- **正文阅读会累积上下文。** 避免重复 I/O 不等于完成上下文管理；原文片段和历史对话持续保留时仍可能超过模型输入加输出窗口。
- **Renderer 的文件覆盖有限。** 扩充报告内容时需要明确新增产物路径、文献命名空间和缺失处理。

## 4. 磁盘文献分类：哪些是目录，哪些是字段

目前确实有分类，但物理目录主要按“用途/语料库”和“文献身份”组织：

```text
<本次 output_root>/<paper_id>/
├── paper-input/                  被查新论文
│   ├── full.md
│   ├── content-list.json
│   ├── images/
│   └── others/paper.json
├── subject_references/          被查新论文自身引用的文献语料
│   ├── bootstrap.json
│   ├── list.json
│   └── documents/<work_id>/<artifact_id>.<ext>
├── references/                  查新检索过程中发现的文献和材料
│   ├── list.json
│   └── documents/<work_id>/<artifact_id>.<ext>
├── research-runs/<NP>/<Task>/attempt-N.json
├── novelty-points.json
├── retrieval-plans.json
├── evidence-cards.json
├── novelty-reviews.json
├── recovery-round-N.json
├── report.json
├── report/<paper_id>-report.md
└── runtime/<run_id>/             模型/工具调用、阶段输入输出、诊断
```

以下分类保存在 Manifest 字段中，不对应独立的实体目录：

| 分类维度 | 字段及例子 | 注意事项 |
| --- | --- | --- |
| 文献类型 | Work.work_type：article、conference_paper、thesis、patent、standard 等 | 不按 article/、patent/ 建目录 |
| 出版状态 | Work.publication_stage：preprint、published 等 | 与文件格式、正文获取状态不同 |
| 来源渠道 | SourceRecord.source_id / source_kind：arxiv、structured_database、web_supplement 等 | 同一 Work 可有多个来源记录；网页补充材料不是新的物理 namespace |
| 获取状态 | SourceRecord.access_status：metadata_only、full_text_acquired 等 | 不等于摘要/全文角色，也不等于语义已核验 |
| 文件用途 | Artifact.role：abstract、full_text、extracted_text、metadata、supplement | 同一 work_id 目录中可同时放摘要和正文 |
| 当前制品是否完整 | Artifact.content_extent：full、partial、unknown | `role=abstract, content_extent=full` 只表示完整摘要，绝不表示完整论文 |
| 文件格式 | Artifact.media_type 与扩展名 | txt 既可能是摘要，也可能是抽取的正文，不能仅凭扩展名决定下一步 |

本次实际 `references/list.json` 有 16 个 Work、16 个 SourceRecord、20 个 Artifact，
其中 16 个 abstract、4 个 extracted_text；subject_references 的 Manifest 为空。
例如同一文献 `wrk_fca63c45c23c04e1596fdf4c` 下同时存在摘要
`art_bb44f53337fd5d2e29968dfb.txt` 和正文 `art_f98362daf37498d480e81432.txt`。

组织规则来自 [persistence.py](../backend/src/novelty_agent_framework/persistence.py)，
分类契约来自 [references.py](../backend/src/novelty_agent_framework/schemas/references.py)。
Reader 通过 Manifest 读取 role、路径与身份；不能从目录名或 ID 前缀推断摘要/正文。

## 5. 受控读取与来源拆卡

### 受控读取

正式配置默认启用 `researcher.harness.guided_reading` 和 `text_choices`，
由 ResearchReadingPolicy 管理阶段与选项，并使用 `research/choice_only` 提示词。

```text
第一轮：Planner 原始 strict + medium + broad
    → 遍历本轮未读摘要；每篇摘要读完后选择获取正文（暂存队列）或不获取
    → 本轮摘要全部处理完：继续第二轮，或停止检索
第二轮：移除 strict，传入 medium + broad；重复摘要决策流程
第三轮：再移除 medium，只传入 broad；重复摘要决策流程
    → 剩余策略为空：Harness 自动停止检索，不调用空计划
停止检索 → 顺序阅读已选正文，逐段至末尾 → 提交最终 JSON
```

候选切换和停止检索是本地状态转换，不执行工具、不扣工具次数；仍消耗模型轮次。
每轮只复制并筛选 Planner 的原始策略，不改写策略内容、不处理底层查询回退或候选排序。
数据库缓存键包含实际执行的计划，避免不同策略子集误命中旧结果。
失败、零命中、全部候选已读也会推进轮次；缺档计划跳过重复/空子集，普通任务至多三轮。
这里的一轮指一次选定来源的检索工具调用，不代表一次物理数据库请求；底层仍可能执行多条查询和重试。
摘要去重按已读 Artifact 句柄；正文获取失败时保留工具错误并继续其他候选，不伪造正文。
补检的指定读取/获取保持材料约束；重试/换库补检仅执行一次原冻结计划，不擅自缩减补检范围。
正常路径须完成菜单阶段后提交 JSON；外层预算耗尽仍可强制收尾，不能据此宣称已读完全部正文。
工具调用只接收当前菜单的 option_id，真实 source_record_id、artifact_id 和偏移量由代码填充。
旧菜单编号、模型自行拼写的 Reader 调用会在 I/O 前拒绝。每个任务调用有独立菜单与已读记录。
执行轨迹仍保留实际 database_search / reader 调用及其观察，Builder 可以正常收集可信读取。

通用 Harness 只接收可注入的选项策略接口；摘要/全文阶段规则位于工作流的
[ResearchReadingPolicy](../backend/src/novelty_agent_framework/workflows/research_reading_policy.py)，
没有把工具本身绑定给某个 Agent。实际执行继续通过原工具注册表与补检权限检查。

当前菜单覆盖 database_search → Reader 路线；不在菜单中开放 reference_search、web_search、browser。
`enable_evidence_checkpoint=true` 暂不能与该模式同时启用，配置会明确报错。
补检的指定读取/全文获取从其绑定材料开始，仍受到 RecoveryToolRegistry 的权限限制。

检索轮次采用 3→2→1 的原始策略子集递减；底层检索器仍自行处理编译、回退和结果。
首轮已包含全部档位，后两轮不保证出现新查询或新候选。菜单不能保证选文或引文语义正确。

### 按来源拆分 Card

[EvidenceCardBuilder](../backend/src/novelty_agent_framework/tools/evidence_card_builder.py)
先沿用整卡引文交集判断；不能归属单篇论文，但每条引文都能唯一归属某篇论文时，按 namespace + Work 拆开。
一条引文同时命中多篇论文且不能消歧时，仍拒绝，不猜测来源。

拆出的 Card 分别使用自己的引文及解释；没有逐篇归属的 overlaps、differences、possible_baseline 清空，
贡献说明取本组引文的 interpretation，confidence 不超过原卡和本组引文的最低值。
relevance 暂沿用原卡，后续语义准确性仍需 Reviewer 判断。Evidence.provenance.builder_split 记录拆分来源，
warning 说明清空了哪些结论。原始模型草稿仍保存在模型调用记录中。

同一任务、同一来源作品的稳定 Card ID 规则保持；若草稿中另有同作品的 Card，仍沿用保留首张的规则。
这里的一文一卡是任务内的约束，不是跨 NP、跨任务的全局去重。

## 6. 纯选项请求契约

正式入口的默认配置（类型化工厂和 `load_config()` 兼容入口均保留这些设置）：

```json
{
  "researcher": {
    "harness": {"guided_reading": true, "text_choices": true},
    "prompt": "research/choice_only"
  }
}
```

需要原生工具循环时，显式将两个开关都设为 `false`，并将提示词改为
`research/native_tool_loop`。直接构造 `TaskResearcherConfig` 的兼容默认不变；
应用默认通过 `load_application_config()` 加载。

每轮请求都关闭原生 tools，Harness 根据当前菜单构造 JSON Schema：option_id 的 enum 只含当前编号，要求该字段并禁止额外字段。模型选择编号，运行时填入执行参数；模型负责最终语义草稿，来源绑定仍由 Builder 编译。

纯选项提示独立配置，不拼接旧工具目录和原生工具技能。菜单为空和预算收尾时恢复调用方的草稿输出契约；引文纠错使用自身契约，不残留决策枚举。模型服务必须支持请求中的 JSON Schema；客户端保留选项检查，不静默放宽不支持的请求。

阶段转换仍占模型轮次；候选切换和停止检索不占工具执行次数。普通检索按原始策略子集逐轮减少，补检继续遵守其冻结范围。受控模式不保证语义判断正确，语义错误的识别、纠正及复核仍属于纠错机制的独立职责。

错误记录与恢复建议见 [错误码与恢复动作](error-and-supplement-codes.md)，Validator / Gate A 的职责见 [完整性门控](runtime/integrity_gates.md)。

## 7. Reviewer 下游与落盘目录（2026-11-16 收敛实现）

本轮落实 Reviewer 分池、Gate A 路由状态、统一报告组装与 Renderer 快照读取。
Gate B 保持非阻断；历史实验、归档和 checkpoint 目录均不迁移、不重写。
Researcher 判断过滤仍只在实验脚本中启用，默认单卡输入保留原字段。

### 7.1 数据职责和流向

```mermaid
flowchart TD
    V[Validator 通过的 Cards / Evidence] --> C[单卡 Reviewer 原始记录]
    C --> K[checkpoint：冻结恢复输入]
    C --> S[点级 Reviewer：采用、复核、放弃]
    S --> D[弃用池：仅审计，持久化]
    S --> P[待审池：持久化并记录 Gate 状态]
    P --> A[Gate A：仅校验候选 Review 与单卡成果]
    A --> F[正式 Reviews：通过结果或明确的技术失败]
    F --> R[恢复决策 / Coordinator 叙述草稿]
    R --> J[唯一组装入口：绑定权威字段与报告来源快照]
    J --> B[Gate B：只审计，不阻断]
    B --> O[report.json + report-inputs.json 封存]
    O --> L[两种 Renderer：共同读取快照]
```

Reviewer 的“采用”不等于合法性通过，所以两池命名为 `candidates` 和 `discarded`。
候选池中的 `reviews[].report_disposition.gate_status` 明确区分 `passed` 和 `rejected`。
Gate A 失败不属于 Reviewer 主动弃用，不混进弃用池；原始非法输出保存在原始汇总及 Gate A 审计。
分池只影响报告数据，不删除 Validator 已接受的 Cards，不改变数量检查的含义。

| 数据 | 唯一写入责任 | 工作区位置 | 读取者 |
| --- | --- | --- | --- |
| 原始/Validator 通过的 Cards | Validator 所在工作流阶段 | `evidence-cards.json` | Reviewer、数量检查、报告组装；Renderer 仅作过程审计 |
| 原始单卡结果（含 pending/failed） | Reviewer 执行阶段 | `reviewer/card-reviews.json` | 点级汇总、分池与 Gate A；审计工具 |
| 原始点级 Review（保留所有读取账本） | Reviewer 汇总阶段 | `reviewer/point-reviews.json` | 分池与 Gate A；审计工具 |
| 候选卡、单卡结果及 Gate 状态 | Gate A 阶段的分池模块 | `reviewer/candidates.json` | 审计/溯源；正式报告仅使用其中 Gate 通过部分 |
| 主动弃用卡及原单卡记录 | 同一分池模块 | `reviewer/discarded.json` | 审计，不作为 Coordinator 或 Renderer 的结论来源 |
| 未完成/未被选中的单卡 | 同一分池模块 | `discarded.json` 中独立的 `unselected_card_reviews` | 审计；不混称主动弃用 |
| Gate A 拒绝原因及原非法 Review | Gate A | `integrity/gate-a.json` | 调试、恢复诊断、完整报告的审计摘要 |
| 正式点级 Review | Gate A | `novelty-reviews.json` | 恢复策略、Coordinator、报告组装、Gate B |
| 报告叙述草稿 | Coordinator | 模型响应/runtime（启用时） | `assemble_report`；模型不填权威字段和来源快照 |
| 正式结论与采用数据快照 | `assemble_report`，工作流补充执行事实 | `report.json` | Gate B、两种 Renderer、外部报告消费者 |
| Gate B 审计及所检报告的内容摘要 | Gate B | `integrity/gate-b.json` | 完整报告审计摘要、调试；失败不阻断 |
| 单次汇总冻结输入和恢复尝试 | Reviewer checkpoint | `reviewer-checkpoints/...` | 显式恢复；Renderer 不读取 |
| 版本索引 | persistence/report_inputs | `report-inputs.json` | Renderer 入口：run_id、哈希、依赖和封存检查 |

`report_disposition` 为程序生成字段：`selection_status=unavailable/pending/complete` 描述选择阶段，
`candidate_card_ids/discarded_card_ids` 描述分池，`gate_status=pending/passed/rejected` 描述合法性。
其中 unavailable 表示未提供选择状态（可能是旧接口，也可能是汇总前失败），不推断记录年代。
它不同于单卡调用 `completed`、材料 `support_status`、点级 `reviewed/insufficient_evidence`。
任何新生成的 Gate A 拒绝结果都明确标记 `rejected`；缺少旧 Harness 状态不会重新开放卡片。

Gate A 校验前，从正式候选 Review 中排除弃用卡的增量证据和专属读取凭据，保留原始记录不变。
同一 read 被采用卡和弃用卡共享时，仍需校验。引用了弃用卡的比较或相关性事实不做静默修复，
而是由 Gate A 拒绝。汇总失败的候选单卡结果也要经过引用和读取溯源校验才能作为局部成果展示。
全部弃用可以产生合法的“证据不足”，不伪造科学裁定，也不会因审计池中已损坏的材料阻断候选校验。

### 7.2 目录结构

所有相对路径均位于 `<output_root>/<paper_id>/`：

```text
<paper_id>/
├── paper-input/                         # 原有论文输入和解析材料
├── novelty-points.json / retrieval-plans.json / candidate-audit.json
├── references/list.json + documents/    # 检索文献；原有目录
├── subject_references/                 # 原论文参考文献；独立命名空间
├── research-runs/<point>/<task>/        # 原有任务审计
├── evidence-cards.json
├── reviewer/
│   ├── card-reviews.json                # 单卡执行中覆盖更新，结束时保存完整视图
│   ├── point-reviews.json               # 汇总原始输出，Gate A 不覆盖
│   ├── candidates.json                 # 候选卡、原单卡结果、逐点 Gate 状态
│   └── discarded.json                  # 弃用池 + 单列的未选中结果
├── integrity/
│   ├── gate-a.json
│   └── gate-b.json                      # 无需开启 runtime 调试也存在
├── novelty-reviews.json                 # 只由 Gate A 写正式结果
├── reviewer-checkpoints/...            # 保留现有冻结/恢复结构
├── recovery/<run_id>/                   # 原有恢复策略审计
├── report.json                         # conclusions + sources + 执行/限制信息
├── report-inputs.json                  # 新运行 v2；继续只读支持 v1
├── report/<paper_id>-report.md + <paper_id>-concise.md
└── runtime/<run_id>/                    # 启用调试时的阶段、模型、工具调用记录
```

标准工厂对齐工作流和运行日志的 output_root；自定义构造要检查各自配置。
已有运行归档仍位于 `<archive_root>/<paper_id>_<日期>/<run_id>/`，业务副本在其
`workspace/<paper_id>/`，复制时排除 runtime。默认 archive_root 为 `docs/experiments/runtime`。
实验说明位于 `docs/experiments/20261115_reviewer_*/`；它们不是正式流程自动寻找的输入。
本轮只新增业务文件，未移动或改写任何历史目录。

各阶段文件是该运行的当前视图，恢复轮次可覆盖更新，不是追加日志。尝试历史由 checkpoint、
research-runs、recovery 和可选 runtime 保存。文件写入会使索引回到 collecting；全部报告材料
写入后才封存为 ready。v2 把分池与 Gate 审计纳入依赖链，旧 v1 保留原依赖合同。

### 7.3 保留和移除的重复 / 兼容

保留的复制有明确消费边界：

- checkpoint 的单卡副本是恢复输入；原始单卡/汇总文件是执行事实，不能被过滤后的正式结果覆盖。
- 两个池是原始结果的路由视图，候选池保留被 Gate 拒绝的数据供审计；弃用池不接受合法性背书。
- `novelty-reviews.json` 是 Gate A 后的正式输入；其 `integrity` 摘要保留给旧消费者，
  完整审计的新入口是 `integrity/gate-a.json`，两者由同一次结果写入。
- `report.sources` 冻结可展示 Cards、已完成的候选单卡结果以及 Card → Work 绑定。
  `report.conclusions` 的权威字段来自正式 Review。`partial_card_reviews` 暂保留给外部旧消费者，
  新 Renderer 只读 sources，不再叠加该字段。
- 旧点级形状的单卡与新版 support 形状仍由同一解析适配器读取。旧 Coordinator 的
  `synthesize → NoveltyReport` 接口保留，工作流在统一组装入口适配；标准 Coordinator 改走
  `synthesize_draft`，仅做草稿合同校验，不重复组装报告。
- 缺少 sources 的历史报告仍按旧合同读取同次登记的 Review；v1 索引继续只读支持。
  不搜索其他运行、归档、checkpoint 或“最近成功结果”。

移除的新流程行为：单卡/汇总阶段覆盖 `novelty-reviews.json`；Coordinator 组装后工作流再绑定一次；
Renderer 为新报告从 `novelty-reviews.card_reviews` 和 `report.partial_card_reviews` 合并判断；
Gate A 拒绝后因缺状态按旧协议放行。两种模板共用快照读取入口，完整报告仍可展示原始过程统计
和审计附件链接，不能把这些统计或审计内容当作正式采用证据。

### 7.4 “旧记录”的准确含义

1. **旧协议字段**：例如点级形状单卡、缺少 sources 或 summary_harness_state 的报告。
   这只是结构兼容，不代表跨运行取数据。
2. **同次运行的早期阶段**：原始汇总/checkpoint 早于 Gate A；保留它们不能重新授予报告采用权。
3. **另一运行遗留文件**：run_id、文件哈希、依赖版本或登记状态不一致时，正式 Renderer 拒绝。
   目录里有文件并不意味着允许读取。
4. **历史实验/归档**：仅显式选路径或恢复调用才使用；本次不迁移、不修补旧指纹。

没有 report-inputs.json 的目录仍不能直接经过正式渲染入口；本轮未放松这条原有版本规则。
历史报告兼容只适用于版本门控已通过的数据。之前构造的“旧结论带回弃卡”场景绕过了磁盘门控，
不能当作生产发生跨运行混读的证据；新流程通过明确 Gate 状态与冻结来源消除这类二次拼装。

实现入口：[分池](../backend/src/novelty_agent_framework/core/review_pools.py)、
[报告组装](../backend/src/novelty_agent_framework/core/report_binding.py)、
[读取适配](../backend/src/novelty_agent_framework/core/report_projection.py)、
[工作流](../backend/src/novelty_agent_framework/workflows/novelty.py)、
[落盘](../backend/src/novelty_agent_framework/persistence.py)、
[版本索引](../backend/src/novelty_agent_framework/report_inputs.py)。

### 7.5 本轮离线回归

2026-11-16：两组用例去重后 **581 passed，3 skipped**，没有外部模型或检索调用。

- 主回归覆盖 Reviewer、分池、Gate、组装、Renderer、落盘和旧协议：544 passed；
  3 个历史 benchmark 因原文归档未随仓库分发而跳过。
- 工作流、运行归档、本地报告资源接口：41 passed，其中 4 项与主回归重复。
  沙箱内的 TestClient 启动 / asyncio 退出曾挂起；相同边界用例在沙箱外离线执行全部通过。
- 新增 [分池回归](../tests/test_review_pools.py) 19 项：弃用材料损坏隔离、候选损坏拒绝、
  非法选择、同 Work 多卡、局部成果校验、原生 support 与旧形状、空 EOF 读取、
  报告快照防回流、Gate B 非阻断、v1 索引只读、v2 依赖失效及标准流程只组装一次。
- 既有伪造 origin_card 回归继续拒绝：未知归属不会被当作弃用证据静默过滤。
- `git diff --check` 通过；未改写历史实验目录，未迁移 checkpoint 或归档。

测试命令（使用项目 Novelty Python 环境，禁用字节码和 pytest cache）：

```bash
PYTHONDONTWRITEBYTECODE=1 python -m pytest -p no:cacheprovider \
  tests/test_review_pools.py tests/test_report*.py tests/test_renderer*.py \
  tests/test_integrity_gates.py tests/test_workflow_reviewer.py tests/test_reviewer*.py \
  tests/test_novelty_point_reviewer.py tests/test_evidence_reviewer.py tests/test_persistence.py \
  tests/test_reference_persistence.py tests/test_coordinator_json_robustness.py \
  tests/test_validator_review_boundary.py \
  -k 'not register_is_idempotent_and_serves_verified_bytes_without_workflow'

PYTHONDONTWRITEBYTECODE=1 python -m pytest -p no:cacheprovider \
  tests/test_workflow.py tests/test_runtime_artifacts.py tests/test_report_resources.py
```

## 8. 报告来源职责与补检上下文分离（2026-11-16）

完整和简洁报告都保留实际使用过的来源，并按用途分别列示：

| 数据 | 负责写入 | 落盘 | 读取与展示 |
| --- | --- | --- | --- |
| 文献检索执行来源 | Researcher 执行记录、工作流持久化 | `retrieval-plans.json` 的 executed_queries | Renderer 的“文献检索来源”；失败、无结果的实际查询仍列示 |
| 元数据核验来源 | Validator，工作流保存跨轮历史 | `evidence-cards.json` 的 validator_sources_history / validator_sources | 两份报告的“元数据核验来源”；保留已查询但未命中、报错的来源，不把核验等同检索覆盖 |
| 用户可读任务说明 | Coordinator | `retrieval-plans.json` 中 ResearchTask.description | SearchPlanner、Researcher、报告任务说明 |
| 补检决策、缺口与历史 | 工作流 plan_supplement | 同一任务的 supplement_context；`recovery/<run_id>/round-*-coordinator.json` 亦保留任务快照 | SearchPlanner、Researcher 从完整任务 JSON 接收；Renderer 不把它拼入任务说明 |

新任务不再把 JSON 拼入 description。无需新增目录或更改封存协议：任务仍随原有文件落盘，report-inputs 的文件哈希和依赖校验继续覆盖字段内容。

旧版兼容限定在读取边界：ResearchTask 读取 `description` 中原有的换行“补检系统上下文：”后缀，拆到 supplement_context；非对象或损坏 JSON 以 legacy_raw_context 原样保留。若新旧字段并存且事实冲突，显式拒绝，不静默覆盖。Renderer 读取已封存的旧 JSON 时只投影任务说明，不重写源文件。恢复历史使用纯 description，避免内部历史再次嵌套增长。

历史检索记录缺少执行明细时，保留原有 Evidence 来源回退；历史核验记录保留 validator_sources 回退。没有核验来源记录时明确显示未记录，不能根据配置推断已调用服务。unsupported 或在物理请求预算前被拒的服务不作为已使用来源新增。

离线回归 777 passed、3 skipped；冻结真实运行的两份报告离线重渲染通过 8 项核对，原输入和原报告均未改写。记录见 [本轮验收](experiments/20261116_report_source_context_fix/REPORT.md)。Reader 内容未截断，读取与上下文策略未改变；后续建议见 [Reader 上下文方案](reader-context-management-proposal.md)。
