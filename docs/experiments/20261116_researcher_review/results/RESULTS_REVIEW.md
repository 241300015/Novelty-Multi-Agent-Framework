# Researcher 真实结果独立验收（2026-11-16）

结论：**除上下文管理外，仍不满足“正式完整实现”的结果验收。** 来源绑定与单篇材料隔离在已观察样本通过；研究语义仍有明确主客体倒置、不合理的无证据理由、必要限定丢失。不能从工作流 SUCCESS、结构化 JSON 被接受、引句逐字匹配推断比较结论正确。

本审查只读已有真实结果与原始文献 artifact；未调用模型、未访问网络、未修改业务代码。生成了可复核离线脚本 `audit_artifacts.py` 和逐项检查 `artifact-audit.json`。以下“原文”指真实运行持久化的来源正文/摘要，不声称本轮重新验证过线上出版信息。

## 证据集与来源

- **R** = `/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher/outputs/researcher-investigation-20261102/runs/0003/MF2033k6lC`。
- **N1** = R 下 `research-runs/NP-1/T-1/attempt-1.json`；**N2** = `research-runs/NP-2/T-1/attempt-1.json`。
- **H** = `/home/lya3106643285/projects/Novelty-Multi-Agent-Framework/outputs/branch-integration-20261027/researcher-live.json`。
- **B** = `/home/lya3106643285/projects/Novelty-Multi-Agent-Framework/outputs/reviewer-contract-full-rerun-20261026-152710/runs/0001/MF2033k6lC`，为 H 的历史阅读来源。

R 上级 `run.json:8` 的提交为 `832f9a9aac0a4aa4fa4d3c7945e230156b8969f3`，当前 researcher worktree HEAD 同值。`outputs/researcher-investigation-20261102/import-provenance.txt:1-2` 指向 researcher 工作区的 package 与 research_task.py；0003 请求 billing/config 路径也指向 researcher 工作区。run 0001 不计入本轮；0002 `run.json:21` 明确为 `CONTEXT_MEASUREMENT_UNAVAILABLE: tokenizer_request_failed`，不当作上下文超限证据。

H 对应脚本 `outputs/branch-integration-20261027/branch_live_probes.py:11` 指定 B 为输入；第 44-47 行构建单篇 ResearchCardHarness；第 49-60 行读历史 reader 回执后重新调用模型。它不是新检索/新在线读取，也不是本轮运行。整合 README 记录该局部试验固定 Researcher 提交为 832f9a9a；本次独立检查 H 内容而非照抄其评价。

## 真实计数

| 数据集/任务 | search_executions | 候选 work | read 记录 | 卡片/引句 | no_evidence | 生成执行失败 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0003 NP-1 T-1 | 3 | 8 | 8（全为摘要） | 2/2 | 6 | 0 |
| 0003 NP-2 T-1 | 5 | 2 | 7（2摘要+SDT-GNN 5全文切片） | 0/0 | 1 | 1，context_limit |
| 0003 NP-3 T-1 | 9 | 0 | 0 | 0/0 | 0 | 0 |
| 0003 NP-3 T-R2-QUERY-1 | 4 | 0 | 0 | 0/0 | 0 | 0 |
| 0003 合计 | 21 | 10 | 15 | 2/2 | 7 | 1 |
| 10/27 历史 NP-1 | 非重检索 | 16单篇生成组 | 16 | 5/14 | 11 | 0 |
| 10/27 历史 NP-2 | 非重检索 | 8单篇生成组 | 8 | 6/9 | 2 | 0 |

0003 有 10 条生成请求记录，**9 次实际 chat transport 调用且正常 stop**；SDT-GNN 在准入阶段拒绝，不能计为模型完成。历史 H 为 24 次完成调用，无修复，11 卡/23 引句，13 个 no_evidence 理由全部为“未”。两数据集共享主题和部分原文，不应把 13 张卡当作 13 篇独立文献样本或泛化质量统计。

## 验收矩阵

| 要求 | 判定 | 独立证据/限制 |
| --- | --- | --- |
| 原文绑定 | 样本通过 | 0003 两条与 H 23 条引句，共25/25与所属 artifact 指定字符范围完全一致；0003 12个 artifact 文件 SHA256 匹配持久化元数据。 |
| 每篇材料隔离 | 观察样本通过 | 0003 10组共444个 quotation options 全部对应本 work 的 read/artifact，范围文本hash一致；10条生成请求各仅一个 candidate。422片段属于未发给模型的SDT-GNN请求。不能把输入隔离等同于输出比较归属正确。 |
| 选段有用且保留必要限定 | 部分/不完整 | 0003 两片段含核心机制，但均以句中断点结束；CGS 未选择包含 `bounded loss guarantees` 的紧邻续段。历史 SpLPG 引句保留 `up to about 80%`，生成贡献却改为“约80%”，见 P2-2。 |
| 技术比较归属及依据 | 不通过 | EDI 卡将候选文献的贪婪粗化+EDI说成待评估论文特征。历史 SpLPG也有同类倒置。 |
| no_evidence 理由 | 不通过 | H 13次仅“未”；0003 HERALD与推荐图粗化仅因未提GSAERU/直接比较而排除，不能支持不存在可比技术证据。 |
| 执行失败与语义判断分开 | 部分通过 | N2真实context失败单独结构化记录，semantic_status=not_adjudicated；但ABC成功no_evidence在candidate_audit被标记任务中断，见P2-1。 |
| Coverage 足够 | 不通过完整验收 | 0003成卡仅覆盖NP-1的两篇摘要；NP-2唯一全文生成被拒，NP-3没有可读候选；H仅补NP-1/2摘要生成、没有NP-3，也没有修复成功路径。 |

## P1-1：Researcher 自己的卡片主客体倒置，已被接受

位置：N1:1103（`evidence_cards[0].overlaps[2]`）；同样文本在 R `evidence-cards.json:13` 原始卡、`:78` accepted卡、`:144` validator accepted卡。原始模型输出在 N1:1616，故不是 Reviewer 后加工产生。

> 待评估论文强调通过贪婪粗化算法合并用户节点并满足EDI标准，而当前文献则侧重于直接将EDI保留在图结构中。

该卡自己的 differences[1] 又将贪婪粗化归给“当前文献”。原文 `references/documents/wrk_7331528a977142cf91370d8d/art_92fe530b7da620888a2593ac.txt:1` 明确写：

> User preferences are modeled as a weighted attributed bipartite graph, and a greedy coarsening algorithm iteratively merges user nodes while enforcing three structural EDI criteria

comparison_target 只有图摘要映射固定规模、图自编码器、重构误差；完整请求 R `runtime/run-149c76a3657649a6aa07a0f1d24844da/llm_calls/0026_local-qwen2.5-7b.json` 可直接核对。输入1031 token、输出保留4096、正常stop，远未达到32768；这是**与上下文管理无关的语义错误**。

历史 H:1520 的 SpLPG 卡也写“待评估论文则强调了信息损失和负样本采样的影响”，而 B `references/documents/wrk_7185ca46ec489af0ed0ede7c/art_b54435ebe9238a13558f323d.txt:1` 的候选原文正是这两点的来源：`the information loss caused by graph partitioning ... the ways of drawing negative samples during model training`；B 的 NP-2 comparison_target 没有它们。这说明修复不应只硬编码纠正某一张EDI卡。

## P1-2：无证据理由把“没有提到目标论文”误作“没有可比技术”，漏掉有效比较材料

最强例子是 HERALD，N1:1698（原始模型输出），`:1709` reason，原文read在 N1:938。

> 当前文献未提及图摘要技术或GSAERU模型的具体实现细节，也未直接比较其性能于GSAERU模型。

所属原文 `references/documents/wrk_a5cdb86b4b08b34e23d7636c/art_5ce76cb72f920a1f9e54f586.txt:1`：

> Graph condensation aims to produce a small surrogate graph that preserves the downstream node-classification performance of a much larger original graph.

后续清楚提供 gradient-free condensation、异配率自适应特征选择、BFS/PPR剪枝和相同storage budget。它能够支持与目标“图摘要将原图映射到固定规模新图”和“图自编码器/重构误差”之间的机制比较；无需原文点名GSAERU。不能据此断言HERALD完全覆盖/否定目标创新，但现有理由不足以排除它，且错误宣称未提及图摘要相关技术。该请求892+4096 token且正常stop。

另一个例子是 Efficient Recommendations（N1:1843；原文N1:974），理由仅“未提及…GSAERU，也未讨论…动态图”；原文明确图粗化→节点聚合→在粗图上GNN/LPA→子图LPA，有可比的图缩减及计算效率机制。ABC（N2:4240/:4251）理由“未找到关于…DSGNN的相关描述”，但其摘要（N2:525）明确给出分布式GNN训练、vertex-cut vs edge-cut、动态图适用性。它没有证明图摘要小批量训练，因此应对缺失特征保留未知；不能把未提目标名称当作无比较价值。

## 七个 no_evidence 的逐篇抽查

本轮已读完0003的全部7个no_evidence对应摘要，而非仅看模型理由。

| 文献 | 对原文/理由的判断 |
| --- | --- |
| A Comprehensive Survey | 原文确为综述，且明确提到graph autoencoders、图摘要、比较/评测工具；“不是新模型”可解释不作为直接新方法卡，但不能据摘要认定没有可比技术细节，更不能推出全文没有。标为证据不足、未判确定漏卡。 |
| MAX-CUT graph coarsening | 原文明说spectral graph-coarsening，因此“未提及图摘要技术…相关内容”过强；但任务是MAX-CUT而非动态图GNN，可能有充分排除理由。当前理由准确性不足，未判一定应成卡。 |
| Geometric Flow / RicciPool | 摘要有池化、曲率、谱聚类，但未明确固定规模/GAE/重构误差；本样本允许不成目标机制卡。理由需要限定“已读摘要中未见”，不是论证全文无特征。 |
| HERALD | 见P1-2；明确有可比图缩减技术，现有排除理由不成立。 |
| GNN-Guided QUBO/CVRPTW | 摘要确有GNN图粗化，但应用目标是量子退火车辆路径；可能合理排除。现有“没有提GSAERU”仍不是充分理由。 |
| Efficient Recommendations | 见P1-2；原文提供图缩减后GNN学习/计算效率比较材料，理由过度依赖目标命名。 |
| ABC | 见P1-2；可比较分布式训练/划分及动态图机制，未点名DSGNN不能直接证明无证据。 |

H的13个“未”都以accepted状态落盘（例如H:755、:794、:2079、:2204），无法审计排除依据。这项输出契约缺口在另一次运行偶尔生成长理由后仍不能视为已修复。

## P2-1：candidate_audit 将成功排除误记为任务中断

N2:814 的 ABC candidate.status 为 `read_task_interrupted`，reason 是 `Task interrupted; no valid card was returned for this work.`。但 N2:4218 该work的card_generation_audit为 `no_evidence`，N2:4247 attempt为 `accepted`，N2:4251保留具体理由；对应LLM0038为SUCCESS/stop，chat_transport_invoked=true。

SDT-GNN发生context错误是本轮明确排除的上下文议题；这里报告的是**同任务另一个已经完成的work，其状态被整体partial覆盖**，属于每篇结果审计失真。当前不能从candidate-audit单独得出两个工作都未完成，应与generation_audit交叉核对。不能把ABC算成第二个模型失败。

## P2-2：历史技术贡献丢掉效果上限限定

H:1517 的 SpLPG main_contribution 写“通信开销降低了约80%”。该卡所属引句 H:1529 明确为 `reduces the communication overhead by up to about 80% while mostly preserving link prediction accuracy`。应表达“最高约80%”，不能泛化成通常/整体降低约80%。该例也说明原始quote正确不保证中文解释保留必要限定。

0003两张卡本身：EDI选段确实支持方法机制，虽末句截在“embeds EDI”，前文完整句已能支持嵌入EDI约束；卡没有使用未选续段中的实验效果，因此不把缺少libimseti.cz失败限制直接定为歪曲实验结论。CGS选段包含三种variant、false positive/negative的分别约束和neighborhood loss tolerance，核心差异描述基本可支持；但结束于“either no loss or with”，下段的“bounded loss guarantees”未被选中。两者是选段完整性待改进，不夸大为已证实的相反结论。

## 排除项与后续验证边界

- SDT-GNN请求测得35327 input +4096 reserved >32768、未送出chat transport，按用户范围从本轮“正式完整实现”阻塞理由中排除；仍如实列计数。
- 0002 tokenizer不可用不是超限；0001错误导入不作为正确分支验收。
- Reviewer后续评价不作Researcher错误证据。本报告的错误都在Researcher原始输出/card里定位。
- 结果证据已经足以否定“除上下文外全部完成”，无需为了证明已存在问题追加同一场景live。若要接受修复，应使用更广的独立主题/对照集，覆盖有效相关与不相关、负向/限定结果、别名但未点名目标、单篇失败和单篇成功并存、摘要与正文、以及修复路径；先定义专家预期，再观察模型，而不是只要求quote exact。
