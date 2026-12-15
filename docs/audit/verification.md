# 基线、验证结果与后续实验

[审计摘要](README.md) · 2026-12-15 · 审计源代码 **3543c4a1d1dd0ea6d34f0a0e466b4b17f4e119df**。项目根目录执行以下命令。审计脚本从本次文档提交取得；其生产代码与上述基线相同。

## 1. 基线选择与历史复核

- Ubuntu WSL 仓库 Novelty-Multi-Agent-Framework。开始时当前分支 fix/task-pipeline-20261214 指向本地最近提交，无上游，远端没有同名分支。git worktree list 共五个工作树，其余分别为 agent-refactor、frontend、frontend-formal 和 trace-comparison 的工作树。未迁移、切换或审核其他工作树内容。
- 本地 main 和远端 main 同为 a5bdc71ae654346972762b0d8dc954c177d05cc6。git rev-list --left-right --count origin/main...HEAD 得到 0 和 39。远端 baseline/novelty-20261214 为 dc1b448ac197d4fa5c9803c2e741cc526dd211db，本地开发线再前进五个提交。推送前通过 git ls-remote --heads origin 核对全部 51 个远端头，均与对应本地跟踪引用一致。
- 以开发 HEAD 建 audit/nova-architecture-20261215，未重新合并 main。开始时无已跟踪文件变化。三组未跟踪材料 docs/experiments/runtime/MF2033k6lC_2026-12-13/、docs/golden-retrieval-benchmark.md、examples/golden/ 留在原工作树，未用作版本化基准。测试在含这些本地文件的工作树执行，未做全新克隆复跑。
- 现行入口为 [AGENTS.md](../../AGENTS.md)、[架构](../agent/architecture-and-harness.md)、[契约](../agent/contracts-and-codes.md)、[运行配置](../agent/runtime-and-models.md)。历史目录只用于追溯，未作现行规范。检查范围以正式后端为主，未审查前端、部署、全部 Provider 实现或全部历史运行原始载荷。

|旧材料与基线|本次如何使用、哪些结论改变|
|---|---|
|[分支集成核查](../archive/integration/researcher-migration-audit.md) 2026-11-30，f02f2ac2f7cf3a0434756f43c8501133aa2264d8|回答当时哪些能力已并入。Reader、分卡及来源绑定仍有对应实现。旧 Planner 默认模式不能沿用，当前按 FB4 追踪。旧任务中的 Harness 软退役计划仅是兼容背景|
|[运行审计](../archive/runtime/2026-12-14-novelty-audit.md) 对照 a5bdc71ae、dc1b448ac、2333e89b7|六次混合运行和空卡问题只作历史观察。e8947efa9 隔离特定坏草稿，48723c1cf 消除规划批次屏障，3543c4a1d 补交错测试。旧“单个坏草稿取消整篇”不能泛化到当前主链；全坏或传输错误仍可停止。重复补检 ID 的每例根因未定|
|同一审计的读取、预算、Luna、诊断与命名空间条目|记录开关从静态风险升级为边界复现。固定窗口已重现动作生成；碰撞策略有源码和测试依据。Luna 包装和 Compact 兼容有现行代码，未重跑线上请求或旧摘要。相同读取 ID 不足以证明重复计费或采用。未见将 reference_search 加入引导菜单的授权或必要性|
|[基线](../baseline-20261214.md)、[Compact 回放](../compact-trace-replay-20261213.md)、[预算实验](../reviewer-budget-20261213.md)|历史请求重建与单篇七组 Reviewer 实验解释了保留前缀、独立预算与对账的原因。预算实验共享部分输入、每组一次，没有人工金标。事件流节省比例不能用作系统总性能或重复建设比例|
|[点级实验与压缩决策](../reviewer-reason-first-20261214.md)，237d630ac|沿用“缺少收益证据，暂缓语义压缩”的判断。只有测出上下文瓶颈后再做对照。检索到 9 月检索修补、Reviewer 契约和 Harness 配置实验归档，未将其中源码快照计入当前静态分析|

本次新增范围为运行开关对照、失败类型反例、参数生产与消费复核、现成检查点模拟及跨框架成本比较。没有重复既有论文实跑。

## 2. 实际执行

```bash
conda activate Novelty
PYTHONPATH=backend/src python -m pytest -m 'not live' -q
PYTHONPATH=backend/src:. python -m pytest --collect-only -m 'not live' -o addopts='' -q
PYTHONPATH=backend/src:. python -m pytest -m 'not live' -o addopts='' -q -rs \
  tests/test_{reviewer_benchmark,fb4_task_isolation,pipeline_interleaving,web_model_budget,provider_budget_scopes,compact_trace,reader_namespace_chain,report_partition_budget,automatic_reader,context_admission,recovery_closure}.py
PYTHONPATH=backend/src:. python -B docs/audit/probe.py
PYTHONPATH=backend/src:. python -B docs/audit/replay.py
```

完整回归退出 0。pytest 默认配置叠加 -q 后只显示进度，统计为 **2591 通过、3 跳过**，另以收集命令交叉核对 2602 项中选择 2594 项，排除 8 项。11 文件复跑 **130 通过、3 跳过**，5.20 秒，属于前者子集。无付费模型实验，无外部推理账单。

|现有证据|覆盖与局限|
|---|---|
|test_fb4_task_isolation.py:31–83、test_pipeline_interleaving.py:17、test_recovery_closure.py|单坏、全坏、传输、同名异点、交错汇合、补检闭环。未证明生产负载吞吐及任意中断恢复|
|test_provider_budget_scopes.py:31–122、test_web_model_budget.py:16–146、test_report_partition_budget.py:72|并发任务、阶段隔离、账本与未知费用、报告保留。新增探针补充记录开关维度|
|test_automatic_reader.py:38–108、test_reader_namespace_chain.py:146–289、test_context_admission.py:273、354、test_compact_trace.py:35–122|自动动作、命名空间、计量不匹配、取消、Trace 与拒绝。不能替代真实模型的菜单遵循率|
|tests/fixtures/reviewer/benchmark.json、test_reviewer_benchmark.py:10–60|缺少旧 backups 原文，20、48、56 行三项跳过。30 行统计测试通过，标注仍待人工核验。不可声称已验收证据质量、召回率或跨论文精度|

**静态分析**。用 Python ast.parse 解析 git ls-files 选出的 backend 下 198 个与 tests 下 175 个 Python 文件，均成功。枚举直接调用，按函数名回读工厂、运行管理器、Harness、工具和 Provider。排除 docs 中历史源码；这是语法和调用点清单，不是完整的动态可达性证明。可复现核心扫描如下。

```bash
python - <<'PY'
import ast, collections, subprocess
paths = subprocess.check_output(['git','ls-files','backend/*.py','tests/*.py']).decode().splitlines()
print(collections.Counter(p.split('/')[0] for p in paths))
names = {'ToolCallHarness','current_runtime_artifacts','RuntimeArtifactManager','reserve_provider_request','build_workflow'}
for p in paths:
    tree = ast.parse(open(p, encoding='utf-8-sig').read())
    for n in ast.walk(tree):
        if p.startswith('backend/') and isinstance(n, ast.Call) and ast.unparse(n.func).split('.')[-1] in names:
            print(p, n.lineno, ast.unparse(n.func))
PY
```

## 3. 新增最小实验

### 记录与计量

[probe.py](probe.py) 在临时目录直接注入不同 call_id 的 START 事件，物理请求使用同一个未分阶段作用域。分别设普通调用上限 1、物理上限 1，普通池耗尽后再进入独立点汇总上限 1。另起管理器将唯一额度预留给报告。允许记作 A，拒绝记作 D。

|enabled|trace_mode|普通两次|物理两次|汇总两次|独立预算回调收到的 START|预留后普通调用|
|---|---|---|---|---|---|---|
|开|关|AD|AD|AD|a、s1|D|
|开|开|AD|AD|AD|a、s1|D|
|关|关|AA|AA|AA|a、b、s1、s2|A|
|关|开|AA|AA|AA|a、b、s1、s2|A|

回调是记录 ID 的替身，未测实际费用。没有真实模型、网络或并发。探针还验证两种 _read 动作均生成 16000；14202 是比较阈值，未传入执行循环。attempt 改变未改变纠正键。现代 Reviewer 替身分别抛 ValueError 和 TypeError，均只收到一次 point 调用并产生 review_failed。此结果反驳了内部 TypeError 必然触发旧接口重试的猜测，未覆盖所有外围持久化异常。

### 已装 LangGraph 能恢复什么

[replay.py](replay.py) 用 LangGraph 1.2.10 创建同一超步的两个分支。右支先向图外列表写一次再抛错。无检查点时重新输入；有 InMemorySaver 时在同一 thread_id 以 None 续跑。两种方式最终状态都只有 left、right 两项。

|策略|左支外部写入|右支外部写入|
|---|---:|---:|
|无检查点，整次重启|2|2|
|内存检查点，同一进程恢复|1|2|

这证明本例中图状态正确与副作用只执行一次可分离。没有测试硬崩溃、生产节点序列化、跨进程或持久数据库。真实服务收到请求但本地没收到回执时，应记录未知结果并对账，不能仅凭本地去重键承诺外部只执行一次。

## 4. 后续可证伪实验（建议，未执行）

先冻结基线 SHA、依赖版本、profile 有效哈希、输入材料及命名空间哈希、动作与故障序列、并发上限和重试设置。每次只改一项。优先使用合成模型和本地工具，禁止自动付费回退。若以后需要在线质量试验，另行确认样本、模型、人民币上限和最大调用数；按调用记录输入、输出、缓存及推理用量，未知单列。

|问题|对照与故障|验收和停止条件|
|---|---|---|
|计量能否独立|当前实现对比分离后的准入，重复上表；增加两个并发调用争最后一份、Web 拒绝、同 ID 迟到 usage 和取消|记录模式不改变放行集合或额度。无重复扣费，未知账单不清零，预留和独立汇总符合声明。任何越限立即停止|
|最小删减是否安全|先移除正式链空计划透传，另一次仅统一旧配置映射。固定首轮和补检、旧显式注入、无任务、全失败样本|比较有效配置、计划绑定、失败码、任务覆盖、门控、报告引用及快照。发现外部非空生产者则保留入口适配|
|能否替换循环|原 Harness 对比一个候选 Runner 或 middleware，固定同一客户端替身；首读、失效选项、重复读、余额不足、工具失败、强制结束各一例|逐步比对选项、wire 请求指纹、工具顺序、调用数、作用域、来源与费用。任何越权、静默重试、外发或 Gate 变化立即停止。若必须保留完整旧循环则不推广|
|检查点能否替代手写恢复|原图重启对比持久 saver，分别在请求送达后、本地结果写入后、汇合前终止子进程。独立记录模拟服务收到的幂等键|不能丢已完成任务、重复采纳或沿用过期授权。分别统计重复物理请求与重复业务采纳。不可判定的费用必须留待对账|
|是否值得优化上下文或 Trace|同一脚本固定证据。分别只切换 Compact、自动首读、状态投影和 Reader 复用。若无公开开关，仅在隔离测试夹具替换对应策略|先验证合法动作和证据等价，再看模型轮数、前缀、文本字节、Trace 字节、CPU 与墙钟；自动首读允许预先声明的模型轮数差异。禁止关闭来源和完整性检查|

**性能设计**。建议每种离线处理在并发 1、4 下分别预热 3 次，再做 30 对交替顺序的测量。固定脚本、模拟延迟与缓存冷热，报告配对中位差、p95、峰值内存、落盘量和每次有效完成成本，附失败分母。样本少时尾延迟只作描述。一次候选未达到业务等价即终止，不持续调参。离线脚本不能衡量真实语义质量，后续盲评须另列同研究召回、独立先例、技术性未执行、有效读取、成卡和证据充分性。

**尚待产品决定**。关闭运行记录是否仍承诺硬限额，独立汇总是否要再受一个全局硬上限约束，旧 Mapping 和非空恢复输入是否仍有外部用户，恢复目标是同进程重试还是跨进程续跑。上述选择会影响方案规模，不影响当前已复现的路径差异。
