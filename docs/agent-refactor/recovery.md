# 故障核对和恢复范围

## 先区分三个操作

| 操作 | 能重建什么 | 何时拒绝 |
|---|---|---|
| 轨迹回放 | 顺序、父事件、调用归属、计量和获准对象。零外部请求 | 断尾、头摘要不符、对象缺失或错域。未授权正文明确返回缺口 |
| 业务核对 | 用 Researcher 原任务和 invocation 查看已验证关闭结果，或取回未完成的可信候选。Reviewer 可在原额度和授权内重做失败的点级汇总 | 原件、日期、读取权限、范围、配置、版本、回执或预算证据变化 |
| 继续原循环 | 仅下述公开单任务已提交的完整工具组。恢复消息、游标、授权、当前回执、模型与物理请求扣减、已加载方法、失败和复用记录 | 不满足任何一项前提时停止。不自动重发未确认操作，不重置额度 |

旧角色继续读取各自旧检查点。标准角色不会原地迁移旧会话。报告中断、整图并行恢复、私有签名历史、服务端隐式会话和整理中的活动视图没有通用的跨进程续跑保证。对这些情况，先核对可验证部分，再决定是否另开关联任务。

## 日常留存

标准配置至少保留轨迹索引。关闭详细调试仍有预算、范围与回执。普通模式的索引可能只有摘要。原始资料与证据受来源许可和项目授权控制。限制性字段命中时，轨迹拒存正文，证据账本阻断后续写入和恢复。业务数据库仍包含获准的论文、摘录或模型说明，应与对应工作区按相同范围管理。详细调试和实验归档也可能包含获准的普通请求或原件，不要直接对外分享。

`events.jsonl`、`events.head`、写锁、轨迹对象和标准 Researcher 私有工作目录不进入普通运行归档。检查点依赖原位置的业务数据库。工作区授权方负责访问控制和清理。原生私有续接状态仅在内存中按协议处理，未配置加密持久化。不要为含受限内容的任务选择公开留存。

回放用法见[试用说明](operation.md)。取单个对象时同时传 `--event-id E序号 --include-payload`，也可加点、任务、尝试和 invocation 选择器。同名任务须带点 ID。缺少正文时退出码为 3。索引断尾或摘要错误时保留现场，禁止覆盖头文件或手工删掉最后一次派发来重复运行。

## Researcher 只读核对

通过原配置和工作区构建的 Researcher，调用 `role.recover_checkpoint(request, invocation_id=invocation)`。原请求需保留任务、计划、目标论文身份、截止年和恢复指令。invocation 可从角色轨迹或关闭审计取得。对已关闭记录，重验各项读回与最终结果摘要。对中断记录，返回可核查候选、已扣额度及未决操作。核对不会重新调用模型、搜索或签发新证据。缺失原件时先按授权找回同版本。

## 受限的公开单任务续跑

只适用于有权逐字保留和续传的公开合成输入。运行负责人显式选择详细调试、`trajectory=approved` 和正整数 `public_resume_ttl_seconds`。有效期从原运行开始，重启不延长。每次只允许一个写者和一个 `run_research_task` 阶段。使用普通公开文本历史、同部署、同工具和同一输入。关闭状态、TODO、压缩。带活动时限、总 token 或金额硬限时，当前恢复入口不能证明全部余额，拒绝继续。

只有完成整组配对并保存公开检查点时才有续跑凭据。构造原运行管理器时可传入 `on_public_checkpoint=save_receipt`。这个同步回调在提交后收到论文、运行、invocation、序号及头摘要 `head`。调用方可将凭据与启动参数保存在独立受信位置。不要从待核查副本直接取值作为独立凭据。缺少可信头时只能做只读核对。生产默认不会创建公开续跑正文。

下面是重新进入单任务的调用顺序。参数均来自原运行。恢复本身消耗一次授权。恢复后还需按原入口执行 Gate A 和运行结束记录。

```python
with RuntimeArtifactManager.reopen_single_task(
    paper_id, run_id=run_id, expected_head=trusted_head, **original_runtime_options
) as manager:
    stage = manager.resume_stage(request)
    try:
        result = await role.aresume_checkpoint(request, invocation_id=invocation)
    except BaseException as exc:
        manager.fail_stage(stage, exc)
        manager.finish_run("INTERRUPTED", error=exc)
        raise
    manager.finish_stage(stage, result)
```

[跨进程测试](../../tests/test_standard_research_continuation.py)以独立进程退出模拟故障。第 3 次模型请求后已有一张卡，恢复后续读、复用、修订，模型总扣减为 6。重复恢复、变更模型或材料均有拒绝测试。[运行级测试](../../tests/test_runtime_resume.py)另核验物理额度、关闭调试、撤权、过期和篡改。

## 到期与撤权

正常完成并退出上下文后，管理器会等在途写者完成再释放独占锁。主动交接未结束的检查点时，先退出上下文，再调用公开的 `manager.close()`。迟到回执未到时可能仍持锁，应核对原运行。惰性回放在打开和交付限时对象前再次检查时间与提交头。暂停读取期间过期或撤权的正文不再交付。

到期或授权绑定不符时，续跑在读取正文前拒绝。一般回放不会提供限时续跑对象。到期不自动删除本地文件。授权方在运行停止后，可使用下面的显式清理命令撤销**整个原运行**的公开续跑资格并永久删除其独占的续跑对象。需确认原运行目录和当前可信头。该命令没有撤销操作。

```bash
python scripts/replay_trajectory.py "$run_dir" --run-id "$run" --paper-id "$paper" \
  --revoke-and-delete-continuations "$trusted_head"
```

先写撤权事件，再移除对象并记录处置。中途失败时核对新头后重试。清理只处理这类续跑对象，独立诊断、业务账本、历史归档和用户副本仍须按各自许可另行清理。不得用仍在的普通副本绕过撤权。
