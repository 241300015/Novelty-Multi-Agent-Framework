# 预算、取消与执行记录复核

基线 `eb8a6006eb34cd96b1dfb92bf1a7548a33516571`。短路径相对 `backend/src/novelty_agent_framework/`。命令、`tests/`、`backend/` 和标出根目录的配置相对仓库根。

**预算方面建议先明确报告预留的承诺范围。** 在普通池显示还能调用两次的情况下，实际的 Coordinator 可以连第一次报告请求都发不出去。触发条件是 Web 另设全局尝试次数上限，且点级汇总独立计数。这是两个有效保护条件叠加的结果。不能通过放宽费用上限消除分歧。

## 一、一次模型调用对应哪些记录

```mermaid
sequenceDiagram
    participant A as 角色或 Harness
    participant C as ModelClient
    participant R as 运行计量与记录
    participant W as 可选 Web 账本
    participant T as Chat 传输
    A->>C: complete 或 acomplete
    C->>R: START 普通池或点汇总准入
    C->>W: 同一 START 检查次数并预留金额
    C->>R: 记录 START 与本次计数
    C->>C: 上下文准入
    alt 超限
        C->>W: COMPLETE 附错误
        C->>R: COMPLETE 附错误
    else 放行且未取消
        C->>T: TRANSPORT_INVOKED 后发送
        T-->>C: 响应体
        C->>R: RESPONSE_PARSED 可先带 usage
        C->>C: 校验 choices 和工具参数
        C->>W: COMPLETE 附有效响应或错误
        C->>R: COMPLETE 附有效响应或错误
    end
```

图示 START 两层均放行的顺序。Web 回调也会收到中间事件，但只处理 START、COMPLETE 和 CANCELLED。运行守卫在锁内先查本地限额，再执行 Web 回调和运行观察器。Web 拒绝时不会新增运行调用记录。两层分开保存，没有跨账本事务。依据为 `backend/env/model_client.py:169–187,395–450,462–487,526–539,563–583`、`core/runtime_artifacts.py:595–629,691–702`、`services/model_budget.py:56–107`。

|约束|来源与消费者|含义|
|---|---|---|
|普通调用与报告预留|配置经 `config/factory.py:794–806` 注入管理器。`workflows/novelty.py:472–474` 预留，`core/runtime_artifacts.py:567–609` 执行|普通余额为普通上限减累计记录次数再加回独立汇总次数，下界为零。预留数为可用普通余额和 max(2, 点数+1) 中较小者|
|点级汇总|文件 `config/agents/reviewer.example.json:17,23` 选 independent。图在 `workflows/novelty.py:897–926` 切换作用域，`agents/evidence_reviewer.py:481–487,507–517` 按剩余调用配置局部执行|共享池触及报告预留时可以提前结束点汇总。独立池按点扣除，同点跨轮共享。另有局部轮数、超时和最少两次调用的约束|
|Web 次数与金额|服务 `services/workflow_service.py:167–190,212–218,414–418,436–446`。账本 `services/model_budget.py:48–91`|只有设置金额上限才安装账本。正式 Web 工厂的尝试上限默认来自 profile 的 max_model_calls，可设为 none 仅限金额。金额依据请求 UTF-8 字节、最大输出和本地价格表预留，预留不循环利用，不等于真实账单|
|模型看到的全局剩余次数|接口 `backend/env/model_client.py:150–153`、`core/harness_status.py:69–85`|读取可选 Web 账本的剩余预留次数。无此字段不能推出普通池还有多少。反过来，普通池余额也不能证明下一次 Web 金额准入会通过|

## 二、四组离线对照

[budget_probe.py](budget_probe.py) 使用真实 Web 服务的预算安装入口、RunModelBudget、RuntimeArtifactManager、OpenAICompatibleChatClient 和临时文件。传输由 `urllib.request.urlopen` 替身完成，令牌计数器为合成值。没有向模型或数据库发请求。示例模型名只用于选择仓库中现有费率，PRICED 表示本地模拟用量可估价。

### B1　报告预留与独立点汇总

**实测**　普通上限为 4，Web 金额上限为 1 元，足以覆盖模拟请求。先成功一次，按单点预留两次，再成功一次。下一次普通调用按预期被报告预留阻止。随后按图中策略模拟汇总，独立模式做两次调用，共享模式在触及预留时跳过。最后进入 `synthesize_report` 阶段，调用真实 `NoveltyCoordinatorAgent.synthesize_draft`。合成使用同一个点、同一输入和同一传输替身。

|汇总模式|Web 次数上限|报告前普通余额|报告前 Web 剩余次数|报告草稿|实际经过传输替身的总次数|
|---|---:|---:|---:|---|---:|
|独立|4|2|0|Web 拒绝|4|
|共享|4|2|2|成功|3|
|独立|6|2|2|成功|5|
|独立|仅金额|2|无限定次数|成功|5|

**解释**　独立模式保留了两次普通额度，同样的汇总已经消耗了全局尝试次数。共享组通过跳过汇总保住了合成，改变了实际工作量。该结果不证明共享模式质量更优。另一条路径是分点合成和修复，`agents/coordinator.py:230–236,286–295,313–316` 也仅用普通余额预判，最终仍须经过 Web 准入。根目录 `config/profiles/openai-gpt6-luna.json:38,55` 同时设置了 210 和 independent。是否开启 Web 账本由运行环境决定，本实验未测实际部署。

**范围**　脚本 129–166 行使用模拟的前序调用及真实合成入口，未运行整篇 Reviewer、LangGraph 或 HTTP 服务。未测量此情形的线上发生率。真实 Web 入口还可能在图执行前的 PDF 处理阶段发起模型请求，见 `services/workflow_service.py:180–190,220–252`。两套计量的起点因此也可能不同。

### B2　记录开关与并发

**实测**　脚本 106–126 行让首个异步调用停在传输中，第二个调用竞争同一运行的最后一个名额。两者共用客户端和计量对象。独立运行每组，普通上限均为 1。

|运行记录|Web 次数上限|传输数|Web 预留条数|
|---|---:|---:|---:|
|Compact|2|1|1|
|完整|2|1|1|
|关闭|2|2|2|
|关闭|1|1|1|

这把旧版探针的手工事件扩展到了客户端异步调用。关闭运行记录令 `core/runtime_artifacts.py:622–635` 不检查也不更新普通次数。最后一组说明真实的 Web 保护仍可单独拒绝第二次。它不能替代运行计量，未启用 Web 费用控制时尤其如此。单次受控交错不证明所有并发都正确。

### B3　上下文拒绝与无效响应

**实测**　脚本 169–182 行将 Web 次数设为 1、普通池为 2。上下文组令 30 个输入令牌加 8 个预留输出超过 32。另一组正常返回 usage，但 choices 为空。两组首次调用均留下正额预留、普通余额 1，随后合法调用都被 Web 次数限制挡住。

|第一次失败|传输数|Web 状态|运行记录的计价状态|
|---|---:|---|---|
|上下文准入拒绝|0|failed_billing_unknown|USAGE_UNAVAILABLE|
|响应含用量但内容契约无效|1|failed_billing_unknown|PRICED|

第一组可确认没有进入 Chat 传输。第二组在校验响应前已取得 usage，运行记录能保留，Web 仅在完整 response 存在时估价。不可只凭 Web 的 failed_billing_unknown 将两组都计作已发请求，也不能将预留金额报告为实际消耗。该实验没有证明应给失败调用退还次数。

### B4　取消和返回的相对时序

**实测**　脚本 185–229 行借助事件控制先后顺序。先取消组延迟传输，待运行结束后释放。先完成组在生产记录器处理完 COMPLETE、异步调用者收到结果之前，利用追加观察器停住工作线程再取消。两组最终运行均为 INTERRUPTED，调用记录为 CANCELLED，记录到 10 个输入令牌，均仅一次传输。

|事件顺序|运行记录保留的细节|最终 Web 状态|Web 用量估价|
|---|---|---|---|
|取消后返回|late_completion 成功|response_received|PRICED|
|完成后取消|transport_completion_before_cancel 成功|cancelled_transport_outcome_unknown|PRICED|

后者同时出现“传输结果未知”和已有响应估价。原因是 `services/model_budget.py:96–106` 对取消事件直接覆盖 status。运行记录在 `core/runtime_artifacts.py:673–690,769–774,823–833` 额外保存完成顺序和迟到用量。这表明消费者需要区分调用者取消、传输是否已完成、用量是否可知和最终账单。没有看到重复收费或取消后恢复业务成功的证据。

## 三、变更建议、历史与回归

1. **P0，依赖硬限额或承诺收尾前处理。** 让计量独立于记录开关，保留锁内准入顺序。对 Web 设全局次数时，先明确报告预留是否也覆盖它。若要保障次数，汇总等非报告调用在最终占位处就需检查剩余全局名额。金额不足仍应拒绝。若只承诺运行普通池预留，明确显示两个余额并披露提前终止原因。不要用增加总上限作为通用修复。
2. **P1，收紧事件语义。** 将“尚未发送”“已发送但结果未知”“已取得用量”“调用者取消”分字段保存。保留 call_id 对账，晚到结果只能更新观测和用量。若未来调整预留回收，应先明确哪些失败可证明没有发出计费请求。检查已存在账本的 resume 兼容和不完整写入。无需为这些局部问题新建调度器。
3. **保留独立约束。** Git 的 `37ebed517` 支持金额单限，`331587135` 引入合成预留，`f313f82ce` 使点汇总独立，`82b24cab6` 追踪上下文准入与取消用量。它们解决不同问题。应统一能否发起下一次请求的判断，并分别保留资源单位与用途。

复跑命令如下。六个测试文件在本次环境中合计 **73 通过**。其中 `test_reviewer_budget_groups.py:35` 验证点汇总与普通余额，`test_usage_accounting_closure.py:50,101,184` 已覆盖取消时序及无效响应的运行侧计量。本次增量是将 Web 账本与这些路径放在同一次调用下对照。

```bash
conda activate Novelty
PYTHONPATH=backend/src:. python -B docs/audit/2026-12-16/budget_probe.py
PYTHONPATH=backend/src:. python -B -m pytest -m 'not live' -o addopts='' -q \
  tests/test_{llm_usage_tracking,usage_accounting_closure,context_admission,web_model_budget,reviewer_budget_groups,report_partition_budget}.py
```

脚本中的断言用于复现该基线的行为，不能直接用作修复后的期望。建议将后续验收改成跨记录模式的放行集合一致、Web 总上限不被突破、预留承诺可核对、已确认传输结果不被取消事件覆盖。

[返回决策摘要](README.md) · [验证与复现](verification.md)
