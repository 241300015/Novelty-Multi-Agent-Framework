# 单卡 Reviewer：Harness 绑定判断选项（2026-11-15）

已实现并通过身份绑定与编译验证；真实模型的科学判断仍有错误，不能把协议通过当作内容验收通过。

## 实现与边界

- `core/reviewer_judgments.py` 新增模型输出契约与绑定编译器。Harness 按当前参考 Work × 目标技术特征生成固定 `comparison_1` 等槽位，每个槽位只允许本组判断选项。
- 模型选择 `judgment_choice`、`basis_choice`、`attribution_choice`、`evidence_choices`，填写理由；另填写整卡材料说明及其证据。模型不再填写 Work、特征、卡片、证据真实 ID 或关系枚举。
- 四种关系分别为披露、部分披露、明确不符、无法判断。菜单明确“未提及不算不符”。作者方法明确指参考文献作者，综述介绍的他人方法另设归属选项。
- 编译器检查槽位完整性、当前调用选项身份、文献绑定、证据同源，以及非 unknown 必须有证据。unknown 使用 insufficient 依据，可无证据。非 unknown 不使用 insufficient 依据。
- 阅读阶段保持原菜单契约；最终输出和格式修复共享新的 strict schema。审计事件同时保存模型原始选择、菜单、绑定和编译结果。
- 持久化 `ReviewerSupportDraft` / `ReviewerSupportReview` 未改。Harness 机械回填身份并聚合已选证据与模型理由到现有 `highly_relevant_works`；这一步不新增科学评判或新颖性裁定。旧数据可继续读取；新协议需要重新运行单卡评审，重渲染旧报告不会产生新选择。
- 点级汇总、Coordinator、Renderer 不增加模型调用。没有实现独立审查 Agent，也没有宣称解决 unknown 升级或文献展示编号缺失。

生产改动集中于上述新模块、`agents/reviewer_card.py`、`workflows/reviewer_reading_policy.py`、`prompts/reviewer/review_support.md`。保留工作区之前的 Researcher 输入剔除和实验材料。

## 真实实验条件

沿用上一轮 HTML 实验的同一张参考卡、原始摘要证据、已保存 HTML、模型和读取预算，重新执行真实单卡流程，不强制阅读决策。

- 目标：NP-1，GSAERU 的 F1 固定规模图映射、F2 图自编码器节点表征、F3 重构误差训练。
- 参考文献：*A Comprehensive Survey on Graph Summarization with Graph Neural Networks*，arXiv 2302.06114v3。
- Work：`wrk_3341f9be3e3f75887b9da472`；卡片：`card_d78acc7cf4192918effd4d37`。
- 本地 `qwen2.5-7b-instruct`，temperature 0，max_tokens 8192；14 次模型调用上限、12 次工具调用上限、96,000 字符读取预算。
- 保存的 HTML 文本 130,510 字符；文本 SHA-256：`d7fdc0c1152bc7342b838de8a61a61fe6f5454c2a77ece22e56b82e6c4e861c3`。
- 提示词和最终输出协议有意改变；不是严格的单变量措辞实验。输入用户消息、模型参数、预算与 HTML 一致的断言已通过。运行期间后端代码哈希不变。
- 没有付费 API、没有重新联网检索。此次验证是完整单卡流程，不是 Researcher → 点级 Reviewer → Coordinator → 报告的完整工作流；没有新报告。

运行脚本：`scripts/run_reviewer_bound_judgments_live.py --output <新的输出目录>`。使用仓库 Novelty Python 环境；脚本依赖已有 HTML 和冻结的历史 checkpoint，不是通用 benchmark。

## 两次尝试都保留

第一次用平铺列表承载判断，模型进行了 8 次调用，读取正文 4 × 8,000 字符。最终把同一个 F1 部分披露选项填了三次，理由却分别解释 F1/F2/F3。Harness 正确拒绝了重复、缺失绑定，未接受任何特征判断。运行目录：`outputs/reviewer-bound-judgments-live-20261115`。这不是 API 错误。

随后把列表改成固定槽位对象，每个槽位的 JSON Schema 枚举只允许该文献、该特征的选项。第二次完整运行仍为 8 次调用、4 次读取；结果成功编译为 reviewed。运行目录：`outputs/reviewer-bound-judgments-live-20261115-r2`。

共 16 次本地真实模型调用。失败尝试不作为成功样本计入。

## 第二次结果核查

读取范围为 `[0, 32000)`，停在 IV-A 的 LSTM 相关内容；没有读完全文，也未进入 GAE 主体章节。结束时仍剩 64,000 字符和 8 次工具预算，属于模型选择停止。实际最后请求使用 14,769 prompt tokens，输出 557 tokens，成功返回；本次没有上下文溢出报错。

三个槽位均引用 `e00000001_5`，Harness 解析为 `rev_ev_526ef7247446295a4669805f`，对应正文 `[16000, 24000)`。该段涉及图投影/嵌入、图总结演进、GNN 概述，末尾进入 IV-A。归属均选 `related_work`。

| 特征 | 上次旧协议 HTML 结果 | 本次固定槽位结果 | 人工核查 |
| --- | --- | --- | --- |
| F1 | supported，引用两个摘要片段，归属 author_method | contradicted，引用正文，归属 related_work | **不通过**：理由是“未详细描述……因此无法确认”，没有给出明确不符的依据，不足以支持 contradicted |
| F2 | unknown，无引用 | unknown，引用上述正文 | 保留未知；不能把这一局部阅读结论扩展为全文没有自编码器方法 |
| F3 | unknown，无引用 | unknown，引用上述正文 | 同上；没有读到 GAE 主体章节 |

材料说明这次围绕参考综述的披露范围展开，没有再把目标论文 GSAERU 的贡献直接当作参考文献贡献。但说明中的“该文献未能明确披露”仍应限定为已读材料，不能解释成整篇文献的否定判断。

因此：身份与技术特征绑定、证据解析、方法归属的协议执行已验证；**语义正确性仍未通过，尤其是 F1 的关系选择与理由冲突**。Harness 没有把该选择自动改成 unknown，也没有按关键词代替模型作科学裁定。下一步应单独决定如何处理这种选择与理由冲突，以及如何促使模型在必要时定向阅读相关章节。

## 可核查材料

- [contract-and-selection.json](contract-and-selection.json)：实际系统提示词、完整判断菜单、最终 strict schema、模型原始选择、绑定表、编译后的三项判断及 token 用量。
- [results.json](results.json)：两次尝试的结果，不覆盖失败样本。
- [audit.json](audit.json)：实际 8 个请求 schema 的递归 strict 检查；4 个读取片段与保存文本及哈希一致；引用同 Work；3 个选择分别绑定正确 Work/特征；编译不改关系和理由。明确记录语义核查不通过。
- 原始完整消息、响应、事件、阅读凭证保留于上述 `outputs/.../fulltext/` 目录；这些运行目录按现有规则不纳入 Git。

## 离线验证

定向 Reviewer、点级交接和工作流测试：205 项通过，包括多文献多特征、四种关系、无原文/空列表、缺证据拒绝、错文献/错特征/跨调用选项拒绝、跳过阅读、实际读取、格式修复和领域模型兼容。

扩大回归去重后 **309 项通过、3 项跳过**（旧实验原文归档未随仓库分发）。其中常规回归 306 项通过，报告资源 7 项通过，重叠 4 项；定向 205 项属于其中的子集，不叠加计数。报告资源测试曾在沙箱内阻塞于 `TestClient.__enter__`，中断后在沙箱外同代码运行 7 项全部通过。详见 [运行命令](test-commands.txt)、[定向测试日志](tests-targeted.log)、[回归日志](tests-regression.log)、[报告资源日志](tests-report-resources.log)。`git diff --check` 通过。真实 OpenAI 后端未验证；完整查新工作流未重跑。语义错误已保留，不通过篡改实验输出消除。
