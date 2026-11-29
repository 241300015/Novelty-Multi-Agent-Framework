# 反馈调度实验复现

[主报告](REPORT.md) · [预算与逐案例结果](results/tables.md) · [上轮 E/F/G 决策审计](audit.md) · [冻结协议](protocol.json)

在 Ubuntu WSL 的项目 Python 环境中运行。原始输入来自实验提交 `7892cacb7` 的工作树。该提交包含前两轮全部实验及用于编译检索式的生产代码。若需要重建，可从含此提交的仓库创建独立只读使用的历史工作树 `git worktree add --detach /tmp/novelty-feedback-source 7892cacb7`。在本目录执行：

```bash
export archive_root=/tmp/novelty-feedback-source/docs/experiments
python replay.py --archive-root "$archive_root"
python audit_legacy.py "$archive_root/planner-query-execution-strategies"
python trigger_probes.py --archive-root "$archive_root"
python summarize.py "$archive_root"
python tables.py
```

运行器按请求参数、检索短语及截止日定位历史真实网页。收据路径相对 `$archive_root`，详见 `source-index.json`；相同路径前缀、同一缓存键的 `.html.gz` 文件保存原始页面。除本目录的派生结果外，重放无需写入原始档案。核查真实空页时读取其 HTML 的 H1。缺失收据会使命令失败，网络错误和解析错误不会进入放宽分支。全部命令均可脱网执行。

`traces.jsonl` 每行是一条自然停止轨迹。按 queries 数组的前 k 项获取限额 k 的实测前缀；组位置从 0 开始。历史源耗时包含限速、真实检索和解析时间，当前回放未发生模型或 Provider 请求。上轮运行期鉴权失败保留在历史 F 模型记录；规划 token 统计取实际生成响应。固定对照只接受合法 B 规划，系统对照包含规划中止；多数策略复用同一份 B 规划，两种分母不能合并。

- `results/prefix-runs.jsonl` 包含每次启动在限额 1–12 和自然停止时的候选排名、成本和覆盖。`results/query-increments.jsonl` 记录每次追加查询的边际贡献；`results/aggregates.jsonl` 汇总模型、案例和策略。
- `results/displacement.jsonl` 保存榜单挤出情况，`results/h2-matched-cost.jsonl` 在每次启动上逐一匹配反馈策略的实际查询消耗。
- `trigger-probes.json` 记录 42 条三组主式的独立干预测试。在三条主式都执行完后，一次只追加一条候选配对，首选前两组。另保存探索性检查，将固定无条件查询序列中每个有后续同路线配对的位置分别视为一次机会。二者的条件不同，单步新增收益可在多次启动中重复。
- `audit-legacy.json` 保存上一轮 72 次 E/F/G 启动的原调度和额外调用审计。其源轨迹和 FB 实验对同一既有草稿的投影可重合。`verification.json` 核对五种已有策略两个预算的 240 个启动视图，包括逐式 URL 参数对应的缓存键序列和前 20 名的 IDs。
