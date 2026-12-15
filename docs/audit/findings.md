# 耦合与变更证据台账

[审计摘要](README.md) · 3543c4a1d1dd0ea6d34f0a0e466b4b17f4e119df。短路径相对 backend/src/novelty_agent_framework/。P0 表示依赖该限额前应处理，P1 为下一轮局部改进，P2 为满足条件后再处理。优先级结合后果和已知触发条件，不代表故障频率。

## F1 · P0 · 准入与记录共用开关（实测）

**复现**见 [probe.py](probe.py)。记录开启时第二次模型 START、同一点第二次汇总、同一作用域第二次物理预留均拒绝。关闭后均允许。普通余额全留给报告时，关闭记录还会放行普通调用。切换 trace_mode 没有重现这种差异。

- 来源为 config/schemas.py:298–305 的 enabled、trace_mode、限额等，经 config/factory.py:525–545 或 794–806 装配。workflows/novelty.py:1514–1526 创建并激活管理器。
- core/runtime_artifacts.py:248–259 仅开启记录时建 run_dir。物理预留 460–490 在 disabled 或无目录时直接返回 0；预算键来自 stage_id 和子任务。模型守卫 622–630、记账 631–635 与 695–699、剩余汇总 576–582、综合预留 584–587 都依赖同一开关。tools/database_search/providers/common.py:122–124 是调用方之一。这里测的是准入，没发 HTTP。
- 反例是 backend/env/model_client.py:169–188 的独立预算回调。关闭记录时探针仍收到全部 START。services/model_budget.py:56–109 有自己的金额账本。不能把本结果推广为 Web 费用上限失效、Harness 本地工具上限失效或已有超支事故。
- 另一项容易误读的行为是 remaining_report_calls（574）加回独立汇总次数。workflows/novelty.py:899、926 选择是否开启此作用域。因此普通次数为 1 时可以再有 1 次独立汇总。这是有历史实验依据的分池设计，不能把普通额度直接标为总费用上限。

**最小处理**。将普通执行准入与物理预留放到 run 持有的计量对象，保留阶段及子任务作用域，即使不建目录也要分配阶段身份。START 检查与占位必须原子化，明确 Web 预留失败后如何撤销本地占位、重复 call_id 和迟到 usage 如何结算。不要仅删除早退条件，目录写入和计数目前相邻。若产品有意允许“完全无计量”，需单独命名并使受限入口拒绝。

## F2 · P1 · 能看见余额，不能表达合法操作（局部实测和源码）

以单读上限 16000、余额 14202 为例。config/schemas.py:142–152 → config/factory.py:738、762–763 → workflows/research_task.py:130–135 → ResearchReadingPolicy._read（workflows/research_reading_policy.py:165–175）。裸材料和候选记录两条路径实测均生成 16000。choices/selection（182–198）只给模型标签和选项，不能任意改数字。

core/tool_call_harness.py:328–330、394–395 可展示余额，728–765 在调用前按请求上限拒绝，提示缩小请求，满足条件时允许一次纠正。**拒绝符合上限，问题是部分菜单没有缩小动作**。并非所有读都受影响，结构化 request 分支有独立计算逻辑，复用也可能提前返回。没有在本次重跑整篇论文。

**最小处理**。给动作生成方只读的剩余额度，让单条可截断阅读先取合法最小窗口。引用定位、批量、续读和非文本对象须按各自契约处理。若剩余额度不可用，提供显式收尾。最终准入仍在执行边界。验收时用 0、1、14202、16000 边界和相同页的回放检查，拒绝前不能发生 I/O，不能靠放宽上限通过。

## F3 · P1 · 循环与领域策略相互知道实现细节（源码）

- core/tool_call_harness.py:126–142 的 ToolActionPolicy 声明了定义、解析、选项、选择及观察。实际还使用预算轮次、最终输出选项和执行作用域（283–289、413–433、587、697）。一些是条件扩展。只照基础协议实现新策略无法从类型签名获知全部可选行为。
- 同文件 615–662 处理 Reader 回放和检索后阅读，737–741 越过注册表读取 reader_tool.reader.max_chars_per_read，770–775 以 search_plan 序列化内容参与数据库缓存键，831–872 处理图片与检索结果。改 Reader 内部包装层可能影响计量，改 SearchPlan 序列化可能改变复用。这些是具体的联动点。
- **不宜机械合并**。schema 检查、策略允许、目标论文排除、累计预算和执行后实际字符核对覆盖的威胁不同。自动首读也必须通过它们。参见 tools/researcher_registry.py:102–171 和 tool_call_harness.py:883。

**最小处理**。先把一种 Reader 操作的成本估算、复用条件和投影归回工具或策略，测试通用循环能否在不知道 Reader 内部字段时执行。保留原生工具与文本选项共有的准入。只有第二类工具需要同样接口时再推广，避免为每个 if 发明一个插件。

## F4 · P1 · 共享状态的实际寿命（源码与探针，事故未证实）

|共享对象|已知事实|需要查清的边界|
|---|---|---|
|ResearcherToolRegistry|tools/researcher_registry.py:32–36、122、139–171、356–366。目标排除集合按 run 和 paper 共享。待纠正记录还带 point、task、tool。探针改变 attempt，键相等|是否允许上一轮未消费记录被同键下一执行取走？标准补检会检查重复任务 ID，不能仅凭键相等推定串写。以取消后同键重入、异点同名任务做正负对照|
|ModelRegistry|backend/env/model_client.py:824–846 缓存同别名客户端；344、435–460 在精确计量不符后使后续测量不可用。tests/test_context_admission.py:354 明确覆盖后续失效|这是保护性行为。需确认故障应按后端、别名还是运行隔离。并行分支可能共用同一别名；Web 每次重新建工作流降低跨运行影响|
|隐式调用上下文|core/runtime_artifacts.py:89–129、290–302 和 backend/env/model_client.py:674–704 用 ContextVar 与 copy_context 传递当前对象。上下文复制不深拷贝管理器|直接实例化工具或改用不传播上下文的执行器可能失去计量。对有副作用的工具显式提供限额和作用域，日志标签可保留隐式传递|
|同时存在的两种状态|workflows/novelty.py:1528 条件初始化 HarnessRunState，workflows/state.py:39–81 提供图状态|状态栏、已验证证据、累计预算各有来源。不要令状态投影成为唯一恢复数据，也不必全量复制入图|

## F5 · P1 · 可删减的参数链与双重装配（源码和 Git）

**空恢复计划**。workflows/state.py:70 声明 recovery_search_plans，novelty.py:518 向每个分支传整张映射，541–543 若命中则跳过 Planner。当前补检写入点 1211、1285、1302、1321 全给空字典。历史 e78517e58 将原来写 plans 的路径替换为触发式 Coordinator，保留了读侧。tests/test_recovery_closure.py:180、269、443 和 test_supplement_coordinator.py:119 断言空值。正式主链未找到非空生产者。先检查外部直接注入 state 的调用方，若无兼容需求可成组删除。保留实际有值的 recovery_directives。

**双装配**。config/factory.py:281–311 区分 ApplicationConfig 与旧 Mapping。修改 Reviewer 汇总额度涉及 388 和 683 两个映射点，Reader 在旧路径 450、476 分别取 reader_cfg、budget_cfg，正式路径 738、762 共用 reader。是否产生差异取决于实参。建议将旧输入先规范化为同一份有效配置，对照模型选项、工具集和预算后再减掉旧分支。现有实验入口还在使用 build_workflow，不支持直接删掉公共函数。

**反例**。services/workflow_service.py:427 → config/factory.py:581 两次 prepare_startup。config/experiment.py:379–394 的第二次校验之前的清单与源文件；不可按同名调用次数判断浪费。workflows/novelty.py:759、788–800、956 的旧 Reviewer 桥也未在内部 TypeError 对照中造成批量重跑。

## F6 · P1 · 资源定位策略不一致（可复现行为，错读未证实）

tools/reader.py:147–163 对裸 ID 调用 tools/reference_reader.py:30–45，依次查询研究库和目标论文参考库，首个命中胜出。tests/test_reader_namespace_chain.py:228 固定了这一兼容行为。Reviewer 在 tools/reader.py:355–361 要求授权目录中唯一命中。两库同名合法，材料内容或标题相似都不能推断身份。

建议对新菜单将选项绑定到已授权的命名空间和材料版本，旧裸 ID 保留明确的兼容测试。用同名不同内容、仅目标库、两库各一项、旧授权后材料更新四种情形检查 Reader → Builder → Validator → Reviewer → 封存链。不要向模型开放文件路径或让其猜命名空间。

## F7 · P2 · 故障恢复需要先定义提交单位

图层保留有效兄弟任务、模型层的传输切换、工具层纠正、领域层补检各处理不同故障。workflows/novelty.py:524–536 将规划和研究放在同一节点，backend/env/model_client.py:686–704 允许异步取消后底层线程继续。若直接给整个节点套自动 retry，已发出的模型或工具操作可能再次发生。[合成实验](verification.md)说明机制，未证明目前发生过重复收费。只有确定恢复到哪一步、哪些操作可重放、谁结算迟到结果后再启用自动恢复。

## 用历史提交复核变更范围

在仓库根执行 `git show --stat <提交>`，再对对应文件运行 `git show <提交> -- <路径>`。以下只描述变更实际触及的边界，一个提交可含多个目的。

|变更|已发生的联动|下次最小回归|
|---|---|---|
|d432b35f3 唯一动作自动首读|策略和 Harness 同改，关联 automatic_reader、gpt6_luna_compat、researcher_card_selection_integration 三个测试文件|比较自动与显式选择的真实读取、轮次、模型次数、前缀和工具父事件|
|f313f82ce Reviewer 阅读与汇总隔离|配置 schema、loader、双工厂、Reviewer、读取参数和实现、图、计量、持久化、实验 profile 都涉及|分别只改阅读窗口和只改汇总额度，检查有效配置、点级余量、总费用及报告预留，不把整批改动都归因于一个字段|
|e8947efa9 → 48723c1cf → 3543c4a1d 任务隔离与交错|局部失败、图派发、恢复校验及交错测试。48723c1cf 的生产改动集中在 novelty.py 和 recovery_planning.py|慢规划、同名异点、单坏草稿、全部失败与传输故障。该变更无需替换图框架|

可复查命令为 `git grep -n recovery_search_plans 3543c4a1d -- backend tests`、`git log -G recovery_search_plans -- backend` 以及 `git grep -n 'ToolCallHarness(' 3543c4a1d -- backend/src`。
