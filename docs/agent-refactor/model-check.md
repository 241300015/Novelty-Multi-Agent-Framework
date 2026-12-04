# 本地 Chat 部署核验

2026-12-04，北京时间。使用 WSL 的 Novelty 环境和本分支的 `OpenAICompatibleChatClient`，只发合成短消息。探针直连所选端点，不进入换模链。GPT 结果由[实施记录](README.md)单独跟踪。

## 当次结果

17:27 的 DEV-4B 通过下表的检查。17:29 复测时第三次请求连接中断，随后健康检查也被重置。两份记录都保留。再次运行工作流前应复测连通性。

| 项目 | 观测与适用范围 |
|---|---|
| 部署身份 | WSL 本地端口 8000 的 `/v1/models` 当时只列出 DEV-4B。服务与配置的窗口均为 65536。未做满窗口压力测试。 |
| 版本 | `/props` 与响应指纹显示 `b0-unknown`，无法确定具体构建、权重修订和解析器版本。模板 UTF-8 文本 SHA-256 为 `7f0e529032c25183bcd66c7f238da2d377f43be754a94e2725a58c4e16d2ed67`。 |
| 两次依赖读取 | `tool_choice=auto`。第一次结果给出随机页键，第二次调用参数与键相等，最终答案与仅在第二次结果中出现的随机值相等。三个响应分别以两次 `tool_calls` 和一次 `stop` 结束。 |
| 多调用、状态、追问 | 同一回复的两个调用 ID 不同，逐一返回后按指定顺序得到两个核对值。单独的两跳试验将程序状态放在第二条工具结果中，随后追加真正的用户问题，仍可读回第一条结果的页键。 |
| JSON | 无工具的 JSON object、带工具且 `tool_choice=none` 的 JSON object 都返回预期值。独立的严格 JSON Schema 样例使用仅在 Schema 中出现的随机字段名，输出正确。未覆盖嵌套业务 Schema 或自动选工具与强制结构同时生效。 |
| 思考开关 | 同一算式显式发送 `chat_template_kwargs.enable_thinking` 和 `reasoning_budget_tokens=64`，开、关均答对。开启时有非空 `reasoning_content`，关闭时没有。输出分别计 69、3 token。只记录字段是否出现。 |
| 续接与压缩 | 工具历史只带公开内容和调用。服务模板声明 `supports_preserve_reasoning=false`。跨轮推理保留、交错思考、改前缀和压缩后的续接均未确认，不启用这些能力。视觉也未核验。 |
| 计量 | 17:27 这次共 14 个 Chat 请求。服务累计报告输入 3779、输出 336、输入中缓存 3211 token。没有服务单价，费用未知。其他试跑独立计量。 |
| 断线 | 17:29 仍可确认 DEV-4B 和模板。前两次有效响应合计输入 664、输出 59 token。第三次为 `model.transport`，用量未知。后续项没有运行。健康检查返回连接重置。 |
| DEV-9B | 17:27 列表中没有此模型，探针未发送生成请求。17:29 查询元数据也遇到连接重置。未切换服务。 |

## 配置与回退

- [4B 配置](../../config/profiles/local-dev-4b.json)和 [9B 配置](../../config/profiles/local-dev-9b.json)都保留历史注册别名 `local-qwen2.5-7b`，实际模型以请求和响应为准。没有角色覆盖时，五个查新角色与标题处理共用该别名，云端 OCR 关闭。现有工作流的换模确认逻辑不变。
- 4B 的 PaperInput 与含处理角色的预检没有错误，仍提示未做精确输入准入。旧角色的顶层 `enable_thinking=false` 不在该部署参数白名单，常规请求沿用服务默认。显式模板开关只用于探针，本次普通工具请求未观察到可见推理字段。
- 9B 保留 65536 配置，清除从旧别名继承的能力和过时依据。配置中的 evidence 指向本文的缺测记录。能力仍为空，预检会拒绝使用。实际服务提供 DEV-9B 后，先按下方命令改用其配置重测，再按结果更新能力与证据。
- 切换模型、服务构建、模板、解析器或协议后重新验证。回退时对新运行选用原有已验证配置，不移植活动请求或历史推理。

## 单独验证公开工具历史的修改

新增两项探针，默认和 `--extended` 均不运行。DEV-4B、DEV-9B 的两项能力仍为未知。GPT 的[单独实测](gpt-check.md)已通过。离线测试只证明脚本能够识别正确响应、错误依赖和限流，不能作为部署依据。

2026-12-04 的 GPT 原件 `outputs/refactor/probes/gpt-history.json` 由当时的探针采集。原件摘要与上面的实测记录一致。采集后补强了两组工具 ID 和第二组内容的核对，并把发送改写请求前的失败单列为能力未知。复核时禁用网络，按原件恢复随机值并回放公开回复。新版重建的 8 个请求体逐一匹配采集时的 SHA-256，两项均通过，客户端和投影代码摘要一致。此次离线复核沿用原实测的日期与适用范围，没有新增端点请求。

| 探针版本 | 脚本 SHA-256 |
|---|---|
| GPT 实测采集 | `73fbfbdab6acd09551a654e74125f784c1ccb9ebe11730451923b8519e274a21` |
| 离线复核 | `fa9e67c433c86a08ce5c54092a6af843910d7a7d9bc5913160809ee1e98aa86f` |

在下节的工作树环境中，按已授权的模型和额度选择一项或两项。下面的命令只演示调用方式。输出路径必须尚不存在。

```bash
python scripts/probe_agent_protocol.py --profile config/profiles/local-dev-4b.json \
  --llama --history-probe both --output "outputs/refactor/probes/history-4b-$(date +%s).json"
python scripts/probe_agent_protocol.py --profile config/profiles/openai-gpt6-luna.json \
  --history-probe compression --output "outputs/refactor/probes/history-gpt-$(date +%s).json"
```

| 参数值 | 实际检验 | Chat 请求上限 |
|---|---|---|
| `prefix` | 第二次请求已经发送第一组工具消息。第三次请求从该组移除旧状态，在最新工具结果中放入新的随机标记。下一次工具参数必须使用新标记。 | 4 |
| `compression` | 第一组已发送的合成检索预览含随机标记与冗余句。按当前投影代码选择并复制原句，压短旧工具结果，保留调用、对应 ID 和完整的后续组。模型必须使用摘录里的标记。 | 4 |
| `both` | 依次运行两项，各自使用新会话和新随机值。 | 8 |

两项都要求模型把标记与第二次工具结果中的新随机值组合成第三次调用的精确参数，并读回第三次结果中首次出现的值。探针对照实发前后消息、调用配对、返回模型及可得指纹。工具 `database_search` 只在脚本内返回合成数据，不访问文献服务。每次请求配置最多 512 个输出 token。单项合计最多请求 2,048 个输出 token，两项合计 4,096 个。输入另计，费用按实际服务和用量核对，缺项保持未知。合成摘录不发摘要模型请求。可选 `--llama` 在这组检查前最多另发两个元数据 GET。历史探针与 `--extended` 互斥，既有的 5、12、14 次 Chat 上限不变。

查看报告的 `public_history`、`checks` 和逐次请求摘要。未选或尚未发送改写请求的项在 `public_history` 中为 `unknown`。在 `checks` 中，已选但没有开始的检查为 `not_run`，准备阶段出错的检查为 `fail`。错误参数、旧标记、配对错误、模型变化或错误最终值均使本项失败。已发送的失败请求仍可能计费。只有确认实际改动并通过后续调用及最终值核验，才可把该项列为通过。失败本身不能证明服务强制绑定前缀。

若要启用相应的客户端改写，先复核该部署的成功记录，在 `ChatEvidence` 保留实际端点、模型、测试日期、版本与公开历史规则。按验证范围填写 `prefix_bound=false`，并令非空的 `prefix_rewrite_source` 指向可核查的本次记录。状态替换还需单独核实合法位置和 `status_replace`。同时打算使用两种改写时分别核实两项。脚本不更新任何部署声明，也不会把未测结果改成通过。

证据只适用于该次公开 Chat 历史和已测改动。压缩试验复用生产代码的完整组检查与摘录投影，直接从原请求核对摘录。未测模型自行摘要、归档恢复、服务端上下文编辑、缓存命中、长窗口质量、签名续接或私有推理保留。

## 复测

从工作树根目录运行。模型凭据由当前进程或未跟踪的 `backend/.env` 提供。保留既有代理例外，再加入回环地址。输出文件须为新路径。

```bash
export PYTHONPATH=backend/src:.
export no_proxy="127.0.0.1,localhost,${no_proxy:-${NO_PROXY:-}}"
export NO_PROXY="$no_proxy"
python scripts/inspect_config.py --profile config/profiles/local-dev-4b.json \
  --entrypoint full_workflow --output outputs/refactor/probes/config-4b.json
python scripts/probe_agent_protocol.py --profile config/profiles/local-dev-4b.json \
  --llama --extended --output "outputs/refactor/probes/dev4-$(date +%s).json"
python -m pytest tests/test_agent_protocol_probe.py
```

`--profile` 固定使用文件配置的 Researcher 部署，忽略角色环境覆盖，仍按配置变量取凭据。也可显式组合 `--base-url`、`--model` 和 `--key-env`。通用 Chat 检查最多发 5 次请求，`--extended` 额外最多 7 次。仅为 llama.cpp 指定 `--llama`，它先核实模型列表、窗口和模板，在通用或扩展检查中额外测试两次思考开关。JSON 报告保留合成请求、公开消息、返回模型、完成原因和可得用量。失败记录类别与可得 HTTP 状态。退出码 0 表示本次选定检查均通过。

当前[探针](../../scripts/probe_agent_protocol.py)直接使用模型客户端在参数校验前筛选的公开消息。即使工具参数格式错误，也能对照原始参数字符串、响应标识、结束原因、请求体字节摘要和可得 token 计数。缺失用量记为 `null`。报告中的 `reasoning_present` 表示服务消息带有推理字段或标记。完整解析后另记 `reasoning_content_nonempty`，用于区分空字段。相关[离线测试](../../tests/test_agent_protocol_probe.py)覆盖畸形响应和嵌套私有字段。

以下原始记录生成于上述日志扩展前，保留当时的字段，位于本工作树忽略目录 `outputs/refactor/probes/`。SHA-256 可用于核对原件。

| 文件 | SHA-256 |
|---|---|
| `dev4-check.json` | `3c50782aeb1e8e52b9fb7062ad281fb0a16e70c6122fd537ffccf7f2432657f7` |
| `dev9-check.json` | `d19de3fad2129ece5cae3afb1dd926af37f5b89362f459d4f526ac13bc972acb` |
| `dev4-acceptance.json` | `df770f708ca7b4c264e42f92c54e6c3e7419c33476d675a392e77fce4e2cfe48` |
| `dev9-acceptance.json` | `a7d87bb91fc3155e623e814fee2e731171efb076deb0aa88ea29a67bdf50466b` |
