# 正式工作流复验

本实验以 `main@c2578f46236a8cc4290ec4d898a7cc7cabe9292b` 为发布基线，在 WSL 的 `outputs/integration/formal-workflow-revalidation` 工作树运行。实验分支为 `experiment/formal-workflow-revalidation`。P0 接入 Planner 实际路线、表达式、路线目的和阅读核验项，保留正式 A 策略及引用绑定规则。P0 提交、测试、配置指纹和执行上限见 [验收记录](p0-verification.json)、[冻结清单](manifest.json) 和 [预登记协议](protocol.json)。

| 阶段 | 内容 | 归档 |
| --- | --- | --- |
| P1 | 两份完整 PaperInput，通过正式 CLI 运行 Luna，验证 arXiv、Springer 的真实查询及按标识调度的身份核验 | [完整工作流](full-workflow/) |
| P2 | 四案例、A/FB4、K 4/8/16、两次独立重复。用 Luna 运行正式下游并回放已归档的检索及历史材料 | [冻结候选复验](return-count/) |
| P3 | 六个固定条件，各两次重复。在同样的材料边界内比较本地 Qwen；本地上下文能力单独记录 | [本地模型](qwen/) |

[主报告](REPORT.md) 汇总完成、技术部分结果及缺测。[逐运行表](results.csv) 保留全部名义单元。[配对表](comparisons.csv) 保留两端阶段状态、实际候选数、可验证的有效作品增量和成本。[独立复核](evaluation/) 按运行与作品记录主张、历史问题和阅读链。

## 由公开归档复算

在实验分支工作树根目录运行以下命令。

```sh
python3 scripts/formal_revalidation/report.py
python3 -m unittest discover -s tests -p 'test_formal_revalidation_report.py'
```

生成器读取 `cells.jsonl`、`p1-inputs.json`、`runs.jsonl`、`calls.jsonl`、`evaluation/metrics.json` 及 `historical-reference.jsonl`，重建 `REPORT.md`、结果表及各阶段索引。也可使用 `--root <目录>` 在归档副本上复算。若本地 Git 对象已包含旧实验 SHA `470da7c4`，可用 `--capture-historical` 从其正式 CSV 重建历史快照。

`actual_n` 是实际冻结入池 Work 数，`verified_works_n` 是该次运行内经独立证据复核的唯一有效采用 Work 数。读回执、卡与主张另有计量。值为空表示证据缺测或尚未完成独立复核。`verified_lower_bound_n` 保留已复核证据的下界。共享物理编号表示同一个模型结果，重复分析时去重。调用估价按物理派发估算，实际账单与未知成本保留为空，人民币仅按账本中的固定汇率折算。详见 [调用账本](CALL-LEDGER.md)。

## 本机重放

先按 [冻结清单](frozen-manifest.json) 核对历史源文件和本机原件缓存，再用仓库安装环境运行以下离线步骤。公开归档提供材料哈希和索引。完整模型请求、受限原件、报告私有内容与凭据留在本机。

```sh
python3 -m scripts.formal_revalidation.p1 prepare
python3 -m scripts.formal_revalidation.p1 status
python3 -m scripts.formal_revalidation.frozen smoke
python3 -m scripts.formal_revalidation.evaluate
python3 -m scripts.formal_revalidation.ledger --publish
python3 scripts/formal_revalidation/report.py
```

`prepare` 固定 P1 输入并检查本地配置，`smoke` 检查冻结材料、正式 Harness 接口及本地范围隔离。评阅脚本从原件定位回执和已登记判断复算。它只对真实产物作判断，待人工或独立 Agent 复核的主张仍保留待办。

真实运行前核对 [派发门](launch-gates.json) 和当前运行状态。P1 的 `--env-file` 指向本地正式工作流配置，再以 `--openai-env-file` 指定已经验证的 OpenAI 认证来源，后者只覆盖 OpenAI 对应设置。选择 `--sample mf` 或 `--sample mg`。

```sh
python3 -m scripts.formal_revalidation.p1 run --sample mf \
  --env-file /path/to/workflow.env --openai-env-file /path/to/openai.env
```

P1 同时只执行一个样例。MF 的恢复编号是 `--attempt 2` 与 `--attempt 3`，每次需要已有明确终态和技术或测量理由。MG 运行编号固定为首次执行。两份正式样例总计至多四个物理运行，每次使用新工作区和新运行编号，已存在的工作区保持原样。

P2 加载专用于正式 Luna 的本地认证配置。若进程已有 `OPENAI_API_KEY`，运行器沿用该值，因此请检查该进程当前的来源。每一批在验收门开启后按以下顺序派发。

```sh
export NOVELTY_FORMAL_ENV_FILE=/path/to/openai.env
python3 -m scripts.formal_revalidation.schedule P2 pilot
python3 -m scripts.formal_revalidation.schedule P2 repeat1
python3 -m scripts.formal_revalidation.schedule P2 repeat2
```

P2 完成和对账后，按 [本地预检](QWEN-PREFLIGHT.md) 记录的部署配置执行 P3。以下地址和模型名须与该预检一致。

```sh
export NOVELTY_QWEN_BASE_URL=http://127.0.0.1:11434/v1
export NOVELTY_FORMAL_QWEN_ENDPOINT=http://127.0.0.1:11434/v1/chat/completions
export NOVELTY_FORMAL_QWEN_MODEL=novelty-qwen3:8b-ctx8k
python3 -m scripts.formal_revalidation.schedule P3 subset
```

这些命令会实际消耗远端用量或本地算力。归档按物理编号关联唯一的运行终态和各次派发。公开复算重用归档记录。
