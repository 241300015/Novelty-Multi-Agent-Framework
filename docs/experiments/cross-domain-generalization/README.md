# 17 份原始 PDF 的跨领域复验

P0 通过 [PR #42](https://github.com/241300015/Novelty-Multi-Agent-Framework/pull/42) 合入 `main@625100e9824de16f8d30e14767e8a62fe84196b4`。集成分支只包含已验收的 Planner 路线信息补充和对应测试。见 [P0 验收](P0-VERIFICATION.md) 和 [测试结果](p0-test-summary.txt)。

每个条件从冻结的原始 PDF 开始，调用正式处理器及完整工作流。P1 和 P2 使用官方 Luna，P3 使用实验室 SSH 转发的 `127.0.0.1:8000` 和 `qwen2.5-7b-instruct`。PDF 解析器为 WSL 缓存的 MinerU 3.4.5，PDF 解析阶段共享显存锁，阶段后的推理和检索仍按调度并行。样例、模型和内层额度见 [PDF 核对](pdf-input-audit.md)、[模型预检](model-preflight.json) 和 [冻结参数](frozen-experiment.json)。

正式配置保留 A 策略的三条路线，候选预算和单式深度各为 8。候选发现仅用 arXiv，其他允许的来源按正式规则做身份核验。arXiv 的开始间隔在所有物理进程间共享，连续限流会降低 Luna 外层并发。实验室实际窗口由预检记录，工作流保留正式上下文机制和角色额度。

`assignments.jsonl` 固定 17 个首次 Luna、10 个 Luna 重复和 17 个实验室条件。各自使用独立原件副本、工作目录、账本和运行编号。重复需要独立生成和实时检索。查新目标标签与前作信息用于 [预登记独立复核](EVIDENCE-EVALUATION.md)。公开结果按物理编号、哈希和结构化回执复算。完整论文处理产物、查询、命中排名和模型响应位于 WSL 项目私有的 `outputs/cross-domain`。Luna 成本按回执用量据标准价估算，未知用量保留。[OpenAI Luna 计价与模型说明](https://developers.openai.com/api/docs/models/gpt-6-luna)

## WSL 复现

安装仓库运行依赖，提供与样例审计一致的本地 MinerU 缓存。以下命令在实验工作树根目录执行，各阶段有明确先后顺序。配置文件需含对应的有效凭据。

```sh
export PYTHONPATH=.:backend/src
python -m scripts.cross_domain.schedule run --phase P1 --env-file /path/to/verified-luna.env
python -m scripts.cross_domain.schedule run --phase P2 --env-file /path/to/verified-luna.env
python -m scripts.cross_domain.schedule run --phase P3 --env-file /path/to/laboratory.env
python -m scripts.cross_domain.schedule publish
python -m scripts.cross_domain.report
```

前三条命令发起实际工作流。各阶段按运行记录跳过已完成物理编号。技术恢复需要独立获准、单独登记并保留原始失败回执。报告和复算入口见 [主报告](REPORT.md)。
