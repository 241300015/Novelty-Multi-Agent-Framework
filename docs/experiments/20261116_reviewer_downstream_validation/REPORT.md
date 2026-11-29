# 下游收敛验证与 Gate B 阻断影响

日期：2026-11-16（Asia/Shanghai）。验证链已完成：离线回归、本地模型场景、冻结真实材料下游、重新检索的完整流程。完整运行 `full-runs/0002` 状态 SUCCESS；18 项产物一致性检查全部通过。仍存在已记录的上游与展示问题，不能视为“实现无问题”或科学质量验收通过。

本轮没有开启生产 Gate B 阻断。先验证当前流程，再对捕获的真实报告进行内存故障注入和阻断效果推演；不改写真实实验输出，也不重抽样追求某个语义结果。

## Gate B 若启用阻断

当前顺序为 `synthesize_report → validate_report_integrity → persist_report → render_report`。若 Gate B 失败即抛异常：

- 本次正式 report.json 和两份 Markdown 不会新生成，工作流失败；前面的 Researcher / Reviewer 记录已经持久化。
- report-inputs.json 保持 collecting，不能把旧目录里的报告当作本次已封存材料。旧物理文件不必删除，但不应标为本次成功输出。
- 图中没有 Gate B → 补检的回路，不会自动重做检索。修复报告表达或绑定时应复用正式 Reviews，避免为报告错误重新运行研究。
- 不一致报告会被拦截，但合法的 insufficient_evidence 仍通过；Gate A 明确记录的技术失败也可以被准确呈现在报告中。因此 Gate B 不是科学质量裁判，也不是“整项研究无失败”的判据。
- 如果只加抛异常，runtime 调试关闭时，被拒的组装草稿可能没有独立落盘。正式启用前应先保存独立候选报告、Gate B 审计和明确失败状态，再阻断正式发布；不要伪造新的科学结论或把报告错误送去补检。

冻结真实材料的原始报告 Gate B 通过，严格模式也应放行。对该报告分别注入裁定理由漂移、外来卡片引用、来源卡内容漂移、Card → Work 绑定漂移，四类错误均被现有 Gate B 拒绝。这里只推演了“审计失败 → 阻断正式输出”，生产默认仍是非阻断。

## 运行配置和来源

输出根：`outputs/reviewer-downstream-validation-20261116/`。原材料、历史实验目录和 checkpoint 不迁移。
全部模型角色为本地 `http://127.0.0.1:8000/v1` / `qwen2.5-7b-instruct`，不使用云端 fallback。
B 层九场景及恢复各上限 64 次，C 层下游上限 96 次，D 层完整流程上限 210 次、2 轮、并发 4。

首次配置预检发现当前环境缺少 Springer 两项凭据，在模型调用前拒绝。用户明确选择本轮禁用 Springer，其他已启用来源保持不变；改动只在本轮实验 profile。不能将本次检索数量与历史启用 Springer 的运行作为受控对照。调整与失败记录保存在 `provider-adjustment.json` 和 `full-preflight/0001`；当前源码的预检为 `full-preflight/0003`。

完整流程从复制到独立标准目录的现有 PaperInput 和原论文参考文献初始化缓存开始，Researcher 会重新检索；不包含 OCR / PDF 解析验收。

## 执行中发现并修复的入口问题

初次完整运行 `full-runs/0001` 被中断，不能算当前实现的通过样本。标准入口只把仓库根放进 sys.path，未优先加入 backend/src；Python 环境中的 editable install 指向另一工作树 `Novelty-Multi-Agent-Framework`。实际产物仍是 v1 索引，栈中的源码路径也证实加载错误。

停止时记录 46 次本地调用，现场保留，状态 INTERRUPTED。修复限制在 `scripts/run_full_workflow_live.py`：

1. 直接执行时优先加载当前 checkout 的 backend/src。
2. 若进程已经缓存了其他 checkout 的 framework，明确拒绝启动。
3. run.json 记录实际 framework_source_root。

新增子进程回归先证明旧入口加载外来包失败，再验证修复与缓存污染拒绝。入口测试 8 项通过；完整离线复验 **589 passed、3 skipped**。跳过均因历史原文归档缺失。backend 生产模块及提示词未改变；B / C 的入口均已显式加载当前源码，不受此入口缺陷影响。原冻结记录为 baseline，新启动记录为 baseline-r2，不覆盖前者。

## 已完成的真实验证

| 层次 | 模型调用 | 结果与边界 |
| --- | ---: | --- |
| 本地合成九场景 | 38 | 运行检查全部通过；正文实际读取、缺文件、预算停止、四卡并发均有记录 |
| 总结失败与恢复 | 5 | 一次发送前故障为明确注入；真实模型恢复完成，原单卡和 checkpoint 字节不变，没有重新 Reader 调用 |
| 真实冻结研究材料下游 | 21 | 3 点、5 卡；Gate A / B、分池与来源快照、权威字段绑定、两份 Markdown 均通过 |
| 完整重新检索流程 | 97 | 96 次成功、1 次 Researcher 上下文超限；工作流完成，Gate A / B 及 18 项产物检查通过 |

C 层新增 Reader 观察 1 次、1488 字符，来源为摘要；这不是正文覆盖。最终 NP-1 / NP-2 为 semantic_evidence，NP-3 为 material_unavailable。模型未主动放弃卡片或定向复核；弃用池隔离与全部弃用路径仍主要由离线测试覆盖，不把人工注入当作模型自主选择。

九场景合成材料的预设语义匹配为 1/3，仍是质量观察，不因运行检查通过而宣称解决。Gate B 的一致性检查不能识别所有 Reviewer 自身语义错误。

## 完整真实流程结果与未解决问题

`full-runs/0002` 用时 432.63 秒，实际使用当前 checkout 源码，v2 report-inputs 封存为 ready。文献检索记录为 arXiv 的 25 次物理请求，全部 HTTP 200；Crossref / DataCite 用于元数据核验，不应把它们视为本次文献发现的三个并列数据库。上述计数仅指被 provider_requests 记录的文献检索请求，不包括正文下载和元数据核验的所有 HTTP 请求。

最终 3 点、1 卡：NP-1 / NP-3 为 material_unavailable，NP-2 为 semantic_evidence，三点均为 insufficient_evidence。最终单卡实际读取 8000 字符 extracted_text 和 1189 字符 abstract，共 9189 字符；并不等于通读全文。Summary 选择 finish，无自主弃用或定向复核，弃用池为空。两份 Markdown 均已生成。Gate A 从原始 Reviews 重放与正式 Reviews 完全相同，Gate B 重放通过，来源快照与授权卡片相同，报告摘要与 gate-b.json 绑定一致。

对完整运行报告再做同样四类内存错误注入，全部被 Gate B 检出；原报告均可通过假设的严格 Gate B。这是检查器能力验证，不是已启用阻断后的端到端发布测试。

需要后续处理的问题：

1. **Researcher 上下文超限**：llm_0088 的输入 30484 token，加预留输出 4096，超过模型上限 32768，HTTP 400。此失败没有丢失：report.json 的 execution_failures 保留 model.request.http_rejected，完整版报告列出该任务未完成。工作流 SUCCESS 仅表示执行到报告产出，不代表所有任务成功。建议补足发送前容量准入或保留证据的上下文压缩；本轮未顺带改变 Researcher 策略。
2. **检索与核验来源混列**：Renderer 的 `_search_source_names` 把 `_validator_source_names` 追加到“检索来源”，最终把 arXiv、Crossref、DataCite 并列。应拆分文献检索范围与元数据核验范围。当前 Gate B 不校验这段 Markdown 展示，开启阻断不会修复它。
3. **内部上下文进入报告**：完整版任务描述包含补检系统上下文 JSON。应分离用户可读描述和运行上下文；这同样不属于当前 Gate B 检查范围。
4. **语义质量与分支覆盖仍有限**：九场景预设匹配仅 1/3；真实运行没有自主弃用卡片或 summary recheck，不能把离线分支覆盖等同真实模型行为覆盖。上游贡献描述的事实准确性也不能由 Gate B 的字段一致性证明。

有效当前实现验证共记录 161 次模型调用（38 + 5 + 21 + 97），其中上述 1 次失败。另有错误工作树运行被中断的 46 次调用，单独保留、不计入有效验证；总记录 207 次。没有云端模型调用。未迁移历史目录，未改变生产 Gate B 非阻断默认值。

建议启用 Gate B 阻断时，明确候选报告和正式报告的边界：先落盘候选与审计，再按结果发布正式报告或标记 report_integrity_failed；报告修复复用已审查材料，不自动重启检索。它能阻止结构化报告不一致，不能替代上述范围展示和上游问题修复。

## 可复核产物

- [运行计划](plan.json)、[阶段结果](results.json)、[下游审计与四类故障注入](downstream-audit.json)。
- [完整流程产物审计](full-workflow-audit.json)、[调用失败、检索范围与待改进项](full-workflow-observations.json)。
- 完整流程实际报告：`outputs/reviewer-downstream-validation-20261116/full-runs/0002/MF2033k6lC/report/`。
- [只读产物审计脚本](audit_run.py)：重放 Gate A / B、检查落盘池和快照、验证报告摘要，并在内存中注入 Gate B 错误；只写派生审计。
- 日志、调用和来源冻结：`outputs/reviewer-downstream-validation-20261116/`。
- 入口修复详情：同目录的 `entrypoint-correction.json`、`import-origin-before-fix.log` 和 `import-origin-after-fix.log`。
