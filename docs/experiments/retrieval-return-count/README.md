# 返回数与下游证据收益实验

四个查新点沿用历史首次规划和自然停止时的候选排序。A 使用 FB0 原生两组归档，FB4 使用先查前两组、命中后追加三组的归档。每次只改变正式下游能够发现和阅读的论文前缀。评阅日期固定为 2026-11-29，每篇前作另按其查新点的历史检索上界核验版本。

[实验协议](protocol.json) · [逐单元结果](results.csv) · [实验报告](REPORT.md) · [预算与校准](calibration.md) · [独立评分规则](evaluation/rubric.json)

## 检出与离线准备

在 Ubuntu WSL 使用项目 Python 环境。执行基线为 `f02f2ac2f7cf3a0434756f43c8501133aa2264d8`。历史 Git 对象必须在本地存在，包括 `3461b1768`、`7892cacb7` 和 `b1adb3197`。冻结脚本按提交及文件路径读取对象。主实验代码从当前实验工作树导入。

从仓库根目录执行以下命令。首次恢复原件时需要访问 arXiv；已归档的历史请求、哈希、公开日期及可读范围见 [材料索引](materials/index.json)。大体积第三方原件采用持久的本机内容哈希缓存。公有仓库包含本实验的材料定位信息、读取范围和校验方法。

```bash
python scripts/run_return_count_experiment.py freeze
python scripts/run_return_count_experiment.py verify
```

`verify` 通过正式发现工具检查每个 K 的返回顺序、发现后模型菜单、工具能力以及许可原件，在同一案例、策略和重复内建立可共享的输入映射。归档中的 `manifest.json` 与 `cells.jsonl` 可直接用于离线读报告。重复生成运行编号需使用同一代码、配置、材料和候选输入。

## 执行与恢复

真实运行向 OpenAI 的 Standard Chat Completions 端点发送材料。使用已经配置的 `OPENAI_API_KEY`，或将 `NOVELTY_RETURN_COUNT_ENV_FILE` 指向含该键的本机环境文件。运行器只从该文件读取指定键。实际调用和费用按物理运行累计，模型请求与独立重复都有各自的记录。

```bash
python scripts/run_return_count_experiment.py run --batch pilot --resume
python scripts/run_return_count_experiment.py run --batch remaining --resume
python scripts/run_return_count_experiment.py report
```

预跑覆盖 ViT 的六种不同候选输入。后续批次逐个运行，累计预留使用同一本账。预跑后的费用估计和预留分别按完整预跑的最大实际值估算，并使用 1.25 倍工程余量。额外的有限金额上限可通过 `NOVELTY_RETURN_COUNT_CAP_RMB` 提供。实验工程预留、根据 usage 得到的费用估计和最终账单是三个不同口径。

`runs.jsonl` 每个物理运行保留一条最新记录，`attempt-events.jsonl` 保存启动与完成的顺序。`--resume` 会跳过已经落盘的结果。若尚在请求途中发生进程终止，恢复时会核对已有的开始记录、原始输出和费用账本，以避免重复派发。缺少完整结果的在途请求须先归账再重启。配置或原件变化会使既有等价指纹失效。

## 实际运行中的两项修正

ViT 的 A-16 首次尝试在已派发请求后遇到 TLS 断连。相同输入的下一次物理运行另设编号，前一次尝试的用量和末笔未知费用保留。[恢复规则](technical-recovery-policy.json)

51 篇论文的首版元数据还做了逐字段字符编码复核。其中 4 篇的作者姓名需按服务器声明的 UTF-8 解码。三个 K=16 视图受影响，分别为 ViT 的 A、FB4 及 Sketch-DBH 的 FB4。修正的依据和逐项变化见[编码核查](amendment/encoding-diagnosis.json)。其余视图沿用原冻结输入。已完成的旧版受影响预跑保留为校准材料，所有实际费用仍归入整套实验总账。

已经有实测记录的工作树，可以运行 `python scripts/return_count/verify_results.py` 核对最终映射；未结束时使用 `--partial`。这项核对会保留技术补跑与材料修正后的单元绑定。重新执行原始 v1 冻结生成器适用于干净的复现实验。

本次实际续跑先用 `python scripts/return_count/finish_unaffected.py` 完成未受影响的输入，再用 `python scripts/return_count/byline_v2.py run` 调度修正输入；两个入口共用同一账本、执行锁和金额护栏。修正前后可读取 `amendment/proposed-cells.jsonl` 及最终的 `amendment/bindings.jsonl` 追溯每笔映射。

修正批次遇到 TLS 故障后，使用同一 WSL 环境先确认只读模型查询连续成功，再运行 `python scripts/return_count/resume_restored_channel.py`。每个修正单元在这一批只有一次派发机会，仍沿用既定总预留额度。探测记录、恢复前映射和新旧尝试编号保存在 [恢复批次记录](amendment/restored1/)。

## 数据清单

| 文件或目录 | 可复核的内容 |
| --- | --- |
| `freeze/` | 真实查询回执的来源与哈希、四个案例的规划、完整候选和嵌套前缀 |
| `materials/` | 历史摘要与原件身份、公开日期、状态、收据与哈希 |
| `evaluation/` | 事先冻结的技术特征及分层抽样、原文证据的独立复核 |
| [traces/](traces/README.md) | 远端公开的脱敏请求、响应、Reader 坐标、工具回执与逐运行的 Researcher、Validator、Reviewer 和点级决策 |
| `raw/<physical_run_id>/` | 本地精确任务输入、已读来源片段和逐运行完整输出，供材料审查与导出 |
| `calls.jsonl` | 一行一次真实模型尝试；缺少 usage、派发前拦截与迟到返回单独计量 |
| `outputs/return-count-budget/` | 工作树内的持久 SQLite 账本和按调用编号保存的压缩原始请求、响应 |
| `outputs/return-count-stores/` | 每次运行隔离的 ReferenceStore、正式 Reader 制品与引文位置 |

原件取得、缓存写入及首次解析属于一次性准备成本。候选曾出现在发现菜单中、模型实际读取过摘要、模型实际读取过正文、Reviewer 最终采用了证据，分别计数。已知核心书目、历史评价与独立支持表只进入结果分析。
