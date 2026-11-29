# Researcher 上下文热点证据（2026-11-02）

后续决定：用户已要求[封存通用上下文压缩 Agent 设计](archive/20261102_generic_context_compression_design.md)。本文的局部策略作为后续讨论依据，尚未实施。

本轮只读解析既有运行、源码与测试，未调用模型或网络，未实现压缩。现有证据支持先处理各阶段的上下文构造，暂不新增通用压缩 Agent。以下原始文件位于被 Git 忽略的 `outputs/`；引用数字是历史实测或本轮离线计数，不是新实验效果。

## 最强历史证据：单篇制卡已经超过窗口

原始请求：`outputs/researcher-investigation-20261102/runs/0003/MF2033k6lC/runtime/run-149c76a3657649a6aa07a0f1d24844da/llm_calls/0037_local-qwen2.5-7b.json`。

- `:15`、`:20`、`:38`、`:41`：vLLM `/tokenize` 历史测量输入 **35,327 token**，输出预留 **4,096**，总量 **39,423 > 32,768**。输入本身也已超出窗口；仅减少输出预留不能解决。
- `:12`、`:59`、`:678`、`:681`：`chat_transport_invoked=false`，仅 **2 条消息**，NP-2 / T-1，阶段 **research_card**。这是单篇材料组装过大；不能归因为本次调用携带了很多轮对话。准入拦截成功不等于制卡任务成功。
- 同目录上级 `stages/0019_research_card/meta.json:5` 保留 `CONTEXT_LIMIT_EXCEEDED`；`:7` 明确阶段，调用链为 `ResearchCardHarness._work -> acomplete -> _complete_once`。
- 本轮用 Python 标准库解析上述 `request_payload.messages`：system **645 字符**、user **100,501 字符**。user 的 `quotation_options` 有 **422 个选项**，`json.dumps(..., ensure_ascii=False)` 后 **99,661 字符**，原文文本合计 **68,450 字符**；角色为 420 个 extracted_text、2 个 abstract。候选为 *SDT-GNN: Streaming-based Distributed Training Framework for Graph Neural Networks*。同 stage 的 `input.json:1` 有对应 422 个 option 的 read_id/hash/区间映射，分属六次读取。
- `response_format` 同法序列化另有 **16,300 字符**。这是请求结构体积，不是额外已测 token；历史测量的 `template_fields` 没有列 `response_format`，不能把 schema 字符直接换算并加到 35,327 上。

这些材料可作为以后固定请求回放的基线；原运行本身含真实检索，不能把整个运行称为受控固定材料 A/B。

## 当前代码解释与测试契约

`backend/src/novelty_agent_framework/core/research_card_harness.py:26` 仅将单片限制为 800 字符；`:87` 按 namespace/work 分组，`:111` 将该 work 的所有合格原文片段纳入选项。`:50` 将所有 option ID 放入 schema enum；`:169`–`:187` 将全部选项一次放入两条消息。**按 work 隔离解决串源，但没有限制单篇的总上下文。** `:112` 的 BoundQuote 及 `:228`–`:233` 的程序绑定引文应保留。

相关离线测试的含义：

- `tests/test_research_card_harness.py:34`–`:42` 验证 options 与 schema enum 一致；`:55`–`:67` 验证跨 work 隔离、两条消息及原文定位。`:207` 验证单片有界且不丢非空白原文。它们没有证明长单篇能装进窗口。
- `tests/test_context_admission.py:82`–`:100` 使用历史数字的 mock 精确计数器，证明超界在传输前拒绝；不是重新 tokenize 历史请求。
- `tests/test_context_projection.py:134`–`:147` 明确断言重复 Reader 重放仍增长完整 tool history。`:248` 的测试证明投影后的最终请求仍受准入控制，不能把 runtime state projection 当压缩。
- `tests/test_research_stage_consistency.py:198` 验证 guided 路径推迟制卡，不产生空的集体制卡请求。

`backend/src/novelty_agent_framework/core/tool_call_harness.py:991` 会回放 trace 中所有初始/assistant/tool 消息，构成其他长轨迹的风险；但 guided 路径的全文续读由 `workflows/research_reading_policy.py:359`–`:364` 自动推进，不要求模型逐段决策。不能据此断言每个全文块都再次进入 guided 动作选择模型。

`backend/src/novelty_agent_framework/workflows/research_task.py:312`–`:332` 的 legacy `_correct_rejected_cards` 把全部 `reader_results` 放进纠正请求，是独立热点；guided 单篇制卡的临时纠正在 `research_card_harness.py:194`–`:222`，保留原单篇材料后追加错误反馈，仍需预算。

## 建议范围（尚未实现）

1. 保留公共精确准入：`backend/env/context_admission.py:117` 比较输入与输出预留之和和有效窗口。准入负责阻止无效请求；阶段逻辑负责减载与继续处理，不能把拒绝当恢复。
2. 首先修改单篇制卡：按完整请求 token 预算分批分析/选择原文，保留 BoundQuote、稳定原文定位、已分析/未分析的覆盖账本。末次合并也必须有界，只携带保留的证据与必要上下文，避免再次汇总所有候选 ID 和全文。选项文本、schema、纠正反馈与输出预留均纳入目标服务的实际请求预算。
3. guided 阶段采用各自的模型视图：检索看候选与进度，获取看当前候选，制卡看当前 work/批次；完整 trace 原样保存。自动续读继续由程序控制，不额外调用模型决定。跨源停止策略必须保留未处理候选、已处理进度和停止原因，不能通过丢掉候选来满足预算。
4. 纠正按来源和批次限制，保留已通过的其他来源成果；legacy 全量 reader_results 单独治理。不能用摘要替换可引用原文，也不能把未读/未分析范围记为已覆盖。

目前没有证据证明通用压缩 Agent 的净收益，也没有完成上述策略的效果对照；这份材料只确定实施优先级与需要保持的证据契约。

验证记录（主代理执行）：`/home/lya3106643285/miniconda3/envs/Novelty/bin/python -m pytest tests/test_research_card_harness.py tests/test_research_reading_policy.py tests/test_context_projection.py tests/test_context_admission.py -q`，113 项中 112 通过、1 失败。失败为 `tests/test_context_projection.py:92` 的 `test_projection_replaces_one_state_without_touching_original_history`，两次独立运行的消息等值比较出现生成的 receipt/call/invocation ID 差异；未修复、未重跑，不能宣称全套通过。仅离线测试，无真实模型/网络调用。
