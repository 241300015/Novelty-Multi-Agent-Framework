# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | 1 INTRODUCTION |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T06:00:03+00:00 |
| 材料所属时间 | 2026-11-30T05:32:44+00:00 至 2026-11-30T06:00:03+00:00 |
| 查新范围 | 论文相关技术领域 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# LightGCN: Simplifying and Powering Graph Convolution Network for Recommendation
Xiangnan He University of Science and Technology of China xiangnanhe@gmail.com
Kuan Deng University of Science and Technology of China dengkuan@mail.ustc.edu.cn
Yan Li Beijing Kuaishou Technology Co., Ltd. liyan@kuaishou.com
Yongdong Zhang University of Science and Technology of China zhyd73@ustc.edu.cn
Xiang Wang National University of Singapore xiangwang@u.nus.edu
Meng Wang<sup>∗</sup> Hefei University of Technology eric.mengwang@gmail.com
## ABSTRACT
Graph Convolution Network (GCN) has become new state-ofthe-art for collaborative filtering. Nevertheless, the reasons of its efectiveness for recommendation are not well understood. Existing work that adapts GCN to recommendation lacks thorough ablation analyses on GCN, which is originally designed for graph classification tasks and equipped with many neural network operations. However, we empirically find that the two most common designs in GCNs — feature transformation and nonlinear activation — contribute little to the performance of collaborative filtering. Even worse, including them adds to the dificulty of training and degrades recommendation per

---

## 二、项目科学技术要点

- 提出 LightGCN，用于协同过滤的图卷积仅保留邻居聚合：在用户—物品交互图上对用户和物品 ID 嵌入进行线性传播，并移除特征变换、非线性激活及目标节点自连接。
- 提出跨传播层的嵌入组合机制：将用户或物品在第 0 层至第 K 层得到的嵌入按层权重求和，作为最终表示用于预测。
- 通过对 NGCF 进行受控消融实验，验证特征变换与非线性激活对协同过滤效果没有正向贡献，并发现移除这些操作可改善模型表现。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s04-r1-01 |
| 输入来源 | mineru |
| 页数 | 10 |
| 参考文献数量 | 47 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出 LightGCN，用于协同过滤的图卷积仅保留邻居聚合：在用户—物品交互图上对用户和物品 ID 嵌入进行线性传播，并移除特征变换、非线性激活及目标节点自连接。 | LightGCN for collaborative filtering retains only neighborhood aggregation in graph convolution: it linearly propagates user and item ID embeddings on the user-item interaction graph, removing feature transformation, nonlinear activation, and target-node self-connections. |
| NP-2 | 提出跨传播层的嵌入组合机制：将用户或物品在第 0 层至第 K 层得到的嵌入按层权重求和，作为最终表示用于预测。 | A cross-layer embedding combination mechanism forms the final representation for prediction by summing user or item embeddings from layers 0 through K with layer-specific weights. |
| NP-3 | 通过对 NGCF 进行受控消融实验，验证特征变换与非线性激活对协同过滤效果没有正向贡献，并发现移除这些操作可改善模型表现。 | Controlled ablation studies on NGCF show that feature transformation and nonlinear activation do not positively contribute to collaborative filtering effectiveness, and that removing these operations can improve model performance. |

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
  - `(all:"LightGCN" OR all:"light graph convolution") AND (all:"collaborative filtering" OR all:"user-item interaction graph")`（arxiv；部分成功）
  - `(all:"symmetric normalization" OR all:"symmetric degree normalization") AND (all:"neighborhood aggregation" OR all:"neighbor aggregation")`（arxiv；零命中）
  - `(all:"graph neural network" OR all:"graph convolutional network") AND (all:"collaborative filtering" OR all:"recommendation")`（arxiv；部分成功）
- **NP-2**
  - `(all:"graph collaborative filtering" OR all:"graph-based recommendation") AND (all:"layer combination" OR all:"weighted sum")`（arxiv；执行失败）
  - `all:"graph neural network" AND (all:"jumping knowledge" OR all:"layer-wise aggregation" OR all:"multi-layer aggregation")`（arxiv；not_run）
  - `all:"recommendation" AND (all:"multi-hop representation" OR all:"high-order connectivity" OR all:"shallow and deep representations")`（arxiv；not_run）
- **NP-3**
  - `(all:"neural graph collaborative filtering" OR all:"NGCF") AND (all:"ablation study" OR all:"feature transformation" OR all:"nonlinear activation")`（arxiv；有命中）
  - `(all:"graph collaborative filtering" OR all:"graph-based recommendation") AND (all:"feature transformation" OR all:"nonlinear activation" OR all:"linear propagation")`（arxiv；有命中）
  - `(all:"recommendation" OR all:"collaborative filtering") AND (all:"model simplification" OR all:"simplified model" OR all:"component removal")`（arxiv；部分成功）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |

### 5.5 元数据核验来源

arxiv

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 1 轮检索计划，生成 15 张原始证据卡；Validator 通过 13 张，报告采用 12 张，拒绝 2 张。

### 6.2 相关文献

### card_ebf7601e102260168f1c4599 · Sheaf-Inspired Structured Scoring Extensions of LightGCN for Collaborative Filtering

- 查新点：NP-1
- 主要贡献：在三层 LightGCN 编码器之上提出模块化的 sheaf-inspired 结构化评分扩展：通过对用户与物品嵌入施加成对依赖的线性变换来修正兼容性评分，并比较对角、秩一低秩和全矩阵残差评分器与内积评分及参数匹配的残差 MLP。论文报告这些扩展在四个数据集上的排序质量变化较小且依赖数据集，目录覆盖率也可能出现较大变化。
- 相关性：0.91
- 置信度：0.98
- 来源：
  - Sheaf-Inspired Structured Scoring Extensions of LightGCN for Collaborative Filtering：https://arxiv.org/pdf/2611.17226
    - 引文：The central idea of this work is to place a lightweight,<br>sheaf-inspired geometric scoring layer on top of LightGCN.<br>The LightGCN backbone first produces user and item embeddings<br>using its original message-passing rule. An additional<br>scoring module then learns a pair-dependent linear<br>transformation between these representations, motivated<br>by the restriction maps that relate local vector spaces<br>in cellular sheaves [3, 2].<br>Thus, the geometric component is an optional extension<br>of the compatibility function, not a replacement for<br>the graph encoder. This modular design lets us test<br>whether imposing structure on the score correction<br>provides a useful inductive bias beyond a generic<br>neural-network correction.
    - 位置：artifact parsed_81c7f92eaac54caaedd98ab9 chars:2760-3471
  - Sheaf-Inspired Structured Scoring Extensions of LightGCN for Collaborative Filtering：https://arxiv.org/pdf/2611.17226
    - 引文：Let  \mathcal{U}  and  \mathcal{I}  be the user and item sets and let  A  represent the undirected bipartite training graph. Its symmetrically normalized adjacency is  \widetilde{A}=D^{-1/2}AD^{-1/2} . The initial trainable embeddings are stacked into  E^{(0)} . For layers  \ell=1,\ldots,L , propagation is
    - 位置：artifact parsed_81c7f92eaac54caaedd98ab9 chars:7229-7536
  - Sheaf-Inspired Structured Scoring Extensions of LightGCN for Collaborative Filtering：https://arxiv.org/pdf/2611.17226
    - 引文：For diagonal,  \Delta_{m}  is diagonal; for low_rank_r1, it factors as a rank-one matrix; and for full, the predicted residual is a dense matrix. We treat these parameterizations as progressively more flexible choices for a sheaf-inspired geometric layer. Their role is analogous to a learned transformation between the user and item embedding spaces, but they are not sheaf restriction maps in the formal mathematical sense. The predicted matrices do not modify the LightGCN propagation matrix, and we do not build a sheaf Laplacian.
    - 位置：artifact parsed_81c7f92eaac54caaedd98ab9 chars:9282-9816
  - Sheaf-Inspired Structured Scoring Extensions of LightGCN for Collaborative Filtering：https://arxiv.org/pdf/2611.17226
    - 引文：We studied a modular way to place sheaf-inspired, structured scoring transformations on top of a LightGCN backbone without changing its message passing. Across four datasets, the supplied results suggest modest and dataset-dependent NDCG@20 gains from selected structured extensions over identity and the matched MLP, alongside potentially larger differences in coverage. These results support further investigation of structured geometric inductive biases in scoring; they do not establish the effect of a formally defined sheaf or sheaf diffusion. Future work should validate comparator selection, report seed-level uncertainty, and directly test explicit sheaf constraints.
    - 位置：artifact parsed_81c7f92eaac54caaedd98ab9 chars:17619-18295

### card_421a9525c1cd74c916deb275 · Proactive Dimension-Adaptive Denoising for Graph Collaborative Filtering via Representation Coherence

- 查新点：NP-1
- 主要贡献：提出噪声感知维度学习（NDL），以用户历史偏好中心与交互表示之间的几何一致性作为主动噪声信号，并与训练损失按用户活跃度自适应融合，再将融合结果转为交互级维度掩码以限制不可靠交互的表示容量；另以对比正则化稳定嵌入几何。
- 相关性：0.57
- 置信度：0.98
- 来源：
  - Proactive Dimension-Adaptive Denoising for Graph Collaborative Filtering via Representation Coherence：https://arxiv.org/pdf/2611.11801
    - 引文：Active coherence signal (RCD): an embedding-geometry-based noise estimator independent of prediction error, addressing the passivity, training-stage, and hard-positive ambiguity of loss-based denoising.
    - 位置：artifact parsed_89c2368771019ba8f77d18b7 chars:8221-8423
  - Proactive Dimension-Adaptive Denoising for Graph Collaborative Filtering via Representation Coherence：https://arxiv.org/pdf/2611.11801
    - 引文：Activity-aware dimension-level denoising: an activity-adaptive RCD/Loss fusion converted into interaction-level dimension-adaptive masks, so that reliable interactions use full capacity while unreliable ones are confined to limited dimensions.
    - 位置：artifact parsed_89c2368771019ba8f77d18b7 chars:8432-8675
  - Proactive Dimension-Adaptive Denoising for Graph Collaborative Filtering via Representation Coherence：https://arxiv.org/pdf/2611.11801
    - 引文：NGCF (Wang et al., 2019) first introduced graph neural networks into collaborative filtering by performing message passing on user–item graphs. LightGCN (He et al., 2020b) simplified NGCF by removing feature transformations and nonlinear activations, retaining only neighborhood aggregation. LightGCN has become the de facto standard backbone for subsequent work and serves as the base model in our framework.
    - 位置：artifact parsed_89c2368771019ba8f77d18b7 chars:11221-11630

### card_96c50d8dc00c23a7471cdc28 · POI Recommendation with LLM-Augmented Multi-Graph Learning and Contrastive Alignment

- 查新点：NP-1
- 主要贡献：提出 LLM-MGCL：在 LightGCN 主干上加入由 LLM 生成的照片摘要与关键词构建的语义物品图，以及基于地点距离构建的地理物品图；并行传播物品嵌入、融合多图表示，通过双向 InfoNCE 对齐行为、语义和空间视图，以缓解 POI 推荐中的物品冷启动问题。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - POI Recommendation with LLM-Augmented Multi-Graph Learning and Contrastive Alignment：https://arxiv.org/pdf/2608.16407
    - 引文：Point-of-interest (POI) recommendation models based on graph neural networks achieve strong performance by propagating collaborative signals over user-item interactions, yet they struggle with the cold-start problem, where items with few or no interactions are not represented. In this paper, we propose LLM-augmented Multi-Graph Contrastive Learning (LLM-MGCL), a multi-graph neural network that uses semantic and spatial information about items to extend the LightGCN backbone with two auxiliary item-item graphs: a semantic graph constructed from sentence embeddings of LLM-generated photo summaries and keywords, and a geographic graph derived from Haversine distances between business locations. Item embeddings are propagated over all three graphs in parallel, fused additively, and aligned
    - 位置：artifact abs_d1fa40cd0afdb684b7b757c9 chars:0-796
  - POI Recommendation with LLM-Augmented Multi-Graph Learning and Contrastive Alignment：https://arxiv.org/pdf/2608.16407
    - 引文：across views through a bidirectional InfoNCE contrastive objective that connects behavioral, semantic, and spatial representations of the same items. Experiments on the Yelp Multimodal Recommendation Dataset show that LLM-MGCL outperforms classical collaborative filtering, matrix factorization, and non-contrastive graph neural network baselines. It improves Recall@20 by 48.5% and NDCG@20 by 59.0% over LightGCN, while trailing the strongest contrastive baseline, Self-supervised Graph Learning (SGL), slightly in aggregate. A popularity-stratified evaluation shows that LLM-MGCL achieves the highest recall on cold and warm items, whereas SGL remains better on popular items. An ablation study reveals that the cross-view contrastive alignment (CA) is the primary driver of the aggregate gains.
    - 位置：artifact abs_d1fa40cd0afdb684b7b757c9 chars:797-1594
  - POI Recommendation with LLM-Augmented Multi-Graph Learning and Contrastive Alignment：https://arxiv.org/pdf/2608.16407
    - 引文：Our results suggest that externally grounded, LLM-derived item knowledge can partially compensate for missing collaborative signal and mitigate the item cold-start problem in POI recommendation.
    - 位置：artifact abs_d1fa40cd0afdb684b7b757c9 chars:1595-1789

### card_12f1ceb8026d7006aab941de · Take a Step Back: A Dual-Granularity Raw Feature Empowered Intermediate Fusion Graph Convolutional Network for Multimodal Recommendation

- 查新点：NP-1
- 主要贡献：提出 DIGCN，用于多模态推荐：利用大语言模型构建双粒度原始特征，并通过带动态跨模态权重校正的中间融合图卷积网络捕捉跨模态信号、实现模态融合。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - Take a Step Back: A Dual-Granularity Raw Feature Empowered Intermediate Fusion Graph Convolutional Network for Multimodal Recommendation：https://arxiv.org/pdf/2611.19974
    - 引文：propose a \textbf{D}ual-granularity raw feature empowered \textbf{I}ntermediate fusion \textbf{G}raph \textbf{C}onvolutional \textbf{N}etwork (\textbf{DIGCN}) for multimodal recommendation. DIGCN leverages the multimodal understanding capabilities of Large Language Models (LLMs) to construct dual-granularity raw features directly. Furthermore, DIGCN introduces an intermediate fusion graph convolutional network equipped with dynamic cross-modality weight correction, designed to capture cross-modality signals and achieve effective modality fusion. Comprehensive experiments on four real-world datasets validate that DIGCN consistently outperforms a variety of strong baselines. Additional analyses confirm its superiority under varying levels of data sparsity and cold-start scenarios. Notably,
    - 位置：artifact abs_7e57a6a0c26e2c9f7aaf4791 chars:794-1592

### card_39e63538112304bbc18b01f6 · DLS: Dual-Logic Graph Neural Networks with Chaos-Fuzzy Residuals for Robust Link Prediction

- 查新点：NP-1
- 主要贡献：提出 DLS（Dual-Logic SAGE）归纳式框架，通过 Logistic Map 混沌注入增强节点特征区分度，并以模糊逻辑门控过滤噪声、保留高置信信号，以缓解过平滑并提升异配图上的链路预测鲁棒性。
- 相关性：0.55
- 置信度：0.97
- 来源：
  - DLS: Dual-Logic Graph Neural Networks with Chaos-Fuzzy Residuals for Robust Link Prediction：https://arxiv.org/pdf/2611.22607
    - 引文：Link prediction is a fundamental task in graph mining, critical for applications ranging from biological interaction discovery to recommender systems. While Message Passing Neural Networks (MPNNs) have achieved state-of-the-art results, they are fundamentally limited by the inadvertent suppression of high-frequency signals, as the recursive aggregation that stabilizes structural learning inherently leads to over-smoothing, rendering node representations indistinguishable in deep layers. This limitation is particularly severe in heterophilous graphs, where structural proximity does not imply feature similarity. In this paper, we propose DLS (Dual-Logic SAGE), a novel inductive framework designed to break the over-smoothing barrier via a "controlled instability" mechanism. Unlike
    - 位置：artifact abs_47c878a42f8502559d017150 chars:0-788
  - DLS: Dual-Logic Graph Neural Networks with Chaos-Fuzzy Residuals for Robust Link Prediction：https://arxiv.org/pdf/2611.22607
    - 引文：conventional methods relying on static structural heuristics, DLS introduces a dynamic residual pipeline. First, a Chaotic Injection Module utilizes the Logistic Map to diversify the feature manifold, exploiting sensitivity to initial conditions to separate topologically similar but semantically distinct nodes. Second, to mitigate the aleatoric uncertainty introduced by chaotic dynamics, a Fuzzy-Logic Gating Mechanism applies soft-thresholding to filter noise and retain only high-confidence signals. Experimental results on diverse benchmarks demonstrate that DLS effectively balances feature discrimination with robustness, significantly outperforming state-of-the-art baselines in heterophilous settings while maintaining competitive efficiency on standard homophilous graphs.
    - 位置：artifact abs_47c878a42f8502559d017150 chars:789-1572

### card_bf910a3b53db25da90a18f22 · X-KGRank: A Knowledge Graph RAG Framework for Explainable Recommendations via Pattern Mining and LLM Re-Ranking

- 查新点：NP-1
- 主要贡献：提出 X-KGRank，将结构化协同过滤与基于知识图谱检索增强的 LLM 解释结合，用于可解释推荐；文中还报告了其数据集构建、流行度选择路由策略及推荐与解释评估结果。
- 相关性：0.68
- 置信度：0.97
- 来源：
  - X-KGRank: A Knowledge Graph RAG Framework for Explainable Recommendations via Pattern Mining and LLM Re-Ranking：https://arxiv.org/pdf/2608.01732
    - 引文：Modern recommender systems produce predictions that users cannot interrogate. The two dominant improvements, collaborative filtering and LLM-based reasoning, each fall short: collaborative filtering captures behavioural signals but offers no reasoning, while large language models (LLMs) generate fluent explanations but hallucinate and are poorly grounded in a user's history. We present X-KGRank, a knowledge graph retrieval augmented framework that unifies structural collaborative filtering with LLM-based explanation. From the MovieLens-1M dataset (6,040 users, 3,704 items, 988,129 interactions) we construct a heterogeneous knowledge graph of 9,762 nodes and 999,264 edges spanning three relation types (RATED, HAS_GENRE, and CO_RATED) persisted in Neo4j. We train a LightGCN ranker with
    - 位置：artifact abs_599e5b44c8cacfb38d243e76 chars:0-794
  - X-KGRank: A Knowledge Graph RAG Framework for Explainable Recommendations via Pattern Mining and LLM Re-Ranking：https://arxiv.org/pdf/2608.01732
    - 引文：content-aware SBERT initialization and a rating weighted BPR objective, and apply a popularity selective routing strategy that grounds long-tail items (1,855 of 3,704) in knowledge-graph paths while serving popular items from pre-trained knowledge, reducing KG-augmented generations by roughly 50%. On the MovieLens-1M test set under a 99-sample protocol, X-KGRank achieves NDCG@10 = 0.2956 and Recall@10 = 0.5371, improving over a strong popularity baseline by 17.1% on both metrics, by 15.6% on NDCG@20 (0.3449 vs. 0.2983), and by 14.6% on MRR (0.2435 vs. 0.2124). Across three LLM backbones evaluated on 16 cases, a 1.5-billion-parameter model (Qwen2.5-1.5B) matches a 7-billion-parameter model (Mistral-7B) on heuristic explanation quality (0.97 vs. 0.94), yet qualitative analysis shows the
    - 位置：artifact abs_599e5b44c8cacfb38d243e76 chars:795-1590

### card_0a295f59db894c53b527e21a · GARDEN: Efficient GPU-Accelerated Billion-Scale GNN Training via Caching-Sampling-Batching Co-Design

- 查新点：NP-1
- 主要贡献：提出 GARDEN，一种面向十亿边规模图神经网络训练的 GPU 加速系统，通过缓存、采样与批处理协同设计缓解内存容量和数据传输瓶颈。
- 相关性：0.35
- 置信度：0.98
- 来源：
  - GARDEN: Efficient GPU-Accelerated Billion-Scale GNN Training via Caching-Sampling-Batching Co-Design：https://arxiv.org/pdf/2611.11043
    - 引文：Graph Neural Networks (GNNs) have shown impressive performance in diverse tasks such as social network analysis and recommendation systems. However, scaling their training to billion-edge graphs is hindered by the memory wall: GPU memory capacity falls short of the massive storage requirements for node features and topology. Sampling-based GNN training frameworks mitigate this by streaming subgraphs from CPU to GPU, but they incur prohibitive PCIe data transfers and non-coalesced memory accesses, resulting in bandwidth underutilization and low compute efficiency. We propose GARDEN, a GPU-accelerated sampling-based system that co-designs caching, sampling, and batching to eliminate these bottlenecks. GARDEN introduces three key innovations: (1) an Adaptive High-Fidelity Cache Allocator
    - 位置：artifact abs_1535a39001aee4f45304cfc7 chars:0-795
  - GARDEN: Efficient GPU-Accelerated Billion-Scale GNN Training via Caching-Sampling-Batching Co-Design：https://arxiv.org/pdf/2611.11043
    - 引文：(AHFCA) that combines offline reuse profiling and online hotness tracking to dynamically cache features and adjacency lists within a fixed GPU memory budget, avoiding static allocation waste; (2) a Grouping-based Parallel Sampler that reorders stochastic neighborhood accesses(GPS) to maximize warp occupancy and hide latency on power-law graphs; and (3) a Super-batch Degree Classifier(SDC) that fuses mini-batches into degree-homogeneous groups, enabling cache-friendly coalesced transfers and high GPU utilization. Evaluations on real-world billion-scale graphs demonstrate that GARDEN achieves 4.54x, 1.27x, and 2.97x end-to-end training speedups over DGL-UVA, DUCATI, and FastGL, respectively, while maintaining model convergence and accuracy.
    - 位置：artifact abs_1535a39001aee4f45304cfc7 chars:796-1544

### card_d0675c87db0619e63750785e · LightGCN: Simplifying and Powering Graph Convolution Network for Recommendation

- 查新点：NP-3
- 主要贡献：提出 LightGCN，通过仅保留邻居聚合来简化用于协同过滤的图卷积网络：在线性传播用户和物品嵌入后，对各层嵌入加权求和作为最终表示。文中报告该模型在相同实验设置下相较 NGCF 有显著提升。
- 相关性：0.96
- 置信度：0.98
- 来源：
  - LightGCN: Simplifying and Powering Graph Convolution Network for Recommendation：https://arxiv.org/pdf/2002.02126
    - 引文：Graph Convolution Network (GCN) has become new state-of-the-art for collaborative filtering. Nevertheless, the reasons of its effectiveness for recommendation are not well understood. Existing work that adapts GCN to recommendation lacks thorough ablation analyses on GCN, which is originally designed for graph classification tasks and equipped with many neural network operations. However, we empirically find that the two most common designs in GCNs -- feature transformation and nonlinear activation -- contribute little to the performance of collaborative filtering. Even worse, including them adds to the difficulty of training and degrades recommendation performance. In this work, we aim to simplify the design of GCN to make it more concise and appropriate for recommendation. We propose a
    - 位置：artifact abs_7b1f317968e21e0378b7fd45 chars:0-798
  - LightGCN: Simplifying and Powering Graph Convolution Network for Recommendation：https://arxiv.org/pdf/2002.02126
    - 引文：new model named LightGCN, including only the most essential component in GCN -- neighborhood aggregation -- for collaborative filtering. Specifically, LightGCN learns user and item embeddings by linearly propagating them on the user-item interaction graph, and uses the weighted sum of the embeddings learned at all layers as the final embedding. Such simple, linear, and neat model is much easier to implement and train, exhibiting substantial improvements (about 16.0\% relative improvement on average) over Neural Graph Collaborative Filtering (NGCF) -- a state-of-the-art GCN-based recommender model -- under exactly the same experimental setting. Further analyses are provided towards the rationality of the simple LightGCN from both analytical and empirical perspectives.
    - 位置：artifact abs_7b1f317968e21e0378b7fd45 chars:799-1576

### card_d00c172b75fd999e77589ff6 · FairFRESH: A Neuro-Symbolic Framework for Fair and Explainable Household Food Recommendation

- 查新点：NP-3
- 主要贡献：提出 FairFRESH 神经符号框架，将家庭食品推荐建模为受约束的公平分配：学习成员效用，在明确福利目标下分配食品，以确定性过滤器执行饮食规则，并用归因方法解释推荐。
- 相关性：0.24
- 置信度：0.99
- 来源：
  - FairFRESH: A Neuro-Symbolic Framework for Fair and Explainable Household Food Recommendation：https://arxiv.org/pdf/2610.31506
    - 引文：Recommender systems typically serve one user at a time. However, in households, members share a finite pantry and follow different dietary rules, making independent recommendations prone to resource conflicts and dietary violations. We formulate household food recommendation as constrained fair division and present FairFRESH, a neuro-symbolic framework that learns per-member utilities, allocates foods under explicit welfare objectives, enforces dietary rules through a deterministic filter, and explains recommendations using Shapley and Banzhaf attributions. Theoretically, we show that no finite penalty guarantees compliance near a dietary-rule threshold, establish approximation guarantees for greedy allocation under utilitarian and smoothed Nash objectives in the stock-free model before
    - 位置：artifact abs_a0331b9a8bbfd1c384fd21b8 chars:0-797
  - FairFRESH: A Neuro-Symbolic Framework for Fair and Explainable Household Food Recommendation：https://arxiv.org/pdf/2610.31506
    - 引文：filtering, and characterize the scale invariance of Nash welfare. We also use the minimax theorem to analyze rotating shared meals. On NHANES-derived data, the learned utility model achieves Recall@20 of 0.293, outperforming five learned recommenders (at most 0.244) but not a previous-day repetition heuristic (0.321). On held-out four-person households, Nash allocation reduces Gini disparity by 42% relative to conflict resolution while improving Recall@20 from 0.180 to 0.197. It comes within 2% of an upper bound on the smoothed Nash optimum, and rescaling one member's utilities changes at most 1.5% of assignments. All recommendations satisfy the encoded dietary rules, while attribution scores correlate with utility loss upon component removal (r = 0.76). In simulation, shared meals reduce
    - 位置：artifact abs_a0331b9a8bbfd1c384fd21b8 chars:798-1597
  - FairFRESH: A Neuro-Symbolic Framework for Fair and Explainable Household Food Recommendation：https://arxiv.org/pdf/2610.31506
    - 引文：pantry use by about one-third, and weekly rotation increases the worst-off member's utility by 38% over the best fixed meal.
    - 位置：artifact abs_a0331b9a8bbfd1c384fd21b8 chars:1598-1722

### card_89b5f10e41a26903210c008d · Designing for Ethical AI: HCI Feature Considerations to Improve Fairness and User Experience in AutoML use for Human Resources

- 查新点：NP-3
- 主要贡献：该论文从法规、商业策略与人机交互视角考察用于人力资源招聘的 AutoML 工具公平性，并提出五维 HCI 公平性评估框架，建议将公平性融入 AutoML 产品设计。
- 相关性：0.02
- 置信度：0.99
- 来源：
  - Designing for Ethical AI: HCI Feature Considerations to Improve Fairness and User Experience in AutoML use for Human Resources：https://arxiv.org/pdf/2608.07477
    - 引文：This thesis examines the fairness of Automated Machine Learning (AutoML) tools in human resource hiring systems through the combined lenses of regulation, business strategy, and Human-Computer Interaction (HCI). It argues that fairness is no longer merely an ethical concern but a critical determinant of usability, trust, legal compliance, and organizational adoption. While AutoML platforms improve efficiency by simplifying model selection and deployment, they also risk perpetuating discriminatory outcomes when trained on biased historical hiring data. Existing platforms prioritize technical performance over fairness, leaving non-expert business users unable to detect or mitigate bias effectively. The study investigates fairness gaps in AutoML tools through four research questions focused
    - 位置：artifact abs_ff1ff2621887447f4f518e49 chars:0-798
  - Designing for Ethical AI: HCI Feature Considerations to Improve Fairness and User Experience in AutoML use for Human Resources：https://arxiv.org/pdf/2608.07477
    - 引文：on fairness mechanisms, interface transparency, human oversight, and product design priorities. Drawing on frameworks such as the Technology Acceptance Model, Innovation Diffusion Theory, Human-Centered AI, Cognitive Load Theory, and Affordance Theory, the research evaluates both usability and fairness alignment. Using qualitative HCI audits and quantitative testing of eight AutoML platforms on HR datasets, the findings reveal widespread deficiencies in transparency, user control, and bias mitigation support. The thesis proposes a five-dimensional HCI-based fairness evaluation framework and recommends embedding fairness directly into AutoML product design to improve accountability, adoption, and ethical sustainability in AI-driven hiring systems.
    - 位置：artifact abs_ff1ff2621887447f4f518e49 chars:799-1555

### card_154c2bc499f42c9ce451ed7b · Loom: Hybrid Retrieval-Scoring Outfit Recommendation with Semantic Material Compatibility and Occasion-Aware Embedding Priors

- 查新点：NP-3
- 主要贡献：提出 Loom，一种结合神经嵌入检索与结构化领域评分的完整搭配推荐系统，并引入语义材质权重和场合先验等方法。
- 相关性：0.55
- 置信度：0.98
- 来源：
  - Loom: Hybrid Retrieval-Scoring Outfit Recommendation with Semantic Material Compatibility and Occasion-Aware Embedding Priors：https://arxiv.org/pdf/2605.09830
    - 引文：We present Loom, an outfit recommendation system that combines neural embedding retrieval with structured domain scoring to generate complete, coherent outfits from fashion catalogs. Given an anchor clothing item, Loom retrieves complementary pieces via slot-constrained approximate nearest neighbor search over FashionCLIP embeddings, then scores candidate outfits using a multi-objective function that integrates six signals: embedding similarity, color harmony, formality consistency, occasion coherence, style direction, and within-outfit diversity. We introduce two techniques that address limitations of purely learned or purely rule-based approaches: (1) semantic material weight, which uses CLIP embedding geometry to infer garment heaviness for layer compatibility without hand-coded
    - 位置：artifact abs_ce67a1b96b6ab7b44fc40f44 chars:0-792
  - Loom: Hybrid Retrieval-Scoring Outfit Recommendation with Semantic Material Compatibility and Occasion-Aware Embedding Priors：https://arxiv.org/pdf/2605.09830
    - 引文：material taxonomies; and (2) vibe/anti-vibe occasion priors, which embed prose descriptions of occasion contexts as anchor vectors in CLIP space and score items by differential affinity. Ablation experiments on a catalog of 620 items show that each component contributes measurably to outfit quality: the full system achieves a mean outfit score of 0.179 with a 9.3% hard violation rate, compared to 0.054 score and 16.0% violations for a category-constrained random baseline, a 3.3x improvement in score and 42% reduction in violations. Direction reranking is the single indispensable component: removing it drops score to 0.052, essentially equal to random. The system generates three stylistically distinct outfits in under 5 seconds on commodity hardware.
    - 位置：artifact abs_ce67a1b96b6ab7b44fc40f44 chars:793-1552

### card_673a312a38f5ca9621f40334 · Manifestations of Dark Matter in processes with three and four Top-Quarks

- 查新点：NP-3
- 主要贡献：研究暗物质在大型强子对撞机多顶夸克过程中的可能表现，分析暗物质媒介子的伴随产生与共振产生，并比较关键运动学观测量的微分截面。
- 相关性：0.00
- 置信度：0.99
- 来源：
  - Manifestations of Dark Matter in processes with three and four Top-Quarks：https://arxiv.org/pdf/2510.09428
    - 引文：This study explores possible manifestations of Dark Matter (DM) in processes involving multiple top quarks at the LHC. We analyze both the associated production of scalar and pseudoscalar DM Mediators with up to four top quarks, as well as their resonant production in top-rich final states, within a simplified model framework. Cross sections were calculated using the CompHEP and MadGraph packages with benchmark parameters recommended by the LHC Dark Matter Working Group. A detailed comparison of differential cross sections for key kinematic observables in three- and four-top-quark production demonstrates pronounced deviations from Standard Model predictions. The results highlight the limited feasibility of associated production channels, while resonant DM Mediator production offers
    - 位置：artifact abs_a3c054653e52f934683e0852 chars:0-792
  - Manifestations of Dark Matter in processes with three and four Top-Quarks：https://arxiv.org/pdf/2510.09428
    - 引文：realistic discovery prospects. Overall, the analysis underscores the potential of multi-top-quark final states as sensitive probes of Dark Matter at current and future collider experiments.
    - 位置：artifact abs_a3c054653e52f934683e0852 chars:793-982

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 7 | 有证据 |
| NP-2 | 0 | 0 Card |
| NP-3 | 6 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-2 | T-1 | completed | 0 |
| NP-3 | T-1 | completed | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 16 | 16 | 35 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 15 |
| Validator 通过卡 | 13 |
| 最终 accepted 卡 | 13 |
| 拒绝记录 | 2 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_74958273c91a4fedb848c213 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors |
| card_67a58acd54449e053cec740e | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | reviewed | partially_novel | 现有卡片对 LightGCN 相关机制提供了部分支持：有文献明确描述其保留邻居聚合并移除特征变换与非线性激活；另有文献给出用户—物品图上的逐层嵌入传播、邻居加权求和及对称归一化等细节。但这些判断分别来自不同文献，且部分文献是在相关工作中介绍或采用 LightGCN，而非提出该方法。现有材料没有一篇参考文献的已核实判断完整覆盖全部特征，尤其目标节点自身是否排除、归一化系数的具体定义及初始表示是否明确为用户和物品 ID 嵌入仍有未确认之处。因此，材料支持该组合具有一定新颖性，但不足以据此认定其全部机制均未被披露。 | — | 0 | 25 |
| NP-2 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |
| NP-3 | insufficient_evidence | — | 现有保留卡片中，LightGCN 摘要提供了有限的相关经验结论：特征变换与非线性激活被报告为贡献有限、增加训练难度并降低推荐表现；但摘要未核实目标所述在 NGCF 上分别移除两种操作及同时移除的受控消融，也未确认以训练损失和测试推荐准确率变化进行分析。其余保留文献涉及不同研究主题或不同消融对象，不能据此确认或排除目标组合。因关键实验设置和分析依据尚未核实，无法据现有判断裁定该查新点的新颖性。 | budget_exhausted | 0 | 8 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_ebf7601e102260168f1c4599 | completed | usable | 已读材料包括该文摘要及全文正文，足以确认其采用三层 LightGCN 骨干、在无向二部交互图上使用对称归一化邻接矩阵传播初始可训练嵌入，并明确将结构化变换置于编码后的评分模块而非消息传递中。正文给出了传播公式，但未明确说明初始嵌入是否专指用户和物品 ID 嵌入，也未逐项说明传播是否仅聚合邻居、是否排除目标节点自身，以及是否省略特征变换和非线性激活；因此这些细节仍不能据此完整确认。 |
| card_421a9525c1cd74c916deb275 | completed | partially_usable | 已读材料确认该文将 LightGCN 作为既有图协同过滤骨干，并直接概述其移除特征变换与非线性激活、保留邻居聚合；正文还说明 LightGCN 从用户—物品图产生用户和物品嵌入。材料未给出该骨干的逐层传播公式、邻居加权及对称度归一化细节，也未确认是否排除目标节点自身，因此这些机制仍不能据此判断。 |
| card_96c50d8dc00c23a7471cdc28 | completed | usable | 已读材料包括该文摘要、方法部分及结论，足以确认其作者将 LightGCN 作为协同传播主干，并明确描述了可训练的用户和物品嵌入、逐层邻居加权聚合、预计算归一化邻接矩阵，以及无学习权重矩阵和非线性激活的传播机制。文中还说明用户—物品图采用标准 LightGCN 对称归一化。当前材料未直接给出该用户—物品传播公式中是否排除目标节点自身，因此该细节仍不能确认；此外，文中对 LightGCN 的若干机制是引用并采用既有方法，不能据此将其归为本文原创。 |
| card_12f1ceb8026d7006aab941de | completed | partially_usable | 已读摘要及方法部分可用于有限比较：DIGCN 的用户—物品图传播公式明确采用邻居表示的逐层加权求和，并使用按两端节点邻居数对称归一化的系数；文中也说明行为 ID 表示随机初始化，并给出传播与融合机制。材料未明确说明该传播是否排除目标节点自身，也未说明是否省略特征变换矩阵和非线性激活，因此这些条件仍不能确认。 |
| card_39e63538112304bbc18b01f6 | completed | partially_usable | 已读摘要及正文片段可用于有限比较：正文说明 DLS 以节点特征矩阵为输入，采用 GraphSAGE 编码，并通过 ReLU、LayerNorm、MLP 适配器及级联残差注入混沌与模糊特征；这些内容确认其总体架构和部分传播相关机制。已读材料未确认用户—物品 ID 嵌入、用户—物品交互图上的逐层传播、仅邻居加权求和及其对称度归一化，也未明确目标节点自身是否参与聚合；正文虽显示存在特征变换和非线性操作，但其与所比较的具体传播规则并非同一对象条件，不能据此判为明确不符。 |
| card_bf910a3b53db25da90a18f22 | completed | partially_usable | 已读摘要确认该文献采用 LightGCN 排序器，并说明其使用内容感知 SBERT 初始化及评分加权 BPR 目标；这些信息可用于确认其推荐框架及排序器的有限背景。摘要未说明 LightGCN 的用户、物品 ID 嵌入传播方式、逐层邻居聚合公式、归一化系数，也未说明是否包含自节点、特征变换或非线性激活，因此这些机制仍无法据此比较。 |
| card_0a295f59db894c53b527e21a | completed | partially_usable | 已读材料为 GARDEN 的完整摘要，可确认其关注十亿边规模 GNN 训练，并提出缓存、采样和批处理协同设计；摘要提及推荐系统作为 GNN 应用背景，但没有说明其模型是否采用用户—物品 ID 嵌入传播，也未给出邻居聚合公式、自身节点处理、特征变换或激活机制。因此可用于比较其系统目标和摘要所述机制，不能据此确认三个具体传播特征。 |
| card_d0675c87db0619e63750785e | completed | partially_usable | 已读摘要可支持有限比较：作者报告特征变换与非线性激活对协同过滤表现贡献有限，并增加训练难度、降低推荐表现；摘要还说明 LightGCN 在相同实验设置下优于 NGCF。但摘要未交代针对 NGCF 分别移除两种操作及同时移除的具体消融设置，也未说明以训练损失和测试推荐准确率变化进行分析的细节，故这些机制仍无法由已读材料确认。 |
| card_d00c172b75fd999e77589ff6 | completed | partially_usable | 已读摘要可用于有限比较：确认 FairFRESH 研究家庭食品推荐，并报告其框架组成及推荐、公平性等评估结果；摘要未提供 NGCF 特征变换或非线性激活的消融设置，也未说明以训练损失和测试准确率分析这些操作的影响，因此相关机制比较仍无法确认。 |
| card_89b5f10e41a26903210c008d | completed | unusable | 已读材料仅为该论文摘要，能够确认其研究招聘场景 AutoML 工具的公平性，并采用 HCI 审查及对八种平台的定量测试；摘要未涉及 NGCF、特征变换或非线性激活的消融设置，也未说明训练损失与测试推荐准确率的比较，因此只能用于确认研究主题和方法范围，不能支持对两个技术特征作实质比较。 |
| card_154c2bc499f42c9ce451ed7b | completed | partially_usable | 已读材料包括 Loom 的摘要及部分正文，足以确认其在服装搭配推荐任务中进行了组件消融，并报告了共享锚点样本下的复合搭配分数、硬约束违规率等结果；移除材质兼容、场合过滤和混合嵌入等组件后分数有所上升。材料未涉及 NGCF 的特征变换或非线性激活，也未报告训练损失或测试推荐准确率，因此只能用于比较一般性的推荐系统消融设计与评价，不能确认目标特征中的具体机制。 |
| card_673a312a38f5ca9621f40334 | completed | unusable | 已读材料可用于确认该文研究暗物质媒介子与多顶夸克过程，采用截面计算及微分分布比较；但没有涉及 NGCF、特征变换或非线性激活的消融，也未报告训练损失或测试推荐准确率。因此只能作研究对象和分析内容的有限比较，不能据此判断相关协同过滤机制是否披露。 |

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | complete | passed | — |
| NP-2 | unavailable | passed | — |
| NP-3 | complete | passed | — |

### Gate 检查

| Gate | 落盘检查结果 |
| --- | --- |
| Gate A | 通过 |
| Gate B | 通过（仅审计，不阻断） |

---

## 八、现场问题与局部恢复

| 节点 | 查新点／任务 | 错误码 | 原因 | 执行状态 | 建议动作 |
| --- | --- | --- | --- | --- | --- |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| provider.request | NP-2；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-2；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-2；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-2；T-1 | execution.unknown | A tool operation failed; successful observations from this task remain available. | incomplete | manual |
| — | NP-2；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| reviewer.model | NP-3；— | harness.budget_exhausted | Reviewer execution incomplete | incomplete | stop |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-2 | evidence.missing | stop | not_requested | — | Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 部分新颖

提出 LightGCN，用于协同过滤的图卷积仅保留邻居聚合：在用户—物品交互图上对用户和物品 ID 嵌入进行线性传播，并移除特征变换、非线性激活及目标节点自连接。

**Reviewer 裁定：** 部分新颖  
**裁定理由：** 现有卡片对 LightGCN 相关机制提供了部分支持：有文献明确描述其保留邻居聚合并移除特征变换与非线性激活；另有文献给出用户—物品图上的逐层嵌入传播、邻居加权求和及对称归一化等细节。但这些判断分别来自不同文献，且部分文献是在相关工作中介绍或采用 LightGCN，而非提出该方法。现有材料没有一篇参考文献的已核实判断完整覆盖全部特征，尤其目标节点自身是否排除、归一化系数的具体定义及初始表示是否明确为用户和物品 ID 嵌入仍有未确认之处。因此，材料支持该组合具有一定新颖性，但不足以据此认定其全部机制均未被披露。  
**置信度：** 0.68  
**报告摘要：** 已有文献将 LightGCN 用作协同过滤骨干，并涉及用户—物品图上的嵌入传播。Proactive Dimension-Adaptive Denoising for Graph Collaborative Filtering via Representation Coherence 概述其移除特征变换与非线性激活、保留邻居聚合；POI Recommendation with LLM-Augmented Multi-Graph Learning and Contrastive Alignment 则描述了逐层邻居加权求和及对称归一化。DIGCN 也采用按两端节点度数归一化的邻居加权聚合，但属于多模态融合方法。上述材料分别支持部分机制，未有单篇文献完整确认本查新点所述的 ID 嵌入初始化、具体归一化、排除目标节点自身及省略变换与激活等组合。因此，该组合具有一定新颖性，但现有证据不足以认定全部机制均未被披露。  
**未完成原因：** —  
**高度相关 Work：**
  - wrk_2da748027bac8ce43cfffa9c：已读材料包括该文摘要及全文正文，足以确认其采用三层 LightGCN 骨干、在无向二部交互图上使用对称归一化邻接矩阵传播初始可训练嵌入，并明确将结构化变换置于编码后的评分模块而非消息传递中。正文给出了传播公式，但未明确说明初始嵌入是否专指用户和物品 ID 嵌入，也未逐项说明传播是否仅聚合邻居、是否排除目标节点自身，以及是否省略特征变换和非线性激活；因此这些细节仍不能据此完整确认。
F1：正文确认该文在用户—物品二部训练图上以初始可训练嵌入开始逐层传播，并称其 LightGCN 骨干生成用户和物品嵌入；但未明确初始嵌入是否为用户和物品 ID 嵌入，故仅能确认图上逐层传播这一部分。
F2：正文给出对称归一化邻接矩阵及传播公式，但已读片段不足以确认其是否仅对相连邻居作加权求和，也未明确说明系数如何由用户和物品邻居数构成；因此该特征的关键机制仍无法判断。
F3：正文给出 LightGCN 传播公式并说明评分扩展不改变消息传递，但未明确说明传播是否排除目标节点自身，也未直接确认传播层省略特征变换矩阵与非线性激活；现有材料不足以判断该特征。 (cards: card_ebf7601e102260168f1c4599)
  - wrk_196485ba50564cf84108711e：已读材料确认该文将 LightGCN 作为既有图协同过滤骨干，并直接概述其移除特征变换与非线性激活、保留邻居聚合；正文还说明 LightGCN 从用户—物品图产生用户和物品嵌入。材料未给出该骨干的逐层传播公式、邻居加权及对称度归一化细节，也未确认是否排除目标节点自身，因此这些机制仍不能据此判断。
F1：原文称 LightGCN 是在用户—物品图上运行的既有骨干，并称其产生用户和物品嵌入；但未说明这些嵌入是否为 ID 嵌入，也未披露逐层传播的具体机制，故仅能确认部分关系。
F2：原文仅概括 LightGCN 保留邻居聚合，没有说明每层的加权求和方式或基于用户、物品邻居数的对称归一化系数，现有材料不足以判断该特征。
F3：原文直接称 LightGCN 移除特征变换与非线性激活，确认了该特征的一部分；但没有说明是否聚合目标节点自身，故完整机制仍未确认。 (cards: card_421a9525c1cd74c916deb275)
  - wrk_081c8fffc7f2262b0ad62ba0：已读材料包括该文摘要、方法部分及结论，足以确认其作者将 LightGCN 作为协同传播主干，并明确描述了可训练的用户和物品嵌入、逐层邻居加权聚合、预计算归一化邻接矩阵，以及无学习权重矩阵和非线性激活的传播机制。文中还说明用户—物品图采用标准 LightGCN 对称归一化。当前材料未直接给出该用户—物品传播公式中是否排除目标节点自身，因此该细节仍不能确认；此外，文中对 LightGCN 的若干机制是引用并采用既有方法，不能据此将其归为本文原创。
F1：方法部分明确称传播前为每个用户和物品分配可训练嵌入，并说明协同路径在用户—物品图上逐层传播，确认了 ID 嵌入初始化及逐层传播；但未明确说明这些嵌入是否具体为 ID 嵌入，故仍有必要条件未确认。
F2：文中说明用户—物品图的邻接矩阵按标准 LightGCN 公式作对称归一化，并称每层表示是邻居当前表示按预计算归一化邻接矩阵加权求和，确认了邻居加权聚合及对称归一化；但未在已读材料中明确给出归一化系数是否具体基于用户和物品邻居数，也未明确排除目标节点自身，故不能确认全部条件。
F3：文中明确描述 LightGCN 的邻居聚合不使用学习到的权重矩阵或非线性激活，确认了省略特征变换矩阵与非线性激活；但未说明传播是否排除目标节点自身，因此该特征仅部分得到确认。 (cards: card_96c50d8dc00c23a7471cdc28)
  - wrk_65edf9d18b2c264df86b1f7e：已读摘要及方法部分可用于有限比较：DIGCN 的用户—物品图传播公式明确采用邻居表示的逐层加权求和，并使用按两端节点邻居数对称归一化的系数；文中也说明行为 ID 表示随机初始化，并给出传播与融合机制。材料未明确说明该传播是否排除目标节点自身，也未说明是否省略特征变换矩阵和非线性激活，因此这些条件仍不能确认。
F1：方法部分说明用户和物品的行为模态 ID 表示随机初始化，并在用户—物品图上逐层传播；这确认了 ID 初始表示及图传播，但 DIGCN 同时包含多模态表示与融合，材料未确认其传播仅以 ID 嵌入为初始表示。
F2：式（1）明确将相连邻居的上一层表示按 1/√(|N(x)||N(x̂)|) 加权求和，且说明用户与物品分别以对方为邻居，直接确认了邻居聚合及对称度归一化；该机制属于 DIGCN 自身方法。 (cards: card_12f1ceb8026d7006aab941de)
  - wrk_7c993bdc832988fc671d367e：已读摘要及正文片段可用于有限比较：正文说明 DLS 以节点特征矩阵为输入，采用 GraphSAGE 编码，并通过 ReLU、LayerNorm、MLP 适配器及级联残差注入混沌与模糊特征；这些内容确认其总体架构和部分传播相关机制。已读材料未确认用户—物品 ID 嵌入、用户—物品交互图上的逐层传播、仅邻居加权求和及其对称度归一化，也未明确目标节点自身是否参与聚合；正文虽显示存在特征变换和非线性操作，但其与所比较的具体传播规则并非同一对象条件，不能据此判为明确不符。
F1：正文将 DLS 的输入描述为一般节点特征矩阵 X，并以 GraphSAGE 编码；未说明用户和物品 ID 嵌入或用户—物品交互图上的逐层传播，因此不足以确认该特征，方法归属也无法据此判定。
F2：正文仅称基础编码器使用 GraphSAGE 捕获局部结构，未给出每层聚合公式、是否仅聚合相连邻居或基于两侧邻居数的对称归一化系数，故不足以判断该特征；归属亦无法确认。
F3：正文明确出现 SAGEConv、ReLU、LayerNorm 及 MLP 残差注入，但没有说明目标节点自身是否参与邻居聚合，也未将这些操作与该特征所指的传播规则对应起来；因此不足以判断整体特征是否披露，方法归属无法确认。 (cards: card_39e63538112304bbc18b01f6)
  - wrk_d6f3bacd106d5434ce18e99d：已读摘要确认该文献采用 LightGCN 排序器，并说明其使用内容感知 SBERT 初始化及评分加权 BPR 目标；这些信息可用于确认其推荐框架及排序器的有限背景。摘要未说明 LightGCN 的用户、物品 ID 嵌入传播方式、逐层邻居聚合公式、归一化系数，也未说明是否包含自节点、特征变换或非线性激活，因此这些机制仍无法据此比较。
F1：摘要称该文训练了 LightGCN 排序器，并提及内容感知 SBERT 初始化，但未说明该排序器是否以用户和物品 ID 嵌入为初始表示、在交互图上逐层传播；关键机制无法确认。
F2：摘要仅确认采用 LightGCN 排序器，没有给出逐层邻居加权求和或基于两侧邻居数的对称归一化机制，故不足以判断该特征。
F3：摘要未说明 LightGCN 是否排除目标节点自身聚合，也未说明是否省略特征变换矩阵和非线性激活；不能由方法名称确认这些机制。 (cards: card_bf910a3b53db25da90a18f22)
  - wrk_08b6e46977a38e1cb12f56f7：已读材料为 GARDEN 的完整摘要，可确认其关注十亿边规模 GNN 训练，并提出缓存、采样和批处理协同设计；摘要提及推荐系统作为 GNN 应用背景，但没有说明其模型是否采用用户—物品 ID 嵌入传播，也未给出邻居聚合公式、自身节点处理、特征变换或激活机制。因此可用于比较其系统目标和摘要所述机制，不能据此确认三个具体传播特征。
F1：摘要将推荐系统列为 GNN 的应用背景，并说明 GARDEN 是采样式训练系统，但未说明其是否以用户和物品 ID 嵌入为初始表示、是否在用户—物品交互图上逐层传播；这些机制无法确认。
F2：摘要提到采样和邻域访问重排，但没有说明模型层如何聚合邻居嵌入，也未给出加权求和或基于两侧邻居数的对称归一化系数，故无法判断该特征。
F3：摘要未描述目标节点自身是否参与聚合，也未说明是否使用特征变换矩阵或非线性激活；训练系统层面的缓存、采样和批处理信息不足以判断这些模型机制。 (cards: card_0a295f59db894c53b527e21a)

**原文核验证据：**
  - rev_ev_6f924782647056c8518b8b1c · wrk_2da748027bac8ce43cfffa9c · parsed_81c7f92eaac54caaedd98ab9 [0, 8000): 
Sheaf-Inspired Structured Scoring Extensions of LightGCN for Collaborative Filtering



Ksenia Belkovskaya

  
Timur Lidzhiev

  
Maria Stebliy

  
Alexander Tarakanov



Abstract

    
Graph-based collaborative filtering learns user and item representations by propagating embeddings over a user–item interaction graph. We investigate a modular, sheaf-inspired scoring extension placed on top of a three-layer LightGCN backbone. The motivation comes from cellular sheaves, where local vector spaces are related by linear restriction maps; here, this idea motivates structured, pair-dependent transformations of user and item embeddings rather than a change to graph propagation. We compare the identity inner-product scorer, diagonal, rank-one low-rank, and full matrix residual scorers, and a parameter-matched residual MLP baseline (mlp_full) on Amazon-Book, Gowalla, MovieLens-1M, and Yelp2018. We report ranking quality and catalog coverage at cutoffs 10 and 20. The selected structured variants show modest, dataset-dependent changes in ranking quality and sometimes substantial changes in coverage. Our method is inspired by sheaf geometry but does not construct a cellular sheaf or implement sheaf-Laplacian diffusion; the experiments therefore do not establish a causal benefit from sheaf geometry itself.

  



1 Introduction



Graph-based collaborative filtering has become an important
approach to modern recommender systems, as user–item
interactions can be naturally represented by a bipartite
graph. LightGCN [12] demonstrated that
simplifying graph convolution by removing feature
transformations and nonlinear activations can improve
recommendation performance while reducing model complexity.




Despite its effectiveness, conventional LightGCN relies
on the inner product of learned user and item embeddings
to estimate their compatibility. This scoring mechanism
implicitly assumes a shared embedding coordinate system
and does not explicitly model heterogeneous transformations
between user and item representations.




Cellular sheaf theory provides a mathematical framework
for describing locally varying relationships through
vector spaces and linear restriction maps
 [3, 2].
Building on this framework, Sheaf Neural Networks
 [4] and Neural Sheaf Diffusion
 [5] demonstrated how learned
geometric structures can generalize conventional
graph diffusion and address challenges such as
heterophily and oversmoothing.




More recently, sheaf-based methods have been
investigated for recommendation tasks.
Sheaf4Rec [11] demonstrated
the applicability of sheaf neural networks to
graph-based collaborative filtering. However,
introducing sheaf-based message passing may increase
model complexity compared with standard LightGCN.




The central idea of this work is to place a lightweight,
sheaf-inspired geometric scoring layer on top of LightGCN.
The LightGCN backbone first produces user and item embeddings
using its original message-passing rule. An additional
scoring module then learns a pair-dependent linear
transformation between these representations, motivated
by the restriction maps that relate local vector spaces
in cellular sheaves [3, 2].
Thus, the geometric component is an optional extension
of the compatibility function, not a replacement for
the graph encoder. This modular design lets us test
whether imposing structure on the score correction
provides a useful inductive bias beyond a generic
neural-network correction.




Importantly, we use sheaf-inspired in a specific,
limited sense: we borrow the idea of structured maps
between representation spaces, but do not assign
formal stalks and restriction maps to every vertex
and edge or enforce sheaf consistency. In particular,
our model does not introduce sheaf-Laplacian diffusion
into LightGCN propagation.




We evaluate several transformation families,
including diagonal, full, and low-rank operators,
and compare them against the standard inner-product
scorer and a parameter-matched residual MLP baseline.




Our experiments are conducted on four recommendation
datasets: Amazon-Book, Gowalla, MovieLens-1M,
and Yelp2018. We assess ranking quality using
Recall, NDCG, MRR, and Precision, together with
catalog coverage at cutoffs 10 and 20.






2 Related Work



2.1 Mathematical Foundations of Cellular Sheaves



Cellular sheaves provide a general framework for
representing local-to-global consistency in
structured spaces. Curry [3]
established mathematical foundations for sheaves
and cosheaves, including their applications to
discrete structures.




Hansen and Ghrist [2]
developed a spectral theory of cellular sheaves,
introducing sheaf Laplacians that generalize
classical graph Laplacians. Unlike conventional
graph operators, sheaf Laplacians incorporate
linear restriction maps connecting vector spaces
associated with graph elements.




These constructions provide a theoretical
motivation for structured transformations
between local representations.






2.2 Sheaf Neural Networks



Hansen and Gebhart [4]
introduced Sheaf Neural Networks, extending
graph neural network architectures through
sheaf-based diffusion operators.




Bodnar et al. [5]
proposed Neural Sheaf Diffusion, demonstrating
that learnable sheaf structures can improve
representation learning on graphs with
heterophilous relationships and mitigate
oversmoothing.




Barbero et al. [6]
investigated Sheaf Neural Networks with
Connection Laplacians, exploring structured
geometric operators for graph learning.




Subsequent studies extended sheaf-based
representation learning in several directions.
Duta et al. [7]
generalized sheaf neural networks to hypergraphs,
allowing higher-order interactions to be modeled.




He et al. [8]
introduced sheaf-based positional encodings,
demonstrating how sheaf operators can provide
structural information for graph neural networks.




Zaghen et al. [9]
investigated nonlinear diffusion using adaptive
sheaf Laplacians, while Hernandez Caralt
et al. [10]
studied joint diffusion processes as an
inductive bias in sheaf neural networks.




Together, these studies highlight the importance
of structured geometric operators for learning
expressive graph representations.






2.3 Graph-Based Recommendation



LightGCN [12] established
a simplified graph-based collaborative filtering
architecture by eliminating unnecessary feature
transformations and nonlinear activation functions
from graph convolution.




Self-supervised Graph Learning for Recommendation
(SGL) [13] further demonstrated
the effectiveness of contrastive learning
for improving graph-based recommendation
representations.




More recently, Purificato et
al. [11]
proposed Sheaf4Rec, adapting sheaf neural
networks to graph-based recommendation tasks.




Unlike methods that introduce sheaf operators
into message passing, our approach retains
standard LightGCN propagation and applies
lightweight structured transformations
during user–item scoring.




This design allows us to investigate whether
geometrically motivated parameterizations
offer advantages over both conventional
inner-product scoring and unstructured
neural scoring functions.








3 Model and Training



3.1 LightGCN backbone



Let  \mathcal{U}  and  \mathcal{I}  be the user and item sets and let  A  represent the undirected bipartite training graph. Its symmetrically normalized adjacency is  \widetilde{A}=D^{-1/2}AD^{-1/2} . The initial trainable embeddings are stacked into  E^{(0)} . For layers  \ell=1,\ldots,L , propagation is




	
 E^{(\ell)}=\widetilde{A}E^{(\ell-1)},\qquad Z=\frac{1}{L+1}\sum_{\ell=0}^{L}E^{(\ell)}. 	
	
(1)	


The score for user  u  and item  i  is  \hat{y}_{ui}=z_{u}^{\top}z_{i} . The inspected code uses a mean over all layer embeddings, including layer zero, with  L=3  and embedding dimension  d=64 .




Training uses Bayesian personalized ranking (BPR) [1]. For a sampled positive interaction  (u,i)  and negative item  j , the ranking term is  \operatorname{s
  - rev_ev_8d7d4997f573b453a6044162 · wrk_2da748027bac8ce43cfffa9c · parsed_81c7f92eaac54caaedd98ab9 [8000, 16000): oftplus}(\hat{y}_{uj}-\hat{y}_{ui}) . The loss adds regularization over the initial embeddings of the sampled user, positive item, and negative item:




	
 \mathcal{L}=\mathcal{L}_{\mathrm{BPR}}+\lambda_{2}\mathcal{L}_{2},\quad\mathcal{L}_{2}=\frac{\|e_{u}^{(0)}\|_{2}^{2}+\|e_{i}^{(0)}\|_{2}^{2}+\|e_{j}^{(0)}\|_{2}^{2}}{2B}, 	
	
(2)	


where  B  is the minibatch size and the numerator is summed over its triples.






3.2 Structured scoring extensions and MLP baseline



We interpret the extension as a geometrically motivated post-encoder layer: LightGCN generates embeddings, and the scorer applies pair-dependent linear maps to those embeddings. This architectural separation is intentional. Cellular sheaves motivate the use of maps between local vector spaces [2, 4], but the maps below are learned scoring corrections, not formal sheaf restriction maps. The supplied sheafrec code applies these post-encoder scoring functions to user and item embeddings  u,v\in\mathbb{R}^{64} . Its input features are




	
 \phi(u,v)=[u;v;u\odot v;|u-v|]. 	
	
(3)	


The identity reference uses  s_{\mathrm{id}}(u,v)=u^{\top}v . A structured scorer produces a pair-dependent matrix  \Delta_{m}(u,v)  and computes




	
 s_{m}(u,v)=u^{\top}v+\alpha u^{\top}\Delta_{m}(u,v)v. 	
	
(4)	


For diagonal,  \Delta_{m}  is diagonal; for low_rank_r1, it factors as a rank-one matrix; and for full, the predicted residual is a dense matrix. We treat these parameterizations as progressively more flexible choices for a sheaf-inspired geometric layer. Their role is analogous to a learned transformation between the user and item embedding spaces, but they are not sheaf restriction maps in the formal mathematical sense. The predicted matrices do not modify the LightGCN propagation matrix, and we do not build a sheaf Laplacian.




To control for the possibility that gains merely arise from adding a neural scorer, we include mlp_full. It uses the same pair features and a residual dot-product skip:




	
 s_{\mathrm{MLP}}(u,v)=u^{\top}v+\alpha f_{\theta}(\phi(u,v)). 	
	
(5)	


The implementation uses two hidden linear layers with GELU and dropout, followed by a scalar output; their widths are chosen to approximately match the parameter budget of the full structured scorer. Matching parameter counts is a useful control but does not equalize all inductive biases or computational costs. The supplied aggregate results cover multiple implementations; full experimental provenance and hyperparameter parity should be verified against run logs before submission.






3.3 Separate contrastive-learning implementation



The provided CL code constructs two independent views by dropping training interactions with probability 0.1 per view, recalculates graph normalization, and computes symmetric InfoNCE between embeddings of matching user or item IDs. It uses temperature  \tau=0.2 , up to 256 users and 256 items per minibatch, and an objective




	
 \mathcal{L}_{\mathrm{CL\ run}}=\mathcal{L}_{\mathrm{BPR}}+\lambda_{2}\mathcal{L}_{2}+0.05(\mathcal{L}_{\mathrm{user}}^{\mathrm{NCE}}+\mathcal{L}_{\mathrm{item}}^{\mathrm{NCE}}). 	
	
(6)	


The CL experiment is not represented by the identity-versus-extension results reported below, so no performance conclusion about CL is drawn from these tables.








4 Experimental Setup



Datasets and evaluation.



We analyze Amazon-Book, Gowalla, MovieLens-1M (ML-1M), and Yelp2018 using the supplied aggregated results for the test split only. The output reports Recall, normalized discounted cumulative gain (NDCG), mean reciprocal rank (MRR), Precision, and item Coverage, each at  K\in\{10,20\} . Higher values are better for all five measures. Coverage reflects the variety of items appearing in recommendation lists; its exact denominator and evaluation population should be confirmed from the original experiment’s evaluation code.






Optimization protocol.



The available LightGCN implementation and project README specify Xavier initialization, Adam ( 10^{-3}  learning rate), explicit embedding regularization ( 10^{-4} ), batch size 1024 (2048 for Amazon-Book), at most 1000 epochs, and checkpoint selection by validation Recall@20 with patience of 50 epochs. It uses saved data splits, excludes known interactions from ranking candidates, and evaluates the full item ranking. These are documented properties of the provided LightGCN/CL code, but should be cross-checked against the actual extension experiment logs before being stated as settings of every variant.






Seeds and comparison rule.



The Gowalla, ML-1M, and Yelp2018 test results aggregate five seeds (0–4); Amazon-Book test results contain one seed (0). For readability, we show means without standard deviations; thus the tables do not establish statistical significance. For each dataset, the displayed structured comparator was chosen by its test NDCG@20 among the supplied variants. This is a descriptive post-hoc selection, not a valid held-out model-selection protocol. A final study should choose each comparator on the validation set and then report its test performance without reselection.








5 Results






Dataset	
Model	
Recall@10	
NDCG@10	
MRR@10	
Precision@10	
Coverage@10	




Amazon-Book	
identity	
0.023226	
0.024627	
0.054500	
0.018927	
0.323999	


	
diagonal	
0.023516	
0.024974	
0.055128	
0.019180	
0.354141	


	
mlp_full	
0.023083	
0.024355	
0.053211	
0.018703	
0.479186	


Gowalla	
identity	
0.119028	
0.129695	
0.261143	
0.072200	
0.365033	


	
low_rank_r1	
0.119319	
0.129984	
0.261937	
0.072261	
0.359962	


	
mlp_full	
0.117079	
0.127674	
0.257245	
0.071279	
0.411322	


ML-1M	
identity	
0.080007	
0.040098	
0.028146	
0.008001	
0.497867	


	
full	
0.081696	
0.040953	
0.028738	
0.008170	
0.506724	


	
mlp_full	
0.081000	
0.040983	
0.028949	
0.008100	
0.598866	


Yelp2018	
identity	
0.035973	
0.041142	
0.096698	
0.032016	
0.209488	


	
diagonal	
0.035946	
0.041121	
0.096627	
0.032014	
0.230798	


	
mlp_full	
0.035528	
0.040631	
0.095611	
0.031650	
0.277013	



Table 1: Test results at  K=10 : identity, the selected structured transport-inspired extension, and a parameter-matched residual MLP (mlp_full). Bold indicates the best mean across the three methods for each dataset and metric.





Dataset	
Model	
Recall@20	
NDCG@20	
MRR@20	
Precision@20	
Coverage@20	




Amazon-Book	
identity	
0.039582	
0.031028	
0.060259	
0.016422	
0.456501	


	
diagonal	
0.039775	
0.031302	
0.060803	
0.016525	
0.484296	


	
mlp_full	
0.039476	
0.030826	
0.058938	
0.016318	
0.621830	


Gowalla	
identity	
0.168863	
0.143631	
0.268220	
0.051729	
0.566477	


	
low_rank_r1	
0.169097	
0.143908	
0.269001	
0.051761	
0.559728	


	
mlp_full	
0.166579	
0.141496	
0.264345	
0.051142	
0.615427	


ML-1M	
identity	
0.132781	
0.053299	
0.031694	
0.006639	
0.605077	


	
full	
0.136889	
0.054768	
0.032456	
0.006844	
0.609560	


	
mlp_full	
0.135299	
0.054581	
0.032613	
0.006765	
0.728274	


Yelp2018	
identity	
0.061375	
0.050433	
0.105331	
0.027539	
0.306823	


	
diagonal	
0.061509	
0.050475	
0.105303	
0.027576	
0.327045	


	
mlp_full	
0.060481	
0.049711	
0.104117	
0.027140	
0.393734	



Table 2: Test results at  K=20 : identity, the selected structured transport-inspired extension, and a parameter-matched residual MLP (mlp_full). Bold indicates the best mean across the three methods for each dataset and metric.


Ranking quality.



The structured variants and the parameter-matched MLP yield relatively small differences on most ranking metrics. At  K=20 , diagonal improves NDCG on Amazon-Book from 0.031028 to 0.031302, rank-one low-rank improves it on Gowalla from 0.143631 to 0.143908, and full improves it on ML-1M from 0.053299 to 0.054768. On Yelp2018, diagonal changes NDCG@20 from 0.050433 to 0.050475 while the identity reference retains slightly higher MRR@20. At  K=10 , identity is marginally better than diagonal across all four reported accuracy measures on Yelp2018.






Structured models versus the MLP control.



At  K=20 , th
  - rev_ev_44eb85f76dee79d37a76b593 · wrk_2da748027bac8ce43cfffa9c · parsed_81c7f92eaac54caaedd98ab9 [16000, 21304): e selected structured model exceeds mlp_full in NDCG on Amazon-Book (0.031302 vs. 0.030826), Gowalla (0.143908 vs. 0.141496), ML-1M (0.054768 vs. 0.054581), and Yelp2018 (0.050475 vs. 0.049711). However, the MLP often achieves greater catalog coverage: Coverage@20 is 0.621830 on Amazon-Book, 0.615427 on Gowalla, 0.728274 on ML-1M, and 0.393734 on Yelp2018. Hence the structured scorers are not unconditionally superior; there is a ranking–coverage trade-off. Moreover, these comparisons are descriptive, and the structured candidates were chosen post hoc from test results.








6 Limitations and Future Work



Several limitations constrain interpretation. First, although the structured scoring architectures are documented in the new code archive, complete correspondence between the reported run logs and the supplied source should be verified. Second, model comparators were selected using test NDCG@20, introducing selection bias. Third, Amazon-Book contains only one test seed, and no inferential test is presented for the five-seed datasets. Fourth, matching an MLP to the full scorer by parameter count does not equalize training or inference compute, and the selected diagonal or rank-one models may have different budgets. Before publication, we plan to verify identical data splits and training protocols, select models solely by validation performance, and report paired seed-level differences and runtime/memory costs. No current experiment isolates sheaf-geometric constraints or sheaf diffusion, so any claim that sheaf geometry itself caused improvements would be premature.






7 Conclusion



We studied a modular way to place sheaf-inspired, structured scoring transformations on top of a LightGCN backbone without changing its message passing. Across four datasets, the supplied results suggest modest and dataset-dependent NDCG@20 gains from selected structured extensions over identity and the matched MLP, alongside potentially larger differences in coverage. These results support further investigation of structured geometric inductive biases in scoring; they do not establish the effect of a formally defined sheaf or sheaf diffusion. Future work should validate comparator selection, report seed-level uncertainty, and directly test explicit sheaf constraints.






References



      
[1]
 S. Rendle, C. Freudenthaler, Z. Gantner, and L. Schmidt-Thieme, “BPR: Bayesian Personalized Ranking from Implicit Feedback,” Proceedings of UAI, 2009.



      
[2]

J. Hansen and R. Ghrist,
“Toward a Spectral Theory of Cellular Sheaves,”
Journal of Applied and Computational Topology,
vol. 3, pp. 315–358, 2019.
doi: 10.1007/s41468-019-00038-7.



      
[3]

J. Curry,
“Sheaves, Cosheaves and Applications,”
Ph.D. dissertation,
University of Pennsylvania, 2014.
arXiv:1303.3255.



      
[4]

J. Hansen and T. Gebhart,
“Sheaf Neural Networks,”
arXiv preprint arXiv:2012.06333, 2020.



      
[5]

C. Bodnar, F. Di Giovanni, B. P. Chamberlain,
P. Liò, and M. M. Bronstein,
“Neural Sheaf Diffusion: A Topological Perspective
on Heterophily and Oversmoothing in GNNs,”
in Advances in Neural Information
Processing Systems (NeurIPS),
vol. 35, 2022.



      
[6]

F. Barbero, C. Bodnar, H. Sáez de Ocáriz Borde,
M. Bronstein, P. Veličković,
and P. Liò,
“Sheaf Neural Networks with Connection Laplacians,”
in Proceedings of the Topological, Algebraic,
and Geometric Learning Workshops,
PMLR, vol. 196, pp. 28–36, 2022.



      
[7]

I. Duta, G. Cassarà, F. Silvestri, and P. Liò,
“Sheaf Hypergraph Networks,”
in Advances in Neural Information
Processing Systems (NeurIPS),
vol. 36, 2023.



      
[8]

Y. He, C. Bodnar, and P. Liò,
“Sheaf-based Positional Encodings
for Graph Neural Networks,”
in Proceedings of the NeurIPS Workshop
on Symmetry and Geometry in Neural Representations,
PMLR, vol. 228, 2024.



      
[9]

O. Zaghen, A. Longa, S. Azzolin,
L. Telyatnikov, A. Passerini, and P. Liò,
“Sheaf Diffusion Goes Nonlinear:
Enhancing GNNs with Adaptive Sheaf Laplacians,”
in Proceedings of the Geometry-grounded
Representation Learning and Generative Modeling
Workshop (GRaM),
PMLR, vol. 251, pp. 264–276, 2024.



      
[10]

F. Hernandez Caralt, G. Bernárdez Gil,
I. Duta, P. Liò, and E. Alarcón Cot,
“Joint Diffusion Processes as an Inductive Bias
in Sheaf Neural Networks,”
in Proceedings of the Geometry-grounded
Representation Learning and Generative Modeling
Workshop (GRaM),
PMLR, vol. 251, pp. 249–263, 2024.



      
[11]

A. Purificato, G. Cassarà, F. Siciliano,
P. Liò, and F. Silvestri,
“Sheaf4Rec: Sheaf Neural Networks
for Graph-based Recommender Systems,”
ACM Transactions on Recommender Systems,
2025.
doi: 10.1145/3742898.



      
[12]

X. He, K. Deng, X. Wang, Y. Li,
Y. Zhang, and M. Wang,
“LightGCN: Simplifying and Powering Graph
Convolution Network for Recommendation,”
in Proceedings of the 43rd International
ACM SIGIR Conference on Research and
Development in Information Retrieval,
pp. 639–648, 2020.
doi: 10.1145/3397271.3401063.



      
[13]

J. Wu, X. Wang, F. Feng, X. He,
L. Chen, J. Lian, and X. Xie,
“Self-supervised Graph Learning for Recommendation,”
in Proceedings of the 44th International
ACM SIGIR Conference on Research and
Development in Information Retrieval,
pp. 726–735, 2021.
doi: 10.1145/3404835.3462862.



    




  - rev_ev_bdf1774bc91d2cbc6f49308e · wrk_196485ba50564cf84108711e · parsed_89c2368771019ba8f77d18b7 [0, 8000): 
Proactive Dimension-Adaptive Denoising for Graph Collaborative Filtering via Representation Coherence

CCS: Information systems Recommender systems


Wenjun Li

Note: Equal contribution.

Affiliation: Netease Media Group, Beijing, China

email: liwenjun01@corp.netease.com

, 
Dong Zhao

Note: Corresponding author.

Affiliation: Netease Media Group, Beijing, China

email: zhaodong03@corp.netease.com

, 
Jiaying Shi

Affiliation: Netease Media Group, Beijing, China

email: shijiaying@corp.netease.com

, 
Juan Zhang

Affiliation: Netease Media Group, Beijing, China

email: zhangjuan1@corp.netease.com

, 
Zhaoming Pan

Affiliation: Netease Media Group, Beijing, China

email: panzhaoming@corp.netease.com

 and 
Zhimin Zhang

Affiliation: Netease Media Group, Beijing, China

email: zhangzhimin@corp.netease.com


2026


Abstract.

    
Implicit feedback in recommender systems contains noisy interactions (e.g., accidental clicks, impulse purchases) that propagate through user–item graphs and contaminate learned representations. Existing explicit denoising methods uniformly rely on training loss to estimate interaction reliability. However, loss is a fundamentally passive signal: it detects noise only after it has caused prediction errors, and it is heavily confounded by training stage, negative sampling, and hard positives.

    
We propose Noise-aware Dimension Learning (NDL), a proactive dimension-adaptive denoising framework. NDL introduces Representation Coherence Detection (RCD), which evaluates the coherence between an interaction representation and the user’s historical preference centroid in embedding space, providing an active noise signal independent of loss. RCD and the loss signal are fused via activity-aware weighting (active users rely more on coherence while cold-start users automatically fall back to loss), and the fused estimate drives an interaction-level dimension-adaptive mask that limits the effective representation capacity of unreliable interactions. A lightweight contrastive regularizer further improves embedding uniformity, stabilizing the geometry on which RCD discriminates. On three public benchmarks NDL consistently outperforms state-of-the-art denoising methods, lifting Recall@5 by +17.95% on Amazon-book, +12.33% on Yelp, and +5.63% on MovieLens-1M over the strongest baseline DAR; the core variant without contrastive learning already surpasses DAR on sparser datasets, confirming representation coherence as the primary driver of these gains. NDL is confined to the training loop and is serving-compatible with LightGCN-based production pipelines, adding no online latency or parameters at inference time. Code: https://github.com/GordonDongZHAO/NDL

  



Keywords: 
Dimension-Adaptive Learning; Implicit Feedback Denoising; Graph-Based Collaborative Filtering; Denoising Recommendation



1. Introduction



Recommender systems are the backbone of modern online platforms, spanning e-commerce, streaming services, and social networks. Modern collaborative filtering (Hu et al., 2008; Rendle et al., 2009; He et al., 2017) learns user and item representations from large-scale implicit feedback. Graph-based collaborative filtering methods, particularly LightGCN (He et al., 2020b), have become the dominant paradigm by propagating embeddings on user–item bipartite graphs to capture high-order collaborative signals. However, real-world implicit feedback is inherently noisy: users may click out of curiosity, make impulse purchases during flash sales, or accidentally interact with irrelevant items. When these noisy interactions are involved in graph propagation, user preference representations are contaminated, leading to degraded recommendation accuracy and personalization.




1.1. Limitations of Existing Denoising Methods



A growing body of work addresses noisy interactions from various perspectives. Crucially, we observe that virtually all existing explicit denoising methods share the same noise estimation information source: the model’s training loss.




Truncated loss (T-CE) (Wang et al., 2021) drops interactions whose loss exceeds a fixed threshold from gradient updates; Reweighted loss (R-CE) (Wang et al., 2021) assigns smaller gradient weights to interactions with higher loss; and Dimension-adaptive (DAR) (Lai et al., 2025) maps per-interaction loss values to effective dimension counts.




Although these methods differ in how they suppress noise, they are unified in where the noise signal originates: cross-entropy (CE) loss. This is fundamentally a passive mechanism—noise can only be detected after the model has already been misled by noisy samples, manifested as large prediction errors. Moreover, CE loss is itself influenced by negative sampling stochasticity, user activity distributions, and training stage, making it unreliable as the sole noise indicator.






1.2. Active Signals in Embedding Space



Beyond the passivity issues above, training-stage ambiguity, popularity confounding, and late-training memorization (Zhang et al., 2017; Arpit et al., 2017) further erode loss-based signals. We identify a complementary cue overlooked by prior work: in the embedding space of graph collaborative filtering, the interaction representation of a noisy interaction deviates from the user’s aggregated history, showing markedly lower geometric coherence than clean ones.




Preference Coherence Hypothesis.



Let  \mathbf{r}_{ui}=\mathbf{e}_{u}\odot\mathbf{e}_{i}  denote the interaction representation and  \bar{\mathbf{r}}_{u}=\frac{1}{|\mathcal{N}_{u}|}\sum_{j\in\mathcal{N}_{u}}\mathbf{e}_{u}\odot\mathbf{e}_{j}  the user’s historical mean. We posit:




(1)	
	
 \displaystyle\text{Clean:}\;\;\text{coh}_{ui} 	
 \displaystyle=\cos(\mathbf{r}_{ui},\bar{\mathbf{r}}_{u})\approx 1, 	
	


(2)	
	
 \displaystyle\text{Noisy:}\;\;\text{coh}_{ui} 	
 \displaystyle=\cos(\mathbf{r}_{ui},\bar{\mathbf{r}}_{u})\ll 1. 	
	


Intuitively, a user’s history forms a stable “preference centroid”  \bar{\mathbf{r}}_{u} ; an accidental click on an off-taste item deviates from it. The hypothesis assumes short-term preference stability—genuine exploration (e.g., new users) may also yield low coherence, a risk NDL mitigates via activity-aware fusion (§3.2).




Figure 1. The “rescue effect” of coherence on subsets where loss-based discrimination fails. Top: false negatives (true noise with low BCE),  22.4\%  have  \text{coh}\leq 0.87 . Bottom: false positives (clean with high loss),  19.6\%  have  \text{coh}>0.87 .Two stacked histogram panels comparing coherence distributions on the two error subsets where loss-based DAR fails. Top: coherence of false negatives (12,145 noisy samples retained by DAR), with a left tail where ~22.4\% fall below 0.87. Bottom: coherence of false positives (68,689 clean samples suppressed by DAR), skewed high, with ~19.6\% above 0.87. Together they show coherence recovers noise the loss misses and preserves clean samples the loss wrongly suppresses.


Figure 1 quantifies this complementarity on MovieLens using the best DAR checkpoint, with BCE thresholded by DAR’s adaptive cutoff and coherence by the sample median ( \approx 0.87 ). On the two failure subsets of loss-based judgment, a non-trivial fraction of retained noise still shows low coherence (deviating from the centroid despite well-fitted loss), while a comparable fraction of suppressed clean samples retains high coherence (structurally aligned with long-term preferences). Thus loss and coherence are orthogonally complementary—loss captures immediate fitting, coherence reflects long-term preference conformity, free from training-stage, negative-sampling, or hard-positive ambiguities. This empirically grounds NDL’s fusion of loss with coherence and explains why RCD simultaneously cuts false negatives and false positives, consistently beating DAR.








1.3. Proposed Framework and Contributions



Rather than chasing a single “perfect” noise detector, NDL accepts that every signal has bl
  - rev_ev_f1dc41afe06aa6b906e0f343 · wrk_196485ba50564cf84108711e · parsed_89c2368771019ba8f77d18b7 [8000, 16000): ind spots and cancels them out by fusing an active coherence signal with the passive loss signal, with a contrastive regularizer shaping the embedding geometry on which coherence is measured. Our contributions are:


• 

Active coherence signal (RCD): an embedding-geometry-based noise estimator independent of prediction error, addressing the passivity, training-stage, and hard-positive ambiguity of loss-based denoising.




• 

Activity-aware dimension-level denoising: an activity-adaptive RCD/Loss fusion converted into interaction-level dimension-adaptive masks, so that reliable interactions use full capacity while unreliable ones are confined to limited dimensions.




• 

Systematic validation: on three benchmarks of widely different sparsity, NDL consistently improves over the SOTA baseline DAR; the core variant without contrastive regularization already surpasses DAR on the sparser Yelp and Amazon-book, isolating RCD itself as the dominant active signal.












2. Related Work


Schematic overview of the NDL training pipeline. The user--item graph is fed into a LightGCN backbone to produce user and item embeddings. From the embeddings, two parallel branches estimate per-interaction noise: an RCD branch that computes the cosine coherence between the current interaction representation and the user's historical preference centroid, and a Loss branch that uses an EMA-smoothed cross-entropy loss. The two noise signals are combined through an activity-aware fusion module weighted by user interaction count, and the fused noise estimate is converted into an interaction-level dimension-adaptive mask that controls how many embedding dimensions each interaction contributes to the prediction. A separate contrastive regularization branch perturbs the embeddings to produce two augmented views and applies an InfoNCE loss, serving only to improve embedding space geometry rather than to estimate noise.

Figure 2. Overview of the NDL framework. Two parallel branches estimate per-interaction noise (RCD on embedding geometry, Loss on EMA-smoothed CE); activity-aware fusion blends them; the fused score drives a dimension-adaptive mask that touches the prediction. CL is an off-path regularizer that only shapes embedding geometry.Schematic overview of the NDL training pipeline. The user–item graph is fed into a LightGCN backbone to produce user and item embeddings. From the embeddings, two parallel branches estimate per-interaction noise: an RCD branch that computes the cosine coherence between the current interaction representation and the user's historical preference centroid, and a Loss branch that uses an EMA-smoothed cross-entropy loss. The two noise signals are combined through an activity-aware fusion module weighted by user interaction count, and the fused noise estimate is converted into an interaction-level dimension-adaptive mask that controls how many embedding dimensions each interaction contributes to the prediction. A separate contrastive regularization branch perturbs the embeddings to produce two augmented views and applies an InfoNCE loss, serving only to improve embedding space geometry rather than to estimate noise.


2.1. Graph Collaborative Filtering



NGCF (Wang et al., 2019) first introduced graph neural networks into collaborative filtering by performing message passing on user–item graphs. LightGCN (He et al., 2020b) simplified NGCF by removing feature transformations and nonlinear activations, retaining only neighborhood aggregation. LightGCN has become the de facto standard backbone for subsequent work and serves as the base model in our framework.






2.2. Explicit Denoising for Recommendation



Explicit denoising methods identify and suppress noisy interactions during training, and can be grouped by their noise signal source. Loss-based methods (T-CE, R-CE (Wang et al., 2021), BOD (Wang et al., 2023), Double Correction (He et al., 2024), DAR (Lai et al., 2025)) truncate, reweight, or dimension-adapt interactions based on per-sample loss; DAR in particular grounds the dimension mapping in the Information Bottleneck principle and achieves the state-of-the-art performance. Cross-model agreement methods (DeCA (Wang et al., 2022b), SGDL (Gao et al., 2022)) leverage two models or memorized clean signal to denoise. Graph-structural methods (RGCF (Tian et al., 2022), SLED (Zhang et al., 2023), DDRM (Zhao et al., 2024)) prune unreliable edges, transfer self-supervised structural priors, or apply diffusion-based embedding robustification. Other directions include reinforcement-learning instance selection (AutoDenoise (Lin et al., 2023)), preference-guided social pruning (Quan et al., 2023), willingness–action decomposition (UDT (Chua et al., 2024)), and most recently LLM-based reasoning combined with information-bottleneck alignment (LLaRD (Wang et al., 2025)). This line of work is also conceptually related to noisy-label robust learning (Zhang and Sabuncu, 2018; Han et al., 2018; Li et al., 2020).




A key observation is that the noise estimation of all above methods directly or indirectly depends on training objective feedback. The RCD proposed in this paper provides a noise signal from embedding geometric coherence, independent of prediction error, and orthogonally complementary to the above methods. Therefore, we adopt DAR’s dimension-adaptive mechanism, originally derived from an information-bottleneck view (Lai et al., 2025; Tishby et al., 2000; Tishby and Zaslavsky, 2015), but drive it with our active coherence signal rather than DAR’s loss-based score.






2.3. Self-Supervised, Alignment, and Implicit Robustness



The alignment–uniformity framework (Wang and Isola, 2020; Wang et al., 2022a) establishes that high-quality representations should keep similar entities close while spreading the embedding space uniformly; our RCD fits this view by detecting noise via misalignment to the user’s historical pattern, and dimension adaptation prevents noise from contaminating high-value dimensions. Self-supervised contrastive methods (SGL (Wu et al., 2021), NCL (Lin et al., 2022), SimGCL (Yu et al., 2022), XSimGCL (Yu et al., 2023a), HCCF (Xia et al., 2022), LightGCL (Cai et al., 2023); survey (Yu et al., 2023b)) and DirectAU (Wang et al., 2022a) improve recommendation through augmented views, and InfoNCE (van den Oord et al., 2018) implicitly promotes uniformity (Yu et al., 2022; Wang and Isola, 2020) for some auxiliary noise robustness. However, this robustness is implicit: CL methods cannot identify which interactions are noisy nor apply differentiated per-interaction treatment. NDL treats the two paradigms as complementary, using a lightweight CL module solely to improve embedding uniformity for RCD’s coherence-based noise detection.








3. Method: Noise-Aware Dimension Learning



Figure 2 sketches the NDL training pipeline. LightGCN produces user and item embeddings from the user–item graph. Two parallel branches estimate per-interaction noise: an RCD branch that scores the coherence between the current interaction representation  \mathbf{r}_{ui}=\mathbf{e}_{u}\odot\mathbf{e}_{i}  and the user’s historical centroid  \bar{\mathbf{r}}_{u}  (active signal  \alpha^{\text{RCD}}_{ui} , independent of training error), and a Loss branch that consumes the EMA-smoothed CE loss ( \alpha^{\text{loss}}_{ui} , complementary in cold-start, exploration, and multi-interest cases). The two scores are blended by activity-aware fusion—weighting RCD higher for users with rich history and the loss signal higher for cold-start users—and the fused estimate  \alpha_{ui}  drives a per-interaction dimension-adaptive mask: a suspicious interaction is allowed only a fraction of the embedding dimensions rather than being discarded outright. A contrastive regularization branch (bottom) shapes the embedding geometry to make coherence more discriminative; it does not itself produce a noise score nor enter the fusion.




3.1. Representation Coherence Detectio
  - rev_ev_b2218a39278c4b1648a8e0dd · wrk_196485ba50564cf84108711e · parsed_89c2368771019ba8f77d18b7 [16000, 24000): n (RCD)



Interaction Representation



We define the interaction representation as the element-wise product of user and item embeddings:




(3)	
	
 \mathbf{r}_{ui}=\mathbf{e}_{u}\odot\mathbf{e}_{i}\in\mathbb{R}^{d}. 	
	


This representation captures each embedding dimension’s contribution to user–item affinity.






Historical Mean Representation



The user’s historical mean representation aggregates all past interactions:




(4)	
	
 \bar{\mathbf{r}}_{u}=\frac{1}{|\mathcal{N}_{u}|}\sum_{j\in\mathcal{N}_{u}}\mathbf{e}_{u}\odot\mathbf{e}_{j}\in\mathbb{R}^{d}. 	
	


This vector serves as a compact summary of the user’s typical interaction pattern in embedding space. In practice,  \bar{\mathbf{r}}_{u}  is recomputed at the beginning of each training epoch using current embeddings to reflect the latest representation state.






Coherence Score



The coherence between the current interaction and the historical pattern is measured via cosine similarity:




(5)	
	
 \text{coh}_{ui}=\frac{\mathbf{r}_{ui}\cdot\bar{\mathbf{r}}_{u}}{\|\mathbf{r}_{ui}\|\cdot\|\bar{\mathbf{r}}_{u}\|+\varepsilon}\in[-1,1], 	
	


where  \varepsilon>0  (set to  10^{-8} ) is a small constant for numerical stability.






RCD Noise Estimate



Lower coherence indicates greater deviation from the user’s established pattern, suggesting higher noise probability:




(6)	
	
 \alpha^{\text{RCD}}_{ui}=\sigma\left(\frac{\tau_{\text{coh}}-\text{coh}_{ui}}{\tau_{\text{coh}}}\right)\in(0,1), 	
	


where  \sigma(\cdot)  is the sigmoid function and  \tau_{\text{coh}}  is a temperature parameter. When  \text{coh}_{ui}=\tau_{\text{coh}} ,  \alpha^{\text{RCD}}_{ui}=\sigma(0)=0.5 , i.e., the model remains neutral about that interaction. Smaller  \tau_{\text{coh}}  makes the sigmoid steeper, increasing RCD’s sensitivity to coherence differences. Because  \text{coh}_{ui}  is computed from the existing embedding geometry rather than from prediction outcomes, RCD can flag suspicious interactions before they trigger any loss feedback—this is what we mean by “active.”








3.2. Multi-Signal Fusion and Dimension Adaptation



CE loss provides a complementary passive signal: hard-to-fit interactions are more likely noisy, giving  \alpha^{\text{loss}}_{ui}=\sigma(\tilde{\ell}_{ui}/\tau_{\text{loss}})\in(0,1)  on the EMA-smoothed CE loss  \tilde{\ell}_{ui}  with temperature  \tau_{\text{loss}} . RCD detects geometric deviation in embedding space, while CE loss detects prediction-level fitting difficulty—the two are complementary. For active users with rich histories  \bar{\mathbf{r}}_{u}  is reliable and RCD is trustworthy; for cold-start users  \bar{\mathbf{r}}_{u}  is unstable and the loss signal should weigh more. We thus fuse the two with an activity-aware weight:




(7)	
	
 \displaystyle\alpha_{ui} 	
 \displaystyle=w_{u}\alpha^{\text{RCD}}_{ui}+(1-w_{u})\alpha^{\text{loss}}_{ui}, 	
	


(8)	
	
 \displaystyle w_{u} 	
 \displaystyle=\min\!\left(\frac{|\mathcal{N}_{u}|}{\delta_{\text{act}}},\,1\right), 	
	


where  \delta_{\text{act}}  is the activity threshold hyperparameter.




The fused noise estimate  \alpha_{ui}  is then converted to an effective dimension count  d_{ui}=\lfloor(1-\alpha_{ui})d\rfloor  and a binary mask  m_{ui}(k)=\mathds{1}[k\leq d_{ui}] ,  k=1,\ldots,d . The prediction score is




(9)	
	
 \hat{y}_{ui}=(\mathbf{e}_{u}\odot\mathbf{e}_{i}\odot\mathbf{m}_{ui})\cdot\mathbf{1}=\sum_{k=1}^{d_{ui}}e_{u}(k)\,e_{i}(k). 	
	


Noisy interactions ( \alpha_{ui}  large  \Rightarrow d_{ui}  small) participate with fewer dimensions, limiting their contamination of the embedding space, while clean ones use the full capacity. The mechanism is fine-grained and interpretable:  d_{ui}  directly reveals the model’s per-interaction noise assessment.






3.3. Contrastive Regularization



To further stabilize coherence estimation, NDL introduces a lightweight contrastive regularization module. Inspired by SimCSE (Gao et al., 2021) and InfoNCE-driven contrastive frameworks in vision (Chen et al., 2020; He et al., 2020a), we deliberately depart from graph-structural perturbation (e.g., SimGCL’s uniform-noise scheme (Yu et al., 2022)): for each mini-batch we take the LightGCN embeddings of the unique users  \mathcal{B}_{u}  and unique items  \mathcal{B}_{i}  and apply two independent dropouts to each side to obtain  L_{2} -normalized augmented views.




We optimize the symmetric InfoNCE (van den Oord et al., 2018) loss  \mathcal{L}_{\text{CL}}  with cosine similarity, temperature  \tau_{\text{cl}} , and in-batch unique users/items as negatives—keeping the regularizer at  O(|\mathcal{B}|^{2})  per batch and outside the noise-aware forward pass.




The CL module’s sole purpose is to give RCD a more uniform, more discriminative embedding space to operate on. The final training objective is:




(10)	
	
 \mathcal{L}=\mathcal{L}_{\text{CE}}+\lambda\cdot\mathcal{L}_{\text{CL}}, 	
	


where  \lambda  controls the CL strength. When  \lambda=0 , the framework degenerates to the core NDL variant without CL; when  \lambda>0 , we obtain the full NDL.








4. Experiments



4.1. Experimental Setup



Datasets and Protocol.



We use three public benchmarks: Yelp11
                1
                
                
                
              https://www.yelp.com/dataset (business), Amazon-book22
                2
                
                
                
              http://jmcauley.ucsd.edu/data/amazon/ (e-commerce), and MovieLens-1M33
                3
                
                
                
              https://grouplens.org/datasets/movielens/1m/ (movie). Following the noisy-training/clean-testing protocol of (Wang et al., 2021; Lai et al., 2025), interactions with rating  <3  are treated as noise and only included in training; validation/test sets contain only clean ( \geq 3 ) interactions. We report Recall@ K  and NDCG@ K  for  K\in\{5,10,20,50,100\} , taking test metrics at the best-validation epoch to avoid leakage.




The three benchmarks span two orders of magnitude in sparsity: Yelp contains 45,548 users, 57,396 items, and 1,672,520 interactions (sparsity 0.0640%); Amazon-book contains 80,464 users, 98,663 items, and 2,714,021 interactions (sparsity 0.0342%); and MovieLens-1M contains 6,040 users, 3,953 items, and 706,391 interactions (sparsity 2.9586%).




Table 1. NDL hyperparameter settings. CL-related parameters  \lambda=0.001 ,  \tau_{\text{cl}}=0.2 , dropout =0.1  are fixed across datasets.



Hyperparameter	
MovieLens	
Yelp	
Amazon-book	


 \tau_{\text{coh}} 	
0.1	
0.5	
0.5	


 \tau_{\text{loss}} 	
5.0	
10.0	
5.0	


 \delta_{\text{act}} 	
50	
30	
25	


 \gamma  (EMA)	
0.9	
0.9	
0.5	







Baselines.



We focus on explicit denoising methods sharing our noisy-training/clean-testing protocol; self-supervised methods such as SGL (Wu et al., 2021) and SimGCL (Yu et al., 2022) target overall recommendation under random splits without noise distinction and are not directly comparable. Baselines: LightGCN (He et al., 2020b) (backbone, no denoising), T-CE and R-CE (Wang et al., 2021), UDT (Chua et al., 2024), and DAR (Lai et al., 2025) (SIGIR 2025, SOTA).




Table 2. Main results on three datasets. Best results are in bold; second-best are underlined. The percentage shows relative improvement over DAR, with p-values from two-sided t-test for significance testing.



Dataset	
Method	
R@5	
R@10	
R@20	
N@5	
N@10	
N@20	




Yelp
	
LightGCN	
0.0229	
0.0391	
0.0655	
0.0232	
0.0286	
0.0368	


T-CE	
0.0244	
0.0422	
0.0698	
0.0247	
0.0306	
0.0392	


R-CE	
0.0227	
0.0387	
0.0657	
0.0230	
0.0283	
0.0368	


UDT	
0.0270	
0.0456	
0.0769	
0.0277	
0.0337	
0.0435	


DAR	
0.0292	
0.0498	
0.0827	
0.0297	
0.0365	
0.0467	


NDL (Ours)	
0.0328	
0.0548	
0.0889	
0.0335	
0.0405	
0.0512	


Improv.	
+12.33%	
+10.04%	
+7.50%	
+12.79%	
+10.96%	
+9.64%	


p-value	
1.97e-05	
1.52e-05	
7.04e-06	
5.39e-06	
6.44e-06	
5.70e-06	




Amazon-book
	
LightGCN	
0.0187	
0.0313	
0.0513	
0.0177	
0.0219	
0.
  - rev_ev_17df3451c6a9d321dcc35bfb · wrk_196485ba50564cf84108711e · parsed_89c2368771019ba8f77d18b7 [24000, 32000): 0280	


T-CE	
0.0217	
0.0358	
0.0582	
0.0209	
0.0255	
0.0323	


R-CE	
0.0189	
0.0315	
0.0518	
0.0179	
0.0221	
0.0282	


UDT	
0.0252	
0.0414	
0.0674	
0.0240	
0.0293	
0.0371	


DAR	
0.0273	
0.0449	
0.0721	
0.0260	
0.0317	
0.0399	


NDL (Ours)	
0.0322	
0.0507	
0.0794	
0.0300	
0.0360	
0.0447	


Improv.	
+17.95%	
+12.92%	
+10.12%	
+15.38%	
+13.56%	
+12.03%	


p-value	
1.62e-07	
1.52e-07	
9.79e-08	
1.03e-07	
1.58e-07	
9.32e-08	




MovieLens-1M
	
LightGCN	
0.1017	
0.1642	
0.2543	
0.3813	
0.3464	
0.3347	


T-CE	
0.0993	
0.1612	
0.2507	
0.3773	
0.3426	
0.3309	


R-CE	
0.1017	
0.1641	
0.2539	
0.3837	
0.3473	
0.3349	


UDT	
0.1047	
0.1690	
0.2622	
0.3858	
0.3511	
0.3410	


DAR	
0.1066	
0.1723	
0.2645	
0.3913	
0.3566	
0.3460	


NDL (Ours)	
0.1126	
0.1838	
0.2802	
0.4078	
0.3730	
0.3616	


Improv.	
+5.63%	
+6.67%	
+5.94%	
+4.22%	
+4.60%	
+4.51%	


p-value	
2.05e-07	
7.69e-09	
1.04e-08	
6.62e-08	
6.56e-09	
4.80e-09	







Implementation Details.



All methods use LightGCN with  d=32 , 2-layer propagation, learning rate  10^{-3} . NDL hyperparameters per dataset are in Table 1:  \delta_{\text{act}}  is set near each dataset’s median user-interaction count so that the RCD/loss crossover (Eq. 8) tracks the actual active/cold boundary;  \tau_{\text{coh}}  is more conservative on sparser datasets ( 0.5  vs.  0.1 ), where noisier centroids favor a softer sigmoid in Eq. (6).




All experiments are conducted on a single NVIDIA A10 GPU.








4.2. Main Results



Table 2 presents the main results. NDL outperforms all baselines across all datasets on Recall@ K  ( K=5,10,20 ) and NDCG@ K  ( K=5,10,20 ), with consistent improvements across both metrics, indicating that NDL’s gains stem from systematic improvement in overall ranking quality.




The strongest baseline DAR already opens a comfortable margin over LightGCN, UDT, and the others, so the additional gap that NDL opens over DAR cannot be attributed to extra capacity—all methods share the same LightGCN backbone and embedding dimensionality. The gain must come from the orthogonal active coherence signal.




A second pattern is that NDL’s relative advantage grows with data sparsity. In sparse settings the noisy fraction of each user’s history is larger, and methods that cannot tell signal from noise let small amounts of bad interactions drag the user embedding off course; RCD, detecting the deviation directly in embedding space, contains this drift even when clean signal is scarce. Since long-tail users with sparse history dominate real-world recommendation traffic, this is also where the gain matters most in practice.




Table 3. Ablation study on MovieLens-1M. Each row removes one component from the full NDL;  \Delta  reports the relative change in Recall@5 against the full model.



Variant	
Recall@5	
Recall@10	
Recall@20	
 \Delta  (vs. Full)	




Full NDL	
0.1126	
0.1838	
0.2802	
–	


 -  RCD	
0.1003	
0.1675	
0.2651	
 - 10.9%	


 -  CL	
0.1071	
0.1698	
0.2559	
 - 4.9%	


 -  Loss signal	
0.1084	
0.1744	
0.2651	
 - 3.7%	


 -  Activity fusion	
0.1103	
0.1785	
0.2722	
 - 2.0%	







4.3. Ablation Study



We conduct comprehensive ablation studies to verify the necessity of each component. Results are shown in Table 3. Key findings:





• 

RCD ( - 10.9%): The most critical component. Without RCD, the model can only rely on the loss signal for reliability estimation, with performance approaching the LightGCN baseline (0.1003 vs. 0.1017), demonstrating the crucial value of the active representation coherence signal.




• 

CL ( - 4.9%): Removing CL yields the core NDL variant. This result shows that on relatively dense datasets like MovieLens where DAR is already strong, RCD alone can improve top- K  recommendations, but CL is needed to improve representation geometry for stable gains across more ranking metrics.




• 

Loss signal ( - 3.7%): Removing the loss signal hurts performance, confirming the complementarity of the two signal sources. However, RCD contributes more ( - 10.9% vs.  - 3.7%): RCD carries the primary denoising signal, while Loss serves as a supplement for low-activity users and the representation-unstable phase.




• 

Activity fusion ( - 2.0%): Adaptive weighting provides consistent improvement through differentiated treatment of active and cold-start users.










4.4. Noise Detection Analysis



A unique advantage of NDL is that its noise estimates are interpretable and directly evaluable. In this section, we use the noise labels available in the evaluation protocol (interactions with ratings  <3  are noisy) to quantitatively assess the quality of the RCD signal.




4.4.1. Clean–Noisy Ranking Separation



Aggregate Recall hides whether NDL’s improvement comes from genuinely promoting relevant items or from uniformly lifting all positives. To separate the two, we split test positives by rating into clean (rating  \geq 3 ) and noisy (rating  <3 ), and look at how they are separated inside the Top- K  list.




Figure 3(a) compares clean–noisy separation between NDL and DAR across K. Across the entire  K\in[5,50]  range, NDL (blue) consistently exceeds DAR (red), leading by +0.0066 / +0.0118 / +0.0137 / +0.0040 at  K=5,10,20,50  respectively. Since Recall@ K  over all positives is strictly a weighted average of its clean and noisy components, the comprehensive dominance of sep@ K  directly demonstrates that NDL’s Recall@ K  improvement over DAR does not come from “uniformly lifting all positive samples” but from preferentially promoting relevant (high-rated) items. This advantage is most pronounced in the  K=10 – 20  range that recommendations practically care about, with NDL achieving approximately 13–16% relative improvement in separation over DAR.




Figure 3(b) shows the evolution of this advantage throughout training. DAR’s clean–noisy separation peaks in early training (around epoch 80) and then plateaus or slightly regresses, indicating model saturation on the training objective. In contrast, NDL continues to widen the separation after DAR stops improving, surpassing DAR around epoch 50–60 and maintaining growth until training completion. This demonstrates that NDL’s denoising mechanism continuously guides the optimizer toward solutions that “more firmly rank clean items first,” rather than merely converging to a slightly sharper version of DAR. Notably, after the crossover epoch, NDL is never overtaken—every subsequent checkpoint’s sep@ 5  is strictly greater than DAR’s—indicating a stable training effect rather than an accidental fluctuation at a particular epoch.






4.4.2. Clean–Noisy Embedding Separability



Figure 4 shows the “clean vs. noisy” embedding cosine distribution comparison across different denoising methods on the MovieLens validation set. The  x -axis is the user–item embedding cosine similarity  \cos(\mathbf{e}_{u},\mathbf{e}_{i})  for each interaction; the  y -axis is kernel density estimation. Blue represents clean interactions (rating  \geq 3 ,  N=146{,}338 ), and red represents noisy interactions (rating  <3 ,  N=33{,}250 ). Overlap is defined:  \text{Overlap}=\int\min(p_{\text{clean}}(x),p_{\text{noise}}(x))\,dx\in[0,1] ; lower values indicate easier separation between the two classes in embedding space.






Line plot comparing the clean--noisy Recall@K separation score, defined as Recall@K on clean test positives minus Recall@K on noisy test positives, for NDL and DAR over K from 5 to 50 on the MovieLens validation set. NDL (blue line) lies consistently above DAR (red line) across the full K range, with the largest gap of roughly 0.0118 to 0.0137 occurring at K equal to 10 and 20, indicating that NDL ranks clean (high-rated) positives above noisy (low-rated) positives more strongly than DAR.

(a) Clean–noisy Recall@ K  separation at the best validation checkpoint across  K\in[5,50] . NDL stays above DAR over the full range.Line plot comparing the clean–noisy Recall@K separation score, defined as Recall@K on clean test positives minus Recall@K on
  - rev_ev_07c810421ccaf462485a529d · wrk_196485ba50564cf84108711e · parsed_89c2368771019ba8f77d18b7 [32000, 40000):  noisy test positives, for NDL and DAR over K from 5 to 50 on the MovieLens validation set. NDL (blue line) lies consistently above DAR (red line) across the full K range, with the largest gap of roughly 0.0118 to 0.0137 occurring at K equal to 10 and 20, indicating that NDL ranks clean (high-rated) positives above noisy (low-rated) positives more strongly than DAR.



Two line plots tracking the clean--noisy Recall@K separation of NDL and DAR across training epochs on the MovieLens validation set. DAR's separation peaks early (around epoch 80) and then plateaus or slightly regresses. NDL's separation continues to grow, crossing above DAR around epoch 50 to 60 and remaining strictly above DAR for every subsequent epoch until training ends, indicating a stable widening of the clean--noisy gap rather than an isolated lucky checkpoint.

(b) Training evolution of  \text{sep}@5 . NDL keeps widening the gap after DAR plateaus, indicating a stable training effect rather than an isolated checkpoint.Two line plots tracking the clean–noisy Recall@K separation of NDL and DAR across training epochs on the MovieLens validation set. DAR's separation peaks early (around epoch 80) and then plateaus or slightly regresses. NDL's separation continues to grow, crossing above DAR around epoch 50 to 60 and remaining strictly above DAR for every subsequent epoch until training ends, indicating a stable widening of the clean–noisy gap rather than an isolated lucky checkpoint.



Figure 3. Clean–noisy separation analysis on MovieLens validation.  \text{sep}@K=\text{Recall}@K(\text{clean})-\text{Recall}@K(\text{noisy}) , where clean and noisy are test positives with rating  \geq 3  and  <3 , respectively. Higher values mean the model more strongly ranks clean positives above noisy ones in the Top- K  list.


The ordering R-CE (0.9777)  >  T-CE (0.9690)  >  DAR (0.8661)  >  NDL (0.8316) is fully consistent with the methodological progression: from “only modifying training gradients” (T-CE/R-CE)  \to  “loss-based dimension adaptation” (DAR)  \to  “representation-coherence-based dimension adaptation” (NDL). NDL achieving the lowest overlap demonstrates that RCD’s geometric noise signal directly translates into a more discriminative embedding space, and this embedding-level separability improvement is the fundamental reason for NDL’s consistent superiority over DAR and DenoisingRec baselines on downstream Recall@ K  metrics.



 Refer to caption 
Figure 4. Clean vs. noisy embedding cosine distribution comparison. Overlap is the minimum envelope integral of the two KDE curves—lower indicates better separation.Four kernel density plots comparing the user–item embedding cosine similarity distributions of clean interactions (rating at least 3, 146{,}338 samples, blue) and noisy interactions (rating below 3, 33{,}250 samples, red) under four denoising methods on the MovieLens validation set. R-CE has the highest distribution overlap of 0.9777 with both curves nearly coinciding around cosine 0.05. T-CE has overlap 0.9690 with similarly compressed curves. DAR has overlap 0.8661 with both peaks clustered in the high similarity region around 0.5 to 0.8. NDL has the lowest overlap of 0.8316 with the noisy peak at cosine about 0.05 and the clean peak at cosine about 0.25, showing a clear bimodal shift. The progression confirms that NDL produces the most discriminative embedding geometry between clean and noisy interactions.






4.5. Cold-Start Analysis



The “active/cold-start” split in this subsection is for visualization only and is independent of the fusion threshold  \delta_{\text{act}}  in §3.2.




As shown in Figure 5, NDL consistently outperforms DAR across all user activity levels, but the magnitude of improvement is not uniform: gains are largest for the sparsest users and gradually shrink as user activity increases. This pattern indicates that the proposed denoising mechanism is most beneficial for cold users—where each interaction carries disproportionate weight and a single noisy edge can mislead preference modeling—while gains naturally saturate for active users who already have sufficient clean signal to average out noise.




Figure 5. Binned Recall@5 improvement by user activity level on MovieLens-1M test set. Users are equally divided into 5 bins by training interaction count. Left: Absolute Recall@5 per bin. Right: Relative improvement (NDL  -  DAR) / DAR, generally decreasing from +15.90% for the sparsest bin to +7.60% for the most active bin.Two-panel bar chart on the MovieLens-1M test set, where users are equally divided into five bins by training interaction count, with about 1{,}000 users per bin. The left panel shows the absolute Recall@5 of NDL (blue) and DAR (orange) for each activity bin, with NDL above DAR in every bin. The right panel shows the relative improvement of NDL over DAR per bin, generally decreasing from +15.90 percent in the sparsest bin to +7.60 percent in the most active bin, indicating the largest gains come from cold users with sparse interactions.




4.6. Hyperparameter Sensitivity Analysis



We analyze NDL’s sensitivity to three key hyperparameters on MovieLens, each corresponding to a core design: coherence temperature  \tau_{\text{coh}}  (noise estimation), activity threshold  \delta_{\text{act}}  (activity-aware fusion), and CL weight  \lambda  (representation geometry). For  \tau_{\text{coh}}\in\{0.1,0.3,0.5,0.7,1.0\} , performance remains stable when  \tau_{\text{coh}}\leq 0.5  but degrades sharply beyond 0.5 (NDCG drops  \sim 4.4% at  \tau_{\text{coh}}=1.0 ) as  \alpha^{\text{RCD}}_{ui}  approaches a constant; we recommend  \tau_{\text{coh}}=0.1  with a robust range  [0.1,0.3] . For  \delta_{\text{act}}\in\{20,50,70,100,150\} ,  \delta_{\text{act}}=50  achieves peak performance at  K\geq 10 , while smaller values let cold users with unreliable  \bar{\mathbf{r}}_{u}  inject errors and larger values force moderately active users onto loss signals, diluting RCD’s benefits; this optimum aligns with MovieLens’s median activity level. For  \lambda\in\{0,0.0001,0.001,0.01\} , Recall@5 reaches its peak at  \lambda=0.001  (0.1126), while  \lambda=0.01  triggers premature convergence (0.1045) and  \lambda=0.0001  is suboptimal (0.1098);  \lambda=0.001  consistently performs best across all three datasets and is set as the default.








5. System Launch Design and Deployment Path



NDL targets noise patterns common in Netease News feed ( \sim 20M users,  \sim 8M items), mainly accidental clicks and quick-exit interactions.




Integration.



Our online retrieval system employs multiple candidate generators, among which a LightGCN-based graph collaborative filtering model serves as one of the primary channels—the same backbone NDL extends. At serving time the model outputs only the trained user/item embeddings, identical in shape and storage to the current LightGCN deployment, so NDL adds no online latency, parameters, or memory and requires no change to ranking or serving.






Training cost.



Per-user centroids  \bar{\mathbf{r}}_{u}  are refreshed once per epoch from messages LightGCN already aggregates. Per-interaction coherence is the same as the dot-product prediction. Extra training-time state is bounded: a centroid table and a per-interaction EMA-loss buffer, both of which stay offline and are not shipped to serving. In our offline benchmarks, end-to-end training wall-time grew by approximately 4.2% over the LightGCN baseline—negligible at production scale.






Deployment Status and Path.



NDL has passed offline evaluation on production-scale data and internal code review. The deployment path follows our team’s standard launch protocol: (1) shadow mode traffic replay for consistency verification, (2)  5% A/B traffic, and (3) full ramp with online metrics (CTR and dwell, stratified on long-tail/cold users) monitoring. The model has not yet been deployed online; the launch is scheduled for an upcoming release cycle of the fee
  - rev_ev_8c5398bc25b9e61d2944b363 · wrk_081c8fffc7f2262b0ad62ba0 · parsed_3c6d6b6e65cb9f0ce13bd6ae [0, 8000): 

POI Recommendation with LLM-Augmented Multi-Graph Learning and Contrastive Alignment



*



Burak Tamer

Email: wolfram.hoepken@rwu.de

  
Wolfram Höpken

Email: zehui.wang@rwu.de

  
Zehui Wang and Thomas Bayer

Email: thomas.bayer@rwu.de


Affiliation: Burak Tamer, Wolfram Höpken, Zehui Wang and Thomas Bayer

Affiliation: Institute for Digital Transformation - University of Applied Sciences Ravensburg-Weingarten, Germany,

, , , 

Email: burak.tamer@rwu.de



Abstract

    
Point-of-interest (POI) recommendation models based on graph neural networks achieve strong performance by propagating collaborative signals over user-item interactions, yet they struggle with the cold-start problem, where items with few or no interactions are not represented. In this paper, we propose LLM-augmented Multi-Graph Contrastive Learning (LLM-MGCL), a multi-graph neural network that uses semantic and spatial information about items to extend the LightGCN backbone with two auxiliary item-item graphs: a semantic graph constructed from sentence embeddings of LLM-generated photo summaries and keywords, and a geographic graph derived from Haversine distances between business locations. Item embeddings are propagated over all three graphs in parallel, fused additively, and aligned across views through a bidirectional InfoNCE contrastive objective that connects behavioral, semantic, and spatial representations of the same items. Experiments on the Yelp Multimodal Recommendation Dataset show that LLM-MGCL outperforms classical collaborative filtering, matrix factorization, and non-contrastive graph neural network baselines. It improves Recall@20 by 48.5% and NDCG@20 by 59.0% over LightGCN, while trailing the strongest contrastive baseline, Self-supervised Graph Learning (SGL), slightly in aggregate. A popularity-stratified evaluation shows that LLM-MGCL achieves the highest recall on cold and warm items, whereas SGL remains better on popular items. An ablation study reveals that the cross-view contrastive alignment (CA) is the primary driver of the aggregate gains. Our results suggest that externally grounded, LLM-derived item knowledge can partially compensate for missing collaborative signal and mitigate the item cold-start problem in POI recommendation.

  


keywords
Graph neural network  \cdot  Recommender System  \cdot  POI
Recommendation  \cdot  Multi-graph Learning  \cdot  Item-item Graph  \cdot 
Large Language Model


keywords
Graph Neural Network  \cdot  Recommender System  \cdot  POI Recommendation  \cdot  Multi-Graph Learning  \cdot  Item-Item Graph  \cdot  Large Language Model



1 Introduction



Point-of-interest (POI) recommendation has become a central component of location-based services, helping users navigate and discover businesses that match their preference and location [16]. Graph neural networks (GNNs), and Light Graph Convolution Network (LightGCN) [2] in particular, have emerged as a strong backbone for this task by propagating collaborative signals across user and item interactions, becoming a powerful paradigm enabling state-of-the-art performance [13, 2, 9]. However, purely collaborative approaches rely exclusively on observed interaction patterns and therefore struggle with the cold-start problem [7]: businesses with few or no interactions by users receive little to no useful signal during training and are therefore not recommended. At the same time, semantic and spatial information about businesses, such as what they look like, what services they offer, and where they are located, is available but rarely exploited by these models. Since this information does not depend on the user or the interaction, but rather on the businesses, it could directly compensate for the missing collaborative signal that limits recommendation in the cold-start problem.




In this work, we propose to leverage LLM-generated textual descriptions of businesses from multimodal data (images and metadata), as well as geographic proximity to enhance POI recommendation. The central research question is whether incorporating LLM-generated textual information such as summaries, keywords and spatial relationships between businesses into a multi-graph neural network with contrastive alignment can improve recommendation performance compared to state-of-the-art approaches that rely solely on user-item interactions. The main contributions of this work are as follows:


• 

Construction of a semantic item-item graph based on textual embeddings derived from LLM-generated descriptions and keywords, capturing semantic similarity between businesses in the Yelp Multimodal Recommendation Dataset [10].




• 

Construction of a geographic item-item graph based on the Haversine distance between business locations, capturing spatial proximity that is particularly relevant for POI recommendation.




• 

Design of a multi-graph model (LLM-MGCL) that integrates user-item interactions with both item-item graphs, and its evaluation against collaborative filtering (CF), matrix factorization (MF) and interaction-only graph baselines.





The remainder of this paper is structured as follows. Section 2 reviews related work in recommendation systems, graph neural networks and the use of textual information for recommendation. In Sect. 3 we describe the dataset used, the proposed methodology and model architecture, including graph construction and the GNN training procedure. Lastly, Sect. 4 presents the experimental results compared to other state-of-the-art models and Sect. 5 concludes the paper and discusses potential future work.






2 Related Work



Recommender systems have evolved from modeling user-item interactions to increasingly incorporating richer sources of information, such as auxiliary graph structure, self-supervised training signals, and external content beyond the interaction history itself [13]. Each development addresses a specific limitation of purely interaction-based collaborative filtering, and together they motivate the design choices underlying LLM-MGCL.




GNN-based Recommendation:  Graph neural networks (GNNs) have become a dominant paradigm for collaborative filtering by modeling user-item interactions in a bipartite graph structure [13]. NGCF [9] introduced standard graph convolution while LightGCN [2] showed that a simplified propagation scheme of only neighborhood aggregation achieves better performance. Related work such as GC-MC [1] and PinSage [14] similarly demonstrated the effectiveness of graph-based propagation for recommendation systems. These graph-based methods achieve strong performance, but inherit the same dependence on interaction data discussed in Sect. 1.




Contrastive Learning:  To improve the robustness of learned representations, self-supervised contrastive learning has recently been introduced into graph-based recommendation [13]. SGL [11] provides an additional training signal beyond the ranking objective by generating two augmented views of the interaction graph through random edge or node dropout and trains the model to align representations of the same node across different views. Recent work such as SimGCL [15] and NCL [4] refined this idea by replacing structural augmentation with simpler embedding level perturbations. A common characteristic of these methods is that the contrasted views are perturbations of the same interaction graph, meaning the additional signal is derived entirely from the same source of information the model already used [11].




Content and Geographic Signals: 
A separate line of work incorporates external information, such as text, images, or knowledge graphs, to complement collaborative signals. KGAT [8], for example, integrates a knowledge graph of item attributes into the propagation process, while multimodal recommenders combine visual and textual item features into the propagation process [17]. With the emergence of large language models (LLMs), recent work has begun incorporating LLM-generated content 
  - rev_ev_3a23b75e345ac7877d92c93c · wrk_081c8fffc7f2262b0ad62ba0 · parsed_3c6d6b6e65cb9f0ce13bd6ae [8000, 16000): as a richer source of item semantics, reflecting a trend towards using LLMs for recommender systems [12]. Geographic proximity has similarly been used as an auxiliary signal in POI recommendation, reflecting the intuition that users are more likely to interact with nearby businesses [16].




This work builds on the LightGCN backbone and extends it with LLM-generated semantic content and geographic proximity, aligned through a contrastive learning objective. Unlike SGL and its successors, LLM-MGCL contrasts collaborative views against semantic and geographic representations, rather than randomly perturbed views.






3 Methodology



The presented approach combines collaborative filtering signals with LLM-derived semantic and geographic information through a multi-graph architecture. LLM-MGCL extends the LightGCN backbone with two parallel propagation paths over item-item graphs constructed from LLM-generated semantic similarity and geographic proximity and aligns the resulting item representations through contrastive learning objectives.
As illustrated in Fig. 1, LLM-MGCL uses three graphs as input, a user-item graph  G_{UI}  encoding collaborative behavior between users and businesses, an item-item similarity graph  G_{SEM}  derived from LLM-generated photo summaries and an item-item geographic graph  G_{GEO}  derived from Haversine distances between business locations. All three graphs share the same item node set, allowing semantic, behavioral and geographic signals to influence the same underlying item representation.






 Refer to caption \Description




Overview diagram of the LLM-MGCL methodology showing the construction of the three input graphs, the parallel propagation paths and the fusion and contrastive alignment of the resulting item representations.



Figure 1: Overview of the LLM-MGCL methodology. Source: Authors’ own.


The following sections describe the dataset (Sect. 3.1), the construction of each graph (Sect. 3.2), the model architecture (Sect. 3.3) and the training procedure (Sect. 3.4).




3.1 Dataset and Split



Experiments are conducted on the Yelp Multimodal Recommendation Dataset, which is derived from the online business review platform Yelp and widely adopted in research on collaborative filtering and POI recommendation [13]. Each interaction consists of a user ID, a business ID and a star rating; in addition, the dataset provides multimodal information about businesses such as images and metadata.




We use the processed and extended version provided by Wang et al. [10] on Hugging Face11
              1
              
              
            \urlhttps://huggingface.co/datasets/wzehui/Yelp-Multimodal-Recommendation, in which the LLM ChatGPT transform this multimodal information into natural language summaries and keywords, providing a high-level semantic representation of each business [10].




Train-Test-Validation Split:  We apply a per-user random split, retaining only users with at least three interactions so that every user can contribute to all partitions. Per user, interactions are shuffled with a fixed random seed and divided into training ( 80\% ), validation ( 10\% ) and test ( 10\% ) sets.






3.2 Graph construction



LLM-MGCL operates on three complementary graphs that capture different types of relationships between users and businesses. The user-item graph  G_{UI}  encodes observed collaborative behavior, while the two item-item graphs  G_{SEM}  and  G_{GEO}  provide auxiliary structural information, with  G_{SEM}  derived from LLM-generated semantic content and  G_{GEO}  from geographic locations.




3.2.1 User-Item Graph



The user-item graph  G_{UI}=(\mathcal{U}\cup\mathcal{I},\mathcal{E}_{UI})  is a bipartite graph where  \mathcal{U}  denotes the set of users,  \mathcal{I}  the set of businesses and  \mathcal{E}_{UI}  the set of observed user-business interactions. Each interaction corresponds to a review submitted by a user  u\in\mathcal{U}  for a business  i\in\mathcal{I} , accompanied by a star rating  r_{ui}\in\{1,2,3,4,5\} . To incorporate star rating information into the graph structure, each edge  (u,i)\in\mathcal{E}_{UI}  is assigned a weight  w_{ui}  derived from the user’s star rating.




	
 w_{ui}=\max\left(\frac{r_{ui}-1}{4},\ 0.1\right) 	
	
(1)	


This transformation (Eq. 1) maps 5-star ratings to a maximum weight of 1.0 and 1-star ratings to a minimum weight of 0.1, which maps  r_{ui}\in\{1,2,3,4,5\}  to  w_{ui}\in\{0{.}1,0{.}25,0{.}5,0{.}75,1{.}0\} . The lower clamp of 0.1 ensures that low-rated interactions still contribute to message passing, preventing complete elimination of low-rated reviews while emphasizing strong positive ratings. The resulting graph is converted into a symmetric adjacency matrix  \mathbf{A}_{UI}\in\mathbb{R}^{(|\mathcal{U}|+|\mathcal{I}|)\times(|\mathcal{U}|+|\mathcal{I}|)}  which contains the weighted interactions. The matrix is then normalized using the standard LightGCN formulation [2, Eq. 8]. This symmetric normalization stabilizes message passing by counteracting the effect of high-degree nodes during propagation [2, p. 4-5]. After preprocessing,  G_{UI}  contains  |\mathcal{U}|=22{,}207  users,  |\mathcal{I}|=16{,}702  businesses and  1{,}247{,}788  bidirectional weighted edges, corresponding to  623{,}894  unique user-business interactions in the training split.






3.2.2 SEM-Item-Item Graph



The SEM-item-item graph  G_{SEM}=(\mathcal{I},\mathcal{E}_{SEM})  encodes semantic similarity between businesses based on LLM-generated textual content. For each business, the LLM-generated photo summary and keywords [10] are concatenated into a single textual representation  t_{i}  and encoded with the pretrained Sentence-Transformer model all-MiniLM-L6-v2 into an L2-normalized embedding  \mathbf{s}_{i}\in\mathbb{R}^{384} , so that the cosine similarity  \text{sim}(i,j)  between two businesses reduces to the inner product  \mathbf{s}_{i}\cdot\mathbf{s}_{j} :




	
 \text{sim}(i,j)=\frac{\mathbf{s}_{i}\cdot\mathbf{s}_{j}}{\|\mathbf{s}_{i}\|\cdot\|\mathbf{s}_{j}\|} 	
	
(2)	


To construct a sparse and informative graph, top-k filtering is applied: for each business only the  k=10  most similar businesses are retained as neighbors. This bounds the graph density at  \mathcal{O}(k\cdot|\mathcal{I}|)  edges and prevents items with broadly applicable descriptions from dominating the neighborhood structure. The fixed neighborhood size also guarantees that every item, including those with few or no observed user-item interactions, receives a consistent semantic signal during propagation, directly addressing the item cold-start problem inherent to collaborative filtering [7]. Edges are added bidirectionally with the similarity score as edge weight, and the resulting adjacency matrix is normalized just like for  G_{UI} . The final graph contains  265{,}780  bidirectional weighted edges with a mean raw similarity of  0{.}87 , indicating that retained neighbors are semantically close to their target items.






3.2.3 GEO-Item-Item Graph



The geographic-item-item graph  G_{GEO}=(\mathcal{I},\mathcal{E}_{GEO})  encodes spatial proximity between businesses based on their physical locations. While  G_{SEM}  captures semantic similarity,  G_{GEO}  captures locational relationships, which are relevant for POI recommendations, where users typically interact with businesses in geographic proximity.




Coordinate Extraction:  Each business  i\in\mathcal{I}  is associated with a geographic location represented by latitude  \phi_{i}  and longitude  \lambda_{i} , both extracted from the Yelp business metadata.




Distance Computation:  The geographic distance between two businesses  i  and  j  is computed using the Haversine great-circle formula:




	
 d(i,j)=2R\cdot\arcsin\left(\sqrt{\sin^{2}\left(\frac{\Delta\phi}{2}\right)+\cos(\phi_{i})\cos(\phi_{j})\sin^{2}\left(\frac{\Delta\lambda}{2}\right)}\right) 	
	
(3)	


The result  d(i,j)  represents the great-circle
  - rev_ev_c949cc3148ef6acf48868410 · wrk_081c8fffc7f2262b0ad62ba0 · parsed_3c6d6b6e65cb9f0ce13bd6ae [16000, 24000):  distance in kilometers between the two compared businesses.




Edge filtering:  Analogous to  G_{SEM} , only pairs within a distance threshold of  d_{max}=50  km are considered, and for each business the  k_{geo}=10  nearest neighbors are retained, ensuring a balanced neighborhood structure regardless of regional business density.




Edge Weighting:  Unlike the SEM-item-item graph, where higher cosine similarity directly corresponds to stronger edges, the geographic edge weights are defined by the calculated distances of the Haversine formula. Closer businesses should have stronger connections; therefore, the edge weights are defined as:




	
 w_{ij}^{GEO}=\frac{1}{1+d(i,j)} 	
	
(4)	


This formulation ensures that weights decrease smoothly as distance grows and stay bounded between  0  and  1 , matching the scale of the cosine-based weights in  G_{SEM}  to keep the signal stable during message passing.




Graph Assembly:  To form an undirected graph, edges are added bidirectionally. Like every graph, the matrix is symmetrically normalized following the LightGCN scheme. The final GEO-item-item graph contains  334{,}040  bidirectional weighted edges. Before normalization, the raw edge weights have a mean of  0{.}74 , reflecting the high spatial density of businesses in the same area, which is particularly well suited for POI recommendations, since users typically choose between alternatives in close proximity.








3.3 LLM-MGCL Architecture



LLM-MGCL builds on LightGCN, which learns user and item representations through simple neighborhood aggregation without learned weight matrices or nonlinear activations [2]. Instead of propagating only over the user-item graph, LLM-MGCL runs three propagation paths in parallel and combines the output into a unified item representation.




Embedding Layer: 
Before any graph propagation takes place, each user and item is assigned a trainable embedding vector of the dimension  64 . These vectors are the representation of the users and items in a continuous space where similar entities end up close to each other in training. Each user and item embedding matrix is randomly initialized from a zero-mean normal distribution with a standard deviation of  \sigma=0.01  and is updated end-to-end during the training. The item embedding matrix is hereby shared across all propagation paths. This means that when the model updates item representations based on semantic similarity, those changes also affect the same embeddings used in the other paths.




Multi-Graph Propagation: 
The heart of LLM-MGCL is a propagation mechanism that spreads information through each graph. The mechanism is straightforward: if two items are connected in a graph — because users interact with both, because they are semantically similar or because they are geographically close, they should influence each other’s representation. While LightGCN applies this mechanism exclusively to collaborative filtering propagation, LLM-MGCL spreads information through multiple graphs simultaneously. Expanding this mechanism by stacking multiple propagation layers, the model can aggregate information not just from direct neighbors but also from second- and third-order connections. All three paths use the same propagation formula, following the LightGCN neighborhood aggregation scheme [2]. At each layer, a node’s new representation is a weighted sum of its neighbors’ current representations, where the weights are given by the pre-computed normalized adjacency matrix. After all layers are computed, the representations from each layer, including the initial embedding, are averaged to produce the final output. This layer-wise mean pooling ensures that not only local (one-hop) but also global (multi-hop) neighborhood information contribute to the final representation [2, p. 4]. The collaborative path propagates the users and item embeddings over  G_{UI}  for the recommended three layers [2]. Since  G_{SEM}  and  G_{GEO}  contain no user nodes, the semantic and geographic paths propagate only the item embeddings, for two layers each. A shallower depth for these two paths is used because each item is connected only to its k-nearest neighbors. A deeper propagation would mix in loosely related items and dilute rather than sharpen the signal. This results in three separate item representations: a collaborative view  \mathbf{e}_{i}^{CF} , a semantic view  \mathbf{e}_{i}^{SEM}  and a geographic view  \mathbf{e}_{i}^{GEO} .







Fusion and Prediction: 
To combine the three views into a single representation for ranking, LLM-MGCL uses additive fusion, which lets all views contribute equally and keeps the model free of additional learned parameters:




	
 \mathbf{e}_{i}^{\text{final}}=\mathbf{e}_{i}^{CF}+\mathbf{e}_{i}^{SEM}+\mathbf{e}_{i}^{GEO} 	
	
(5)	


The interaction score between a user  u  and an item  i  is the dot product  \hat{y}_{ui}=\mathbf{e}_{u}^{CF}\cdot\mathbf{e}_{i}^{\text{final}} ; during inference, all candidate items are scored and ranked to produce the top-k recommendation list. A higher score means the model rates the item as more relevant.




Contrastive Learning Objective: 
Without an additional training signal, the three propagation paths are only combined in the fusion step and are not forced to produce consistent representations of the same business. LLM-MGCL addresses this with a contrastive learning objective that explicitly pulls together representations of the same item across different views while pushing apart representations of different items.




In contrast to SGL [11], which contrasts two randomly perturbed views of
the same interaction graph, LLM-MGCL contrasts fundamentally different sources of
information: behavioral co-occurrence on one side (user-item) and externally grounded semantic (SEM-item-item) or geographic knowledge (geo-item-item) on the other. This makes the alignment not merely a noise-robustness signal, but more meaningful as an explicit link between what users do and what the content or location says about an item.




For each training batch, the contrastive loss is computed over the set of positive items  \mathcal{B}^{+}  sampled for the ranking objective described in Sect. 3.4. For each auxiliary view  X\in\{SEM,GEO\} , the loss pulls the collaborative embedding  \mathbf{e}_{i}^{CF}  and the auxiliary embedding  \mathbf{e}_{i}^{X}  of the same item  i  closer together, while treating all other items in the batch as negatives. Following the bidirectional InfoNCE formulation used in SGL [11, p. 729], we define:




	
 \begin{split}\mathcal{L}_{CL}^{X}=-\frac{1}{2|\mathcal{B}^{+}|}\sum_{i\in\mathcal{B}^{+}}\Bigg[\log\frac{\exp\big(\mathrm{sim}(\mathbf{e}_{i}^{CF},\mathbf{e}_{i}^{X})/\tau\big)}{\sum_{j\in\mathcal{B}^{+}}\exp\big(\mathrm{sim}(\mathbf{e}_{i}^{CF},\mathbf{e}_{j}^{X})/\tau\big)}\\
+\log\frac{\exp\big(\mathrm{sim}(\mathbf{e}_{i}^{X},\mathbf{e}_{i}^{CF})/\tau\big)}{\sum_{j\in\mathcal{B}^{+}}\exp\big(\mathrm{sim}(\mathbf{e}_{i}^{X},\mathbf{e}_{j}^{CF})/\tau\big)}\Bigg]\end{split} 	
	
(6)	


where  \text{sim}(\cdot,\cdot)  denotes cosine similarity between  L_{2} -normalized embeddings and  \tau=0.2  controls how sharply the loss distinguishes between similar and dissimilar pairs. The loss is computed symmetrically in both directions so that neither view dominates. The total contrastive loss averages both views with equal weight.






3.4 LLM-MGCL Training



During training three signals need to be balanced: the model must rank observed interactions above unobserved ones, item embeddings must stay aligned across views, and its parameters must not grow too large. LLM-MGCL combines these three goals into a single loss:




	
 \mathcal{L}=\mathcal{L}_{BPR}+\lambda\mathcal{L}_{CL}+\gamma\mathcal{L}_{L2} 	
	
(7)	


The ranking term  \mathcal{L}_{BPR}  follows the Bayesian Personalized Ranking formulation [6], as also adopted in LightGCN [2, Eq. 15], and encourages the predicted score of an observed user-ite
  - rev_ev_9bced875d1af66f358f06858 · wrk_081c8fffc7f2262b0ad62ba0 · parsed_3c6d6b6e65cb9f0ce13bd6ae [24000, 32000): m pair to exceed that of a sampled unobserved pair. The regularization term  \mathcal{L}_{L2}  penalizes the squared norm of the initial user and item embeddings involved in each batch. The contrastive term  \mathcal{L}_{CL}  is the dual-view alignment loss (Eq. 6) introduced in Sect. 3.3. The two auxiliary terms are scaled by  \lambda=0.05  and  \gamma=10^{-3}  respectively. A small  \lambda  keeps the contrastive term acting as a regularizer rather than dominating the ranking objective it is meant to support.








4 Empirical Results



In this section, we evaluate LLM-MGCL against a range of established recommendation
approaches and isolate the contribution of the components through
an ablation study.




Model Comparison: 
Table 1 reports Recall@10, NDCG@10, Recall@20, and NDCG@20 for LLM-MGCL against eight baseline methods, including classical collaborative filtering (ItemKNN, UserKNN), matrix factorization (MF-BPR [5], NeuMF [3]) and graph neural network (LightGCN [2], NGCF [9], GC-MC [1], SGL [11]) methods. All stochastic models are trained under the same seeds and constraints from Sect. 3.4.




Table 1: Performance comparison on the Yelp dataset.
Results are averaged over three runs (mean  \pm  std).
Deterministic methods (ItemKNN, UserKNN) are reported without standard deviation. Best results are shown in bold, second-best are underlined. Source: Authors’ own.



Type	
Model	
Recall@10	
NDCG@10	
Recall@20	
NDCG@20	


\svhline
GNN	
NGCF	
0.0391  \pm  0.0020	
0.0287  \pm  0.0012	
0.0667  \pm  0.0025	
0.0380  \pm  0.0013	


MF	
NeuMF	
0.0457  \pm  0.0008	
0.0339  \pm  0.0009	
0.0773  \pm  0.0007	
0.0446  \pm  0.0009	


GNN	
GC-MC	
0.0461  \pm  0.0019	
0.0335  \pm  0.0013	
0.0803  \pm  0.0030	
0.0451  \pm  0.0017	


GNN	
LightGCN	
0.0453  \pm  0.0015	
0.0327  \pm  0.0010	
0.0783  \pm  0.0023	
0.0439  \pm  0.0013	


MF	
MF-BPR	
0.0554  \pm  0.0017	
0.0412  \pm  0.0015	
0.0923  \pm  0.0029	
0.0537  \pm  0.0020	


CF	
ItemKNN	
0.0534	
0.0398	
0.0881	
0.0517	


CF	
UserKNN	
0.0657	
0.0494	
0.1062	
0.0632	


GNN	
SGL	
0.0749  \pm  0.0010	
0.0557  \pm  0.0009	
0.1212  \pm  0.0012	
0.0714  \pm  0.0010	


GNN	
LLM-MGCL	
0.0721  \pm  0.0007	
0.0548  \pm  0.0006	
0.1163  \pm  0.0005	
0.0698  \pm  0.0003	





LLM-MGCL outperforms all classical and matrix factorization methods, as well as the GNN baselines that do not incorporate any auxiliary item-item structure (LightGCN, NGCF, GC-MC) and rely only on collaborative filtering. Compared to LightGCN, the direct backbone LLM-MGCL builds on, Recall@20 improves from  0.0773  to  0.1175 , a relative gain of over  50\% , and NDCG@20 improves from  0.0438  to  0.0722 , a gain of roughly  65\% . This indicates that the combination of LLM-generated semantic and geographic item-item graphs with contrastive alignment adds substantial value beyond the collaborative filtering backbone. Against SGL, the strongest baseline overall, the picture is nuanced. SGL achieves higher Recall@10, NDCG@10, and Recall@20, while LLM-MGCL achieves a higher NDCG@20 ( 0.0722  vs.  0.0712 ). Across the remaining three metrics, the gap to SGL is small relative to the standard deviations. This suggests that the two models perform comparably overall, while LLM-MGCL additionally incorporates externally grounded semantic and geographic information, which, unlike SGL, also reaches items with few or no observed user-item interactions via semantic and geographic edges, mitigating the cold-start problem.




Ablation Study: 
To isolate the contribution of individual model components, we evaluate the four ablation variants alongside the full model. Each variant disables one or more components while keeping all other hyperparameters fixed. This allows a direct comparison of the performance attributed to the target component. The LightGCN baseline serves as the lower bound, using only collaborative filtering between users and items. It provides the reference point against which all other variant improvements are measured. The variant w/o CL sets the contrastive loss weight  \lambda  to zero, removing the alignment signal between the collaborative view (user-item) and the auxiliary views. This isolates the effect of view alignment. Without it, the three propagation paths contribute through additive fusion, but are no longer encouraged to produce consistent representations. The variant w/o  G_{SEM}  replaces the SEM-item-item graph with an empty graph, ignoring the semantic propagation of the item embeddings. A performance difference in this variant compared to the full model indicates that the SEM-item-item graph carries information which is crucial for recommendation performance. The variant w/o  G_{GEO}  removes the geographic propagation path. This brings collaborative (user-item) and semantic (item-item) signals in the foreground. Since POI recommendation is inherently location-sensitive, this variant tests how much explicit geographic modeling adds beyond what collaborative behavior implicitly encodes.




Table 2: Ablation study of LLM-MGCL components on the Yelp dataset.
Results are averaged over three random seeds (42, 123, 2024) and reported as mean  \pm  std.
 \Delta  denotes relative improvement over LightGCN baseline. Source: Authors’ own.



Model Variant	
R@20	
 \Delta R@20	
N@20	
 \Delta N@20	


\svhline
LightGCN	
0.0783  \pm  0.0023	
–	
0.0439  \pm  0.0013	
–	




LLM-MGCL w/o CL	
0.0960  \pm  0.0004	
+22.6%	
0.0555  \pm  0.0002	
+26.4%	


LLM-MGCL w/o  G_{GEO} 	
0.1126  \pm  0.0006	
+43.8%	
0.0669  \pm  0.0001	
+52.4%	


LLM-MGCL w/o  G_{SEM} 	
0.1193  \pm  0.0014	
+52.4%	
0.0715  \pm  0.0008	
+62.9%	


LLM-MGCL (full)	
0.1163  \pm  0.0005	
+48.5%	
0.0698  \pm  0.0003	
+59.0%	





The ablation study (Table 2) reveals that contrastive learning is the primary driver of aggregate performance. Removing CL from the full model causes the largest drop in Recall@20, from 0.1163 to 0.0960 (a relative decrease of 17.5%), while keeping both item-item graphs intact. Removing the geographic graph  G_{GEO}  causes a smaller decrease (Recall@20 of 0.1126), confirming that explicit geographic modeling contributes beyond the collaborative signal. Removing the semantic graph  G_{SEM} , in contrast, does not degrade aggregate performance; the w/o  G_{SEM}  variant reaches a Recall@20 of 0.1193, marginally above the full model. The full model, combining both auxiliary graphs with contrastive learning, improves Recall@20 by 48.5% and NDCG@20 by 59.0% over the LightGCN baseline. On aggregate, the semantic graph therefore does not add value and, if anything, slightly dilutes the well-connected items that dominate the overall metric. This aggregate view, however, is dominated by popular items, which contribute the majority of test interactions and therefore drive the overall metric. It does not reveal how the individual components affect items with few interactions, where the auxiliary graphs are intended to help.




Cold-Start Evaluation:  Since LLM-MGCL is motivated by compensating missing collaborative signal, we stratify Recall@20 by item popularity. Items are grouped by their number of training interactions into three equally sized buckets: cold ( \leq 20 ), warm ( 21 – 37 ) and hot ( >37 ). For each user, the top-20 list spans all non-interacted items, and Recall@20 is computed only over the user’s held-out test items in the respective bucket, averaged over all users with at least one test item in that bucket.




Table 3: Recall@20 stratified by item popularity on the Yelp dataset (mean  \pm  std over three seeds). Best value per bucket in bold. Source: Authors’ own.



Model	
Cold	
Warm	
Hot	




\svhline
LightGCN	
 0.0000\pm 0.0000 	
 0.0027\pm 0.0004 	
 0.1244\pm 0.0039 	


SGL	
 0.0030\pm 0.0006 	
 0.0194\pm 0.0012 	
 \mathbf{0.1854\pm 0.0013} 	


LLM-MGCL	
 \mathbf{0.0106\pm 0.0013} 	
 \mathbf{0.0397\pm 0.0005} 	
 0.1674\pm 0.0007 	





Table 3 shows a strong popularity bias for LightGCN, which relies solely on collaborative signal: it r
  - rev_ev_60ae7a50c7c03e085e116922 · wrk_081c8fffc7f2262b0ad62ba0 · parsed_3c6d6b6e65cb9f0ce13bd6ae [32000, 39484): etrieves no held-out cold item in any seed ( 0.0000 ), is barely better on warm items ( 0.0027 ), and reaches  0.1244  on hot items. Both contrastive models alleviate this. LLM-MGCL achieves the highest cold and warm recall ( 0.0106  vs.  0.0030  and  0.0397  vs.  0.0194  for SGL, i.e. more than triple and roughly double), whereas SGL is better on hot items ( 0.1854  vs.  0.1674 ). This suggests that the views of SGL, being perturbations of the interaction graph, stay tied to observed collaborative behavior, which favors popular items, while the semantic and geographic graphs of LLM-MGCL provide an external signal for items with little interaction evidence.






5 Conclusion



In this paper, we propose LLM-MGCL, a multi-graph neural network for POI recommendation that extends the LightGCN backbone with two auxiliary item-item graphs. The item-item graphs consist of a semantic graph constructed from LLM-generated photo summaries and keywords, and a geographic graph derived from Haversine distances between business locations. By propagating item embeddings over all three graphs in parallel and aligning the collaborative view with the semantic and geographic views through a bidirectional InfoNCE contrastive objective, the model injects content- and location-based signals directly into the item representations, addressing the item cold-start problem inherent to purely interaction-based methods.




Experiments on the Yelp Multimodal Recommendation Dataset demonstrate that LLM-MGCL substantially outperforms classical collaborative filtering, matrix factorization, and non-contrastive graph neural network baselines. It improves over the LightGCN backbone on Recall@20 by  48.5\%  and NDCG@20 by  59.0\% , while trailing SGL, the strongest contrastive baseline, slightly in aggregate. The popularity-stratified evaluation shows where the benefit lies: LightGCN retrieves no cold items, whereas LLM-MGCL reaches the highest cold and warm recall ( 0.0106  and  0.0397  vs.  0.0030  and  0.0194  for SGL), at the cost of lower recall on popular items ( 0.1674  vs.  0.1854 ). The ablation study revealed that the contrastive alignment is the primary driver of the aggregate gains. Removing it reduces Recall@20 by  17.5\% , removing the geographic graph causes a smaller drop of  3.2\% , and removing the semantic graph does not degrade aggregate performance.




These findings suggest that externally grounded, LLM-derived item information can partially compensate for the missing collaborative signal that interaction-based models rely on, offering a path towards mitigating cold-start problems in POI recommendation. Our findings are limited to the Yelp dataset, which focuses on restaurants and nightlife in North America and mostly contains interactions of local users rather than tourists. Regarding future research driven by our work, three directions appear promising. First, the additive fusion could be replaced by a learned weighting mechanism to adaptively balance the three views. Second, a popularity-stratified ablation of each graph could clarify how the semantic and geographic graphs contribute to cold items specifically. Third, combining the external views with structural augmentations as in SGL could help retain performance on popular items.






References



      
[1]

Berg, R., Kipf, T., Welling, M.: Graph convolutional matrix completion.


arXiv preprint arXiv:1706.02263 (2017)



      
[2]

He, X., Deng, K., Wang, X., Li, Y., Zhang, Y., Wang, M.: LightGCN:
Simplifying and powering graph convolution network for recommendation.


In: Proceedings of the 43rd International ACM SIGIR Conference on
Research and Development in Information Retrieval, SIGIR ’20, pp. 639–648 (2020)



      
[3]

He, X., Liao, L., Zhang, H., Nie, L., Hu, X., Chua, T.S.: Neural collaborative
filtering.


In: Proceedings of the 26th International Conference on World Wide
Web, WWW ’17, pp. 173–182. International World Wide Web Conferences Steering
Committee (2017)



      
[4]

Lin, Z., Tian, C., Hou, Y., Zhao, W.X.: Improving graph collaborative filtering
with neighborhood-enriched contrastive learning.


In: Proceedings of the ACM Web Conference 2022, WWW ’22, pp.
2320–2329 (2022)



      
[5]

Loni, B., Pagano, R., Larson, M., Hanjalic, A.: Bayesian personalized ranking
with multi-channel user feedback.


In: Proceedings of the 10th ACM Conference on Recommender Systems,
RecSys ’16, pp. 361–364 (2016)



      
[6]

Rendle, S., Freudenthaler, C., Gantner, Z., Schmidt-Thieme, L.: BPR:
Bayesian personalized ranking from implicit feedback.


In: Proceedings of the Twenty-Fifth Conference on Uncertainty in
Artificial Intelligence, UAI ’09, pp. 452–461 (2009)



      
[7]

Schein, A.I., Popescul, A., Ungar, L.H., Pennock, D.M.: Methods and metrics for
cold-start recommendations.


In: Proceedings of the 25th Annual International ACM SIGIR Conference
on Research and Development in Information Retrieval, SIGIR ’02, pp. 253–260
(2002)



      
[8]

Wang, X., He, X., Cao, Y., Liu, M., Chua, T.S.: KGAT: Knowledge graph
attention network for recommendation.


In: Proceedings of the 25th ACM SIGKDD International Conference on
Knowledge Discovery & Data Mining, KDD ’19, pp. 950–958 (2019)



      
[9]

Wang, X., He, X., Wang, M., Feng, F., Chua, T.S.: Neural graph collaborative
filtering.


In: Proceedings of the 42nd International ACM SIGIR Conference on
Research and Development in Information Retrieval, SIGIR’19, pp. 165–174
(2019)



      
[10]

Wang, Z., Höpken, W., Jannach, D.: Beyond visit trajectories: Enhancing
POI recommendation via LLM-augmented text and image representations.


In: Proceedings of the Nineteenth ACM Conference on Recommender
Systems, RecSys ’25, pp. 521–526 (2025)



      
[11]

Wu, J., Wang, X., Feng, F., He, X., Chen, L., Lian, J., Xie, X.:
Self-supervised graph learning for recommendation.


In: Proceedings of the 44th International ACM SIGIR Conference on
Research and Development in Information Retrieval, SIGIR ’21, pp. 726–735
(2021)



      
[12]

Wu, L., Zheng, Z., Qiu, Z., Wang, H., Gu, H., Shen, T., Qin, C., Zhu, C., Zhu,
H., Liu, Q., Xiong, H., Chen, E.: A survey on large language models for
recommendation.


World Wide Web 27 (5) (2024)



      
[13]

Wu, S., Sun, F., Zhang, W., Xie, X., Cui, B.: Graph neural networks in
recommender systems: A survey.


ACM Comput. Surv. 55(5) (2022)



      
[14]

Ying, R., He, R., Chen, K., Eksombatchai, P., Hamilton, W.L., Leskovec, J.:
Graph convolutional neural networks for web-scale recommender systems.


In: Proceedings of the 24th ACM SIGKDD International Conference on
Knowledge Discovery & Data Mining, KDD ’18, pp. 974–983 (2018)



      
[15]

Yu, J., Yin, H., Xia, X., Chen, T., Cui, L., Nguyen, Q.V.H.: Are graph
augmentations necessary? Simple graph contrastive learning for
recommendation.


In: Proceedings of the 45th International ACM SIGIR Conference on
Research and Development in Information Retrieval, SIGIR ’22, pp. 1294–1303
(2022)



      
[16]

Zhang, Q., Yang, P., Yu, J., Wang, H., He, X., Yiu, S.M., Yin, H.: A survey on
point-of-interest recommendation: Models, architectures, and security.


IEEE Trans. on Knowl. and Data Eng. 37(6), 3153–3172 (2025)



      
[17]

Zhou, X., Shen, Z.: A tale of two graphs: Freezing and denoising graph
structures for multimodal recommendation.


In: Proceedings of the 31st ACM International Conference on
Multimedia, MM ’23, pp. 935–943 (2023)



    




  - rev_ev_705fa0c0339c09fbcca3676d · wrk_65edf9d18b2c264df86b1f7e · parsed_4eb41d352f8e4c66d2c52304 [0, 8000): 
Take a Step Back: A Dual-Granularity Raw Feature Empowered Intermediate Fusion Graph Convolutional Network for Multimodal Recommendation

Conference: Proceedings of the Twentieth ACM International Conference on Web Search and Data Mining; February 15–19, 2027; Hong Kong, Hong KongProceedings of the Twentieth ACM International Conference on Web Search and Data Mining (WSDM ’27), February 15–19, 2027, Hong Kong, Hong KongDOI: 10.1145/3862322.3863720ISBN: 979-8-4007-3117-4/2027/02CCS: Information systems Recommender systems;


Jinfeng Xu

email: jinfeng.xu@ubc.ca

Affiliation: The University of British Columbia, Vancouver, Canada

, 
Zheyu Chen

email: zyueee.chen@connect.polyu.hk

Affiliation: The Hong Kong Polytechnic University, Hong Kong, Hong Kong

, 
Shuo Yang

email: shuoyang.ee@gmail.com

Affiliation: The University of Hong Kong, Hong Kong, Hong Kong

, 
Jinze Li

email: lijinze-hku@connect.hku.hk

Affiliation: The University of Hong Kong, Hong Kong, Hong Kong

, 
Wenhao Yuan

email: wenhao.yuan@connect.hku.hk

Affiliation: The University of Hong KongHong Kong, Hong Kong

, 
Ziyue Peng

email: zpengbe@connect.ust.hk

Affiliation: The Hong Kong University of Science and Technology
, Hong Kong, Hong Kong

, 
Puzhen Wu

email: puzhenwu8@connect.hku.hk

Affiliation: The University of Hong KongHong Kong, Hong Kong

, 
Shujie Li

email: u3012850@connect.hku.hk

Affiliation: The University of Hong KongHong Kong, Hong Kong

, 
Jian Chen

email: ccccccj03@connect.hku.hk

Affiliation: The University of Hong KongHong Kong, Hong Kong

, 
Zheng Lin

email: zhenglin@ieee.org

Affiliation: University of Luxembourg, Luxembourg, Luxembourg

 and 
Edith C. H. Ngai

Note: Corresponding author.

email: chngai@hku.hk

Affiliation: The University of Hong KongHong Kong, Hong Kong


© cc


Abstract.

    
Although multimodal recommendations have shown the ability to learn user preferences and item properties by leveraging explicit multimodal information, they remain constrained by two critical limitations: low-quality representation learning and modality fusion. For the former, existing solutions primarily focus on multi-granularity representation learning; however, we argue that training such representations is difficult due to the inherent data sparsity problem in recommendation scenarios. For the latter, existing solutions often rely on contrastive learning to align representations of different modalities to facilitate modality fusion, yet alignment-only objectives may over-compress valuable modality-specific information. To this end, we suggest “Take a Step Back" and propose a Dual-granularity raw feature empowered Intermediate fusion Graph Convolutional Network (DIGCN) for multimodal recommendation. DIGCN leverages the multimodal understanding capabilities of Large Language Models (LLMs) to construct dual-granularity raw features directly. Furthermore, DIGCN introduces an intermediate fusion graph convolutional network equipped with dynamic cross-modality weight correction, designed to capture cross-modality signals and achieve effective modality fusion. Comprehensive experiments on four real-world datasets validate that DIGCN consistently outperforms a variety of strong baselines. Additional analyses confirm its superiority under varying levels of data sparsity and cold-start scenarios. Notably, DIGCN demonstrates high extensibility, capable of further benefiting from additional contrastive learning-based alignment tasks.

  



Keywords: 
Recommendation, Multimodal Learning

††cc-license: by

1. Introduction



The proliferation of online information has created an overload of content, making effective recommender systems critical to navigating this complexity (Xu et al., 2024a; Chen et al., 2025c). Traditional recommender systems predominantly infer user preference through historical interaction data (He et al., 2020; Xu et al., 2024b; Xu et al., 2025h). However, their performance is fundamentally limited by the data sparsity problem, as inferring comprehensive user and item profiles from sparse interactions remains a significant challenge. To mitigate this limitation, recent works have increasingly turned to multimodal recommender systems, leveraging rich auxiliary data from explicitly multimodal information to enrich representations and alleviate data sparsity problem (Xu et al., 2025f; Jiang et al., 2024; Xu et al., 2025a; Xu et al., 2025b).




Building upon multimodal data, existing multimodal recommender systems nevertheless face two persistent bottlenecks (Zhou et al., 2023a): low-quality representation learning and modality fusion. For representation learning, current solutions to multi-granularity representation learning struggle to acquire sufficiently nuanced and discriminative features, primarily due to the intrinsic data sparsity in recommendation scenarios, which provides inadequate supervisory signal for training such complex representations (Chen et al., 2025b; Ren et al., 2025). For modality fusion, current fusion strategies often rely on contrastive learning to align representations across modalities (Xu et al., 2025c; Wei et al., 2023; Xu et al., 2025g). While promoting consistency, alignment-only objectives may over-compress modality-specific information by minimizing inter-modal distance, thereby weakening unique, discriminative features that are crucial for recommendation. These two limitations, ineffective representation learning and information loss during fusion, work together to slow down further progress of multimodal recommendations.




	
Let us Take a Step Back!	
	


We therefore rethink these two limitations from a foundational perspective. First, if multi-granularity representation learning increases training difficulty, could we take a step back to construct multi-granularity raw features before training phase, thereby obtaining the desired representations directly? The powerful multimodal understanding capabilities of Large Language Models (LLMs) offer a feasible and potent means to realize this goal (Guo et al., 2025; Yang et al., 2025). Second, given that alignment-only multimodal objectives may weaken modality-specific information, could we take a step back to capture cross-modality signals before obtaining final representations via late fusion11
            1
            
            
            
          According to a recent survey (Xu et al., 2025i), most advanced works adopt late fusion, integrating modalities after GCN.? We use the message-passing stages in Graph Convolution Networks (GCNs) to realize this goal.




To this end, we propose a Dual-granularity raw feature empowered Intermediate fusion Graph Convolutional Network (DIGCN) for multimodal recommendation. Specifically, DIGCN leverages the powerful multimodal understanding capabilities of LLMs to construct dual-granularity raw features based on original multimodal information. Compared to multi-granularity representation learning, our dual-granularity raw feature component offers better interpretability while reducing the extra training difficulty. Moreover, DIGCN introduces an intermediate fusion graph convolutional network equipped with dynamic cross-modality weight correction, designed to capture cross-modality signals and achieve effective modality fusion. Compared to relying only on contrastive alignment, our intermediate fusion graph convolutional network preserves modality-specific information while fusing multiple modalities during propagation. Notably, DIGCN demonstrates high extensibility, capable of further benefiting from additional contrastive learning-based alignment tasks. Comprehensive experiments on four real-world datasets validate that DIGCN consistently outperforms a variety of strong baselines. Additional analyses confirm its superiority under varying levels of data sparsity and cold-start scenarios. In summary, our contributions include:


• 

We analyze the limitations of existing solutions for representation learning and modality f
  - rev_ev_4bc95dabe2804d30bda03f83 · wrk_65edf9d18b2c264df86b1f7e · parsed_4eb41d352f8e4c66d2c52304 [8000, 16000): usion in multimodal recommendation.




• 

We propose DIGCN, a dual-granularity raw feature empowered intermediate fusion graph convolutional network for multimodal recommendation.




• 

We conduct comprehensive experiments on four real-world datasets, showing that DIGCN consistently outperforms a variety of strong baselines. Additional analyses confirm its superiority under varying levels of data sparsity and cold-start scenarios.










2. Related Work



With the growing diversity of information types on social media, multimodal information has been increasingly utilized to address the data sparsity problem in recommender systems (Zhou et al., 2023a; Xu et al., 2025i). Early work, such as VBPR (He and McAuley, 2016), incorporated visual content into matrix factorization (Rendle et al., 2012) to alleviate sparsity issues. Subsequent works (Chen et al., 2019; Xu et al., 2025e; Yu et al., 2023; Chen et al., 2025a) extended this approach by integrating both visual and textual modalities, further enriching item representations and improving recommendation performance. Leveraging graph-based architectures, MMGCN (Wei et al., 2019) pioneered the use of GCNs to extract modality-specific features from user-item interactions. Later models, such as DualGNN (Wang et al., 2021) and LATTICE (Zhang et al., 2021), introduced user-user and item-item graphs to better capture shared patterns in user preferences and item relationships. Building on these advancements, FREEDOM (Zhou and Shen, 2023) improved stability by freezing the item semantic graph and reducing noise in the user-item bipartite graph, while LOBSTER (Xu et al., 2025d) introduced global factors to capture cross-modal shared features.




Despite these advancements, multimodal recommender systems still face two major challenges: low-quality representation learning and modality fusion (Zhou et al., 2023a). For representation learning, current approaches focus on multi-granularity representations. Specifically, MambaRec (Ren et al., 2025) constructs multi-scale representations to capture fine-grained semantic patterns, while HPMRec (Chen et al., 2025b) employs hypercomplex embeddings with multi-components to enhance the diversity of multimodal features. For modality fusion, contrastive learning has become a common strategy for aligning multimodal representations. Specifically, MMSSL (Wei et al., 2023) and MICRO (Zhang et al., 2022) utilize contrastive learning to align multimodal signals with collaborative information, improving performance without extensive labeled data. BM3 (Zhou et al., 2023b) further explores inter-modal relationships to enhance recommendation accuracy, and MENTOR (Xu et al., 2025g) introduces a multi-level self-supervised task to align modalities without compromising user-item interactions.




However, we argue that learning multi-granularity representations remains challenging due to inherent data sparsity, and alignment-only modality fusion may over-compress valuable modality-specific information. Therefore, we suggest to take a step back and propose DIGCN, which leverages large language models to construct dual-granularity raw features, avoiding extra training difficulty, and introduces an intermediate fusion GCN to achieve high-quality modality fusion.






3. Methodology



Figure 1 illustrates the overall structure of DIGCN22
            2
            
            
            
          Code can be found in https://github.com/Jinfeng-Xu/DIGCN.. DIGCN comprises three core components: (1) a dual-granularity raw feature construction module that leverages the multimodal understanding capabilities of MLLMs to generate coarse-grained raw features, which are combined with the original fine-grained raw features to form dual-granularity representations; (2) an intermediate fusion graph convolutional network equipped with dynamic cross-modality weight correction, which performs layer-wise modality fusion during the message-passing process to capture inter-modality features while preserving modality-specific features; and (3) an item-item semantic graph that enhances item representations through neighbor aggregation based on pre-computed feature similarities. We begin by introducing the preliminary notations and problem formulation in Section 3.1, followed by the dual-granularity raw feature construction in Section 3.2, the intermediate fusion GCN in Section 3.3, and the optimization objective in Section 3.4.




Figure 1. Overall architecture of DIGCN, including dual-granularity raw feature construction, ID-anchored intermediate fusion, semantic item aggregation, and optional alignment tasks.


3.1. Preliminary



Let  \mathcal{U}=\{u_{1},...,u_{|\mathcal{U}|}\}  denotes user set and  \mathcal{I}=\{i_{1},...,i_{|\mathcal{I}|}\}  denotes item set. We conceptualize the user-item graph  \mathcal{G}=(\mathcal{U},\mathcal{I},\mathcal{E}) , where  \mathcal{U},\mathcal{I}  serve as the graph vertices, and  \mathcal{E}  denotes the edge set. In multimodal scenarios, each item contains multiple features. We introduce modality-specific item raw features  i^{m}  for each item  i  belonging to the set of modalities  \mathcal{M} . For items, representations for each modality  m\in\mathcal{M}  are extracted using a pre-trained extractor  \operatorname{Extractor}_{m}(\cdot) , followed by a linear mapping  \phi(\cdot)  to unify the dimensionality. Formally, this process is expressed as:  \mathbf{e}_{i}^{m}=\phi(\operatorname{Extractor}_{m}(i^{m})) . For users, representations for each modality  m  are aggregated from the item representations within the 1-hop training neighbor set, defined as:  \mathbf{e}_{u}^{m}=\sum_{i\in\mathcal{N}_{tr}(u)}\mathbf{e}_{i}^{m}/|\mathcal{N}_{tr}(u)| , where  \mathcal{N}_{tr}(u)  denotes the training neighbor set of user  u . Additionally, the representations for the behavior modality  id  of both users and items are randomly initialized. In summary,  \mathbf{E}_{i}^{m/id}  and  \mathbf{E}_{u}^{m/id}  represent the complete item and user representations for each modality  m/id , respectively. The user-item interaction matrix is denoted as  \mathcal{R}\in\mathbb{R}^{|\mathcal{U}|\times|\mathcal{I}|} . Specifically, each entry  \mathcal{R}_{u,i}  indicates whether the user  u  is connected to item  i , with a value of  1  representing a connection and  0  otherwise.






3.2. Dual-Granularity Raw Feature Construction



Existing multi-granularity representation learning works (Chen et al., 2025b; Ren et al., 2025) in multimodal recommendation scenarios construct multiple representations based on  \mathbf{E}_{i}^{m/id}  and  \mathbf{E}_{u}^{m/id} , and use additional loss functions to provide self-supervised signals that distinguish different granularities. However, these designs significantly increase training difficulty. This issue becomes more challenging in recommendation scenarios, where users typically interact with only a limited number of items. Therefore, we suggest take a step back by constructing multi-granularity representations directly from raw features.




The rapid advancements in LLMs have enabled powerful multimodal understanding capabilities. We utilize LLMs to preprocess multimodal information and generate raw features at multiple granularities. However, constructing multiple raw features increases computational overhead, and the inherent randomness of LLMs may cause performance fluctuations. To ensure both efficiency and stability, we construct only one additional coarse-grained raw feature, which, combined with the original raw feature, forms dual-granularity raw features. As shown in Section 4.10, while DIGCN benefits from incorporating additional granularities, this comes with reduced stability and increased computational overhead.




Specifically, for the textual modality, we utilize the prompt: “Please generate a coarse-grained version for this text  i^{t} ". For the visual modality, we use the prompt: “Please generate a coarse-graine
  - rev_ev_b4373041343e73831af35349 · wrk_65edf9d18b2c264df86b1f7e · parsed_4eb41d352f8e4c66d2c52304 [16000, 24000): d version for this image  i^{v}  with this title  i^{t}(\text{title}) ". In practice, the original product image is provided as the visual reference, and the item title is used as textual guidance to preserve the item identity while abstracting low-level visual details. Notably, following the MMRec setting, textual information is concatenated from the title, brand, categories, and description. Here,  i^{t}(\text{title})  denotes the title information of item  i . For clarity, we rename the original raw features  i^{t}  and  i^{v}  as  i^{t[f]}  and  i^{v[f]} , representing fine-grained raw features, and the generated raw features as  i^{t[c]}  and  i^{v[c]} , representing coarse-grained raw features. Accordingly, the relevant representations for modality  m  are denoted as  \mathbf{e}_{u/i}^{m[f/c]}\in\mathbf{E}_{u/i}^{m[f/c]}  for items and users. For the behavior modality  id , we use one shared initial embedding and maintain branch-specific anchor states during fine- and coarse-grained propagation. Notably, in Section 4.11, we further provide an analysis of replacing the original information with coarse-grained modality information constructed by LLMs for all baselines, to confirm that the advantages stem from dual granularity rather than the generated modality information.






3.3. Intermediate Fusion GCN



Most recent multimodal recommendation studies (Zhang et al., 2021; Zhou et al., 2023b; Zhou et al., 2023a) adopt either early fusion, which integrates modalities before applying GCN, or late fusion, which combines modalities after GCN. However, early fusion may weaken intra-modality features during aggregation, while late fusion can miss cross-modality signals that emerge during graph propagation33
              3
              
              
              
            For those unfamiliar with multimodal recommendation, see a recent survey for details on fusion strategies (Xu et al., 2025i).. We argue that modality importance varies across different GCN layers. To address this limitation, we propose an intermediate fusion GCN equipped with dynamic cross-modality weight correction. Specifically, we treat the behavior modality  id  as the anchor and fuse the representations of all other modalities during propagation. For compactness, let  g\in\{f,c\}  denote the granularity branch,  x\in\mathcal{U}\cup\mathcal{I}  denote either a user or an item, and  \mathcal{N}(\cdot)  denote training neighbors in this subsection. At layer  l , DIGCN first computes provisional anchor states and modality-specific propagated representations:




(1)	
	
 \displaystyle\tilde{\mathbf{e}}^{id[g]}_{x}(l) 	
 \displaystyle=\sum_{\hat{x}\in\mathcal{N}(x)}\frac{\mathbf{e}^{id[g]}_{\hat{x}}(l-1)}{\sqrt{|\mathcal{N}(x)||\mathcal{N}(\hat{x})|}}, 	
	


	
 \displaystyle\mathbf{e}_{x}^{m[g]}(l) 	
 \displaystyle=\sum_{\hat{x}\in\mathcal{N}(x)}\frac{\mathbf{e}_{\hat{x}}^{m[g]}(l-1)}{\sqrt{|\mathcal{N}(x)||\mathcal{N}(\hat{x})|}}. 	
	


When  x  is an item,  \hat{x}  indexes its neighboring users; when  x  is a user,  \hat{x}  indexes its neighboring items. The dynamic correction weight is then calculated from the provisional anchor and modality-specific representation:




(2)	
	
 \mathbf{w}_{x}^{m[g]}(l)=1-\frac{(\mathbf{e}_{x}^{m[g]}(l))^{\top}\tilde{\mathbf{e}}^{id[g]}_{x}(l)}{\|\mathbf{e}_{x}^{m[g]}(l)\|\|\tilde{\mathbf{e}}^{id[g]}_{x}(l)\|}. 	
	


Since the cosine similarity is bounded in  [-1,1] , the correction weight is bounded in  [0,2] ; Eq. (3) further normalizes all modality contributions through the denominator, preventing any single modality from dominating the fused anchor state.
Finally, DIGCN fuses the modality-specific representations into the anchor state:




(3)	
	
 \mathbf{e}^{id[g]}_{x}(l)=\frac{\tilde{\mathbf{e}}^{id[g]}_{x}(l)+\sum_{m\in\mathcal{M}}\mathbf{w}_{x}^{m[g]}(l)\mathbf{e}^{m[g]}_{x}(l)}{1+\sum_{m\in\mathcal{M}}\mathbf{w}_{x}^{m[g]}(l)}. 	
	





Notably, compared to other multimodal recommendation works, our intermediate fusion GCN does not introduce significant computational overhead, as it essentially performs graph message-passing operation for each modality while fusing modalities during the process. In practice, the pre-constructed dual-granularity representations and intermediate fusion enable DIGCN to achieve competitive efficiency. We provide empirical evidence in Section 4.9. We redefine  \mathbf{e}_{u/i}^{[f/c]}(l)=\mathbf{e}_{u/i}^{id[f/c]}(l)  to better describe the representation aggregated from all modalities at the  l -th layer with  id  as the anchor. The final representations for all granularities are obtained via readout function  \operatorname{Readout}(\cdot) :




(4)	
	
 \mathbf{\bar{e}}_{u/i}^{[f/c]}=\operatorname{Readout}(\mathbf{e}_{u/i}^{[f/c]}(1),...,\mathbf{e}_{u/i}^{[f/c]}(L)), 	
	


where the  \operatorname{Readout}(\cdot)  can be any differentiable function, we adopt the mean function in practice. Then, we aggregate the representations of all granularities using a learnable weight:




(5)	
	
 \mathbf{\bar{e}}_{u/i}=\sigma(\alpha)\mathbf{\bar{e}}_{u/i}^{[f]}+(1-\sigma(\alpha))\mathbf{\bar{e}}_{u/i}^{[c]}, 	
	


where  \sigma(\cdot)  denotes the Sigmoid function, and  \alpha  is a learnable weight initialized to  0 , ensuring that  \sigma(\alpha)  starts at  0.5 . Most advanced multimodal recommendation works (Xu et al., 2025i; Zhou et al., 2023a) adopt additional homogeneous graphs to enhance representations. In contrast, our DIGCN utilizes only a single item-item graph to enhance representations while minimizing computational overhead. To further reduce computational costs, we pre-construct the item-item graph based on the similarity of item raw features, and this graph remains frozen during training. The pairwise similarity based on raw features between all items is calculated as follows:




(6)	
	
 \mathbf{S}_{p,q}=\sum_{m\in\mathcal{M}}\frac{(\mathbf{i}_{p}^{m})^{\top}\mathbf{i}_{q}^{m}}{\|\mathbf{i}_{p}^{m}\|\|\mathbf{i}_{q}^{m}\|}, 	
	


we retain only the top- k  neighbors with the highest similarity scores to aggregate the most relevant neighbors:




(7)	
	
 \hat{\mathbf{S}}_{p,q}=\begin{cases}1&\text{ if }\mathbf{S}_{p,q}\in\text{ top-}k(\mathbf{S}_{p,*})\\
0&\text{ otherwise }\end{cases}. 	
	





To mitigate the issues of gradient explosion or vanishing, we normalize the similarity adjacency matrices as follows:  \mathbf{\tilde{S}}=\mathcal{D}^{-\frac{1}{2}}\hat{\mathbf{S}}\mathcal{D}^{-\frac{1}{2}} , where  \mathcal{D}  is the diagonal degree matrix of  \hat{\mathbf{S}} . Let  \bar{\mathbf{E}}_{\mathcal{I}}\in\mathbb{R}^{|\mathcal{I}|\times d}  denote the row-stacked item representation matrix after granularity aggregation. Then, we aggregate one-hop neighbors to enhance item representations:




(8)	
	
 \bar{\mathbf{E}}_{\mathcal{I}}\leftarrow\bar{\mathbf{E}}_{\mathcal{I}}+\mathbf{\tilde{S}}\bar{\mathbf{E}}_{\mathcal{I}}. 	
	





To preserve the personalization of each item’s representation, we add the enhanced representation back to the original representation. This strategy ensures that each item’s unique properties are maintained while benefiting from the aggregation of its neighbors’ representations. Notably, unlike most works constructing  |\mathcal{M}|  item-item graphs and aggregating multi-hop neighbors, DIGCN leverages fine-grained representations and high-quality modality fusion, requiring only a single item-item graph and one-hop aggregation, thus reducing computational overhead.






3.4. Optimization



We adopt the Bayesian Personalized Ranking (BPR) (Rendle et al., 2012) loss as the optimization function. BPR aims to maximize the preference divergence between positive and negative items within each user-item triplet  (u,p,n)\in\mathcal{D} , where  \mathcal{D}  signifies the collection of training data, the term positive item  p  pertains to an item with which the user  u  has interacted, whereas the negative item  n  is selected randomly from the pool of items without interac
  - rev_ev_51f85dbf97768799a1e7bfdd · wrk_65edf9d18b2c264df86b1f7e · parsed_4eb41d352f8e4c66d2c52304 [24000, 32000): tion with user  u .




(9)	
	
 \mathcal{L}_{bpr}=\sum_{(u,p,n)\in\mathcal{D}}-\ln\sigma\left(\hat{y}_{u,p}-\hat{y}_{u,n}\right)+\lambda\left\|\mathbf{\Theta}\right\|^{2}, 	
	


where  \lambda  controls the L2 regularization,  \sigma(\cdot)  is the Sigmoid function, and  \mathbf{\Theta}  denotes model parameters.  \hat{y}_{u,p}  and  \hat{y}_{u,n}  are calculated by  (\mathbf{\bar{e}}_{u})^{\top}\mathbf{\bar{e}}_{p}  and  (\mathbf{\bar{e}}_{u})^{\top}\mathbf{\bar{e}}_{n} , respectively. Notably, DIGCN demonstrates high extensibility and can further benefit from additional contrastive alignment tasks, as empirically analyzed in Section 4.4.




Table 1. Statistics of the experimental datasets.


Dataset	
# Users	
# Items	
# Interaction	
Sparsity	


Baby	
19445	
7050	
160792	
99.88%	


Sports	
35598	
18357	
296337	
99.95%	


Pet	
19856	
8510	
157836	
99.91%	


Office	
4905	
2420	
53258	
99.55%	








4. Experiment



4.1. Experiment Setup



4.1.1. Datasets



To evaluate the effectiveness of our DIGCN, we conduct extensive experiments on four widely used Amazon review datasets (McAuley et al., 2015): (a) Baby, (b) Sports and Outdoors (Sports for short), (c) Pet Supplies (Pet for short), and (d) Office Products (Office for short). These datasets span diverse product domains with varying scales of users, items, and interactions, providing a comprehensive testbed for evaluating multimodal recommendation systems. Each dataset contains rich multimodal information, including product images and textual descriptions (comprising title, brand, categories, and description fields), which serve as the visual and textual modalities in our framework. Following most previous works (Zhou et al., 2023b; Wang et al., 2021), we adopt the 5-core setting to filter out users and items with fewer than five interactions, ensuring that each user and item has a minimum level of interaction history for meaningful evaluation. For each dataset, we randomly split the historical interactions into training, validation, and testing sets using an 8:1:1 ratio. The key statistics of these datasets after preprocessing are delineated in Table 1.




Table 2. Overall performance over five random seeds. ∗ denotes statistical significance with p-value  <   0.05 .



Datasets	
Baby	
Sports	
Pet	
Office	


Metrics	
R@10	
R@20	
N@10	
N@20	
R@10	
R@20	
N@10	
N@20	
R@10	
R@20	
N@10	
N@20	
R@10	
R@20	
N@10	
N@20	


VBPR	
0.0423	
0.0663	
0.0223	
0.0284	
0.0558	
0.0856	
0.0307	
0.0384	
0.0928	
0.1278	
0.0469	
0.0598	
0.0692	
0.1084	
0.0422	
0.0531	


MMGCN	
0.0378	
0.0615	
0.0200	
0.0261	
0.0370	
0.0605	
0.0193	
0.0254	
0.0679	
0.1002	
0.0362	
0.0440	
0.0558	
0.0926	
0.0312	
0.0413	


DualGNN	
0.0448	
0.0716	
0.0240	
0.0309	
0.0568	
0.0859	
0.0310	
0.0385	
0.0965	
0.1347	
0.0491	
0.0620	
0.0887	
0.1350	
0.0505	
0.0631	


LATTICE	
0.0547	
0.0850	
0.0292	
0.0370	
0.0620	
0.0953	
0.0335	
0.0421	
0.1029	
0.1449	
0.0532	
0.0675	
0.0969	
0.1421	
0.0562	
0.0686	


FREEDOM	
0.0627	
0.0992	
0.0330	
0.0424	
0.0717	
0.1089	
0.0385	
0.0481	
0.1135	
0.1643	
0.0587	
0.0755	
0.0974	
0.1445	
0.0549	
0.0669	


SLMRec	
0.0529	
0.0775	
0.0290	
0.0353	
0.0663	
0.0990	
0.0365	
0.0450	
0.1043	
0.1476	
0.0547	
0.0692	
0.0790	
0.1252	
0.0475	
0.0599	


BM3	
0.0564	
0.0883	
0.0301	
0.0383	
0.0656	
0.0980	
0.0355	
0.0438	
0.0995	
0.1384	
0.0494	
0.0625	
0.0715	
0.1155	
0.0415	
0.0533	


MMSSL	
0.0613	
0.0971	
0.0326	
0.0420	
0.0693	
0.1013	
0.0369	
0.0474	
0.1069	
0.1502	
0.0555	
0.0706	
0.0794	
0.1273	
0.0481	
0.0610	


LLMRec	
0.0621	
0.0983	
0.0324	
0.0422	
0.0682	
0.1000	
0.0363	
0.0459	
0.1082	
0.1531	
0.0561	
0.0713	
0.0809	
0.1299	
0.0492	
0.0621	


LGMRec	
0.0639	
0.0989	
0.0337	
0.0430	
0.0719	
0.1068	
0.0387	
0.0477	
0.1057	
0.1545	
0.0584	
0.0737	
0.0959	
0.1402	
0.0514	
0.0663	


DiffMM	
0.0623	
0.0975	
0.0328	
0.0411	
0.0671	
0.1017	
0.0377	
0.0458	
0.1055	
0.1494	
0.0551	
0.0700	
0.0733	
0.1183	
0.0439	
0.0560	


LOBSTER	
0.0563	
0.0870	
0.0296	
0.0375	
0.0594	
0.0913	
0.0318	
0.0400	
0.0991	
0.1401	
0.0490	
0.0629	
0.0719	
0.1149	
0.0419	
0.0530	


BeFA	
0.0555	
0.0884	
0.0299	
0.0383	
0.0649	
0.0985	
0.0346	
0.0432	
0.0998	
0.1399	
0.0501	
0.0631	
0.0732	
0.1171	
0.0431	
0.0549	


MambaRec	
0.0650	
0.1013	
0.0353	
0.0444	
0.0723	
0.1084	
0.0385	
0.0480	
0.1107	
0.1589	
0.0580	
0.0748	
0.0989	
0.1449	
0.0559	
0.0683	


DHMRec	
0.0646	
0.1016	
0.0343	
0.0436	
0.0721	
0.1082	
0.0382	
0.0478	
0.1115	
0.1603	
0.0583	
0.0752	
0.0982	
0.1441	
0.0555	
0.0680	


DIGCN	
0.0686∗	
0.1052∗	
0.0363∗	
0.0459∗	
0.0765∗	
0.1140∗	
0.0411∗	
0.0512∗	
0.1214∗	
0.1729∗	
0.0634∗	
0.0799∗	
0.1040∗	
0.1543∗	
0.0602∗	
0.0740∗	








4.1.2. Evaluation Metric



For a fair and comprehensive comparison, we adopt two widely-used ranking-based evaluation metrics: Recall and Normalized Discounted Cumulative Gain (NDCG). We report the average metrics computed over all users in the test set under four settings: Recall@10 (R@10), Recall@20 (R@20), NDCG@10 (N@10), and NDCG@20 (N@20).






4.1.3. Baseline



To verify the effectiveness of DIGCN, we compare it against the following multimodal recommendation models, including VBPR (He and McAuley, 2016), MMGCN (Wei et al., 2019), DualGNN (Wang et al., 2021), LATTICE (Zhang et al., 2021), FREEDOM (Zhou and Shen, 2023), SLMRec (Tao et al., 2022), BM3 (Zhou et al., 2023b), MMSSL (Wei et al., 2023), LLMRec (Wei et al., 2024), LGMRec (Guo et al., 2024), DiffMM (Jiang et al., 2024), LOBSTER (Xu et al., 2025d), BeFA (Fan et al., 2025), MambaRec (Ren et al., 2025), and DHMRec (Zhan et al., 2026).






4.1.4. Implementation Detail



We implement our proposed DIGCN and all the baselines using MMRec (Zhou, 2023). Specifically, we chose Xavier initialization (Glorot and Bengio, 2010) of dimension  64  for all initial random representation. Besides, we choose Adam optimizer (Kingma and Ba, 2014) for model training. Notably, we perform a complete grid search for all baselines to find the optimal setting based on their published papers. As for hyper-parameter settings on DIGCN, we perform a grid search on the layer number  L  of Intermediate Fusion GCN in  \{1,2,3,4\}  and  k  of top- k  in the item-item graph is searched from  \{10,20,30,40\} . We fix the learning rate with  10^{-4} . To avoid the over-fitting problem, we set  20  as the early stopping epoch number. Following previous work (Zhou, 2023), we utilize Recall@20 on the validation dataset as a metric to update the best record. For dual-granularity raw feature construction, we use GPT-4o to generate coarse-grained textual descriptions and DALL-E-3 to generate coarse-grained visual references. Additionally, we provide relevant experiments with different LLMs in Section 4.8.








4.2. Overall Performance



We evaluate DIGCN on four widely-used datasets against all baseline methods. Table 2 leads to the following observations:


• 

DIGCN achieves statistically significant gains over all baselines on all datasets and metrics. Compared with the strongest baseline MambaRec, its relative Recall@20 improvements are 3.54%, 5.17%, 8.81%, and 6.49% on Baby, Sports, Pet, and Office, respectively, supporting the usefulness of dual-granularity raw features and ID-anchored intermediate fusion.




• 

Contrastive-learning baselines (e.g., MMSSL, BM3, and MambaRec) remain competitive, but DIGCN performs better without requiring an alignment loss. This suggests that intermediate fusion provides a complementary integration mechanism; Section 4.4 further studies optional alignment tasks. The larger gains on Pet and Office may be related to their more verbose product descriptions, where coarse-grained abstraction can better preserve core item semantics.










4.3. Ablation Study



To validate the contribution of each component, we compare DIGCN with four variants: w/o Dual-granularity removes coarse-grained raw features, w/o Intermediate fusion GCN replaces intermediate fusion with late fusion, w/o Item-item graph removes semantic neighbor aggregation, 
  - rev_ev_11d2aad9b7cafe77f707095d · wrk_7c993bdc832988fc671d367e · parsed_bcaa319a8afe7cfac3069cb0 [0, 8000): 
DLS: Dual-Logic Graph Neural Networks with Chaos-Fuzzy Residuals for Robust Link Prediction



Mohammad Mehdi Keikha

Email: keikha@cs.usb.ac.ir

Corresponding author: Corresponding author

Address: Department of Computer Science, University of Sistan and Baluchestan, Zahedan, Iran

  
Abolfazl Nadi

Address: Department of Computer Science, School of Mathematics, Statistics and Computer Science, College of Science, University of Tehran, Tehran, Iran



Abstract

    
Link prediction is a fundamental task in graph mining, critical for applications ranging from biological interaction discovery to recommender systems. While Message Passing Neural Networks (MPNNs) have achieved state-of-the-art results, they are fundamentally limited by the inadvertent suppression of high-frequency signals, as the recursive aggregation that stabilizes structural learning inherently leads to over-smoothing, rendering node representations indistinguishable in deep layers.
This limitation is particularly severe in heterophilous graphs, where structural proximity does not imply feature similarity. In this paper, we propose DLS (Dual-Logic SAGE), a novel inductive framework designed to break the over-smoothing barrier via a "controlled instability" mechanism. Unlike conventional methods relying on static structural heuristics, DLS introduces a dynamic residual pipeline. First, a Chaotic Injection Module utilizes the Logistic Map to diversify the feature manifold, exploiting sensitivity to initial conditions to separate topologically similar but semantically distinct nodes. Second, to mitigate the aleatoric uncertainty introduced by chaotic dynamics, a Fuzzy-Logic Gating Mechanism applies soft-thresholding to filter noise and retain only high-confidence signals. Experimental results on diverse benchmarks demonstrate that DLS effectively balances feature discrimination with robustness, significantly outperforming state-of-the-art baselines in heterophilous settings while maintaining competitive efficiency on standard homophilous graphs.

  



Keywords: 

Link Prediction , Graph Neural Networks , Chaos Theory , Fuzzy Logic , Heterophily , Residual Learning




1 Introduction



The comprehension of complex systems—ranging from protein-protein interaction networks in bioinformatics to social circles in digital ecosystems—relies fundamentally not merely on the constituents of the system, but on the complex structure of interactions binding them. Within the domain of graph mining, Link Prediction has emerged as a pivotal task, aiming to uncover missing relationships or predict future interactions based on the observed state of the network [22]. The capability to accurately predict these links facilitates critical applications, including recommendation systems, drug discovery, and knowledge graph completion, making it a fundamental component of modern data science [5].




Historically, the evolution of link prediction techniques has traversed several distinct paradigms. The first generation relied on heuristic measures based on topological similarity, such as Common Neighbors (CN) and Adamic-Adar (AA). While computationally efficient, these methods operate under a strong assumption of triadic closure and often neglect node-specific attributes [7]. Consequently, they fail significantly in sparse networks where local neighbors are insufficient to infer proximity. The subsequent advent of shallow embedding methods, such as DeepWalk [13], Node2Vec [3] and CARE [6], introduced the concept of learning latent representations via random walks. However, these approaches are inherently transductive and struggle to incorporate rich node features, limiting their applicability in dynamic, inductive scenarios where the graph structure evolves or new nodes appear.




The paradigm shifted significantly with the introduction of Graph Neural Networks (GNNs). By defining a message-passing mechanism that aggregates information from local neighborhoods, GNNs successfully unified structural topology with node attributes, establishing the current state-of-the-art [24, 21]. These models operate by iteratively updating node representations, effectively projecting the graph into a low-dimensional vector space where connected nodes share similar embeddings.




Despite their prevalence, standard GNNs suffer from a fundamental theoretical limitation known as over-smoothing. The message-passing mechanism essentially acts as a low-pass filter on the graph signal. As the network depth increases, the recursive aggregation of neighbors causes the node representations to converge towards a stationary distribution, minimizing the Dirichlet energy of the signal [14]. This phenomenon results in the loss of high-frequency information, making nodes within the same connected component indistinguishable and severely degrading performance in deep architectures. Recent studies emphasize that bridging structural dynamics with feature learning remains the primary bottleneck in preventing this collapse [8].




This limitation is exacerbated in heterophilous (or disassortative) graphs, where connected nodes often possess dissimilar features or labels—a common scenario in transaction networks or molecular structures [10]. In such environments, the homophily assumption inherent in standard GNN aggregation fails; averaging the features of dissimilar neighbors attenuates the distinctiveness of the target node, treating critical distinctive signals as noise. As noted in [26], standard architectures struggle to differentiate between useful heterophily and adversarial noise, leading to suboptimal generalization.




To address these challenges, we posit that the solution lies in enriching the feature space with nonlinear dynamics. We introduce Chaos Theory into the learning process. Chaotic maps, characterized by their sensitivity to initial conditions, offer a mechanism to expand the feature manifold [9]. By subjecting node features to a chaotic mapping, we force embeddings that are artificially close (due to smoothing) to diverge in the latent space, thereby recovering their distinguishability.




However, the Incorporation of chaos introduces a trade-off: while it restores distinguishability, it may amplify aleatoric uncertainty. To mitigate this, we integrate Fuzzy Logic. We conceptualize the link prediction task not merely as binary classification, but as determining the degree of membership in the set of existing edges. A fuzzy injection layer acts as a "Differentiable soft-thresholding mechanism," filtering out the stochastic noise introduced by chaos while preserving informative signal divergence [20].




In this paper, we propose DLS (Dual Logic-SAGE), a novel architecture rooted in residual learning principles that integrates these mechanisms.





1. 

Controlled Instability Strategy: We introduce a novel application of the Logistic Map to alleviate GNN over-smoothing by amplifying subtle feature differences, effectively increasing the resolution of the embedding space.




2. 

Uncertainty-Aware Gating: We propose a Fuzzy-Logic module that serves as a learnable filter, managing the trade-off between feature discriminability and signal robustness, specifically addressing the noise sensitivity issues highlighted in recent literature [26].




3. 

Heterophilic Robustness: Experiments show that DLS excels in challenging heterophilous environments where traditional structural heuristics fail, validating its efficacy for inductive link prediction.





The remainder of this article is organized as follows: Section 2 contextualizes the proposed approach within the existing literature, specifically dissecting the theoretical bottlenecks of message-passing mechanisms regarding the heterophilic challenges. Section 3 formalizes the DLS framework, detailing the mathematical derivation of the chaotic injection and fuzzy gating modules within the sequential residual architecture. Section 4 presents a comprehensive empirical eva
  - rev_ev_c403fc556c75500b4e6e1e45 · wrk_7c993bdc832988fc671d367e · parsed_bcaa319a8afe7cfac3069cb0 [8000, 16000): luation, including comparative analyses against state-of-the-art methods, complexity assessments, and ablation studies to validate the contribution of each module. Finally, Section 5 synthesizes the findings and outlines potential directions for future research.






2 Related Work



Unlike node classification which focuses on individual entities, Link Prediction (LP) requires learning the joint probability distribution of node pairs  (u,v) . Existing literature can be categorized into three evolution stages: heuristic methods, latent feature approaches, and subgraph-based neural architectures.




2.1 Heuristic and Latent Feature Baselines



The earliest LP methods relied on topological heuristics such as Common Neighbors (CN), Adamic-Adar (AA), and Resource Allocation (RA) [19]. These methods operate on the premise that nodes with significant neighborhood overlap are likely to connect. While efficient, they fail in sparse graphs where overlap is minimal or non-existent.
Following this, latent feature models like Matrix Factorization and random-walk embeddings (e.g., DeepWalk [13], Node2Vec [3] and CARE [6]) emerged. These methods project nodes into a vector space where links are predicted via geometric proximity (e.g., dot product). However, these shallow embeddings are transductive; they cannot handle new nodes in evolving networks without complete retraining, a critical flaw for real-world inductive LP applications [4].






2.2 Deep Graph Link Prediction



Modern approaches utilize Graph Neural Networks (GNNs) to encode structural information. Standard methods (e.g., GAE, VGAE) use GNNs as encoders and a simple inner-product as a decoder. However, simple dot-product decoding fails to capture complex structural dependencies.
To address this, recent state-of-the-art methods focus on enclosing subgraphs. BUDDY [1] and Neo-GNN [25] utilize structural sketches and adjacency overlap to explicitly model link existence. Similarly, NCN (Neural Common Neighbor) [19] integrates learnable structural features directly into the pairwise scoring function.
Despite their accuracy, these methods often suffer from high computational latency due to subgraph extraction overhead or complex structural hashing. Conversely, embedding-based GNNs like GraphSAGE [4] are faster but struggle with distinguishability in deep layers, necessitating a new class of efficient, non-linear feature enhancers like DLS.






2.3 The Pairwise Indistinguishability Limitation



A critical issue specific to GNN-based link prediction is the “Pairwise Indistinguishability” problem. Recent surveys highlight that as GNN depth increases, the recursive aggregation minimizes the Dirichlet energy of the graph signal [14].
Mathematically, this causes node embeddings within a cluster to converge to a single point (oversmoothing). For link prediction, this is detrimental: if  h_{u}\approx h_{v}  for all nodes in a community, the predicted probability  P(A_{uv}=1)\propto\sigma(h_{u}^{T}h_{v})  becomes uniform for all pairs. Current solutions rely on gating mechanisms or skip-connections [15]. DLS offers a different perspective by using chaotic dynamics to expand the feature manifold, preventing this collapse without expensive structural mining.






2.4 Heterophily and Uncertainty in Link Prediction



Most LP methods implicitly assume homophily (connected nodes are similar). This assumption fails in heterophilous graphs (e.g., protein interactions) where edges connect dissimilar entities. As noted in recent comprehensive surveys, standard aggregators effectively attenuate the distinctive features needed to predict such links [26, 23].
Furthermore, LP is a Positive-Unlabeled (PU) learning task; a missing edge represents epistemic uncertainty rather than a definite negative. While logic-based methods have been proposed, they often lack differentiability. By integrating fuzzy logic into the neural pipeline, DLS provides a gradient-friendly mechanism to gate this uncertainty, explicitly modeling the “degree of truth” for edge existence, similar to approaches seen in few-shot learning [20].








3 Methodology



In this section, we formulate the link prediction problem and present DLS (Dual Logic-SAGE), a residual learning framework designed to mitigate the over-smoothing and heterophily bottlenecks identified in Sections 1 and 2. Unlike conventional ensembles that process features in parallel, DLS employs a Sequential Residual Refinement strategy. This approach allows the model to progressively enrich the node embeddings: first by capturing local topology via GraphSAGE, then by injecting chaotic non-linearity, and finally by applying fuzzy logic smoothing.




3.1 Problem Formulation



Let  \mathcal{G}=(\mathcal{V},\mathcal{E})  be an undirected graph with  N=|\mathcal{V}|  nodes and a feature matrix  X\in\mathbb{R}^{N\times F} , where each row  x_{i}  represents the attribute vector of node  i . The task of Link Prediction is to learn a scoring function  \psi:\mathcal{V}\times\mathcal{V}\rightarrow[0,1]  that estimates the probability  P(A_{uv}=1|X,\mathcal{E}_{obs})  for a candidate pair  (u,v) , where  \mathcal{E}_{obs}  is the set of observed edges.




Standard GNNs estimate this via embeddings  Z  such that  \psi(u,v)=\sigma(z_{u}^{T}z_{v}) . However, deep GNNs minimize the Dirichlet energy of the graph signal, causing  z_{u}\approx z_{v}  for local neighbors regardless of their true affinity [14]. To resolve this, DLS redefines the embedding  Z  not as a static projection, but as a dynamic composite of three forces: structural topology, chaotic expansion, and fuzzy logic gating.






3.2 Phase 1: Dual-Channel Feature Projection



Before feeding data into the neural network (the message-passing phase), we construct two auxiliary views of the latent space derived from the raw node features  X . These engineered features are crucial to capture dynamics that static topology of the network cannot reveal.




3.2.1 Chaotic Dynamics Channel ( X_{c} ): Manifold Expansion



To counter the low-pass filtering effect of GNNs, we require a mechanism to re-inject high-frequency variations. We turn to Chaos Theory, specifically the concept of “sensitivity to initial conditions.” In dynamical systems, chaotic maps ensure that two points initially close in phase space diverge exponentially over time [11].




We employ the Logistic Map, a classic example of complex dynamical behavior arising from simple non-linear equations. The chaotic feature matrix  X_{c}  is generated by mapping the normalized raw features  \hat{X}  into a chaotic regime:







	
 X_{c}=r\cdot\hat{X}\odot(1-\hat{X}) 	
	
(1)	





where  \odot  denotes the Hadamard product and  r  is the control parameter. The  r  parameter guarantees that the system operates in the chaotic domain (positive Lyapunov exponent  \lambda>0 ). This transformation acts as a Manifold Expansion operator. If two nodes  u  and  v  have features that are dangerously similar (leading to potential over-smoothing later), the chaotic map amplifies their minute differences. This effectively “stretches” the feature space, ensuring that distinct entities remain distinguishable even after aggregation, addressing the indistinguishability crisis [15].






3.2.2 Fuzzy Logic Channel ( X_{f} ): Uncertainty Modeling



While chaos improves distinguishability, it inherently introduces aleatoric uncertainty (noise). To manage this, we project features into a fuzzy logic domain using a soft-membership function. We utilize the hyperbolic tangent as a continuous, differentiable approximation of a fuzzy set membership degree:







	
 X_{f}=\tanh(\alpha\cdot X) 	
	
(2)	





where  \alpha  is a learnable scaling factor controlling the slope of the fuzziness. In fuzzy set theory, values close to 0 represent maximum uncertainty (neither true nor false), while values approaching  \pm 1  represent high confidence. This channel ( X_{f} ) acts as a Semantic Filter. By pushing w
  - rev_ev_be7b89b7d03d3e8311b5e6a9 · wrk_7c993bdc832988fc671d367e · parsed_bcaa319a8afe7cfac3069cb0 [16000, 24000): eak signals towards 0 and saturating strong signals, it creates a robust mask that can later gate the chaotic perturbations, ensuring that only statistically significant variations influence the final prediction [20].








3.3 Phase 2: Sequential Residual Architecture



The core innovation of DLS is its strictly sequential processing pipeline. The architecture integrates the channels defined in Phase 1 via a cascaded residual pipeline. Crucially, the auxiliary features  X_{c}  and  X_{f}  are not concatenated to the input; instead, they are projected via learned adapters and injected into the hidden layers to refine the structural embeddings. The complete architecture is illustrated in Figure 1.



 Refer to caption 
Figure 1: The proposed DLS architecture. The framework consists of a GraphSAGE backbone augmented by two residual streams: a Chaotic Injection path for feature expansion and a Fuzzy Logic path for noise gating. The final embedding  Z  integrates structural, chaotic, and fuzzy information sequentially.


The propagation process consists of the following sequential steps:




3.3.1 Step 1: Structural Encoding (Backbone)



The primary stream uses a standard GraphSAGE encoder to capture local homophily and structural topology. Given the input  X  and edge list  E , the base embedding  H_{base}\in\mathbb{R}^{N\times d}  is computed as:




	
 H_{base}=\text{LayerNorm}(\text{ReLU}(\text{SAGEConv}(X,E))) 	
	
(3)	


At this stage,  H_{base}  captures the general community structure but suffers from the standard over-smoothing limitations inherent in aggregation.






3.3.2 Step 2: Chaotic Residual Injection



To restore high-frequency details, we inject the chaotic signal  X_{c} . Crucially, this is done via a Multi-Layer Perceptron (MLP) adapter ( W_{c} ) that acts on  X_{c}  and adds the result to the existing stream as a residual term:




	
 H_{chaos}=\text{LayerNorm}\left(H_{base}\oplus\text{MLP}_{chaos}(X_{c})\right) 	
	
(4)	


This operation effectively perturbs the smoothed embeddings. If two nodes  u,v  have  h_{u}\approx h_{v}  (indistinguishable) but distinct chaotic states, this layer forces their representations apart. The residual addition  \oplus  ensures that the topological information ( H_{base} ) is not lost but rather sharpened.






3.3.3 Step 3: Fuzzy Logic Refinement



Finally, the embedding is refined using the fuzzy features  X_{f} . This step mimics a logic gate, smoothing out the chaotic noise introduced in the previous step and preparing the features for classification:




	
 Z=\text{LayerNorm}\left(H_{chaos}\oplus\text{MLP}_{fuzzy}(X_{f})\right) 	
	
(5)	


This final embedding  Z  represents a structurally sound representation that is both high-resolution (via Chaos) and noise-robust (via Fuzzy Logic). The use of LayerNorm after each residual addition is critical for maintaining numerical stability and preventing gradient explosion.








3.4 Link Prediction Decoder



Once the final node embeddings  Z  are generated, the probability of a link existing between node  u  and node  v  is calculated. We employ the Hadamard product (element-wise multiplication) to capture the interaction between node pairs, followed by a decoding MLP which effectively captures the logical conjunction of the refined features:







	
 P(A_{uv}=1|Z)=\sigma\left(\text{MLP}_{dec}(Z_{u}\odot Z_{v})\right) 	
	
(6)	





This structure ensures that the prediction relies on the intersection of features refined by both chaos and fuzzy logic.






3.5 Training and Complexity



The model is trained end-to-end using Binary Cross Entropy (BCE) loss on the predicted edge probabilities. The complete training procedure, including the pre-processing of features and the sequential forward pass, highlights the efficiency of the DLS model.




Complexity Analysis: The DLS architecture is highly efficient. The Chaos and Fuzzy injections (Phase 1) are  \mathcal{O}(N)  node-wise operations. The dominant cost remains the SAGE aggregation  \mathcal{O}(|\mathcal{E}|) . Thus, DLS maintains linear scalability  \mathcal{O}(|\mathcal{E}|+N) , making it significantly faster than subgraph-based methods like SEAL or NCN which scale with the number of target links.








4 Experiments and Results



In this section, we present a comprehensive empirical evaluation of the proposed DLS framework. To validate the model, we subject the model to a rigorous testing protocol across diverse benchmark datasets, comparing its efficacy against leading state-of-the-art baselines in terms of predictive accuracy, computational scalability, and parameter sensitivity. Furthermore, we conduct an ablation study to dissect the individual contributions of the chaotic injection and fuzzy regularization mechanisms, empirically verifying their synergistic impact on the model’s overall predictive capability. To ensure consistent reproducibility across all reported metrics, all computational experiments were executed within an environment powered by an NVIDIA Tesla T4 GPU.




4.1 Experimental Setup



4.1.1 Datasets



To rigorously evaluate the generalization capability and robustness of the DLS architecture, we selected four benchmark datasets that span a wide spectrum of topological characteristics, ranging from homophilic citation networks to highly heterophilic web graphs.


1. 

Cora [16]: A canonical homophilic citation network where edges signify academic references, typically exhibiting high feature smoothing.




2. 

Squirrel and Chameleon [12]: Wikipedia page networks characterized by high heterophily, where linked nodes frequently possess dissimilar feature vectors, posing a challenge for standard smoothing-based GNNs.




3. 

Actor [18]: A movie-actor co-occurrence network renowned for its low clustering coefficient and complex structural dependencies, serving as a stress test for structural learning.





This diverse selection ensures that our evaluation moves beyond simple assortative mixing scenarios, testing the model’s efficacy in disassortative environments where traditional message passing often falters.






4.1.2 Baseline Methods



We benchmark DLS against a suite of state-of-the-art (SOTA) link prediction methodologies, categorizing them into structure-learning and efficient subgraph-sketching approaches:


1. 

Neo-GNN [24]: A structural augmentation method that aggregates adjacency matrix powers to capture neighborhood overlap, mitigating standard over-smoothing.




2. 

BUDDY [1]: A scalable framework utilizing subgraph sketching and pre-computed structural hashes (RA/AA) to approximate link likelihoods without expensive subgraph extraction.




3. 

ELPH [2]: The precursor to BUDDY, employing a simplified hashing mechanism to propagate structural heuristics.




4. 

NCNC [19]: A Neural Common Neighbor approach integrated with completion mechanisms to explicitly model and recover missing links during the training phase.












4.2 Computational Complexity Analysis



A pivotal advantage of the DLS architecture lies in its linear scalability, contrasting sharply with the computational bottlenecks inherent in subgraph-based or completion-based baselines. Table 1 provides a theoretical complexity analysis.




Let  |V|  denote the number of nodes,  |E|  the number of edges,  d_{avg}  the average node degree, and  F  the feature dimension.




Table 1: Theoretical Time Complexity Comparison. DLS maintains linear complexity similar to standard GNNs, avoiding the high pre-processing costs of subgraph sketching (BUDDY) or completion (NCNC).




Model	
Pre-processing	
Training/Inference	
Space Complexity	
Scalability	




Neo-GNN [24]	
 \mathcal{O}(|E|) 	
 \mathcal{O}(L|E|F+|V|F^{2}) 	
 \mathcal{O}(|V|F+|E|) 	
High	


ELPH [2]	
 \mathcal{O}(|E|) 	
 \mathcal{O}(|E|_{sub}\cdot B) 	
 \mathcal{O}(|V|F) 	
Medium	


BUDDY [1]	
 \mathcal{O}(|V|\cdot d_{max}^{2}) 	
 \mathcal{O}(B\cdot F_{struct}) 	
 \mathcal{O}(|V|F+|E|_{sketch}) 	
Low/Medium	


NCNC [19]	
  - rev_ev_467f892cfc37e51a54fc9120 · wrk_7c993bdc832988fc671d367e · parsed_bcaa319a8afe7cfac3069cb0 [24000, 32000): 
-	
 \mathcal{O}(|E|F+|V|F^{2}+|E|^{2}_{complete}) 	
 \mathcal{O}(|V|F+|V|^{2}_{overlap}) 	
Low	


DLS (Ours)	
 \mathcal{O}(|V|) 	
 \mathcal{O}(L|E|F+|V|F^{2}) 	
 \mathcal{O}(|V|F+|E|) 	
Very High	







Analysis:


1. 

Pre-processing Efficiency: Unlike BUDDY, which necessitates computationally intensive pre-computation of subgraph sketches (often scaling quadratically with degree for structural features like RA/AA), DLS requires only a single linear pass  \mathcal{O}(|V|)  to generate the chaotic and fuzzy auxiliary features ( X_{c},X_{f} ).




2. 

Training Latency: DLS introduces negligible overhead to the training loop. Unlike NCNC, which relies on neighbor completion (involving potentially dense matrix operations), DLS employs lightweight element-wise MLP injections. The complexity remains dominated by the sparse matrix multiplication in the Base Encoder ( \mathcal{O}(|E|F) ), ensuring strictly linear scalability relative to graph size.




3. 

Memory Constraints: By circumventing the storage requirements of subgraph sketches or completed adjacency matrices, DLS effectively mitigates Out-Of-Memory (OOM) errors on large-scale graphs, a limitation frequently observed with NCNC and BUDDY in resource-constrained environments.










4.3 Hyperparameter Sensitivity Analysis



To ascertain the optimal configuration for DLS, we performed a comprehensive sensitivity analysis using the Squirrel dataset as the representative benchmark. This choice was motivated by its high heterophily and structural complexity, which serve as a rigorous stress test for the model’s dynamic components. The optimal parameters identified were subsequently fixed across all datasets to evaluate zero-shot generalization without dataset-specific tuning. We employed a standard grid search protocol. The hyperparameter landscape is visualized in Figure 2.



 Refer to caption 
Figure 2: Hyperparameter sensitivity analysis on the Squirrel dataset. The optimal configurations are marked with a star ( \star ). (a) Hidden Dimension ( d ), (b) Dropout Rate ( p ), (c) Chaos Rate ( r ), (d) Fuzzy Scaling ( \alpha ), (e) Learning Rate ( lr ), and (f) Model Depth ( L ).


4.3.1 Impact of Structural Parameters ( d,L )



As depicted in Fig. 2(a), DLS exhibits consistent parameter efficiency, achieving peak performance (95.14%) with a compact hidden dimension of  d=32 . Notably, increasing dimensionality to 128 or 256 degrades performance. This counter-intuitive finding suggests that the chaotic injection mechanism successfully enriches the feature space with high-frequency details, allowing for high expressivity without the need for high-dimensional latent spaces, thereby mitigating the curse of dimensionality.
Regarding model depth, Fig. 2(f) confirms that a shallow architecture ( L=2 ) outperforms deeper variants (95.33%). This aligns with theoretical expectations for heterophilous graphs, where long-range message passing tends to aggregate noise rather than signal, exacerbating the over-smoothing problem discussed in Section 1 [14].






4.3.2 Regularization and Optimization ( p,lr )



Figure 2(b) underscores the necessity of robust regularization. A relatively high dropout rate of  p=0.5  yields optimal results (95.36%), confirming that regularization is essential to prevent the model from overfitting to the stochastic "deterministic noise" introduced by the chaos module [17].
In terms of optimization dynamics, Fig. 2(e) indicates that a learning rate of  lr=0.05  strikes the best balance between convergence speed and stability (95.04%). Lower rates result in sluggish convergence, while higher rates induce oscillation around local minima.






4.3.3 Analysis of Dynamic Control Parameters ( r,\alpha )



The sensitivity profiles of the core dynamic components, shown in Figs. 2(c) and (d), empirically validate our theoretical premises:





1. 

Chaos Rate ( r ): Figure 2(c) demonstrates that performance improves as the system approaches the chaotic regime. The performance peaks at  r=3.9  (95.35%). In dynamical systems theory, this value corresponds to the "edge of chaos", where the Logistic Map exhibits maximum entropy and complexity without devolving into pure white noise [11]. At  r=3.99 , the dynamics become excessively unpredictable, leading to a slight degradation in predictive accuracy.




2. 

Fuzzy Scaling ( \alpha ): The fuzzy scaling parameter governs the steepness of the hyperbolic membership function. As seen in Fig. 2(d), a sharper decision boundary ( \alpha=3.0 ) significantly outperforms the standard scaling ( \alpha=1.0 ), achieving an AUC of 95.38%. This indicates that for link prediction, enforcing a distinct separation—effectively a soft-thresholding mechanism—between connected and disconnected fuzzy sets is crucial for filtering aleatoric uncertainty.








Based on this analysis, the configuration  \{d=32,p=0.5,r=3.9,\alpha=3.0,lr=0.05,L=2\}  is adopted as the default setting for all subsequent comparative experiments.








4.4 Comparative Performance Evaluation



To rigorously evaluate the effectiveness of DLS, we benchmarked it against four advanced state-of-the-art baselines across four datasets representing both homophilous (Cora) and heterophilous (Squirrel, Chameleon, Actor) structures. The experimental setup strictly followed the protocol defined in Section 4.1: we reported the average Test AUC and standard deviation over 5 independent random seeds ( seeds\in\{42,1,123,0,2026\} ). To prevent data leakage, a strict temporal split was enforced where test edges were entirely excluded from the message-passing aggregations. Table 2 summarizes the comparative results.




Table 2: Comparative performance (Test AUC in %) on homophilous (Cora) and heterophilous (Squirrel, Chameleon, Actor) datasets. Results are reported as Mean  \pm  Std over 5 seeds. The best performance is bolded, and the second best is underlined. OOM indicates Out-Of-Memory error on a standard 16GB GPU.




Model	
Cora	
Squirrel	
Chameleon	
Actor	




Neo-GNN	
96.45  \pm  0.40	
94.42  \pm  0.48	
96.91  \pm  0.21	
86.34  \pm  0.39	


ELPH	
98.35  \pm  0.15	
96.02  \pm  0.34	
98.28  \pm  0.09	
86.34  \pm  0.25	


BUDDY	
90.70  \pm  6.63	
OOM	
94.53  \pm  2.88	
87.68  \pm  0.44	


NCNC	
99.55  \pm  0.12	
97.09  \pm  0.53	
99.16  \pm  0.13	
89.73  \pm  0.74	


DLS (Ours)	
99.78  \pm  0.03	
97.99  \pm  0.38	
99.59  \pm  0.06	
98.10  \pm  0.52	







4.4.1 Analysis of Heterophilous Graphs (Actor, Squirrel, Chameleon)



The most prominent efficacy advantage of DLS is observed in heterophilous datasets, where connected nodes often exhibit dissimilar features.


1. 

Limitations of Structural Heuristics: Baselines like BUDDY and ELPH rely heavily on structural overlap (e.g., Common Neighbors) to predict links. On the Actor dataset, which is highly sparse and disassortative, this assumption breaks down, limiting their performance ceiling to  \approx 87\% .




2. 

The Chaotic Advantage: DLS achieves a remarkable 98.10% AUC on Actor, outperforming the nearest competitor (NCNC) by over 8%. This validates our core hypothesis: in the absence of explicit structural patterns, the Chaos Injection ( r=3.9 ) acts as a high-frequency filter. By projecting features into a chaotic regime, DLS recovers subtle signal variations that are typically smoothed out by standard aggregation, effectively enabling the learning of a complex decision boundary purely from feature dynamics rather than topology [15].




3. 

Operational Efficiency: It is noteworthy that BUDDY failed to execute on the Squirrel dataset due to memory exhaustion (OOM) caused by its pre-computation of structural hashes. In contrast, DLS, with its linear complexity  \mathcal{O}(|E|) , handled the dataset efficiently while achieving state-of-the-art results.










4.4.2 Analysis of Homophilous Graphs (Cora)



On the standard Cora benchmark, structural methods typically dominate due to the strong correlation between network topology a
  - rev_ev_f6d7e1efcaf4f85de1062f1f · wrk_7c993bdc832988fc671d367e · parsed_bcaa319a8afe7cfac3069cb0 [32000, 40000): nd edge existence. However, DLS remains superior (99.78%).
While Chaos increases distinguishability, it can inherently introduce aleatoric noise. The superior performance on Cora is attributed to the Fuzzy Adaptation module, which functions as a soft-gating mechanism. It refines the chaotic signals, suppressing noise while preserving valid feature interactions. The extremely low standard deviation ( \pm 0.03 ) confirms that the Fuzzy component stabilizes the learning trajectory, establishing DLS as a robust "universal" predictor for both assortative and disassortative mixing patterns.






4.4.3 Holistic Robustness Analysis



While Table 2 details the numerical margins, Figure 3 provides a holistic visualization of model robustness across the dataset spectrum. In this radar chart, the axes represent different datasets, and the enclosed area signifies the model’s generalization capability.



 Refer to caption 
Figure 3: Radar chart illustrating the multidimensional performance of DLS compared to top baselines. DLS (red area) exhibits the largest and most consistent coverage, indicating superior generalization across both homophilous (Cora) and heterophilous (Actor, Squirrel) environments, whereas baselines like Neo-GNN and ELPH show significant contractions (performance drops) along the Actor axis.


As observed, DLS maintains a near-perfect envelope (outermost boundary) across all axes. In contrast, structural baselines like ELPH and Neo-GNN exhibit a "collapsed" shape towards the Actor axis, highlighting their vulnerability to structural sparsity. This geometric dominance confirms that the dual-logic injection mechanism successfully bridges the gap between homophily and heterophily without requiring dataset-specific architecture tuning.








4.5 Ablation Study and Component Analysis



To disentangle the contributions of the proposed Chaotic Dynamics and Fuzzy Logic modules, we conducted a rigorous ablation study. The core hypothesis of DLS is that graph representation learning requires a dual mechanism: expansion to separate indistinguishable nodes (via Chaos) and stabilization to manage the resulting uncertainty (via Fuzzy Logic). To validate this, we evaluated four distinct architectural variants:


1. 

Base (GraphSAGE): The vanilla backbone without any auxiliary injections.




2. 

w/o Fuzzy (Chaos Only): DLS with only the Logistic Map injection ( r=3.9 ). This tests the model’s ability to create high-frequency feature separation.




3. 

w/o Chaos (Fuzzy Only): DLS with only the Fuzzy Tanh transformation ( \alpha=3.0 ). This tests the model’s capacity for noise filtering.




4. 

DLS-Optimal (Full): The complete architecture combining both modules via the cascaded residual design.








4.5.1 Quantitative Performance



Table 3 summarizes the performance impact of removing each component. It is evident that the full DLS architecture consistently surpasses the baseline across all datasets, exhibiting performance increments spanning from  +0.43\%  on homophilous graphs to a substantial  +2.18\%  on heterophilous ones. The statistical significance of these improvements was verified using a paired T-Test ( p<0.05 ).




Table 3: Ablation study results (Mean Test AUC %). The "Impact" column denotes the absolute performance gain of the Full DLS model over the Base baseline. Statistical significance is denoted by ∗ ( p<0.05 ) and ∗∗ ( p<0.01 ).




Dataset	
Base (Raw)	
w/o Fuzzy	
w/o Chaos	
DLS (Full)	
Impact	




Actor	
93.17	
93.92	
94.80∗	
95.35∗∗	
+2.18%	


Squirrel	
96.11	
96.26	
97.64∗∗	
97.47∗∗	
+1.36%	


Cora	
98.72	
98.98	
99.16∗∗	
99.15∗	
+0.43%	


Citeseer	
98.76	
98.89	
99.19∗	
99.32∗∗	
+0.56%	









4.5.2 Mechanism Analysis: Why DLS Works?



To understand the internal dynamics, we analyze the specific contributions of each module in relation to graph properties. Figure 4 visualizes the performance lift of each variant relative to the baseline.




1. Chaos as a Heterophily Driver:
The indispensability of Chaotic dynamics is most pronounced in the Actor dataset, which is characterized by high heterophily. As shown in Table 3, the Base model exhibits performance degradation (93.17%) attributed to the over-smoothing of dissimilar neighbors. While the Fuzzy module alone provides some improvement, the inclusion of Chaos in the full model elevates the predictive accuracy to a maximum of 95.35%. This validates our hypothesis that chaotic maps, by introducing sensitivity to initial conditions, facilitate the de-contraction of the embedding space by introducing ergodic variations [15].




2. Fuzzy Logic as a Noise Stabilizer:
Conversely, the Fuzzy module exhibits dominance in denser graphs such as Squirrel. Notably, the "w/o Chaos" variant (Fuzzy Only) yields exceptional performance (97.64%), marginally surpassing the complete framework. This phenomenon suggests that in dense topologies, the primary obstruction is aleatoric uncertainty (stochastic edge noise). Consequently, the Fuzzy module functions effectively as a soft-gating mechanism, suppressing noise and sharpening the decision boundary [20].
This suggests that in dense networks, the primary challenge is aleatoric uncertainty (random noise in edges). The Fuzzy module effectively acts as a soft-gating mechanism, suppressing noise and sharpening the decision boundary [20].



 Refer to caption 
Figure 4: Component impact analysis. The full DLS model (red bars) provides the most robust performance across diverse graph types. Note how ’Chaos Only’ aids in Actor (Heterophily), while ’Fuzzy Only’ is crucial for Squirrel (Dense/Noisy).




4.5.3 Synergy and Robustness



The most critical finding is the robustness of the full DLS model. While "Fuzzy Only" demonstrates robustness on Squirrel and "Chaos Only" helps on Actor, neither constitutes a universally optimal solution. The Full DLS model, however, consistently secures either the premier or proximal secondary position across all scenarios. This confirms that the cascaded residual design allows the network to adaptively leverage the necessary dynamic—using Chaos for discrimination and Fuzzy for stabilization—without requiring manual architectural tuning for each dataset.










5 Conclusion and Future Directions



This study revisited the inherent limitations of Message Passing Neural Networks in link prediction tasks, specifically targeting the degradation of feature discriminability in heterophilous and sparse environments. We demonstrated that the conventional approach of recursive aggregation acts as a rigorous low-pass filter, inadvertently suppressing the high-frequency signals required to distinguish between topologically adjacent but semantically distinct nodes. To overcome this, we introduced DLS (Dual Logic-SAGE), a framework that fundamentally reformulates the feature refinement process by sequentially integrating the expansive nature of Chaotic Dynamics with the selective filtering of Fuzzy Logic.




Our empirical findings offer a granular perspective on how non-linear dynamics can augment geometric deep learning. The experimental superiority of DLS on highly heterophilous datasets, such as Actor, validates our core hypothesis: injecting chaotic behavior via the Logistic Map effectively counteracts over-smoothing by expanding the feature manifold, thereby recovering the subtle variations lost during aggregation. However, chaos alone is insufficient due to the introduction of stochastic noise. This necessitated the integration of the fuzzy soft-thresholding mechanism, which our ablation studies confirmed as the critical stabilizer. By treating edge existence as a degree of membership rather than a binary state, the fuzzy module successfully filtered aleatoric uncertainty, allowing the model to maintain high precision on dense, noisy graphs like Squirrel without sacrificing sensitivity.




Despite these advancements, the current iteration of DLS relies on a fixed chaos control parameter, which assumes a unifor
  - rev_ev_2e157496f34236336ca0f932 · wrk_7c993bdc832988fc671d367e · parsed_bcaa319a8afe7cfac3069cb0 [40000, 47273): m requirement for non-linearity across the entire graph. A natural progression for this research lies in the development of Adaptive Dynamical GNNs, where the chaos rate is transformed from a hyperparameter into a learnable, node-specific variable. Such an extension would allow the neural network to autonomously regulate the intensity of manifold expansion based on local graph entropy. Furthermore, extending this dual-logic framework to continuous-time dynamic graphs presents a promising frontier, leveraging the temporal properties of chaotic maps to predict interactions in evolving networks with greater fidelity.






Declaration of generative AI and AI-assisted technologies



During the preparation of this work, the author(s) used ChatGPT to improve readability and language. The content was reviewed and edited, and the author(s) take full responsibility for the publication.






References



[1]
B. P. Chamberlain, S. Shirobokov, E. Rossi, F. Frasca, T. Markovich, N. Hammerla, M. M. Bronstein, and M. Hansmire (2023)

Graph neural networks for link prediction with subgraph sketching.

In ICLR,

Cited by: §2.2,
item 2,
Table 1.


[2]
B. P. Chamberlain, S. Shirobokov, E. Rossi, F. Frasca, T. Markovich, N. Hammerla, M. M. Bronstein, and M. Hansmire (2022)

Graph neural networks for link prediction with subgraph sketching.

External Links: 2209.15486,
Link

Cited by: item 3,
Table 1.


[3]
A. Grover and J. Leskovec (2016)

Node2vec: scalable feature learning for networks.

In Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining,

KDD ’16, New York, NY, USA, pp. 855–864.

External Links: ISBN 9781450342322,
Link,
Document

Cited by: §1,
§2.1.


[4]
W. L. Hamilton, R. Ying, and J. Leskovec (2017)

Inductive representation learning on large graphs.

In Proceedings of the 31st International Conference on Neural Information Processing Systems,

NIPS’17, Red Hook, NY, USA, pp. 1025–1035.

Cited by: §2.1,
§2.2.


[5]
R. Karami, S. M. Vahidipour, and A. Rezvanian (2025)

SEAL+: a subgraph-enhanced framework for link prediction with graph neural networks.

Journal of Industrial Information Integration 44, pp. 100802.

External Links: ISSN 2452-414X,
Document,
Link

Cited by: §1.


[6]
M. M. Keikha, M. Rahgozar, and M. Asadpour (2018)

Community aware random walk for network embedding.

Knowledge-Based Systems 148, pp. 47–54.

Cited by: §1,
§2.1.


[7]
M. M. Keikha, M. Rahgozar, and M. Asadpour (2021)

DeepLink: a novel link prediction framework based on deep learning.

Journal of Information Science 47 (5), pp. 642–657.

External Links: Document,
Link

Cited by: §1.


[8]
G. Li, Z. Pan, F. Cai, W. Chen, and L. Cheng (2025)

A structure-feature dynamic decoupling gnn architecture for link prediction.

Knowledge-Based Systems 324, pp. 113883.

External Links: ISSN 0950-7051,
Document,
Link

Cited by: §1.


[9]
J. Liang, C. Pu, X. Shu, Y. Xia, and C. Xia (2025)

Line graph neural networks for link weight prediction.

Physica A: Statistical Mechanics and its Applications 661, pp. 130406.

External Links: ISSN 0378-4371,
Document,
Link

Cited by: §1.


[10]
Y. Mao, Y. Hao, X. Cao, Y. Gao, C. Yao, and X. Lin (2025)

Boosting gnn-based link prediction via pu-auc optimization.

IEEE Transactions on Knowledge and Data Engineering 37 (4), pp. 1635–1649.

External Links: Document

Cited by: §1.


[11]
R. M. May (1976)

Simple mathematical models with very complicated dynamics.

Nature 261 (5560), pp. 459–467.

Cited by: §3.2.1,
item 1.


[12]
H. Pei, B. Wei, K. C. Chang, Y. Lei, and B. Yang (2020)

Geom-gcn: geometric graph convolutional networks.

In 8th International Conference on Learning Representations, ICLR 2020, Addis Ababa, Ethiopia, April 26-30, 2020,

External Links: Link

Cited by: item 2.


[13]
B. Perozzi, R. Al-Rfou, and S. Skiena (2014)

DeepWalk: online learning of social representations.

In Proceedings of the 20th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining,

KDD ’14, New York, NY, USA, pp. 701–710.

External Links: ISBN 9781450329569,
Link,
Document

Cited by: §1,
§2.1.


[14]
T. K. Rusch, M. M. Bronstein, and S. Mishra (2023)

A survey on oversmoothing in graph neural networks.

arXiv preprint arXiv:2303.10993.

Cited by: §1,
§2.3,
§3.1,
§4.3.1.


[15]
T. K. Rusch, B. P. Chamberlain, M. W. Mahoney, M. M. Bronstein, and S. Mishra (2023)

Gradient gating for deep multi-rate learning on graphs.

External Links: 2210.00513,
Link

Cited by: §2.3,
§3.2.1,
item 2,
§4.5.2.


[16]
P. Sen, G. Namata, M. Bilgic, L. Getoor, B. Galligher, and T. Eliassi-Rad (2008)

Collective classification in network data.

AI magazine 2929 (3), pp. 93–106.

External Links: Document

Cited by: item 1.


[17]
N. Srivastava, G. Hinton, A. Krizhevsky, I. Sutskever, and R. Salakhutdinov (2014)

Dropout: a simple way to prevent neural networks from overfitting.

The Journal of Machine Learning Research 15 (1), pp. 1929–1958.

Cited by: §4.3.2.


[18]
J. Tang, J. Sun, C. Wang, and Z. Yang (2009)

Social influence analysis in large-scale networks.

In Proceedings of the 15th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining,

KDD ’09, New York, NY, USA, pp. 807–816.

External Links: ISBN 9781605584959,
Link,
Document

Cited by: item 3.


[19]
X. Wang, H. Yang, and M. Zhang (2024)

Neural common neighbor with completion for link prediction.

In International Conference on Representation Learning,  B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun (Eds.),

Vol. 2024, pp. 14573–14589.

External Links: Link

Cited by: §2.1,
§2.2,
item 4,
Table 1.


[20]
T. Wei, J. Hou, and R. Feng (2020)

Fuzzy graph neural network for few-shot learning.

2020 International Joint Conference on Neural Networks (IJCNN), pp. 1–8.

External Links: Link

Cited by: §1,
§2.4,
§3.2.2,
§4.5.2.


[21]
J. Wu, H. Du, H. Xu, X. Li, C. Gao, and Z. Wang (2025)

Search to integrate multi-level heuristics with graph neural networks for multi-relational link prediction.

Neurocomputing 649, pp. 130776.

External Links: ISSN 0925-2312,
Document,
Link

Cited by: §1.


[22]
Z. Wu, S. Pan, F. Chen, G. Long, C. Zhang, and P. S. Yu (2021)

A comprehensive survey on graph neural networks.

IEEE Transactions on Neural Networks and Learning Systems 32 (1), pp. 4–24.

External Links: Document

Cited by: §1.


[23]
Y. Yan, M. Hashemi, K. Swersky, Y. Yang, and D. Koutra (2021)

Two Sides of the Same Coin: Heterophily and Oversmoothing in Graph Convolutional Neural Networks.

pp. arXiv:2102.06462.

External Links: Document,
2102.06462

Cited by: §2.4.


[24]
S. Yun, M. Jeong, R. Kim, J. Kang, and H. J. Kim (2019)

Graph transformer networks.

In Advances in Neural Information Processing Systems,

pp. 11960–11970.

Cited by: §1,
item 1,
Table 1.


[25]
S. Yun, S. Jeong, R. Kim, J. Kang, and H. J. Kim (2021)

Neo-gnns: neighborhood overlap-aware graph neural networks for link prediction.

In Advances in Neural Information Processing Systems (NeurIPS),

Vol. 34, pp. 13683–13694.

Cited by: §2.2.


[26]
X. Zheng, Y. Wang, Y. Liu, M. Li, M. Zhang, D. Jin, P. S. Yu, and S. Pan (2024)

Graph neural networks for graphs with heterophily: a survey.

External Links: 2202.07082,
Link

Cited by: item 2,
§1,
§2.4.






  - rev_ev_c3674a40d586611c330c6c8d · wrk_d6f3bacd106d5434ce18e99d · abs_599e5b44c8cacfb38d243e76 [0, 1642): Modern recommender systems produce predictions that users cannot interrogate. The two dominant improvements, collaborative filtering and LLM-based reasoning, each fall short: collaborative filtering captures behavioural signals but offers no reasoning, while large language models (LLMs) generate fluent explanations but hallucinate and are poorly grounded in a user's history. We present X-KGRank, a knowledge graph retrieval augmented framework that unifies structural collaborative filtering with LLM-based explanation. From the MovieLens-1M dataset (6,040 users, 3,704 items, 988,129 interactions) we construct a heterogeneous knowledge graph of 9,762 nodes and 999,264 edges spanning three relation types (RATED, HAS_GENRE, and CO_RATED) persisted in Neo4j. We train a LightGCN ranker with content-aware SBERT initialization and a rating weighted BPR objective, and apply a popularity selective routing strategy that grounds long-tail items (1,855 of 3,704) in knowledge-graph paths while serving popular items from pre-trained knowledge, reducing KG-augmented generations by roughly 50%. On the MovieLens-1M test set under a 99-sample protocol, X-KGRank achieves NDCG@10 = 0.2956 and Recall@10 = 0.5371, improving over a strong popularity baseline by 17.1% on both metrics, by 15.6% on NDCG@20 (0.3449 vs. 0.2983), and by 14.6% on MRR (0.2435 vs. 0.2124). Across three LLM backbones evaluated on 16 cases, a 1.5-billion-parameter model (Qwen2.5-1.5B) matches a 7-billion-parameter model (Mistral-7B) on heuristic explanation quality (0.97 vs. 0.94), yet qualitative analysis shows the smaller model is more prone to factual fabrication.
  - rev_ev_df2da92e0d4b770da4900b97 · wrk_08b6e46977a38e1cb12f56f7 · abs_1535a39001aee4f45304cfc7 [0, 1544): Graph Neural Networks (GNNs) have shown impressive performance in diverse tasks such as social network analysis and recommendation systems. However, scaling their training to billion-edge graphs is hindered by the memory wall: GPU memory capacity falls short of the massive storage requirements for node features and topology. Sampling-based GNN training frameworks mitigate this by streaming subgraphs from CPU to GPU, but they incur prohibitive PCIe data transfers and non-coalesced memory accesses, resulting in bandwidth underutilization and low compute efficiency. We propose GARDEN, a GPU-accelerated sampling-based system that co-designs caching, sampling, and batching to eliminate these bottlenecks. GARDEN introduces three key innovations: (1) an Adaptive High-Fidelity Cache Allocator (AHFCA) that combines offline reuse profiling and online hotness tracking to dynamically cache features and adjacency lists within a fixed GPU memory budget, avoiding static allocation waste; (2) a Grouping-based Parallel Sampler that reorders stochastic neighborhood accesses(GPS) to maximize warp occupancy and hide latency on power-law graphs; and (3) a Super-batch Degree Classifier(SDC) that fuses mini-batches into degree-homogeneous groups, enabling cache-friendly coalesced transfers and high GPU utilization. Evaluations on real-world billion-scale graphs demonstrate that GARDEN achieves 4.54x, 1.27x, and 2.97x end-to-end training speedups over DGL-UVA, DUCATI, and FastGL, respectively, while maintaining model convergence and accuracy.

### NP-2 · 评审所需材料不足，尚不能作出新颖性判断

提出跨传播层的嵌入组合机制：将用户或物品在第 0 层至第 K 层得到的嵌入按层权重求和，作为最终表示用于预测。

**Reviewer 裁定：** 评审所需材料不足，尚不能作出新颖性判断  
**裁定理由：** —  
**置信度：** —  
**报告摘要：** 本次查新未得到有效证据。  
**未完成原因：** 评审所需材料不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - 无

**原文核验证据：**
  - 无

### NP-3 · 文献比较评审预算已耗尽，尚不能作出新颖性判断

通过对 NGCF 进行受控消融实验，验证特征变换与非线性激活对协同过滤效果没有正向贡献，并发现移除这些操作可改善模型表现。

**Reviewer 裁定：** 文献比较评审预算已耗尽，尚不能作出新颖性判断  
**裁定理由：** 现有保留卡片中，LightGCN 摘要提供了有限的相关经验结论：特征变换与非线性激活被报告为贡献有限、增加训练难度并降低推荐表现；但摘要未核实目标所述在 NGCF 上分别移除两种操作及同时移除的受控消融，也未确认以训练损失和测试推荐准确率变化进行分析。其余保留文献涉及不同研究主题或不同消融对象，不能据此确认或排除目标组合。因关键实验设置和分析依据尚未核实，无法据现有判断裁定该查新点的新颖性。  
**置信度：** 0.94  
**报告摘要：** LightGCN: Simplifying and Powering Graph Convolution Network for Recommendation 报告特征变换与非线性激活对协同过滤贡献有限，并可能增加训练难度、降低推荐表现；但现有可核实材料未呈现本查新点所述在相同数据划分和评估协议下，分别及同时移除 NGCF 两种操作的具体消融，也未确认以训练损失和测试推荐准确率变化进行分析。其他相关卡片研究对象或消融内容不同，不能补足这些关键细节。因此，现有证据不足以作出新颖性裁定。  
**未完成原因：** 文献比较评审预算已耗尽，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_f3e9474feb667705085c705e：已读摘要可支持有限比较：作者报告特征变换与非线性激活对协同过滤表现贡献有限，并增加训练难度、降低推荐表现；摘要还说明 LightGCN 在相同实验设置下优于 NGCF。但摘要未交代针对 NGCF 分别移除两种操作及同时移除的具体消融设置，也未说明以训练损失和测试推荐准确率变化进行分析的细节，故这些机制仍无法由已读材料确认。
F1：摘要直接报告作者对特征变换和非线性激活作用的经验发现，但没有说明是否在 NGCF 上分别移除两者及同时移除，也未给出相应受控消融条件；因此无法确认该具体消融机制。
F2：摘要提到这些操作增加训练难度、降低推荐表现，并报告 LightGCN 与 NGCF 在相同实验设置下的总体比较；但未说明依据训练损失与测试推荐准确率变化分析这些操作的具体过程，故该分析机制无法确认。 (cards: card_d0675c87db0619e63750785e)
  - wrk_97c2a0d397c1c0820df752c3：已读摘要可用于有限比较：确认 FairFRESH 研究家庭食品推荐，并报告其框架组成及推荐、公平性等评估结果；摘要未提供 NGCF 特征变换或非线性激活的消融设置，也未说明以训练损失和测试准确率分析这些操作的影响，因此相关机制比较仍无法确认。
F1：摘要说明 FairFRESH 学习成员效用、分配食品并执行饮食规则过滤，但未提及 NGCF 或移除特征变换、非线性激活的消融比较；无法确认该特征及其必要实验条件。
F2：摘要报告了 FairFRESH 的 Recall@20 等推荐评估结果及归因分数与组件移除后效用损失的相关性，但未说明训练损失、测试准确率如何用于分析 NGCF 操作对训练难度和推荐效果的影响；该关系无法确认。 (cards: card_d00c172b75fd999e77589ff6)
  - wrk_76d806decafbcdb9cd817b11：已读材料仅为该论文摘要，能够确认其研究招聘场景 AutoML 工具的公平性，并采用 HCI 审查及对八种平台的定量测试；摘要未涉及 NGCF、特征变换或非线性激活的消融设置，也未说明训练损失与测试推荐准确率的比较，因此只能用于确认研究主题和方法范围，不能支持对两个技术特征作实质比较。
F1：摘要说明该文研究招聘 AutoML 工具公平性并采用 HCI 审查和平台测试，但未提及 NGCF 或移除特征变换、非线性激活的消融比较，故无法确认该特征与参考文献的关系。
F2：摘要概述了公平性评估及平台测试，没有说明依据训练损失和测试推荐准确率分析训练难度或推荐效果，因此相关机制无法判断。 (cards: card_89b5f10e41a26903210c008d)
  - wrk_7cec4d33b7044719af964ad8：已读材料包括 Loom 的摘要及部分正文，足以确认其在服装搭配推荐任务中进行了组件消融，并报告了共享锚点样本下的复合搭配分数、硬约束违规率等结果；移除材质兼容、场合过滤和混合嵌入等组件后分数有所上升。材料未涉及 NGCF 的特征变换或非线性激活，也未报告训练损失或测试推荐准确率，因此只能用于比较一般性的推荐系统消融设计与评价，不能确认目标特征中的具体机制。
F1：正文报告 Loom 在相同锚点样本上比较完整系统与若干组件消融，但所列消融对象是搭配系统组件，并非 NGCF 的特征变换或非线性激活；也未确认相应的 NGCF 变体及评估协议，故无法判断该特征。
F2：已读实验以复合搭配分数、违规率和多样性评价消融结果，没有报告训练损失或测试推荐准确率，也未分析 NGCF 操作对训练难度的影响；因此不足以判断该特征。 (cards: card_154c2bc499f42c9ce451ed7b)
  - wrk_25a16a52ed13969883c6c9dc：已读材料可用于确认该文研究暗物质媒介子与多顶夸克过程，采用截面计算及微分分布比较；但没有涉及 NGCF、特征变换或非线性激活的消融，也未报告训练损失或测试推荐准确率。因此只能作研究对象和分析内容的有限比较，不能据此判断相关协同过滤机制是否披露。
F1：已读正文描述的是暗物质媒介子与多顶夸克过程的截面及运动学分布分析，没有说明 NGCF 变体、移除特征变换或非线性激活的消融设置，也未确认相同数据划分和评估协议；故不足以判断该特征。
F2：已读正文报告粒子物理过程的截面和微分分布，没有涉及协同过滤模型训练损失、测试推荐准确率或相关组件对训练难度与推荐效果的影响；不足以判断该特征。 (cards: card_673a312a38f5ca9621f40334)

**原文核验证据：**
  - rev_ev_101f4cd6e86c8c0f5a1f87fb · wrk_7cec4d33b7044719af964ad8 · parsed_cad12c4f6b767c0291044f00 [0, 8000): 
Loom: Hybrid Retrieval-Scoring Outfit Recommendation

with Semantic Material Compatibility

and Occasion-Aware Embedding Priors



Anushree Berlia


May 2026


Abstract

    
We present Loom, an outfit recommendation system that combines
neural embedding retrieval with structured domain scoring to generate
complete, coherent outfits from fashion catalogs. Given an anchor clothing
item, Loom retrieves complementary pieces via slot-constrained approximate
nearest neighbor search over FashionCLIP embeddings, then scores candidate
outfits using a multi-objective function that integrates six signals:
embedding similarity, color harmony, formality consistency, occasion
coherence, style direction, and within-outfit diversity.

    
We introduce two techniques that address limitations of purely learned
or purely rule-based approaches:
(1) semantic material weight, which uses CLIP embedding geometry to
infer garment heaviness for layer compatibility without hand-coded material
taxonomies; and
(2) vibe/anti-vibe occasion priors, which embed prose descriptions of
occasion contexts as anchor vectors in CLIP space and score items by
differential affinity.

    
Ablation experiments on a catalog of 620 items show that each
component contributes measurably to outfit quality: the full system achieves
a mean outfit score of 0.179 with a 9.3% hard violation rate, compared to
0.054 score and 16.0% violations for a category-constrained random
baseline, a 3.3 \times  improvement in score and 42% reduction in
violations. Direction reranking is the single indispensable component:
removing it drops score to 0.052, essentially equal to random. The system
generates three stylistically distinct outfits in under 5 seconds on
commodity hardware.

    
Code: https://github.com/anushreeberlia/loom

  



1 Introduction



Outfit recommendation is a compositional task: the system must assemble a
set of garments that are mutually compatible across visual style,
color palette, formality level, and contextual appropriateness. This
distinguishes it from single-item recommendation, where the goal is to find
items similar (or complementary) to a query, and from fashion retrieval,
which surfaces items matching a description. This work grew out of a
practical frustration: existing outfit tools either ignored hard fashion
rules (no gym sneakers with blazers) or required hand-curated catalogs
with no generalization.




Prior work has approached outfit compatibility through learned embeddings
(Vasileva et al., 2018; Chia et al., 2022), graph neural networks on
co-purchase data (Cui et al., 2019), and transformer-based set
completion (Sarkar et al., 2023). These methods capture
statistical co-occurrence patterns but struggle with hard constraints that
fashion practitioners consider non-negotiable: a formal blazer should not
appear with gym sneakers regardless of embedding proximity; a silk blouse
should not be layered under a cotton t-shirt; a “work” outfit should not
include a sequined clutch.




Loom addresses this gap with a hybrid architecture: neural
embeddings handle retrieval (finding stylistically relevant candidates),
while a structured scoring layer enforces the hard constraints that
embeddings alone cannot guarantee. Our contributions:





1. 

Hybrid retrieval-scoring pipeline: pgvector ANN retrieval
with slot constraints, followed by multi-objective combinatorial scoring
that bridges neural similarity and rule-based fashion domain knowledge
(Section 3).




2. 

Semantic material weight: We compute garment “heaviness”
by measuring cosine distance between an item’s text embedding and
pre-embedded context vectors for “heavy” and “light” materials. This
enables layer compatibility checking without hand-coded material
taxonomies (Section 4.3).




3. 

Vibe/anti-vibe occasion priors: We embed prose descriptions
of occasion “vibes” and “anti-vibes” as anchor vectors in CLIP space,
scoring items by differential affinity with occasion-specific penalty
shaping (Section 4.2.1).




4. 

Blended multimodal embeddings:  0.7\;\text{image}+0.3\;\text{text}  metadata fusion in a single 512-d vector, where the
text component resolves visual ambiguities (Section 4.1).










2 Related Work



Outfit compatibility learning.



Type-aware embeddings (Vasileva et al., 2018) project items into
type-conditioned spaces. Cui et al. (2019) use graph neural networks
over fashion items. OutfitTransformer (Sarkar et al., 2023)
applies self-attention over item sets. DiFashion (Xu et al., 2024)
uses diffusion models for outfit generation. CSA-Net (Lin et al., 2020a)
applies category-based subspace attention. Our system differs by combining
a learned embedding space (FashionCLIP) with explicit rule-based
constraints, capturing domain knowledge that is difficult to learn from
co-occurrence alone.






Fashion embeddings.



FashionCLIP (Chia et al., 2022) adapts CLIP (Radford et al., 2021)
to fashion image–text pairs, producing embeddings that capture stylistic
affinity rather than visual similarity. We use FashionCLIP as our embedding
backbone and build all semantic scoring mechanisms (material weight, occasion
priors, mood matching) on its vector space geometry.






Context-aware recommendation.



Weather-aware (Chen et al., 2019a), occasion-aware
(Lin et al., 2020b), and body-shape-aware (Hidayati et al., 2021)
fashion recommendation has been explored. Our system integrates weather,
mood, and occasion signals through a unified embedding-based scoring
framework rather than separate specialized models.






Production systems.



Industrial outfit engines at Stitch Fix (Chen et al., 2019b), Amazon
(Kang et al., 2017), and Zalando operate at scale on large catalogs.
Loom targets small-to-medium catalogs (hundreds to low thousands) where
exhaustive combinatorial scoring is feasible, and unifies personal wardrobe
and B2B retail under the same engine.








3 System Architecture





Loom Pipeline


Anchor Image  \;\xrightarrow{\text{Fashion Florence}}\; 
Structured Tags  \;\xrightarrow{\text{FashionCLIP}}\; 
512-d Embedding


 \downarrow 
 \forall\,s\in\{\text{bottom, shoes, layer, accessory}\}:  Querys  \;\xrightarrow{\text{pgvector HNSW}}\; 
Candidatess  \;\xrightarrow{\text{Occasion filter}}\; 
Filtereds


 \downarrow 
Combinatorial Candidates  \;\xrightarrow{\text{Multi-signal score}}\; 
Best outfit per direction


 \downarrow 
3 Outfits: Classic  \mid  Trendy  \mid  Bold


Figure 1: End-to-end pipeline. For each of three style directions, the
system constructs slot-specific queries, retrieves candidates via cosine ANN
search, filters by occasion, generates combinatorial outfit candidates, and
selects the highest-scoring outfit per direction.


Loom processes an anchor item through four stages:





1. 

Vision: Fashion Florence (Berlia, 2026) extracts
structured attributes (category, material, style, occasion) from the
item image. Color is resolved separately via FashionCLIP zero-shot
classification, which compares the image embedding against color-label
text prompts and achieves 48.9% exact-match accuracy.




2. 

Embedding: FashionCLIP produces a 512-d blended
image–text embedding (Section 4.1).




3. 

Retrieval: Per-slot cosine ANN queries with category
constraints, occasion filtering, and color-aware reranking
(Section 4.2).




4. 

Scoring: Combinatorial candidates are evaluated by
a composite scoring function and the best outfit per direction is returned
(Section 4.4).










4 Method



4.1 Multimodal Item Representation



Each item is embedded into a 512-dimensional vector space using FashionCLIP
(Chia et al., 2022), run as ONNX on CPU. The final embedding
blends image and text signals:







	
 \mathbf{e}=\text{normalize}\big(\alpha\cdot\mathbf{e}_{\text{img}}+\beta\cdot\mathbf{e}_{\text{txt}}\big) 	
	
(1)	





where  \alpha=0.7 ,  \beta=0.3 . The text component
 \mathbf{e}_{\text{txt}}  encodes a natural-language description constructed
from the item’s attributes (e.g., "g
  - rev_ev_3ddfb6c689ec4b886ab109cc · wrk_7cec4d33b7044719af964ad8 · parsed_cad12c4f6b767c0291044f00 [8000, 16000): ray sporty fitted polyester
workout top").




Motivation.



Image-only embeddings cannot distinguish an athletic top from a casual top
when both look similar on a hanger. The text component provides semantic
identity that resolves such visual ambiguities. The 70/30 weighting
preserves visual fidelity while injecting attribute-level discrimination.








4.2 Slot-Constrained Retrieval with Occasion Priors



For each outfit slot  s\in\{\text{top, bottom, shoes, layer,} 
 \text{accessory}\} , we construct a slot-specific query embedding
 \mathbf{q}_{s}  from the anchor item’s attributes, slot-specific item
type hints, and directional style cues.




Query construction.



Each query concatenates: (i) the anchor item’s color and style tags,
(ii) a slot hint (e.g., "women’s skirt, jeans, trousers"), (iii) a
directional modifier (e.g., "classic timeless polished"). Queries
are batch-embedded via the FashionCLIP text encoder.






ANN retrieval.



Embeddings are stored in PostgreSQL with pgvector using HNSW indexing
( m{=}16 ,  \texttt{ef\_construction}{=}64 , cosine distance). Each slot
query retrieves  2k  candidates filtered by:




	
 \mathcal{C}_{s}=\text{top-}2k\big(\{\mathbf{e}_{i}:c_{i}=s,\;i\notin\mathcal{E}\},\;d_{\cos}(\mathbf{q}_{s},\mathbf{e}_{i})\big) 	
	
(2)	


where  c_{i}  is item category and  \mathcal{E}  excludes the anchor and
previously selected items.






Soft color reranking.



Retrieved candidates are reranked with distance multipliers:
preferred colors receive  0.85\times  distance, neutrals  0.9\times .
Multiplicative noise  \epsilon\sim\mathcal{U}(0.95,1.05)  is applied to
distances to promote diversity across repeated calls.






4.2.1 Occasion-Aware Filtering



Rather than mapping occasions to discrete categories, we embed rich prose
descriptions as anchor vectors in CLIP space.




Vibe/anti-vibe vectors.



For each occasion  o , we pre-embed two context strings:




	
 \displaystyle\mathbf{v}_{o} 	
 \displaystyle=\text{embed}(\text{vibe}_{o}) 	
	
(3)	


	
 \displaystyle\mathbf{a}_{o} 	
 \displaystyle=\text{embed}(\text{anti-vibe}_{o}) 	
	
(4)	





For example, the “work” occasion uses:


vibe: “professional office business conservative modest
polished refined tailored structured classic understated…”

anti-vibe: “sexy revealing provocative clubbing nightlife
party halter tank top cami strappy…mini skirt crop top…”







Scoring.



Each item is scored by differential affinity with occasion-specific penalty
scaling:




	
 S_{\text{occ}}(i,o)=\cos(\mathbf{e}_{i},\mathbf{v}_{o})-\lambda_{o}\cdot\max\!\big(0,\;\cos(\mathbf{e}_{i},\mathbf{a}_{o})-\cos(\mathbf{e}_{i},\mathbf{v}_{o})\big) 	
	
(5)	


where  \lambda_{o}  controls strictness:  \lambda_{\text{work}}=3.0 ,
 \lambda_{\text{going-out}}=\lambda_{\text{smart-casual}}=3.0 ,
 \lambda_{\text{casual}}=1.0 .
For work, an additional penalty  2.0\cdot\cos(\mathbf{e}_{i},\mathbf{a}_{o}) 
is applied unconditionally.






Threshold filtering.



Candidates are kept if they score within a fraction of the top score:
85% for work (strict), 70% for casual (permissive), with a minimum floor
of 3 candidates.










4.3 Semantic Material Compatibility



Layering requires that outer garments be heavier than inner ones: a blazer
over a silk blouse is correct; a cotton t-shirt over a wool coat is not.
Rather than maintaining a hand-coded material weight table, we compute
material weight semantically in the CLIP embedding space.




Context vectors.



Two context strings are pre-embedded once and cached:




	
 \displaystyle\mathbf{h} 	
 \displaystyle=\text{embed}(\text{``thick heavy warm winter chunky\ldots''}) 	
	
(6)	


	
 \displaystyle\mathbf{l} 	
 \displaystyle=\text{embed}(\text{``thin light airy breathable summer\ldots''}) 	
	
(7)	







Weight computation.



For each item  i , we construct a text string from its material, category,
and weight-relevant name keywords (e.g., “wool blazer heavy structured”),
embed it via FashionCLIP, and compute:




	
 w_{i}=\cos(\mathbf{e}_{\text{mat}(i)},\mathbf{h})-\cos(\mathbf{e}_{\text{mat}(i)},\mathbf{l})\;\in[-1,+1] 	
	
(8)	





A high  w_{i}  indicates a heavy garment (e.g.,  w\approx 0.4  for a wool
coat), a low  w_{i}  a light one (e.g.,  w\approx-0.3  for a chiffon
blouse).






Compatibility constraint.



A layer is compatible with the top it covers if:




	
 w_{\text{layer}}\geq w_{\text{top}}-\tau 	
	
(9)	


where  \tau=0.15  absorbs embedding noise. Incompatible layers are
removed from the candidate set before scoring.






Geometric intuition.



CLIP’s text encoder places material-related terms in a region of the
embedding space where physical properties (weight, warmth, drape) induce
meaningful geometric structure. The heavy/light context vectors act as
probes into this structure, extracting material weight without an explicit
taxonomy.








4.4 Multi-Objective Outfit Scoring



Given an anchor item and candidate pieces per slot, outfits are scored by a
composite function combining six signals.




4.4.1 Intent Vector



The intent vector combines the anchor embedding with optional taste signals:




	
 \mathbf{v}=\mathbf{e}_{\text{anchor}}+\gamma\cdot\mathbf{t}_{\text{like}}-\delta\cdot\mathbf{t}_{\text{dislike}} 	
	
(10)	


where  \gamma=0.15 ,  \delta=0.05 , and
 \mathbf{t}_{\text{like}},\mathbf{t}_{\text{dislike}}\in\mathbb{R}^{512} 
are exponential moving averages of liked/disliked outfit embeddings.






4.4.2 Weighted Similarity



Each candidate piece is scored against the intent vector using
slot-dependent weights that reflect how much influence each garment type has
on the overall outfit impression:




	
 S_{\text{sim}}=\sum_{s\in\mathcal{S}}w_{s}\cdot\cos(\mathbf{v},\mathbf{e}_{s})+w_{\bot\text{-shoe}}\cdot\cos(\mathbf{e}_{\text{bot}},\mathbf{e}_{\text{shoe}}) 	
	
(11)	


with  w_{\text{bottom}}=0.35 ,  w_{\text{shoes}}=0.25 ,
 w_{\text{acc}}=0.15 ,  w_{\text{layer}}=0.10 ,
 w_{\text{top}}=0.10 ,  w_{\bot\text{-shoe}}=0.05 .




Bottoms carry the highest weight because they define the outfit silhouette
(jeans versus trousers versus a skirt changes the entire look).
Shoes receive the second-highest weight because they anchor formality: sneakers
versus heels signal very different contexts. The anchor item is
typically a top, so  w_{\text{top}}  is deliberately low to avoid
redundantly scoring the anchor against its own intent.
The cross-slot term  w_{\bot\text{-shoe}}\cdot\cos(\mathbf{e}_{\text{bot}},\mathbf{e}_{\text{shoe}})  adds a small bonus for bottom–shoe coordination,
rewarding pairs like dark jeans with dark boots over mismatched combinations.






4.4.3 Style Direction Bonuses



Three scoring profiles produce stylistic diversity:




Table 1: Style direction configurations.



Dir.	


Style tags
	
Colors	
Vibe	




Classic	


classic, minimal, elegant, preppy
	
neutrals	
timeless	


Trendy	


streetwear, chic, statement, casual
	
two-tone	
modern	


Bold	


edgy, statement, romantic, bohemian
	
contrast	
daring	





Each direction contributes a bonus  B_{\text{dir}}\in[0,0.3]  based on
tag matches, color policy adherence, and direction-specific rules.






4.4.4 Constraint Penalties



Color harmony.



 P_{\text{color}}=0.1\cdot\max(0,n_{\text{non-neutral}}-2) .
Hard violations (repeated non-neutral anchor color) set  S=-1 .






Formality consistency.



 P_{\text{form}}=0.2\cdot\max(0,\Delta\ell-1) , where
 \ell\in\{0,1,2\}  via keyword matching.






Occasion coherence.



 P_{\text{occ}}=0.15  if the intersection of all items’ occasion sets is
empty.






Diversity control.



 P_{\text{div}}=0.1\cdot(n_{\text{statement}}-1) .
Color family harmony:  B_{\text{harm}}\in[-0.05,+0.05] .








4.4.5 Total Score



The final outfit score combines rewards and penalties:




	
 \displaystyle S\;=\;\; 	
 \displaystyle S_{\text{similarity}}+B_{\text{style direction}}+B_{\text{color harmony}} 	
	


	
	
 \displaystyle-P_{\text{color clash}}-P_{\text{formality gap}} 	
	


	
	
 \display
  - rev_ev_9d2bb1ddd2a945460f128763 · wrk_7cec4d33b7044719af964ad8 · parsed_cad12c4f6b767c0291044f00 [16000, 24000): style-P_{\text{occasion conflict}}-P_{\text{statement overload}} 	
	
(12)	







4.4.6 Candidate Generation and Selection



For each direction, the top  k{=}3  candidates per slot yield combinatorial
outfit candidates (capped at 8). The highest-scoring candidate per direction
is selected, yielding three complete outfits. A global exclusion set ensures
no item appears in more than one direction’s output.








4.5 Tag-Level Mood Scoring



When users provide free-text mood queries (e.g., “job interview,” “beach
day”), the system ranks items by relevance. We describe a design heuristic
that emerged from inspecting CLIP embedding behavior; we note this is not
formally ablated in our experiments.




Observation.



Embedding full item descriptions against mood queries produces nearly
uniform similarity scores, because CLIP averages away discriminative signal
in longer texts. Individual style tags show clearer separation:







Tag	
 \cos(\text{tag},\text{``workout''}) 	




“sporty”	
0.69	


“casual”	
0.64	


“classic”	
0.58	








Method.



For each item, we compute per-tag similarity to the mood and take the
maximum:




	
 S_{\text{mood}}(i)=\max_{t\in\text{style\_tags}(i)}\cos\!\big(\text{embed}(t),\;\text{embed}(\text{mood})\big) 	
	
(13)	











5 Experiments



5.1 Ablation Study



We evaluate each component’s contribution on outfit quality using an
internal catalog of 620 items (230 tops, 170 bottoms, 140 shoes,
50 dresses, 30 accessories) sourced from H&M product data.
For each of 50 randomly sampled anchor items, we
generate outfits under the full system, a random retrieval baseline,
and six ablated configurations,
measuring the composite outfit score (Eq. 12), hard violation
rate (outfits scoring  \leq-1.0 ), and inter-direction color diversity.




Table 2: Unified ablation results (50 anchors  \times  3 directions = 150
outfits per configuration, single run). All rows, including the random
baseline, share the same 50 anchor items, eliminating cross-run variance.



Configuration	
Score	
 \Delta 	
Viol. %	




Full system	
0.179	
—	
9.3	


 -  Blended embed	
0.190	
 + 0.011	
8.0	


 -  Occasion filtering	
0.194	
 + 0.015	
7.3	


 -  Material compat.	
0.233	
 + 0.054	
4.7	


 -  Distance noise	
0.176	
 - 0.003	
9.3	


 -  Direction reranking	
0.052	
 - 0.127	
6.7	


 -  Formality check	
0.173	
 - 0.006	
10.7	


Random retrieval	
0.054	
 - 0.125	
16.0	





Analysis.



The random retrieval baseline (which draws from the correct category
slots but ignores embedding similarity) scores 0.054 with 16.0% hard
violations. The full system’s 3.3 \times  improvement over random (0.179
vs. 0.054) shows that embedding-based retrieval provides substantial
value beyond category-level slot filling.




Direction reranking is the single most impactful individual component:
removing it drops the score to 0.052, essentially equal to random
retrieval. Without direction-specific reranking, outfits are
stylistically indistinct across the three aesthetic directions (Classic,
Trendy, Bold), as reflected by a direction bonus of exactly zero.




We were surprised to find that removing the material compatibility penalty
increases the overall score by  + 0.054 and reduces violations from
9.3% to 4.7%. This suggests the penalty’s current parameterization is
overly conservative, rejecting valid fabric combinations and narrowing the
retrieval pool. Similarly, removing occasion filtering and blended
embeddings yields marginal improvements ( + 0.015,  + 0.011), indicating
these constraints may warrant relaxed thresholds in future iterations.




Distance noise and formality checking have negligible marginal impact
( - 0.003 and  - 0.006 respectively), suggesting the system is robust to
their presence or absence at current parameter settings.






Evaluation methodology note.



Our composite score (Eq. 12) evaluates outfits using the
system’s own objective function, which risks circularity: removing a
component naturally reduces a score that was designed to reward that
component. This limitation is inherent to automated evaluation of outfit
quality, where no standard benchmark exists. The random baseline partially
mitigates this concern: it uses the same scoring function but
achieves far lower scores, demonstrating that the retrieval pipeline
generates genuinely higher-quality outfit candidates, not merely
higher-scoring ones by construction. A human preference study comparing
system-generated outfits against random and ablated baselines would
provide stronger validation and is an important direction for future work.








5.2 Diversity Metrics



We measure diversity across the three style directions per anchor item:




Table 3: Inter-direction diversity (50 anchors).



Metric	
Value	




Mean distinct colors across 3 directions	
7.42	


Mean slot diversity (distinct categories per outfit)	
4.84	


Outfits per anchor	
3.0	





An average of 7.42 distinct colors across the three directions (out of a
maximum of  \sim 12–15 for 4–5 items per outfit) indicates substantial
palette variation between Classic, Trendy, and Bold outputs. Slot diversity
of 4.84 confirms that outfits consistently fill 4–5 distinct category
slots (e.g., top + bottom + shoes + layer + accessory).






5.3 Efficiency



Table 4: End-to-end outfit generation latency (CPU inference, N=50 anchors).



	
Mean (ms)	
P95 (ms)	


Total (3 outfits)	
4,395	
5,354	





End-to-end latency includes embedding computation (FashionCLIP
ONNX on CPU), pgvector retrieval for all slots across three directions,
combinatorial candidate generation, and scoring. Vision processing (Fashion
Florence) is assumed pre-computed at catalog ingestion time and excluded
from this measurement. The P95 of 5.4 s is dominated by layer
compatibility checking for items with outerwear slots.






5.4 Limitations of Automated Evaluation



Our ablation relies on the system’s own composite score
(Eq. 12), which cannot capture subjective outfit quality.
A human preference study (presenting full-system, random-baseline, and
ablated outfits side-by-side for Likert-scale rating on coherence,
occasion-appropriateness, and wearability) would provide stronger
validation. We have implemented tooling for this study
(eval/human_eval_export.py) and consider it an important
direction for near-term follow-up work.








6 Deployment



Loom operates in two deployment modes:




Personal wardrobe app.



Users upload closet items, receive daily weather-aware outfit suggestions,
and provide like/dislike feedback that updates taste vectors. Auth is
JWT-backed with Google OAuth; data lives in PostgreSQL.






Personalization features (deployed, not evaluated).



The production system includes three personalization mechanisms that are
implemented and deployed but not formally evaluated in this work:
(1) taste vectors: user feedback (like/dislike) updates an EMA-based
taste profile that enters retrieval and scoring
(Eq. 10,  \gamma{=}0.15 ,  \delta{=}0.05 );
(2) weather adaptation: OpenWeatherMap data adjusts material
preferences and slot requirements (e.g., rain avoids suede, cold forces
layers); and
(3) rotation queue: a per-user FIFO queue penalizes recently suggested
items to promote novelty.
Evaluating these features requires longitudinal user studies and is left
for future work.






Shopify storefront.



Merchants install an embedded admin app (React Router + Prisma sessions),
sync their catalog via Shopify’s Admin GraphQL API, and add a “Shop the
Look” theme extension to product pages. Outfits are pre-generated and
cached; a category-based invalidation map ensures that adding a new product
regenerates only affected outfits:




Table 5: Incremental invalidation: new item of category  c  invalidates
cached outfits for anchor categories  \mathcal{A}(c) .



New item  c 	
Invalidated anchors  \mathcal{A}(c) 	




top	
bottom, shoes, dress	


bottom	
top, shoes	


shoes	
top, bottom, dress	


layer	
top, bottom, shoes, dress	



  - rev_ev_dc30f5acd70090f2658df89a · wrk_7cec4d33b7044719af964ad8 · parsed_cad12c4f6b767c0291044f00 [24000, 30082): accessory	
top, bottom, shoes, dress, layer	


dress	
shoes	









7 Discussion



Similarity vs. complementarity.



FashionCLIP embeddings capture stylistic similarity: items close in
vector space share visual and semantic characteristics. Outfit composition
requires complementarity. Our scoring function approximates this
through slot constraints and color harmony rules, but a learned complement
projection  f:\mathbb{R}^{512}\to\mathbb{R}^{512}  would more directly
encode the relationship.






Scalability.



The combinatorial scoring phase ( O(k^{|\mathcal{S}|}) ) is feasible for
small-to-medium catalogs but would require hierarchical pruning or learned
scoring models at larger scale. In practice, with  k{=}3  and 5 slots,
this amounts to at most  3^{5}=243  candidates per direction, cheap to
score exhaustively.






Occasion prior coverage.



Extending to new occasions requires only writing new vibe/anti-vibe
strings; no retraining is needed. Quality depends on the prose descriptions capturing
the right associations, and we found through iteration that longer, more
specific strings (20–30 keywords) outperform short ones.






Evaluation limitations.



Our evaluation uses a single internal catalog of 620 items from one
retailer. Generalization to catalogs with different brand aesthetics,
price ranges, or cultural contexts is not demonstrated. The ablation
uses the system’s own scoring function, which cannot assess subjective
outfit quality.






Relationship to Polyvore Outfits.



The standard Polyvore Outfits benchmark (Vasileva et al., 2018)
evaluates two tasks: fill-in-the-blank (FITB) item selection and binary
outfit compatibility prediction. Loom’s task formulation differs: given a
single anchor item, the system generates complete outfits
(4–5 items) optimized for a specific occasion, mood, and style direction.
This is a generation task, not a retrieval or classification task.
Adapting Loom to FITB would require reducing the system to pairwise
compatibility scoring, discarding the compositional scoring and
occasion-awareness that constitute its primary contribution. We believe
human preference evaluation comparing generated outfits against baselines
would provide more meaningful validation and is an important direction for
future work.








8 Future Work




1. 

Complement embeddings: Train a projection head
 \mathbf{e}_{\text{item}}\to\mathbf{e}_{\text{complement}}  using
styled outfit co-occurrence data.




2. 

Learned scoring: Replace rule-based components with a scorer
trained on human preference data.




3. 

Cross-catalog shopping: Enable users to discover retail items
that fill wardrobe gaps.










9 Conclusion



We presented Loom, a hybrid retrieval-scoring system for outfit
recommendation that combines FashionCLIP embedding retrieval with structured
domain scoring. Two technical contributions (semantic material weight
and vibe/anti-vibe occasion priors) address
specific limitations of purely neural approaches by exploiting CLIP’s vector
space geometry for tasks beyond simple similarity. Ablation experiments
on a 620-item catalog show that the full system achieves a 3.3 \times 
improvement in outfit score over a category-constrained random baseline
(0.179 vs. 0.054), with direction reranking identified as the single
indispensable component. The system generates three stylistically distinct
outfits in under 5 seconds on
commodity hardware and is deployed in both personal wardrobe and Shopify
retail contexts.






References



      
Berlia [2026]

Berlia, A.


Fashion Florence: Fine-tuning Florence-2 for structured fashion
attribute extraction.


arXiv preprint, 2026.



      
Chen et al. [2019a]

Chen, W., Huang, P., Xu, J., Guo, X., Guo, C., Sun, F., Li, C., Pfadler,
A., Zhao, H., and Zhao, B.


POG: Personalized outfit generation for fashion recommendation at
Alibaba iFashion.


In KDD, 2019.



      
Chen et al. [2019b]

Chen, J., Wang, X., and Hilton, B.


Algorithms and data-driven approaches at Stitch Fix.


In KDD Industry Track, 2019.



      
Chia et al. [2022]

Chia, P. J., Attanasio, G., Bianchi, F., Terragni, S., Hung, A.,
Lucaselli, E., Gashteovski, K., Rossiello, G., Subramanian, N., and
Zanzotto, R.


FashionCLIP: Connecting language and images for product
representations.


arXiv preprint arXiv:2204.03972, 2022.



      
Cui et al. [2019]

Cui, Z., Li, Z., Wu, S., Zhang, X., and Wang, L.


Dressing as a whole: Outfit compatibility learning based on node-wise
graph neural networks.


In WWW, 2019.



      
Hidayati et al. [2021]

Hidayati, S. C., Hsu, C.-C., Chang, Y.-T., Hua, K.-L., Fu, J., and Cheng,
W.-H.


What dress fits me best? Fashion recommendation on the clothing
fit.


In ACM Multimedia, 2021.



      
Kang et al. [2017]

Kang, W.-C., Fang, C., Wang, Z., and McAuley, J.


Visually-aware fashion recommendation and design with generative
image models.


In ICDM, 2017.



      
Lin et al. [2020a]

Lin, Y.-L., Tran, S., and Davis, L. S.


Fashion outfit complementary item retrieval.


In CVPR, 2020.



      
Lin et al. [2020b]

Lin, Y., Moosaei, M., and Yang, H.


OutfitNet: Fashion outfit recommendation with attention-based
multiple instance learning.


In WWW, 2020.



      
Radford et al. [2021]

Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh, G., Agarwal, S.,
Sastry, G., Askell, A., Mishkin, P., Clark, J., Krueger, G., and
Sutskever, I.


Learning transferable visual models from natural language
supervision.


In ICML, 2021.



      
Sarkar et al. [2023]

Sarkar, R., Bodla, N., Vasileva, M., Lin, Y.-L., Beniwal, A., Lu, A., and
Medioni, G.


OutfitTransformer: Learning outfit representations for fashion
recommendation.


In WACV, 2023.



      
Vasileva et al. [2018]

Vasileva, M., Plummer, B. A., Dusber, K., Rajpal, S., Kumar, R., and
Lazebnik, S.


Learning type-aware embeddings for fashion compatibility.


In ECCV, 2018.



      
Xu et al. [2024]

Xu, Y., Yan, Y., and Lin, D.


DiFashion: Generative fashion outfit recommendation with
diffusion models.


In SIGIR, 2024.



    




  - rev_ev_44fd156c234efc4bbcb433bd · wrk_25a16a52ed13969883c6c9dc · parsed_5eed4797bd2648c447708a37 [0, 8000): 
 Manifestations of Dark Matter 

in processes with three and four Top-Quarks



E. Abasov

Affiliation: Skobeltsyn Institute of Nuclear Physics, Lomonosov Moscow State University, Leninskie gory, GSP-1

  
E. Boos

Affiliation: Skobeltsyn Institute of Nuclear Physics, Lomonosov Moscow State University, Leninskie gory, GSP-1

  
V. Bunichev

Affiliation: Skobeltsyn Institute of Nuclear Physics, Lomonosov Moscow State University, Leninskie gory, GSP-1

  
P. Volkov

Affiliation: Skobeltsyn Institute of Nuclear Physics, Lomonosov Moscow State University, Leninskie gory, GSP-1

  
G. Vorotnikov

Affiliation: Skobeltsyn Institute of Nuclear Physics, Lomonosov Moscow State University, Leninskie gory, GSP-1

  
L. Dudko

Affiliation: Skobeltsyn Institute of Nuclear Physics, Lomonosov Moscow State University, Leninskie gory, GSP-1

  
A. Zaborenko

Affiliation: Skobeltsyn Institute of Nuclear Physics, Lomonosov Moscow State University, Leninskie gory, GSP-1

  
E. Iudin

Affiliation: Skobeltsyn Institute of Nuclear Physics, Lomonosov Moscow State University, Leninskie gory, GSP-1

  
A. Markina

E-mail: berezina@www-hep.sinp.msu.ru 

Affiliation: Skobeltsyn Institute of Nuclear Physics, Lomonosov Moscow State University, Leninskie gory, GSP-1

  
M. Perfilov

Affiliation: Skobeltsyn Institute of Nuclear Physics, Lomonosov Moscow State University, Leninskie gory, GSP-1

  
N. Savkova

Affiliation: Sarov Branch of Lomonosov Moscow State University,

Sarov 607328, Russian Federation


Accepted  xx.xx.2025


Abstract

    
This study explores possible manifestations of Dark Matter (DM) in processes involving multiple top quarks at the LHC. We analyze both the associated production of scalar ( \phi ) and pseudoscalar ( a ) DM Mediators with up to four top quarks, as well as their resonant production in top-rich final states, within a simplified model framework. Cross sections were calculated using the CompHEP and MadGraph packages with benchmark parameters recommended by the LHC Dark Matter Working Group. A detailed comparison of differential cross sections for key kinematic observables in three- and four-top-quark production demonstrates pronounced deviations from Standard Model predictions. The results highlight the limited feasibility of associated production channels, while resonant DM Mediator production offers realistic discovery prospects. Overall, the analysis underscores the potential of multi-top-quark final states as sensitive probes of Dark Matter at current and future collider experiments.

  



Keywords: 
Keywords: Dark Matter, Top Quark, Simplified Models, LHC 




pacs
PACS: 12.60.-i, 14.65.Ha, 95.35.+d;



1 Introduction



The gravitational evidence for non-luminous matter, collectively termed Dark Matter (DM), is one of the most robust conclusions of modern cosmology and astrophysics. This evidence is drawn from a multitude of independent observations, including the anomalous orbital velocities of stars in galaxies [1] and the dynamics of galaxy clusters, famously demonstrated through the Bullet Cluster merger, which shows a clear separation between luminous matter and the gravitational potential [2]. The consensus picture from these observations is that DM is cold, collisionless, and interacts at most weakly with the Standard Model (SM) sector.




A primary focus of particle physics has been to identify the microscopic nature of DM, with a leading hypothesis positing it as a new, weakly-interacting massive particle (WIMP). The WIMP paradigm is particularly compelling as it naturally yields the correct relic abundance through thermal freeze-out in the early universe [3]. This framework motivates a diverse experimental program to produce or detect these particles. Direct detection experiments aim to observe the rare recoil of a DM particle scattering off a nuclear target [4], while indirect detection searches look for SM products of DM annihilations in astrophysical regions of high density.




Collider experiments offer a complementary and powerful approach. The Large Hadron Collider (LHC) can probe DM production directly, potentially creating these particles in proton-proton collisions. The canonical signature is the presence of significant missing transverse momentum ( \vec{E}_{T}^{\text{miss}} ), imbalance indicating the escape of stable, neutral particles. This signal is typically accompanied by the initial-state radiation of a visible SM particle, such as a jet, photon, or weak boson, which serves to tag the event and trigger the detector [5].




The interpretation of DM searches at the LHC is guided by two complementary theoretical frameworks. At energy scales significantly below the mass of a potential Mediator, an Effective Field Theory (EFT) description provides an appropriate parameterization. In this approach, DM interactions with quarks and gluons are described by non-renormalizable operators characterized by their mass scale and Lorentz structure [6]. However, the validity of this approximation becomes questionable when the collision energy approaches the Mediator mass scale—precisely the regime probed by the LHC.




For such scenarios, simplified models offer a more robust and general framework [7]. These models extend the Standard Model through minimal additions, typically comprising a DM particle and an s- or t-channel DM Mediator with specified quantum numbers and interaction vertices. This renormalizable framework enables self-consistent calculations of production cross-sections and kinematic distributions, while facilitating direct comparison with cosmological constraints [8]. The most thoroughly investigated implementations incorporate spin-0 (scalar/pseudoscalar) and spin-1 (vector/axial-vector) DM Mediators, each producing distinctive collider signatures that enable targeted experimental searches.




The framework of Minimal Flavor Violation (MFV) [9, 10, 11, 12] suggests that third-generation quarks could play a dominant role in DM interactions [13]. This naturally directs attention to collider processes where DM is produced in association with the top quark, the heaviest Standard Model particle. Consequently, extensive experimental searches have been conducted for final states containing DM alongside single top quarks ( t/\bar{t}  + DM) or top quark pairs ( t\bar{t}  + DM) [14, 15, 16]. These channels provide exceptional sensitivity to new physics scenarios characterized by enhanced couplings to the heavy-quark sector. To date, no significant excess over Standard Model predictions has been observed at the LHC, underscoring the critical importance of continuously improving analysis techniques and search sensitivity.




In simplified DM models Dark Matter particles  \chi  are Dirac fermions interacting with the SM and DM sectors via either a massive electrically neutral scalar DM Mediator  \phi  or a pseudoscalar DM Mediator  a   [17]. The interaction Lagrangians of scalar and pseudoscalar particles with SM and DM fermions are as follows:







	
 \begin{split}L_{\phi}=g_{\chi}\phi\bar{\chi}\chi+\frac{g_{f}\phi}{\sqrt{2}}\sum_{f}\left(y_{f}\bar{f}f\right)\\
L_{a}=ig_{\chi}a\bar{\chi}\gamma^{5}\chi+i\frac{g_{f}a}{\sqrt{2}}\sum_{f}\left(y_{f}\bar{f}\gamma^{5}f\right)\end{split} 	
	
(1)	





Here, summation is done over all SM fermions, denoted as  f . The parameters  y_{f}=\sqrt{2}m_{f}/v  are Yukawa coupling constants with the vacuum expectation value of the Higgs field being 246 GeV.  g_{\chi}  is the coupling constant of DM fermions with the DM Mediator and  g_{f}  is the coupling constant of SM fermions with the DM Mediator. it is usually assumed that the value of  g_{\chi}  is the same for all fermion flavors. Under the assumption of minimal flavor violation, such a simplified model contains a minimal set of four free parameters: the mass of Dark Matter particles  m_{\chi} , the mass of the DM Mediator  m_{\phi/a} ,  g_{f} , and  g_{\chi} . According to the recommendations of the LHC Dark Matter Working Group
  - rev_ev_8890ed3b923d105b7383856e · wrk_25a16a52ed13969883c6c9dc · parsed_5eed4797bd2648c447708a37 [8000, 16000):  [18] study the coupling parameter values are taken to be  g_{f}=g_{\chi}=1 , and the DM particle mass  m_{\chi}=1  GeV in the paper.




The top quark’s unique status as the Standard Model particle with the largest Yukawa coupling makes processes involving its interaction with (DM) particularly promising from both experimental and phenomenological perspectives. While single and pair top quark signatures have been extensively studied, triple top quark production [19] represents another compelling channel for DM searches at the LHC. This is complemented by four-top-quark production, a rare Standard Model process whose observation has recently been established by the LHC experiments [20, 21]. The relevance of these multi-top final states for DM searches is underscored by considering DM Mediators with masses near current experimental limits of approximately 410 GeV [22, 23, 24, 25]. For such a Mediator, the branching fraction to a top quark pair can reach approximately 16% for scalar DM Mediator and 28% for pseudoscalar DM Mediator, suggesting that DM processes could substantially contribute to observed triple and four-top-quark event rates [26].




In this paper, we investigate how scalar and pseudoscalar mediators could manifest through multi-top-quark final states, providing distinctive collider signatures beyond existing DM searches.
Thе paper is organized as follows. Section 2 examines the associated production of DM Mediators with single, double, triple, and four top quarks and assesses their detection prospects at the LHC. Section 3 investigates resonant DM Mediator production leading to two, three and four top quarks in the final state. Finally, Section 4 summarizes the key findings and conclusions.




All numerical calculations presented in this work were performed using the CompHEP package [27, 29] and the MadGraph event generator [30]. The values in the tables reflect only the Monte Carlo statistical uncertainty. The calculations of total cross-sections were performed using a fixed choice for the renormalization and factorization scales, which was set according to the characteristic energy scale of the specific process under study, while the default MadGraph dynamic scale was used for the distributions in the final section. The variation of the scales demonstrates about 10% uncertainty. All cross-section calculations in this work were performed using the complete set of QCD and electroweak diagrams. This approach is particularly important for three- and four-top-quark production processes, where the interference between QCD and electroweak contributions is known to be substantial and destructive, significantly affecting the accuracy of theoretical predictions [19, 26]. The calculations were performed for the LHC proton-proton collider at a center-of-mass energy of  \sqrt{s}=14  TeV.






2 Associated Production of a Dark Matter Mediator with Top Quarks




In modern collider experiments, the primary direction in the search for Dark Matter is the associated production of DM with SM particles. In this section, we compare the potential contribution of DM with analogous processes within the SM. The calculations are performed with the same benchmark parameter values to compare the relative contribution of DM and estimate the overall sensitivity.




2.1 Processes of Associated Production of a Dark Matter Mediator with a Single Top Quark and a Top-Quark Pair



As part of the study of possible processes of DM particle production in association with top quarks, the cross sections of the scalar and pseudoscalar DM Mediator associated production with single and double top quarks were calculated. They are listed in Tables  1 and  2. Representative Feynman diagrams for these processes are shown in Fig. 1. Table 3 presents the cross sections for the final state  tW^{-}\bar{b}\phi(a) , which combines pair and single production of top quarks at NLO in association with the DM Mediator.



 Refer to caption 
Figure 1:  Representative diagrams for the associative production of a scalar and pseudoscalar DM Mediator with one (a) and two (b,c) top quarks.





 tW^{-}\phi(a) 	




Process	
Cross-section (fb)	


 bg\to tW^{-}\phi 	
2.38  \pm(9.80\times 10^{-4}) 	


 dg\to tW^{-}\phi 	
 1.96\times 10^{-3}\pm(8.39\times 10^{-7}) 	


 sg\to tW^{-}\phi 	
 1.12\times 10^{-2}\pm(4.62\times 10^{-6}) 	


 pp\to tW^{-}\phi 	
 2.40\pm(9.80\times 10^{-4}) 	


 bg\to tW^{-}a 	
2.30  \pm(1.82\times 10^{-3}) 	


 dg\to tW^{-}a 	
 1.89\times 10^{-3}\pm(1.63\times 10^{-6}) 	


 sg\to tW^{-}a 	
 1.08\times 10^{-2}\pm(8.71\times 10^{-6}) 	


 pp\to tW^{-}a 	
 2.31\pm(1.82\times 10^{-3}) 	



Table 1: Cross sections of the process  pp\to tW^{-}\phi(a)  and its subprocesses within the simplified DM model with a scalar  \phi  (pseudoscalar  a ) DM Mediator in CompHEP.





 t\bar{t}\phi(a) 	




Process	
Cross-section (fb)	


 u\bar{u}\to t\bar{t}\phi 	
 1.48\pm(1.31\times 10^{-3} )	


 d\bar{d}\to t\bar{t}\phi 	
 0.85\pm(7.64\times 10^{-4} )	


 gg\to t\bar{t}\phi 	
 13.73\pm(2.37\times 10^{-2} )	


 pp\to t\bar{t}\phi 	
 16.61\pm(2.38\times 10^{-2} )	


 u\bar{u}\to t\bar{t}a 	
 0.58\pm(3.37\times 10^{-4} )	


 d\bar{d}\to t\bar{t}a 	
 0.33\pm(2.04\times 10^{-4} )	


 gg\to t\bar{t}a 	
 25.06\pm(2.80\times 10^{-2} )	


 pp\to t\bar{t}a 	
 26.11\pm(2.80\times 10^{-2} )	



Table 2: Cross sections of the process  pp\to t\bar{t}\phi(a)  and the main subprocesses within the simplified DM model with a scalar  \phi  (pseudoscalar  a ) DM Mediator in CompHEP.





 tW^{-}\bar{b}\phi(a) 	




Process	
Cross-section (fb)	


 u\bar{u}\to tW^{-}\bar{b}\phi 	
1.52  \pm(8.00\times 10^{-4}) 	


 gg\to tW^{-}\bar{b}\phi 	
16.50  \pm(4.71\times 10^{-2}) 	


 u\bar{u}\to tW^{-}\bar{b}a 	
0.59  \pm(5.36\times 10^{-3}) 	


 gg\to tW^{-}\bar{b}a 	
28.0  \pm(6.61\times 10^{-2}) 	



Table 3: Cross sections of some subprocesses of the process  pp\to tW^{-}\bar{b}\phi(a)  within the simplified DM model with a scalar  \phi  (pseudoscalar  a ) DM Mediator in CompHEP.


A recent CMS experimental analysis of these processes reports an upper limit on the production cross-section of scalar and pseudoscalar DM Mediators with a mass of 400 GeV of 50 fb at the 95% confidence level [22]. In comparison, the associated production of  tW\phi(a)  (even with relatively high benchmark couplings) is approximately four orders of magnitude lower than the standard model  tW  production. The potential contribution from Dark Matter to top-quark pair production is also negligible and statistically difficult to detect.






2.2 Processes of Associated Production of a Dark Matter Mediator with three and four Top Quarks



The Tables 4 and 5 shows the cross sections of the DM Mediator production processes together with three and four top quarks. Their values are 3-4 orders of magnitude smaller than the cross sections for the production of three and four top quarks in the Standard Model and are beyond the sensitivity of the LHC detectors at the current stage. Thus, the search for Dark Matter particles in these channels is unlikely in the foreseeable future.







 t\bar{t}tW^{-}\phi(a) 	


Process	
Cross-section (fb)	




 pp\to t\bar{t}tW^{-}\phi 	
2.10 \times 10^{-3}   \pm  (5.44 \times 10^{-6} )	


 pp\to t\bar{t}tW^{-}a 	
1.36 \times 10^{-3}   \pm  (3.54 \times 10^{-6} )	



Table 4: Cross sections of the process  pp\to t\bar{t}tW^{-}\phi(a)  within the simplified DM model with a scalar  \phi  (pseudoscalar  a ) DM Mediator in MadGraph.





 t\bar{t}t\bar{t}\phi(a) 	


Process	
Cross-section (fb)	




 pp\to t\bar{t}t\bar{t}\phi 	
9.35 \times 10^{-3}   \pm  (2.80 \times 10^{-5} )	


 pp\to t\bar{t}t\bar{t}a 	
5.13 \times 10^{-3}   \pm  (1.47 \times 10^{-5} )	



Table 5: Cross sections of the process  pp\to t\bar{t}t\bar{t}\phi(a)  within the simplified DM model with a scalar  \phi  (pseudoscalar  a ) DM Mediator in MadGraph.






3 Resonant production of a Dark Matter Mediator in processes with top quarks




Another
  - rev_ev_7425ec097620fa4fc6fd628c · wrk_25a16a52ed13969883c6c9dc · parsed_5eed4797bd2648c447708a37 [16000, 24000):  approach to Dark Matter searches in simplified models is through resonant Mediator production, where the DM Mediator decays to Standard Model particles. For the chosen benchmark parameters, the branching fraction of the scalar DM Mediator to a top-quark pair is approximately 16%, and is even higher for the pseudoscalar case. These processes feature a fully reconstructible final state, offering significantly better sensitivity compared to associated DM production. In this section, we estimate the relative contribution of resonant DM Mediator production, with subsequent decay to a top-quark pair, against the corresponding SM processes.




3.1 Cross sections for resonant Dark Matter Mediator production into a final state of a top-quark pair



Processes of top pair production can be initiated by DM Mediator if the last one can decay to top quarks. At Fig. 2 two representative Feynman diagrams for the noted processes are provided. The first one is tree level diagram while the second one is the NLO loop diagram which is very important in this case.





 Refer to caption 
 Refer to caption 


Figure 2:  Representative diagrams for resonant production of a DM Mediator for two top-quark final states.


In Table 6 the values of the cross sections for the processes of resonant DM production with two top quarks in the final state are provided. In comparison with the SM production of the top pair the DM Mediator contribution is tiny. If one considers tree level diagrams only the main contribution to the cross section comes from the subprocesses with two  b -quarks in the initial state; however taking into account the NLO diagram with top loop increase the DM contribution to the cross section significantly.







Process	
Cross-section (pb)	




 pp\to t\bar{t}  (SM)	
 598.6\pm(0.7) 	


 pp\to t\bar{t}  (SM + DM), scalar DM Mediator  \phi 	
 595.9\pm(0.7) 	


 q\bar{q}\to t\bar{t}  (tree diagrams DM), scalar DM Mediator  \phi 	
 0.005\pm(0.005\times 10^{-3}) 	


 gg\to t\bar{t}  (loop diagram DM), scalar DM Mediator  \phi 	
 0.6\pm(0.6\times 10^{-3}) 	


 pp\to t\bar{t}  (SM + DM), pseudoscalar DM Mediator  a 	
 629.8\pm(0.7) 	


 q\bar{q}\to t\bar{t}  (tree diagrams DM), pseudoscalar DM Mediator  a 	
 0.01\pm(0.01\times 10^{-3}) 	


 gg\to t\bar{t}  (loop diagram DM), pseudoscalar DM Mediator  a 	
 57.8\pm(0.1) 	



Table 6: Cross-sections for top quark pair production processes within the SM and within a simplified DM model with a scalar  \phi  and pseudoscalar  a  DM Mediator, calculated using MadGraph.




3.2 Cross sections for resonant Dark Matter Mediator production into final states of three and four top quarks



It has been shown [26] that the scalar DM Mediator contribution to the total cross section of the processes with three or four top quarks can be significant. In this section the similar calculations are performed for the pseudoscalar DM Mediator and relative comparison in terms of the total cross sections are provided.
In Fig. 3 the representative diagrams for the DM Mediator resonant production in association with one or two top quarks are presented. The DM Mediator then forced to decay into the pair of top quarks that leads to the final state that contains of three- or four-top quarks.



 Refer to caption 
Figure 3:  Representative diagrams for resonant production of a DM Mediator for three- (a,b) and four-top-quark (c,d) final states.


In Table 7 one can see the cross section values for the processes with three top quarks and  W- boson in the final state. The SM values and the contribution of the diagrams with resonant scalar and pseudoscalar DM Mediator are provided separately. One can conclude from the table values that the contribution of the DM Mediator resonant production to the total cross section is significant and can exceed the SM contribution, depending on the values of the coupling constants.








Process  pp\to t\bar{t}tW^{-} 	
MadGraph Cross-section (fb)	




Full set of diagrams in the SM	
 0.62\pm(1.6\times 10^{-3}) 	


Full set of diagrams in the DM model with a scalar DM Mediator  \phi 	
 1.54\pm(5\times 10^{-3}) 	


Contribution of diagrams with a scalar DM Mediator  \phi 	
 0.90\pm(2.4\times 10^{-3}) 	


Full set of diagrams in the DM model with a pseudoscalar DM Mediator  a 	
 2.60\pm(7.17\times 10^{-3}) 	


Contribution of diagrams with a pseudoscalar DM Mediator  a 	
 1.98\pm(5.77\times 10^{-3}) 	





Table 7: Cross-sections of the process  pp\to t\bar{t}tW^{-}  and individual contributions within the SM and the Simplified DM Model with a scalar(pseudoscalar) DM Mediator. Full set of diagrams in the DM model comprises SM diagrams, diagrams involving the DM Mediator, and the interference between the SM and DM contributions.


In Table 8 the cross section values for the processes with four top quarks in the final state are listed. Again the SM values and the contribution of the diagrams with resonant scalar and pseudoscalar DM Mediator are provided separately. Contribution of the DM Mediator resonant production to the total cross section is significant but doesn’t exceed the SM contribution with the same benchmark values of the couplings as for triple top-quark processes above. In addition one can observe the positive interference between set of DM diagrams and the SM ones, it can achieves 10% of the total cross section, depending on the values of the coupling constants.








Process  gg\to t\bar{t}t\bar{t} 	
MadGraph Cross-section (fb)	




Full set of diagrams in the SM	
 7.79\pm(2.3\times 10^{-2}) 	


Full set of diagrams in the DM model with a scalar DM Mediator  \phi 	
 11.41\pm(3.4\times 10^{-2}) 	


Contribution of diagrams with a scalar DM Mediator  \phi 	
 2.89\pm(9.9\times 10^{-3}) 	


Full set of diagrams in the DM model with a pseudoscalar DM Mediator  a 	
 20.19\pm(4.86\times 10^{-2}) 	


Contribution of diagrams with a pseudoscalar DM Mediator  a 	
 10.85\pm(2.5\times 10^{-2}) 	





Table 8: Cross-sections of the process  gg\to t\bar{t}t\bar{t}  and individual contributions within the SM and the Simplified DM Model with a scalar(pseudoscalar) DM Mediator. Full set of diagrams in the DM model comprises SM diagrams, diagrams involving the DM Mediator, and the interference between the SM and DM contributions.


The analysis examines the process  gg\to t\bar{t}tW^{-}\bar{b} , a final state of special interest as it can originate from both three-top-quark production in association with a W-boson at NLO and four-top-quark production with subsequent decay of one top quark. Disentangling these contributions presents a methodological challenge analogous to the task of separating  tWb  and  t\bar{t}  processes  [31], further complicated by significant negative interference. The analysis of the complete set of diagrams for this process enables a comprehensive assessment of the DM contribution without requiring separate treatment of these channels.




Table 9 presents the cross-section values for the  gg\to t\bar{t}tW^{-}\bar{b}  process calculated within the SM and the considered DM model. The results demonstrate that the contribution of DM Mediator diagrams to the  gg\to t\bar{t}tW^{-}\bar{b}  cross-section is comparable to their contribution to the  gg\to t\bar{t}t\bar{t}  process (Table 8), underscoring the dominant role of this channel.








Process  gg\to t\bar{t}tW^{-}\bar{b} 	
MadGraph Cross-section (fb)	




Full set of diagrams in the SM	
 15.55\pm(4.7\times 10^{-2}) 	


Full set of diagrams in the DM model with a scalar DM Mediator  \phi 	
 23.02\pm(6.2\times 10^{-2}) 	


Contribution of diagrams with a scalar DM Mediator  \phi 	
 6.03\pm(1.2\times 10^{-2}) 	


Full set of diagrams in the DM model with a pseudoscalar DM Mediator  a 	
 40.63\pm(0.10) 	


Contribution of diagrams with a pseudoscalar DM Mediator  a 	
 22.27\pm(5.17\times 10^{-2}) 	





Table 9: Cross-sections of the process  gg\to t\bar{t}tW^{-}\bar{b}  and individual contributions within the SM and the Simplified DM Model wi
  - rev_ev_a8d4f6f0aae0c1be7737f49a · wrk_25a16a52ed13969883c6c9dc · parsed_5eed4797bd2648c447708a37 [24000, 32000): th a scalar(pseudoscalar) DM Mediator. Full set of diagrams in the DM model comprises SM diagrams, diagrams involving the DM Mediator, and the interference between the SM and DM contributions.


As the data in Tables 7 -  9 show, the contribution of diagrams with a DM Mediator can significantly enhance the total cross section compared to the SM prediction. It is important to note, however, that the presented cross-section values do not account for systematic uncertainties, such as the dependence on the choice of factorization and renormalization scales or the parametrization of parton distribution functions. Taking these uncertainties into account is essential for a quantitative interpretation of the results and may affect the precise assessment of the significance of the DM contribution.






3.3 Comparison of Differential Cross Section Distributions between the Standard Model and a Dark Matter Model



The search for DM particles in top-quark processes faces obvious difficulties at all levels, from theoretical predictions to experimental limitations. One of the main challenges is the need to separate the missing transverse momentum arising from undetectable Dark Matter particles from the missing transverse momentum of neutrinos [32]. For resonance Dark Matter production processes with three or four top quarks, such a procedure is not required, since Dark Matter particles do not appear in the final state in such processes. However, it is necessary to distinguish processes with three or four top quarks in the final state (signal process), which occur with a DM Mediator, from processes in the SM (background process).
As it was shown in Sec. 3.2, the presence of scalar or pseudoscalar DM Mediators significantly changes the total cross section of three and four top quark production processes. The key observable for separating signal and background processes is the invariant mass of top-antitop pairs. In the signal DM process, where a Mediator with a mass of 400 GeV decays into a top-antitop pair, one of the possible pair combinations should exhibit a resonant peak around 400 GeV. For each event, all possible top-antitop pair combinations are considered, since it is not known a priori which pair originated from the Mediator decay.




Fig. 4 shows the distributions of invariant masses for all possible top-antitop pairs in the process  gg\to t\bar{t}tW^{-}\bar{b} , ordered in descending order:  M_{1}(t\bar{t})  ( \text{Max }M(t\bar{t})  - largest mass),  M_{2}(t\bar{t})  ,  M_{3}(t\bar{t})  , and  M_{4}(t\bar{t})  ( \text{Min }M(t\bar{t})  - smallest mass). The presented distributions correspond to three different scenarios: the Standard Model process (red curve), the combined contribution of the Standard Model and the Dark Matter model with a scalar DM Mediator (green curve), and the full process including interference effects between the Standard Model and Dark Matter (blue curve). As can be seen from the distributions, the signal processes show a resonant peak at 400 GeV in the  M_{3}(t\bar{t})  and  M_{4}(t\bar{t})  distributions, which aligns with the expected behavior for the decay of a scalar DM Mediator. This peak is entirely absent in the pure SM background process, where the distributions are smooth and continuous without resonant features. It is noteworthy that no resonant peak is observed in the  M_{1}(t\bar{t})  and  M_{2}(t\bar{t})  distributions, indicating that the pair from the Mediator decay is rarely the heaviest in the event. Additionally, the negligible contribution of interference effects is evident from the close agreement between the distributions for the combined SM and DM contribution and the full process including interference.





 Refer to caption 
 Refer to caption 
 Refer to caption 

 Refer to caption 


Figure 4:  Distributions of invariant masses for all possible top-antitop pairs in the process  gg\to t\bar{t}tW^{-}\bar{b} , ordered in descending order:  M_{1}(t\bar{t})  (largest mass),  M_{2}(t\bar{t})  ,  M_{3}(t\bar{t})  , and  M_{4}(t\bar{t})  (smallest mass). The Standard Model process (red curve), the combined contribution of the Standard Model and the Dark Matter model with a scalar DM Mediator (green curve), and the full process including interference effects between the Standard Model and Dark Matter (blue curve).


In addition, we present several other observables that exhibit different kinematic behavior for Standard Model and Dark Matter processes. Fig. 5-6 shows a comparison of the shapes of normalized differential cross sections for these variables. The distributions include the  \text{Min }M(t\bar{t})  (minimal invariant mass of the different resonant  t\bar{t}  pairs). This variable serves as a direct indicator of the Mediator mass and is expected to be a powerful discriminator. To characterize the global event properties, we present the invariant mass of the final particles  \hat{s}  and the scalar sum of the transverse momenta of all final-state particles  H_{T} . We also show the transverse momenta of the three hardest top quarks  p_{T}(t_{1}) ,  p_{T}(t_{2})  and  p_{T}(t_{3}) , as well as the minimum and maximum transverse momentum among the  t\bar{t}  pairs:  \text{Min }p_{T}(t\bar{t})  and  \text{Max }p_{T}(t\bar{t}) . From the Figures one can see that the presence of DM Mediator in the processes significantly changes the shapes and the behavior of the curves in comparison to the SM case. Therefore, the sensitivity can be significantly improved with multivariate analysis methods.





 Refer to caption 
 Refer to caption 
 Refer to caption 


Figure 5:  Normalized differential cross sections for  \text{Min }M(t\bar{t}) ,  \text{Max }M(t\bar{t}) ,  \hat{s} . The Standard Model process (red curve), the Dark Matter model with a scalar DM Mediator (blue curve).



 Refer to caption 
 Refer to caption 
 Refer to caption 
 Refer to caption 

 Refer to caption 
 Refer to caption 


Figure 6:  Normalized differential cross sections for  p_{T}(t_{1}) ,  p_{T}(t_{2}) ,  p_{T}(t_{3}) ,  H_{T} ,  \text{Min }p_{T}(t\bar{t}) ,  \text{Max }p_{T}(t\bar{t}) . The Standard Model process (red curve), the Dark Matter model with a scalar DM Mediator (blue curve).






4 Conclusion



In this work, we performed a phenomenological study of Dark Matter manifestations in processes with three and four top quarks at the LHC within simplified models with scalar and pseudoscalar DM Mediators. It was shown that the associated production of a DM Mediator with multiple top quarks has extremely small cross sections and remains beyond the current experimental sensitivity. At the same time, resonant production channels, where the Mediator decays into a top–antitop pair, demonstrate significantly higher prospects for observation.




The calculated cross sections for resonant DM Mediator production in final states with three and four top quarks reveal that the Dark Matter contribution can be comparable to or even exceed the Standard Model background, depending on Mediator type and coupling values. Moreover, the presence of positive interference effects with Standard Model amplitudes further enhances the total cross section in the four-top channel.




Differential cross-section distributions for key kinematic variables indicate distinctive signatures of Dark Matter processes, such as resonant structures in top–antitop invariant masses. These observables, together with an extended set of event-shape variables, can form the basis for powerful multivariate analyses aimed at disentangling Dark Matter signals from Standard Model backgrounds.




The obtained results emphasize the importance of multi-top-quark final states as a promising direction in collider Dark Matter searches. They can serve as a foundation for the optimization of future experimental strategies, helping to design more sensitive analyses in ongoing and upcoming runs of the LHC and future collider projects.




Acknowledgements.

This study was conducted within the 

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-2：评审所需材料不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-3：文献比较评审预算已耗尽，尚不能作出新颖性判断。
- NP-3：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_74958273c91a4fedb848c213: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- 被拒绝证据：card_67a58acd54449e053cec740e: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 1 次、失败 0 次、未执行 0 项、部分成功 2 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 0 次、失败 1 次、未执行 2 项。存在检索执行失败，且未获得可供核验的绑定材料；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-3：已记录检索执行：arxiv 成功 2 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- 部分单卡核验已保存，但查新点汇总未完成；局部核验不能替代最终裁定。
- NP-2 恢复停止：Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding.

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

- card_74958273c91a4fedb848c213：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- card_67a58acd54449e053cec740e：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- LightGCN: Simplifying and Powering Graph Convolution Network for Recommendation：[https://arxiv.org/pdf/2002.02126](https://arxiv.org/pdf/2002.02126)
- Enhancing Graph Collaborative Filtering with FourierKAN Feature Transformation：[https://arxiv.org/pdf/2406.01034](https://arxiv.org/pdf/2406.01034)
- FairFRESH: A Neuro-Symbolic Framework for Fair and Explainable Household Food Recommendation：[https://arxiv.org/pdf/2610.31506](https://arxiv.org/pdf/2610.31506)
- Designing for Ethical AI: HCI Feature Considerations to Improve Fairness and User Experience in AutoML use for Human Resources：[https://arxiv.org/pdf/2608.07477](https://arxiv.org/pdf/2608.07477)
- Loom: Hybrid Retrieval-Scoring Outfit Recommendation with Semantic Material Compatibility and Occasion-Aware Embedding Priors：[https://arxiv.org/pdf/2605.09830](https://arxiv.org/pdf/2605.09830)
- A Comparison for Non-Specialists of Workflow Steps and Similarity of Factor Rankings for Several Global Sensitivity Analysis Methods：[https://arxiv.org/pdf/2510.21579](https://arxiv.org/pdf/2510.21579)
- Manifestations of Dark Matter in processes with three and four Top-Quarks：[https://arxiv.org/pdf/2510.09428](https://arxiv.org/pdf/2510.09428)
- The vertical structure of debris discs and the role of disc gravity: A primer using a simplified model：[https://arxiv.org/pdf/2505.09578](https://arxiv.org/pdf/2505.09578)
- Sheaf-Inspired Structured Scoring Extensions of LightGCN for Collaborative Filtering：[https://arxiv.org/pdf/2611.17226](https://arxiv.org/pdf/2611.17226)
- On the Effectiveness of Resampling for Supervised Graph Anomaly Detection：[https://arxiv.org/pdf/2611.32598](https://arxiv.org/pdf/2611.32598)
- Proactive Dimension-Adaptive Denoising for Graph Collaborative Filtering via Representation Coherence：[https://arxiv.org/pdf/2611.11801](https://arxiv.org/pdf/2611.11801)
- DLS: Dual-Logic Graph Neural Networks with Chaos-Fuzzy Residuals for Robust Link Prediction：[https://arxiv.org/pdf/2611.22607](https://arxiv.org/pdf/2611.22607)
- POI Recommendation with LLM-Augmented Multi-Graph Learning and Contrastive Alignment：[https://arxiv.org/pdf/2608.16407](https://arxiv.org/pdf/2608.16407)
- Take a Step Back: A Dual-Granularity Raw Feature Empowered Intermediate Fusion Graph Convolutional Network for Multimodal Recommendation：[https://arxiv.org/pdf/2611.19974](https://arxiv.org/pdf/2611.19974)
- X-KGRank: A Knowledge Graph RAG Framework for Explainable Recommendations via Pattern Mining and LLM Re-Ranking：[https://arxiv.org/pdf/2608.01732](https://arxiv.org/pdf/2608.01732)
- GARDEN: Efficient GPU-Accelerated Billion-Scale GNN Training via Caching-Sampling-Batching Co-Design：[https://arxiv.org/pdf/2611.11043](https://arxiv.org/pdf/2611.11043)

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
| 任务读取、构建及补正审计 | research-runs/NP-2/T-1/attempt-1.json | [查看文件](<../research-runs/NP-2/T-1/attempt-1.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-1/attempt-1.json | [查看文件](<../research-runs/NP-3/T-1/attempt-1.json>) |

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
