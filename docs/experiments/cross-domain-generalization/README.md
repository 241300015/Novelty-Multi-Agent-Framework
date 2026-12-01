# 17 份原始 PDF 的跨领域复验

[按论文浏览完整版和简洁版](query-reports/README.md)，或 [下载 2.82 MB 报告压缩包](https://github.com/241300015/Novelty-Multi-Agent-Framework/releases/download/cross-domain-raw-2026-11-30/cross-domain-query-reports.zip)。

P0 通过 [PR #42](https://github.com/241300015/Novelty-Multi-Agent-Framework/pull/42) 合入 `main@625100e9824de16f8d30e14767e8a62fe84196b4`。集成分支只包含已验收的 Planner 路线信息补充和对应测试。见 [P0 验收](P0-VERIFICATION.md) 和 [测试结果](p0-test-summary.txt)。

每个条件从冻结的原始 PDF 开始，调用正式处理器及完整工作流。P1 和 P2 使用官方 Luna，P3 使用实验室 SSH 转发的 `127.0.0.1:8000` 和 `qwen2.5-7b-instruct`。PDF 解析器为 WSL 缓存的 MinerU 3.4.5，PDF 解析阶段共享显存锁，阶段后的推理和检索仍按调度并行。样例、模型和内层额度见 [PDF 核对](pdf-input-audit.md)、[模型预检](model-preflight.json) 和 [冻结参数](frozen-experiment.json)。

首批启动时单次调用上限是 210。用户批准把后续条件提高到 420 时，已启动的物理运行按原上限收尾。触顶的原运行保留，补跑使用独立编号并单列。预算变化的时点、原始分组和修订条件见 [预算变更](budget-transition.json) 和 [修订登记](budget-adjustments.jsonl)。

P1 和触顶补跑沿用 A。按用户要求，后续 P2、P3 改用 FB4，三个组先查前两个，成功有命中再查全部三个组。三条路线、候选预算和单式返回深度均为 8。见 [策略实施与统计口径](FB4-METHOD.md)。候选发现仅用 arXiv，其他允许的来源按正式规则做身份核验。arXiv 的开始间隔在所有物理进程间共享，连续限流会降低 Luna 外层并发。实验室实际窗口由预检记录，工作流保留正式上下文机制和角色额度。

`assignments.jsonl` 固定 17 个首次 Luna、10 个 Luna 重复和 17 个实验室条件。各自使用独立原件副本、工作目录、账本和运行编号。重复需要独立生成和实时检索。查新目标标签与前作信息用于 [预登记独立复核](EVIDENCE-EVALUATION.md)。公开结果按物理编号、哈希和结构化回执复算。完整论文处理产物、查询、命中排名和模型响应见 [原始归档与校验说明](RAW-ARCHIVE.md)。Luna 成本按回执用量据标准价估算，未知用量保留。[OpenAI Luna 计价与模型说明](https://developers.openai.com/api/docs/models/gpt-6-luna)

## 复算已公开的结果

以下命令读取仓库里的记录，在临时目录生成同口径表格。无需模型、原始论文副本、私有归档或网络。公开数据的输入、分母和列含义见 [统计方法](OUTCOMES-METHOD.md)。原文语义复核需取得 [完整原始归档](RAW-ARCHIVE.md)，并按 [复核说明](EVIDENCE-EVALUATION.md) 执行。

```sh
replay_dir="$(mktemp -d)"
python3 -m scripts.cross_domain.report --from-public --output-dir "$replay_dir"
python3 -m scripts.cross_domain.study_outcomes --output-dir "$replay_dir/quantitative"
python3 -m scripts.cross_domain.resource_audit \
  --lab-telemetry docs/experiments/cross-domain-generalization/lab-telemetry.jsonl \
  > "$replay_dir/resource-audit.json"
```

见 [研究结论](FINDINGS.md)、[主报告](REPORT.md)、[逐执行结果](results.csv)、[独立证据结果](evidence-runs.jsonl)、[稳定性配对](stability.json)、[启动与来源审计](startup-integrity.json) 和 [发布配置哈希说明](publication-integrity.json)。

## 在 WSL 独立重跑

发布版 profile 用统一占位路径表达 MinerU 安装位置，真实运行的 profile 哈希随登记表、每次回执和发布完整性记录保留。先安装仓库依赖并确认指定模型可用，再生成独立复本。MinerU 解释器需可执行且能使用已缓存的解析模型。此步骤不发起模型或 Provider 请求。

```sh
export PYTHONPATH=.:backend/src
python -m scripts.cross_domain.prepare_replica \
  --worktree /absolute/path/to/new-replica \
  --mineru-python /absolute/path/to/mineru/bin/python
cd /absolute/path/to/new-replica
```

在新工作树通过以下命令按原有顺序执行。首批编号按存档在 210 次下启动，全部结束后切换到 420 次。补跑由新运行中实际触顶的条件决定。P1 完成后切换到 FB4。P1、P2 凭据指向 Luna，P3 凭据指向实验室服务，各条件独立处理 PDF 并使用独立账本。模型生成和实时检索结果会随重跑变化。

```sh
python -m scripts.cross_domain.replay_budget_timeline \
  --luna-env /absolute/path/to/luna.env \
  --lab-env /absolute/path/to/lab.env
python -m scripts.cross_domain.report
python -m scripts.cross_domain.planner_diagnostics
python -m scripts.cross_domain.fb4_execution_audit \
  --runs outputs/cross-domain --output docs/experiments/cross-domain-generalization/fb4-execution.json
```

第一条命令会触发真实模型和 Provider 请求。原始回执和因预算变化而新增的物理编号分别保留。存档的预登记见 [启动前版本](EVIDENCE-PREREGISTERED.md)。

需要复采实验室排队指标时，可在复本的另一个 WSL 终端执行以下命令。采集器等到 P3 启动后读取实验室服务的聚合指标，记录在 `outputs/cross-domain-controller/p3-vllm-metrics.jsonl`。启动 P3 的终端仍使用上面的复跑入口。

```sh
python -m scripts.cross_domain.lab_queue_monitor /absolute/path/to/lab.env
```
