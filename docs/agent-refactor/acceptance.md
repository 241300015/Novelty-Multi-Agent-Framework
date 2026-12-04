# 分批验收记录

2026-12-04，分支 `experiment/agent-refactor`。**保持试用，默认 legacy。** 单次通过可检查协议和证据链。尚无正式保留集、真实论文同条件配对结果或可用于发布的质量下界。下表列出实际执行过的检查。未测的可选能力保持关闭。

## 六批的入口和边界

| 批次 | 落地和固定对照 | 仍有限制 |
|---|---|---|
| 1 基线与轨迹 | `625100e98` 为起点。[双点同名旧链](../../tests/fixtures/agent_legacy/README.md)保存 25 次请求及一次拒绝。详细日志和留存开关交叉核对。见[基线](baseline.md) | 仅获准且有正文的对象可以原样回放。用量缺失单列 |
| 2 模板与 Skill | `f2a09273b` 冻结角色目录、工具顺序、模板和来源。测试对照未加载、显式加载、重复和缺件 | 目录和部署变更须重新启动 |
| 3 原生工具与证据 | 从 [Researcher 单角色](../../config/profiles/agent-researcher.json)逐步切到[五角色](../../config/profiles/agent-standard.json)。测试普通任务、受限补检、单卡与点级审核、提点复核、单次规划、报告封存 | 保留旧入口和外层图。未验证跨进程并发写同一论文目录或突然断电下多文件整体切换 |
| 4 状态与 TODO | [追加状态组](../../config/profiles/agent-status.json)。时间、余额和授权来自运行时。版本冲突和重开有测试。离线对照关闭、追加、替换 | 替换仍需角色单独授权。TODO 不授予权限 |
| 5 部署与历史 | [GPT](gpt-check.md)实测公开文本，多调用、真实追问及两种历史改写通过。[本地](model-check.md)另列思考开关和断线结果 | 没有经验证的私有跨轮推理、签名历史或跨模型通用续接。不可证明时停止或交接。没有实现受限私有块的持久化服务 |
| 6 窗口与整理 | [整理组](../../config/profiles/agent-compression.json)。最终实发前逐请求准入，核对整组归档、摘句和回退。见[窗口检查](context-admission.md) | 文本上界为项目估算。未验证服务端编辑。摘要不能保证保留所有隐含限定。无法证明续接安全时仅记交接并停止 |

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

每组先核对输入和失败行为，检查变更后针对性复测。整合阶段再分开核对工程约束与任务书。下列问题在审查、失败注入或真实请求中暴露，相关回归随代码保留。

- 调试关闭时也必须预留硬限额。区分真实派发、发送前撤回和迟到回执。按请求取最终用量，修正逐笔舍入丢失小额和未知费用被当成零的问题。
- 不能只在下一次预留时发现超额。最后一次综合超过上界、受限用量未结清或写入未决时也阻止正式发布。退出运行隔离阶段上下文，迟到写者结束才释放锁。
- 恢复先核授权、材料、可信头和已扣预算。修正惰性回放期间到期或撤权仍可能交付正文的问题。撤回发送也不能污染后续前缀比较。
- 标准角色拒绝显式旧合同。改前缀需要肯定的部署证据。提交按作品和实际召回绑定，未获准材料不能通过复用进入账本。日期缺失时保留限制。
- GPT 暴露了工具根结构、规划语言、无裁定置信度和 Reader 地址反馈问题。保留拒绝路径，补足工具描述和可执行修正。见[分次实测](gpt-paper-check.md)。
- 评测删掉失败引文或启动任务可能虚高。正式候选现在要求独立冻结的逐次产物索引及登记摘要。缺索引保持试用，错配拒绝评分。
- 局部分歧曾允许裁决者改写其他一致项。现在按每项关系和问题标记拒绝越界裁决。真实收尾错误和未决账目也不能被合成验收脚本报成成功。
- 旧在线装配断言要求正式工具暴露测试专用来源。在起点同样复现。保留对该来源可注册的检查，另断言正式流程隐藏它。

## 实际回归范围

在本树的忽略目录导出 Git 提交，隔离开发者 dotenv，使用 Novelty Python 3.11.15。保留本地 Chromium 路径，显式启用本地 MinerU 离线权重。回归包括单任务、PaperInput、多点并发、补检回边和单页 PDF 经文本层与 MinerU 到封存报告。图回归以固定模型回复和合成来源隔离波动。

| 检查 | 结果 |
|---|---|
| 初始默认套件 | 2436 通过，11 跳过 |
| 第一批旧链与轨迹 | 2535 通过，11 跳过 |
| `8a63a5b08` 固定源码，含 MinerU | 3137 通过，11 跳过。日志 `outputs/refactor/release-check-02.log` |
| `530a2daa9` 最终代码，含 MinerU 和 Chromium | **3140 通过，11 跳过**，耗时 388.99 秒。日志 `outputs/refactor/release-check-03.log`。此后只整理验收文档 |
| 单独开启的四个 live 用例 | 修正旧断言后 4 项通过。包括 FastAPI 纠错、工具装配、真实 arXiv 和一次 GPT 规划接真实检索，返回 1 条候选。两个 pytest 已导入模块的断言重写警告。日志 `outputs/refactor/live-extra2.log` |

这四项在全套中按默认设置跳过，装配测试的修正单独见 `578f4da3e`。另有三项旧 Reviewer 测试通过下述原件恢复单独验证。共补核通过七项。其余四项中，硅基流动的合成问候实测返回 HTTP 402，未向该服务发送论文做提点或 OCR。本地模型测试仍受连接中断影响。各次实测按各自版本记录，不把补测计入同一轮全套通过数。

```bash
export PYTHONPATH=backend/src:.
export PYTHON_DOTENV_DISABLED=1 PYTHONDONTWRITEBYTECODE=1 HF_HUB_OFFLINE=1
export NOVELTY_TEST_MINERU_PYTHON="$HOME/miniconda3/envs/mineru/bin/python"
export PLAYWRIGHT_BROWSERS_PATH="$HOME/.cache/ms-playwright"
python -m pytest -o addopts= -q -rsf --tb=short -p no:cacheprovider
```

### 补核旧归档

默认导出不包含旧 Reviewer 原文。按测试夹具指定的两条路径，从本分支历史 `faf1d332dc5d9b51a6bbf217bee2a893d62de773` 取回当时的 Git 对象，在隔离副本逐条查到指定引文。两个文件的 SHA-256 分别为 `b3321b72594e44b338cf5a1fddb050814ac7a7c059b25e23fb06e74f17bf6f59` 和 `69987abde5b6bc1c6385816508663c3282fdfd1c6d318c4e18eb4aff10810f5e`。单独执行 `tests/test_reviewer_benchmark.py`，四项通过，其中一项已在默认套件通过。记录见 `outputs/refactor/archive-regression.log`。检查后移除本次临时原文，未重新入库。

### 最终代码的双点复跑

在 `530a2daa9` 独立导出中复跑，按[配对脚本](../../tests/fixtures/agent_legacy/compare_runs.py)回查两份报告。旧链与标准链分别为 25 和 20 次固定回复，均回查 2/2。旧链两点均否定新颖性，标准链两点均因日期不明保留裁定。输出为 `outputs/refactor/pair-final/outputs/refactor/pair/paired/`。没有把早期匿名评审票移到新运行。

| 组 | 运行 | 报告 SHA-256 |
|---|---|---|
| legacy | `run-6e4bee8bbd5f41a2aebc261ba1134393` | `244a03a1bd1dc5aa9751276bcf1f36dfe6f9d6632fe4ff10b8816a02d8cb818a` |
| standard | `run-a7208aba38064fa49d1a963ab7022238` | `842051777cf24c6947c0f31e51024b2deb8ca47039c91248617a0f6a9c5bf77d` |

## 环境分项

- **GPT**　凭据由主工作树按用户指示复制至本树，Git 忽略，权限 0600。[部署、实发对照与费用](gpt-check.md)分列实测用量和未知账单。
- **本地模型**　DEV-4B 曾通过 65536 配置和思考开关核对，后续 Windows 和 WSL 的健康请求均被重置。DEV-9B 未取得在线响应。未切换或重启远端服务。备用硅基流动凭据存在，单独问候请求返回 HTTP 402，无法确认可用于推理。
- **检索**　[arXiv 两通道实测](retrieval-check.md)共 7 次 HTTP 200，逐项对账，只有 API 前三包含目标。Springer 返回 403，其他未启用通道无可用性结论。
- **PDF**　真实本地解析已测合成样例。整图 GPT 检查用 PaperInput 和本地合成目录，未向模型发送候选论文。
- **预检**　[84 组配置检查](preflight.md)中，GPT 和 DEV-4B 共 56 组通过但有警告，DEV-9B 的 28 组因缺少依据而拒绝。入口外的解析、初始化与账户全局预算需独立管理。

## 正式对照仍需满足的条件

[筛查](sample-screening.md)覆盖 17 篇候选、401 页。两篇有历史使用记录，另外十五篇未确认无调参。先确认可用于外部模型和实时检索的材料、许可和未调参保留集。再冻结样本、特征和反证、预算及独立评审安排。没有批准前，不将真实论文送入付费对照。

[评测记录](evaluation.md)包含单因素离线试验、配对回放、失败与复算命令。另有[一篇合成样本的匿名机器双评](evaluation-replay/pilot/README.md)。它无法提供保留集的 95% 区间。正式试验仍需同材料离线配对、分时实时复测、独立双评和分歧裁决，按论文计算区间。只有完整硬门槛、引文逐条回查、预算和预登记质量下界均通过后才重新审议发布。

| 后续操作 | 启动所需信息 | 完成证据 |
|---|---|---|
| 恢复本地端点验证 | 可用地址、实际加载的模型 | 重新核对模型、窗口和模板，分别运行基础、思考和改写探针。只开放对应部署通过的组合 |
| 确定论文分组 | 允许外发和实时检索的编号、既往使用情况、独立保留样本 | 逐篇冻结用途、来源许可、标注与排除原因。无法证明未参与调参的样本不进入保留集 |
| 固定费用与重复次数 | 可接受的请求或费用上限、币种和适用单价 | 校验当前入口能实际执行上限。项目缺人民币单价时不能声称人民币额度已生效 |
| 开始正式双评 | 两位评审安排及分歧处理方式 | 独立保管盲号、产物索引与登记摘要，保留每位评审原票和有争议项的依据 |
