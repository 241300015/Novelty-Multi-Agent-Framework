# Reviewer 运行验收续测：点级结束契约

日期：2026-11-15。承接[上一轮运行验收](../20261115_reviewer_runtime_acceptance/REPORT.md)的 R1 失败。本轮只修复运行契约，不修改系统提示词或处理 Q1–Q4 科学质量问题。

## R1 修复

根因是发送用叙述 Schema 允许 reviewed 与 null verdict 并存，而领域完成条件禁止该组合；一次格式修复也没有纠正实际输出。新增的回归测试在修复前出现 3 个确定性失败。

当前 Harness 在原有结束菜单中同时提供：

- 采用剩余单卡，按证据不足收尾：最终固定 `status=insufficient_evidence`、`verdict=null`。
- 采用剩余单卡，作出点级裁定：最终固定 `status=reviewed`，verdict 非空、verdict_reason 非空、confidence 为 0–1 数值。

选择由点级模型作出；Harness 不根据理由关键词自动升降级，不补裁定。没有增加模型调用。存在未解结构冲突或全部放弃时，仍只提供证据不足选项。最终草稿和一次格式修复共用已选择分支的 Schema；组装同时拒绝与所选状态不一致的输出。

继续使用原来的平铺五字段与 strict=true，不修改持久化领域模型。避免根级联合及不受支持的条件 Schema；[OpenAI Structured Outputs 文档](https://developers.openai.com/api/docs/guides/structured-outputs?api-mode=chat)要求根节点为对象且不能是 anyOf。本轮仅做离线兼容检查和本地后端验证，没有调用真实 OpenAI API。

checkpoint 指纹新增 `summary_contract_version=selected_outcome_v1`。旧总结 checkpoint 在模型调用前被拒绝，原文件保留；在新契约下新建 checkpoint 后才进行恢复测试。这不影响读取旧报告或作为新评审输入使用旧研究材料。

生产修改仅为 `workflows/reviewer_summary_policy.py` 和 `agents/reviewer_checkpoint.py`。提示库文件及 fallback 提示保持冻结。测试替身根据自己的预设状态选择相应菜单，而不重写预设最终判断。

## 离线验证

**397 通过、3 跳过**；跳过均因历史原文归档缺失。覆盖：非空 reviewed 字段、confidence=0 合法、空值/空理由/越界拒绝、证据不足显式选项、不自动升降级、真实编排的修复契约一致性、采用的单卡事实不变、并发与 checkpoint 等。

[测试日志](offline-tests.log)。旧 checkpoint 的实际只读加载验证见 [old-checkpoint-guard.json](old-checkpoint-guard.json)，模型调用数为 0。

## 本地总结恢复复验

独立目录 `outputs/reviewer-runtime-acceptance-20261115/local-recovery-r2`，仍使用相同合成材料、本地 Qwen、参数、预算和一次发送前故障注入。

共 **5 次真实调用**：单卡 3 次、总结选择与最终叙述 2 次。模型主动选择证据不足并输出相符结果，没有格式修复；恢复完成，原单卡和 checkpoint 字节不变，没有重新读取来源。上一轮 6 次调用的失败保留，不覆盖。

[恢复结果与状态轨迹](recovery-result.json)。合成样例的科学关系匹配仍未改善，继续仅作质量观察。

## C：真实研究材料下游集成

目录 `outputs/reviewer-runtime-acceptance-20261115/downstream-live`。冻结上游真实研究产物，重新执行全部 5 张单卡、点级、Coordinator 和 Renderer，没有重新检索，也没有复用旧总结作为新结果。

- 3 个查新点，5 张参考卡：NP-1 两篇、NP-2 三篇，NP-3 无卡。
- **20 次本地调用**：15 次单卡、4 次点级、1 次 Coordinator；5 张卡均正常完成。
- 单卡均选择不新增读取，使用已有证据；这次真实分支未覆盖正文新读。正文读取已在上一轮九场景覆盖。
- NP-1/NP-2 为 semantic_evidence，NP-3 为 material_unavailable；没有技术失败。
- 逐字段检查采用的单卡比较与点级结果一致，报告中的状态、裁定、理由和比较与 Reviewer 一致。
- Gate A、Gate B 全部通过，3 个结论与 3 个点评审匹配、5 张参考卡可追溯。
- 默认版和简洁版报告已产出。对象混淆、机械叙述等质量问题仍记录，不判作已解决。

[下游审计与报告路径](downstream-audit.json)。这是冻结上游的集成测试，不是从头完整工作流。

## D：完整工作流

**完整工作流已结束，run 状态 SUCCESS，进程退出 0，耗时 768.58 秒（约 12 分 49 秒）。** 从已有 PaperInput 开始，Researcher 重新检索并进行了第二轮补检；不包含 OCR 和论文解析测试。

第一次启动 `full-runs/0001` 使用非标准位置的 PaperInput，标准入口没有识别原参考文献缓存，转而初始化默认缓存。该次在模型调用前中断，run 状态为 INTERRUPTED，保留现场，不作通过样本。

将完全相同字节的 PaperInput 和已有 91 条原论文参考文献初始化缓存复制到独立标准目录 `full-input/MF2033k6lC/`，随后启动 `full-runs/0002`。这是校准测试入口，不修改生产加载逻辑；Researcher 仍重新检索。详见[启动校准记录](full-launch-correction.json)。

完整流程保持当前默认 2 轮、并发 4、最多 210 次模型调用，所有模型角色均指定本地 Qwen；公共检索沿用已有授权。没有付费模型调用。配置预检保留了未强制精确输入 token 准入的既有警告。

### 实际运行与交接核查

- **139 次本地模型调用，139 次 SUCCESS**：查新点提取 3、研究规划 7、Researcher 79、Reviewer 43、补检规划 6、Coordinator 总结 1。共 887,581 输入 tokens、16,108 输出 tokens；本轮未观察到模型上下文超限或输出契约技术失败。
- 最终 3 个查新点、9 张单卡（NP-1 一张、NP-2 两张、NP-3 六张），9 张均 completed / reviewed。三个点最终均由模型选择 `insufficient_evidence`，`verdict=null`，原因分类为 semantic_evidence；这是合法完成，不是新颖性肯定或否定。
- 最终采用的 27 条特征比较逐字段等于单卡结果；报告中的状态、裁定、理由、置信度、相关文献、证据、特征比较和未完成原因均与 Reviewer 相等。Gate A 检查 3 点、拒绝 0；Gate B 匹配 3/3、引用 9 张卡、issues 为空。
- 5 张 NP-3 卡各执行一次 Reader 回读，范围分别为 `[0,1610)`、`[0,1298)`、`[0,1539)`、`[0,1067)`、`[0,1658)`，合计 **7,172 字符，全部 role=abstract**。逐项核对工具返回、read_id、偏移、哈希、Work、来源卡和留存原文一致。`content_extent=full` 表示完整摘要，不表示论文全文；本次没有覆盖参考论文正文阅读。
- 点级均直接采用全部现有单卡，没有选择定向复核或放弃。第一轮 NP-1 曾选择 reviewed / not_novel，但因缺少完整 supported 特征证据被既有语义规则拒绝，记录 `review.missing_features` 并进入补检。最终三个点均主动选择证据不足。本轮不能据此宣称“unknown 被升级为最终结论”问题已解决；合法 reviewed 最终落地路径仍主要由离线测试覆盖。
- 运行期冻结的 backend 文件哈希全部未变化，包括提示库和 fallback 提示。没有针对真实结果再改提示或重抽样。

### 外部失败与质量观察（保留，不修复）

工作流成功不代表所有外部请求成功。provider 归档记录 28 次物理请求：26 次 HTTP 200、2 次 arXiv ReadTimeout；另有 4 条熔断拒绝、2 条预算耗尽事件。这个计数只覆盖已归档 provider 请求，不等同于所有元数据 HTTP 请求总数。

最终 result 保留 80 条 failure_events 和 76 条 issues：包括 50 条元数据身份不匹配、14 条元数据未匹配、1 条 Crossref HTTP 429、1 条全文操作未返回可读材料，以及检索失败和补检触发记录。计数含重复尝试及派生事件，不能当作独立论文数。流程继续到报告，但检索覆盖受限；报告绑定门槛通过也不证明外部文献身份核验全部成功。

以下原始内容仅登记为质量问题，不修正产物：

1. **Q1 对象混淆仍存在。** NP-3 对参考文献的理由为“原文未提及 GSAERU 模型的具体实验细节”，把参考论文是否披露对应技术写成了能否确认目标论文。Coordinator 的 NP-3 总结沿用了这一方向。
2. **报告上游内容归属仍有风险。** 简洁报告第六节文献 [1]（Graph Summarization 综述）的相关工作写成“提出了 GSAERU 模型……”。这是本次产物中的对象归属问题，不因结构化引用和权威字段交接正确而消失。
3. **Q2/Q3 未获得解决证据。** 最终仍有 unknown / insufficient 配合 author_method、多个特征共用摘要和机械重复理由的情况；本轮没有重标归属、删证据或改写判断。
4. **Q4 本次覆盖有限。** 可读目录只有摘要，没有出现“正文可用但模型停在关键章节前”的同条件场景，不能把本轮的无正文阅读归因于模型主动拒绝正文。

### 产物与覆盖边界

- [本次简洁版报告](../../../outputs/reviewer-runtime-acceptance-20261115/full-runs/0002/MF2033k6lC/report/MF2033k6lC-concise.md)
- [本次默认报告](../../../outputs/reviewer-runtime-acceptance-20261115/full-runs/0002/MF2033k6lC/report/MF2033k6lC-report.md)
- [完整工作流审计](full-workflow-audit.json)，可用 [只读审计脚本](audit_full_run.py) 重做核查；脚本只写派生审计 JSON，不改实验产物。
- [续测结果总表](results.json)，区分离线、真实恢复、冻结下游和完整工作流。
- 原始请求、响应、Reader 与 provider 记录：`outputs/reviewer-runtime-acceptance-20261115/full-runs/0002/MF2033k6lC/runtime/run-ccf3e6f09bba4169a669b62c74d8b067/`。

本次续测共 **164 次本地调用**（恢复 5、冻结下游 20、完整流程 139）；前一轮 44 次调用和失败样本单独保留，整个验收累计 208 次。没有付费 API 调用，没有真实 OpenAI 后端验证。

运行层 A–D 已执行，R1 修复后恢复与下游正常完成。真实未覆盖的分支包括本次完整流程中的参考论文正文阅读、点级定向复核/放弃，以及 reviewed 裁定通过语义门槛后的最终报告路径；不追加抽样追求覆盖。科学质量问题、unknown 最终结论升级及文献展示编号缺失仍需单独验收。本轮未提交或推送。
