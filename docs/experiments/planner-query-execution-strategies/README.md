# Planner 概念组组织与检索执行策略实验

[主报告](REPORT.md) · [逐模型与逐策略明细](results/tables.md) · [实验设置](protocol.json)

## 工作树与输入

隔离分支为 `experiment/planner-query-execution-strategies`。其父提交 `b1adb3197` 保存上轮实验，生产代码对应 `integration/planner-main@81b5fa423`。在已有项目中检出实验分支即可复算。使用压缩交付包时，将其中两个 `docs/experiments/` 子目录解到同一集成基线工作树的相应位置。本轮所有代码位于本目录。

在 Ubuntu WSL 和项目虚拟环境 Python 3.12 中进入本目录。生产代码及 Python 依赖采用上轮环境，含 Pydantic v2、httpx 和 python-dotenv。查新点、案例标注、日期、原始 A/B 提示及原始响应位于同级 `../planner-group-ablation/`。主运行不限于三组路线，小于三组的路线保留原表达式，无需额外选组；Qwen 的整份非法规划仍计为系统级失败。

## 离线复算

已有完整归档时，以下步骤重新执行调度及评分。使用随包提供的盲审结论和证据编码。运行目录须可写。

```bash
python execute.py
python screen_candidates.py
python screen_versions.py
python check_judgments.py --prepare --publish
python check_alignment.py
python metrics.py
python result_tables.py
python historical.py
python choice-audit.py
python pair_diagnostic.py
python budget_curve.py
python -m unittest -v test_execution_controls
python verify_execution.py
```

`execution/pending.json` 应为空。单元测试使用假 Provider 来验证失败门槛和调度；主实验和相关性数据均来自真实模型回复与 arXiv 网页。固定草稿和系统级包含部分相同源观测，勿合并相加。`model-runs` 中首次 401 的原始记录与后续成功响应分别记账，模型参数、端点及时间见 [模型运行记录](model-methods.md)。

## 新采样与真实请求

在另一个干净的实验工作树中复制运行脚本、协议和同级旧归档，使用空的 `model-runs/`、`execution/`、`results/` 目录。[模型运行记录](model-methods.md) 给出 D/G/F 的实际 CLI 参数。先独立生成模型记录，再运行 `python execute.py --online` 抓取缺少的 F 表达式网页，随后运行 `python execute.py` 统一生成全部轨迹。调度使用一个 arXiv 会话，真实请求至少间隔 8 秒。新的生成响应和搜索结果可能改变比较结论，新增候选和核查条件需依照 [盲评口径](SCREENING.md) 与 [核查口径](check-method.md) 重新评阅。`choice-audit.py` 的逐条复核针对交付的冻结 D 决策；新输出需重新复核，不能沿用原有决策标签。

## 文件索引

| 位置 | 如何核对 |
| --- | --- |
| `model-runs/{luna,qwen}/{D,F,G}/` | 完整请求、响应文本、使用量、合法性和错误。A/B 的源记录位于上一轮归档。 |
| `execution/{fixed,system}/` | 每次启动、预算、路线上实际采用的组位置、保留的核查条件、查询时间顺序、触发反馈及候选排名。索引从 0 开始。 |
| `execution/sources.json`、`execution/pages/` | 真实网页记录的定位表以及本轮新网页和压缩 HTML；相同参数复用同一页。 |
| `ratings.json`、`blind-additions.json`、`metadata-versions.json` | 继承与新增的盲评结果、证据及首版/当前摘要日期。 |
| `check-results.json`、`check-alignment.json` | 每个案例–候选–条件的三态核查、证据原句及与路线目的的复核。 |
| `results/aggregates.json`、`results/runs.json` | 按模型、案例、策略、路线类型、组数和预算拆分的规划/决策、成本、覆盖、候选构成、前 5/10/20 名和冻结书目命中。 |
| `results/paired-routes.json`、`results/displacement.json` | 在同一条 B 路线或同一计划上追踪恢复、丢失、独有项及前 20 名挤出效应。 |
| `results/live-model-costs.json`、`execution/physical.json` | 本轮真实模型尝试、额外认证失败、物理页面获取及错误；逻辑方案消耗另见汇总表。 |
| `diagnostics/`、`results/budget-curve.json` | 事后同草稿全部二元组合对比，及从自然轨迹截取每启动 3–12 条查询的预算敏感性。 |
| `audit.json`、`AUDIT.md` | 独立重算预算、执行顺序、检索式的网页回显、时间范围、排序、决策输入与源证据。 |
