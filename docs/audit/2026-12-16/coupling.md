# 参数、状态和业务决策的耦合证据

[结论与建议](README.md) · 基线 `eb8a6006eb34cd96b1dfb92bf1a7548a33516571`。短路径相对 [backend/src/novelty_agent_framework](../../../backend/src/novelty_agent_framework/)。下文把运行探针得到的结果标为实测，把代码可以解释但没有实际测量后果的部分标为推断。实验只在临时工作区运行。

## 1. 为什么修改配置后看不见效果

### 1.1 把每次候选上限调到 32，FB4 仍只留下 8 条

**实测**　[config_probe.py](config_probe.py) 从正式类型化配置构造工作流，保留真实 FB4 规划、绑定、arXiv 查询编译、候选抽取与来源映射。模型由脚本提供合法三路草稿，每路三组概念。用内存检索源替代外部服务，每次按接到的上限返回全新的记录。将每查询上限设成 16，每来源请求上限设成 9，单独观察候选配置 K。以下数字按一次发现调用计。

|配置 K|Workflow 持有 K|检索工具持有 K|实际查询数 × 每次返回|最终 source_records 数|
|---:|---:|---:|---:|---:|
|4|4|4|6 × 8|4|
|8|8|8|6 × 8|8|
|16|16|16|6 × 8|8|
|32|32|32|6 × 8|8|

**决定结果的位置**　`config/schemas.py:93–104` 把历史名称 `candidate_limit_per_task` 定义成每次发现可重新获得的额度。`config/factory.py:649–659,793` 复制到检索工具和 workflow。`workflows/state.py:95,111` 检查正数，`workflows/novelty.py:1508` 给出配置记录。实际执行从 `tools/database_search/factory.py:110–113` 进入 `structured_retrieval.py:202–204,302–316,530–533,556,659`，当计划带 FB4 标记时，对三项配置分别取与 8、6、8 的较小值。每个逻辑查询还可能触发不同数量的物理请求。这里没有发送 HTTP。

这是一项**策略上限**。`b74ad400d` 引入正式 FB4，`tests/test_fb4_search_policy.py:80–180` 固定加深条件、限额和跨路线去重。若仅改 profile，前三层均能正确看到新值，末端的策略仍生效。对无 FB4 标记的兼容计划不能套用这张表。

[Golden 三篇固定候选回放](../../../examples/golden/budget.md) 在 8 到 16 档确实多找回了两条预选对照，但它先获取更深的候选再截取。**不能将这项结果直接写成“生产配置从 8 调到 16 的收益”。** 要验证实际收益，先核对每次选择事件的有效上限、各路线可见候选、选中 Work 和进入 Reader 的数量。若要更改正式策略，分别控制每式深度、路线加深条件和最终 K，保留旧计划重放语义。变更范围包括计划策略、检索执行、快照说明和回归用例。若只为解释实验，补充生效值和限制来源即可。

### 1.2 同一份已解析配置再次经过兼容入口

**实测**　同一脚本中，四组常规配置投影为 `legacy_shape` 后，核对的角色别名、策略、Planner 次数配置、失败请求数、检索限额和两处阅读窗口都相同。再分别改变单个条件。

|操作|生效结果|影响及范围|
|---|---|---|
|在隔离环境中设 `NOVELTY_RESEARCH_MODEL=r1-qwen3-8b`，同时显式指定 `local-qwen2.5-7b`|类型化路径保留显式别名。对已解析配置做兼容投影再构造时变成 r1-qwen3-8b|重放配置时可能换模型。核对的是客户端 profile，未向任何模型发请求|
|只将旧 `task_researcher.max_chars_per_read` 改为 12000|菜单配置 12000，Reader 实例 16000|同一语义可被分别覆盖|
|只将旧 `researcher_runtime.tools.reader.max_chars_per_read` 改为 12000|菜单配置 16000，Reader 实例 12000|先检查实际窗口来源，再判断 Reader 是否出错|
|从标准旧映射删除 `search_planner_runtime.strategy_mode`|回退到 independent_routes。类型化默认值为 fb4|旧自定义提示另有 legacy_tiers 分支，不能一律填 fb4|
|Planner 的 max_attempts 分别给 1、3、5、5，输入同一无效草稿|每次实际调用均为 1，返回 draft_validation 类错误|默认单次策略履行既定设计。第三方模型的传输重试不在此计数中|

**因果链**　`config/loader.py:33–105,129–144,163–268` 先解析环境、再应用显式覆盖并支持旧形状投影。`config/factory.py:281–317,932–939` 对 Mapping 再次应用进程环境。此路径在 363–367、450、476 分别读取 Reader 预算和工具配置，正式路径 738、762 同源。Planner 默认值见 `config/schemas.py:184–206` 与 `factory.py:183–211`，正式装配在 633–659。旧 `agents/search_planner.py:124–148` 有重试逻辑，`agents/independent_search_planner.py:44–115` 采用单次草稿。保留参数不代表每个策略都会消费。

**处理建议**　先区分原始配置和已冻结配置。后者不应再次受实时环境覆盖。若必须兼容早期直接传入字典的用法，应固定旧优先级、列出冲突项并在一次规范化后交给相同工厂。`scripts/novelty_p2_closure_replay.py:37` 仍有历史入口，`config/factory.py:154` 仍支持旧 Agent。优先淘汰重复装配。不能仅凭默认路径未用就删除外部可调用签名。

## 2. 变更何时需要跨层修改

**静态盘点**　[inventory.py](inventory.py) 检查与基线的后端及测试差异，然后解析 Git 跟踪的 198 个后端和 175 个测试 Python 文件。下表排除测试及框架内 experiments 目录，按调用表达式末名收集位置。别名、动态查找、同名对象都会影响计数，已对关键调用人工核查。数字只用于定位消费者。

|观察|来源、谁持有、谁消费|变化时真正要查的边界|
|---|---|---|
|1 处 RuntimeArtifactManager 构造，25 处 current_runtime_artifacts 调用|`workflows/novelty.py:1514–1529` 在一次运行内安装，`core/runtime_artifacts.py:89–129,290–302` 通过 ContextVar 暴露。调用方从 Planner、Harness、校验到来源适配器|复制上下文会共享同一管理器。改异步执行器需同时验证上下文传播、取消和计量。日志可选，受限请求缺少预算作用域时应有明确行为|
|4 处 reserve_provider_request 调用|`tools/database_search/providers/{common.py:124,arxiv.py:440,arxiv_scheduler.py:318,arxiv_web.py:716}` 分布在不同物理请求路径|一个入口修复不能证明所有请求受控。按请求标识对照传输次数，特别检查排队后取消、自动重试和缓存命中|
|7 处 ToolCallHarness 构造|`workflows/research_task.py:130,177`、`agents/evidence_reviewer.py:265,320,511`、`agents/reviewer_card.py:144`、`core/coordinator_harness.py:182`|已有共享循环。构造点包含不同模式，不代表七套重复实现。新动作要同时核对原生和菜单路径、授权、成本、观察及结束条件|
|1 处 plan_recovery 调用|`workflows/novelty.py:1094–1114` 先接受领域建议，再用综合预留约束后续动作|前者回答是否值得补检，后者判断资源是否允许。把两者并成一个回调容易丢掉原始原因，需保留决策与拒绝原因|

**替换工具时的隐藏依赖**　`core/tool_call_harness.py:126–142` 的基础协议列出动作定义、解析、选项、选择和观察。`283–289,413–433,587,697` 还会有条件地查询策略能力。`615–662,728–775,831–883` 处理阅读复用、检索结果、图像、Reader 的嵌套配置及按序列化 SearchPlan 建键。调整 Reader 包装或计划序列化，即使工具签名没变，仍可能改变成本与复用。[Reader 对照](reader.md) 演示了可见的后果。建议先让阅读动作同时提供允许的范围、估计单位、复用条件和可见结果，执行器继续做最终准入。不要将每个条件分支都改成扩展点。

**共享可变状态的证据边界**　`tools/researcher_registry.py:32–36,122,139–171,356–366` 的排除集合跨同一次运行共享，纠正记录键包含任务身份但不包含 attempt。重跑[旧探针](../probe.py)验证了改变 attempt 键仍相同，未证实出现串写。`backend/env/model_client.py:344,435–460,824–846` 按别名复用客户端，同一客户端精确计量失配后会影响后续准入，`tests/test_context_admission.py:354` 覆盖这一保护行为。分别用同任务重入、异点同名任务、同别名并行和新建工作流作对照，再决定需要隔离哪一级。不能用新建全局上下文对象掩盖寿命差异。

## 3. 可以先减掉哪些传递

**实测**　[state_probe.py](state_probe.py) 在临时 Workflow 实例上包装实际分发和节点返回，分别只去掉一种更新，重新编译运行。控制组不包装。比较轮次、规划任务序列、研究任务序列、尝试文件相对路径与状态、卡 ID、恢复动作、问题码、失败码、报告限制和渲染路径键共十项。

|候选|实际删除的更新及结果|删除前仍需排除|
|---|---|---|
|`budget_stopped_planning_tasks`|一点两任务，普通上限 2 全部预留给综合。移除 2 次单任务更新。Planner 调用 0，保留两份失败结果，十项相同|`workflows/state.py:55` 仍累加，`novelty.py:583` 仍写。`48723c1cf` 取消批次屏障后，后端未找到读取者。核对外部图状态订阅者|
|`recovery_search_plans`|首轮空、第二轮补检，移除 4 次 Send 参数与 1 次空计划更新。两轮四份任务记录，生成证据，十项相同|`e78517e58` 调整补检方式后，`novelty.py:1211,1285,1302,1321` 都写空字典。518、541–543 尚能接收非空映射并跳过 Planner。核对外部注入、历史快照和 `tests/test_recovery_closure.py:180,269,443`|

仅证明两个场景的这些结果一致，未删 schema，未证明任意输入、事件序列、文件字节或外部 API 等价。应保留实际有内容的任务失败回执和 `recovery_directives`。

**推断**　`core/recovery_policy.py:15–21` 明确说明 `provider_order` 与 `history` 仅兼容传入，不能据此删掉图内用于其他决策的整个恢复历史。`tools/database_search/structured_retrieval.py:196–199` 保留旧 Planner 参数，正式检索只使用已绑定计划。`agents/evidence_reviewer.py:635–651` 的 `max_cards_per_call` 用于旧批次路径。可以先从正式配置说明里标清适用范围。反例是 `services/workflow_service.py:427` 与 `config/factory.py:581` 两次启动准备，`config/experiment.py:379–394` 仍需校验冻结输入与源文件。

## 4. 为什么卡数会改变是否继续检索

[问题 #36](https://github.com/241300015/Novelty-Multi-Agent-Framework/issues/36) 讨论同一点内的 Work 粒度。[问题 #48](https://github.com/241300015/Novelty-Multi-Agent-Framework/issues/48) 区分任务与整次运行的统计。这两项促使本次检查“有效卡达到三张”究竟保证什么。

**实测**　[coverage_probe.py](coverage_probe.py) 用 Coordinator 对同一点按 en、zh 分两个任务，在一个命名空间内放入 A、B、C 三份合成来源。调用真实 Reader、EvidenceCardBuilder 和 DefaultEvidenceValidator 做本地核验。构造成功的检索记录及同一条语义证据不足的评审意见，直接调用 `_check_final_evidence_sufficiency`。第一项任务总为 A 和 B 成卡。第二项任务只变更下表条件。

|第二项任务|合法卡|不同 Work|恢复动作|
|---|---:|---:|---|
|读 A，未成卡|2|2|research_gap|
|读 A，再为 A 成卡|3|2|stop，semantic_supplement_coverage_sufficient|
|读 C，为 C 成卡|3|3|同上|
|重复 A，同时指定 cross_language 缺口|3|2|research_gap|

**解释**　同一次构建重复 A 的负对照仅保留一张并产生拒绝记录。跨任务构建可产生不同卡 ID。见 `agents/coordinator.py:97–124,437–465`、`tools/evidence_card_builder.py:145–148,167–175,341–350`、`core/integrity_gates.py:160`。`workflows/novelty.py:1078–1104` 逐张按点计数。`core/recovery_policy.py:101–111,135–145` 在没有检索阻塞、非零命中、已满足最低卡数、无明确新覆盖要求等条件下，使用这项计数决定是否停止语义补检。此处的 stop 只影响后续检索，不能解释为 Reviewer 改判证据充分。

**待决策**　`config/settings.example.json:15–19` 示例默认只有 en，阈值为 3。本实验显式启用双语，未执行真实评审、Gate A 或整篇论文，不能据此推算常见程度。先并列记录每点有效卡、不同 Work、支持的特征和跨任务新增量。若产品确实要求文献广度，在保持原卡与出处不变的条件下对比按 Work 计数的决策差异。若考察多个特征的证据，简单合并同一 Work 的所有卡会损失信息。禁止按标题推断 Work。

## 5. 用历史变更校验联动范围

在仓库根运行 `python docs/audit/2026-12-16/inventory.py` 与 `git show <提交> -- <路径>`。取十个有明确意图的祖先提交与第一父提交比较，只数 backend、tests、顶层 config 下实际变更文件，含这些目录内的数据与提示。以下为其中八个。提交常同时解决多项问题，数量不代表最小必要文件数或重复度。

|提交与当时目的|backend / tests / config|联动证据与下次最小回归|
|---|---|---|
|32fa17209 类型化装配|7 / 4 / 0|loader、schema、工厂到注册表及 Harness。重放冻结配置和旧输入的实际别名、窗口、限额|
|e78517e58 限定补检范围|14 / 7 / 0|Coordinator、权限、提示、失败类型、恢复与图。对照无任务、有委派、跨点误派和轮次耗尽|
|331587135 综合分片和预留|8 / 1 / 0|客户端、Coordinator、报告采用与分片、运行计数、图状态。增加独立汇总与 Web 总额交叉测试|
|b74ad400d 默认 FB4|9 / 4 / 1|策略、编译、计划格式、检索、恢复。检查旧计划、三路预算和有效 K|
|f313f82ce 隔离 Reviewer 窗口与汇总|12 / 1 / 10|除了配置，还动到读取凭证、存储与图。核对旧凭证及跨角色使用|
|d432b35f3 自动首读|2 / 3 / 0|循环与策略共同变化。对照唯一、多个选项和只差一个字符的余量|
|48723c1cf 逐任务规划后直接研究|2 / 3 / 0|图与恢复规划联动。不同点同名任务和部分失败仍要正确汇合|
|3543c4a1d 交错调度验证|0 / 1 / 0|加强时序测试，未改变生产代码。返回错误归属仍需独立负例|

由此更值得优先解决的是同一决策在多处解析或跨职责失配。正当的跨层变化也很多，例如新的证据类型必然涉及来源、校验和展示。用一个总参数对象减少形参，仍然需要解释谁能修改、谁负责最终判断、失败时谁收尾。
