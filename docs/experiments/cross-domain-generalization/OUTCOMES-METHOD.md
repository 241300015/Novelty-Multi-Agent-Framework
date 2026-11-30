# 跨领域指标的离线复算

在实验工作树根目录运行以下命令。输入为当前已公布的分配表、样例清单、工作流终态和独立证据审计。每个输入文件的实际 SHA-256 与结果一并保存。可用 `--data-dir` 指定单独的历史快照，用 `--output-dir` 将中期结果写入独立目录。

```sh
python3 -m scripts.cross_domain.study_outcomes
```

| 文件 | 比较口径 |
| --- | --- |
| `quantitative/study-outcomes.json` | P1、P2、P3 各自的分配数、独立 PDF 数、实际终态、失败原因、阶段、查询及证据指标，另有语言、实际预算和配对统计 |
| `quantitative/sample-outcomes.csv` | 每个计划原始运行一行，保留案例、领域标签、语言、模型、阶段、数值和实际状态 |
| `quantitative/stages-by-run.csv` | 每个运行和正式工作流阶段一行。空白表示缺少观测，NOT_RUN 来自明确的运行时阶段记录 |
| `quantitative/matched-models.csv` | P1 首次 Luna 与 P3 首次实验室模型的同 PDF 双侧结果、实际预算、跨预算标志及 P3 减 P1 的差 |
| `quantitative/matched-luna-repeats.csv` | 五份冻结的重复样例各有三对 Luna 运行，列出两侧重复编号、实际预算、观测值和差值 |
| `quantitative/budget-recovery-outcomes.csv` | 每个追加恢复运行的物理编号、原编号、原终态、两次实际预算、恢复终态及指标。无追加分配时只写表头 |

每个数值汇总同时给出有观测的分母。阶段出错的分母是实际执行过该阶段的原始运行，一个运行中的四个规划任务均失败只算一个受影响运行。尝试多个任务的同一运行可同时出现成功和失败。主终态、实际原因、模型调用事件和具体技术故障例外属于不同口径。多个模型错误可共现。每篇论文只有既定领域标签，单领域小样本不支持总体外推。

检索零返回的分母是有命中数记录的成功查询。未运行 Researcher、网络失败及没有回执分别保留。独立审计的验证作品、历史日期合格特征采用已公布的值，未完成的判读标为缺测。不将取回篇数当作证据质量。P1/P3 只有同一标识且同 SHA-256 的 PDF 才能配对。比较某个角色的 Token 时，双方都须实际派发该角色并完整报告该项用量。各模型各自的分词方式和上下文窗口仍可能不同。运行整体和同阶段条件下的比较应分别解释。

P2 的同一论文重复属于既有 PDF，不能和 P1、P3 累加为新论文。额外恢复尝试如另行发布，其编号列入独立清单，初始实验指标以冻结原始分配为准。阶段稳定性和技术主张判读仍由各自专门的复核文件提供。

预算变更时，名义总体仍由初始 `assignments.jsonl` 的 44 个物理编号确定。`initially_registered_max_calls` 来自此表，`effective_registered_max_calls` 按 `budget-adjustments.jsonl` 更新，`max_calls` 来自已启动运行的回执。比如某一行初始登记 210、改登 420、仍未启动时，这三个字段依次为 210、420、空白。已启动且沿用 210 的原运行，在相应 210 分层保留。这个上限计量实际派发的模型请求，实际消耗另见 `real_model_dispatches`。

同一对运行的 `left_max_calls` 与 `right_max_calls` 决定 `budget_pair_status`。双方上限相等、不同或不可确认时，`cross_budget` 分别为 false、true 或空值。两边有观测的差值均在 CSV 保留。实际预算与 Planner 策略都一致的对进入 `by_equal_actual_max_calls_and_policy`。P1/P3 的差异受模型、策略和部分配对的预算变化影响，不能用于单因素归因。P2 重复稳定性的分层采用同一规则。五份 PDF 各自的配对共享运行，仅作描述。各阶段总体汇总与逐预算结果可分别查阅 `phases` 与 `by_phase_and_actual_max_calls`。

恢复分配和终态分别来自 `budget-recovery-assignments.jsonl`、`budget-recovery-runs.jsonl`，独立证据判读来自 `evidence-supplement-runs.jsonl`，通过新物理编号与 `recovery_of` 追溯原运行。恢复成功与否都单列，原运行的预算耗尽仍计入当时预算的终态分母。

候选、阅读和采用的已解析作品按稳定论文标识去重。无法可靠解析的记录另列，只有对应阶段存在观测时才进入未解析数分母。

## Planner 检索策略

逐运行输出同时记录最初登记的预算、实际模型调用额度和 Planner 策略。只有两侧预算和策略均相同的配对纳入等条件分层。P1 与 P3 在同一论文上的差异同时包含模型与策略变化。P2 每篇的两条 FB4 重复可以给出等条件比较。仍保留所有跨策略的原始配对与盲审记录，便于核对候选、证据和结论的变化。

[提取诊断](extractor-diagnostics.jsonl) 保留原始提取轨迹的 SHA-256、事件码、角色轮次和完成状态。[规划诊断](planner-diagnostics.jsonl) 保留每个查新点的草稿校验、编译和路线交付。提取阶段报告 `harness.budget.turns_exhausted` 时，按该阶段角色轮次计量。单个物理运行达到总派发额度的情况见各自的终态与调用账本。
