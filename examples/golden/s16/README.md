# S16 · 面向大规模动态图的图神经网络优化机制研究

[本地学位论文](../../paper-samples/MF2033k6lC.pdf)共 90 页。使用 PDF 页序。第 1 页日期 2023-04-08 暂作排他上界，第 2 页答辩日期为占位符。公开日期与同研究 arXiv ID 未确认，自身召回不可计分，也未排尽同研究版本。

## 逐点判断

- NP-1 对应第三章 GSAERU。第 37–39 页区分摘要输入、原图重构目标和跨时刻的 GRU。第 49 页表 3-5 中 Pubmed 完整配置的 F1 为 0.844，仅移去 GRU 时为 0.711。这一对照只支持该配置下的比较。
- NP-2 对应第四章 DSGNN。第 59 页算法 4.1 按估计度分配流入边。第 61 页式 4-4 在工作节点内合并损失，第 62 页式 4-5 才跨节点聚合。按论文描述记录同步步骤，梯度计算的实现可行性未验证。
- NP-1 对照 1809.02657 在效果路线排第 49。NP-2 对照 2010.05337 在直接和效果路线排第 91 和 29。两篇均为补读。分区路线提出的副本合并问题只作阅读提示，不能替代本地损失聚合的核对。
- 现有摘要分别涉及摘要图嵌入、动态图预测、流式边划分和分布式训练。仍缺少单篇先例覆盖任一点全部关系的证据。两章共享图摘要技术，应分别判断。

## 比较材料

- NP-1 · 轮询 · [2207.01189 Learning node embeddings via summary graphs: a brief theoretical analysis](https://arxiv.org/abs/2207.01189)
- NP-1 · 补读 · [1809.02657 dyngraph2vec: Capturing Network Dynamics using Dynamic Graph Representation Learning](https://arxiv.org/abs/1809.02657)
- NP-2 · 轮询 · [2203.12721 Out-of-Core Edge Partitioning at Linear Run-Time](https://arxiv.org/abs/2203.12721)
- NP-2 · 补读 · [2010.05337 DistDGL: Distributed Graph Neural Network Training for Billion-Scale Graphs](https://arxiv.org/abs/2010.05337)

日期取 v1，题名与摘要可能含后续修订。仅作摘要级比较，未核验历史全文。[逐条比较](readings.json)与[检索回执](receipt.json)分开保存。[查新点](case.json)和[判例](calibration.json)用于分段校准。
