### P1 完整样本

两份样本共派发 4 个物理运行。MF 的前两次启动在首条 Extractor 请求收到 HTTP 401，第三次在凭据来源分别锁定后完整运行。MF 和 MG 的两个有效工作流尝试分别用时约 22 分钟和 11 分钟。[运行记录](runs.jsonl) · [尝试记录](full-workflow/RUNBOOK.md)

- MF 生成正式报告，包含 3 个查新点评审和 18 张证据卡。1 个点进入 `reviewed`，另 2 个点的语义证据不足。45 个报告引用逐条匹配了原文、位置和作品，3 个查新点归属均通过核对。155 条独立内容评阅中，30 条支持局部机制，9 条表述过强，1 条与原文矛盾。样本缺少明确申报的查新截止日期，截止日合格的证据采纳指标保留空值。[MF 独立审计](evaluation/P1-MF-AUDIT.md)
- MG 首轮生成 9 张证据卡，8 张通过 Validator，初始 Reviewer 完成。补检 Planner 的单次调用生成了不符合英语任务约束的检索词、检索目的或阅读条件，正式流程中止，报告阶段未运行。56 个中间证据锚点与归档的原文片段和文献匹配。该次运行保留中间产物及缺测的最终采纳指标。[MG 补检失败](full-workflow/mg-supplement-failure.json) · [独立审计](evaluation/metrics.json)
- 两份样本都自然选择了 arXiv，各发出 9 次检索请求。Validator 共收到 31 次实际 arXiv 精确版本请求的 200 回执，也观察到 DOI.org、Crossref 和 DataCite 请求。Springer 本轮由用户延后。[元数据覆盖](full-workflow/metadata-coverage.json)
- MF 的 4 张拒绝卡均能匹配所引用的 arXiv 标识和确切版本。正式 Adapter 把作品首发年份填入比较字段，而已读材料保存的是引用版本年份。仅将远端年份换成独立核验的版本年份时，历史回执重放中 3 张可匹配，1 张仍有作者冲突。通过身份比较的卡仍需正式语义与证据门禁。P2 固定首版，引用版本年份与首发年份一致。[同版年份诊断](evaluation/p1-mf-metadata-diagnostic.json)

### 前置离线诊断

旧版 35 条已读相关信息却未成功成卡的事件和 7 条身份误排除均已映射到复验单元。7 条身份排除在锁定的历史首版原件和真实回执中通过当前 Validator 重放。DistDGL 的归档原文位置也通过了 Builder 和 Validator。新版模型会否重新发现、成卡并通过 Reviewer 由 P2 实际记录判定。[历史事件](evaluation/historical-events.jsonl) · [身份直接复算](evaluation/historical-identity-offline.json) · [DistDGL 离线核验](evaluation/distdgl-offline.json)
