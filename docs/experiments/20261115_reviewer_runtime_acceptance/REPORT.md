# 当前 Reviewer 运行校准与分层验收

续测状态：用户要求继续后，已修复 R1 并完成真实恢复、下游集成及完整工作流。见[续测记录](../20261115_reviewer_runtime_continuation/REPORT.md)。以下保留首次执行时的失败现场与结论。

日期：2026-11-15。**已完成校准、离线回归、九场景本地运行；真实总结恢复未通过，按阶段门槛暂停后续真实链路。** 不是整套流程验收通过。

本轮没有修改生产代码、提示词、领域模型、输出 Schema 或模型选择。对冻结时全部 backend 文件重新计算哈希，均保持一致。质量问题 Q1–Q4 继续登记，不处理。

## 冻结和校准

工作树 `Novelty-Multi-Agent-Framework-reviewer-rebuild`，分支 `refactor/reviewer-rebuild-from-main`。
运行目录 `outputs/reviewer-runtime-acceptance-20261115/` 的 `baseline/` 保存 HEAD、Git 状态、已有 diff、371 个源码/测试文件快照和哈希，以及本地模型配置；包含未提交的新实现，不只记录 commit。

实际调用链已核对：

| 环节 | 当前实现与交接 |
| --- | --- |
| 单卡 | `review_controlled_card` → `ReviewerReadingPolicy` 菜单 → `CardJudgmentDraft` → `ReviewerJudgments.compile` → 兼容的单卡结果 |
| Reader | Harness 管理授权与偏移，实际读取结果进入本卡证据账本；保存全文不等于已读 |
| 点级 | `summarize_reviews` → `ReviewerSummaryPolicy` 选择采用/复核/放弃 → `ReviewerSummaryNarrative` → Harness 复制已采用判断 |
| 定向复核 | 仅回看单卡已选留存证据，不产生新的来源读取 |
| 报告 | Gate A → Coordinator 叙述及绑定 → Gate B → 持久化 → 默认/简洁 Renderer |

本轮仅调整测试工具：

1. `test_novelty_point_reviewer.py` 的旧提示原句断言改为当前原句，未回改提示。
2. `run_reviewer_controlled_local.py` 将正文是否被选择读取移到 `coverage`，不强制模型读取；增加阶段及 Reader 调用统计。实际本轮正文场景确实读取了正文。
3. 新增 `run_reviewer_runtime_downstream.py`，调用生产下游节点，使用真实冻结上游材料；已通过输入预检，**模型执行部分尚未验收**。

## A：离线

首次：386 通过、1 失败、3 跳过。失败是上述旧提示措辞断言。
适配测试后复验：**387 通过、3 跳过**。跳过均因旧 Reviewer 实验原文归档未随仓库分发。

命令：

```bash
/home/lya3106643285/miniconda3/envs/Novelty/bin/python -m pytest tests/test_reviewer*.py tests/test_*reviewer.py tests/test_report*.py tests/test_validator_review_boundary.py -m 'not live' -ra --tb=short
```

报告资源 TestClient 在沙箱外执行，避免已知沙箱阻塞。日志分别保留为 [初次](offline-initial.log) 和 [复验](offline-final.log)，不隐藏初次失败。

## B：真实本地模型

固定 `http://127.0.0.1:8000/v1` / `qwen2.5-7b-instruct`，无云端 fallback。材料为通过生产 ReferenceStore 保存的合成材料，不冒充真实论文或人工金标。

九场景共 **38 次模型调用**，约 76.38 秒，全部运行检查通过：

| 场景 | 结果 | 实际覆盖 |
| --- | --- | --- |
| 已有充分材料 | 完成 | 无 Reader 调用 |
| 正文可读 | 完成 | 读取正文一次，读后重评 |
| 未知特征 | 完成 | 无 Reader 调用，保留 unknown |
| 正文文件缺失 | 完成 | 一次失败读取观察；未登记不存在的正文证据 |
| 模型预算不足 | 预期中断 | 已读正文保留，状态 budget_exhausted，不冒充完成 |
| 四卡并发 | 四张均完成 | 各读正文一次，卡片归属和持久化凭证检查通过 |

程序预设关系匹配仅 1/3，单列为质量观察，不作运行门槛；本轮未改提示或为改善这个数重跑。

### 总结故障注入与恢复：失败

在新的合成单卡完成后，注入一次发送前 TimeoutError。首次总结失败已持久化。恢复成功载入同版本 checkpoint，没有重新评审单卡或读取来源，原始卡片与 checkpoint 字节保持不变。

随后真实模型选择采用单卡，最终返回：

```json
{"status":"reviewed","verdict":null,"confidence":0.5}
```

`verdict_reason` 和补证请求说明证据不足。系统将实际校验错误交给一次格式修复，模型仍保留 `reviewed + null`。最后按 `model.output.schema_invalid` / `technical_error` 收尾，恢复状态为 failed。没有自动改为 insufficient_evidence，也没有编造 verdict。

这不是 checkpoint 读取失败，也不是科学判断好坏；是结构化输出与领域完成条件不一致的运行失败。

**R1 定位：**

- `schemas/reviewer_handoff.py:ReviewerSummaryNarrative` 接受 `reviewed` 与可空 verdict 的组合，发送 schema 没有表达它们的联动要求。
- `ReviewerSummaryPolicy.assemble` 组装 `ReviewerSummaryDraft` 时，领域校验要求 reviewed 同时具备非空 verdict、verdict_reason、confidence，因此拒绝。
- 对已捕获响应进行纯离线重放：前者接受，后者拒绝。修复请求确实包含该校验错误，并未遗漏错误反馈；模型一次修复未解决。
- 校验器拒绝非法结果这一保护机制通过；**有效总结恢复未通过**。两者不能混为整体成功。

恢复场景实际 6 次本地调用：单卡 3 次，恢复后的点级选择、最终叙述、格式修复各 1 次。注入的发送前错误不计为真实模型请求。详见 [离线重放与原始选择](recovery-contract-diagnosis.json)。没有再次抽样或修改提示。

## C 与 D：尚未完成

C 仅完成输入准备和预检，0 次模型调用。来源为 `outputs/reviewer-full-20261109/runs/0001`：NP-1 两张卡、NP-2 三张卡、NP-3 无卡，共 3 点/5 卡。已核对 4 份历史 checkpoint 的来源快照，通过 Card 本地完整性校验，材料复制到独立输出目录。未复用旧总结为本轮结果，未触碰源目录。

由于 B 的真实总结恢复运行门槛未满足，C 下游真实调用与 D 完整工作流均未启动。本轮没有新查新报告，不能以输入预检通过代替下游验证。

后续应先决定如何对齐点级叙述输出契约和领域完成条件，保持 strict 模式及不自动改判的边界，完成离线及一次有编号的真实复验，再继续 C、D。科学质量问题仍留待独立处理。

## 数量与产物

总计 **44 次本地真实调用**，135,110 输入 tokens，5,472 输出 tokens，付费调用 0。没有外部检索请求。没有推送、部署或修改其他工作树。

- [结果总表](results.json)：阶段状态、九场景运行检查与覆盖、恢复失败、后续未执行项。
- [链路校准](calibration.json)。
- 完整消息与响应：`outputs/reviewer-runtime-acceptance-20261115/local-nine/calls/` 和 `local-recovery/calls/`。
- 故障注入、恢复及原始 checkpoint：同目录 `local-recovery/`。
- 下游准备：同目录 `downstream-preflight/`，包含冻结输入、来源哈希与有效配置；模型调用数为零。

运行状态、真实分支覆盖、科学质量分别登记；没有因质量问题篡改运行结果，也没有把真实恢复失败划为质量问题后忽略。
