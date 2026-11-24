# Planner 开发集榜单

按逐题平均的核心文献 Recall@20 排名，分数相同时比较 MRR@20，两项相同则并列。
MRR 取每题首篇核心文献名次倒数的平均值，未命中计 0。表中每行对应一次完整运行。
标注版本（规范化 JSON 的 SHA-256 前 12 位）为 `643fa9ae325f`。

## 评测条件 1

检索通道 `arxiv-web`，每题最多 8 次查询、0 篇全文，每式保留 8 篇，网页每页 25 篇。
日期过滤 `arxiv_v1_before_utc_cutoff_day`，库内排序 `-announced_date_first`，合并方式 `round_robin_by_strategy`。

| 名次 | Planner · 模型 | 核心 Recall@20 | MRR@20 | dev-01 首篇核心 | dev-02 首篇核心 | 候选总数 | 查询总数 | 记录（UTC 日期） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | v1（三档，含策略恢复） · gpt-6-luna | 0.0% | 0.000 | 未命中 | 未命中 | 0 | 6 | [2026-11-24](runs/dev/2026-11-24-luna.json) |
| 1 | v1（三档，含策略恢复） · qwen2.5-7b-instruct | 0.0% | 0.000 | 未命中 | 未命中 | 4 | 6 | [2026-11-24](runs/dev/2026-11-24-qwen.json) |
| 1 | 独立检索路线 v1 · gpt-6-luna | 0.0% | 0.000 | 未命中 | 未命中 | 25 | 6 | [2026-11-24](runs/dev/20261124T030352820727Z-openai-gpt6-luna-routes.json) |
| 1 | 独立检索路线 v1 · qwen2.5-7b-instruct | 0.0% | 0.000 | 未命中 | 未命中 | 17 | 6 | [2026-11-24](runs/dev/20261124T030419926163Z-local-workflow-routes.json) |
| 1 | 独立检索路线 v2 · gpt-6-luna | 0.0% | 0.000 | 未命中 | 未命中 | 28 | 6 | [2026-11-24](runs/dev/20261124T034314380696Z-openai-gpt6-luna-routes.json) |
| 1 | 独立检索路线 v2 · gpt-6-luna | 0.0% | 0.000 | 未命中 | 未命中 | 26 | 6 | [2026-11-24](runs/dev/20261124T060419342396Z-openai-gpt6-luna-routes.json) |
