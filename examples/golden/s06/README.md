# S06 · MobileNetV2

本例取移动分类网络的两个设计决策。检测头与分割网络留在本次范围外。输入为[本地 PDF](../../paper-samples/06-MobileNetV2.pdf) 的 v4，检索以[首次提交](https://arxiv.org/abs/1801.04381)的 2018-01-13 为排他上界。当前文本不能证明 v1 逐项相同。

## 逐点判断

- NP-1 看第 4 页表 1 和第 8 页 §6.4。先扩再缩描述主分支，捷径连接窄端描述另一条路径。允许两处合并作答。不能要求每个块都存在跳连。第 6 页图 6b 比较捷径位置。
- NP-2 看表 1、图 6a 和 §6.4。扩展空间保留非线性，收窄投影后取消激活。消融支持该模型里的选择，未证明任何低维激活都必然损失信息。
- 预选对照 1704.04861 在 NP-1 机制路线排第 3，进入轮询。1603.05027 在 NP-2 机制路线排第 10，另行补读。目标自身匹配三条路线，在排序前从候选剔除。
- 已有工作分别涉及深度可分离卷积、线性瓶颈及残差激活位置。仅凭这些摘要无法确认同一先例已同时给出窄端捷径、宽层逐通道过滤和线性收窄。

## 比较材料

- NP-1 · 轮询 · [1704.04861 MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications](https://arxiv.org/abs/1704.04861)
- NP-1 · 轮询 · [1712.04698 An Enhanced Hybrid MobileNet](https://arxiv.org/abs/1712.04698)
- NP-2 · 轮询 · [1511.02580 How far can we go without convolution: Improving fully-connected networks](https://arxiv.org/abs/1511.02580)
- NP-2 · 补读 · [1603.05027 Identity Mappings in Deep Residual Networks](https://arxiv.org/abs/1603.05027)

日期取 v1，题名与摘要可能含后续修订。仅作摘要级比较，未核验历史全文。[逐条比较](readings.json)与[检索回执](receipt.json)分开保存。[查新点](case.json)和[判例](calibration.json)用于分段校准。
