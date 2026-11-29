# 证据损失定位与修复

[任务审阅](TASK-REVIEW.md) · [历史诊断](diagnosis.md) · [实验报告](REPORT.md) · [终局回放协议](protocol.json)

本研究以 `470da7c40117eaaa17e020bfbd9619af1c29b834` 为历史执行与记录基线。身份修复、冻结资料和实测结果分别提交。线上模型只用于声明过的终局或条件任务对照。

## 用 WSL 复现

从本实验工作树根目录运行。将上一轮实验的原始工作树保存在相邻 `retrieval-return-count` 目录，或者给下方命令指明对应的参数。原始工作树要求检出 `470da7c4`，并保留当时本机的 Reader、API 调用和 SourceStore 记录。公开脱敏文件可校验引用哈希和执行结果。精确回放必须有可验证的原始读取文本。

```bash
export PYTHONPATH=.:backend/src
python scripts/evidence_loss/chain_audit.py --exact-source ../retrieval-return-count
python scripts/evidence_loss/identity_replay.py --previous ../retrieval-return-count
python scripts/evidence_loss/quote_replay.py --archive-root ../retrieval-return-count
python scripts/evidence_loss/snapshots.py
python -m scripts.evidence_loss.budget_check
```

终局实测从冻结的三份历史快照启动。正式 Builder、一次必要格式修复、一次必要引文纠正、V1 Validator 对两臂执行同一规则。最后一个历史请求的工具菜单为空；模型答卷无法再检索或继续读文献。新的逻辑派发和用户可核对的费用见 [calls.jsonl](calls.jsonl)。

```bash
python scripts/run_evidence_loss_experiment.py terminal --historical ../retrieval-return-count
python scripts/evidence_loss/evaluate.py gate
python -m scripts.evidence_loss.budget_publish --verify
```

付费终局入口读取现有 `OPENAI_API_KEY`，也接受将 `NOVELTY_EVIDENCE_LOSS_ENV_FILE` 指向已配置的本机文件。运行记录按 `replay_id` 支持恢复。输出已落盘的运行会跳过。发生中断时，先对齐调用台账与物理终局记录，避免重复派发。只有预设评估通过时才有条件运行 `python scripts/run_evidence_loss_experiment.py task`。

公开交付包括哈希、结构化卡片、预算、证据判读与离线回归。真实 API 原件和完整读回执所在目录分别为本机实验预算目录和 `outputs/evidence-loss-exact/`。上一轮版本化论文的来源沿用此前材料索引及哈希。评测标签和预先选定的引句只用于结果核查。
