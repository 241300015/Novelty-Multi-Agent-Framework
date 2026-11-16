# Researcher Spec 复核

审查对象：`refactor/researcher-source-binding`，HEAD `832f9a9aac0a4aa4fa4d3c7945e230156b8969f3`。全分支差异 `git diff 7ff63dd061db0470cd15462e85d20ae3af40c180...832f9a9aac0a4aa4fa4d3c7945e230156b8969f3`；来源绑定新增功能单独以 `git diff f60436e2..832f9a9a` 核对。以下路径除本报告外均相对于 `/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher`。

## 需求来源及可信边界

1. `docs/issues/09_Researcher生成质量与定点复现.md:7-17` 是本次绑定契约的已提交说明：逐 Work 独立生成；程序恢复原文、身份、位置；失败保留其他成功；正常/预算/恢复共用入口。该文档声称“按用户确认”，但本次可读的三个旧聊天均从“恢复本分支的开发上下文”开始，不包含10月27日的首次实现授权原话。因此把它作为仓库契约，不伪称已找到最初用户批准。
2. `docs/data_flow.md:272-288` 给出可直接验收的正式契约，同时明确“单篇隔离与原文绑定…不保证模型选段充分、解释正确或比较准确”；`guided_reading=false` 是保留的兼容基线。`docs/runtime/harness_legacy_inventory.md` 同样划定 ACTIVE/COMPATIBILITY。
3. 旧聊天 `01a19866-1687-71c2-915a-a5547e7c251c`，用户 turn `01a19845-3b21-7210-94a7-f5df6b096064` 原话：“使用当前分支重跑完整实验，将产物保存到持久目录，并分析选段、技术比较和无证据理由。不要修改代码。”这是明确的质量调查要求，不能偷换为已经批准增加自动语义裁判。
4. 同聊天用户 turn `01a19865-3c73-7993-afea-49fee389194f`：“我们逐项问题研究，并且只处理reasercher部分的，因为其他部分由其他分支负责”。后续压缩/分批方案被本轮用户明确排除，不作为阻塞。

## 验收矩阵

| 要求 | 判断 | 实现/证据 |
|---|---|---|
| 每 Work 独立上下文、仅当前选项、禁止自由 quote/identity | 已实现 | `core/research_card_harness.py:79-122,169-222`；`schemas/research_tools.py:223-258`；已有测试覆盖跨 Work/跨调用和纠错隔离 |
| 原文与精确位置由程序恢复 | 已实现 | `core/research_card_harness.py:227-237`；`tools/evidence_card_builder.py:319-342`；不靠模型复写 |
| 正常/预算/指定读取恢复共用入口 | 已实现 | `workflows/research_task.py:174-185,203-208,279-313`；`tests/test_research_card_harness.py:248-263,303-315` |
| 单篇失败保留其他成果；预算后续 not_run | 已实现 | `core/research_card_harness.py:131-164`；对应测试 `:117-138,190-197` |
| 无证据具体理由、技术归属正确 | 质量验收不通过 | 下列真实结果存在错误；结构契约会接受，不能声称整体质量完成 |
| 输出截断自动续写 | 不列为本次绑定实现缺项 | `docs/data_flow.md:283-284` 明确“当前没有实现续写恢复”；代码 `core/research_card_harness.py:203-204` 保留截断失败事实 |
| 其他 Agent 重构 | 既有分阶段提交，不算来源绑定扩展 | 绑定提交隔离差异不包含 Reviewer/Planner/Coordinator 重构 |

## 两类实际质量失败

**技术归属矛盾。** 提示 `prompts/research/card_selection.md:6,10` 要求区分 comparison_target 与当前文献，并比较两者。真实运行 `outputs/researcher-investigation-20261102/runs/0003/MF2033k6lC/research-runs/NP-1/T-1/attempt-1.json:1103` 却把贪婪粗化及 EDI 归给待评论文；同一卡 `:1107` 又归给当前 EDI 文献。这是可直接核对的内部矛盾，不依赖假设相关论文应该成卡。原始响应同文件 `:1616`，任务仍为 completed。引文绑定正确不等于该技术比较正确。

**无证据标准过窄。** 提示 `prompts/research/card_selection.md:12-14` 要求未知项保持未知、提供具体理由。NP-1 上述文件 `:1709` 以未提及 GSAERU 实现或直接性能比较为排除 HERALD 的理由；NP-2 对应 `attempt-1.json:4292` 以没有 DSGNN 描述排除 ABC。候选论文无需提及待评估论文名称才能提供技术比较。这里只能判定理由不足，不能直接裁定这两篇必须成卡。`schemas/research_tools.py:252-257` 只检查非空及互斥，`core/research_card_harness.py:223-225` 直接记录 no_evidence；这是质量验收缺口，不凭空要求 schema 自动判断语义。

结论：本轴未发现可单独确证的新绑定契约硬缺项或超范围功能；现有来源支持“绑定机制已落地、Researcher 的整体生成质量尚未通过验收”，不支持“除上下文之外正式完整完成”。本次只读代码、原始结果及聊天；未调用模型、未修改业务代码，未独立重复主代理正在运行的回归。
