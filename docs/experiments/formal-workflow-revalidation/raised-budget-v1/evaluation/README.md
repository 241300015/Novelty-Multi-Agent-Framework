# Reviewer 预算补测证据复核

补测沿用[冻结评阅规则](../../evaluation/protocol.json)及[原实验的主张复核方式](../../evaluation/README.md)。本目录的运行与主张使用补测物理标识。每条补测单元在[补测清单](../cells.jsonl)中链接原预算的物理运行和输入指纹。两侧均完整结束时可计算独立证据的配对变化。预算、传输等技术中止保留原状态和可核验的局部进展。

在 WSL 独立工作树内保有原始回执时，可复算：

```bash
high=docs/experiments/formal-workflow-revalidation/raised-budget-v1
python3 -m scripts.formal_revalidation.evaluate \
  --cells "$high/cells.jsonl" --runs "$high/runs.jsonl" --skip-p1 \
  --frozen-root outputs/formal-revalidation/raised-budget-v1 \
  --publication "$high/evaluation" \
  --private outputs/formal-workflow-revalidation/evaluation/raised-budget-v1
```

[metrics.json](metrics.json) 在每次运行的 `stages` 中记录实际 Reviewer 配置，以及超出原单卡 14 次模型、12 次 Reader 和 96,000 字符预算的已观测用量。每张卡的原文坐标、版本、截止日及独立语义意见留档在 [claim-audit.jsonl](claim-audit.jsonl)。模型重新生成仍会带来实际阅读和选引变化。运行恢复和真实使用额外预算是不同观测。
