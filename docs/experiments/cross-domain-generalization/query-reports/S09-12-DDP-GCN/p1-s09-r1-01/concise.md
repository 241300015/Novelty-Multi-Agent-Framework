# 科技查新报告

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Abstract1 Introduction |
| 英文名称 | — |
| 编制日期 | 2026-11-30 |

## 一、查新目的

围绕项目所列查新点，检索公开文献并进行分析对比，评价其新颖性。

## 二、项目的科学技术要点

# DDP-GCN: Multi-Graph Convolutional Network for Spatiotemporal Trafic Forecasting
Kyungeun Lee<sup>1</sup>, Wonjong Rhee<sup>1,2∗</sup>
<sup>1</sup>GSCST, Seoul National University, Seoul, Republic of Korea
<sup>2</sup>GSAI & AIIS, Seoul National University, Seoul, Republic of Korea
<sup>∗</sup>Corresponding author: Wonjong Rhee, wrhee@snu.ac.kr
## Abstract
Trafic speed forecasting is one of the core problems in transportation systems. For a more accurate prediction, recent studies started using not only the temporal speed patterns but also the spatial information on the road network through the graph convolutional networks. Even though the road network is highly complex due to its non-Euclidean and directional characteristics, previous approaches mainly focused on modeling the spatial dependencies using the distance only. In this paper, we identify two essential spatial dependencies in trafic forecasting in addition to distance, direction and positional relationship, for designing basic graph elements as the fundamental building blocks. Using the building blocks, we suggest DDP-GCN (Distance, Direction, and Positional relationship Graph Convolutional Network) to incorporate the t

## 三、查新点

1. 提出面向有向道路网络的方向空间图元素，以道路链接方向差构造相对方向邻接矩阵，并将其用于图卷积以表征距离之外的方向依赖。

2. 提出基于链接向量延长线交会关系的位置空间图元素：保持链接起点和方向延长链接向量，按两条延长线的四种前后向交会类型分别构造无权邻接矩阵，以编码道路链接可能的连接路径及目的地位置关系。

3. 提出静态划分滤波器，将方向或距离邻接矩阵按相似特征拆分为多个分量；滤波器逐元素作用且各分量之和保持为原矩阵，并采用三角形滤波器平滑处理边界，以显式区分道路方向或距离范围。

## 四、查新范围要求

围绕所列查新点开展公开文献对比。结论限于本报告所列来源与实际取得的材料。

## 五、文献检索范围及检索策略

### （一）文献检索来源

arXiv

### （二）检索词

- 未提供关键词

### （三）检索式

1. ("directional adjacency matrix" OR "direction-aware graph") AND ("traffic forecasting" OR "road network")
2. ("angular difference" OR "orientation difference") AND ("graph adjacency" OR "edge weights")
3. ("directed graph convolution" OR "directional message passing") AND ("traffic forecasting" OR "road network")
4. ("directed line graph" OR "edge-based graph convolution") AND ("edge orientation" OR "directional adjacency")
5. ("oriented graph" OR "edge orientation") AND ("relative orientation" OR "message passing")
6. ("directed graph convolution" OR "incoming outgoing messages") AND "directional message passing"
7. ("traffic speed prediction" OR "traffic forecasting") AND ("road network" OR "spatial dependency")
8. ("graph convolution" OR "graph neural network") AND ("directed graph" OR "edge direction" OR "edge attributes")
9. ("traffic prediction" OR "traffic forecasting") AND ("spatial graph" OR "adaptive graph" OR "functional connectivity")
10. ("spatial graph convolution" OR "graph convolution") AND ("link intersection" OR "vector intersection" OR "positional adjacency")
11. ("ray intersection" OR "directed line intersection" OR "vector intersection") AND ("adjacency matrix" OR "binary relation")
12. ("spatial graph" OR "graph convolution") AND ("link direction" OR "relative position" OR "destination position")
13. ("directional adjacency matrix" OR "distance adjacency matrix") AND ("matrix partitioning" OR "triangular membership function" OR "partition of unity")
14. ("partition of unity" OR "fuzzy membership function" OR "triangular membership function") AND ("matrix decomposition" OR "element-wise transformation")
15. ("directional graph" OR "distance-based graph") AND ("graph partitioning" OR "multi-relational graph")
16. ("graph weight decomposition" OR "relation matrix decomposition") AND ("soft assignment" OR "soft partitioning" OR "fuzzy partitioning")
17. ("partition of unity" OR "fuzzy membership function") AND ("triangular basis function" OR "fuzzy partitioning")
18. ("multi-relational graph" OR "edge type decomposition") AND ("weighted adjacency matrix" OR "relation matrix decomposition")
19. ("soft graph partitioning" OR "fuzzy graph clustering" OR "soft edge clustering") AND ("traffic forecasting" OR "traffic prediction")
20. ("multi-relational graph" OR "multi-view graph") AND ("weighted adjacency matrix" OR "relation-specific adjacency")
21. ("continuous graph clustering" OR "fuzzy clustering") AND ("edge attributes" OR "distance-based graph")

### （四）元数据核验来源

未记录实际使用的元数据核验来源。

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

## 六、检索结果

未取得可用于对比的有效文献证据，不能据此认定相关文献不存在。

## 七、查新结论

### （一）整体查新总结

本次围绕《Abstract1 Introduction》的 3 个查新点开展文献比较。已记录检索来源：arXiv；本报告列出 0 篇可用于对比的文献，该数量不代表检索命中总量或完整覆盖。

查新点 1：评审所需材料不足，尚不能作出新颖性判断。

查新点 2：评审所需材料不足，尚不能作出新颖性判断。

查新点 3：评审所需材料不足，尚不能作出新颖性判断。

综上，本次查新的结论由上述逐点结果构成，适用范围限于已取得且已评审的材料；未读到、未提及及证据不足均不证明不存在相关研究。

证据与范围限制：候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。

### （二）逐点、逐篇评判

#### 查新点 1：提出面向有向道路网络的方向空间图元素，以道路链接方向差构造相对方向邻接矩阵，并将其用于图卷积以表征距离之外的方向依赖。

已有点级结论：评审所需材料不足，尚不能作出新颖性判断。

本次查新未得到有效证据。不能据此认定相关文献不存在。

#### 查新点 2：提出基于链接向量延长线交会关系的位置空间图元素：保持链接起点和方向延长链接向量，按两条延长线的四种前后向交会类型分别构造无权邻接矩阵，以编码道路链接可能的连接路径及目的地位置关系。

已有点级结论：评审所需材料不足，尚不能作出新颖性判断。

本次查新未得到有效证据。不能据此认定相关文献不存在。

#### 查新点 3：提出静态划分滤波器，将方向或距离邻接矩阵按相似特征拆分为多个分量；滤波器逐元素作用且各分量之和保持为原矩阵，并采用三角形滤波器平滑处理边界，以显式区分道路方向或距离范围。

已有点级结论：评审所需材料不足，尚不能作出新颖性判断。

本次查新未得到有效证据。不能据此认定相关文献不存在。

## 八、备注

1. 本报告由大语言模型生成，请注意。

- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
