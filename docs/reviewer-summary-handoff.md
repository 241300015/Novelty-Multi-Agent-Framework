# 单卡判断到点级综合的交接契约

当前协议为 `card_choices_v3`：点级 Reviewer 选择采用已有单卡判断，必要时定向复核，最后只撰写点级结论。
Harness 管理阶段、提供选项、复制判断并绑定证据。模型不重新填写单卡比较，也不修改原单卡记录。

## 数据边界

| 环节 | 数据与职责 |
| --- | --- |
| Reader / 单卡 Reviewer | 保持现有阅读和评审流程，留存完整证据账本、单卡比较及审计 |
| 默认点级输入 | `CardSummaryHandoff` 经选项映射提供单卡判断、未知项、局限和已选证据句柄；不展开原文 |
| 点级选择 | Harness 提供“采用剩余判断”“定向复核某卡某特征”“放弃某张卡” |
| 定向复核后 | 选择保留原判断或放弃整张卡；不能编辑特征关系、理由或证据 |
| 最终模型输出 | 仅 `status / verdict / verdict_reason / confidence / supplement_request` |
| 最终程序输出 | 结论加上所有已采用卡片的完整比较、相关文献条目和原证据关联 |

内部 `card_judgment_v1` 和历史持久化单卡格式保持兼容。新增 `ReviewerSummaryNarrative` 只约束模型输出，
既有 `ReviewerSummaryDraft` 用于程序装配。`NoveltyPointReview.summary_harness_state` 默认空字典，旧报告无需迁移。
`core/reviewer_choices.py` 不再提供允许模型重填 `revised_comparisons / additional_works` 的点级编译入口。

## 阶段与放弃规则

`ReviewerSummaryPolicy` 接入现有 `ToolCallHarness`，每个调用创建独立菜单及版本。菜单阶段严格输出一个
`option_id`；未选完不能提前提交结论。最终阶段和格式修复都使用同一严格的结论 schema，禁止附带单卡字段。

默认一次选择采用全部剩余判断，然后一次调用撰写结论。模型可先选择复核或放弃某张卡，再采用剩余判断。
放弃以整张卡为单位，仅对本次汇总有效：该卡比较和相关文献条目均不进入最终结构化判断；
原单卡结果、留存证据和 checkpoint 不删除、不改写。另一张卡即使对应同一 Work，也可继续采用。
最终及失败结果的 `summary_harness_state` 记录放弃、采用和阶段选择，避免失败后丢失已发生的控制动作。

如果全部卡片被放弃，只提供证据不足收尾。剩余卡片对同一 Work/feature 的关系、依据类型或来源归属冲突时，
不能直接采用它们输出裁定：可以复核、放弃某张卡，或保留冲突并以证据不足收尾。
程序只去掉完全相同的结构化重复项，不合并不同理由或引用，不替模型选择更“正确”的判断。
不同条目仍受既有 `not_novel` 完整单篇覆盖校验约束。

## 定向复核与证据

复核目标由 Harness 从该卡现有特征比较构造，固定 Card、Work、feature 和该比较的全部 evidence_refs。
模型只选择菜单，不填写目标身份或工具参数。内部 `reviewer_recheck` 返回这些已留存证据的完整原文和哈希；
模型看到的是当前调用的短选项，数据面保留真实 ID。不会调用外部 Reader、重新获取论文或重评整张卡。
单卡 Reader 工具的回读能力保持不变。

没有选中证据的 unknown 项不提供原文复核选项；模型仍可放弃该卡。超出剩余字符预算的目标不出现在菜单中，
不截断后假装展示了完整证据。复核失败明确回传失败，由模型决定是否继续信任原判断或放弃该卡，失败不算核验成功。
这里没有实现新材料读取、通用上下文压缩或单卡自动重评。

Harness 复制后继续验证 Card/Work/point/feature 与选中证据的关联。点级比较必须与已采用卡片中的某条记录完全一致。
`summary_result.comparison_origins` 的 `assembly=harness_card_selection` 表示程序复制，不再把模型碰巧抄对视作程序承接。
身份与来源合法不证明单卡语义正确；点级自由文本也仍需语义验收。

## 预算、恢复与报告

- `summary_max_calls=6` 包含菜单、结论和一次格式修复；正常采用需要两次模型调用。
- 一次复核、决定保留或放弃、采用剩余判断、撰写结论通常共四次调用。
- `summary_max_rechecks=2`、`summary_max_recheck_chars=32000` 和 `summary_timeout_seconds=180` 继续独立控制点级预算。
- 预算不够不会跳过待完成菜单强行生成裁定；返回失败并记录当前阶段。

旧单卡事实可用新协议重新生成点级总结，通常无需重新阅读。仅重渲染旧报告不会执行新菜单或改变原裁定。
若单卡判断本身缺少可靠依据，仍需补评。提示版本变更会改变 checkpoint 配置指纹，不能绕过旧 checkpoint
的冻结检查；应保留旧实验，从原单卡事实建立新 checkpoint。

Coordinator 共享 summary、Renderer 和报告模板本次未修改。新点级结果用于各报告模式；
本次没有完成“unknown 被升级为最终结论”或“文献展示编号关联丢失”的独立验收。

### 报告采用边界修复（2026-11-15，issue #35）

后续审查发现：点级虽已放弃某卡，Coordinator 分组和简洁报告仍可能重新使用其判断。
当前下游修复将 `summary_harness_state` 作为 Reviewer 权威字段复制至报告，Gate B 检查其一致性，
报告组装及兼容绑定均拒绝在支持/反对分组中重新引用未采用卡。
Coordinator 输入只提供本次可用卡和相应核验证据；持久化单卡及完整读取账本不修改。

简洁版保留文献编号并明确标记未采用，不把原单卡比较重新并入有效评判；默认版的单卡表
可显示原判断供审计，但标记“本次点级未采用”，最终依据区不展开弃用卡的原文。
总结失败时仍保留未被放弃的部分成果；同一文献的历史多卡数据按卡片身份处理，不因弃用一张而误删另一张。

旧报告缺少该字段时默认保持兼容，不把缺字段解释为全部弃用。若同次运行的持久化点评审包含
采用状态，重渲染可使用该状态标记并过滤单卡详情；历史 summary 自由文本、支持/反对分组
需要重新生成并通过绑定与 Gate B，不能靠重渲染宣称已全部修正。Reviewer 提示和裁定规则未修改。

### 下游分池与快照（2026-11-16）

上述 2026-11-15 行为是历史修复记录。新流程进一步把主动弃用单独持久化，Gate A 只审计候选池，
明确输出 `report_disposition`；Gate A 失败不再借缺失状态进入旧协议兼容。原始单卡/汇总独立保存，
报告统一组装 `sources`，Renderer 不再回读原始单卡或叠加局部成果字段。
Gate B 审计独立落盘且保持非阻断；历史目录不迁移。完整责任表见 [数据流第 7 节](data_flow.md#7-reviewer-下游与落盘目录2026-11-16-收敛实现)。

## v3 离线验证

`tests/test_reviewer_summary_policy.py` 直接检查实际模型请求和菜单，不把领域结果转换成模型输出：
覆盖完整复制、七个长原文块默认不展开、精确复核、整卡放弃与其他卡保留、全部放弃、冲突、unknown、旧数据、
禁止重填字段、严格 schema 与格式修复、过期选项/非法工具参数/提前结束拒绝、预算及调用隔离。
交接、单卡、checkpoint、工作流和报告回归继续覆盖其原职责。旧领域测试的适配器只用于提供结论夹具，
不代表生产兼容旧点级输出协议。本次尚未执行真实本地模型或 OpenAI 后端实验。

本次完成的回归为 **401 passed、3 skipped（9.12 秒）**，覆盖 Reviewer、严格输出、
单卡/点级交接、checkpoint、点级工作流集成、Renderer、报告绑定、配置加载/工厂和通用 Harness。
三项跳过均因旧 Reviewer benchmark 原文归档缺失。新工作流集成验证放弃 C-1 后仅采用 C-2，
同时持久化的原单卡结果不变。`git diff --check` 通过。

完整扩展回归未完成：沙箱中 `test_configuration_startup.py` 的 PDF 服务测试停在 asyncio 关闭阶段，
另行运行时 `test_operation_prompt_config.py` 和数据库检索 Harness 集成测试也发生异步挂起，
均设置时间上限终止。两次申请沙箱外离线执行均因自动审批超时而未启动。
未将上述中断的测试集合算作通过，也未运行本轮真实模型、公共检索或付费 API 实验。

本次改造入口为主工作流两阶段中的 `summarize_reviews`。旧的直接 `review(request)` 迁移入口未改造；
它不能作为新点级协议的验收路径。单卡 Reader 行为与历史数据保持兼容。

后续已完成[样例论文完整真实实验](experiments/20261109_reviewer_summary_harness_full_live/REPORT.md)：
75 次本地模型调用，完整流程运行成功。两次 NP-1 汇总均实际执行“菜单采用 + 结论草稿”，
Harness 原样复制单卡判断，协议与引用审计通过；但单卡将摘要未详述误判为 contradicted，
点级模型直接采用，科学评判未通过。NP-2 Researcher 发生上下文超限，没有形成评审卡。
本轮真实运行没有触发定向复核、放弃、多卡取舍或格式修复，不能把离线覆盖当作真实验收。

## v1 阶段离线验证与实际 NP-2 数据回放（历史记录）

`tests/test_reviewer_summary_handoff.py` 覆盖 7 个长阅读块、6 个选中引用的 NP-2 数据形状，
以及原文体积不影响默认交接、unknown、旧数据、失败卡片、显式复核、跨 Work/feature 拒绝、
未选中账本拒绝、冲突判断、复核状态隔离、预算与格式修复。
现有单卡、checkpoint、严格输出、报告与工作流测试继续运行。

通过 `scripts/audit_reviewer_summary_handoff.py` 对真实样例实验的两份 NP-2 checkpoint
执行离线重建，源文件保持不变，不调用模型或公共检索服务：

| 归档调用 | 原交接字符数 | 新交接字符数 | 原文展示字符数（前→后） | 选中引用 | 留存账本条目 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0050 | 20,344 | 2,125 | 12,000 → 0 | 3 | 4 |
| 0096 | 23,773 | 2,703 | 12,000 → 0 | 6 | 7 |

字符数按 `len(json.dumps(card_reviews, ensure_ascii=False))` 计算，仅比较单卡交接部分，
不是完整模型请求的 token 数。详情和源文件哈希见
[handoff-audit.json](experiments/20261109_reviewer_sample_live/handoff-audit.json)。
回放验证引用交接和原判断承接，不接受旧失败模型草稿，不产生新颖性裁定。

上述离线阶段尚未执行真实本地模型或 OpenAI 后端验证；离线通过不能证明模型能够可靠决定何时复核，
也不能证明单卡判断本身正确。点级自由文本的语义、unknown 升级为最终裁定、文献展示编号关联
仍需独立验收。Researcher 的上下文超限是另一个问题，本轮未修改。

本轮运行结果：

- 扩展回归 402 passed、3 skipped，覆盖 Reviewer、严格输出、checkpoint、Renderer、报告绑定、
  配置加载/工厂及主工作流、TaskResearcher 工作流。三个跳过来自缺少旧原文归档的 benchmark。
- 最后收紧同 Work 多卡引用边界后，交接、点级 Reviewer 和 checkpoint 的 66 项测试全部通过。
- 部分工作流/应用测试在沙箱内停在异步关闭阶段；上述完整扩展回归在沙箱外运行，14.67 秒完成。
- `git diff --check` 通过；新增模块编译检查通过。没有运行全仓库或前端测试，没有调用真实模型。

主要修改位置：`schemas/reviewer_handoff.py` 定义输入，`core/reviewer_summary.py` 处理交接与复核，
`agents/evidence_reviewer.py` 编排模型步骤和最终验证，`prompts/reviewer/summarize_reviews.md`
与内置提示同步；`config/{schemas,factory,loader}.py` 和 Reviewer 示例配置接入独立点级预算。
对应测试与本页离线审计脚本提供可重复验证。

## v1 阶段真实实验（历史记录）

已完成[样例论文完整工作流及独立 NP-2 补充实验](experiments/20261109_reviewer_handoff_live/REPORT.md)。
完整工作流 129 次本地调用、独立 NP-2 一次，付费调用为零。实际请求确认默认交接不再展开原文。
但完整工作流四次点级调用中三次因未经复核改写判断被拒绝；一次承接校验通过却仍暴露
unknown 与最终新颖性裁定之间的既有风险。独立 NP-2 因模型抄错证据 ID 被拒绝。
没有触发定向复核，不能宣称真实复核路径已验收。运行成功不代表模型协议与科学判断通过验收。


## v2：证据身份由 Harness 负责（历史记录）

修正前，Harness 虽生成了真实证据 ID，模型仍须在最终草稿中转抄，NP-2 实验出现
`rev_ev_f3449d99a94e1634b0ebfce9` 被抄成 `rev_ev_f3449d9d9a94e1634b0ebfce9`。
当前默认受控单卡与点级综合都采用选择协议：

- 每次调用建立独立注册表，只有本卡可引用的原始证据及成功读取注册的证据，或点级交接选中的证据，才能注册。
- 模型字段使用 `work_choice`、`card_choices`、`evidence_choices` / `evidence_selections`；真实身份不出现在结构化模型输入字段或输出契约中。
- 所有选项精确解析、区分身份类型。未知、过期、其他调用选项及模型直接输出的真实身份字段被拒绝，不做编辑距离或模糊纠正。
- 引用关联和内容支持仍分别校验；合法选项不能把跨卡/Work/feature 引用、未经复核改写或 unknown 自动变成有效结论。
- 单卡每次成功读取后扩充选项。Harness 菜单耗尽才调用 policy 的 `final_options`，发送最新枚举的 strict schema；格式修复使用同一份 schema 和注册表。
- 点级依旧采用最终草稿或定向复核 JSON 的文本协议，schema 中列出当前合法枚举，程序精确校验；本次未新增点级 OpenAI Structured Outputs 调用。
- `summary_payload_prepared` / `summary_result` 和单卡结果事件留存 `choice_bindings`，用于把选项追溯到真实身份。该映射不传给模型。

点级继承的输出示意：

```json
{
  "novelty_point_id": "NP-2",
  "status": "insufficient_evidence",
  "inherit_comparisons": ["j12ab34cd_1", "j12ab34cd_2", "j12ab34cd_3"],
  "inherit_works": ["r12ab34cd_1"],
  "revised_comparisons": [],
  "additional_works": [],
  "supplement_request": {"reason": "检索覆盖仍有限"}
}
```

Harness 将 `j12ab34cd_1` 还原成已注册的完整 `FeatureComparison`，包含其原始 `evidence_refs`。
模型不会再被要求填写这些长 ID 或复写原理由。这是协议变化，不是自动接受原单卡的科学判断。

持久化模型默认值、真实 ID、原始阅读记录及报告格式未变。旧单卡数据可在验证来源后以新协议重新综合，
无需为更换选项重读论文；已有报告仅重渲染不会获得新的汇总裁定。新的提示改变 checkpoint 指纹，
不能冒充旧配置恢复。显式 `controlled_reading=false` 的历史单卡路径仍保留旧协议用于兼容，
不在本次默认受控路径的模型身份隔离保证内；其结果进入点级阶段时同样转换为 v2 选择。

v2 测试见 `tests/test_reviewer_choices.py` 及更新后的严格输出、单卡、交接和 checkpoint 测试。
`tests/reviewer_wire_fixtures.py` 仅将历史语义测试夹具转换成实际请求里的选项，生产代码不接受旧 ID 草稿。
原文审计脚本现在衡量 v2 模型投影；上文已提交的 v1 字符数和实验记录保持原样。
本轮模型复验与最终测试结果见 [v2 验证记录](experiments/20261109_reviewer_choices/REPORT.md)。
