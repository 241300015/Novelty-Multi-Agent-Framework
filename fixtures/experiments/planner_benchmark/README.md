# Planner arXiv benchmark v0.1

[开发集榜单](LEADERBOARD.md) · [基线跑分记录](runs/2026-11-24.md) · [Luna 正式工作流与引文回归](runs/2026-11-24-luna-workflow-adoption.md)

两道开发题（ViT、LoRA）和一道留出题，每篇目标论文取一个查新点。用同一批题比较一次性检索规划和根据结果调整的规划。

| 文件 | 用途 |
| --- | --- |
| `dev/cases.json` | 开发题查新点和截止时间 |
| `dev/judgments.json` | 开发题目标论文、已知在先文献、原文定位和判定理由 |
| `holdout/cases.json` | 定型后才使用的留出题输入 |
| `holdout/judgments.json` | 留出题评分目录 |
| `score.py` | 对去重后的候选排名打分 |

## 运行口径

1. 每次只给 planner 一条 `cases.json` 记录。目标论文标题、全文、参考文献和标注由评测方持有。若模型具备读取工作区的能力，在独立运行环境中只传入该条记录。开发阶段使用 `dev/`，冻结模型、提示词和检索配置后再跑 `holdout/`。
2. 两个方案使用同一 arXiv 检索器、候选排序方式和单次查询返回上限。初次对比建议每题最多发出 8 次检索请求、打开 5 篇全文。记录查询式、执行时间、返回 ID、打开的全文版本和最终排名。固定索引快照，或让相同查询复用同一响应缓存，以减少 arXiv 索引变化对复跑的影响。
3. `cutoff_utc` 取目标论文 arXiv v1 的提交时间（UTC）。导出候选排名时，保留首版严格早于截点且有检索记录的文献，证据须来自截点前的版本。导出方根据检索记录和 arXiv 版本历史核验上述条件。打分脚本按去掉版本号的 ID 去重并取前 20。
4. 初始目录来自限于 arXiv 域的搜索和原文核对。对各版本新召回的候选合并去重，隐藏它们来自哪个方案，再依据截止日前原文统一标注。未标注的候选计入排名深度，补标后用同一版目录重算各方案。

## 评分

`core` 表示目录中最接近、值得优先阅读的工作，在适用对象、实现或训练过程上可以有差异。`partial` 表示覆盖查新点中可以明确说明的一个部分。`in_target_bibliography` 记录目标论文首版是否引用该篇文献。

逐题报告核心命中数与已知核心总数、首篇核心文献排名、部分相关文献命中数，以及目标书目之外的核心命中数。目录范围随补标更新。

将排名结果写成 JSON 对象，键为当前 split 的全部 `case_id`，值为实际召回的 arXiv ID 列表。某题没有结果时传空列表。以下仅演示格式。

```json
{
  "dev-01": [],
  "dev-02": []
}
```

从本目录执行，Python 3.10+，仅用标准库。

```sh
python score.py dev results.json
```

留出评测把 `dev` 换成 `holdout`，使用该 split 的结果文件。两个方案的运行结果和检索日志可保存于仓库的 `outputs/planner_benchmark/`。

## 复跑独立检索路线

在仓库根目录激活后端 Python 环境，执行下列命令。示例假定主工作树与当前工作树位于同一父目录，`--env-file` 只在当前进程加载。已配置环境变量时可以省略该参数。

```sh
python fixtures/experiments/planner_benchmark/run_dev.py --profile config/profiles/local-workflow.json --env-file ../Novelty-Multi-Agent-Framework/backend/.env
python fixtures/experiments/planner_benchmark/run_dev.py --profile config/profiles/openai-gpt6-luna.json --env-file ../Novelty-Multi-Agent-Framework/backend/.env
python fixtures/experiments/planner_benchmark/leaderboard.py
```

每次运行读取 `dev/cases.json`，调用应用内的独立路线 planner，每题生成三式。检索沿用基线的 arXiv 网页排序，日期上限为 UTC 截止日的前一天，每式保留前 8 篇。各式轮流贡献一篇，按论文 ID 去重后取前 20。Luna 使用基线运行所用的请求字段兼容处理。

每次尝试的计划、检索式、实际网页参数、命中与最终排名逐步写入 `outputs/planner_benchmark/<运行名>/run.json`。两题都成功后，脚本将完整记录归档到 `runs/dev/`，另存 `rankings.json` 供 `score.py dev` 使用。单独执行 `leaderboard.py` 时才读取标注并更新榜单。

## 完整工作流试跑

在仓库根目录运行下列命令，`--case` 可选 `dev-01`（ViT）或 `dev-02`（LoRA）。入口只读取开发题的查新点，使用题号作为标题、查新点作为正文、空列表作为参考文献，调用标准 `PaperInput` 工作流。真实提取器重新生成查新点，后续执行规划、检索、阅读、证据校验、评审和报告生成。

```sh
python fixtures/experiments/planner_benchmark/run_workflow_dev.py --case dev-02 --env-file ../Novelty-Multi-Agent-Framework/backend/.env
```

Luna 使用机制选词模板，进行一轮英文调研。每个提取出的查新点各有一个检索任务，每个任务生成三条查询，每式最多取 8 篇，合并后最多送 8 个候选进入阅读。arXiv 主题检索按首版提交日期筛到截止日的前一天。阅读使用通道当前提供的摘要或全文。每次执行在 `outputs/planner_benchmark/workflow/` 下创建独立目录，保存本次输入、配置、报告和运行记录。[两题试跑结果](runs/2026-11-24-full-workflow.md)

## 固定证据卡比较 Reviewer

此对照从 ViT 已通过 Validator 的四张卡恢复卡片、原文与路线归属。每个模型各审两次同样的四张卡，一组接收所命中路线的核验项，一组沿用原输入。两组均通过正式的单卡阅读入口。LoRA 当次没有通过校验的卡。

在仓库根目录运行以下命令。脚本默认读取上述 ViT 完整工作流存档，`--output` 指定新的目录。

```sh
python fixtures/experiments/planner_benchmark/run_reviewer_ab.py --prepare-only
python fixtures/experiments/planner_benchmark/run_reviewer_ab.py --env-file ../Novelty-Multi-Agent-Framework/backend/.env --output outputs/planner_benchmark/reviewer-ab/new-run
```

脚本核对同模型、同卡两次调用的首包，去除实验新增字段后应完全一致。后续是否继续读、读哪一段由各次 Reviewer 决定。使用 `blind/` 中逐卡随机打乱的输出评分，冻结评分后再与 `blind-key.json` 对照。[盲评规则](runs/diagnostics/2026-11-24-reviewer-blind-rubric.md) · [Qwen 与 Luna 的四组对照结果](runs/diagnostics/2026-11-24-reviewer-route-context.md)

## 固定候选比较 Researcher

ViT 的三个查新点和 LoRA 的一个查新点分别复用历史工作流交付的候选。先按候选的 arXiv ID 冻结 v1 正文，再让同一模型在相同的材料库、检索式和阅读限额下，分别在有无路线信息时做全文取舍、生成证据卡。每份匿名答卷按任务独立评分。[事前选篇与证据评分规则](runs/diagnostics/2026-11-24-researcher-blind-rubric.md) · [实验报告](runs/diagnostics/2026-11-24-researcher-route-context.md)

从仓库根目录运行。首次冻结需要可访问 arXiv，并保留前述两个历史工作流的运行目录。已有冻结材料库时可直接运行第三条命令，输出目录取新名字。

```sh
python fixtures/experiments/planner_benchmark/freeze_researcher_corpus.py --output outputs/planner_benchmark/researcher-ab/corpus
python fixtures/experiments/planner_benchmark/researcher_frozen.py
python fixtures/experiments/planner_benchmark/run_researcher_ab.py --env-file ../Novelty-Multi-Agent-Framework/backend/.env --output outputs/planner_benchmark/researcher-ab/new-run
python fixtures/experiments/planner_benchmark/researcher_blind.py --run outputs/planner_benchmark/researcher-ab/new-run --hub outputs/planner_benchmark/researcher-ab/frozen-materials
```

第四条命令生成逐任务独立打乱的四份盲包，评审人只读取该次运行的 `blind/`。按事前评分规则记录结果后，用 `private/blind-key.json` 解盲。此次计数的卡经过正式 EvidenceCardBuilder 构建，语义质量由盲评单独判读。

要复现数据库获取额度耗尽的历史轨迹，运行下方第一条命令，默认读取上一轮 Luna 在 ViT NP-2 的动作记录和冻结的参考文献库。第二条命令在新的目录执行 28 次真实任务，包含字段消融和同配置独立重复。该批结果仍可用 `researcher_blind.py` 打包。[预算修复与字段对照结果](runs/diagnostics/2026-11-24-researcher-budget-and-fields.md)

```sh
python fixtures/experiments/planner_benchmark/replay_researcher_budget.py
python fixtures/experiments/planner_benchmark/run_researcher_ab.py --field-ablation --env-file ../Novelty-Multi-Agent-Framework/backend/.env --output outputs/planner_benchmark/researcher-ab/new-fields-run
```

## 维护榜单

榜单按一次完整运行记一行。开发阶段使用 `runs/dev/`。当前题号 dev-01 为 ViT，dev-02 为 LoRA。按照每题的已知核心文献召回率取宏平均，分数相同时按首篇核心的平均倒数排名排序，两项都相同则并列。候选数和请求数作为诊断信息。

将完成的运行按现有 JSON 记录格式保存至 `runs/dev/<唯一运行名>.json`。记录实际模型、能区分实现的 planner 版本、UTC 开始时间、输入指纹和评测条件。每题保存查新截止时间、实际检索式及返回、最终排名和全文读取数。检索成功但返回空数组的查询可以计分。规划或检索失败的尝试在当日实验记录中说明。条件不同的运行分表展示，留出集单独封存。

从本目录执行以下命令更新或检查榜单。脚本复用 `score.py` 按当前开发集目录重算全部历史运行，表头记录标注指纹。补标后，原始运行记录继续保留当时的查询和返回。

```sh
python leaderboard.py
python leaderboard.py --check
```
