# 独立上下文压缩 Agent 最小验证（2026-11-16）

后续用户同意的编号引用与增量记忆实验另记于 indexed-trial.md；本报告保留首轮实验的版本、结论和成本口径。

结论：独立角色、输入视图、容量检查、原子提交及失败恢复点已实现，默认关闭。固定点实验曾成功越过原超窗请求；自动触发的两次真实实验均因不合格记忆而安全停止。没有产卡，不能宣称 Researcher 的业务问题已经解决，也不能据此默认开启压缩。

## 三层验收

| 层次 | 实际结果 | 尚不能证明的内容 |
|---|---|---|
| ① 窗口与继续执行 | manual-07 两次压缩提交成功；原第 23 请求从 30,484 输入 tokens 降至 22,333，成功响应并执行下一段 Reader；下一请求因安全余量不足而停止 | 自动稳定续读、读完全部固定材料、完成收尾 |
| ② 原始材料与可追溯性 | 原材料与复制材料哈希不变；原有 13 个读取结果完整保留，新增第 14 个；提交记忆的引句均精确对应原文范围；原始 trace、状态、预算、请求及恢复点保留 | 短引句正确不等于总结忠实；输入视图恢复不等于完整 workflow 跨进程续跑 |
| ③ 卡片与关键证据 | 所有真实压缩实验均为 0 卡片、0 evidence；语义审查发现重要条件及反例丢失 | 最终卡片正确性、证据充分性、查新结论质量 |

本报告的固定点成功属于提示词 v5。自动实验分别使用 v5、v6；当前交付提示词为 v7（修正 v6 中不应限制实际任务主题的举例，明确目标论文的主张不能归给其他文献）。v7 完成离线契约／提示词回归，**没有新的真实生成验证**。各次实际 system 文本及返回内容均保存在 case-audit.json，不以当前提示词冒充历史成功版本。

## 基线、分支与用户原有工作

- 实际实施目录：`/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-context-management-tools`。
- 实际分支：`feat/context-management-tools`；HEAD：`7ff63dd061db0470cd15462e85d20ae3af40c180`，与本地 main 相同。main 当前检出在 `Novelty-Multi-Agent-Framework-doi`，不能把项目主目录的分支名称当成 main。
- 用户要求“工作树和分支就用现在这个”后，未切换该目录分支、未合并其他分支、未搬运用户未提交修改。最初按原任务书建立的 `/tmp/novelty-context-compressor-20261116`／`feat/context-compressor-agent`（05828f0）未继续使用，仍保留；这里只转入本轮自己新写的初稿。
- 当前目录原有 45 个未跟踪文件（Researcher review 材料及 budgeted-context-design.md）全部哈希不变。
- `reviewer-rebuild` 原有 44 个已修改跟踪文件、545 个未跟踪文件全部哈希不变；其分支、HEAD 不变。没有依赖其中未提交代码来运行本次实现。
- `researcher` 工作树原有 3 个未跟踪文件全部哈希不变；分支 `refactor/researcher-source-binding`、HEAD `832f9a9aac0a4aa4fa4d3c7945e230156b8969f3` 不变。
- 没有 reset、clean、stash、推送、合并或提交。原始清单见 original-worktrees.json，逐文件复核见 preservation-check.json。
- 本机 editable install 原本可能指向其他工作树；命令显式设置 `PYTHONPATH=backend/src:.`，回放脚本也固定当前仓库路径。每次 replay-manifest.json 记录实际导入路径，均为本实施目录。

已读当前框架、统一模型客户端／配置／版本化提示词规范、上下文管理设计和失败原始记录。失败实验启动快照的 Researcher workflow、reading policy、模型客户端及计数器与 05828f0 相符；当前 main 的 Harness 有另三个 Reviewer 可选 policy 钩子，对本 Researcher 不生效。最终关闭压缩回放确认：前 22 个成功请求以及第 23 个失败边界请求的最终 payload，均与原记录完全相同。

## 原始失败核对

原运行目录：`/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-reviewer-rebuild/outputs/reviewer-downstream-validation-20261116/full-runs/0002`。

定位：论文 `MF2033k6lC`，runtime `run-ba2807ef7edf45eaaab60ca1bf844041`，stage `0021_run_research_task`，attempt=2、NP-1、T-R2-COUNT-1，模型调用 `0088_local-qwen2.5-7b.json`。

- 原记录有 47 条消息，chat transport 确实调用，服务端返回 HTTP 400；原 context admission 为 off。
- 原消息为 text_choices 协议：普通 assistant 选择 JSON 与 user Harness observation 持续累积，并非所有历史都采用原生 tool 消息。
- 原始请求由现有 vLLM 精确计数器重新测得 **30,484 输入 + 4,096 输出预留 = 34,580 > 32,768**；没有再次发送该非法生成请求。
- 已读取 8 个摘要（合计 12,101 字符）和综述正文 5 段 `[0,16000)` 至 `[64000,80000)`；最后一段工具已经返回，但主模型从未成功回应包含这一段的请求。不能把这段划入已处理压缩片段。
- 固定正文 artifact 为 `art_c80b913ad3212a761a735908`，work 为 `wrk_3341f9be3e3f75887b9da472`，SHA-256 `89e317f88fa7c186a25ca1ef0dc4bbb7371cde67319643ce03e0b654294e7e94`。存储正文长 100,000 字符，原 artifact 的 `content_extent=partial`，即使读到 artifact EOF 也不代表完整原论文读完。
- 原 22 个成功主模型调用共输入 214,808、输出 233 tokens；另有 1 次失败调用，缺少 provider usage。记录耗时共 56.504 秒。原 stage 127.628 秒还包括检索等开销，与本次固定材料回放墙钟时间不可直接等同。

另核对用户指出的 Researcher 工作树资料：`outputs/researcher-investigation-20261102/runs/0003/.../llm_calls/0037_local-qwen2.5-7b.json` 为 research_card 阶段、**2 条消息、422 个 quotation_options**，35,327 + 4,096 = 39,423，在 chat transport 前拒绝。该分支采用 Work 分组构卡、BoundQuote 和程序续读，和本次 main 历史累积链不同。本轮未迁移这条入口，也未宣称解决该单请求候选膨胀。另查主项目保存的 branch-integration-20261027/researcher-live.json。选定资料的路径和哈希见 primary-researcher-materials.json。

## 实现与文件

实现边界和配置用法详见 `docs/runtime/context-compressor.md`。

| 文件（仓库相对路径） | 变化 |
|---|---|
| backend/env/model_client.py | 统一最终 payload 的 prepare／exact measure；请求指纹及安全余量约束；受约束请求失败不切换模型 |
| backend/src/novelty_agent_framework/agents/context_compressor.py、agents/__init__.py | 独立同级压缩角色；不调用工具、不访问全局历史；复用统一客户端 |
| backend/src/novelty_agent_framework/schemas/context_memory.py | 严格续作记忆与开关／预算契约；fact、judgment、unknown 分开 |
| backend/src/novelty_agent_framework/prompts/context_compressor/continue.md | 版本化提示词；论文内容和旧记忆均为数据 |
| backend/src/novelty_agent_framework/core/context_session.py | invocation 独立的原始历史／模型视图、完整事务边界、源绑定校验、原子提交、恢复与分角色计量 |
| backend/src/novelty_agent_framework/core/tool_call_harness.py | 可选 session 适配；保持旧循环与返回类型；最终 trace 持久化 |
| backend/src/novelty_agent_framework/workflows/research_reading_policy.py | 程序状态／游标／菜单／预算快照 |
| backend/src/novelty_agent_framework/workflows/research_task.py | 仅显式启用 Researcher 压缩；修复请求经过固定输入容量适配；返回 TaskResearchResult 契约不变 |
| backend/src/novelty_agent_framework/config/{schemas,loader,factory,experiment}.py | 新旧配置入口、角色注册、环境覆盖、预检、提示词和启动快照 |
| backend/src/novelty_agent_framework/config/agents/context_compressor.example.json | 同级角色示例配置，主开关仍 off |
| backend/src/novelty_agent_framework/schemas/failures.py | 稳定受控停止错误码 model.context.compression_stopped，不映射为 no_evidence |
| scripts/replay_researcher_context.py | 固定原材料与工具观察、精确前缀对比、真实 Reader、显式生成开关；只用原本地 Qwen |
| tests/test_context_compression.py | 公共边界、失败、恢复、并发、正式 Researcher 与实际 Coordinator 的轻量适配测试 |
| docs/runtime/context-compressor.md、docs/experiments/20261116_context_compressor/ | 实现说明、原始清单、报告、离线审计脚本、JSON 审计与测试报告 |

读取状态不由模型重建。source_ref 由程序赋予；输出只能引用已提供来源及逐字引句。程序回到原 read.text 取得摘录，并保存全部相同文字的匹配位置。模型摘要不能替代原文校验，EvidenceCardBuilder 未被放宽。

本轮的“已处理边界”严格指主模型已收到且成功回应，不证明已经完成语义分析。最新未回应正文保留全文；系统、原任务、当前菜单和可信状态不能被摘要替换。压缩器自身没有 ContextSession，不能递归压缩。

## 实验与成本

原主模型始终为本地 `qwen2.5-7b-instruct`，窗口 32,768，temperature=0.3、max_tokens=4096；压缩器同模型、temperature=0、max_tokens=4096。Reader 每段 16,000 字符、累计 192,000 字符，主 Harness 48 轮、30 次工具、reader 26 次，保持原配置。安全余量 1,024，记忆目标 6,000 tokens，最多 6 次压缩，自动阈值为下一完整主请求总 tokens 达到 21,000。

冻结原 database observations，按实际 Reader 读取原文件副本；无新检索，不删材料、不改大模型、不加业务预算。按原响应重放前缀，不产生对应的新增模型费用；压缩后从真实服务继续。这里复现的是该 Researcher stage，不是其他 Agent 先前累计的整轮全局预算消耗；生产路径仍受现有运行级计数限制。

完整逐次请求、计量、实际 system／response、提交记忆、位置及状态见 case-audit.json。全部原始日志保留在 `outputs/context-compressor-20261116/`（约 148 MiB，git ignore）；没有将大量原始实验文件混入用户原有资料。

| 运行 | 新主／压缩调用 | 新输入／输出 tokens（已知 usage） | 墙钟秒 | 结果 |
|---|---:|---:|---:|---|
| baseline-replay-03／04 | 0／0 | 0／0 | 约 0.05（03） | 离线重建原请求；04 另确认第 23 请求 payload 完全一致 |
| manual-01 | 0／0 | 0／0 | 2.580 | 固定第 21 请求触发过晚；压缩请求 27,978 + 4,096 + 1,024 超窗，未生成 |
| manual-02，v1 | 0／1 | 23,309／255 | 15.344 | 丢失来源覆盖，拒绝 |
| manual-03，v2 | 0／1 | **未知** | 92.332 | 90 秒超时；已计量输入 23,727，但无 provider usage，不按零成本算 |
| manual-04，v3 | 0／0 | 0／0 | 7.016 | 计数服务 5 秒超时，不发送主请求；后续计数超时改为 30 秒 |
| manual-05，v3 | 0／1 | 23,755／4,096 | 105.890 | 输出达到长度上限且结构校验失败，拒绝 |
| manual-06，v4 | 0／1 | 23,908／1,419 | 40.982 | 旧校验要求引句唯一位置，原文重复题名被拒；随后改为保留全部精确匹配位置 |
| **manual-07，v5** | **4／2** | **124,787／2,117** | **89.781** | **两次提交、越过原失败点；第 24 请求安全余量不足而停止** |
| auto-01，v5 | 0／1 | 23,919／1,429 | 45.322 | 改写代词／大小写／标点，逐字引用失败；0 次提交 |
| auto-02，v6 | 0／1 | 24,359／891 | 31.525 | fact 无引用，且将中文总结填作原文；结构校验即停止；0 次提交 |

baseline-replay-01／02 是脚本整理阶段的失败尝试，分别暴露新错误码未登记、返回契约读取错误，均未新发生成请求；保留其输出，不冒充完成实验。manual-03 旧 summary 仅统计 COMPLETE 导致误记零调用；本报告及 cost-audit.json 从 START／CANCELLED 重新计算为一次未知用量的调用。

manual-07 的实际请求（以下总量不含额外 1,024 安全余量；最终发送均通过余量检查）：

| 主轮次 | 角色 | 输入 | 输出预留 | 合计 | 实际输出 |
|---:|---|---:|---:|---:|---:|
| 20 | 压缩器 | 23,923 | 4,096 | 28,019 | 995 |
| 20 | Researcher | 16,799 | 4,096 | 20,895 | 11 |
| 21 | Researcher | 21,591 | 4,096 | 25,687 | 11 |
| 22 | 压缩器 | 22,245 | 4,096 | 26,341 | 1,078 |
| 22 | Researcher | 17,896 | 4,096 | 21,992 | 11 |
| 23 | Researcher | 22,333 | 4,096 | 26,429 | 11 |
| 24 | Researcher（仅预检） | 27,734 | 4,096 | 31,830 | 未发送：加余量为 32,854 |

因此已发送的主请求峰值是 22,333 输入／26,429 含输出预留；全部新生成请求的最高输入是 24,359（auto-02 压缩器），加预留和安全余量为 29,479。没有非法生成请求靠服务端拒绝来完成本轮验证。

manual-07 分角色成本：主模型输入 78,619／输出 44、4 次、22.347 秒；压缩器输入 46,168／输出 2,073、2 次、64.941 秒。新增合计 **126,904 tokens**。将重放前 19 次的历史用量 148,628／200 加回，只是构造一条可比较轨迹：合计 **275,732 tokens**，高于原成功调用合计 215,041；模型累计时间约 125.053 秒，对照原记录 56.504 秒。两者停在不同进度，且原失败用量未知，不能推导公平的单位任务节省。

全部调试实验共 **12 次新增生成尝试（主 4、压缩 8）**，已知输入 **244,037**、输出 **10,207**，另 **1 次超时用量未知**；记录模型耗时约 **409.950 秒**。只报告实测 tokens／调用／时间，不把无定价的本地计算当成零成本，也没有货币节省结论。

## 阅读、质量和来源审查

manual-07 最终共 14 个 read_results：8 摘要不变，正文连续读到 `[80000,96000)`，合计 108,101 字符。原 13 个读取结果的 ID、范围、哈希与正文均保留。主模型已回应到 `[64000,80000)`；`[80000,96000)` 是已返回但尚未回应的完整尾部；`[96000,100000)` 尚未读取。100,000 字符以外的原论文范围仍未知。程序当前菜单仍为从 96,000 继续读，剩余读取预算 83,899 字符，没有因压缩重置。

逐来源笔记全部有键、引句逐字成立，仍不足以保证语义质量。对 manual-07 两次提交检查如下：

| 来源 | 保留内容 | 重要损失或风险 |
|---|---|---|
| r0／r8，图总结综述 | GNN 类别及综述短引句 | r0 中文“提出了…方法”可能把综述介绍写成新方法；需要区分综述归属 |
| r1，GraCo | 图粗化定义 | 17 方法＋随机基线、五类方法、固定划分／Laplacian、Cora/PubMed/ogbn 评测条件丢失 |
| r2，CMG＋PPR | MAX-CUT 对初始化敏感 | 97.5%／98.4%、n=400、60 个实例、20,000 顶点及稀疏／稠密条件丢失 |
| r3，AURORA／EDI | EDI 约束图总结 | 五数据集四领域、libimseti.cz 不降低 equity gap 的反例及公平性代价丢失 |
| r4，RicciPool | Ollivier–Ricci 曲率 | flow 重加权、spectral clustering、实验领域等未保全 |
| r5，HERALD | 无梯度、按 heterophily 调整节点评分／特征选择 | 相同 BONSAI 存储预算、8 数据集／4 架构、同质／异质条件未保全 |
| r6，QUBO／CVRPTW | 粗化缩减车辆路径 QUBO | 33.0→0.06、固定变量数对照、可行性与硬件实验条件丢失 |
| r7，两阶段推荐 | 粗化＋标签传播 | +24% NDCG@5、GNN 超过 50% 但增加训练／推理时间的取舍未在笔记保留（该摘要仍存在程序 active 候选状态中） |
| r9／r10，正文 `[16000,48000)` | 标为 unknown | 图投影／嵌入区别、模型类别、LSTM 序列方法、谱方法及表达能力限制等原文被压成泛泛的动态图待研究项，无引句 |

“动态图”本身来自原任务的 NP-1 主张，并非压缩器新设的任务；问题在于它不能代替已读来源的具体发现，更不能把目标主张归给综述。未读范围、source ID 和游标由程序保住；第一版提交记忆的 unprocessed 为空，不应据此认为全部处理完成。后续输入增加明确 pending_sources 提示，但自动实验没有通过提交，未证明语义改进。

auto-01 的坏引用包括把 `It is increasingly used...` 改为 `Graph coarsening is increasingly used...`，以及给原从句补句号；拒绝后原视图和恢复点均保留。auto-02 在结构层即被拒，且输出的中文引句不存在于英文原文中。没有放宽为模糊匹配，也没有用摘要制造 evidence。

本轮没有最终卡片，原因分别是容量余量停止、压缩结果拒绝或计数／超时失败；不是已经判断 no_evidence，也不是通过强制产卡回避问题。

## 测试、运行与恢复

最终相关回归 **336 passed in 7.29s**，见 final-regression.xml。覆盖完整／半个 tool 事务、最近未处理正文、修改历史／跨任务源绑定拒绝、共享压缩角色的交错并发隔离、显式运行中断传播、格式／引句／覆盖错误、超时、压缩器自身超窗、压后仍超预算、计数不可用、提交存储失败、压缩前后 restore、预算计数保持、后续继续调用、短输入和 off 不改 wire、新旧配置装配及启动快照重建、实际 Coordinator 同步 synthesize 的容量适配。测试里的字符计数器仅是夹具，真实实验使用 vLLM 精确计数。

曾在沙箱里通过 173 项后卡在 asyncio selector，手动中断该测试进程；同一回归宿主运行 255 项通过。扩展配置测试发现新增角色未进入启动快照的配置分片，修复后回归 335 项通过。提示词／交错并发补充回归宿主 49 项通过；最后补齐显式运行中断用例并完成上述 336 项回归。沙箱停滞再次出现在补充回归中，只中断本轮对应进程。失败日志和中间 XML 保留以供核对，不当作最终结果。

命令均在实际实施目录执行，解释器为 `/home/lya3106643285/miniconda3/envs/Novelty/bin/python`。本地模型端点为既有 `http://127.0.0.1:8000/v1`，无鉴权占位 key 为项目约定的 `local`；不使用云端 fallback。

```bash
# 只验证原失败边界，绝不发该非法生成请求；输出目录须不存在。
PYTHONPATH=backend/src:. /home/lya3106643285/miniconda3/envs/Novelty/bin/python -B scripts/replay_researcher_context.py --source-run /home/lya3106643285/projects/Novelty-Multi-Agent-Framework-reviewer-rebuild/outputs/reviewer-downstream-validation-20261116/full-runs/0002 --output outputs/context-compressor-20261116/baseline-replay-04 --mode off --prefix-turns 22

# manual-07 当时使用 v5；auto-01 使用 v5，auto-02 使用 v6。
# 当前命令使用交付的 v7，不保证重现历史模型输出。重新运行应换一个新输出目录。
PYTHONPATH=backend/src:. /home/lya3106643285/miniconda3/envs/Novelty/bin/python -B scripts/replay_researcher_context.py --source-run /home/lya3106643285/projects/Novelty-Multi-Agent-Framework-reviewer-rebuild/outputs/reviewer-downstream-validation-20261116/full-runs/0002 --output outputs/context-compressor-20261116/manual-07 --mode manual --generate
PYTHONPATH=backend/src:. /home/lya3106643285/miniconda3/envs/Novelty/bin/python -B scripts/replay_researcher_context.py --source-run /home/lya3106643285/projects/Novelty-Multi-Agent-Framework-reviewer-rebuild/outputs/reviewer-downstream-validation-20261116/full-runs/0002 --output outputs/context-compressor-20261116/auto-02 --mode auto --generate

# 纯离线审计，不调用任何模型。
PYTHONPATH=backend/src:. /home/lya3106643285/miniconda3/envs/Novelty/bin/python -B docs/experiments/20261116_context_compressor/audit_results.py

# 最终相关回归，包含交付提示词 v7、共享角色交错并发和显式中断用例。
PYTHONPATH=backend/src:. /home/lya3106643285/miniconda3/envs/Novelty/bin/python -B -m pytest tests/test_context_compression.py tests/test_context_admission.py tests/test_context_projection.py tests/test_tool_call_harness.py tests/test_harness_decision_schema.py tests/test_research_reading_policy.py tests/test_task_researcher_workflow.py tests/test_reader_tool_call_harness_integration.py tests/test_database_search_harness_integration.py tests/test_research_finish_parsing.py tests/test_evidence_card_builder.py tests/test_experiment_config.py tests/test_agent_prompts.py tests/test_operation_prompt_config.py tests/test_coordinator_json_robustness.py tests/test_failure_code_details.py tests/test_runtime_config_injection.py tests/test_config_loader.py tests/test_configuration_startup.py tests/test_model_env.py tests/test_model_profile.py tests/test_model_tool_calling.py tests/test_model_switch.py -o addopts='' -q --disable-warnings --tb=short --junitxml=docs/experiments/20261116_context_compressor/final-regression.xml
git diff --check
```

恢复接口 `ContextSession.restore(directory, scope=..., compressor=...)` 恢复原始输入、当前视图、边界、计数、可信状态快照；校验哈希及 scope。失败会话不会自动重试。完整业务 Harness／policy 的跨进程恢复和一键续跑不在当前实现内；不能把输入管理恢复测试宣传成整条业务恢复。保存完整快照有明显磁盘开销，本轮约 148 MiB，尚未做日志去重优化。

## 下一阶段迁移清单

1. 先建立压缩语义保真基准：方法归属、实验条件、关键数值、反例、未知和待处理范围；仅校验 quote／schema 不能作为默认上线门槛。本地 7B 的自动生成可靠性尚不够。
2. 定义业务 policy、工具计数、Reader 游标和 ContextSession 的联合 checkpoint／restore，再做完整流程跨进程恢复；保留原 invocation 的预算，明确新的重试授权。
3. 为 Researcher source-binding 分支的 ResearchCardHarness 单独适配：保留 Work 隔离与 BoundQuote，不合并到本次旧循环；422 候选一次装入的问题需要候选选择／分阶段请求设计。
4. Reviewer card／summary 分别给出权威证据 ledger 和安全处理边界；主动早停、短摘要 no_evidence 另行诊断。本轮不默认启用。
5. Coordinator supplement／synthesize 复用已测试的固定请求适配；压缩前先定义业务单元，不能覆盖 Reviewer 的权威判断。保留同步及异步契约。
6. Planner、Extractor、旧 NoveltyResearchAgent、报告修复等未迁移入口，逐个接入容量测量与原始 trace／输入视图边界；不把全部 Agent 强制放进同一工具循环。
7. 根据窗口与固定状态开销配置触发阈值，观察压缩器额外调用、总 tokens、延迟和磁盘成本；不假设压缩节省总成本。
