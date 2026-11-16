# 编号引用与增量记忆试验（2026-11-16）

本轮响应用户同意的可靠性改进方案，在原工作树及分支继续实现。结论是：**编号约束改善了引用格式和来源绑定，自动实验进一步读完固定的存储正文；科学信息保留没有改善，仍不能启用为默认方案。** 原报告的实验与统计保持独立，本报告记录后续新增工作。

## 已实现

- 新增 `core/indexed_memory.py`：按来源完整分割原文，片段不超过 360 字符，保留原有空白、标点及全部文本；在压缩器的历史视图中插入编号，不额外复制一份正文。
- `source_ref:pN` 由程序生成；每个来源的合法编号单独进入 JSON schema 枚举。压缩器选择编号，程序从原文取回引句，继续经过原文及容量校验。编号不能跨来源；原始 trace 和 Reader 不改动。
- 新增 IndexedMemory 契约及 `context_compressor/indexed` 版本化提示词。记录片段内容／方法、条件、结果、局限和未知。至少一条内容事实必填，其余栏目可以未知；不强迫填写实验结果或业务结论。
- 新增来源的记录由程序合并；旧来源的 `details` 原样保留，模型不能重新生成覆盖旧笔记。当前没有旧笔记纠错／替代协议，因此这也可能保留错误笔记，是明确限制。
- 模型视图的可信状态分别标记 `delivery`、`reading_note=extracted_unverified/not_recorded`、`business_analysis=not_certified`。笔记提取、成功回应都不被认证为业务分析完成。
- 新增逐来源保留审查脚本与 11 项固定检查，覆盖方法数量、实验数值、相同预算、反例和性能代价。它检查绑定来源中的线索，不是通用语义评分器；实际含义仍需人工核对。
- 配置增加 `context_compressor.memory_protocol`，默认仍为 `quotes`；实验明确选 `indexed`。总压缩开关依旧 off，不迁移其他 Agent。

修改已有的 schemas/context_memory.py、agents/context_compressor.py、core/context_session.py、config/schemas.py、config/factory.py 及回放脚本；新增 core/indexed_memory.py、prompts/context_compressor/indexed.md、tests/test_indexed_memory.py 和本轮审查材料。实际分支仍为 feat/context-management-tools，HEAD 7ff63dd，未推送、合并或提交。

## 有界实验结果

沿用原 Qwen2.5-7B 主模型和压缩模型、32,768 窗口、4,096 输出预留、1,024 安全余量、6,000 记忆预算、最多 6 次压缩。主模型温度、48 轮／30 工具／192,000 读取字符等业务预算不变。使用同一完整材料副本，重放前 19 个请求并确认 payload 完全一致，再真实生成。

| 运行 | 提示词 | 主／压缩调用 | 输入／输出 tokens | 墙钟秒 | 结果 |
|---|---|---:|---:|---:|---|
| indexed-manual-01 | indexed v1 | 0／1 | 25,680／500 | 20.352 | 全部事实栏 null，仅写“未详细讨论动态图”，拒绝提交 |
| indexed-manual-02 | indexed v2 | 0／1 | 25,790／498 | 20.306 | 强调来源事实与目标相关性分开后，仍全空，拒绝 |
| indexed-manual-03 | indexed v3 | 0／1 | 25,821／744 | 26.274 | 将已有最低非空要求写入 schema 后生成笔记，但编号含展示括号，拒绝 |
| indexed-manual-04 | indexed v4 | 4／2 | 135,269／986 | 64.444 | 逐来源编号枚举，两次提交成功，越过原失败点；第 24 请求余量不足停止 |
| indexed-auto-01 | indexed v4 | 5／6 | 216,751／5,388 | 190.046 | 五次提交成功，正文读到 100,000；第六次输出不完整，拒绝，未产卡 |

前两次失败也暴露了接口设计问题：schema 允许全部 null，而运行时拒绝全空。v3 将最低内容记录要求前移到 schema。v3 的括号问题则由 v4 的逐来源严格枚举解决，没有模糊匹配原文，也未事后改写模型输出来宣称成功。

manual-04 主模型峰值输入 24,226（加输出预留 28,322）；压缩器峰值 25,853（加预留及余量 30,973）。auto-01 主模型峰值输入 21,883（加预留 25,979）；压缩器峰值 25,854（加预留及余量 30,974）。所有实际生成请求均通过精确窗口及余量检查。

auto-01 的第六次压缩输入 20,437，输出耗尽 4,096 tokens：模型写出部分 source_notes 后持续输出空白，缺少完整对象和 next_information，最终 JSON EOF 解析失败。没有补写缺失字段、没有无限重试、没有覆盖第五次提交的视图。属于输出可靠性失败，不是输入超窗。

全部新增试验共 **20 次生成（主 9、压缩 11）**，输入 **429,311**、输出 **8,116**，合计 **437,427 tokens**；均有 provider usage，记录模型耗时 **310.561 秒**。这些是本轮新增成本，不含前一轮的 254,244 个已知 tokens 及其一次未知用量超时。

分角色看 auto-01：主模型 99,778／55 tokens、27.754 秒；压缩器 116,973／5,333 tokens、157.694 秒。压缩成本高于主模型续读成本，不能声称节省总成本。固定点 v4 比旧 v5 固定点的墙钟时间短，但输入 tokens 增加、质量检查更差，不能只取时间指标宣称改进。

## 三层验收

1. **窗口和执行：有进展。** 自动触发五次成功提交，越过原第 23 请求，读取完整的 100,000 字符存储正文；8 摘要仍为 12,101 字符，共 15 次 read_results、112,101 字符。正文 `[96000,100000)` 已由工具返回，尚未得到主模型成功回应。原 artifact 仍为 content_extent=partial，不代表完整原论文已读完。
2. **原始资料和绑定：检查通过。** 原材料、复制材料、原模型／工具 trace 哈希不变；已有读取记录与原文保留；所有提交引句可回到原 read.text；增量合并没有改写旧来源 details；失败保留旧视图及原文尾部。原工作树用户资料的保留检查见 indexed-preservation.json。
3. **科学信息与卡片：未通过。** 所有新试验仍为 0 卡片、0 evidence。内容栏目具备结构不等于内容被正确填写。

固定的 11 项检查对旧 manual-07 命中 1/11，对新 manual-04 的两次提交以及 auto-01 的五次提交均为 **0/11**；“笔记文字”和“所选绑定原文摘录”分别计数，结果一致。该数字是本组关键条件／反例检查的命中数，不能解释为全文信息全部丢失或通用准确率。

人工检查发现：

- 模型倾向为每个来源选择 p0、p1，在长片段中甚至仅选不完整的开头句。合法编号解决了拼写／跨来源问题，没有解决选择是否有意义。
- r5 笔记写 HERALD，但绑定的是图凝缩定义和已有方法假设，摘录本身没有说明 HERALD 的具体机制。
- r7 笔记写两阶段传播方法，但绑定的是推荐系统规模挑战的开头句，不直接支持这条方法描述。
- r9 笔记写图摘要概念，绑定的原文只有 `ries of this method.`，不足以支撑笔记。
- 相同存储预算、CMG+PPR 数值、AURORA 的反例、推荐系统收益与耗时取舍等仍缺失；条件、结果和局限栏目通常全部 null。
- 原样保留旧笔记避免了再次摘要造成的漂移，也原样保留了第一轮的遗漏和错误。语义审核应发生在保护旧笔记之前。

本轮没有修改 Researcher 为“每次继续读前必须提交业务阅读笔记”的新协议。已经补充可信状态的区分，但仍不能把主模型选择继续读取等同于实际分析完成。这一业务协议适配、语义支持检查、旧笔记显式纠错以及完整跨进程业务恢复仍未实现。

## 回归和复现

**209 项相关回归通过，5.84 秒**，见 indexed-regression.xml；初次接口检查另有 67 项通过。新增测试覆盖完整原文分片与注释往返、逐来源枚举、非法来源编号拒绝、空笔记拒绝、旧笔记禁止覆盖、连续两次增量合并、最新未回应正文保留及未认证分析标记。git diff --check 通过。

编号方案为显式实验路径，配置必须同时选择：

```json
{"context_compressor": {
  "memory_protocol": "indexed",
  "prompt": "context_compressor/indexed"
}}
```

实际运行命令如下，已存在的输出目录不可复用，重跑应改目录名：

```bash
PYTHONPATH=backend/src:. /home/lya3106643285/miniconda3/envs/Novelty/bin/python -B scripts/replay_researcher_context.py --source-run /home/lya3106643285/projects/Novelty-Multi-Agent-Framework-reviewer-rebuild/outputs/reviewer-downstream-validation-20261116/full-runs/0002 --output outputs/context-compressor-20261116/indexed-manual-04 --mode manual --memory-protocol indexed --generate
PYTHONPATH=backend/src:. /home/lya3106643285/miniconda3/envs/Novelty/bin/python -B scripts/replay_researcher_context.py --source-run /home/lya3106643285/projects/Novelty-Multi-Agent-Framework-reviewer-rebuild/outputs/reviewer-downstream-validation-20261116/full-runs/0002 --output outputs/context-compressor-20261116/indexed-auto-01 --mode auto --memory-protocol indexed --generate
/home/lya3106643285/miniconda3/envs/Novelty/bin/python -B docs/experiments/20261116_context_compressor/indexed_retention_audit.py outputs/context-compressor-20261116/manual-07 outputs/context-compressor-20261116/indexed-manual-04 outputs/context-compressor-20261116/indexed-auto-01 --output docs/experiments/20261116_context_compressor/indexed-retention.json
PYTHONPATH=backend/src:. /home/lya3106643285/miniconda3/envs/Novelty/bin/python -B -m pytest tests/test_indexed_memory.py tests/test_context_compression.py tests/test_context_admission.py tests/test_tool_call_harness.py tests/test_harness_decision_schema.py tests/test_research_reading_policy.py tests/test_task_researcher_workflow.py tests/test_experiment_config.py tests/test_configuration_startup.py tests/test_agent_prompts.py tests/test_operation_prompt_config.py tests/test_coordinator_json_robustness.py -o addopts='' -q --disable-warnings --tb=short
```

完整请求、输出、快照、token 和状态在 outputs/context-compressor-20261116/indexed-*；小型汇总及提交记忆见 indexed-case-audit.json，保留检查见 indexed-retention.json。提示词版本和代码哈希分别记录在每次 replay-manifest.json。

后续优先项是检验“摘录是否支持笔记”及关键条件覆盖，并对长历史中的编号选择做独立诊断；随后才考虑分批提取或业务阅读笔记协议。单来源短输入可以用于定位问题，但不能拿它替代全量长链验收。当前实验不支持把编号方案推广为默认压缩策略。
