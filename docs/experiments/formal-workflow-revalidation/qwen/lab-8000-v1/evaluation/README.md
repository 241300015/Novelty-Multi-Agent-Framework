# 实验室 Qwen 证据复核

本组沿用[冻结评阅规则](../../../evaluation/protocol.json)。同一输入前缀的实验室运行保留独立物理标识。原始程序结果、上下文准入和独立语义判断分别取自[运行回执](../runs.jsonl)、[调用账本](../calls.jsonl)与[主张审计](claim-audit.jsonl)。

在 WSL 实验工作树保有原始证据时，离线复算：

```bash
lab=docs/experiments/formal-workflow-revalidation/qwen/lab-8000-v1
python3 -m scripts.formal_revalidation.evaluate \
  --cells "$lab/cells.jsonl" --runs "$lab/runs.jsonl" --skip-p1 \
  --publication "$lab/evaluation" \
  --private outputs/formal-workflow-revalidation/evaluation/lab-8000-v1 \
  --frozen-root outputs/formal-revalidation/qwen-lab-8000-v1/runs
```

在私有掩蔽目录提交的主张保留稳定键、所读材料和技术比较要素。独立判定只依据绑定到该主张的已读范围。跨组复用要求稳定键、作品、版本、日期、所读文本和精确引文坐标全部一致。上下文准入阻止请求时，统计保留不完整状态及已观察的证据下界。语义意见和证据坐标见[运行指标](metrics.json)与[主张审计](claim-audit.jsonl)。
