# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Abstract1 Introduction |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T06:12:04+00:00 |
| 材料所属时间 | 2026-11-30T06:00:39+00:00 至 2026-11-30T06:12:04+00:00 |
| 查新范围 | 论文相关技术领域 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# DDP-GCN: Multi-Graph Convolutional Network for Spatiotemporal Trafic Forecasting
Kyungeun Lee<sup>1</sup>, Wonjong Rhee<sup>1,2∗</sup>
<sup>1</sup>GSCST, Seoul National University, Seoul, Republic of Korea
<sup>2</sup>GSAI & AIIS, Seoul National University, Seoul, Republic of Korea
<sup>∗</sup>Corresponding author: Wonjong Rhee, wrhee@snu.ac.kr
## Abstract
Trafic speed forecasting is one of the core problems in transportation systems. For a more accurate prediction, recent studies started using not only the temporal speed patterns but also the spatial information on the road network through the graph convolutional networks. Even though the road network is highly complex due to its non-Euclidean and directional characteristics, previous approaches mainly focused on modeling the spatial dependencies using the distance only. In this paper, we identify two essential spatial dependencies in trafic forecasting in addition to distance, direction and positional relationship, for designing basic graph elements as the fundamental building blocks. Using the building blocks, we suggest DDP-GCN (Distance, Direction, and Positional relationship Graph Convolutional Network) to incorporate the t

---

## 二、项目科学技术要点

- 提出面向有向道路网络的方向空间图元素，以道路链接方向差构造相对方向邻接矩阵，并将其用于图卷积以表征距离之外的方向依赖。
- 提出基于链接向量延长线交会关系的位置空间图元素：保持链接起点和方向延长链接向量，按两条延长线的四种前后向交会类型分别构造无权邻接矩阵，以编码道路链接可能的连接路径及目的地位置关系。
- 提出静态划分滤波器，将方向或距离邻接矩阵按相似特征拆分为多个分量；滤波器逐元素作用且各分量之和保持为原矩阵，并采用三角形滤波器平滑处理边界，以显式区分道路方向或距离范围。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s09-r1-01 |
| 输入来源 | mineru |
| 页数 | 24 |
| 参考文献数量 | 61 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出面向有向道路网络的方向空间图元素，以道路链接方向差构造相对方向邻接矩阵，并将其用于图卷积以表征距离之外的方向依赖。 | A directional spatial graph element for directed road networks is proposed, constructing a relative-direction adjacency matrix from road-link direction differences and using it in graph convolution to represent directional dependencies beyond distance. |
| NP-2 | 提出基于链接向量延长线交会关系的位置空间图元素：保持链接起点和方向延长链接向量，按两条延长线的四种前后向交会类型分别构造无权邻接矩阵，以编码道路链接可能的连接路径及目的地位置关系。 | A positional spatial graph element based on intersections of extended link vectors is proposed: link vectors are extended while preserving their start points and directions, and four unweighted adjacency matrices are constructed for distinct forward/backward intersection types to encode possible link connections and destination-position relationships. |
| NP-3 | 提出静态划分滤波器，将方向或距离邻接矩阵按相似特征拆分为多个分量；滤波器逐元素作用且各分量之和保持为原矩阵，并采用三角形滤波器平滑处理边界，以显式区分道路方向或距离范围。 | Static partition filters are proposed to divide directional or distance adjacency matrices into components with similar characteristics; the filters act element-wise and their components sum to the original matrix, with triangular filters used to smooth boundaries, explicitly distinguishing road directions or distance ranges. |

最终落盘查新点：3 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

---

## 四、查新范围要求

检索范围围绕各查新点的中英文表述及技术特征展开。

---

## 五、文献检索范围及检索策略

### 5.1 文献检索来源

- arXiv

### 5.2 检索词

- 未提供关键词

### 5.3 检索式

- **NP-1**
  - `(all:"directional adjacency matrix" OR all:"direction-aware graph") AND (all:"traffic forecasting" OR all:"road network")`（arxiv；零命中）
  - `(all:"angular difference" OR all:"orientation difference") AND (all:"graph adjacency" OR all:"edge weights")`（arxiv；零命中）
  - `(all:"directed graph convolution" OR all:"directional message passing") AND (all:"traffic forecasting" OR all:"road network")`（arxiv；零命中）
  - `(all:"directed line graph" OR all:"edge-based graph convolution") AND (all:"edge orientation" OR all:"directional adjacency")`（arxiv；执行失败）
  - `(all:"oriented graph" OR all:"edge orientation") AND (all:"relative orientation" OR all:"message passing")`（arxiv；not_run）
  - `(all:"directed graph convolution" OR all:"incoming outgoing messages") AND all:"directional message passing"`（arxiv；not_run）
  - `(all:"traffic speed prediction" OR all:"traffic forecasting") AND (all:"road network" OR all:"spatial dependency")`（arxiv；执行失败）
  - `(all:"graph convolution" OR all:"graph neural network") AND (all:"directed graph" OR all:"edge direction" OR all:"edge attributes")`（arxiv；not_run）
  - `(all:"traffic prediction" OR all:"traffic forecasting") AND (all:"spatial graph" OR all:"adaptive graph" OR all:"functional connectivity")`（arxiv；not_run）
- **NP-2**
  - `(all:"spatial graph convolution" OR all:"graph convolution") AND (all:"link intersection" OR all:"vector intersection" OR all:"positional adjacency")`（arxiv；执行失败）
  - `(all:"ray intersection" OR all:"directed line intersection" OR all:"vector intersection") AND (all:"adjacency matrix" OR all:"binary relation")`（arxiv；not_run）
  - `(all:"spatial graph" OR all:"graph convolution") AND (all:"link direction" OR all:"relative position" OR all:"destination position")`（arxiv；not_run）
- **NP-3**
  - `(all:"directional adjacency matrix" OR all:"distance adjacency matrix") AND (all:"matrix partitioning" OR all:"triangular membership function" OR all:"partition of unity")`（arxiv；零命中）
  - `(all:"partition of unity" OR all:"fuzzy membership function" OR all:"triangular membership function") AND (all:"matrix decomposition" OR all:"element-wise transformation")`（arxiv；执行失败）
  - `(all:"directional graph" OR all:"distance-based graph") AND (all:"graph partitioning" OR all:"multi-relational graph")`（arxiv；not_run）
  - `(all:"graph weight decomposition" OR all:"relation matrix decomposition") AND (all:"soft assignment" OR all:"soft partitioning" OR all:"fuzzy partitioning")`（arxiv；执行失败）
  - `(all:"partition of unity" OR all:"fuzzy membership function") AND (all:"triangular basis function" OR all:"fuzzy partitioning")`（arxiv；not_run）
  - `(all:"multi-relational graph" OR all:"edge type decomposition") AND (all:"weighted adjacency matrix" OR all:"relation matrix decomposition")`（arxiv；not_run）
  - `(all:"soft graph partitioning" OR all:"fuzzy graph clustering" OR all:"soft edge clustering") AND (all:"traffic forecasting" OR all:"traffic prediction")`（arxiv；零命中）
  - `(all:"multi-relational graph" OR all:"multi-view graph") AND (all:"weighted adjacency matrix" OR all:"relation-specific adjacency")`（arxiv；零命中）
  - `(all:"continuous graph clustering" OR all:"fuzzy clustering") AND (all:"edge attributes" OR all:"distance-based graph")`（arxiv；零命中）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-1 | T-R2-COUNT-1 | research_gap | 2 | 因该查新点最终有效证据数量为0，需补足至少1项有效证据。研究方向为交通预测之外的有向图表示与图卷积，重点寻找能够核验以下内容的研究证据：是否依据图边或道路链接的方向关系构造方向性空间关系矩阵，以及该关系如何进入图卷积或消息传递以表征距离之外的方向依赖。与已执行的英文检索不同，既往检索集中于交通预测、方向邻接矩阵、角度差及有向图卷积的直接表述且未获候选；本任务拓展应用领域和机制表述范围，不重复原有窄范围检索。 |
| NP-1 | T-R2-QUERY-1 | replan_query | 2 | 触发原因为此前成功执行的英文查询均为零候选。请从交通速度预测中的道路网络空间依赖建模这一较宽概念层次开展研究，关注方向性道路关系如何表示为图结构或邻接关系、以及该关系如何进入图卷积或预测模型；需要可核验的研究证据说明其方向信息编码方式及模型用途。与已执行的方向邻接矩阵、方向角差、方向感知图及有向图卷积等具体术语查询不同，本次扩大到相关建模范式和交通预测应用范围；不预设存在符合查新点的文献。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-R2-COUNT-1 | research_gap | 2 | 因该查新点最终有效证据数量为0，需补足至少1项有效证据。研究方向为图权重或关系矩阵的软划分与分解机制，需寻找可核验的证据说明矩阵元素如何按相似特征分配到多个分量、分量如何重构并保持逐元素总和，以及是否通过平滑分区函数处理边界；关注其用于区分方向范围或距离范围的相关方法。与已执行任务不同，既往检索集中于方向/距离邻接矩阵划分、三角形隶属函数、单位分解及逐元素变换的直接术语组合，未产生候选；本任务拓展至图权重分解、软分区及分量重构的机制层面。既往一次提供方失败仅属技术限制，不作为语义缺口依据。 |
| NP-3 | T-R2-QUERY-1 | replan_query | 2 | 触发原因为此前成功执行的英文查询未返回候选；历史中另有提供方失败及查询未运行，这些技术状态不作为语义缺口依据。请将研究范围从特定的邻接矩阵划分、三角形滤波器和单位分解术语，扩展到图关系权重的软分组、连续分区、多关系图表示及其在交通预测中的应用。需要可核验的证据说明相关方法是否对图权重或关系分量进行逐元素变换、是否保持分量合成后与原关系一致，以及是否采用平滑过渡处理边界；若文献仅涉及一般图划分而不具备这些机制，应明确其证据边界。 |

### 5.5 元数据核验来源

未记录实际使用的元数据核验来源。

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 2 轮检索计划，生成 0 张原始证据卡；Validator 通过 0 张，报告采用 0 张，拒绝 0 张。

### 6.2 相关文献

没有证据卡通过质量校验。

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 0 | 0 Card |
| NP-2 | 0 | 0 Card |
| NP-3 | 0 | 0 Card |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 0 |
| NP-2 | T-1 | completed | 0 |
| NP-3 | T-1 | completed | 0 |
| NP-1 | T-R2-COUNT-1 | completed | 0 |
| NP-3 | T-R2-COUNT-1 | completed | 0 |
| NP-1 | T-R2-QUERY-1 | completed | 0 |
| NP-3 | T-R2-QUERY-1 | completed | 0 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 0 | 0 | 0 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 0 |
| Validator 通过卡 | 0 |
| 最终 accepted 卡 | 0 |
| 拒绝记录 | 0 |

未记录；不能据此认定已执行或已通过。

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |
| NP-2 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |
| NP-3 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |

### 单卡及局部评审

未记录；不能据此认定已执行或已通过。

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | unavailable | passed | — |
| NP-2 | unavailable | passed | — |
| NP-3 | unavailable | passed | — |

### Gate 检查

| Gate | 落盘检查结果 |
| --- | --- |
| Gate A | 通过 |
| Gate B | 通过（仅审计，不阻断） |

---

## 八、现场问题与局部恢复

| 节点 | 查新点／任务 | 错误码 | 原因 | 执行状态 | 建议动作 |
| --- | --- | --- | --- | --- | --- |
| — | NP-1；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-1；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |
| provider.request | NP-2；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-2；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-2；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-2；T-1 | execution.unknown | A tool operation failed; successful observations from this task remain available. | incomplete | manual |
| — | NP-2；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| provider.request | NP-3；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-3；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-3；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-3；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |
| provider.request | NP-1；T-R2-COUNT-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-1；T-R2-COUNT-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-1；T-R2-COUNT-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| provider.request | NP-1；T-R2-QUERY-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-1；T-R2-QUERY-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-1；T-R2-QUERY-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-1；T-R2-COUNT-1 | execution.unknown | A tool operation failed; successful observations from this task remain available. | incomplete | manual |
| — | NP-1；T-R2-QUERY-1 | execution.unknown | A tool operation failed; successful observations from this task remain available. | incomplete | manual |
| — | NP-1；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-2；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| provider.request | NP-3；T-R2-COUNT-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-3；T-R2-COUNT-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-3；T-R2-COUNT-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-3；T-R2-COUNT-1 | execution.unknown | A tool operation failed; successful observations from this task remain available. | incomplete | manual |
| — | NP-3；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-3；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-1 | evidence.missing | research_gap | planned | T-R2-COUNT-1 | 该点最终有效证据为0，低于所需1项，需补足至少1项可用于核验方向空间图元素及其在图卷积中表征道路方向依赖的有效证据。既往英文任务在 arXiv 上围绕交通预测中的方向邻接、角度差及有向图卷积开展检索，均未产生候选或证据；本次补检应拓展到交通预测之外的有向图表示与图卷积研究，考察由边方向关系构造空间关系矩阵并用于消息传递或卷积的先例，避免重复仅限交通领域的检索。 |
| 1 | NP-1 | coverage.no_match | replan_query | planned | T-R2-QUERY-1 | 此前针对方向邻接矩阵、道路链接方向差及有向图卷积的英文查询均成功执行但未返回候选，说明当前表述与检索覆盖范围未能发现可评估材料；应转向更广的道路网络空间依赖建模与交通预测研究脉络，寻找能够核验方向信息如何编码为图关系并参与预测模型的证据。该方向从具体矩阵术语扩展到建模概念层次，区别于已执行的精确术语及方向消息传递查询。 |
| 1 | NP-2 | evidence.missing | stop | not_requested | — | Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding. |
| 1 | NP-3 | evidence.missing | research_gap | planned | T-R2-COUNT-1 | 该点最终有效证据为0，低于所需1项，需补足至少1项可核验静态划分滤波器机制的有效证据。既往英文任务检索了方向或距离邻接矩阵划分、三角形隶属函数、单位分解及逐元素变换等直接表述，但没有产生候选；其中一次检索还发生提供方技术失败，不能据此推断语义缺口。本次补检应拓展至图权重/关系矩阵的软划分、分区函数或保持总量的分解机制，寻找与逐元素分配、分量重构及平滑边界相关的先例，区别于仅以原术语组合检索。 |
| 1 | NP-3 | coverage.no_match | replan_query | planned | T-R2-QUERY-1 | 此前围绕方向或距离邻接矩阵划分、三角形隶属函数、单位分解及矩阵分解等英文查询未发现候选；其中部分尝试还出现提供方失败或后续查询未运行，因此不能将技术失败解释为语义缺口，但已成功查询仍显示原有精确术语范围未覆盖到材料。应转向图关系权重的软分组、连续分区及多关系图表示等较宽方法脉络，寻找可核验的证据判断是否存在逐元素分解、分量重构或平滑边界机制。此方向区别于已执行的矩阵划分、三角滤波器和单位分解术语查询。 |
| 2 | NP-1 | evidence.missing | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-2 | evidence.missing | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-3 | evidence.missing；coverage.no_match | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 评审所需材料不足，尚不能作出新颖性判断

提出面向有向道路网络的方向空间图元素，以道路链接方向差构造相对方向邻接矩阵，并将其用于图卷积以表征距离之外的方向依赖。

**Reviewer 裁定：** 评审所需材料不足，尚不能作出新颖性判断  
**裁定理由：** —  
**置信度：** —  
**报告摘要：** 本次查新未得到有效证据。  
**未完成原因：** 评审所需材料不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - 无

**原文核验证据：**
  - 无

### NP-2 · 评审所需材料不足，尚不能作出新颖性判断

提出基于链接向量延长线交会关系的位置空间图元素：保持链接起点和方向延长链接向量，按两条延长线的四种前后向交会类型分别构造无权邻接矩阵，以编码道路链接可能的连接路径及目的地位置关系。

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

提出静态划分滤波器，将方向或距离邻接矩阵按相似特征拆分为多个分量；滤波器逐元素作用且各分量之和保持为原矩阵，并采用三角形滤波器平滑处理边界，以显式区分道路方向或距离范围。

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

- NP-1：评审所需材料不足，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：评审所需材料不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-3：评审所需材料不足，尚不能作出新颖性判断。
- NP-3：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-1：已记录检索执行：arxiv 成功 3 次、失败 2 次、未执行 4 项。存在检索执行失败，且未获得可供核验的绑定材料；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 0 次、失败 1 次、未执行 2 项。存在检索执行失败，且未获得可供核验的绑定材料；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-3：已记录检索执行：arxiv 成功 4 次、失败 2 次、未执行 3 项。存在检索执行失败，且未获得可供核验的绑定材料；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- NP-1 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.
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

未记录带可用链接的检索文献。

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
| 正式查新点评审与 Gate A 摘要 | novelty-reviews.json | [查看文件](<../novelty-reviews.json>) |
| Reviewer 原始单卡记录 | reviewer/card-reviews.json | [查看文件](<../reviewer/card-reviews.json>) |
| Reviewer 原始汇总 | reviewer/point-reviews.json | [查看文件](<../reviewer/point-reviews.json>) |
| 待审池与 Gate A 状态 | reviewer/candidates.json | [查看文件](<../reviewer/candidates.json>) |
| 弃用及未选中记录，仅供审计 | reviewer/discarded.json | [查看文件](<../reviewer/discarded.json>) |
| Gate A 审计 | integrity/gate-a.json | [查看文件](<../integrity/gate-a.json>) |
| Gate B 非阻断审计 | integrity/gate-b.json | [查看文件](<../integrity/gate-b.json>) |
| 结论、局部成果、补检与限制 | report.json | [查看文件](<../report.json>) |
| 材料版本记录 | report-inputs.json | [查看文件](<../report-inputs.json>) |
| 论文全文 | paper-input/full.md | [查看文件](<../paper-input/full.md>) |
| 任务读取、构建及补正审计 | research-runs/NP-1/T-1/attempt-1.json | [查看文件](<../research-runs/NP-1/T-1/attempt-1.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-1/T-R2-COUNT-1/attempt-2.json | [查看文件](<../research-runs/NP-1/T-R2-COUNT-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-1/T-R2-QUERY-1/attempt-2.json | [查看文件](<../research-runs/NP-1/T-R2-QUERY-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-2/T-1/attempt-1.json | [查看文件](<../research-runs/NP-2/T-1/attempt-1.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-1/attempt-1.json | [查看文件](<../research-runs/NP-3/T-1/attempt-1.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-R2-COUNT-1/attempt-2.json | [查看文件](<../research-runs/NP-3/T-R2-COUNT-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-R2-QUERY-1/attempt-2.json | [查看文件](<../research-runs/NP-3/T-R2-QUERY-1/attempt-2.json>) |

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
