# Reviewer 合入 main 前校验

日期：2026-11-16（Asia/Shanghai）。结论：**当前工作区的 Reviewer 运行功能及下游集成通过合入前校验；未发现需阻断合入的实现问题。科学判断质量不在“已通过”结论内。**

这不是已有 PR 的 CI 通过声明，也没有创建、提交、推送或合并 PR。若后续 PR 包含本次校验的完整工作区，可作为 Reviewer 功能实现提交；只用当前 HEAD 会遗漏尚未提交的收敛实现。

## 基线与范围

- 用户确认目标 main；本地及远端均为 `7ff63dd061db0470cd15462e85d20ae3af40c180`。远端由 `git ls-remote origin refs/heads/main` 只读确认；GitHub 连接器的按分支提交查询解析失败后使用 Git 连接核验。
- HEAD 为 `05828f0833eb44567150883ce5e5659badf6bd7f`。main 是 HEAD 的祖先，因此本次无需解决目标分支分叉冲突。
- 范围：`git diff main...HEAD`（6 个提交）＋ `git diff HEAD` ＋未跟踪新增实现；等价于对 main 检查当前工作区，再单列新增未跟踪文件。
- 6 个提交：04e3aff6、f727f718、b7f065c8、052b558a、0911b5f5、05828f08。
- 工作区范围与哈希：`outputs/reviewer-premerge-validation-20261116/scope.json`、`current-source-hashes.json`。本轮只修正一条旧测试断言；未修改生产代码。最终源码快照之后没有源码变化。

## 功能确认矩阵

| 功能 | 实现与离线依据 | 真实验证边界 |
| --- | --- | --- |
| 单卡受控初评、读取、重评与收尾 | reviewer_card / reviewer_reading_policy；test_reviewer_controlled_reading、config_injection | 上轮本地九场景通过，包含正文读取、缺文件、预算停止和并发 |
| Work × 特征绑定判断槽位 | reviewer_judgments；test_reviewer_bound_judgments、strict_schema、choices | 本地模型已使用新协议；选项合法不保证科学含义正确 |
| 实际读取账本与引用追溯 | reviewer_evidence / reviewer_choices；跨 Work、跨调用、哈希/范围等拒绝测试 | 冻结下游与完整运行可重放核验，完整运行的最终单卡实际读过正文和摘要 |
| 点级原样采用、定向复核和整卡弃用 | reviewer_summary_policy；逐字段复制、复核后保留/弃用、全部弃用、冲突与失败测试 | 正常采用已真实覆盖；自主弃用和定向复核未在该真实批次出现，不能声称真实行为已覆盖 |
| 候选/弃用分池与 Gate A | review_pools / integrity_gates；test_review_pools、report_adoption | 两份真实运行产物均检查池、原始记录和正式 Reviews 一致；弃用池为空的限制保留 |
| 总结 checkpoint 与恢复 | reviewer_checkpoint；失败落盘、源/配置变化拒绝、并发恢复和取消测试 | 上轮注入一次总结失败后真实模型恢复，原单卡和 checkpoint 不变，不重新 Reader 读取 |
| 统一组装和来源快照 | report_binding / report_projection；test_report*、test_renderer* | 上轮两份报告产出；本轮用当前代码复核 Gate A/B、快照、哈希和四类内存故障检测 |
| 实验与默认输入隔离 | test_reviewer_input_boundary：默认保留 Researcher 字段，过滤仅实验上下文，异常后恢复 | 当前 Reviewer 源码/提示等 18 个冻结文件与上轮真实运行一致 |
| 必要历史兼容 | controlled_reading=false、旧单卡解析、v1 报告索引、旧报告只读适配 | 离线覆盖；没有迁移或覆盖历史目录，不承诺新提示可直接恢复旧指纹 checkpoint |
| 报告来源和补检上下文 | 两种模板分别列检索/核验来源；supplement_context 独立落盘并传给 Planner/Researcher | 已完成真实材料离线重渲染，所有实际使用过的来源保留，原输入和报告 hash 不变 |

Gate B 保持非阻断，严格阻断发布尚未实施；Reader 上下文管理仅为方案，遵循用户本轮范围。

## Standards

独立审查未发现可确认、需要阻断合入的规范问题，也没有值得作为本次可行动 finding 上报的代码气味。

已核对的关键边界与文档一致：分池不删除 Validator 放行的 Cards；Gate A 拒绝结果保留明确状态；报告组装冻结采用来源；两种 Renderer 共用快照读取；旧协议限定在读取适配边界；补检上下文与公开任务说明分离。依据：`docs/runtime/integrity_gates.md`、`docs/data_flow.md` 第 7/8 节及补检工作规范。静态审查本身不代表真实模型效果已通过。

## Spec

独立审查未发现可确认的实现遗漏、违约行为或未授权扩展（0 项）。已核对默认输入、槽位/账本、点级复制/弃用/复核、分池、Gate A、Gate B 非阻断、报告快照、来源分类、补检 context 和历史兼容，符合最新要求。

边界：真实模型合成预设匹配仅 1/3，真实运行未自主覆盖弃用或定向复核；离线契约通过不能作为语义质量验收。

Standards：0 项可行动发现；Spec：0 项可行动发现；两轴均无阻断项。

## 全量离线与真实产物复核

执行命令：

```bash
PYTHONDONTWRITEBYTECODE=1 python -m pytest -p no:cacheprovider -m 'not live' tests -ra
```

最终 **2189 passed、3 skipped、8 deselected，65.41 秒**。3 项跳过均因旧 Reviewer 原文归档缺失；8 项为明确排除的 live 测试。使用项目 Novelty Python 环境，沙箱外运行以支持本地异步和 TestClient；没有新模型、文献检索调用。

首轮为 2188 passed、1 failed：`test_coordinator_choice_harness::test_choice_reads_paper_and_binds_llm_decision` 仍断言恢复决策理由位于 description。上轮已将它拆到 supplement_context，本轮仅将测试改为精确检查 `supplement_context.decision.reason`，并确认 description 不含内部标记，然后复跑全量通过。日志保留 `offline-full.log` 与 `offline-full-r2.log`，未隐藏首轮失败。

真实实验不是本轮重新执行：引用上一轮九场景 38 次、恢复 5 次、冻结真实下游 21 次、完整流程 97 次调用。本轮检查 18 个 Reviewer 源码/提示/配置等冻结文件未变化，并用当前代码只读复核两份真实产物，各 18 项检查通过：

- [完整流程复核](full-artifact-recheck.json)：3 点、1 卡；Gate A/B、分池、快照、封存和四类故障检测通过。
- [冻结下游复核](downstream-artifact-recheck.json)：3 点、5 卡；同样检查通过。
- 上轮完整流程包含 1 次 Researcher 上下文超限；报告保留失败，工作流完成不等于所有任务成功。错误工作树被中断的 46 次调用不计入当前实现验收。

`git diff --check main` 通过。原实验产物未改写。机器可读汇总见 [results.json](results.json)。

## PR 包含范围及保留事项

关键新增生产模块仍未跟踪：`core/reviewer_judgments.py`、`core/review_pools.py`、`core/report_adoption.py`、`core/report_projection.py`、`schemas/task_context.py`。正式 PR 必须连同相关已修改文件、测试和必要文档一起纳入，不能只推送当前 6 个提交后声称全部收敛功能已交付。最终提交若继续发生代码变化，需要复核该提交的相关测试结果。

科学归属判断、引用针对性和证据不足处理的语义质量仍有已记录风险；这次确认的是功能和边界实现。若 PR 的验收目标变成“科学判断质量已达标”或“真实模型已自主验证全部分支”，当前证据还不够。
