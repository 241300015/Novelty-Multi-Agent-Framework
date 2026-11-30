### P1 完整样本

两份样本共派发 4 个物理运行。MF 的前两次启动在首条 Extractor 请求收到 HTTP 401，第三次在凭据来源分别锁定后完整运行。MF 和 MG 的两个有效工作流尝试分别用时约 22 分钟和 11 分钟。[运行记录](runs.jsonl) · [尝试记录](full-workflow/RUNBOOK.md)

- MF 生成正式报告，包含 3 个查新点评审和 18 张证据卡。1 个点进入 `reviewed`，另 2 个点的语义证据不足。45 个报告引用逐条匹配了原文、位置和作品，3 个查新点归属均通过核对。155 条独立内容评阅中，30 条支持局部机制，9 条表述过强，1 条与原文矛盾。样本缺少明确申报的查新截止日期，截止日合格的证据采纳指标保留空值。[MF 独立审计](evaluation/P1-MF-AUDIT.md)
- MG 首轮生成 9 张证据卡，8 张通过 Validator，初始 Reviewer 完成。补检 Planner 的单次调用生成了不符合英语任务约束的检索词、检索目的或阅读条件，正式流程中止，报告阶段未运行。56 个中间证据锚点与归档的原文片段和文献匹配。该次运行保留中间产物及缺测的最终采纳指标。[MG 补检失败](full-workflow/mg-supplement-failure.json) · [独立审计](evaluation/metrics.json)
- 两份样本都自然选择了 arXiv，各发出 9 次检索请求。Validator 共收到 31 次实际 arXiv 精确版本请求的 200 回执，也观察到 DOI.org、Crossref 和 DataCite 请求。Springer 本轮由用户延后。[元数据覆盖](full-workflow/metadata-coverage.json)
- MF 的 4 张拒绝卡均能匹配所引用的 arXiv 标识和确切版本。正式 Adapter 把作品首发年份填入比较字段，而已读材料保存的是引用版本年份。仅将远端年份换成独立核验的版本年份时，历史回执重放中 3 张可匹配，1 张仍有作者冲突。通过身份比较的卡仍需正式语义与证据门禁。P2 固定首版，引用版本年份与首发年份一致。[同版年份诊断](evaluation/p1-mf-metadata-diagnostic.json)

### 前置离线诊断

旧版 35 条已读相关信息却未成功成卡的事件和 7 条身份误排除均已映射到复验单元。7 条身份排除在锁定的历史首版原件和真实回执中通过当前 Validator 重放。DistDGL 的归档原文位置也通过了 Builder 和 Validator。新版模型会否重新发现、成卡并通过 Reviewer 由 P2 实际记录判定。[历史事件](evaluation/historical-events.jsonl) · [身份直接复算](evaluation/historical-identity-offline.json) · [DistDGL 离线核验](evaluation/distdgl-offline.json)

### 原 Luna 矩阵

48 个名义单元映射为 30 个独立物理运行。其中 23 个完整完成，5 个触发逐卡 Reviewer 的局部预算，2 个遇到模型传输失败。1,669 条优先证据和点级主张已独立复核，已检查的版本、原文范围和 K 权限无结构异常。4 个点级判断或理由表述过强。正式绑定合格与语义结论仍需分别核对。[独立评阅](evaluation/) · [逐次结果](return-count/runs.csv)

- 旧版 35 条读后未成卡事件中，27 条在同输入映射下形成经独立复核的最终采纳，6 条在技术不完整结果中保留可核验证据，1 条被采纳但独立复核未确认技术对应，1 条通过 Validator 后未获保留。旧版 7 条身份排除有 3 条最终采纳、3 条在技术不完整结果中得到核验，另 1 条在到达作品前因传输中断。DSGNN 的 DistDGL 两次均得到有效的 v1 证据与实际原文选择 ID，并通过对历史 v3 发现题录的同作品核验。[历史事件映射](evaluation/historical-events.jsonl)
- K 从 4 增至 8 有 5 个独立可比配对。ViT 的四个配对均增加 1–3 篇经复核的有效作品，DSGNN A 的一个配对保持相同。另有 8 个名义对共用物理结果，3 个受到技术或预算问题影响。K 从 8 增至 16 的 3 个完整配对都来自 ViT，各增加 7 篇作品。另有 10 个名义对共用结果、3 个部分或失败对。ViT 和 LoRA 的预标核心前作分别是 `1911.03584` 和 `1803.10082`，两种策略的冻结完整池均未纳入相应前作。[K 配对](return-count/comparisons.csv) · [核心前作遗漏链](return-count/benchmark-coverage.csv)
- A 与 FB4 有 17 个完整名义配对，对应 11 个独立物理配对。A 在 5 个 ViT 配对覆盖更多经复核的作品。FB4 在 3 个 DSGNN 配对和 1 个 Sketch-DBH 配对覆盖更多，LoRA 的 2 个独立配对持平。ViT 首轮 FB4 制卡前仅用摘要，第二轮实际打开了正文。同期 A 和 FB4 都能选择一致的归档原件，读取深度会随模型选择和重复轮次变化。[策略配对](return-count/comparisons.csv) · [ViT 读取轨迹](return-count/pilot-reading-audit.json)

### Reviewer 增额重跑

三组受影响的案例与重复号按原 A、FB4 和三档 K 配对。18 个名义条件对应 14 个物理条件，其中 13 个完成，1 个在逐卡 Reviewer 遇到模型传输故障。原有 5 个预算截断条件中，4 个完整结束，余下 1 个转为技术失败。增额条件未再次触发该局部预算，所有条件的实际调用量均在原 400 次全局上限内。[增额逐次数据](raised-budget-v1/results.csv) · [配对表](raised-budget-v1/comparisons.csv)

8 个两端均完成独立复核的物理配对中，4 个增加经复核的有效作品，分别增加 1、1、1、2 篇，另 4 个持平。ViT A K=16 的同一张卡实际从原 14 次调用触顶恢复到 16 次完成，另有两张卡也实际使用超过原 14 次的额度。Sketch-DBH FB4 K=8 第二轮恢复终态后验证了 5 篇，原技术不完整结果中已证实至少 7 篇。新增运行重新生成模型输出，预算恢复与材料取舍需要分别解读。[增额独立复核](raised-budget-v1/evaluation/) · [增额账本](raised-budget-v1/budget-reconciliation.json)

WSL 重启前的两次 ViT FB4 物理尝试共有 57 份原始回执散列无法从零字节文件恢复。K=16 的中断保留单独编号，另以新编号完成其条件。K=8 的正式终态及报告证据仍可复核，部分逐调用原始文件缺失。[回执恢复记录](raised-budget-v1/RECEIPT-RECOVERY.md)

### 实验室 8000 模型对照

按用户确认，最终 P3 对照通过 SSH 转发使用实验室 vLLM 0.8.5.post1 的 `qwen2.5-7b-instruct`，实例窗口为 65,536 token。12 个相同冻结条件均有终态，7 个完整完成，5 个上下文受限。共记录 521 次生成派发，每次的服务回执与派发前精确分词计数一致。另有 7 次超窗请求在生成派发前被拦截。最大实际派发输入为 59,391 token，加上输出预留的峰值为 63,487 token。[实验室逐次结果](qwen/lab-8000-v1/results.csv) · [分词核验](qwen/lab-8000-v1/context-admission.json)

最初的工作站 Ollama 取得了探索响应，原版严格选卡请求重复遭遇 Schema 转换错误。兼容复跑通过了严格选卡和 Validator，但记录到实际输入截断，之后因 WSL 重启停在 Reviewer。旧回执保留为单独的技术诊断。实验室端使用正式原版选卡 Schema，在实测超窗时按准入规则停止派发。[工作站关闭记录](qwen/compatibility-v1/STOPPED.md)

实验室组 434 条必要主张完成独立复核，203 条存在过强、缺乏证据或与引文矛盾等问题，结构及引文绑定核查未发现异常。7 个 Luna 与实验室 Qwen 均完成的同候选配对中，经复核的运行—作品对为 20 对与 13 对，3 个持平，4 个分别减少 3、2、1、1 个。同一组完整配对中，Luna 的语义问题为 16/221，实验室 Qwen 为 66/189。5 个上下文受限条件作为部分观察保留。两端比较反映当前模型部署、上下文和输出配置的联合差异。[独立复核](qwen/lab-8000-v1/evaluation/) · [同条件对照](qwen/lab-8000-v1/comparisons.csv)
