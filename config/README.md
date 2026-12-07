# 可复现实验配置

## 按角色试用标准 Agent

部署和角色可以分别选择。`--profile` 指定模型部署，`--agent-profile` 选择 [Researcher](profiles/agent-researcher.json)、[全部标准角色](profiles/agent-standard.json)、[追加状态](profiles/agent-status.json)或[整理历史](profiles/agent-compression.json)。未指定标准模式的角色仍走旧流程。先用 [预检脚本](../scripts/inspect_config.py)核对实际入口和环境覆盖。配置顺序、回退与部署限制见[运行说明](../docs/agent-refactor/operation.md)。

## 默认部署

默认使用 `profiles/local-workflow.json`：五个查新角色、标题提取及通用客户端首先调用本地 Qwen。模型选用顺序固定为 **本地 → 硅基流动 → 私人 DeepSeek 账户**。本地服务地址为 `http://127.0.0.1:8000/v1`；无鉴权服务使用 `LOCAL_VLLM_API_KEY=local`，有鉴权时填写实际本地密钥。

连接失败、传输超时、缺少凭据、鉴权/额度限制或服务端错误触发下一档切换询问。网页任务显示“允许切换”和“拒绝并中断”，命令行显示 `[y/N]`；只有明确允许才会向下一服务发送论文内容。同一任务对同一目标的同意可复用，私人账户仍需另一次同意；拒绝后中断任务。无人值守入口无法确认时中断，绝不因等待或缺少输入而自动同意。格式错误、上下文拒绝、预算耗尽不会触发付费切换。运行级预算与取消仍有效。

硅基流动使用 `profiles/cloud-workflow.json` / `SILICONFLOW_API_KEY`，私人账户使用下述配置。显式 profile、角色环境覆盖及 CLI override 仍表示主动选择对应起始模型；正常使用保留本地默认配置。模型各自读取 `api_key_env`，不会借用其他账户的通用密钥。

默认 PDF 使用本地 MinerU，关闭硅基流动 OCR 兜底（`ocr_fallback_enabled=false`），因为现有本地 Qwen 没有声明视觉能力；需要云端 OCR 时显式选择云端 profile 或启用该开关。模型切换只替换文本调用，不会把图片发送给不支持视觉的模型。历史专用厂商探针、live 测试与冻结实验仍显式指定其被测模型，不属于默认工作流。

私人 DeepSeek 官方凭据使用 `profiles/private-cloud-workflow.json` 和 `DEEPSEEK_API_KEY`，端点为 `https://api.deepseek.com`。该部署的工具调用、auto/none 和 JSON 输出已用合成消息验证，记录见 `docs/experiments/20261010_web_retirement/official-capabilities.json`。两个显式云端 profile 均启用硅基流动 PDF OCR；PaperInput 入口不调用 PDF 解析与 OCR。

正式入口通过 `load_application_config` 解析、`preflight_config` 校验和 `prepare_startup` 保存启动快照。配置优先级为schema默认→配置分片→profile→支持的环境覆盖→显式override/CLI；对象合并，数组整体替换。实际值与字段来源、选用Prompt、源码内容、依赖声明及输入一起保存。

正式默认配置启用本轮五部分机制：Extractor 持久化阅读与生成／审核 Harness、Researcher
受控阅读与纯选项交互（`guided_reading=true`、`text_choices=true`、`research/choice_only`）、
Planner 三路线规划与派发门控、Coordinator 按触发码独立补检，以及 Renderer 输入版本门控。
Researcher 的分轮预算随受控阅读启用；运行级预算保持原上限。
`load_config()` 的兼容配置转换也传递这两个开关。

`local-baseline`、`remote-baseline`、`local-reader-reuse`、`local-harness-guarded` 和
`local-harness-closure` 是历史实验 profile，显式保留原生工具循环。后两者的 checkpoint
与受控阅读不兼容；配置加载时拒绝同时开启。要在新实验中使用默认机制，应不选这些历史
profile，或显式设置两个开关、`research/choice_only` 提示词及 `enable_evidence_checkpoint=false`。

`profiles/local-harness-closure.json` 演示本轮闭环开关：保守查新点去重、Reader重用、Builder checkpoint、机械状态投影和精确context准入；单轮单并发，最多40模型调用、12次物理数据库请求，只启用arXiv，Provider自动回退列表为空。它是实验配置，不代表已验证小模型科研效果，也不代表获得新的外部检索授权。

只读检查，不调用模型或数据库：

```bash
PYTHONPATH=backend/src:. python scripts/inspect_config.py \
  --profile config/profiles/local-harness-closure.json \
  --isolated-config --entrypoint paper_input --output /tmp/novelty-config.json
```

示例本地模型读取 `LOCAL_VLLM_API_KEY`。对确实未启用鉴权的本地服务，可明确设置 `LOCAL_VLLM_API_KEY=local` 作为客户端占位；开启鉴权的服务应提供其真实密钥环境变量。端点默认 `http://127.0.0.1:8000/v1`。不要将占位值当成服务授权验证。PDF入口还需检查实际processing角色；PaperInput入口不调用PDF处理器。

主要新增开关：

| 路径 | 默认 | 作用 |
| --- | --- | --- |
| point_extractor.harness.enabled | true | 唯一提取路径；只接受 true，旧流程及 prompt_names/conservative_dedup 已移除 |
| researcher.harness.guided_reading | true | 按阶段读取、检索策略递减与分轮预算 |
| researcher.harness.text_choices | true | 动态选项契约，模型选择编号、程序执行工具 |
| researcher.harness.reuse_reader_results | false | 相同可信材料范围重用与EOF约束 |
| researcher.harness.enable_evidence_checkpoint | false | 暂存Builder验证通过的局部卡，最终Validator/Reviewer仍独立执行 |
| researcher.harness.runtime_state_projection | false | 每次调用显示当前任务、预算、读取、Provider和checkpoint事实；不压缩原文 |
| models.<alias>.context_admission.mode | off | observe/enforce；精确计数器不可用时按on_unavailable显式处理 |
| project.workflow.recovery_provider_order | [] | 仅在已启用且已预检的来源间按顺序恢复，不自动启用Provider |
| project.processing.ocr_fallback_enabled | false | 本地默认关闭云端OCR；显式云端profile启用 |

改变模型能力需要该部署的明确声明，未知tool_calling/json_object/vision不会自动推断为支持。Context计数器示例针对本地vLLM 0.8.5协议；其他服务需选择正确计数方式，不能仅改窗口数字。

`remote-baseline.json`、`local-baseline.json`、`local-reader-reuse.json` 和 `local-harness-guarded.json` 保留原实验条件。新实验使用新运行目录，不覆盖旧报告/配置/源码快照。配置冻结可以复现客户端条件，不保证远端模型或Provider随机结果一致。详细依据及恢复接口见 [本轮配置报告](../docs/experiments/20260927_harness_config_closure/configuration.md)、[恢复报告](../docs/experiments/20260927_harness_config_closure/recovery.md)和[Reviewer恢复说明](../docs/experiments/20260927_harness_config_closure/reviewer_recovery.md)。

arXiv 默认使用现有网页检索通道（`search_transport: "web"`），PaperInput/Web 启动时的参考文献初始化也读取同一份 Provider 配置。需要 API 时，显式设置 `researcher.tools.database_search.providers.arxiv.search_transport` 为 `"api"`。已有参考文献缓存继续复用。

### Planner 三路线

正式配置的 `search_planner.strategy_mode` 默认为 `independent_routes`。每个初始或补检任务用一次模型调用生成直接前作、相似机制和相似效果三条路线，英文任务在同一次调用中转换术语。编译器将每条路线的一个或两个概念组用 AND 连接，组内候选短语用 OR 连接。三条路线在同一检索轮次进入每个被选中的来源，受现有请求和候选预算约束。

`routes_prompt` 设置三路线提示词。格式无效、返回语言无效和模型调用失败会进入工作流现有的规划失败处理。已持久化的三档 `SearchPlan` 继续可读。复跑主线历史配置可显式设置 `strategy_mode: "legacy_tiers"`，同时使用原 `prompt`、`max_attempts` 和 `limits`。配置了旧自定义 `prompt` 的 profile 默认沿用三档契约。实验分支中的版本化计划和成绩可在 `experiment/planner-independent-routes` 复核。

### 运行级模型和时间预算

单任务和 PaperInput 工作流都可在 `project.runtime_debug` 下设置以下正数。默认留空，关闭调试文件仍会执行已配置的限额。

| 字段 | 约束 |
| --- | --- |
| `max_run_model_tokens` | 所有角色、修复、摘要和重试共享的输入与输出 token 总数，取整数 |
| `max_run_model_cost_rmb` | 按项目价格表计量的人民币上限，可用十进制字符串 |
| `max_run_seconds` | 从创建运行管理器开始计时，角色另有更短时限时以较早者为准 |

设置 token 或费用限额后，每次发送都需要精确输入计数或显式配置的文本估计上界，以及明确的输出上限。运行管理器在同一把锁下预留两项额度。收到有效用量后按请求编号结算，推理 token 已含在输出内。只知道总数时可更新 token 余额，费用仍按预留值占用。取消、超时和缺失用量不会自动退回额度。确认未发送才释放全部预留，迟到回执沿用原编号。

费用按请求开始时 `llm_pricing_path` 价表的有效费率计算。缺少价格时拒绝发送。Web 服务的 `NOVELTY_RUN_MODEL_BUDGET_RMB` 和管理器的人民币限额只能启用一个。实际账单取决于提供方。若回执显示用量越过声明上界，运行管理器记录异常并阻止后续模型派发。

发布前会再核对受限维度，最后一次综合也要通过。用量越界、互相矛盾或仍待结算时，正式报告不能发布。仅限制 token 时，有效总数即可结算。限制费用时还需输入和输出明细。轨迹中的 `run.finished` 分别记录待核对的调用、写入数量及发布阻断原因。

这些限额覆盖活动管理器内的调用。PDF 预处理和工作流启动前的参考文献初始化在其范围之外。到期后停止新派发，已发送的请求可能继续执行。启用任一限额时，跨进程恢复无法核实原余额，因而不能同时开启 `public_resume_ttl_seconds`。可从启动审计、状态栏和启用记录时的运行摘要检查限额及余额。

### Researcher 的分轮预算

开启 `researcher.harness.guided_reading` 后，三路线使用一个轮次。选择旧三档规划时，Harness 按 Planner 的原始策略依次执行最多三轮：保留全部策略、移除 strict、再移除 medium。每轮独立使用 `harness.per_tool_limits` 中各工具的调用额度。例如 `database_search: 8` 表示每轮最多 8 次调用，三轮合计最多 24 次，不再共用 8 次；Reader 等工具使用同样的分轮计数规则。没有有效策略的轮次不会创建，也不会领取额度。

摘要读取和全文获取计入文献所属的轮次。停止检索后集中阅读正文时，仍扣除各正文原轮次的 Reader 额度，不会把所有正文都算到第三轮。失败的工具执行也扣额度；同轮额度用尽后仍按既有机制结束探索并收尾，不能借用其他轮次的额度。

为避免任务总额度继续把三轮截成一轮，Harness 的模型轮次、总工具调用次数、总读取字符数上限按实际可执行轮数扩大。例如三轮时，基础配置的 28 个模型轮次、24 次工具调用、192000 个读取字符，对应任务上限为 84、72、576000。这些是任务级总上限；各工具仍另外受每轮次数约束。补检恢复指令只获得一轮额度；未启用 guided reading 的旧入口维持原任务级语义。运行级的模型调用、物理数据库请求、截止时间等硬限制保持有效，不会自动放大。

“篇数”与“工具调用次数”是不同预算。历史字段 `tools.database_search.candidate_limit_per_task` 实际一直限制每次检索返回的候选篇数：设为 8 时三轮最多可返回 24 篇候选，重复文献不会因此变成不同文献。一次 `database_search` 调用可以返回多篇候选，而后续获取全文也会使用该工具的调用次数；若要每轮检索一次并分别获取 8 篇全文，`database_search` 每轮调用额度至少应为 9。Provider 内部各检索式及回退共用本次检索额度，不额外创建 Harness 轮次。

调用轨迹的 `research_round:N` 标记和预算状态的 `remaining_per_tool_by_round` 记录每轮计数，便于核对实际消耗。
# Reviewer 单卡受控阅读

Reviewer 默认 `controlled_reading=true`，单卡使用 `support_prompt=reviewer/review_support`，
输出材料支撑性，不输出点级 verdict/confidence。原 `prompt` 和 `controlled_reading=false` 的旧路径保留。
原有步骤、工具、字符和时间预算继续生效；新路径的格式修复也计入 `max_steps`。
流程、兼容范围与双模式差异见 [双模式与标准 Agent 架构](../docs/agent/architecture-and-harness.md)。
