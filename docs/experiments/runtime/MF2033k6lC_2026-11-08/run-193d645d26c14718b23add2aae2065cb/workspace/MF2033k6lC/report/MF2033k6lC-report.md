# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | 面向大规模动态图的图神经网络优化机制研究 |
| 英文名称 | — |
| 报告生成时间 | 2026-11-08T15:07:32+00:00 |
| 材料所属时间 | 2026-11-08T14:59:02+00:00 至 2026-11-08T15:07:31+00:00 |
| 查新范围 | 图表示学习、深度学习、图神经网络、分布式技术、graph representation learning、deep learning、graph neural network、distributed |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

由于现实世界中的大多数数据都可以用图表示，因此近年来针对图表示学
习的研究越来越受到关注。通过将高维图数据转化成低维的表征向量，图表示
学习可以有效地对图的信息进行存储并快捷地访问图中实体的关键知识。利用
学习到的图表征数据可以为社交网络行为分析、节点分类、链路预测和聚类等
下游任务提供帮助。随着深度学习的快速发展，研究人员提出了基于图神经网
络的图表示学习方法，其使图中的节点能够同时学习图的结构信息以及邻域节
点的特征信息，从而得到高质量的低维表征。针对图神经网络上的图表示学
习，本文主要关注两个问题：大规模时序图场景下的图表示学习方法和分布式
场景下的大规模图的图神经网络优化训练方法。
真实世界中的图数据规模往往十分庞大且处于动态变化的状态，而现有的
图神经网络要么无法处理动态时序图上的图表征学习，要么面对大规模图数据
集时训练效率低下。为了解决大规模动态图上的图表征学习问题，本文提出了
一种基于图摘要的大规模时序图表示学习方法——GSAERU 模型。GSAERU 模
型由“图表征学习模块”和“时序学习模块”两部分构成。首先将动态时序图
建模为各时刻上原图快照的序列，接着在单时间步上将图快照输入图表征学习
模块。该模块通过图摘要技术对原图进行压缩，并将压缩后的新图输入图自编
码器，利用和原图的重构误差训练原图节点的表征。在获得单时间步上的图表
征后将其输入时序学习模块，并通过一个循环神经网络学习原图在时间维度上
的特征信息与依赖关系，从而得到大规模时序图的高质量表征。基于在四个真
实世界的大规模图数据集上的大量实验表明，GSAERU 模型能够高效生成时序
图的表征。与传统的图神经网络算法相比，其平均内存消耗和平均训练时长只
有其9.86% 与13.27%，且与性能最好的算法在大部分指标下的差距都不超过
3.5%。

ii
使用分布式技术加速神经网络训练也是如今热门的研究课题，因为在处理
大规模数据时，单个设备（如CPU，GPU）有限的内存和计算资源往往会成为
训练瓶颈。而分布式技术可以提供更多的计算资源来提高训练效率。然而由于
图数据的不规则性，传统分布式机器学习方法中的子任务划分和模型训练方法
难以直接应用于图神经网络。针对大规模图流数据场景下的分布式图神经网络
训练优化问题，本文提出了基于图摘要的分布式图神经网络优化训练算法——
DSGNN 模型。DSGNN 模型采用“领导——工作者”工作模式，首先由领导节
点利用一个基于边分割的图流划分算法对原图进行划分并将划分子图分配给各
个工作节点。工作节点随后执行一个基于图摘要技术的小批量训练并将训练结
果通过一个注意力层返回给领导节点，最后由领导节点汇总结果并计算梯度，
并根据梯度同步更新所有计算节点上的模型。基于四个真实世界的大规模图数
据集上的大量实验，结果表明DSGNN 模型可以大大加速GNN 模型的训练，
并且在链路预测任务上的F1 分数显著高于其它分布式图神经网络模型。

---

## 二、项目科学技术要点

- 提出了一种基于图摘要技术的图表示学习模型GSAERU，解决了现有图神经网络无法处理动态图的问题。
- 提出了一种基于图摘要的分布式图神经网络训练框架DSGNN，提高了大规模图神经网络的训练效率。
- GSAERU模型在四个大规模图数据集上的实验表明，其训练速度和内存消耗优于现有方法，性能差距不超过3.5%。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | MF2033k6lC |
| 输入来源 | text_layer |
| 页数 | 90 |
| 参考文献数量 | 91 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出了一种基于图摘要技术的图表示学习模型GSAERU，解决了现有图神经网络无法处理动态图的问题。 | Proposed a graph representation learning model GSAERU based on graph summarization technology, solving the problem that existing GNN models cannot handle dynamic graphs. |
| NP-2 | 提出了一种基于图摘要的分布式图神经网络训练框架DSGNN，提高了大规模图神经网络的训练效率。 | Proposed a distributed graph neural network training framework DSGNN based on graph summarization, improving the training efficiency of large-scale GNN models. |
| NP-3 | GSAERU模型在四个大规模图数据集上的实验表明，其训练速度和内存消耗优于现有方法，性能差距不超过3.5%。 | Experiments on four large-scale graph datasets showed that the GSAERU model had faster training speed and lower memory consumption compared to existing methods, with performance gaps not exceeding 3.5%. |

最终落盘查新点：3 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

---

## 四、查新范围要求

检索范围围绕各查新点的中英文表述及技术特征展开。

---

## 五、文献检索范围及检索策略

### 5.1 检索来源

- arXiv
- Crossref
- DataCite

### 5.2 检索词

- 图表示学习
- 深度学习
- 图神经网络
- 分布式技术
- graph representation learning
- deep learning
- graph neural network
- distributed

### 5.3 检索式

- **NP-1**
  - `ti:"graph summarization" AND abs:"graph autoencoder"`（arxiv；有命中）
  - `(ti:"graph summarization" OR ti:"graph condensation" OR ti:"graph coarsening") AND (abs:"graph autoencoder" OR abs:"GAE")`（arxiv；有命中）
  - `(ti:"graph summarization" OR ti:"graph condensation" OR ti:"graph coarsening")`（arxiv；部分成功）
- **NP-2**
  - `ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework AND abs:"leader-worker mode"`（arxiv；零命中）
  - `ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework AND (abs:"leader-worker mode" OR abs:"leader-follower mode")`（arxiv；零命中）
  - `ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework`（arxiv；有命中）
  - `ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework`（arxiv；有命中）
  - `ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework`（arxiv；有命中）
  - `ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework AND abs:"leader-worker mode"`（arxiv；零命中）
  - `(ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework OR ti:"DGNNTF" OR ti:"DGNN framework") AND (abs:"leader-worker mode" OR abs:"leader-follower mode")`（arxiv；零命中）
  - `(ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework OR ti:"DGNNTF" OR ti:"DGNN framework")`（arxiv；部分成功）
  - `abs:"leader-worker mode"`（arxiv；零命中）
  - `(abs:"leader-worker mode" OR abs:"leader-follower mode")`（arxiv；有命中）
- **NP-3**
  - `ti:"GSAERU model"`（arxiv；零命中）
  - `(ti:"GSAERU model" OR ti:"GSAERU")`（arxiv；零命中）
  - `(ti:"GSAERU model" OR ti:"GSAERU")`（arxiv；零命中）
  - `(ti:"GSAERU model" OR ti:"GSAERU")`（arxiv；零命中）
  - `ti:"GSAERU model"`（arxiv；零命中）
  - `(ti:"GSAERU model" OR ti:"GSAERU")`（arxiv；零命中）
  - `(ti:"GSAERU model" OR ti:"GSAERU")`（arxiv；零命中）
  - `(ti:"GSAERU model" OR ti:"GSAERU")`（arxiv；零命中）
  - `ti:"GSAERU model"`（arxiv；零命中）
  - `(ti:"GSAERU model" OR ti:"GSAERU")`（arxiv；零命中）
  - `(ti:"GSAERU model" OR ti:"GSAERU")`（arxiv；零命中）
  - `(ti:"GSAERU model" OR ti:"GSAERU")`（arxiv；零命中）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-R2-COUNT-1 | research_gap | 2 | 补充关于基于图摘要的分布式图神经网络训练框架DSGNN的相关文献，以支持该查新点的有效性。<br>补检系统上下文：{"decision": {"point_id": "NP-2", "action": "research_gap", "reason": "现有证据不足以支持该查新点的有效性，需进一步补充相关文献以增强证据基础。", "cause_event_ids": ["failure_ef91d12a0ceda89db87e2bdf"], "source_id": null, "artifacts": [], "source_record_ids": [], "missing_feature_ids": [], "missing_aspects": [], "review_reason": null, "suggested_focus": [], "max_additional_attempts": 1, "trigger_codes": ["evidence.missing"], "round_number": 1, "coordinator_status": "planned", "planned_task_ids": ["T-R2-COUNT-1"], "planning_origin": "coordinator_llm", "planning_basis_read_ids": [], "coordinator_guidance_ids": ["coordinator.policy/count_gap@1:e60090e2240cf06670d9b59f742905e2b8e13f661810e4b2c1731f5b7c667d2c"]}, "count_gaps": [{"novelty_point_id": "NP-2", "valid_card_count": 0, "required_card_count": 1, "reason": "insufficient_final_evidence"}], "previous_attempts": [{"point_id": "NP-2", "task_id": "T-1", "attempt": 1, "language": "en", "task_type": "literature_search", "description": "针对该查新点执行英文文献检索。", "status": "completed", "produced_card_count": 0, "failure_codes": [], "searches": [{"execution_id": "sex_9babf8e86e3d041202453a2b", "source_id": "arxiv", "query": "ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework AND abs:\"leader-worker mode\"", "status": "succeeded", "candidate_count": 0}, {"execution_id": "sex_b458276b438ec663625a4440", "source_id": "arxiv", "query": "ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework AND (abs:\"leader-worker mode\" OR abs:\"leader-follower mode\")", "status": "succeeded", "candidate_count": 0}, {"execution_id": "sex_c2686a1bf92028ac9af8db51", "source_id": "arxiv", "query": "ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework", "status": "succeeded", "candidate_count": 2}, {"execution_id": "sex_b03180ff5448de422cc019c9", "source_id": "arxiv", "query": "ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework", "status": "succeeded", "candidate_count": 2}, {"execution_id": "sex_091ab00d10989e0099610ba6", "source_id": "arxiv", "query": "ti:distributed AND ti:graph AND ti:neural AND ti:network AND ti:training AND ti:framework", "status": "succeeded", "candidate_count": 2}]}]} |
| NP-3 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-R2-COUNT-1 | research_gap | 2 | 补充关于GSAERU模型在大规模图数据集上实验结果的相关文献，以支持该查新点的有效性。<br>补检系统上下文：{"decision": {"point_id": "NP-3", "action": "research_gap", "reason": "现有证据不足以支持该查新点的有效性，需进一步补充相关文献以增强证据基础。", "cause_event_ids": ["failure_dfffeacf054c11afa7270237"], "source_id": null, "artifacts": [], "source_record_ids": [], "missing_feature_ids": [], "missing_aspects": [], "review_reason": null, "suggested_focus": [], "max_additional_attempts": 1, "trigger_codes": ["evidence.missing"], "round_number": 1, "coordinator_status": "planned", "planned_task_ids": ["T-R2-COUNT-1"], "planning_origin": "coordinator_llm", "planning_basis_read_ids": [], "coordinator_guidance_ids": ["coordinator.policy/count_gap@1:e60090e2240cf06670d9b59f742905e2b8e13f661810e4b2c1731f5b7c667d2c"]}, "count_gaps": [{"novelty_point_id": "NP-3", "valid_card_count": 0, "required_card_count": 1, "reason": "insufficient_final_evidence"}], "previous_attempts": [{"point_id": "NP-3", "task_id": "T-1", "attempt": 1, "language": "en", "task_type": "literature_search", "description": "针对该查新点执行英文文献检索。", "status": "completed", "produced_card_count": 0, "failure_codes": [], "searches": [{"execution_id": "sex_5a19c67874afde39f24316dd", "source_id": "arxiv", "query": "ti:\"GSAERU model\"", "status": "succeeded", "candidate_count": 0}, {"execution_id": "sex_e80846a4baa7cec2d61f3ac1", "source_id": "arxiv", "query": "(ti:\"GSAERU model\" OR ti:\"GSAERU\")", "status": "succeeded", "candidate_count": 0}, {"execution_id": "sex_516121c3f59e124616560740", "source_id": "arxiv", "query": "(ti:\"GSAERU model\" OR ti:\"GSAERU\")", "status": "succeeded", "candidate_count": 0}, {"execution_id": "sex_6f2ed3371953d3d3032d29f7", "source_id": "arxiv", "query": "(ti:\"GSAERU model\" OR ti:\"GSAERU\")", "status": "succeeded", "candidate_count": 0}]}]} |
| NP-3 | T-R2-QUERY-1 | replan_query | 2 | 调整搜索方向，扩大搜索范围，寻找更多关于GSAERU模型在大规模图数据集上的实验结果和性能对比的相关文献。<br>补检系统上下文：{"decision": {"point_id": "NP-3", "action": "replan_query", "reason": "之前的查询未能找到相关文献，需要调整搜索方向以补充缺失的证据。", "cause_event_ids": ["failure_d18f8aefc88fc382094dd180"], "source_id": null, "artifacts": [], "source_record_ids": [], "missing_feature_ids": [], "missing_aspects": [], "review_reason": null, "suggested_focus": [], "max_additional_attempts": 1, "trigger_codes": ["coverage.no_match"], "round_number": 1, "coordinator_status": "planned", "planned_task_ids": ["T-R2-QUERY-1"], "planning_origin": "coordinator_llm", "planning_basis_read_ids": [], "coordinator_guidance_ids": ["coordinator.policy/zero_candidates@1:e6e723906d13ba75cfb96316c148cadb38a21db8791dc1bf075f681e7475d51b"]}, "count_gaps": [{"novelty_point_id": "NP-3", "valid_card_count": 0, "required_card_count": 1, "reason": "insufficient_final_evidence"}], "previous_attempts": [{"point_id": "NP-3", "task_id": "T-1", "attempt": 1, "language": "en", "task_type": "literature_search", "description": "针对该查新点执行英文文献检索。", "status": "completed", "produced_card_count": 0, "failure_codes": [], "searches": [{"execution_id": "sex_5a19c67874afde39f24316dd", "source_id": "arxiv", "query": "ti:\"GSAERU model\"", "status": "succeeded", "candidate_count": 0}, {"execution_id": "sex_e80846a4baa7cec2d61f3ac1", "source_id": "arxiv", "query": "(ti:\"GSAERU model\" OR ti:\"GSAERU\")", "status": "succeeded", "candidate_count": 0}, {"execution_id": "sex_516121c3f59e124616560740", "source_id": "arxiv", "query": "(ti:\"GSAERU model\" OR ti:\"GSAERU\")", "status": "succeeded", "candidate_count": 0}, {"execution_id": "sex_6f2ed3371953d3d3032d29f7", "source_id": "arxiv", "query": "(ti:\"GSAERU model\" OR ti:\"GSAERU\")", "status": "succeeded", "candidate_count": 0}]}]} |

---

## 六、检索结果

### 6.1 检索概况

记录 2 轮检索计划，生成 1 张原始证据卡；通过 1 张，拒绝 0 张。

### 6.2 相关文献

### card_d78acc7cf4192918effd4d37 · A Comprehensive Survey on Graph Summarization with Graph Neural Networks

- 查新点：NP-1
- 主要贡献：提出了基于图神经网络的图总结方法，并讨论了相关基准数据集和评估指标。
- 相关性：0.80
- 置信度：0.80
- 来源：
  - A Comprehensive Survey on Graph Summarization with Graph Neural Networks：https://arxiv.org/pdf/2302.06114
    - 引文：In the past, most graph summarization techniques sought to capture the most important part of a graph statistically.
    - 位置：artifact art_865984a202a99e3cffb02868 chars:290-406
  - A Comprehensive Survey on Graph Summarization with Graph Neural Networks：https://arxiv.org/pdf/2302.06114
    - 引文：Our investigation includes a review of the current state-of-the-art approaches, including recurrent GNNs, convolutional GNNs, graph autoencoders, and graph attention networks.
    - 位置：artifact art_865984a202a99e3cffb02868 chars:680-855

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 1 | 有证据 |
| NP-2 | 0 | 0 Card |
| NP-3 | 0 | 0 Card |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-2 | T-1 | completed | 2 |
| NP-3 | T-1 | completed | 0 |
| NP-2 | T-R2-COUNT-1 | completed | 8 |
| NP-3 | T-R2-COUNT-1 | completed | 0 |
| NP-3 | T-R2-QUERY-1 | completed | 0 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 18 | 18 | 20 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 1 |
| Validator 通过卡 | 1 |
| 最终 accepted 卡 | 1 |
| 拒绝记录 | 0 |

未记录；不能据此认定已执行或已通过。

---

## 七、评审与完整性检查

评审阶段：complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | reviewed | partially_novel | 文献主要讨论了图神经网络在图总结中的应用，但没有具体提到引入图摘要技术将原图映射到固定规模的新图中，也没有提及通过图自编码器学习节点表征和利用重构误差训练节点表征。 | — | 0 | 0 |
| NP-2 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |
| NP-3 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_d78acc7cf4192918effd4d37 | completed | partially_novel | 文献主要讨论了图神经网络在图总结中的应用，但没有具体提到引入图摘要技术将原图映射到固定规模的新图中，也没有提及通过图自编码器学习节点表征和利用重构误差训练节点表征。 |

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### Gate 检查

| Gate | 落盘检查结果 |
| --- | --- |
| Gate A | 通过 |
| Gate B | 尚无独立工作区产物；不能由报告已生成推断检查通过。 |

---

## 八、现场问题与局部恢复

| 节点 | 查新点／任务 | 错误码 | 原因 | 执行状态 | 建议动作 |
| --- | --- | --- | --- | --- | --- |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| — | NP-2；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-3；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-3；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |
| — | NP-2；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-3；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-3；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-2 | evidence.missing | research_gap | planned | T-R2-COUNT-1 | 现有证据不足以支持该查新点的有效性，需进一步补充相关文献以增强证据基础。 |
| 1 | NP-3 | evidence.missing | research_gap | planned | T-R2-COUNT-1 | 现有证据不足以支持该查新点的有效性，需进一步补充相关文献以增强证据基础。 |
| 1 | NP-3 | coverage.no_match | replan_query | planned | T-R2-QUERY-1 | 之前的查询未能找到相关文献，需要调整搜索方向以补充缺失的证据。 |
| 2 | NP-2 | evidence.missing | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-3 | evidence.missing；coverage.no_match | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 部分新颖

提出了一种基于图摘要技术的图表示学习模型GSAERU，解决了现有图神经网络无法处理动态图的问题。

**Reviewer 裁定：** 部分新颖  
**裁定理由：** 文献主要讨论了图神经网络在图总结中的应用，但没有具体提到引入图摘要技术将原图映射到固定规模的新图中，也没有提及通过图自编码器学习节点表征和利用重构误差训练节点表征。  
**置信度：** 0.80  
**报告摘要：** 已有文献主要讨论了图神经网络在图总结中的应用，但没有具体提到引入图摘要技术将原图映射到固定规模的新图中，也没有提及通过图自编码器学习节点表征和利用重构误差训练节点表征。GSAERU 模型通过引入图摘要技术和图自编码器，实现了对动态图的高效表征学习，这与已有文献存在技术差异。尽管如此，已有文献并未详细描述这些技术细节，因此GSAERU 模型在这一方面具有一定的新颖性。  
**未完成原因：** —  
**高度相关 Work：**
  - wrk_3341f9be3e3f75887b9da472：该文献详细讨论了图神经网络在图总结中的应用，与查新点的技术方向一致。 (cards: card_d78acc7cf4192918effd4d37)

**原文核验证据：**
  - 无

### NP-2 · 评审所需材料不足，尚不能作出新颖性判断

提出了一种基于图摘要的分布式图神经网络训练框架DSGNN，提高了大规模图神经网络的训练效率。

**Reviewer 裁定：** 评审所需材料不足，尚不能作出新颖性判断  
**裁定理由：** —  
**置信度：** —  
**报告摘要：** 本次查新未得到有效证据。  
**未完成原因：** 评审所需材料不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - 无

**原文核验证据：**
  - 无

### NP-3 · 评审所需材料不足，尚不能作出新颖性判断

GSAERU模型在四个大规模图数据集上的实验表明，其训练速度和内存消耗优于现有方法，性能差距不超过3.5%。

**Reviewer 裁定：** 评审所需材料不足，尚不能作出新颖性判断  
**裁定理由：** —  
**置信度：** —  
**报告摘要：** 本次查新未得到有效证据。  
**未完成原因：** 评审所需材料不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - 无

**原文核验证据：**
  - 无

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-2：评审所需材料不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-3：评审所需材料不足，尚不能作出新颖性判断。
- NP-3：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-1：已记录检索执行：arxiv 成功 2 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 9 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-3：已记录检索执行：arxiv 成功 12 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- NP-2 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.
- NP-3 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

本节点输入未记录该类条目；不代表已核实为无。

### 检索到的文献

- A Comprehensive Survey on Graph Summarization with Graph Neural Networks：[https://arxiv.org/pdf/2302.06114](https://arxiv.org/pdf/2302.06114)
- GraCo: A Unified Toolkit of Graph Coarsening Algorithms and Metrics：[https://arxiv.org/pdf/2611.01200](https://arxiv.org/pdf/2611.01200)
- Graph Coarsening Enables Escaping Local Optima in Compute-Constrained Nonconvex MAX-CUT：[https://arxiv.org/pdf/2610.19043](https://arxiv.org/pdf/2610.19043)
- Aggregating User Preferences while Ensuring Equity, Diversity, and Inclusion using Graph Summarization：[https://arxiv.org/pdf/2610.07128](https://arxiv.org/pdf/2610.07128)
- Geometric Flow enhanced Graph Coarsening：[https://arxiv.org/pdf/2609.14962](https://arxiv.org/pdf/2609.14962)
- HERALD: High-Fidelity Exemplar Retrieval with Adaptive Landmark Distillation for Heterophily-Aware Graph Condensation：[https://arxiv.org/pdf/2609.11123](https://arxiv.org/pdf/2609.11123)
- GNN-Guided Graph Coarsening and Adaptive QUBO Penalties for the Capacitated Vehicle Routing Problem with Time Windows on a Quantum Annealer：[https://arxiv.org/pdf/2609.04593](https://arxiv.org/pdf/2609.04593)
- Efficient Recommendations via Graph Coarsening and Label Propagation：[https://arxiv.org/pdf/2607.22287](https://arxiv.org/pdf/2607.22287)
- SDT-GNN: Streaming-based Distributed Training Framework for Graph Neural Networks：[https://arxiv.org/pdf/2404.02300](https://arxiv.org/pdf/2404.02300)
- ABC: Aggregation before Communication, a Communication Reduction Framework for Distributed Graph Neural Network Training and Effective Partition：[https://arxiv.org/pdf/2212.05410](https://arxiv.org/pdf/2212.05410)
- CoUAV: A Cooperative UAV Fleet Control and Monitoring Platform：[https://arxiv.org/pdf/1904.04046](https://arxiv.org/pdf/1904.04046)
- RapidGNN: Energy and Communication-Efficient Distributed Training on Large-Scale Graph Neural Networks：[https://arxiv.org/pdf/2509.05207](https://arxiv.org/pdf/2509.05207)
- Demystifying Distributed Training of Graph Neural Networks for Link Prediction：[https://arxiv.org/pdf/2506.20818](https://arxiv.org/pdf/2506.20818)
- RapidGNN: Communication Efficient Large-Scale Distributed Training of Graph Neural Networks：[https://arxiv.org/pdf/2505.10806](https://arxiv.org/pdf/2505.10806)
- Graph Neural Network-Based Distributed Optimal Control for Linear Networked Systems: An Online Distributed Training Approach：[https://arxiv.org/pdf/2504.06439](https://arxiv.org/pdf/2504.06439)
- Sparsity-Aware Communication for Distributed Graph Neural Network Training：[https://arxiv.org/pdf/2504.04673](https://arxiv.org/pdf/2504.04673)
- Armada: Memory-Efficient Distributed Training of Large-Scale Graph Neural Networks：[https://arxiv.org/pdf/2502.17846](https://arxiv.org/pdf/2502.17846)
- Fully Distributed Online Training of Graph Neural Networks in Networked Systems：[https://arxiv.org/pdf/2412.06105](https://arxiv.org/pdf/2412.06105)

### 阶段产物文件目录

以下链接指向编译时工作目录中的落盘文件。全文及详细审计保留在附件中。
输入文件已通过运行与版本核验。材料版本记录保留本次运行身份及文件摘要。

| 阶段产物 | 工作区相对路径 | 附件状态／入口 |
| --- | --- | --- |
| 论文输入 | paper-input/others/paper.json | [查看文件](<../paper-input/others/paper.json>) |
| 解析状态 | paper-input/content-list.json | [查看文件](<../paper-input/content-list.json>) |
| 最终提取结果 | novelty-points.json | [查看文件](<../novelty-points.json>) |
| 规划与实际检索 | retrieval-plans.json | [查看文件](<../retrieval-plans.json>) |
| 候选审计 | candidate-audit.json | [查看文件](<../candidate-audit.json>) |
| 检索文献与材料目录 | references/list.json | [查看文件](<../references/list.json>) |
| 原论文参考文献目录 | subject_references/list.json | [查看文件](<../subject_references/list.json>) |
| 证据构建、Validator 与拒卡 | evidence-cards.json | [查看文件](<../evidence-cards.json>) |
| 单卡／查新点评审与 Gate A | novelty-reviews.json | [查看文件](<../novelty-reviews.json>) |
| 结论、局部成果、补检与限制 | report.json | [查看文件](<../report.json>) |
| 材料版本记录 | report-inputs.json | [查看文件](<../report-inputs.json>) |
| 论文全文 | paper-input/full.md | [查看文件](<../paper-input/full.md>) |
| 任务读取、构建及补正审计 | research-runs/NP-1/T-1/attempt-1.json | [查看文件](<../research-runs/NP-1/T-1/attempt-1.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-2/T-1/attempt-1.json | [查看文件](<../research-runs/NP-2/T-1/attempt-1.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-2/T-R2-COUNT-1/attempt-2.json | [查看文件](<../research-runs/NP-2/T-R2-COUNT-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-1/attempt-1.json | [查看文件](<../research-runs/NP-3/T-1/attempt-1.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-R2-COUNT-1/attempt-2.json | [查看文件](<../research-runs/NP-3/T-R2-COUNT-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-R2-QUERY-1/attempt-2.json | [查看文件](<../research-runs/NP-3/T-R2-QUERY-1/attempt-2.json>) |

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
