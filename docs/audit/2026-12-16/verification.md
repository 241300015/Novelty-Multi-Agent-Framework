# 验证记录、历史结论和下一轮实验

[决策摘要](README.md) · 2026-12-16。所有源码定位均针对 `eb8a6006eb34cd96b1dfb92bf1a7548a33516571`。下文 Python 短路径相对 [backend/src/novelty_agent_framework](../../../backend/src/novelty_agent_framework/)。审计脚本对基线行为做断言，其中包含希望未来消除的现象。

## 1. 为什么选这个提交

- 在主工作区检查分支、HEAD、工作树、远端引用和祖先关系。起点为 `archive/golden-runtime-20261215`，与 origin 同名分支 SHA 相同。`main` 与 origin/main 均为 `a5bdc71ae654346972762b0d8dc954c177d05cc6`，`git rev-list --left-right --count main...eb8a6006e` 返回 0 和 42。当前工作分支包含最近任务流水线、旧审计和 Golden 数据的连续历史。选择这条开发线，未将其他并行实验合并进来。
- 同一 Git 仓库登记五个工作树。其余分别是 agent-refactor、frontend-lunar-weave-ui、frontend-redesign、compact-agent-trace，对应 3e2cde26c、3d25dac0e、600723c1f、91b44755d。只在当前目录新建 `audit/nova-reassessment-20261216`。起点没有暂存和已跟踪改动。[此前留存说明](../../notes/runtime-20261213.md) 涉及的未跟踪运行档案保留原处，未用作本次输入或提交材料。
- 审计分支创建后、发布前比对了 46 个本地分支与 88 个远端分支。排除新分支，42 个同名同提交。`hyl` 和 `experiment/paper-sample-generalization-20261130` 的本地头在远端 `backup/local-20261215/` 下有对应备份，同名分支有差异。`snapshot/runtime-reasoning-trace-full-20261129` 的头 `bbeb7e8094ac85db0fdd0130256daaf7e15421d1` 存在于远端备份分支 `backup/local-20261215/bundle/runtime-reasoning-trace-full-20261129` 的 `snapshot.bundle`，提取后经 `git bundle list-heads`、`git bundle verify` 核对。这是带前置提交的归档，不是同名远端分支。未改写这些分支。
- 上次源码基线为 `3543c4a1d1dd0ea6d34f0a0e466b4b17f4e119df`，上次报告提交为 `d75fe85729aa49f82d47b89e068d7aea85d75f4c`。到本次基线只增 88 个文件，其中旧审计 7 个，Golden 示例 79 个，评测设计和归档说明各 1 个。两版本的 backend 树都是 `39c92135342a107d5d0c178d2986485a6897ee0b`，tests 树都是 `ad02f109a23afc03e54442d729fb88fb5a27e576`。这次补充的是跨组件实测和对照，不把新发现描述成版本回归。

## 2. 旧结论还适用吗

以 [AGENTS.md](../../../AGENTS.md)、[架构](../../agent/architecture-and-harness.md)、[契约](../../agent/contracts-and-codes.md)、[运行环境](../../agent/runtime-and-models.md) 作为查阅入口，逐处回到源码。历史文档只用来解释当时的设计与未决问题。

|记录与覆盖范围|本次判定|
|---|---|
|[11 月 30 日集成审计](../../archive/integration/researcher-migration-audit.md)，f02f2ac2f，以及[旧 Harness 清单](../../archive/runtime/harness_legacy_inventory.md)|分卡、Reader 来源绑定和兼容层都有后续实现。旧 Planner 默认模式已变化。软退役清单不能证明旧接口无人使用|
|[12 月 14 日运行审计](../../archive/runtime/2026-12-14-novelty-audit.md)，涉及 a5bdc71ae、dc1b448ac、2333e89b7|六次历史运行不能代替新版复测。e8947efa9 隔离特定 FB4 坏草稿，48723c1cf 取消批次屏障，3543c4a1d 增加跨点同名任务交错测试。单个坏草稿导致整篇取消的结论需收窄。全坏、绑定失败、传输异常另行判断|
|[12 月 14 日基线](../../baseline-20261214.md)、[Compact 回放](../../compact-trace-replay-20261213.md)、[Reviewer 预算实验](../../reviewer-budget-20261213.md)、[语义压缩决策](../../reviewer-reason-first-20261214.md)|说明为何保留稳定前缀、区分汇总预算、暂缓语义压缩。旧实验单篇多组且复用部分材料，不能推断总体质量或本轮延迟。未恢复原始归档或复跑付费实验|
|[受控动作 #19](https://github.com/241300015/Novelty-Multi-Agent-Framework/issues/19)、[架构跟踪 #49](https://github.com/241300015/Novelty-Multi-Agent-Framework/issues/49)|保留模型选意图、程序执行和可追溯交接的目标。暂停中的架构讨论没有决定必须实现哪种内核|
|[弃卡重入 #35](https://github.com/241300015/Novelty-Multi-Agent-Framework/issues/35)、[点内 Work 粒度 #36](https://github.com/241300015/Novelty-Multi-Agent-Framework/issues/36)|不能把问题单开启状态直接当成当前故障。485a02487 及 `tests/test_report_adoption.py:32–152` 对前者已有保护，本次 11 项通过。后者仍有业务决策空间，见[计数反例](coupling.md)|
|[Land-use 复盘 #48](https://github.com/241300015/Novelty-Multi-Agent-Framework/issues/48)，任务流水线基线|三次完成报告与各点评审证据不足可以并存。发现后未读、成卡额度用完、主动不成卡等不能合并为一种失败。仅复核既有记录，未重复运行。优先分段测量，再归因于检索或执行框架|

下表逐条复核[上次 F1–F7](../findings.md)，对有实际输入的地方补反例。

|条目|复核结果|新增证据|
|---|---|---|
|F1 准入依赖记录|成立，限定于运行守卫。Web 可另行拒绝|[真实客户端并发与双账本](budget.md)|
|F2 不可缩窗|压力条件下成立，示例总额度下这组材料可通过|[一字符临界点和多字节切片](reader.md)|
|F3 循环内的策略知识|成立。直接接工具节点会改变多动作执行集合|[实际 Harness 对 ToolNode](frameworks.md)|
|F4 共享状态寿命|attempt 变化而纠正键不变仍可复现，跨任务污染未证实。取消事件更新顺序另有差异|[共享状态](coupling.md)、[迟到用量](budget.md)|
|F5 参数与双装配|从可疑传参推进到实际别名、窗口、默认模式差异及两项消融|[配置与图更新](coupling.md)|
|F6 资源定位|兼容裸 ID 的回放与重新定位能分叉。未证明默认菜单发生错读|[命名空间对照](reader.md)|
|F7 故障恢复|合成结论在真实 Workflow 节点边界重现。普通已捕获错误另有语义|下文恢复表|

新增检查还包括 [Web 拒绝切换未收尾、结果归属错绑](architecture.md)、[FB4 生效档位及卡数驱动补检](coupling.md)。这些问题无法从旧版单组件探针直接推出。

## 3. 实际运行与复现

在 WSL Ubuntu、Novelty Conda 环境、Python 3.11.15 执行。依赖实装版本见[框架对照](frameworks.md)。保留审计目录，后端与测试必须与上述基线一致。历史盘点需要完整 Git 对象。脚本复用 tests 的固定数据和演示角色，不需要线上模型凭据。不要将含环境信息的配置清单加入版本控制。

~~~bash
conda activate Novelty
export PYTHONPATH=backend/src:.
export LANGSMITH_TRACING=false LANGCHAIN_TRACING=false LANGCHAIN_TRACING_V2=false
a=docs/audit/2026-12-16
d=$(mktemp -d)
python -B scripts/inspect_config.py --profile config/profiles/local-workflow.json \
  --isolated-config --entrypoint paper_input --output "$d/inspect.json"
python -m pytest -m 'not live' -o addopts='' -q -rs
python -B examples/golden/dataset/test_release.py
python -B examples/golden/test_budget_sweep.py
python -B -m pytest -q -o addopts='' tests/test_report_adoption.py
for i in $(seq 1 10); do
  python -B -m pytest -q -o addopts='' tests/test_pipeline_interleaving.py || exit 1
done
for f in docs/audit/probe.py docs/audit/replay.py "$a"/inventory.py "$a"/*_probe.py; do
  python -B "$f" || exit 1
done
python -B "$a/state_probe.py" --pairs 30
~~~

|检查|结果与不能推出的结论|
|---|---|
|隔离配置检查、AST 和历史|配置清单生成成功。后端和测试合计 373 个 Python 文件可解析，见 [inventory.py](inventory.py)。未做全程序类型证明|
|完整离线 pytest|**2,591 通过，3 跳过，8 排除**，274.11 秒。`tests/test_reviewer_benchmark.py:20,48,56` 缺旧版原文 backups。未运行 live，未将跳过项视为通过|
|交错调度|`tests/test_pipeline_interleaving.py:17` 四种组合独立启动 pytest 十次，40/40 通过。并发 1、2、3，三个点都使用 T-1，有慢规划和坏草稿。验证结果齐全、归属、归并和未执行披露。没有穷尽任意竞态|
|报告与调用预算回归|报告 11 项、[六组预算相关文件](budget.md) 73 项通过。与主套件重叠，不能加到 2,591|
|Golden|单独运行发布检查 5 项与预算回放测试 3 项通过。验证冻结数据、输入边界、计分及回放实现，没有模型答题成绩|
|探针|旧两项、新八项及盘点脚本均完成。覆盖预算、配置、阅读、跨任务成卡、异常、图恢复、状态消融和局部组件替代。实测中的模型、来源、时序和故障均为控制输入，未调用付费模型|

另做一次离线复核。在临时 Python 启动钩子中对 `socket.connect`、`socket.getaddrinfo` 和 `socket.sendto` 记录并抛错，按上面最后一个循环重新运行 11 个脚本。全部正常退出，未记录这些网络操作。该检查只覆盖本次脚本进程的 Python 审计事件，不覆盖子进程内的原生库，也没有用它检测整套 pytest。

## 4. 用当前主图做中断恢复对照

[graph_probe.py](graph_probe.py) 从 `tests/test_workflow.py:54,91,202,216` 复用单点两任务的夹具。真实 Workflow、LangGraph、任务持久化和渲染，演示角色、首轮空、最多一轮、并发 1，不访问外部元数据。每次研究开始时增加一次模拟物理请求预留。T-2 的故障设在研究结果写盘后、`plan_and_research` 向图返回前。另以正常执行和内部捕获研究异常为对照。

|路径|run 数|T-1 次数|T-2 次数|最终 attempt-1 文件数|结果|
|---|---:|---:|---:|---:|---|
|正常|1|1|1|2|均完成|
|T-2 普通研究异常|1|1|1|2|T-2 明记 failed，产生 research_task_failed，仍渲染|
|写盘后抛出故障，重新调用公开 arun|2|2|2|2|第一次中断，第二次均完成|
|相同故障，加 InMemorySaver，在同一 arun 内恢复|1|1|2|2|已成功分支免重跑，T-2 再次完成|

次数分别按 Planner、Researcher 和模拟物理预留核对，三者一致。各组最终都有两个报告路径。`workflows/novelty.py:248–333,524–536,618–648` 将计划和研究作为一个可调度的节点，捕获的业务失败已经是图的返回值。`1470–1493,1514–1529,1570–1609` 每次公开运行重新建运行身份和依赖。`persistence.py:839–855` 的尝试路径没有 run_id 维度，最终文件数会隐藏重复执行。`workflows/state.py:54–59` 的累加也不能用作副作用去重。

恢复组仅替换实例图，使用原 builder 编译带内存检查点的图，以初始 run_id 作 thread_id，同一次调用内用 `ainvoke(None, config=...)` 继续。和 [LangGraph 对成功兄弟节点写入的说明](https://docs.langchain.com/oss/python/langgraph/persistence)一致。默认反序列化提示若干 Nova 类型未注册。升级前应显式验证类型白名单和读旧快照。未测进程死亡、磁盘 saver、跨部署升级、真实收费或外部写入幂等性。

**下一步若确有恢复需求**　先确定逻辑操作 ID、每次传输尝试 ID、内容哈希和执行结果的提交点。分别在发出前、服务端可能已收到、文件已落盘、图已确认四处终止进程。针对无法核实结果的付费请求标记待对账，不能直接再次发送。只有验证跨进程可恢复、无静默覆盖、无重复采纳且历史版本可读取后，才考虑接入正式流程。

## 5. 同负载的记录开销

[state_probe.py](state_probe.py) 的 `--pairs 30` 使用需要补检的两轮四任务夹具，每次新建临时目录，单并发，研究替身每次等待 10 毫秒（`tests/test_workflow.py:111`）。两个模式各预热两次，之后交替先后顺序共 30 对，计时范围仅包含 `wf.arun`。每轮核对[十项可观察结果](coupling.md)。文件字节按普通文件 st_size 求和，不含其他工作区目录和磁盘分配开销。

|模式|耗时中位数|runtime 文件数中位数|runtime 字节中位数|额外归档文件数中位数|额外归档字节中位数|
|---|---:|---:|---:|---:|---:|
|Compact|222.02 ms|34|72,974.5|0|0|
|传统完整记录|443.50 ms|95|559,655|131|634,974|

每对先相减再取中位数，传统组多 221.26 ms，30 对均更慢。偶数样本中间两值取均值，所以字节中位数可有小数。`core/runtime_artifacts.py:1103–1153` 的传统路径另做归档，此处比较整个记录策略，无法把差额全部归因于消息压缩。两组都开启运行记录。没有把关闭计量作为性能优化。数据仅支持该离线负载下保留 Compact 默认值，不能预测真实模型等待、长论文磁盘占用、工作流吞吐或质量。

## 6. 继续实验的条件

[Golden v0.2.0](../../../examples/golden/dataset/README.md) 固定 S06、S13、S15、S16、S17，共 5 篇、10 个点、30 条必要关系、20 条摘要比较和 90 道判例。S13 和 S15 的 NP-2 未预选对照，应报 NA。v0.1.0 的 54 题在 `test_release.py:14–23` 通过答案校验。开发集不保证对未见论文泛化。[S17 设计](../../golden-retrieval-benchmark.md) 的 A 同研究召回仍待运行，B 仅有较早独立工作的历史参考回放，两者要分开评分。

下面是实验建议，尚未运行。第一阶段限定固定输入、无付费模型、无外部导出。记录提交、配置、模型响应脚本、数据快照和随机种子。每次只改一个因素，原始/候选方案交错运行。同一失败最多复核一次，原因未明就停止扩展样本。

|待验证假设|最小对照|验收或停止条件|
|---|---|---|
|更窄的预算接口足够|沿用预算探针，交叉开关、同点与异点、Web 次数或金额、并发 1/2/4、取消前后|放行集合不随记录开关变化，无超额或重复结算。预留只承诺可兑现的范围，任何上限被绕过即停|
|删旧更新不会丢兼容能力|两项独立消融后补非空旧计划、老检查点、补检、全坏草稿与报告预留|旧状态若有外部使用者，先迁移或保留适配。对照任务回执、恢复原因、证据来源和封存重渲染|
|Runner 或工具节点可降低维护成本|先做[原生工具的替代试验](frameworks.md)，固定 0、1、2 个意图、非法参数、过期句柄、工具超时。通过后才用同轨迹评估另一个 Runner|动作顺序、权限、拒绝原因、缓存前缀、来源和计量必须一致。无法删掉一份既有职责，或需要两个循环同时推进同一轮就停止|
|提高候选深度或按 Work 判定补检有收益|固定 10 点的输入，分别对照生效 K、单读缩窗和卡/Work 计数。先复跑三篇已有深度数据，其余明确缺样。独立记录命中、选中、读取、成卡、验证、采用各层的 Work 分母|对比每点新增已核实引用、错引、未覆盖关系、物理请求与读取量。没有足够深的原始候选则该档无效。不得把报告完成率当作质量提升|
|增加层次有性能收益|固定脚本模型、候选与延迟，单任务及 3 点并发各预热 2 对，再各测 30 对。记录每对差、p50/p95、峰值内存、传输次数、落盘与反读耗时，单列归档|先验收语义，再看时间和资源。尾延迟或额外传输上升时解释来源并复测，不以单次最优结果扩展迁移|

进入真实模型对照前另行确定样本、次数和人民币上限。按调用记录输入、输出、缓存命中与缺失用量，未知账单不能记为零。本轮未安排这部分。
