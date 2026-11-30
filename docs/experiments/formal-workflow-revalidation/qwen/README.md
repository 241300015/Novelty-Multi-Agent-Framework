# P3 Qwen 模型敏感性验证

名义登记 12，物理登记 12，已有 2 条运行终态记录。物理状态为 unrun 10、provider_failure 2。

- [逐运行表](runs.csv) 保留名义分组、独立证据结果、计量和回执字段。
- [逐作品阶段表](work-stages.csv) 在物理运行内去重，保留候选位置和已观测的阅读、建卡、核验、采纳记录。
- [调用账本](../calls.jsonl) 提供各次实际派发和用量。
- [基准前作阶段表](benchmark-coverage.csv) 使用原有 ViT、LoRA 基准标签，记录冻结池、K、阅读、制卡、核验及终审各环节。
- [逐运行配对](comparisons.csv) 区分等价输入、完整配对、技术未完成与复核欠缺。
- [冻结清单](../frozen-manifest.json) 说明已归档的候选排序、原件修订与缺件，本阶段的发现及论文材料均来自该固定范围。
- [实验室 8000](lab-8000-v1/) 是现行模型对照。
- 当前目录运行表保留原工作站条件。[工作站预检](../QWEN-PREFLIGHT.md) · [中断与归档](compatibility-v1/STOPPED.md)
