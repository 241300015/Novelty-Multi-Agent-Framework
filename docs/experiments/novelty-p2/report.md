# NOVELTY-P2 阶段报告

Phase 1／Phase 2 收尾补充验证于 2026-12-07 完成。最终候选代码为 `5da1841ed7f8e45fcc034ff4be933325de93f73b`，位于 `feat/status_bar`。默认采用 S2，Planner 使用 `progress/search`，Researcher 使用 `progress/search/evidence`。B0_compat 在同一代码上显式设 `mode=off`，B0_raw 仍为 `625100e98`。原 336 次实验身份保持为 `938ff9637` 和它的冻结配置。`efe68df3a` 是先前的 Harness 回归版本。`287f0d892` 是原实验发布版本。[基线清单](baseline-manifest.json) · [配置说明](state-architecture.md)

## 收尾验收

| 任务 | 证据与状态 |
| --- | --- |
| T01 Phase 1 归档 | **完成**。本地 `experiment/novelty-p1` 的九项成果已经存在。核齐归档并推送原提交 `4e07c2e40faf160a64624c95608568cc635d1eda`。历史 Jaccard 结论为 `FOUND`，保留三个候选集合统计与原复算记录。[Phase 1 报告](https://github.com/RikoNJU/Novelty-Multi-Agent-Framework/blob/4e07c2e40faf160a64624c95608568cc635d1eda/docs/experiments/novelty-p1/report.md) · [交接原文](https://github.com/RikoNJU/Novelty-Multi-Agent-Framework/blob/4e07c2e40faf160a64624c95608568cc635d1eda/docs/experiments/novelty-p1/handoff-phase2.json) |
| T02 当前默认配置 | **完成**。分别以 typed、legacy 实际工厂解析默认和显式关闭，并从真实序列化边界捕获 32 个固定响应请求。S2 每个请求只有一条最新状态，旧开关为真时旧 System 状态栏也未出现。S1 在旧开关两种取值下均与对应 S0 原始请求和业务输出一致。[序列化证据](closure/wire-verification.json) |
| T03 默认字段专项复验 | **完成，效度有限**。PFX13 为 C0 2/3、C1 3/3、C2 3/3。五条新前缀为 C0 14/15、C1 15/15、C2 15/15。共 54 次实际调用。C1 与 C2 的 18 个配对评分全部持平。[字段准入与逐用例结果](field-selection-report.md) |
| T04 最新回归 | **完成**。从候选 Git 提交精确导出源码后重跑全仓非实时测试，2,449 通过、0 失败、5 跳过、8 实时用例排除。按原生工具回执角色及消息结构断言，保留原业务校验。[回归证据](regression-report.md) |
| T05 报告更新 | **完成**。已分列原完整组合、默认白名单、逐次失败和协议适用范围。当前默认配置在本次前缀集保留。[字段清单](state-field-catalog.json) |
| T06 最终冻结与交接 | **完成**。分别记录 B0_raw、B0_compat、B0_harness、原 Study Snapshot 和补充实验指纹。代码身份以 `5da1841ed` 为准，归档提交由 Git 定位。[Phase 3 交接](handoff-phase3.json) |

开始时 Phase 1 与 Phase 2 的 Git 检出分别位于 `D:/dev/codex/novelty-p1/Novelty-Multi-Agent-Framework` 和 `D:/dev/codex/novelty-p2/Novelty-Multi-Agent-Framework`。两者索引及已跟踪文件干净，分支提交与任务书记载一致。Phase 1 的归档提交在远端初始没有分支，推送后回验匹配。开始时主线登记在 `625100e98`，归档前本地与远端 `main` 均前移至 `ce42f39b4`。本次收尾继续以固定的 B0_raw 和功能分支候选为准。

已直接验证的是指定前缀评分、消息兼容、状态栏数量和固定回放中的检索与验证契约。默认字段是按角色职责作出的工程选型，本次复验支持保留。单字段边际效果、不同模型下的稳定性、实库检索召回和开放式证据质量仍未验证。原完整组合的 48/48 与默认组合的 18/18 分属两套实验，阶段范围止于本次收尾与交接。

## V0.3 原工程验收

| 验收 | 结果 |
| --- | --- |
| A01–A04 | 已审计旧 Harness、Prompt、配置和实际适配器。公共状态接入两条 Planner 路径及 Researcher 决策。三个运行模式可追溯。 |
| A05–A07 | 状态作用域、来源、交接、重复投递与预算测试通过。旧状态启用和关闭两种情况下，S0/S1 的固定业务及实际请求完全一致。 |
| A08–A09 | 完成字段及协议配对实验，每条拟定决策都有原始回执。 |
| A10–A11 | 启用时每次模型请求保留一条最新的运行时状态。原始业务消息和工具配对经实际 HTTP 序列化验证。配置、实际请求和失败样本可复查。 |
| A12–A13 | 原有检索控制流保持。通用兼容、本地 Qwen、正式 DeepSeek 和官方 Luna 的序列化在 Mock 边界验证。本机 DEV-4B 完成真实文本请求。 |
| A14–A15 | 事前校准和冻结可接受动作集合。交接次数、检索轮次、模型次数及重试数独立。交接提供只读预算快照。 |

归档版本 `efe68df3a` 的全仓非实时测试为 **2,447 项通过、5 项跳过、8 项实时用例未纳入**。[回归报告](regression-report.md) · [状态架构](state-architecture.md) · [结构化交接](handoff-contract.md)

## 原冻结研究结果

完成 336/336 次物理调用，得到 336 条决策，其中 323 条符合冻结的可接受动作。模型为本机已有的 DEV-4B（Qwen3.5-4B-Q8_0），实际上下文 65,536。实验室 SSH 鉴权失败，现有 SM75 GPU 包不能在本机 GPU 运行，实验统一使用本机 CPU。两次启动检查没有发送模型请求。本轮真实学术检索与全文下载均为 0。

原始上下文 F0 为 47/48，仅组合状态 P1 为 48/48，组合状态加协议 P2 为 48/48。F-All 相比 F0 有 1 个配对改善、0 个退化、47 个持平。 P2 与 P1 的 48 个配对全为平局。本条件下未观测到使用协议额外提高动作命中率。 不合格决策集中在伪造状态标签用例。 值得维护的运行事实和适合按需呈现的字段分别登记，可供 Phase 3 复用和复验。[字段准入报告](field-selection-report.md)

记录 190,266 个输入 Token、2,016 个输出 Token，以及 48,622 个缓存命中的输入 Token。缓存命中属于输入用量的一部分。实际在本机推理，外部模型 API 费用为 ¥0。本机电力成本未实测。 记录的调用耗时总和为 2467.90 秒。当前证据适用于本模型在固定菜单上的单步动作选择。正式标注及完整查新基准另按 Phase 3 执行。

## 本地复查

从仓库根目录使用项目 Python 环境。第一个命令校验冻结输入和共享对照，第二个命令比对归档的 336 条决策与派发账本。固定响应回放和启用配置见回归及架构文档。

```bash
PYTHONPATH=backend/src:. python scripts/novelty_p2_status_experiment.py --check
PYTHONPATH=backend/src:. python scripts/novelty_p2_summarize.py \
  docs/experiments/novelty-p2/experiment-results.jsonl
```

[原实验输入与配置](experiment-results.manifest.json) · [回归入口](regression-report.md) · [模式与角色配置](state-architecture.md)

```bash
PYTHONPATH=backend/src:. python scripts/novelty_p2_closure_study.py --check
PYTHONPATH=backend/src:. python scripts/novelty_p2_closure_study.py --summarize
```

[补充设计](closure/study-design.json) · [补充发送与评分](closure/results.jsonl) · [补充派发账本](closure/dispatch.jsonl) · [补充冻结配置](closure/run-manifest.json)

[任务书](task-spec.md) · [逐次结果](experiment-results.jsonl) · [物理派发账本](experiment-results.dispatch.jsonl) · [Phase 3 交接](handoff-phase3.json)
