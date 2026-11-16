# 独立上下文压缩 Agent 最小接入

本轮只在显式启用的 TaskResearcherWorkflow 中压缩历史。默认 `off`；Reader 的职责、业务返回类型和原文校验不变。压缩是有损操作，源绑定及运行检查不能证明科学判断正确。

后续编号实验增加 `context_compressor.memory_protocol="indexed"`，同时选择 `prompt="context_compressor/indexed"`。它给完整原文分片编号，使用逐来源枚举、程序取回引句和增量来源笔记；旧 quotes 协议仍兼容。状态明确区分已回应、已提取未验证笔记和业务分析未认证。自动实验已经读到固定 artifact 末尾，但语义保留检查未通过，仍默认关闭。详见 docs/experiments/20261116_context_compressor/indexed-trial.md。

## 角色与边界

- `agents/context_compressor.py` 是独立、无工具的角色。通过统一 ModelRegistry、ModelCallOptions、PromptLibrary 装配；不读取全局历史，不调用 Reader／检索，不接收路径访问权限。
- `schemas/context_memory.py` 定义逐来源笔记、发现、矛盾、未知和下一步所需信息。原文支持的 fact 必须带引用；judgment 与 unknown 分开。提示词位于版本化的 `prompts/context_compressor/continue.md`。
- `core/context_session.py` 接收业务 Harness 提供的 ContextFrame，管理模型输入视图。prefix 包含系统与原始任务；history 是完整消息事务；suffix 是当前菜单／阶段指令；state、sources、raw_trace 均来自程序。
- ToolCallHarness 只增加一个可选 invocation-local session 参数，继续使用原有工具循环和返回契约。Coordinator 的同步调用可通过 `fixed_client` 做容量检查；测试覆盖这个适配，但生产默认没有接入其压缩。

## 读取与处理边界

读取返回不等于主 Agent 已处理。只有主模型成功回应后，session 才推进 `processed_end`；该标记准确表示“已送入主模型且获得回应”，**不保证完成语义分析**。最近尚未回应的原文继续完整保留。native assistant/tool 事务必须完整，不能切开调用与结果；text_choices 按既有普通 assistant/user 消息保留。

压缩器收到原始任务、完整可压缩片段、此前记忆、程序生成的来源索引和当前状态。source_ref 由 Harness 分配，模型不能重写 work/read/artifact ID、哈希、游标或预算。每个来源有一条笔记；格式覆盖不等于语义覆盖。模型选择的短引句必须在对应可信 read.text 中逐字出现，程序据原文切片生成 original_excerpts。同一 read 内有多个精确匹配时保留全部 matching_ranges，并标记多处出现，不让模型猜位置；跨来源绑定仍由 source_ref 确定。摘要中的解释文字不能作为引文，后续 EvidenceCardBuilder 仍对完整 read_results 校验。

## 容量、原子切换和失败

`OpenAICompatibleChatClient.prepare_request/measure_request/ameasure_request` 复用最终序列化和 ContextAdmission。测量不产生 START、不发生成、不扣生成调用预算；系统消息、工具 schema、模板和输出预留按现有计数器实际行为计量。vLLM 的 response_format 是解码约束，不擅自换算成输入 token。

每次主请求前检查完整视图。manual 指定请求轮次；auto 比较完整请求总 token 与配置阈值。压缩器的独立请求也先计量并检查安全余量。即使主请求不安全，只要没有能安全压缩的已回应片段，就受控停止；不把同一超长请求转发给压缩器。阈值须按模型和任务开销设置，默认 21,000 仅用于本轮 32K 模型验证，不是跨模型的最优值。

附带请求指纹约束的调用不会因传输失败自动进入其他模型配置；跨模型需要新的测量与运行决策。未接入的原有调用保持既有 fallback 行为。

压缩后同时校验结构、来源覆盖、引句、可信绑定、完整视图窗口和记忆增量 token。目标记忆预算不排除当前状态的窗口成本。验证候选先落盘，提交成功后切换；原文和完整 trace 不删改。最终生成再次检查冻结 payload 指纹和安全余量，防止测量后改变 options／工具。计数不可用、格式／引用错误、超时、写入失败或预算不足均停止，不在会话内自动重试。稳定错误码为 `model.context.compression_stopped`，不会标成无证据。

## 持久化与恢复

每次 invocation 使用唯一的 `output_root/context-sessions/<uuid>/`，与 debug 开关无关。不可变版本记录保存完整消息、原始 trace、来源正文与映射、状态和预算、计量、主模型／压缩器独立用量；active.json 原子指向当前版本。压缩前、候选验证、提交、主模型回应、失败、最终 trace 和任务结果均有记录。

`ContextSession.restore(directory, scope=..., compressor=...)` 核验版本、哈希、scope 并恢复原输入视图、processed_end、预算快照与计数。scope 不符或内容损坏拒绝恢复。已停止的 session 不自动重试。该接口恢复的是输入管理状态；业务 Harness 的跨进程自动续跑尚未实现。回放脚本以已保存的真实响应和工具观察重建原阶段／游标／预算，严格比较前缀 payload 后继续，这与重新领取业务预算不同。

## 配置与启用

`context_compressor` 与 researcher、reviewer 等角色同级，使用配置分片 `config/agents/context_compressor.example.json`。环境覆盖为 `NOVELTY_CONTEXT_COMPRESSOR_MODEL`。新旧配置构建入口均传递策略和角色，选中提示词纳入启动快照。

```json
{
  "researcher": {
    "harness": {
      "compression": {
        "mode": "auto",
        "trigger_total_tokens": 21000,
        "target_memory_tokens": 6000,
        "safety_margin": 1024,
        "max_compactions": 6,
        "timeout_seconds": 180.0
      }
    }
  },
  "models": {
    "local-qwen2.5-7b": {
      "context_admission": {
        "mode": "enforce",
        "counter": "vllm",
        "vllm_tools_mode": "v0_8_5_kwargs",
        "on_unavailable": "reject"
      }
    }
  }
}
```

手动实验将 mode 改为 manual 并设置 `manual_turns`。不要更改主模型的 max_tokens 或 Reader 预算来制造通过。压缩调用不增加业务模型轮次／工具／阅读额度，仍受现有运行级模型总调用预算约束；session 分别记录两类调用的 tokens、次数、耗时和未知用量。

## 尚未覆盖及迁移顺序

1. Researcher source-binding 分支的 ResearchCardHarness：它按 Work 单独构卡、程序 BoundQuote 绑定、自动全文续读，与本轮 main 长历史链不同。后续应显式适配该阶段，保留选项授权与来源绑定；不能把 422 选项单请求超限说成本轮已解决。
2. Reviewer card／summary：提供各自原始证据 ledger、pending 阅读和可信预算；保留其独立循环与返回类型。验证恢复与阅读主动早停的语义差异，再考虑开启压缩。
3. Coordinator supplement／synthesize：同步固定请求容量适配已测试；压缩大批输入前须定义可分割业务单元，不能摘要替代 Reviewer 权威裁定。
4. Planner、Extractor、旧 NoveltyResearchAgent、报告重试及其他模型入口：目前保持原行为，需要分别定义安全处理边界与完整请求预算。
5. 正式跨进程续跑需把业务 policy/counters 与 session 的提交协议统一；当前恢复点可审计和恢复输入视图，但不是整个 workflow 的自动恢复承诺。

短摘要 no_evidence、Reviewer 主动早停及引文候选集合膨胀属于独立问题。实验结果应分别验收窗口、可追溯性和卡片／关键证据质量。
