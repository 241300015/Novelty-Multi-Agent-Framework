# P1 真实完整工作流

名义登记 2，物理登记 4，已有 4 条运行终态记录。物理状态为 failed 3、completed 1。

- [逐运行表](runs.csv) 保留名义分组、独立证据结果、计量和回执字段。
- [逐作品阶段表](work-stages.csv) 在物理运行内去重，保留候选位置和已观测的阅读、建卡、核验、采纳记录。
- [调用账本](../calls.jsonl) 提供各次实际派发和用量。
- [运行和故障记录](RUNBOOK.md) 保存四个已注册的物理运行编号和恢复原因。
- [样例注册](../p1-inputs.json) 保存完整 PaperInput 及其原始文件指纹。
- [正式运行配置](luna-profile.json) 记录模型、Provider 和各类预算范围。
- [结论与引用审计](../evaluation/claim-audit.jsonl) 按运行编号关联，引用范围和素材版本由本机正式产物中的回执重放。
