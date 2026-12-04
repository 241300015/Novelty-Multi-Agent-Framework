# 双查新点旧链回放

从项目根目录运行 `python -m pytest tests/test_agent_legacy_replay.py -q`。需要保留本次产物时，把 `TMPDIR` 指向本工作树内一个新的空目录。测试在 pytest 临时目录的每个用例下生成以下材料。

| 文件 | 可核对的内容 |
|---|---|
| `outputs/wire-01.json` 至 `wire-25.json` | 测试在 HTTP 边界另存的合成请求正文，不含认证头。与生产日志开关独立 |
| `outputs/.startup/*/` | 实际工作流装配所用的配置、角色模板、源码和依赖快照 |
| `outputs/legacy-paper/point_extraction_trace.json` | 首次读选项未获签发而被拒绝，第二次选择有效。消耗两次模型决策，仅执行一次论文读取 |
| `outputs/legacy-paper/research-runs/{NP-1,NP-2}/T-1/attempt-1.json` | 两个同名任务的三条真实执行路线、来源、已读摘要、片段选项、绑定和结束结果 |
| `outputs/legacy-paper/references/list.json` | 通过来源记录 ID 取回合成摘要，可核对内容摘要值和字符区间 |
| `outputs/legacy-paper/report.json`、`integrity/` | 单卡判断、点级采纳和引用闭包，两个发布检查均应通过 |
| `outputs/legacy-paper/runtime/<run>/events.jsonl` | 开启新索引时生成。开启详细记录且获准留存时可逐条还原合成请求。关闭详细记录时仍核对次数和用量 |

`input.json` 是完全合成的 PaperInput 和材料，文献标识只在夹具内有效。`replay.json` 冻结旧提交、25 条响应、每次请求和完整业务结果的 SHA-256。使用正式 `build_standard_full_workflow` 入口，替换模型 HTTP、检索服务和全文 HTTP，关闭外部元数据核验。提点、独立复核、三路线规划、Reader、Builder、Validator、两级 Reviewer、报告组装与落盘均执行项目代码。固定单并发、一轮任务、英文检索和点级审核日期 2026-12-04。模拟每次模型用量为输入 10、输出 2，合计 250 和 50，费用未知。两次全文 HTTP 预留与六次离线搜索分开核算。

原始提交 `625100e9824de16f8d30e14767e8a62fe84196b4` 可复制本测试与同目录夹具后运行 `-k off`，只验证旧接口。已在该提交导出的源码、Python 3.11 和 Pydantic 2.13 环境独立核对。新索引开启与关闭、旧详细记录开启与关闭共四种组合，共用同一组冻结值。若测试报告请求变化，先对照旧源码复跑的同序号请求及依赖版本。模板、参数顺序、序列化和 schema 变化都可能影响散列。

## 比较规则

原始工作流在详细记录开启时使用运行 ID 标记论文快照，关闭时使用 `input-<快照 ID>`。测试分别验证这个关联、论文内容及索引和原件散列。比较时把这些动态引用、临时路径和本轮选项随机部分映射到稳定标识。同一标识在后续请求、响应和结果中必须复用。选项类别、序号、业务 ID、材料指纹和报告引用保持原值。获准重放时，还直接逐字节比较该次运行重建的请求与 HTTP 发出的正文。

本夹具验证可重复的旧链行为。它不评估真实文献覆盖、端点能力、收费标准、并发时序或跨进程继续执行。
