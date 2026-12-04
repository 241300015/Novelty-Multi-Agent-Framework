# 分批验收记录

2026-12-05，分支 `experiment/agent-refactor`。**保持试用，默认 legacy。** [三篇论文的配对试验](holdout-result.md)已完成，质量下界和完成率不足以放行。下表列出实际执行过的检查。未测的可选能力保持关闭。

## 六批的入口和边界

| 批次 | 落地和固定对照 | 仍有限制 |
|---|---|---|
| 1 基线与轨迹 | `625100e98` 为起点。[双点同名旧链](../../tests/fixtures/agent_legacy/README.md)保存 25 次请求及一次拒绝。详细日志和留存开关交叉核对。见[基线](baseline.md) | 仅获准且有正文的对象可以原样回放。用量缺失单列 |
| 2 模板与 Skill | `f2a09273b` 冻结角色目录、工具顺序、模板和来源。测试对照未加载、显式加载、重复和缺件 | 目录和部署变更须重新启动 |
| 3 原生工具与证据 | 从 [Researcher 单角色](../../config/profiles/agent-researcher.json)逐步切到[五角色](../../config/profiles/agent-standard.json)。测试普通任务、受限补检、单卡与点级审核、提点复核、单次规划、报告封存 | 保留旧入口和外层图。未验证跨进程并发写同一论文目录或突然断电下多文件整体切换 |
| 4 状态与 TODO | [追加状态组](../../config/profiles/agent-status.json)。时间、余额和授权来自运行时。版本冲突和重开有测试。离线对照关闭、追加、替换 | 替换仍需角色单独授权。TODO 不授予权限 |
| 5 部署与历史 | [GPT](gpt-check.md)实测公开文本，多调用、真实追问及两种历史改写通过。[本地](model-check.md)另列思考开关和断线结果 | 没有经验证的私有跨轮推理、签名历史或跨模型通用续接。不可证明时停止或交接。没有实现受限私有块的持久化服务 |
| 6 窗口与整理 | [整理组](../../config/profiles/agent-compression.json)。最终实发前逐请求准入，核对整组归档、摘句和回退。已验证的公开部署可在同一运行内重建输入。见[窗口检查](context-admission.md) | 文本上界为项目估算。未验证服务端编辑。摘要不能保证保留所有隐含限定。无法证明续接安全时保留进度并停止 |

[操作说明](operation.md)给出各组切换、回退和复跑方式。[恢复说明](recovery.md)列出只读诊断、同进程恢复和获准单任务冷续接的不同条件。没有全图任意断点续跑保证。对需要加密、自动到期清除全部副本的材料，不使用公开留存策略。

## T01 至 T08

| 项目 | 主要回归入口 | 已检查的故障或约束 |
|---|---|---|
| T01 | [模板与加载](../../tests/test_standard_prompts.py)、[模式](../../tests/test_agent_modes.py) | 外部标签、来源、缺件、重复加载、旧菜单混配及配置漂移 |
| T02 | [状态](../../tests/test_standard_status.py)、[调研](../../tests/test_standard_research.py) | 尾部位置、状态时间、冲突重写、空清单、重开和补检权限 |
| T03 | [循环](../../tests/test_standard_loop.py)、[读取](../../tests/test_standard_reader.py)、[证据](../../tests/test_standard_evidence.py) | 多调用配对、部分拒绝、联合地址、续页、重复句和幂等回执 |
| T04 | [消息历史](../../tests/test_chat_history.py)、[端点探针](../../tests/test_agent_protocol_probe.py) | 公开历史、不可用时拒绝、无效续接和真实追问。私有协议未取得上线证明 |
| T05 | [准入](../../tests/test_standard_admission.py)、[整理](../../tests/test_standard_compression.py) | 单次超窗、计数不可用、摘要失败、限制缺失、整组配对、嵌套用量和交接 |
| T06 | [实发前缀](../../tests/test_request_prefix.py)、[旧链逐次对照](../../tests/test_agent_legacy_replay.py) | 工具顺序、图片、追加、冷恢复、撤回发送标记。服务内部前缀长度与首 token 延迟未知 |
| T07 | [轨迹](../../tests/test_trajectory.py)、[运行恢复](../../tests/test_runtime_resume.py)、[跨进程](../../tests/test_standard_research_continuation.py)、[审核恢复](../../tests/test_standard_reviewer_checkpoint.py) | 写入失败、断尾、并发同名任务、过期撤权、版本变化、已扣预算和检查点重放 |
| T08 | [完整流程](../../tests/test_standard_workflow.py)、[发布](../../tests/test_standard_publication.py)、[预算](../../tests/test_run_model_allowance.py)、[审核](../../tests/test_standard_reviewer.py) | 规划汇合、审核修订、无卡、补检、错误归属与引用、最后一次超额、未决写和拒绝封存 |

这些回归通过的范围不能代替逐部署与逐篇验收。尤其不能由一次调用成功推断交错思考、私有状态可重放或真实论文质量提升。

## 增量审查和修正

### 标准消息顺序与来源

`c6246bd42` 按用户要求将状态和反馈放入 user 上下文。见[操作说明](operation.md)、[来源回归](../../tests/test_runtime_user_messages.py)及[独立协议探针](../../scripts/probe_agent_protocol.py)。标准循环和 Chat 历史均拒绝后置 system。保留原生工具目录及调用配对。增量审查修正了状态冒充用户修订、投影丢弃或换绑旧状态、压缩后误把程序纠正当任务，以及合法交接后再纠正被误拒的问题。15 个相关测试模块联跑 485 项通过。GPT 实测支持追加，DEV-4B 通过工具组和状态读回、未通过随后追问的完整格式检查。旧版回放仍保留原协议。

### 检索与预算

三组检索追加变更经过逐项回归和独立复核。完整行为见 [FB4](fb4.md)。

- 保管员核对表从启动快照、派发事件和封存材料独立生成。复核发现只查报告和门检会漏掉同步替换，已加合成阶段散列比对、任务返回核对、编号入口首事件绑定和迟到事件记录。业务否决与档案损坏分别处理。失败入口和图内状态分列。
- 实际 B 试跑暴露三组草稿拒绝、单任务检索限制和模型次数不足。按用户指定接入 FB4 并调整试验额度。没有放宽 legacy 的草稿校验，标准 Planner 也保持一次提交。实测范围和失败见 [B 记录](b-live.md)。
- 复核修正了恢复时将字典误当对象、把候选窗口外命中误写为零、重试中途触顶误记未派发等问题。另按运行去重新增候选，核对来源、批次、触发查询、排名和入选记录。缺失或错配的命中回执不能取得新归属。最终 FB4 定向测试 67 项通过。
- 第二次新版 B 复测还暴露普通短路线把正常截取当作失败。按原始编号和顺序复现，修正后第三点三路均成功，入选文献及排序未变。审核又发现映射失败误报零命中、同源重复、共用排名冲突、半途预算中断和补检丢失原始数的问题，均补做核对。模型投影、覆盖和读取按同一个核验过的包处理。修正后的三组、普通路线、标准调研和旧链回放联合定向测试共 105 项通过。真实 B 报告按修正前状态保存。

每组先核对输入和失败行为，检查变更后针对性复测。整合阶段再分开核对工程约束与任务书。下列问题在审查、失败注入或真实请求中暴露，相关回归随代码保留。

- 调试关闭时也必须预留硬限额。区分真实派发、发送前撤回和迟到回执。按请求取最终用量，修正逐笔舍入丢失小额和未知费用被当成零的问题。
- 不能只在下一次预留时发现超额。最后一次综合超过上界、受限用量未结清或写入未决时也阻止正式发布。退出运行隔离阶段上下文，迟到写者结束才释放锁。
- 恢复先核授权、材料、可信头和已扣预算。修正惰性回放期间到期或撤权仍可能交付正文的问题。撤回发送也不能污染后续前缀比较。
- 标准角色拒绝显式旧合同。改前缀需要肯定的部署证据。提交按作品和实际召回绑定，未获准材料不能通过复用进入账本。日期缺失时保留限制。
- GPT 暴露了工具根结构、规划语言、无裁定置信度和 Reader 地址反馈问题。保留拒绝路径，补足工具描述和可执行修正。见[分次实测](gpt-paper-check.md)。
- 评测删掉失败引文或启动任务可能虚高。正式候选现在要求独立冻结的逐次产物索引及登记摘要。缺索引保持试用，错配拒绝评分。
- 局部分歧曾允许裁决者改写其他一致项。现在按每项关系和问题标记拒绝越界裁决。真实收尾错误和未决账目也不能被合成验收脚本报成成功。
- 旧在线装配断言要求正式工具暴露测试专用来源。在起点同样复现。保留对该来源可注册的检查，另断言正式流程隐藏它。

### B 最后一轮旧版中断后的修正

- `509bc52aa` 修正已预留但未发送的费用归类。仅在请求、准入、失败的本地链条完整、用量为空且没有相矛盾的派发或计费证据时识别这种拒绝。其余未知继续单列。预留次数、实际请求和费用分开统计。
- `fbdbde9cc` 给标准综合增加[按点拆分](context-admission.md)。增量审查发现多点限制说明合起来可能超出单次草稿容量，已分点保留。另修正关闭历史整理时整篇预拒多占一次调用，以及明知最低次数不足仍发送的问题。两种配置均检查仅余一次、恰够两次和需要修正但余量不足。最低次数拒绝已核对实际落盘事件。
- [现场复现](b-live.md)核对原请求与准入指纹。用同一批 22 张卡分别检查开启和关闭整理的新版综合，三份输入均通过，逐项核对全部卡与点级审核，回复为模拟。合成全图另查门检和封存。旧版最后一次仍记失败。尚无真实分点生成质量、跨点叙述一致性或费用收益结论。

### 公开历史交接和每次发送前的材料检查

- `85a9e5f15` 补齐局部整理后仍超窗时的公开上下文重建。重新核对原任务、成组工具结果、预算和续接能力。部署没有改写依据时停止。首次整篇报告明确被服务拒绝超窗也可尝试分点，已发次数照计。未打开部署私有状态持久化或服务端编辑。
- [模拟对照](evaluation.md)包括 16 组整理和 3 组公开交接。复审后加入剩余角色轮次、工具额度和被拒请求指纹的断言。获准重建的两组分别由 10,894 字节减至 6,753 和 6,817 字节，均完成，六次读取没有重复执行。真实 B 没启用整理，尚无相同条件下的真实模型收益测量。
- 复核覆盖取消后仍在等待计数的工作线程。可证明未发的迟到事件会修正计量。没有明细时间线的旧记录仍可读取。`b7e145a37` 补上同批工具之间的复核和失效配对的恢复拒绝。原始工具组保持完整，已派发的操作不能撤回。
- 综合阶段另经[发送前检查](../../backend/src/novelty_agent_framework/workflows/report_materials.py)。增量审查发现仅凭当前文件重建读取会漏掉原任务撤权、同页换段和来源变化。现对照任务回执、版本、来源资格及目标排除，拒绝空选段和冲突的同名读取。相同重复读取和审阅辅助材料仍可按各自权限保留。整篇、分点、修正、收到草稿后均覆盖材料变化。检查增加本地读取开销，不能锁住最后一次检查后发生的外部变化。

在工作树根目录用 `PYTHONPATH=backend/src:. PYTHON_DOTENV_DISABLED=1 python docs/agent-refactor/recheck_report_materials.py` 可复核四份到达综合阶段的 B 存档。每份连续两次按现行规则核验，仅读本地。下表是每份输入的记录数。两次检查不重复计数，也不能折算成独立引文或评审票数。

| B 复测材料 | 采纳范围内的卡 | 调研证据 | 审阅增量 |
|---|---:|---:|---:|
| 标准 1 | 2 | 7 | 2 |
| 标准 2 | 7 | 15 | 14 |
| 旧版 1 | 12 | 31 | 47 |
| 旧版 2，原运行在综合前被窗口准入拦下 | 22 | 50 | 102 |

[消息顺序复核](audit_message_order.py)在已封存且获准回放的工作流上按实际发送请求检查角色，按调用所在范围和 ID 序列核对后续返回。命令为 `PYTHONPATH=backend/src:. python docs/agent-refactor/audit_message_order.py <运行目录> --paper <论文编号>`。历史重复展示单列，不重复计算同一次原生答复。没有后续展示、无法区分的 ID 或缺失正文保留未知。它不能单独证明调用参数、来源资格或工具实际执行。

下述双点样本的旧版 25 次、标准版 20 次请求均没有后置 system。标准版 7 次原生调用答复均找到完整配对，历史中共展示 13 组。旧版该样本无原生调用答复。六次 B 的 623 份请求在此回放接口下没有正文，不能据此给出角色比例。

## 固定版本的补充核对

`c6246bd42` 单独通过三项旧 Reviewer、FastAPI、装配和公开 arXiv 检索。见 `paired-user-check.log` 及 `live-user-check.log`。旧版 `run-74f7f5c9474d4097a1fcafa110ea93d1` 和标准版 `run-7ee674d2ae5846429c9a5e08cf7c7502` 的合成双点各回查 2/2，结果为 `remain_trial`。原件在 `outputs/refactor/paired-user-final/paired/`。同版本 DEV-4B 标准长文提取未通过格式检查，单列在[本地记录](model-check.md)。

## 实际回归范围

在本树的忽略目录导出 Git 提交，隔离开发者 dotenv，使用 Novelty Python 3.11.15。保留本地 Chromium 路径，显式启用本地 MinerU 离线权重。回归包括单任务、PaperInput、多点并发、补检回边和单页 PDF 经文本层与 MinerU 到封存报告。图回归以固定模型回复和合成来源隔离波动。

| 检查 | 结果 |
|---|---|
| 初始默认套件 | 2436 通过，11 跳过 |
| 第一批旧链与轨迹 | 2535 通过，11 跳过 |
| `8a63a5b08` 固定源码，含 MinerU | 3137 通过，11 跳过。日志 `outputs/refactor/release-check-02.log` |
| `530a2daa9` 三组检索改动前，含 MinerU 和 Chromium | 3140 通过，11 跳过，耗时 388.99 秒。日志 `outputs/refactor/release-check-03.log` |
| `75de616a6` 加入 FB4 | 3215 通过，11 跳过。日志 `outputs/refactor/release-check-04.log` |
| `c7b2ac643` 逐条绑定原始排名，含 MinerU 和 Chromium | 3216 通过，11 跳过，耗时 369.17 秒。日志 `outputs/refactor/release-check-05.log` |
| `307f0606e` 修正普通路线截取和失败状态，含 MinerU 和 Chromium | **3225 通过，11 跳过**，耗时 380.30 秒。日志 `outputs/refactor/release-check-06.log` |
| `fbdbde9cc` 加入标准报告分点和预拒计量修正，含 MinerU 和 Chromium | **3254 通过，11 跳过**，耗时 955.86 秒。日志 `outputs/refactor/release-check-07.log` |
| `85a9e5f15` 公开交接与角色材料复核 | 3362 通过，11 跳过，耗时 1028.35 秒。日志 `outputs/refactor/release-check-08.log` |
| `f25aa97aa` 综合前核对任务和审阅回执 | 3363 通过，17 失败，11 跳过。失败集中在共用演示研究员的 14 项发布和 3 项额度测试。日志 `outputs/refactor/release-check-09.log` |
| `bc323b808` 补齐演示读取回执，含 MinerU 和 Chromium | 3381 通过，11 跳过，耗时 1084.45 秒。日志 `outputs/refactor/release-check-10.log` |
| `c6246bd42` 运行时 user 状态与纠正，含 MinerU 和 Chromium | **3454 通过，11 跳过**，耗时 1021.78 秒。日志 `outputs/refactor/release-check-11.log` |
| 单独开启的四个 live 用例 | 修正旧断言后 4 项通过。包括 FastAPI 纠错、工具装配、真实 arXiv 和一次 GPT 规划接真实检索，返回 1 条候选。两个 pytest 已导入模块的断言重写警告。日志 `outputs/refactor/live-extra2.log` |

早期的四项 live 用例在全套中按默认设置跳过，装配测试的修正见 `578f4da3e`。另有三项旧 Reviewer 测试通过下述原件恢复核验。硅基流动的合成问候实测返回 HTTP 402，未向该服务发送论文做提点或 OCR。本地连接恢复后的协议和长文测试见[部署记录](model-check.md)。各次实测按各自版本记录，不把补测计入同一轮全套通过数。

在 `c7b2ac643` 上单独补核了 11 个跳过项中的 6 个。三项旧 Reviewer、FastAPI、工具装配和真实 arXiv 检索均通过，日志见 `outputs/refactor/archive-regression-fb4.log` 和 `outputs/refactor/live-fb4-check.log`。特定的付费 GPT 规划测试只在早期版本单独通过。本版另有真实 B 试跑。剩余四项依赖外部模型或真实稿件。

在 `307f0606e` 上再次通过相同六项补测。记录为 `outputs/refactor/paired-window-check.log` 和 `outputs/refactor/live-window-check.log`。五个其余跳过项未在此次版本重跑。没有把早期的 GPT 实跑算作修正后的在线报告。

在 `fbdbde9cc` 的同一导出上补测，三个旧 Reviewer 用例、FastAPI、工具装配和公开 arXiv 检索均通过。Reviewer 模块共通过四项，其中一项已在全套中运行。另五项涉及付费研究调用、本地模型阅读和硅基流动相关实测，未在该版本运行。两份日志为 `outputs/refactor/paired-report-check.log` 和 `outputs/refactor/live-report-check.log`。文档目录下后来增加的核对脚本单独运行，不计入 pytest 数字。

```bash
export PYTHONPATH=backend/src:.
export PYTHON_DOTENV_DISABLED=1 PYTHONDONTWRITEBYTECODE=1 HF_HUB_OFFLINE=1
export NOVELTY_TEST_MINERU_PYTHON="$HOME/miniconda3/envs/mineru/bin/python"
export PLAYWRIGHT_BROWSERS_PATH="$HOME/.cache/ms-playwright"
python -m pytest -o addopts= -q -rsf --tb=short -p no:cacheprovider
```

### 补核旧归档

默认导出不包含旧 Reviewer 原文。按测试夹具指定的两条路径，从本分支历史 `faf1d332dc5d9b51a6bbf217bee2a893d62de773` 取回当时的 Git 对象，在隔离副本逐条查到指定引文。两个文件的 SHA-256 分别为 `b3321b72594e44b338cf5a1fddb050814ac7a7c059b25e23fb06e74f17bf6f59` 和 `69987abde5b6bc1c6385816508663c3282fdfd1c6d318c4e18eb4aff10810f5e`。单独执行 `tests/test_reviewer_benchmark.py`，四项通过，其中一项已在默认套件通过。记录见 `outputs/refactor/archive-regression.log`。检查后移除本次临时原文，未重新入库。

### 三组检索改动前的双点复跑

在 `530a2daa9` 独立导出中复跑，按[配对脚本](../../tests/fixtures/agent_legacy/compare_runs.py)回查两份报告。旧链与标准链分别为 25 和 20 次固定回复，均回查 2/2。旧链两点均否定新颖性，标准链两点均因日期不明保留裁定。输出为 `outputs/refactor/pair-final/outputs/refactor/pair/paired/`。没有把早期匿名评审票移到新运行。

| 组 | 运行 | 报告 SHA-256 |
|---|---|---|
| legacy | `run-6e4bee8bbd5f41a2aebc261ba1134393` | `244a03a1bd1dc5aa9751276bcf1f36dfe6f9d6632fe4ff10b8816a02d8cb818a` |
| standard | `run-a7208aba38064fa49d1a963ab7022238` | `842051777cf24c6947c0f31e51024b2deb8ca47039c91248617a0f6a9c5bf77d` |

### FB4 定稿后的双点与历史复核

在 `c7b2ac643` 的独立导出上再次核查。旧 Reviewer 四项均通过，其中三项是补齐原件后单独运行的跳过项，日志为 `outputs/refactor/archive-regression-fb4.log`。双点配对仍为两组各 2/2，日期未知时旧链给出两项否定，标准链保留两项裁定。实际运行分别是 `run-38759518d8dc49e1b1a2cf4cca67f510` 和 `run-f866ef2bcb364989b9fe916f95bfda6b`。新记录位于 `outputs/refactor/paired-fb4-final/`，未复用旧评审票。

### 普通路线修正后

`307f0606e` 从独立导出重新生成双点报告。旧版 `run-4629ad30acd84ad7a1b82f83cfe92e64` 和标准版 `run-70e27d0fc1f64f9eababaac2b9046c3a` 各回查 2/2，日期未知时的裁定差异仍在。配对输出在 `outputs/refactor/paired-window-final/paired/`，评分器返回 `remain_trial`。

[真实 B 核对](b-live.md)另列逐次派发、按角色触顶、原文和时间问题。[复算脚本](recheck_b.py)也用原始检索式和候选顺序核对普通路线修正。它只在内存中重放查询选择。两处本来可供其他点复核的材料仍被遗漏，不能据此宣称特征覆盖达标。

### 报告分点修正后

`fbdbde9cc` 的普通双点合成对照也重新生成了两份报告。旧版 `run-371a9b288cfd47ab9cbdac00600526b6` 仍给出否定，标准版 `run-3b88aeea70e44fca84371bd4ca17919b` 仍标记证据不足。各回查 2/2，配对记录在 `outputs/refactor/paired-report-final/paired/`，结论为 `remain_trial`。

[多轮历史对照](evaluation.md)额外执行 16 组，连续复算一致。审核后改用完整序列化请求字节，并核对模拟传输收到的请求、交接索引和分页回查。移除一条草稿支持卡或改动预期计数的负例会使 B 分点复现失败。六份真实启动清单和事件也已复查，均未开启标准历史整理。

### 交接和报告回执修正后

开发中有两次工作流测试检测到并行改动使启动源码快照不一致。固定源码后原工作流文件的六项均通过。第九轮独立导出另有实际回归失败。演示研究员此前直接构造引文，未保留读取结果。新增检查因此在预期的发布或额度检查之前拒绝综合。`2d0944e4a` 改为实际读取演示原件并保存回执，增加原文与读取散列断言，保留原有发布保护。修正后两份测试文件 45 项全部通过，见 `outputs/refactor/publication-budget-rerun.log`。

`bc323b808` 另在[本地长文读取测试](../../tests/test_live_point_paper_reading.py)支持明确选择本地配置和单次等待时长。默认设置保留。实际使用的配置、超时和复测结果见[本地部署记录](model-check.md)。

同一提交的第二份独立导出单独通过三项旧归档补测、FastAPI 纠错、工具装配和通用词 arXiv 实际检索。旧归档套件还重跑了一项原先已通过的用例，不重复计入补测数。日志为 `outputs/refactor/paired-handoff-check.log` 与 `outputs/refactor/live-handoff-check.log`。两份旧材料按散列核验，测试后移除临时副本。

其余五个跳过项包括三项硅基流动、一次真实规划加检索和一项本地长文读取。本轮未再发付费规划或硅基流动请求。本地读取已单独启动，结果按实际角色和模型记录。全套之后只扩展了该项实测入口和复核文档，生产代码保持一致。

普通双点合成对照也已复跑。旧版 `run-da2ee1898998428eaad457051aec8222` 对两点都判为不新颖，标准版 `run-5a95b241020c4a1fbb99275fa6814b6a` 对两点均给出证据不足。两组各核对 2/2 处引文。配对结果在 `outputs/refactor/paired-handoff-final/paired/`，仍为 `remain_trial`。此输入缺少目标年份，固定回复不能判断哪个系统在真实材料上的平均质量更好。单因素离线消融与 `f25aa97aa` 输出一致，见 `outputs/refactor/ablation-bc323b808/observations.json`。

## 环境分项

- **GPT**　凭据由主工作树按用户指示复制至本树，Git 忽略，权限 0600。[部署、实发对照与费用](gpt-check.md)分列实测用量和未知账单。
- **本地模型**　22:06 从 Windows 和 WSL 直连本机 8000 端口均已恢复。DEV-4B 通过 65536 配置和思考开关核对，摘录后出现错误调用，保留原前缀。详见[部署复测](model-check.md)。DEV-9B 未加载。未切换或重启远端服务。备用硅基流动的单独问候请求返回 HTTP 402，无法确认可用于推理。
- **检索**　[arXiv 两通道实测](retrieval-check.md)共 7 次 HTTP 200，逐项对账，只有 API 前三包含目标。Springer 返回 403，其他未启用通道无可用性结论。
- **PDF**　真实本地解析已测合成样例。后续另按明确授权跑了 [B 的双语摘要和实时检索](b-live.md)，没有向模型发送候选 PDF 或 B 全文。三组概念按 [FB4](fb4.md) 处理。
- **预检**　[84 组配置检查](preflight.md)中，GPT 28 组、DEV-4B 21 组通过，仍有计量警告。DEV-4B 七个状态组及 DEV-9B 28 组因缺少部署证据而拒绝。入口外的解析、初始化与账户全局预算需独立管理。

## 最终代码与正式对照

- 2026-12-05 对最终代码 `bd34a0653` 独立导出执行全套回归，3,628 项通过，11 项跳过。套件包含隔离环境中的 MinerU 与 Chromium 测试。日志为 `outputs/refactor/release-check-14.log`。同一版本另补跑了三项缺归档的旧 Reviewer 检查和一项 FastAPI 检查，均通过。双点合成旧新版也各自回放成功，结果在 `outputs/refactor/paired-handoff-14/paired/`。
- [正式对照](holdout-result.md)完成 12 次派发。AI 独立双评及裁决已复算，预算对账已完成。人评材料已封存待核。三格失败均从原始请求及错误证实无封存报告。三格的独立索引缺口照录。
- 初次登记因提点轮数不足中止一格。两组以共同提高轮数的修订方案重新登记，前两格已发生费用照计。见[修订记录](holdout-amendment.md)。
- [修复后补测](holdout-result.md#修复后补测)中 LOHRec 的提点审核通过，SparsePool 仍因语义矛盾被门控拒绝。补测使用已接触材料，与正式评估分开。
- T04 的本地合同夹具通过，完整跨部署实测仍有未验证项。DEV-9B 待可验证部署，DEV-4B 长文结构化输出及状态与追问的组合仍失败。实际历史整理的节省也未由本次正式对照测量。见[本地模型](model-check.md)、[窗口与整理](context-admission.md)。

[筛查](sample-screening.md)覆盖 17 篇候选、401 页。[历史记录](sample-history.md)确认这 17 篇都曾实际运行，作为开发与历史对照。正式试验另取三篇，由 AI 双评。较大独立保留集、真实人评、完整独立索引及预登记质量下界仍是发布证据缺口。发布试用判定见[评测方法](evaluation.md)。
