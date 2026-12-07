# 试用、核查和回退

默认五个角色都沿用 legacy。[配对试验](holdout-result.md)整理了维持试用的依据。试用时先选择部署，再选择角色配置。下列示例在 WSL 工作树根目录运行。凭据来自已授权的环境变量或本树未跟踪的 `backend/.env`。不要将该文件放进快照、报告或 Git。

## 选择一项变更

| 角色配置 | 与默认设置的差异 |
|---|---|
| 不传角色配置，清除 `NOVELTY_AGENT_PROFILE` | 采用部署文件和原角色配置。内置默认仍是旧流程 |
| [单角色](../../config/profiles/agent-researcher.json) | 仅 Researcher 使用标准循环 |
| [标准](../../config/profiles/agent-standard.json) | 五个角色都选择标准合同。状态、TODO、整理均关闭 |
| [状态](../../config/profiles/agent-status.json) | 在标准配置上追加状态。Researcher 可修改本次 TODO |
| [整理](../../config/profiles/agent-compression.json) | 仅对标准 Researcher 开启整理。其余设置同标准组 |

角色文件只能设置各角色的 `execution_mode` 和 `standard`。配置优先级由低到高为内置默认、分文件、部署文件、角色文件、环境覆盖、显式调用覆盖。可使用 `NOVELTY_EXPERIMENT_PROFILE` 和 `NOVELTY_AGENT_PROFILE`，也可传 `--profile`、`--agent-profile`。隔离模式忽略环境中的配置覆盖，仍按部署所引用的变量取得凭据。旧菜单、旧出卡和旧模板等显式冲突在启动时拒绝。组合根保留类型化配置与来源，不能仅靠修改旧字典切换角色。

```bash
export PYTHONPATH=backend/src:.
export no_proxy="127.0.0.1,localhost,${no_proxy:-${NO_PROXY:-}}"
export NO_PROXY="$no_proxy"
deployment=config/profiles/openai-gpt6-luna.json
roles=config/profiles/agent-standard.json
python scripts/inspect_config.py --isolated-config --profile "$deployment" \
  --agent-profile "$roles" --entrypoint paper_input \
  --output outputs/refactor/inspect-standard.json
```

核对清单中的角色、实际模型、请求上限、来源、窗口估算和警告。预检没有模型或文献网络调用。对未验证部署、所需协议或计量缺失，先处理阻断项。GPT 与 DEV-4B 的纯文本上界是项目显式估算，见[计量说明](context-admission.md)。DEV-9B 尚未通过本轮端点验收。

## 三组概念的检索

标准 Planner 在任一路线出现三个概念组时自动选用 [FB4](fb4.md)，无需额外命令行开关。先查前两组，成功且有返回才查三组。一次检索最多六个逻辑请求，重定向和重试还会占用物理额度。检查 `provider_request_limits_by_stage`，只改默认值仍可能触发单任务限额。[B 摘要记录](b-live.md)列出放宽后的试验配置、实际消耗和口径。这个额度只用于已批准的试跑。

普通短路线保留原查询方式。标准 Researcher 区分原始命中、窗口内可见记录、映射失败和窗外记录。排查零候选时同时看 `observed_hit_count`、`returned_records` 和执行状态。检查额度时还要看调研工具分项次数、审核步数和读取字符。运行总额仍有余量时，角色也可能提前结束。

## 跑一个可核查的样例

下列命令会调用所选模型，可能计费。输入、检索目录、文章均为公开合成数据，外部数据库和网页不参与。程序拒绝复用已有输出目录。输出含实际请求、业务结果及 Gate A 审计。单任务没有点级裁定或正式报告。

```bash
out="outputs/refactor/smoke-$(date +%s)"
python scripts/run_agent_fixture.py --profile "$deployment" \
  --mode standard --agent-profile "$roles" --calls 8 --output "$out"
run_dir="$out/legacy-paper/runtime/synthetic"
python scripts/replay_trajectory.py "$run_dir" --run-id synthetic --paper-id legacy-paper
python scripts/replay_trajectory.py "$run_dir" --run-id synthetic --paper-id legacy-paper --prefix-summary
```

对照旧链时使用新目录、`--mode legacy` 并去掉角色配置。不要把合成脚本中的 `trajectory=approved` 复制到真实论文试验。真实入口沿用 [单任务](../../scripts/run_single_research_task.py) 和 [PaperInput](../../scripts/run_full_workflow_live.py) 脚本，PDF 及服务入口通过同一个类型化加载器选取角色。图外处理、参考文献初始化和自定义传输的限额范围见[预检表](preflight.md)。

仅跑离线测试时，阻止本机 dotenv 覆盖夹具。下面的命令按仓库默认规则跳过未显式开启的在线测试。用固定源码快照复核，并检查跳过清单。

```bash
PYTHON_DOTENV_DISABLED=1 python -m pytest -o addopts= -q -rs
```

## 模型可见内容和权限

- 模板、Skill 目录、定义顺序和结果合同按角色冻结。方法正文通过工具按需取得。外部正文、模型建议、运行时授权分别标源。纠错只把受控字段和可信标识交给高权限位置。
- 每个回复中的工具按模型原顺序处理，包含拒绝与失败回执。检索展示实际路线、命中数量和逐记录核读提示。请求全文需显式选记录。Reader 重新核验范围、版本和地址。已有观察只有在原权限和参数重新匹配时才能复用。
- 提交使用已签发片段。同一作品修订需指向当前回执。关闭必须处置每个活跃回执，无卡需解释。未完成、拒绝、故障与真实零命中分别记录。单卡和点级复核独立，点级依白名单回查。日期只使用明确并一致的目标元数据年份和可复核来源记录，未知或同年保留限制。
- TODO 的版本冲突、撤销和重开不授予权限。受限补检默认隐藏方法和 TODO。确需开放时在 Researcher 的 `standard.recovery_auxiliary_tools` 中按指令列出 `load_skill` 或 `todos`。后者还要求 `todos_enabled`。终止类指令不启动循环。
- 标准版只在首位放 `system`，工具目录随原生 `tools` 提供。任务、补充材料和运行时提示使用 `user`。工具调用仍由 `assistant` 发出，逐个 ID 返回原生 `tool`。同组全部返回后才追加状态，保持工具正文原样。首轮或尚未发送的补充输入可附带标源的状态。校验纠正紧跟被拒回答。
- 独立状态与纠正标明运行时来源，不增加授权，也不计作人的任务修订。内部按来源类型核验，真实用户输入即使写出同样的 JSON 仍按原来源保留。压缩按完整工具组处理，反馈与被拒回答成对保留。
- 状态默认关闭。使用状态组前须验证独立 user 位置和追问能力。GPT 通过追加测试。DEV-4B 普通追问通过，组合测试未通过。替换还要单独实测、核准前缀改写并显式打开开关，两份正式配置均未放行。历史工具尾部测试仅说明当时的展示方式。没有启用私有历史持久化。切换部署、权限收紧、历史不兼容或账目未决时停止或交接。
- 前缀统计按实际发出的请求体核对消息、工具顺序和选项。首次变化位置为从零开始的客户端消息下标或变更字段。服务端模板前缀长度、首 token 延迟不可见时为空。缓存只在提供计量的请求子集上计算比例，另报未知数。仅保留元数据时可见信息更少。

## 综合阶段放不下全部查新点

标准版先尝试容纳整篇材料。首份输入在本地超窗，或服务对可核对的首份整篇请求明确返回超窗时，可以[按完整查新点拆分](context-admission.md)，无需打开历史整理。服务端拒绝仍消耗一次派发。预检各点后再逐个生成，最后合并验收。请为各点和可能的修正留出调用额度。单点仍超窗时核对计量方法、部署窗口和证据量，不自动裁掉引文。已有失败目录不会因此重写。用 [B 的离线脚本](b-live.md)可以检查这条路径，无需再次向外发送材料。

若超窗发生在多轮调研或审阅，先检查实际角色配置中的 `standard.compression.enabled` 和运行轨迹中的 `compress.measured`。启用后才会按高水位尝试整理。局部整理仍不够时，允许改写公开前缀且回执完整的部署可以在同一循环内重建输入。余额继续累计。原任务、工具调用和证据权限不随展示重建而重置。

## 限额、恢复与发布

[运行时、Profile、预算与评测](../agent/runtime-and-models.md)解释物理派发与逻辑调用的区别。按阶段实例和任务的原限制仍有效，可另配运行、阶段合计、来源合计限额。配置为缺省的附加限额不能算已生效。费用未知时保留未知。实际模型用量、估算和预留分别报告。调试关闭仍执行硬限制。

[恢复说明](recovery.md)列出可重建范围。任一标准角色启用后，发布须通过运行检查、证据和报告绑定。失败产物按运行隔离。对照时分别报告零卡率、报告完成率和独立评审结论。

回退时保留失败的快照、回执和费用记录。下一次使用新运行目录并撤掉对应角色配置，核对环境覆盖和实际角色。已有运行只按原版本处理。禁止把标准回执、活动预算或续接状态移入旧链。正式评测规则见[评测说明](evaluation.md)。
