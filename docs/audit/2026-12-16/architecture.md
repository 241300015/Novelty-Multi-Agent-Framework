# Nova 的执行与数据边界

审计于 2026-12-16，基线 `eb8a6006eb34cd96b1dfb92bf1a7548a33516571`。下文未加前缀的 Python 路径相对 [backend/src/novelty_agent_framework](../../../backend/src/novelty_agent_framework/)。图与调用关系来自该提交，末节另列离线实测。只跟踪主要生产路径和直接影响边界的兼容分支。

**结论**　LangGraph 管阶段依赖和任务汇合。每个阶段的业务代码决定如何调用角色、消费返回值、处理局部失败和写文件。多角色已共用工具循环。两处实测问题出现在相邻组件的交接处，一处缺少对返回者身份的核对，另一处漏掉了用户拒绝切换时的结束记录。两者都能先在现有边界处理，无需引入新的调度器。

## 一、哪一层决定下一步

```mermaid
flowchart TD
    Web["Web 作业与可选 PDF 处理"] --> Start["PaperInput 和已装配的 NoveltyWorkflow"]
    Script["正式 PaperInput 脚本"] --> Start
    Start --> E["提取查新点并绑定原文"]
    E --> P["首轮按点和语言确定性分工"]
    P --> D{"派发任务"}
    D -->|"每任务一次 Send"| B["plan_and_research 图节点"]
    B --> F["内部阶段一 · FB4 生成和绑定计划"]
    F -->|"计划匹配"| R["内部阶段二 · 调研、阅读、成卡"]
    F -->|"受限的坏草稿或报告预留停止"| X["记录未执行的任务"]
    D -->|"空列表路由"| J["本轮归并和验证"]
    R --> J
    X --> J
    J -->|"存在坏草稿且累计无计划"| Stop["终止工作流"]
    J -->|"继续"| V["分卡及分点评审"]
    V --> A["Gate A 核对评审引用"]
    A --> C{"证据充分性与恢复决策"}
    C -->|"获准补检"| S["Coordinator 规划补充任务"]
    S -->|"有新任务"| D
    S -->|"无新任务"| Y["叙述草稿与确定性报告组装"]
    C -->|"收尾"| Y
    Y --> G["Gate B 记录审计"]
    G --> Disk["写报告、封存输入"]
    Disk --> Out["验证封存文件、渲染两种 Markdown"]
```

源码锚点为 [workflows/novelty.py:248–333](../../../backend/src/novelty_agent_framework/workflows/novelty.py#L248)、492–536、656–670、1157–1162、1396–1443。图中展开了一个派发分支。图实际只注册一个 `plan_and_research` 节点，内部两个阶段各自调用 `_record_stage`。分支间可以交错，首次统一汇合发生在 `validate_evidence`。因此进度回调、Trace 阶段和图节点无法一一对应，图级检查点也不会自动保存这两个内部阶段之间的进度。空列表是防御性路由，不能据此认定首轮允许无任务。

### 入口与构造

|入口|调用证据与作用域|
|---|---|
|Web|main.py:26–50 选择真实或演示服务。routers/runs.py:48、88 交给后台任务。services/workflow_service.py:368–414 在服务启动时创建处理器及其模型注册表，414–447 为每个作业深拷贝配置、固定输出根、比较代码指纹后再建工作流。services/jobs.py:88–128 的 Web task_id 指向作业，不能当作图内 ResearchTask 的 task_id。|
|Web 的 PDF 路径|services/workflow_service.py:180–252 先装可选费用回调与切换审批，再构造工作流并在工作线程执行处理器，转换成 PaperInput，254–303 才调用 arun。处理器可在 processing/title.py:62、textify.py:98 调模型。运行记录器进入 arun 后才安装，因此可能出现已产生 Web 预算事件、图内尚无相应调用记录的区间。该项为源码推断，未触发线上 OCR。|
|正式脚本|scripts/run_full_workflow_live.py:123–166 合并显式参数、冻结配置、预检、保存启动快照、构造工作流、处理目标论文参考库，最后 run。参考库准备先于图内运行记录器。脚本 run.json 在 170–198 单独处理终态。cli.py:26 的 default() 使用 Demo 角色，见 novelty.py:181–206，不应拿它测正式模型质量。|
|装配|config/loader.py:33–115 依次应用分文件配置、profile、环境与显式参数，校验后记录字段来源和文件哈希。config/factory.py:561–590 要求标准流程启用 Reviewer。config/experiment.py:365–395 在已有快照时检查有效值、输入和源文件，重复调用具有校验职责。factory.py:593–814 构造提示库、角色、工具、共享 ReferenceStore、预算和流程配置。旧 Mapping 入口从 281 起另行解析。|

**构造依赖与隐式依赖**　workflows/state.py:116–124 的服务表声明六个角色接口。novelty.py:230–246 还从 Researcher 的 evidence_builder 或自身属性寻找 reference_store，找不到就按根目录重建。1494–1524 用 Researcher 的 model_client.profile 和 tools.names 填充运行元数据。由此推断，替换服务时即便保留 ainvoke 签名，也要验证材料库是否仍一致。运行级模型名、工具名也不能代表每个角色实际发过的请求，需逐条核对调用记录。

## 二、一次研究动作经过哪些边界

```mermaid
sequenceDiagram
    participant W as Workflow 分支
    participant A as Planner 与 Researcher
    participant H as Harness 和动作策略
    participant M as 模型客户端
    participant T as 工具注册表
    participant R as 检索源或 Reader
    participant S as 材料库与证据构建器
    W->>A: 点、任务及作用域
    A->>M: 路线草稿请求
    M-->>A: 结构化输出
    A-->>W: 确定性绑定后的计划
    W->>W: 比较计划和请求的复合键
    W->>A: 构造 TaskResearchRequest
    A->>H: 角色提示、权限范围、选项
    loop 探索轮次
        alt 满足唯一自动首读条件
            H->>H: 选择合法动作，记探索轮次
        else 需要模型决定
            H->>M: 稳定消息前缀和动态菜单
            M-->>H: 当前选项或结束决定
        end
        opt 新执行的工具动作
            H->>T: 解析后参数及可信 scope
            T-->>H: 类型化参数
            H->>H: 检查复用、成本及工具配额
            H->>T: 执行已授权调用
            T->>R: 排除目标、限定来源或可读范围
            R->>S: 存候选或取材料
            R-->>T: 结果和来源
            T-->>H: 观察记录与模型可见投影
        end
    end
    H-->>A: 完成原因、工具轨迹
    A->>M: 按 Work 选择可信引文片段
    A->>S: 本地核对真实读取并构造证据
    A-->>W: TaskResearchResult
    W->>W: 记录任务结果，再汇合
```

图示引导式 Researcher 的常见路径。复用、部分结果、无可选引文时可以跳过相应步骤。不同角色共享一次请求的入口，但决策和停止条件并不相同。

1. **提取与规划**　novelty.py:363–396 固定论文快照。agents/point_extractor.py:95–98 交给 core/extractor_harness.py:250–283、704。agents/coordinator.py:97–124 的首轮分工不调用模型。novelty.py:451–485 核对点和任务并为综合预留调用。agents/independent_search_planner.py:44–115 的 FB4 正常一次请求生成直接先例、相似机制、相似效果三条路线，随后校验并 bind(task)。不应把兼容构造参数 max_attempts 当作默认 FB4 重试次数。
2. **循环与权限**　workflows/research_task.py:115–185 装配角色客户端、策略与工具，恢复或检查点可增加包装。config/schemas.py:70–85 明确引导阅读与旧证据检查点互斥。core/tool_call_harness.py:413–479、571–616、697–883 分别处理动作菜单、自动首读、参数、复用、额度、执行及观察。tools/researcher_registry.py:102–171 在具备上下文时校验目标排除并调用工具。仅注册 reference_search 无法证明它出现在 workflows/research_reading_policy.py:165–209 的引导菜单里。
3. **检索与配置**　config/factory.py:649–659、702–710 传入检索参数，tools/database_search/factory.py:119–149 按启用状态构造来源，正式入口排除测试来源。tool.py:58–77、91–120 绑定共享存储及来源。structured_retrieval.py:196–203、504–533 只保留 search_planner 构造兼容，实际调用来源 query_adapter.compile。FB4 分别把每查询条数、请求数、候选数截到 8、6、8。即使项目配置更大，仍应以该次调用的生效值解释实验。物理 HTTP 额度另由运行管理器控制。
4. **证据和阅读**　tools/reader.py:147–163、229–233、355–361 分别有裸材料定位和 Reviewer 授权目录路径。workflows/research_task.py:207–235、327–375、511–575 提取可信读取及检索包。core/research_card_harness.py:269–310 为当前 Work 开嵌套 research_card 阶段，采用无工具的结构化选段请求。tools/evidence_card_builder.py:60、210、231 从真实读取绑定来源和引文。research_task.py:182–200 还可在循环结束后补取全文。搜索命中、读到文本、文本入模、构建卡、审核通过与最终采用各有独立证据。
5. **复核与恢复**　agents/evidence_validator.py:50–101、186 验证来源，core/integrity_gates.py:136 检查卡的完整性。novelty.py:758–956 使用信号量、卡和点两层 gather、逐卡检查点及指纹复用。复用还要过卡级完整性检查。agents/reviewer_card.py:132–171 用受控策略调用共享循环。agents/evidence_reviewer.py:434–457 的点级检查点写入失败可继续原汇总并标注故障。459–516 在没有可用卡时跳过模型，有卡时需为选择与终稿保留至少两次调用。Reader 局部进度与领域判断没有被存为一条共享会话。
6. **补检与交付**　novelty.py:1120–1155 完成 Gate A 的候选与弃用池及正式评审，1069–1118 把有效数量、评审、当轮任务键和技术失败交给 core/recovery_policy.py:15–117。后者按需决定换查询或补缺口，并区分技术阻塞与成功零命中。函数签名中的 provider_order、history 是兼容参数。真正的补检历史由 novelty.py:1213–1256 重新构造并传给 agents/coordinator.py:126–166。报告草稿经 novelty.py:1324–1394 组装并绑定执行覆盖，1396–1419 的 Gate B 记录审计，判定自身不拦截输出。report_inputs.py:125–181 和 tools/renderer.py:108、163 校验封存文件的运行、哈希与依赖版本才可渲染，不调用模型。

## 三、状态、上下文与预算分别归谁

|归属|身份与生命周期|如何更新及影响下游|
|---|---|---|
|Web 服务|外层作业 ID，InMemoryRunStore 持有可轮询状态，运行目录另存账本和结果|services/workflow_service.py:44–59、259–290 把多个内部阶段合并到少数公开阶段。services/jobs.py:110–129 只对轮次取最大值。公开阶段可能随交错回调变化，不能作为任务完成凭证。|
|图和分支|运行内任务以 (point_id, task_id) 绑定，尝试次数另记。novelty.py:1445–1493 每次生成新 run_id，实例锁拒绝同对象并发 arun，构造函数 231 行关于并发的注释与实际行为有出入|workflows/state.py:39–84 按 add 累加计划、任务结果、原始证据和问题，其他字段由节点显式更新。Send 只带当前任务的部分状态，492–536 未复制 rounds，因此内部进度回调的轮次可为空。图 compile() 未传检查点。|
|Harness 状态及视图|novelty.py:1525–1529 选择是否建立运行级状态表。core/harness_state.py:223–268、292–342 按任务、尝试、调用标识收集事实与交接回执|同一作用域的重复事件去重，冲突拒绝。core/harness_status.py:69–87、253、314–357 以 ContextVar 选中调用，把状态加入 Planner 和 Researcher 的请求。交接时实际数据仍经函数参数传递，回执不会调度新 Agent。|
|客户端和模型上下文|backend/env/model_client.py:824–846 按别名缓存客户端。角色提示及结构化选项先构建，Harness:444–451 记录文本菜单的稳定前缀长度后追加动态尾部|backend/env/luna_chat.py:62–116 处理特定 wire 要求。model_client.py:395–463 固定请求，先发 START 再做上下文准入、取消检查和响应计量对照，529 附近执行模型 HTTP。一次 START 不能直接解释为已联网或已计费。|
|费用与次数|services/workflow_service.py:212–218 的金额账本按外层作业可选安装。core/runtime_artifacts.py:460–490、567–630 的物理请求、普通模型、汇总与报告预留各有口径|backend/env/model_client.py:169–188 的 START 经过守卫、独立预算回调、观察器。agents/evidence_reviewer.py:61–83 另按调用时限裁剪超时。图并发、单卡等待时间、工具调用数和 HTTP 尝试次数不能互换。|
|Trace 和长期材料|core/runtime_artifacts.py:835–949、1103–1153 维护运行与阶段事件。runtime_trace.py:21–78 负责增量消息和读回|Compact 写 run.end 后返回，传统模式另拷贝工作区。阶段记录可以嵌套。persistence.py:839–914 的任务结果及候选审计按工作区落盘，独立于事件流。运行 Trace 不构成跨进程恢复协议。|

**异常传播**　novelty.py:558–585 只将任务身份匹配且属于 FB4 草稿校验的 JSON/schema 错误局部化，另处理报告预留。传输等异常可上抛。research_task.py:215 起可从 Harness 失败轨迹保留部分成果，novelty.py:618–640 为未识别研究异常创建失败结果。788–850 将普通评审错误分别记为点问题或卡失败。协程取消时，backend/env/model_client.py:674–704 复制的线程上下文仍可能收到迟到结果。记录迟到用量与采纳业务结果应分别核验。

## 四、离线验证及上轮遗漏

复现方式为在 Novelty 环境从仓库根运行 `PYTHONPATH=backend/src:. python -B docs/audit/2026-12-16/architecture_probe.py`。脚本仅使用临时目录，输出机器可读的 JSON 行。合成材料、演示角色，关闭外部元数据查询，保留本地来源核验。未请求任何真实模型或审批。结果限于下列注入路径。

### 1. Web 与运行清单可能给同一作业两种终态

[探针](architecture_probe.py) 的 scenario 使用真实 NoveltyWorkflowService、图、切换会话和客户端，将聊天传输替换为内存函数，在提取阶段请求一次。三种情况分别以 Compact 和传统模式运行。每次仅进入一次主模型传输替身，未进入备选模型。普通失败组没有备选配置，拒绝组向 Web 服务提交否决。

|处理|Web 结果|提取阶段|运行清单|结束时间与 summary.json|Compact 的 run.end 数|
|---|---|---|---|---|---:|
|成功|succeeded|SUCCESS|SUCCESS|均有|1|
|普通传输失败|failed / workflow_failed|FAILED|FAILED|均有|1|
|拒绝切换|failed / model_switch_aborted|FAILED|**RUNNING**|均缺失|0|

成功组的一点两任务共产生 15 个完成阶段，两次规划和两次研究分别可见，未出现同名 plan_and_research 阶段。两种格式下拒绝切换都留下未结束的运行清单。

**原因**　backend/env/model_switch.py:17、70–90 的 ModelSwitchAborted 继承 BaseException，用于穿透通常会吞掉模型错误的业务处理。novelty.py:342–355 会记录阶段失败并重抛。1591–1609 只在 KeyboardInterrupt、CancelledError 或 Exception 时显式异常收尾，finally 解除激活但未更新清单。services/workflow_service.py:167–190 在外层另行标记作业失败。正式脚本 scripts/run_full_workflow_live.py:170–189 也有自己的外层失败记录，未在本实验运行该脚本。

**历史与建议**　eab288105 引入运行记录，bb3aa8aa5 后加切换审批。tests/test_model_switch.py:101–159 用合成 Workflow 覆盖了审批接口，未进入实际图的运行收尾。建议在图的运行边界专门处理拒绝异常，写一次终态并继续上抛。保留阻止付费后备调用的行为，避免改成业务层可吞掉的异常。验收检查两种记录模式下的作业错误码、清单结束时间和摘要，并确认无备选传输。

### 2. 计划绑定通过不代表研究结果绑定通过

同脚本的 binding 使用单点、两项任务、单并发、一次规划轮次。Researcher 替身固定返回空证据的 partial，warnings 标记实际收到的任务。每次只改变一处返回键，让 T-2 自报为 T-1。

|处理|图行为|candidate-audit 中的任务|单任务文件|
|---|---|---|---|
|身份正确|完成渲染|T-1、T-2|两份，原任务各自匹配|
|错误 SearchPlan|WorkflowExecutionError，未渲染|未进入合并审计|保留先完成的 T-1|
|错误 TaskResearchResult|完成渲染|T-1、T-1|仅 T-1 一份，其 warnings 已来自 T-2|

**原因**　novelty.py:529–533 明确比较计划归属。614–648 仅对研究结果执行模型校验，记录运行状态用请求任务，落盘却把请求的 attempt 交给 persistence.py:849–855，并由返回结果提供点和任务键。schemas/research.py:161–173 校验的是证据与结果内部的一致性。没有证据时仍可合法构造一个与调用者不同的结果。合并审计又使用返回键（persistence.py:873–887）。

**边界与建议**　这是替换研究服务时可触发的契约缺口，未观察到当前默认 Researcher 发生实际错绑。fcc78a92f 引入任务级研究与写盘，48723c1cf 调整分支，3543c4a1d 验证交错归并。建议在记录任务结果和首次写盘之前核对返回的复合键。异常应绑定原任务并显式失败，不可静默替换返回 ID。新增反例要检查同点异任务、异点同名任务、兄弟结果未被覆盖，以及错绑记录未进入后续证据池。

[返回决策摘要](README.md) · [验证与复现](verification.md)
