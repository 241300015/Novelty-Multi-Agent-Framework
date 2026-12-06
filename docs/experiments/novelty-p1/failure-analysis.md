# 运行分歧与请求保真性

私有路径均相对 [资产清单](asset-inventory.json) 中的 `historical_private_root`。六份物理编号、运行时 ID 和关键文件哈希见 [实验身份](experiment-identity.json)。

## 首次可核验的实质分歧

| 样例 | 最早已确认的差异 | 下游记录 |
| --- | --- | --- |
| S13 | PDF 一致。PaperInput 仅运行 ID 和图片文件路径变化，9 个对应图片的字节相同。首个提取请求的选项 ID、来源路径和摘要索引哈希随运行变化。实质差异出现在提取阶段的首个读段选择，读取窗口为字符 40,000–44,000 和 0–4,000。 | 两次各产出 3 点，对应编号的主张与技术特征均变化。初始任务各 3 个，记录到的任务 attempt 为 3 / 5。 |
| S15 | PDF 一致。PaperInput 仅运行 ID 和图片路径变化，16 个对应图片的字节相同。首个提取请求同样带不同运行绑定 ID。提取阶段选择的首个读段为字符 8,000–12,000 和 0–4,000。 | 两次各产出 2 点。技术特征数为 2、2 与 3、3。初始任务各 2 个，记录到的任务 attempt 为 4 / 2。 |
| S17 | 同一 PDF 的独立解析已不同。第 2 次使用 MinerU，第 3 次记录 MinerU 解析失败并回退 text layer。全文长度 56,990 / 69,277 字符，图、表、公式数量分别为 50/7/11 和 0/0/0，标题与摘要也变化。 | 第 3 次进入提取前输入已不同。两次各产出 3 点，初始任务各 3 个，记录到的任务 attempt 为 6 / 4。 |

S13、S15 的强证据是各自 `workflow/paper-input.json`、`llm_calls/0001_gpt-6-luna.json` 和 `0002_gpt-6-luna.json` 的 `request_payload.messages`，以及 `stages/0001_extract_points/output.json` 中的最终提取结果。S17 的解析状态在 `workflow/paper-input.json#metadata.parse_warnings`。三个样例初始 `stages/0002_plan/output.json#research_tasks` 的跨次列表分别相等，任务字段引用的上游创新点内容有变化。Planner 的实际局部输入和输出见 `*_plan_research_task/{input,output}.json`，模型原始响应见对应 `llm_calls`。

第一处可见的执行故障是 S17 第 3 次的 MinerU 解析失败，归档显示触发了正常配置的回退路径，最终仍完成报告。S13、S15 的读段选择变化具有后续影响，现有证据没有确立它们违反任务验收条件。两次请求含不同的运行绑定 ID，且历史服务未公开模型内部版本或确定性保证。输入绑定字段、提取采样和后续规划各自的因果贡献仍待受控验证。

## 从计划到实际返回

1. `_plan_research_task` 运行独立的 FB4 worker。档案保存展开后的 Prompt、模型原始输出、编译后 SearchPlan 和策略表达式。每条路线有 1–3 组。三组时先用前两组，成功且命中才追加三组 AND。`de85447f:docs/experiments/cross-domain-generalization/FB4-METHOD.md:3–12`。
2. `search-executions.private.jsonl` 可按点、任务和策略绑定 `retrieval-plans.json`。它记录适配后进入 `SearchTool.search` 的实际查询字符串、`limit=8` 和执行状态。查询身份按整串、请求范围和边界做匹配，并保留重复出现次序；原统计不把不同文本归为同一请求。`de85447f:scripts/cross_domain/evidence_audit.py:150–190`、`stability.py:146–190`。
3. `provider-http.jsonl` 证实六组发现请求均走 arXiv Web，已派发的发现请求均记 HTTP 200。账本保存通道、时间、阶段、序号、状态和失败等元信息。`de85447f:scripts/cross_domain/providers.py:218–239`。现存记录没有完整 HTTP URL、参数或 HTML，Wire 层字段标记为 `UNKNOWN`。
4. 对照运行源快照中等哈希的 arXiv Web 代码，已离线重建派发参数。适配器编码高级检索字段、包含 cross-list、显示摘要、按首次公布日期倒序（`order=-announced_date_first`），按合法页大小请求首个 25 条页面，用本地排除条件过滤后最多返回 8 个命中，代码无主题检索分页循环。所核对逻辑查询未出现显式日期范围，重建请求使用日期排序。逻辑语法、Web 子句与本地排除条件是不同层级。`de85447f:backend/src/novelty_agent_framework/tools/database_search/providers/arxiv_web.py:510–536,957–978,1040–1051`。
5. FB4 在路线内按查询顺序拼接，宽式先入，再跨路线轮转、按正式候选键去重及截断到每任务 K8。已核对路径未见独立重排。S13-r2 `search-executions.private.jsonl:5,9,12` 的查询各留有 8 个名次，分别有 7、3、1 个选中或已映射标记。`selected` 由是否进入映射集合决定，单凭标记无法确定未标记条目因截断、去重还是映射失败而消失。宽式让增量跌出 K8 的机制在本批的独立执行审计中另有记录。`de85447f:scripts/cross_domain/fb4_worker.py:78–90,165–175`、`structured_retrieval.py:348–385,724–729`、`docs/experiments/cross-domain-generalization/REPORT.md:121`。

| 样例 | 第 2／3 次不同逻辑查询数 | 共同文本 | 物理发现派发数 | 逻辑失败数 | 可比同请求排名 |
| --- | ---: | ---: | ---: | ---: | ---: |
| S13 | 16 / 21 | 0 | 16 / 20 | 0 / 1 | 0 |
| S15 | 16 / 8 | 0 | 16 / 7 | 0 / 1 | 0 |
| S17 | 18 / 16 | 0 | 16 / 15 | 2 / 1 | 0 |

五条逻辑失败均在派发前耗尽 arXiv Web 队列预算，分别见 S13-r3 日志第 19 行、S15-r3 第 8 行、S17-r2 第 9／14 行与 S17-r3 第 10 行。部分 `partial` 回执对应候选未进入 K8、映射或重复等路径，需要与物理状态分开读。根据固定代码重建的三对 Web 请求参数交集也为 0；这是由源码和实际查询推得的结果。当前最低可比边界是 SearchTool 的有界结果与排名，无法从这些材料恢复 HTTP 首页第 9–25 名或估计实时索引变化的独立影响。

## 下游与归因

- 六次运行均完成报告。Reader 可验证作品、Validator 接受／拒绝卡片、Reviewer 的裁定和最终报告采纳分别留有回执。S13/S15/S17 第 2／3 次接受卡片数分别为 10/22、19/15、16/18。`workflow/<physical_id>/evidence-cards.json#accepted_evidence_cards`。卡数和作品数是不同单位。
- 原始独立配对评阅对 S15 标出创新点特征及技术覆盖的实质差异，S13 和 S17 在这两个维度为轻微差异，三对结论均为 `not_assessable`。`stability.json#cohorts[].pairwise`。低 Jaccard 直接描述候选重合度，现有材料无法据此判断核心相关文献召回是否失败。
- 九月稳定性旁证有独立边界。9 月 17 日 Part 0 已发现同名 NP-2 的对象不同、同一 arXiv 回退查询各取 8 篇，Reader 次数为 5/3/4。C0/C1 精确对照因 Draft 与响应 fixture 缺失停止。检索修补的四变体使用合成响应，真实 BFE 完整运行只有一次。R-03 更正了旧报告把两种表达式字符串当作实际请求差异的问题。第一次启动被审批拒绝，随后有一次授权执行。参见 `002560913:docs/experiments/20260917_191302_single_point_stability/report.md:3–11` 和 `3ca091d0b:docs/experiments/20260917_214820_retrieval_repair/{report.md,known-issues.md,analysis/variant-matrix.md}`。
