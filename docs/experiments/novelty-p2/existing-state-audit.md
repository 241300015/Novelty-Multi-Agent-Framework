# 原有状态、模型请求与基线审计

## 已验证的代码身份

本地 `main` 和 `origin/main` 均为 `625100e9824de16f8d30e14767e8a62fe84196b4`。原工作区在 `feat/runtime-reasoning-trace@f2817df56`，有既有未提交改动。Phase 2 独立从已核实的 `main` 创建。审计基线源码使用 Git 对象，旧测试在同提交的干净 `feat/frontend` 副本内执行。配置和已选模板在新工作区写代码前冻结，见 [基线清单](baseline-manifest.json)。

默认拆分配置与无环境覆盖的 `local-workflow` 生效哈希为 `ea1b0ff40b602dab33cd522e288331ad429cb6a8e7506d49ad66f3710e337e01`。Researcher 默认 guided/Text Choices，旧投影和 Reader replay 关闭。`local-harness-closure` 使用 native、Reader replay、Evidence Checkpoint 和旧投影，配置哈希为 `1dadcb1576cb08dc426983ca65bba9e484a8628832fb2bf1fe5862b8b4f42e1b`。两者默认 Planner 和 Researcher 都使用 `local-qwen2.5-7b` 别名。Phase 2 研究模型另有执行清单。

## 旧状态行为

以下源码路径相对 `backend/src/novelty_agent_framework/`，行号基于 S0。配置解析顺序是 Schema、拆分文件、Profile、环境及显式覆盖。旧 `runtime_state_projection` 经 typed 和 legacy 两个 factory 入口传入，默认关闭，`config/profiles/local-harness-closure.json:23` 显式打开。见 `config/loader.py:33–106,236–249`、`config/schemas.py:65–86`、`config/factory.py:453–490,734–753`。

旧 Harness 对每次 Invocation 初始化 trace、局部计数和重用缓存。每次模型调用前遍历 trace 生成状态，向原 System 后面插入一条动态 System。旧开关关闭时，根据 Reader replay 与预算配置在原 System 拼入 Reader/Budget 提示。预算终态的 native 请求先补全 assistant/tool 配对，再发工具关闭的收尾请求。见 `core/tool_call_harness.py:158–188,200–248,250–353,991–1123`。

旧 Reader 投影使用命名空间、artifact、哈希、区间和 EOF，只能确认具体制品覆盖。旧 Provider 投影使用观察及执行摘要区分失败、部分、未执行、确认零候选与重用。Checkpoint 只确认构建器阶段的 durable ACK。Reader replay 不扣新的调用／阅读额度。数据库 replay 保留现行逻辑工具额度行为，原 Provider 调用与证据仅重用。旧投影没有跨角色交接、递增业务状态版本或独立投影事件。见 `core/tool_call_harness.py:482–500,526–546,679–788,998–1123`。

## 实际角色入口

- 默认 Planner 是 `IndependentSearchPlannerAgent`，走一次请求、校验三路线草案并绑定 SearchPlan。legacy_tiers 有自己的请求、传输重试、定向修复和修复限制。统一入口 `plan/aplan` 最终进入相应实现。已有恢复计划可直接复用，该路径没有 Planner 模型请求。见 `config/factory.py:181–217,619–634`、`agents/independent_search_planner.py:17–66`、`agents/search_planner.py:126–361`、`workflows/novelty.py:488–534`。
- Researcher guided 的 Text Choices 和 native tool 模式都通过 ToolCallHarness。探索结束后 guided 另进 ResearchCardHarness。native 格式修复、引文纠正、允许的工具关闭收尾均可能发独立模型请求。Checkpoint 和 recovery 使用受限 registry。见 `workflows/research_task.py:119–194,216–363`、`core/research_card_harness.py:244–275`。
- 原有交接是 Coordinator 的 ResearchTask、Planner 的 SearchPlan，以及 Researcher 的 TaskResearchRequest。现有数据模型校验点、任务、计划、恢复和证据归属。Graph 按点及任务 fan-out，流程未提供结构化交接 ID 和版本。见 `schemas/research.py:25–46,139–171`、`workflows/novelty.py:455–631`。

## 实际客户端与 Prompt

配置别名都经 `ModelRegistry.client_for` 使用 `OpenAICompatibleChatClient` 的 Chat Completions 序列化。正式 DeepSeek URL 转换 thinking 参数。官方 OpenAI URL 加 `gpt-6-luna` 转换 token 名称和 strict schema；消息列表继续沿用共同序列化器。vLLM 上下文计量与真实聊天请求使用相同序列化输入。项目当前没有独立 Gemini、Anthropic 或 Responses API 适配器。见 `backend/env/model_client.py:308–431,444–607,643–696,741–779`，以及 `backend/env/luna_chat.py:11–19,62–93`。

静态来源含 Planner routes/plan 和 Researcher guided_exploration、native_tool_loop、card_selection。运行时还追加预定 schema、选项、修复反馈和工具观察。启动快照固定输入、模板和配置，typed factory 从快照加载。实际展开请求见 `llm_calls/*.json#request_payload`，超尺寸载荷由 Runtime Debug 的 blob 引用回查。见 `backend/env/prompt_library.py:87–137`、`config/experiment.py:64–162,328–471`、`config/factory.py:589–594`、`core/runtime_artifacts.py:508–628,1270–1286`。

S0 旧回归在隔离网络命名空间中执行，13 模块 **263 通过**。第一次执行因子进程缺 `PYTHONPATH` 失败一项，补齐源码路径后整组通过。运行环境与配置指纹见 [基线清单](baseline-manifest.json)。Phase 1 的 `4e07c2e40` 已发布到 `experiment/novelty-p1`。其交接记录历史查询和读取分歧、请求身份及候选排序缺口，为本阶段维护来源、材料层级和可读前缀提供证据。[Phase 1 交接](https://github.com/RikoNJU/Novelty-Multi-Agent-Framework/blob/4e07c2e40faf160a64624c95608568cc635d1eda/docs/experiments/novelty-p1/handoff-phase2.json)
