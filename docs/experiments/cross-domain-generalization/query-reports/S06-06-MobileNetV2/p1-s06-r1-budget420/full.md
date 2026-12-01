# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | MobileNetV2: Inverted Residuals and Linear Bottlenecks |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T07:19:29+00:00 |
| 材料所属时间 | 2026-11-30T06:53:29+00:00 至 2026-11-30T07:19:28+00:00 |
| 查新范围 | 论文相关技术领域 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# MobileNetV2: Inverted Residuals and Linear Bottlenecks
Mark Sandler Andrew Howard Menglong Zhu Andrey Zhmoginov Liang-Chieh Chen Google Inc.
{sandler, howarda, menglong, azhmogin, lcchen}@google.com
## Abstract
In this paper we describe a new mobile architecture, MobileNetV2, that improves the state of the art performance of mobile models on multiple tasks and benchmarks as well as across a spectrum of different model sizes. We also describe efficient ways of applying these mobile models to object detection in a novel framework we call SSDLite. Additionally, we demonstrate how to build mobile semantic segmentation models through a reduced form of DeepLabv3 which we call Mobile DeepLabv3.
is based on an inverted residual structure where the shortcut connections are between the thin bottleneck layers. The intermediate expansion layer uses lightweight depthwise convolutions to filter features as a source of non-linearity. Additionally, we find that it is important to remove non-linearities in the narrow layers in order to maintain representational power. We demonstrate that this improves performance and provide an intuition that led to this design.
Finally, our approach allows decou

---

## 二、项目科学技术要点

- 提出倒置残差与线性瓶颈模块：将低维输入表示扩展到高维，经逐通道深度卷积处理后线性投影回低维，并在薄瓶颈层之间设置快捷连接。
- 提出面向移动端推理的分块累加实现：利用瓶颈块内部变换逐通道的性质，将中间张量拆分为多个块并逐块计算、累加，从而避免完整物化大型中间张量。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s06-r1-budget420 |
| 输入来源 | mineru |
| 页数 | 14 |
| 参考文献数量 | 51 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出倒置残差与线性瓶颈模块：将低维输入表示扩展到高维，经逐通道深度卷积处理后线性投影回低维，并在薄瓶颈层之间设置快捷连接。 | We propose an inverted residual with linear bottleneck module: a low-dimensional input representation is expanded, processed by depthwise convolution, and linearly projected back to a low-dimensional representation, with shortcut connections between thin bottleneck layers. |
| NP-3 | 提出面向移动端推理的分块累加实现：利用瓶颈块内部变换逐通道的性质，将中间张量拆分为多个块并逐块计算、累加，从而避免完整物化大型中间张量。 | We propose a chunked accumulation implementation for mobile inference: exploiting the per-channel nature of the bottleneck block's inner transformation, the intermediate tensor is split into chunks that are computed and accumulated sequentially, avoiding full materialization of large intermediate tensors. |

最终落盘查新点：2 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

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
  - `(all:"inverted residual" OR all:"linear bottleneck") AND (all:"depthwise convolution" OR all:"shortcut connection")`（arxiv；有命中）
  - `all:"depthwise separable convolution" AND (all:"pointwise convolution" OR all:"channel expansion")`（arxiv；部分成功）
  - `(all:"bottleneck residual block" OR all:"thin bottleneck") AND (all:"efficient convolutional neural network" OR all:"computational efficiency")`（arxiv；零命中）
- **NP-3**
  - `(all:"mobile inference" OR all:"edge inference") AND (all:"chunked computation" OR all:"tiled computation" OR all:"memory-efficient inference")`（arxiv；零命中）
  - `(all:"depthwise convolution" OR all:"channel-wise convolution") AND (all:"partial sum accumulation" OR all:"tiled convolution" OR all:"streaming computation")`（arxiv；零命中）
  - `(all:"activation memory optimization" OR all:"peak memory reduction") AND (all:"operator fusion" OR all:"layer fusion" OR all:"activation recomputation")`（arxiv；零命中）
  - `(all:"tensor tiling" OR all:"chunked execution" OR all:"streaming execution") AND (all:"partial sum accumulation" OR all:"output accumulation")`（arxiv；零命中）
  - `(all:"loop tiling" OR all:"blocked computation" OR all:"tiled execution") AND (all:"intermediate tensor" OR all:"partial sums")`（arxiv；零命中）
  - `(all:"activation memory" OR all:"peak memory") AND (all:"memory planning" OR all:"activation scheduling" OR all:"tensor lifetime")`（arxiv；有命中）
  - `(all:"tensor chunking" OR all:"tensor partitioning") AND (all:"sequential execution" OR all:"partial sum accumulation")`（arxiv；零命中）
  - `(all:"operator-level streaming" OR all:"streaming execution") AND (all:"tensor tiling" OR all:"loop tiling")`（arxiv；零命中）
  - `(all:"neural network memory scheduling" OR all:"tensor memory planning") AND (all:"peak memory usage" OR all:"intermediate tensor memory")`（arxiv；零命中）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-R2-COUNT-1 | research_gap | 2 | 因该查新点最终有效证据为 0（目标至少 1 项），需补足能够核验主张的文献证据。研究移动端或受限内存推理中通过分块、流式执行或中间激活管理降低峰值内存的实现机制；重点寻找明确描述中间张量拆分为较小块、逐块执行变换并累加输出的证据，并核实其对逐通道内部变换及相邻非逐通道算子尺寸关系的条件。此前英文初检已对移动/边缘推理与分块计算、逐通道卷积与累加、激活内存优化等术语组合进行成功查询但无候选；本任务扩大到实现机制及内存行为的关联，不重复原有查询组合。 |
| NP-3 | T-R2-QUERY-1 | replan_query | 2 | 因此前英文检索在 arXiv 上成功执行但零候选，改从更一般的神经网络执行内存调度、张量分块处理与算子级流式执行机制开展研究，而非重复移动/边缘推理中的分块或平铺计算、深度卷积与分块累加、激活内存优化等已尝试方向。需要寻找可用于比较的研究证据，重点考察是否存在将内部中间张量拆分后顺序处理、逐块累加输出并减少峰值中间存储的机制，以及其适用条件；本任务仅规划新的研究方向，不预设存在相关文献或作出新颖性裁定。 |

### 5.5 元数据核验来源

arxiv、Crossref、DataCite、DOI.org

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 2 轮检索计划，生成 10 张原始证据卡；Validator 通过 9 张，报告采用 8 张，拒绝 1 张。

### 6.2 相关文献

### card_9ea4918aaaa1640ccbd2cd8e · Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation

- 查新点：NP-1
- 主要贡献：将可逆层与 MobileNetV2 风格的 MBConv 结合，用于 3D U-Net 脑肿瘤分割，以降低训练时激活内存并支持更大体积或更深、更宽的模型；文中也说明了倒置瓶颈的扩展、深度卷积处理及投影回低维的结构。
- 相关性：0.96
- 置信度：0.98
- 来源：
  - Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation：10.1007/978-3-030-72087-2_34
    - 引文：The second important feature of the MBConvBlock is the inverted residual with linear bottleneck block. In a conventional bottleneck block found in residual architectures such as ResNet-50 [9], the input to the block has a large number of channels and undergoes dimensionality reduction from convolutional layers with reduced number of channels before the final convolutional layer restores the original dimensionality. In an inverted residual block, the input has low dimensionality but the first convolutional layer consists of a pointwise convolution that results in expansion to a higher number of channels where the increase in dimensionality is given by a parameter called the expand ratio. This is followed by a depthwise separable convolution with the depthwise convolution occurring in the
    - 位置：artifact parsed_77ed899cea089f1d783a7d9d chars:12628-13425
  - Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation：10.1007/978-3-030-72087-2_34
    - 引文：high dimensional space and the subsequent pointwise convolution projecting back into the lower dimensional space. This inverted bottleneck results in fewer number of parameters than a standard bottleneck block but also reduces the representational capacity of the network. To compensate for this, the nonlinear ReLU activation after the final convolutional layer is eliminated which was shown to improve accuracy in [16].
    - 位置：artifact parsed_77ed899cea089f1d783a7d9d chars:13426-13847
  - Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation：10.1007/978-3-030-72087-2_34
    - 引文：We propose combining memory saving techniques with traditional U-Net architectures to increase the complexity of the models on the Brain Tumor Segmentation (BraTS) challenge. The BraTS challenge consists of a 3D segmentation of a 240x240x155x4 input image into a set of tumor classes. Because of the large volume and need for 3D convolutional layers, this task is very memory intensive. To address this, prior approaches use smaller cropped images while constraining the model's depth and width. Our 3D U-Net uses a reversible version of the mobile inverted bottleneck block defined in MobileNetV2, MnasNet and the more recent EfficientNet architectures to save activation memory during training. Using reversible layers enables the model to recompute input activations given the outputs of that
    - 位置：artifact abs_7d5281042d80d6b55b37df9f chars:0-795

### card_68ee9894032b19ae544a3422 · DIR-BHRNet: A Lightweight Network for Real-time Vision-based Multi-person Pose Estimation on Smartphones

- 查新点：NP-1
- 主要贡献：提出用于智能手机实时多人姿态估计的轻量网络 DIR-BHRNet：设计加入额外深度卷积和快捷连接的 DIR 模块，并通过重配各分支卷积块数量构建计算量分布更均衡的 BHRNet；还在 Android 手机上实现并评估该网络。
- 相关性：0.88
- 置信度：0.98
- 来源：
  - DIR-BHRNet: A Lightweight Network for Real-time Vision-based Multi-person Pose Estimation on Smartphones：https://arxiv.org/pdf/2407.13777
    - 引文：In this work, we propose a novel lightweight network, DIR-BHRNet, for real-time multi-person pose estimation on smartphones.<br>Specifically, we design a new convolution module, DIR, by adding an extra depthwise convolution and shortcut connection to enhance the spatial feature for improving accuracy.<br>Furthermore, we propose a novel network structure, BHRNet, to balance the distribution of computational costs and reduce computational costs by reconfiguring the number of convolutional blocks.<br>We integrate the DIR module and BHRNet structure to build the novel lightweight network, DIR-BHRNet, for real-time MPPE.
    - 位置：artifact parsed_9fce8589802f803a61d34141 chars:42432-43046
  - DIR-BHRNet: A Lightweight Network for Real-time Vision-based Multi-person Pose Estimation on Smartphones：https://arxiv.org/pdf/2407.13777
    - 引文：adds an extra depthwise 3x3 convolution (D-Conv  3\times 3 ) and a shortcut connection into the well-known Inverted Residual for improving accuracy with a negligible increase of computational cost, as shown in Figure 2.<br>In this subsection, we first address the basic of Inverted Residual and then the details of the DIR module.
    - 位置：artifact parsed_9fce8589802f803a61d34141 chars:11188-11515
  - DIR-BHRNet: A Lightweight Network for Real-time Vision-based Multi-person Pose Estimation on Smartphones：https://arxiv.org/pdf/2407.13777
    - 引文：for each branch at every stage of an HRNet-structured network, we reconfigure the number of convolutional blocks so the computational cost on each branch is approximately equal.<br>In this work, we design a 4-stage Balanced HRNet architecture as the original HRNet, which performs a balanced computational cost on each branch, as shown in Table I.
    - 位置：artifact parsed_9fce8589802f803a61d34141 chars:16754-17098
  - DIR-BHRNet: A Lightweight Network for Real-time Vision-based Multi-person Pose Estimation on Smartphones：https://arxiv.org/pdf/2407.13777
    - 引文：To evaluate the latency of our methods, we test DIR-HRNet and DIR-BHRNet on Android smartphones with the input sizes of  256  \times  256 ,  384  \times  384  and  512  \times  512 .<br>We measure the frames per second of these methods on Android smartphones, as the results in Table VIII.<br>The DIR-HRNet with an input size of  384  \times  384  performs 10.8 FPS, 13.2 FPS, and 13.7 FPS on the Android smartphones Redmi K40, Xiaomi 10, and Xiaomi 12, respectively.<br>For the same setup, DIR-BHRNet performs a reasonable speed of 10.5 FPS, 11.4 FPS, and 11.8 FPS for real-time MPPE.<br>In summary, DIR-HRNet and DIR-BHRNet perform real-time MPPE with a speed of more than 10 FPS on the current mainstream smartphones.
    - 位置：artifact parsed_9fce8589802f803a61d34141 chars:41695-42403

### card_713142695873a40e5ea55c82 · HierLight-YOLO: A Hierarchical and Lightweight Object Detection Network for UAV Photography

- 查新点：NP-1
- 主要贡献：提出面向无人机小目标检测的轻量化 YOLOv8 架构 HierLight-YOLO，包含层级特征融合网络 HEPAN、倒置残差深度卷积块 IRDCB、轻量下采样模块 LDown 和专用小目标检测头；文中报告 IRDCB 相较 C2f 减少参数量，并在 VisDrone2019 上评估整体检测表现。
- 相关性：0.96
- 置信度：0.98
- 来源：
  - HierLight-YOLO: A Hierarchical and Lightweight Object Detection Network for UAV Photography：https://arxiv.org/pdf/2509.22365
    - 引文：Lightweight Network Optimization: Our redesigned Inverted Residual Depthwise Convolution Block (IRDCB) module combines depthwise separable convolutions [26] with an inverted residual structure [20], achieving 22.1% fewer parameters than the original C2f module while maintaining comparable accuracy.<br>The introduced Lightweight Downsample (LDown) module further reduces parameter count by 11.4% through optimized channel compression, enabling real-time operation on edge devices with limited computational resources.
    - 位置：artifact parsed_32058fabfd2d20adec8baf44 chars:7271-7786
  - HierLight-YOLO: A Hierarchical and Lightweight Object Detection Network for UAV Photography：https://arxiv.org/pdf/2509.22365
    - 引文：Expand Phase. An 1×1 convolution projects input channels  c_{1}  to expanded dimension  c^{*}=\lfloor c_{1}t\rfloor  (expansion factor  t\geq 1 ). This operation achieves dual objectives: (1) preventing the feature degradation through richer channel space, which enhances fine-grained detail capture in subsequent depthwise convolutions; (2) improving the computation efficiency, as the 1×1 convolution cost ( c_{1}c^{*}HW ) substantially lower than standard convolution ( k^{2}c_{1}c^{*}HW  for kernel size  k ).
    - 位置：artifact parsed_32058fabfd2d20adec8baf44 chars:20649-21162
  - HierLight-YOLO: A Hierarchical and Lightweight Object Detection Network for UAV Photography：https://arxiv.org/pdf/2509.22365
    - 引文：Filter Phase. The  c^{*}HW  expanded features are input into dual-layer depthwise convolution (DWConv) with the group number  c^{*}  in each layer, implementing channel-wise spatial filtering.<br>The computation complexity of our channel spatial filtering DWConv is  c^{*}k^{2}HW , which achieves a significant computaitonal efficiency improvement from the standard convolution with complexity  c^{*2}k^{2}HW .<br>Additionally, it enhances nonlinear representation through two independent spatial filtering operations using 3×3 kernels with stride 1 and padding 1, effectively capturing complex local patterns such as edges and textures while mitigating gradient vanishing in deep networks.
    - 位置：artifact parsed_32058fabfd2d20adec8baf44 chars:21172-21856
  - HierLight-YOLO: A Hierarchical and Lightweight Object Detection Network for UAV Photography：https://arxiv.org/pdf/2509.22365
    - 引文：Compress Phase. The filtered features  c^{*}HW  are compressed back to the object channel number  c_{2}  via a 1×1 convolution, which simultaneously performs feature selection and dimensionality alignment.<br>This operation functions as an efficient channel attention mechanism, where learnable kernels selectively preserve shallow spatial detail channels critical for small object detection while suppressing redundant background textures.<br>The transformation ensures output compatibility ( c_{2}  channels) for subsequent fusion operations with other backbone features, maintaining both representational quality and architectural flexibility.
    - 位置：artifact parsed_32058fabfd2d20adec8baf44 chars:21866-22506
  - HierLight-YOLO: A Hierarchical and Lightweight Object Detection Network for UAV Photography：https://arxiv.org/pdf/2509.22365
    - 引文：Residual Connection. The module implements a conditional residual path governed by channel dimensions,
    - 位置：artifact parsed_32058fabfd2d20adec8baf44 chars:22516-22618
  - HierLight-YOLO: A Hierarchical and Lightweight Object Detection Network for UAV Photography：https://arxiv.org/pdf/2509.22365
    - 引文：where  \mathbf{x}_{\text{in}}  is the input feature with dimension  c_{1} , and  \mathbf{x}_{\text{out}}  is the output feature with dimension  c_{2} .<br>This design provides dual-mode operation: identity mapping with skip connection when  c_{1}=c_{2}  to preserve gradient flow in deep networks; and pure transformation when channel dimensions mismatch (e.g., during cross-level feature fusion), ensuring optimal feature adaptation throughout the network hierarchy.
    - 位置：artifact parsed_32058fabfd2d20adec8baf44 chars:22823-23287

### card_375cd9070d616d915f0dc330 · Group-Shared Low-Rank Approximation for Mobile-Efficient Pointwise Convolutions in Large-Kernel CNNs

- 查新点：NP-1
- 主要贡献：提出 Channel Group-Shared（CGS）低秩近似，通过在通道组间共享投影矩阵并为各通道组设置可缩放对角矩阵，减少大核 CNN 点卷积的参数与存储开销，以支持边缘部署。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - Group-Shared Low-Rank Approximation for Mobile-Efficient Pointwise Convolutions in Large-Kernel CNNs：https://arxiv.org/pdf/2608.26069
    - 引文：Access Memory (RAM)). To overcome this, we propose Channel Group-Shared (CGS) low-rank approximation, a novel Singular Value Decomposition (SVD)-based parameter-sharing strategy. CGS constructs a structured low-rank paradigm isomorphic to SVD decomposition, comprising shared (high-parameter-cost) down/up-projection matrices across channel groups within a layer and channel-group-specific (low-parameter-cost) scalable diagonal matrices. This group-sharing design achieves significant parameter reduction. Extensive experiments demonstrate that large-kernel CNNs (RepLKNet, ConvNeXt, SLaK) enhanced with CGS strike an empirically favorable balance between competitive performance and substantially reduced storage costs. Crucially, by alleviating storage constraints, reducing memory bandwidth
    - 位置：artifact abs_e26127a2ac2ffb6652ff2e98 chars:800-1594
  - Group-Shared Low-Rank Approximation for Mobile-Efficient Pointwise Convolutions in Large-Kernel CNNs：https://arxiv.org/pdf/2608.26069
    - 引文：Large-kernel Convolutional Neural Networks (CNNs) deliver remarkable performance in vision tasks by significantly expanding receptive fields, yet their quadratic parameter growth critically impedes storage-efficient edge deployment. While existing efficient architectures adopt parameter-efficient depthwise separable convolution backbones that leverage techniques like low-rank approximation and weight sharing to compress depthwise convolutions, we identify a critical oversight: pointwise convolutions dominate parameter volume (>87% in models like RepLKNet-31B) and constitute the primary deployment bottleneck on resource-constrained edge devices. This results in prohibitive storage costs and severe memory-loading constraints on resource-limited devices (e.g., smartphones with 4-12 GB Random
    - 位置：artifact abs_e26127a2ac2ffb6652ff2e98 chars:0-799

### card_25891e1efa6ae8e2a4c52c4b · EDEA: Efficient Dual-Engine Accelerator for Depthwise Separable Convolution with Direct Data Transfer

- 查新点：NP-1
- 主要贡献：提出用于深度可分离卷积的双引擎硬件加速器，旨在充分利用深度卷积与逐点卷积处理单元，并通过合并两者之间的非卷积操作减少中间数据访问。
- 相关性：0.76
- 置信度：0.97
- 来源：
  - EDEA: Efficient Dual-Engine Accelerator for Depthwise Separable Convolution with Direct Data Transfer：10.1109/SOCC62300.2024.10737823
    - 引文：Depthwise separable convolution (DSC) has emerged as a crucial technique, especially for resource-constrained devices. In this paper, we propose a dual-engine for the DSC hardware accelerator, which enables the full utilization of depthwise convolution (DWC) and pointwise convolution (PWC) processing elements (PEs) in all DSC layers. To determine the optimal dataflow, data reuse, and configuration of the target architecture, we conduct a design space exploration using MobileNetV1 with the CIFAR10 dataset. In the architecture, we introduce an additional non-convolutional unit, which merges the dequantization, batch normalization (BN), ReLU, and quantization between DWC and PWC into a simple fixed-point multiplication and addition operation. This also reduces the intermediate data access
    - 位置：artifact abs_5918e59d4163c7e08577a71f chars:0-796
  - EDEA: Efficient Dual-Engine Accelerator for Depthwise Separable Convolution with Direct Data Transfer：10.1109/SOCC62300.2024.10737823
    - 引文：between the DWC and PWC, enabling streaming operation and reducing latency. The proposed DSC dual-engine accelerator is implemented using the 22nm FDSOI technology from GlobalFoundries, occupying an area of 0.58 $mm^2$. After signoff, it can operate at 1 GHz at TT corner, achieving a peak energy efficiency of 13.43 TOPS/W with a throughput of 973.55 GOPS with 8-bit precision. The average energy efficiency of all DSC layers on MobileNetV1 is 11.13 TOPS/W, demonstrating substantial hardware efficiency improvements for DSC-based applications.
    - 位置：artifact abs_5918e59d4163c7e08577a71f chars:797-1342

### card_5bd124d909a8d5d2c6f3dfc7 · LATTICE: Constraint-Directed Scheduling, Memory Planning, and Pipeline Refinement for NPUs

- 查新点：NP-3
- 主要贡献：提出 LATTICE 确定性 NPU 编译流程，依次通过内存压力感知拓扑调度调整缓冲区生命周期、物化分层内存布局及溢出/重载计划，并在保留该内存计划约束的前提下优化流水线时序；论文报告该方法降低峰值内存、DDR 流量和溢出次数。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - LATTICE: Constraint-Directed Scheduling, Memory Planning, and Pipeline Refinement for NPUs：https://arxiv.org/pdf/2607.17422
    - 引文：Constraint-directed NPU compilation.<br>We present Lattice, a deterministic MPAS–DLR–CPE pipeline in which DLR<br>exports an explicit memory-plan contract and CPE recovers compute–transfer<br>overlap without invalidating the selected placement or spill/reload<br>behavior.
    - 位置：artifact parsed_f17adb2d6c3f20f080fafb78 chars:7017-7277
  - LATTICE: Constraint-Directed Scheduling, Memory Planning, and Pipeline Refinement for NPUs：https://arxiv.org/pdf/2607.17422
    - 引文：End-to-end gains with independent validity evidence.<br>Among four evaluated baselines, Lattice achieves the best or tied-best<br>result in all 24 workload–metric comparisons.<br>Relative to the best evaluated external method for each workload and<br>metric, it reduces peak memory, extra DDR traffic, spill count, and modeled<br>makespan by 18.3% lower, 20.4% lower,<br>14.1% lower, and 16.3% lower, respectively.<br>Controlled Ignore/Freeze/CPE diagnostics and an independent verifier<br>establish that these gains come from executable, plan-preserving schedules.
    - 位置：artifact parsed_f17adb2d6c3f20f080fafb78 chars:7286-7827
  - LATTICE: Constraint-Directed Scheduling, Memory Planning, and Pipeline Refinement for NPUs：https://arxiv.org/pdf/2607.17422
    - 引文：The two observations expose a directed compiler interface:<br>command order shapes lifetime geometry, memory planning materializes<br>that geometry into physical execution constraints, and timing refinement must<br>inherit those constraints. Lattice realizes this interface through three<br>deterministic stages. Mpas selects a memory-aware legal order before address<br>binding; Dlr converts the resulting lifetime geometry into tiered placement,<br>lifecycle and spill/reload events, and plan-induced reuse constraints; and<br>Cpe refines only the resource-order freedom left by the fixed memory plan,<br>accepting candidates that improve timing and pass independent verification.
    - 位置：artifact parsed_f17adb2d6c3f20f080fafb78 chars:14020-14678

### card_1e8811a34b796fc9fb2db06e · Memory Planning for Deep Neural Networks

- 查新点：NP-3
- 主要贡献：提出 MemoMalloc，通过运行时捕获内存分配并关联到高层源操作，再由静态分析构建分配计划，以优化 DNN 推理中的内存分配延迟。
- 相关性：0.72
- 置信度：0.97
- 来源：
  - Memory Planning for Deep Neural Networks：https://arxiv.org/pdf/2203.00448
    - 引文：We study memory allocation patterns in DNNs during inference, in the context of large-scale systems. We observe that such memory allocation patterns, in the context of multi-threading, are subject to high latencies, due to \texttt{mutex} contention in the system memory allocator. Latencies incurred due to such \texttt{mutex} contention produce undesirable bottlenecks in user-facing services. Thus, we propose a "memorization" based technique, \texttt{MemoMalloc}, for optimizing overall latency, with only moderate increases in peak memory usage. Specifically, our technique consists of a runtime component, which captures all allocations and uniquely associates them with their high-level source operation, and a static analysis component, which constructs an efficient allocation "plan". We
    - 位置：artifact abs_4bb78fb6581a75f096d703f0 chars:0-795
  - Memory Planning for Deep Neural Networks：https://arxiv.org/pdf/2203.00448
    - 引文：present an implementation of \texttt{MemoMalloc} in the PyTorch deep learning framework and evaluate memory consumption and execution performance on a wide range of DNN architectures. We find that \texttt{MemoMalloc} outperforms state-of-the-art general purpose memory allocators, with respect to DNN inference latency, by as much as 40\%.
    - 位置：artifact abs_4bb78fb6581a75f096d703f0 chars:796-1135

### card_3c00d02f04c26773b2a164cd · Fast and Scalable Abstract Interpretation for Deep Neural Networks

- 查新点：NP-3
- 主要贡献：提出 Scepter 框架，通过结构语义专门化深度神经网络抽象解释器：先组合连续操作的结构计算，再生成可执行张量程序，以提升分析效率和可扩展性。
- 相关性：0.68
- 置信度：0.97
- 来源：
  - Fast and Scalable Abstract Interpretation for Deep Neural Networks：https://arxiv.org/pdf/2611.33259
    - 引文：Abstract interpretation can certify properties of Deep Neural Networks (DNNs), but precise analyses remain expensive. General implementations repeat work when analyzing the same architecture under different inputs and properties. Interleaving this work with numerical operations limits GPU utilization and restricts how much of the analysis a tensor compiler can process together. We present Scepter, a framework for specializing DNN abstract interpreters through structural semantics. The semantics determine the structure of intermediate abstract values while deferring their numerical evaluation. Structural computations from successive operations can therefore be performed together before certification, generating an executable tensor program. With the abstract interpreter and DNN
    - 位置：artifact abs_89086a219e1ee1d995bf8057 chars:0-787
  - Fast and Scalable Abstract Interpretation for Deep Neural Networks：https://arxiv.org/pdf/2611.33259
    - 引文：geometric-mean speedups over Neuton range from 11.9x to 44.4x across eight analyses, with a 2.60x geometric-mean reduction in peak memory. In an input-splitting case study, Scepter proves 68 properties for which the baselines time out. Code: https://github.com/uiuc-focal-lab/constraintflow.git
    - 位置：artifact abs_89086a219e1ee1d995bf8057 chars:1576-1870

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 6 | 有证据 |
| NP-3 | 3 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-3 | T-1 | completed | 0 |
| NP-3 | T-R2-COUNT-1 | completed | 3 |
| NP-3 | T-R2-QUERY-1 | completed | 0 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 11 | 11 | 27 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 10 |
| Validator 通过卡 | 9 |
| 最终 accepted 卡 | 9 |
| 拒绝记录 | 1 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_b16d05e6e267ac24c5e91803 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有卡片中，F1 的部分机制有文献依据：一篇文献明确描述低维输入经逐点卷积扩展、在高维空间进行深度卷积并投影回低维，且指出最终卷积后移除 ReLU；另一篇作者方法描述了通道扩展、逐通道深度卷积及 1×1 卷积压缩，但未确认压缩是否为线性投影。其余相关卡片对完整流程的判断为未知，不能据此认定存在差异。F2 的快捷连接端点在可用判断中均未获确认。现有材料也未证明同一篇参考文献披露了目标所述完整组合；由于关键连接位置及部分线性投影属性尚未核实，无法据此作出新颖性裁定。 | technical_error | 0 | 17 |
| NP-3 | insufficient_evidence | — | 现有卡片均为 unknown：所读材料分别涉及缓冲区生命周期与内存规划、张量分配，以及按独立神经元组处理和中间张量释放。这些内容可说明相关工作关注推理内存管理，但不能据此确认或排除目标所述的中间张量分块执行、逐块累加及其算子适用条件。现有证据也未显示任何一篇参考文献披露了这些特征的完整组合；由于关键机制尚未核实，不能据此作出新颖性裁定。 | semantic_evidence | 0 | 21 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_9ea4918aaaa1640ccbd2cd8e | completed | usable | 已读材料明确说明该文采用的 MBConv 倒置瓶颈：低维输入经逐点卷积扩展，在高维空间进行深度可分离卷积，再经逐点卷积投影回低维；并说明最终卷积后移除 ReLU。材料还描述了可逆层的通道拆分与加法重构机制，以及 MBConv 在该文 U-Net 编码器中的使用。已读内容未明确说明 MBConv 内部快捷连接是否直接连接薄瓶颈层，因此该连接细节仍无法确认。 |
| card_68ee9894032b19ae544a3422 | completed | usable | 已读材料明确说明 DIR 模块在 Inverted Residual 中加入额外深度卷积，并在两个标准卷积之间增加快捷连接；也介绍了其基本 Inverted Residual 组成。可据此比较深度卷积及快捷连接的局部设计，但材料没有确认低维输入扩展、高维表示、线性投影回低维的完整机制，也未说明快捷连接是否直接连接薄瓶颈层而非扩展层。 |
| card_713142695873a40e5ea55c82 | completed | usable | 已读摘要及方法部分可用于比较 IRDCB 的扩展、逐通道深度卷积过滤、压缩流程和条件残差连接。原文明确给出扩展与过滤机制，但压缩仅说明为 1×1 卷积，未确认其为线性投影；残差连接仅在输入输出通道相同时启用，未明确其连接位置是否为薄瓶颈层。因此材料支持有限的机制比较，仍有关键条件未确认。 |
| card_375cd9070d616d915f0dc330 | completed | partially_usable | 已读摘要可用于有限比较：确认该文提出面向大核 CNN 点卷积的 CGS 低秩近似，并采用跨通道组共享的下投影/上投影矩阵及组特定可缩放对角矩阵以减少参数和存储开销。摘要未说明低维输入扩展后经深度卷积再线性投影回低维的完整模块机制，也未说明薄瓶颈层之间的快捷连接；这些特征与该文方法的关系仍无法由已读材料确定。 |
| card_25891e1efa6ae8e2a4c52c4b | completed | partially_usable | 已读摘要及正文片段可用于有限比较：该文明确讨论深度卷积（DWC）与逐点卷积（PWC）的串接、两者之间的批归一化、ReLU及量化处理，并说明其硬件双引擎和中间数据传输机制。材料未确认低维输入扩展、高维深度卷积后线性投影回低维的模块机制，也未描述薄瓶颈层之间的快捷连接；因此这些结构特征仍无法据此判断。 |
| card_5bd124d909a8d5d2c6f3dfc7 | completed | partially_usable | 已读材料可用于比较 LATTICE 对 NPU 命令 DAG 的生命周期调度、分层内存放置及溢出/重载计划管理，并确认其报告降低峰值内存等效果。已读正文描述的是缓冲区驻留、地址复用约束和调度优化；没有确认将内部中间张量拆成拼接块并逐块执行，也没有确认逐块累加输出、仅保留一个中间块或相关算子条件。 |
| card_1e8811a34b796fc9fb2db06e | completed | partially_usable | 已读材料可用于有限比较 MemoMalloc 的 DNN 推理内存管理方式：其通过运行时捕获分配及静态内存规划，为中间张量安排内存，并讨论峰值与平均内存使用。已读内容未确认将某个内部中间张量拆成较小块顺序执行，也未确认逐块累加输出或相应的逐通道算子及尺寸比例条件；因此不能据此判断这些具体机制是否存在于未读部分。 |
| card_3c00d02f04c26773b2a164cd | completed | partially_usable | 已读材料可用于有限比较：论文说明 Scepter 将抽象解释中的结构计算与数值计算分离，并通过张量编译、内存规划及按独立神经元组处理来减少存储或提前释放大型中间张量；还报告峰值 GPU 内存降低。已读内容未确认将某个内部中间张量拆成较小张量后逐块执行并累加，也未说明逐通道变换及相邻算子的尺寸比例条件。 |

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | complete | passed | — |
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
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | NP-3；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-3；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |
| reviewer.model | NP-1；— | model.transport | Reviewer execution incomplete | incomplete | restore_checkpoint |
| — | NP-3；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-1 | review.missing_features | stop | not_requested | — | An explicit execution budget denial prevents automatic continuation. |
| 1 | NP-3 | evidence.missing | research_gap | planned | T-R2-COUNT-1 | NP-3 当前有效证据为 0，低于所需的 1 项，需补足至少 1 项可用于核验该技术主张的证据。此前英文初检已覆盖移动/边缘推理中的分块或分块计算、逐通道卷积与累加，以及激活内存优化等方向，查询均成功但未产生候选；本次应转向更广泛的相关研究脉络，核查移动端或受限内存推理中以分块、流式执行或中间激活管理降低峰值内存的实现，并寻找能具体说明中间张量分块处理、分块输出累加及其算子条件的文献证据。该方向扩展到实现机制与内存行为的关联，不重复此前的术语组合检索。 |
| 1 | NP-3 | coverage.no_match | replan_query | planned | T-R2-QUERY-1 | 此前英文检索在 arXiv 上围绕移动/边缘推理中的分块或平铺计算、深度卷积与分块累加，以及激活内存优化等直接先例、相似机制和相似效果方向均成功执行但未返回候选。下一轮应改变概念层次与研究范围，从更一般的神经网络执行内存调度、张量分块处理及算子级流式执行机制考察相关工作，寻找能与本点逐块处理内部中间张量、逐块累加输出并降低峰值中间存储需求进行比较的证据；这与既有移动推理术语、深度卷积机制及激活内存优化表述的检索方向不同。 |
| 2 | NP-3 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 文献比较评审发生技术错误，尚不能作出新颖性判断

提出倒置残差与线性瓶颈模块：将低维输入表示扩展到高维，经逐通道深度卷积处理后线性投影回低维，并在薄瓶颈层之间设置快捷连接。

**Reviewer 裁定：** 文献比较评审发生技术错误，尚不能作出新颖性判断  
**裁定理由：** 现有卡片中，F1 的部分机制有文献依据：一篇文献明确描述低维输入经逐点卷积扩展、在高维空间进行深度卷积并投影回低维，且指出最终卷积后移除 ReLU；另一篇作者方法描述了通道扩展、逐通道深度卷积及 1×1 卷积压缩，但未确认压缩是否为线性投影。其余相关卡片对完整流程的判断为未知，不能据此认定存在差异。F2 的快捷连接端点在可用判断中均未获确认。现有材料也未证明同一篇参考文献披露了目标所述完整组合；由于关键连接位置及部分线性投影属性尚未核实，无法据此作出新颖性裁定。  
**置信度：** 0.94  
**报告摘要：** 已有文献涉及倒置瓶颈中的通道扩展、深度卷积过滤及投影压缩等机制。Memory Efficient 3D U-Net...明确描述低维输入扩展、在高维空间进行深度卷积并投影回低维，且移除末端 ReLU；HierLight-YOLO...也描述扩展、逐通道过滤和 1×1 卷积压缩，但未确认该投影为线性。其他文献涉及倒置残差或快捷连接，却未核实快捷连接是否直接跨接薄瓶颈层。现有材料因此支持部分机制已有依据，但未能确认完整特征组合及关键连接位置，尚不足以作出新颖性裁定。  
**未完成原因：** 文献比较评审发生技术错误，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_c728d35c6b12372f016e0fe7：已读材料明确说明该文采用的 MBConv 倒置瓶颈：低维输入经逐点卷积扩展，在高维空间进行深度可分离卷积，再经逐点卷积投影回低维；并说明最终卷积后移除 ReLU。材料还描述了可逆层的通道拆分与加法重构机制，以及 MBConv 在该文 U-Net 编码器中的使用。已读内容未明确说明 MBConv 内部快捷连接是否直接连接薄瓶颈层，因此该连接细节仍无法确认。
F1：原文直接说明低维输入先经逐点卷积扩展，在高维空间进行深度卷积，随后以逐点卷积投影回低维，并指出最终卷积后移除 ReLU；这些内容确认了该特征所述的扩展、深度卷积过滤及线性投影机制。该文将 MBConv 作为 MobileNetV2 等既有方法引入，故归属为背景方法；具体快捷连接位置不由此项判断。
F2：已读原文说明可逆层将输入沿通道拆分，并通过 F、G 的加法关系重构输入；但没有明确说明 MBConv 的快捷连接是否直接连接薄瓶颈层而非扩展层。可逆层的重构机制不足以确认这一连接位置，故无法判断。 (cards: card_9ea4918aaaa1640ccbd2cd8e)
  - wrk_5d5897e3c3dd5712a6b0b631：已读材料明确说明 DIR 模块在 Inverted Residual 中加入额外深度卷积，并在两个标准卷积之间增加快捷连接；也介绍了其基本 Inverted Residual 组成。可据此比较深度卷积及快捷连接的局部设计，但材料没有确认低维输入扩展、高维表示、线性投影回低维的完整机制，也未说明快捷连接是否直接连接薄瓶颈层而非扩展层。
F1：原文确认 DIR 在既有 Inverted Residual 中加入深度卷积，并说明该结构含标准卷积与深度卷积；但未确认低维输入扩展、高维处理及线性投影回低维这一完整流程，故不足以判断该特征。
F2：原文说明 DIR 在两个标准卷积之间增加快捷连接，但没有说明该连接两端是否为薄瓶颈层，也未确认其相对于扩展层的位置，因此不足以判断该特征。 (cards: card_68ee9894032b19ae544a3422)
  - wrk_36aa480212e550acac87c352：已读摘要及方法部分可用于比较 IRDCB 的扩展、逐通道深度卷积过滤、压缩流程和条件残差连接。原文明确给出扩展与过滤机制，但压缩仅说明为 1×1 卷积，未确认其为线性投影；残差连接仅在输入输出通道相同时启用，未明确其连接位置是否为薄瓶颈层。因此材料支持有限的机制比较，仍有关键条件未确认。
F1：原文明确说明 IRDCB 将输入通道扩展至更高维，并对扩展特征施加逐通道深度卷积，随后以 1×1 卷积压缩回输出通道数；但未确认压缩投影为线性卷积，故仅确认流程中的部分机制。
F2：原文确认 IRDCB 在输入与输出通道数相同时采用恒等跳跃连接，但没有说明该连接具体跨接薄瓶颈层还是其他层；现有片段不足以判断其是否满足所述连接位置条件。 (cards: card_713142695873a40e5ea55c82)
  - wrk_db6f245bb782a83b67559136：已读摘要可用于有限比较：确认该文提出面向大核 CNN 点卷积的 CGS 低秩近似，并采用跨通道组共享的下投影/上投影矩阵及组特定可缩放对角矩阵以减少参数和存储开销。摘要未说明低维输入扩展后经深度卷积再线性投影回低维的完整模块机制，也未说明薄瓶颈层之间的快捷连接；这些特征与该文方法的关系仍无法由已读材料确定。
F1：摘要确认作者提出 CGS 低秩近似，包含通道组共享的下投影/上投影矩阵及组特定对角矩阵；但未确认这些投影是否构成所述扩展—深度卷积过滤—线性投影回低维的完整机制，故不足以判断该特征。
F2：已读摘要未提及快捷连接或薄瓶颈层，无法确认是否存在直接连接薄瓶颈层的设计；摘要也不足以判断相关方法归属。 (cards: card_375cd9070d616d915f0dc330)
  - wrk_bc442bb57f0c6702b6c49e74：已读摘要及正文片段可用于有限比较：该文明确讨论深度卷积（DWC）与逐点卷积（PWC）的串接、两者之间的批归一化、ReLU及量化处理，并说明其硬件双引擎和中间数据传输机制。材料未确认低维输入扩展、高维深度卷积后线性投影回低维的模块机制，也未描述薄瓶颈层之间的快捷连接；因此这些结构特征仍无法据此判断。
F1：原文说明该文提出DWC与PWC双引擎，并描述DWC输出经非卷积单元处理后作为PWC输入；这确认了深度卷积与逐点卷积的串接及中间处理，但没有确认低维输入先扩展、高维过滤后线性投影回低维的模块机制，故不足以判断该特征。
F2：已读材料集中于DWC、PWC及其硬件数据流、缓冲和处理单元，未描述残差快捷连接或其连接位置；因此无法确认是否存在连接薄瓶颈层的机制。 (cards: card_25891e1efa6ae8e2a4c52c4b)

**原文核验证据：**
  - rev_ev_a2e764c6b69f3578c82b6570 · wrk_c728d35c6b12372f016e0fe7 · parsed_77ed899cea089f1d783a7d9d [0, 8000): 
Memory Efficient 3D U-Net with 

Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation



Mihir Pendse
††thanks: equal contribution
  
Vithursan Thangarasa††footnotemark: 
          
        

  
Vitaliy Chiley

  
Ryan Holmdahl

  
Joel Hestness

  
Dennis DeCoste

  
mihirpendse89@gmail.com, {vithu,joel}@cerebras.net


Affiliation: Cerebras Systems, Los Altos CA 94022, USA



Abstract

    
We propose combining memory saving techniques with traditional U-Net architectures to increase the complexity of the models on the Brain Tumor Segmentation (BraTS) challenge. The BraTS challenge consists of a 3D segmentation of a 240x240x155x4 input image into a set of tumor classes. Because of the large volume and need for 3D convolutional layers, this task is very memory intensive. To address this, prior approaches use smaller cropped images while constraining the model’s depth and width. Our 3D U-Net uses a reversible version of the mobile inverted bottleneck block defined in MobileNetV2, MnasNet and the more recent EfficientNet architectures to save activation memory during training. Using reversible layers enables the model to recompute input activations given the outputs of that layer, saving memory by eliminating the need to store activations during the forward pass. The inverted residual bottleneck block uses lightweight depthwise separable convolutions to reduce computation by decomposing convolutions into a pointwise convolution and a depthwise convolution. Further, this block inverts traditional bottleneck blocks by placing an intermediate expansion layer between the input and output linear 1x1 convolution, reducing the total number of channels. Given a fixed memory budget, with these memory saving techniques, we are able to train image volumes up to 3x larger, models with 25% more depth, or models with up to 2x the number of channels than a corresponding non-reversible network.

  



Keywords: 
Depthwise separable convolution inverted residual reversible network.



1 Introduction



Gliomas are a type of tumor affecting the glial cells that support the neurons in the central nervous system including the brain [8]. Gliomas are associated with hypoxia which causes them to invade and deprive healthy tissue of oxygen leading to necrosis. This can result in a range of symptoms including headaches, nausea, and vision loss. Brain gliomas are typically categorized into low grade glioma and high grade glioma based on their size and rate of growth with high grade gliomas having a much poorer prognosis and higher likelihood of recurrence after treatment. Diagnosing and treating gliomas early before they become serious is essential for improving the prognosis of the disease.




Magnetic resonance imaging (MRI) is one of the most commonly used imaging techniques used to identify neurological abnormalities including brain gliomas [5]. One of the strengths of MRI is the ability to measure several different properties of tissue by adjusting the settings of the scan, namely the echo time and repetition time. For example, a scan with a short echo time and a short repetition time will result in a T1-weighted image that is sensitive to a property of tissues called spin-lattice relaxation which can help to differentiate between white and grey matter. A scan with longer echo and repetition times will result in a T2-weighted image that is sensitive to the spin-spin relaxation property of tissues and can be used to highlight the presence of fat and water. Another type of image called fluid attentuated inversion recovery (FLAIR) can be obtained by applying an inversion radiofrequency pulse that has the effect of nulling the signal from water making it easier to visualize lesions near the periphery of ventricles. Addition- ally, it is possible to inject a paramagnetic constrast agent such as gadolinium into the blood stream prior to the scan which will amplify signal from blood and make the vessels easier to visualize. Typically, for diagnosis of gliomas an MRI exam consists of T1-weighted, T1-weighted with gadolinium, T2-weighted, and FLAIR scans.




Based on an MRI exam, it is possible to identify four regions associated with the glioma [1]. At the center of the tumor is the region that is most affected and consists of a fluid filled necrotic core that is associated with high grade gliomas. The necrotic core is surrounded by a region called the enhancing region that hasn’t undergone necrosis but still exhibits enhanced signal in T1-weighted images. Surrounding the enhancing region, is a region of the tumor that has reduced signal on T2-weighted images and is thus called the non-enhancing region. The core tumor consisting of the enhancing and non-enhancing regions is surrounded by peritumoral edematous tissue that is characterized by hyperintense signal on T2-weighted images and hypointense signal on T1-weighted images. Because the necrotic core is difficult to distinguish from the surrounding enhancing region the two can be grouped into the same class.




Because of the heterogeneous nature of the composition and morphology of gliomas segmentation of these tumors on the MRI is time consuming even for experienced radiologists [17]. For a human, the task of tracing an outline of various tumor classes on an imaging volume is limited by the two dimensional nature of human vision which requires iterating through several 2D slices in order view the entire volume. Furthermore, manual segmentation is subject variability between different radiologists and even between the same radiologist across multiple attempts. Computer vision algorithms could potentially help reduce the time needed for segmentation while also improving accuracy and reducing variance.




Convolutional neural networks have been shown to be a powerful class of machine learning models for extracting features from images to perform tasks such as classification, detection, and segmentation. For segmentation, the feature extraction stage of the network (encoder) is followed by a decoder that outputs a score for each output class. One of the first models proposed for segmentation called the Fully Convolutional Network (FCN) [13] consists of 7 convolutional layers in the encoder each of which reduces the image size while increasing the number of features followed by a single deconvolutional layer consisting of either transposed convolution or bilinear interpolation for upsampling. Because the FCN does not consist of any fully connected layers, it can be used with images of any size. While the FCN had strong performance on segmentation of natural images, the drawback of the FCN architecture is that the encoder layers lose local information through several layers of filtering that cannot be recovered through the single decoder layer. The U-Net [15] was shown to perform better on medical image segmentation. Instead of a single layer in the decoder, the U-Net uses the same number of layers as in the encoder resulting in a symmetric U shaped architecture. The U-Net introduced skip connections between the output of each encoder layer and the input of the corresponding decoder layer. The advantage of the skip connections is that precise local information is retained and can be used by the decoder in achieving sharp segmentation outlines. The U-Net model is very popular in biomedical image segmentation due to its ability to segment images efficiently with a very limited amount of labeled training data. In addition, several variants of U-Net models have also been successfully implemented in various kinds of computer vision applications [23, 10, 18].




Although, U-Net models have been used successfully for many vision tasks, they are difficult to scale to high resolution images or 3D volumetric datasets. Activation memory requirements, which scale with network depth and mini-batch size, quickly become prohibitive. Thus, one of the main challenges with 3D segmentation of high-resolution MRIs is that the lar
  - rev_ev_13db3788de8be446cd5c5fd9 · wrk_c728d35c6b12372f016e0fe7 · parsed_77ed899cea089f1d783a7d9d [8000, 16000): ge volumetric images result in a high memory footprint to store the activations at the intermediate layers of the U-Net, which in effect limits the size of the network that can be used within the memory budget of modern deep learning accelerators. One approach for addressing this limitation is to crop the image volume into patches sampled at different scales to reduce activation memory [12]. However, this strategy has limitations since it requires stitching together several cropped regions during inference which can be problematic at the border of these regions. Furthermore, cropping discards contextual information due to the lack of global context that can be used to increase the accuracy of the segmentation [11]. Another memory saving technique is to use multiple 2D slices and a less memory intensive 2D network but this also prevents full utilization of the entire context and can limit the power of the model.






2 Methods



2.1 Reversible Layers



An alternative memory saving approach that does not compromise the expressive power of the model is to use reversible layers [7, 21] that reduce the memory requirements in exchange for additional computation. If certain restrictions are imposed on a residual layer, namely that the input dimensions are identical to the output dimensions, it is possible to recover the input of that layer from the output. Therefore, the input activations do not need to be stored during the forward pass and can be reconstructed on-the-fly during backward pass to compute the gradients of the weights.




Figure 1: The forward and backward computations of a reversible block.


The specific mechanism of a reversible layer is illustrated in Figure 1. During the forward computation, the input to the reversible layer is split across the channel dimension into two equally sized tensors  x_{1}  and  x_{2} . The  F  and  G  blocks represent two identical blocks (e.g., Convolution  \rightarrow  Normalization  \rightarrow  Non-linear Activation). The two output tensors  y_{1}  and  y_{2}  can be concatenated to get a tensor with same dimensions as the input. This can be expressed with the following equations:




	
 y_{1}=x_{1}+F(x_{2})\quad\quad y_{2}=x_{2}+G(y_{1}). 	
	
(1)	





On the backward pass, the input to the layer can be computed from the output as illustrated in Figure 1. The gradients of the weights of  F  and  G , as well as the reversible block’s original inputs are calculated. The design of the reversible block allows to reconstruct  x_{1}  and  x_{2}  given only  y_{1}  and  y_{2}  using Equation 2, thus making the block reversible.




	
 x_{2}=y_{2}-G(y_{1})\quad\quad x_{1}=y_{1}-F(x_{2}). 	
	
(2)	





It has been shown that for many tasks reversible layers maintain the same expressive power and achieve the same model accuracy as traditional layers with approximately same number of parameters. Reversible layers have been combined with the U-Net architecture to achieve memory savings by replacing a portion of the blocks in both the encoder and decoder with a reversible variant [6].




Figure 2: The reversible MBConv block with inverted residual bottleneck and depthwise separable convolutions.




2.2 MobileNet Convolutional Block



We introduce another memory saving technique that can be combined with reversibility to achieve additional performance by replacing traditional convolutional layers found in the standard U-Net with mobile inverted bottleneck convolutional block (MBConvBlock) introduced in MobileNetV2 [16] and later used in neural architecture search (NAS) based models such as MnasNet [19] and EfficientNet [20]. The MBConvBlock consists of two important features. The components of this block are shown in Figure 2. It replaces standard convolutions with depthwise separable convolutions consisting of a depthwise convolution (in which each input channel is convolved with a single convolutional kernel producing an output with same number of channels as the input) followed by a pointwise 1x1x1 convolution (where for each voxel a weighted sum of the input channels is computed to get the value of the corresponding voxel in the output channel). In the case of separable convolutions such as the Sobel filter for edge detection, it is possible to find values for the kernels of the depthwise and pointwise convolutions that make it mathematically identical to a standard convolution. More generally, even when the kernel of standard convolution is not separable, the loss in accuracy with a depthwise separable convolution is minimal and compensated for with reduction in total amount of computation [20].




The second important feature of the MBConvBlock is the inverted residual with linear bottleneck block. In a conventional bottleneck block found in residual architectures such as ResNet-50 [9], the input to the block has a large number of channels and undergoes dimensionality reduction from convolutional layers with reduced number of channels before the final convolutional layer restores the original dimensionality. In an inverted residual block, the input has low dimensionality but the first convolutional layer consists of a pointwise convolution that results in expansion to a higher number of channels where the increase in dimensionality is given by a parameter called the expand ratio. This is followed by a depthwise separable convolution with the depthwise convolution occurring in the high dimensional space and the subsequent pointwise convolution projecting back into the lower dimensional space. This inverted bottleneck results in fewer number of parameters than a standard bottleneck block but also reduces the representational capacity of the network. To compensate for this, the nonlinear ReLU activation after the final convolutional layer is eliminated which was shown to improve accuracy in [16].






2.3 Architecture



Our architecture (Figure 3) consists of a U-Net with multiple levels of contraction in the encoder (through 2x2x2 max pooling) and the same number of levels of expansion in the decoder (through trilinear interpolation for upsampling instead of transposed convolutions as was shown to be preferable in [6]). Each level consists of two convolutional blocks. In the encoder, the first block is a pointwise convolution that increases the number of channels and the second block is a reversible block where each of the components (F and G in Figure 1) is a MBConvBlock with half the number of channels. We use additive instead of concatenated skip connections as in [6]. Because this memory intensive task requires using a batch size of 1, we use group normalization [22] after the convolution instead of batch normalization.




Figure 3: Our reversible U-Net architecture with MBConv blocks in the encoder and regular convolutional blocks in the decoder. The downsampling and upsampling stages are depicted by red and yellow arrows, respectively. 




2.4 Training Procedure



Training was done using Nvidia V100 GPUs for 500 epochs with initial learning rate of 0.0001 and learning rate drop by 5x at epoch 250 and 400. To speed up training, mixed precision and data parallel training with 4 GPUs (effective batch size of 4) was used resulting in a net speedup of about 5x compared to single GPU full precision training.




Dataset: The provided BraTS [14, 2, 1, 3, 4] training dataset consists of 370 total examples each consisting of an MRI exam with 4 240x240x155 images (T1-weighted, Gadolinium enhanced T1-weighted, T2-weighted, and FLAIR) and a ground truth segmentation map grouping each voxel into one of four categories. We split this dataset into 330 examples for training and keep the remaining 40 examples as the hold out set for validation.




Augmentation: Because of the limited amount of data, we make extensive use of data augmentation to prevent overfitting. The augmentation applied includes the following: random rotation of the volume along the longitudinal axis by a random value between -20 and +20 deg
  - rev_ev_1055c08275016dfa83f2887e · wrk_c728d35c6b12372f016e0fe7 · parsed_77ed899cea089f1d783a7d9d [16000, 24000): rees, random scaling up or down (resizing) of the image by at most 10%, random flipping about each axis, randomly increasing or decreasing the intensity of the image by at most 10%, and random elastic deformation.








3 Experiments and Results



We compare four types of reversible U-Net architectures each with a constant 14GB of memory usage. The baseline consists of standard convolutional blocks for  F  and  G  in the reversible layers of the encoder. In the MBConv variants,  F  and  G  in the reversible layers of the encoder are replaced with the MBConv block. To make use of the additional memory, we explore using the full image volume (MBConv-Base), using a deeper model with cropped images (MBConv-Deeper), and a wider model with cropped images (MBConv-Wider).




Table 1: Summary of experiments.



Experiment Name	
Conv Block	
Image Size	
Channels	
Expand ratio	




Baseline	
Standard	
256x256x160	
60, 120, 180, 240, 480	
NA	


MBConv-Base	
MB	
256x256x160	
30, 60, 120, 180, 240	
2	


MBConv-Deeper	
MB	
128x128x128	
30, 60, 120, 180, 240, 480	
2	


MBConv-Wider	
MB	
128x128x128	
30, 60, 120, 180, 240	
8	





As seen in Table 2, our best MBConv reversible architecture was found to be the MBConv-Base variant which achieves a mean Dice score (averaged over all classes) above 0.7317 on hold out set after 50 epochs of training and Dice score of 0.7513 after convergence. The rate of convergence is faster than the baseline which only reaches a Dice score of 0.7184 after 50 epochs of training although the final score after convergence is slightly higher (0.7513). In Figure 4, a sample segmentation for an example from the the training set and an example from the holdout set indicate a close match between the prediction and the ground truth.




After identifying that the MBConv-Base variant performed the best, we trained three different models of this architecture to convergence using different initializations. We used following procedure to ensemble the three models to make the final prediction on the validation and test sets. For each image in the test set, a histogram of the pixel values was computed and the chisquared distance was computed with the histogram of each image in the training set. A weighted sum was computed across the training set for each model where the Dice score on each image was weighted by the chisquared distance of that image to the test image. The model with the lowest weighted sum was used to make the prediction for that particular test image




Table 2: Experimental results.



Experiment Name	
Dice Score after 50 epochs	
Dice Score after convergence	




Baseline	
0.7184	
0.7513	


MBConv-Base	
0.7317	
0.7501	


MBConv-Deeper	
0.7129	
0.7483	


MBConv-Wider	
0.7092	
0.7499	




 Refer to caption 
Figure 4: Segmentation result for subject ID BraTS20_Training_210 (left) from training set (Dice_ET = 0.88, Dice_WT = 0.93, DICE_TC = 0.92) and subject ID BraTS20_Training_360 (right) from holdout set (Dice_ET = 0.92, Dice_WT = 0.91, Dice_TC = 0.95). Blue = whole tumor (WT), red = enhancing tumor (ET), green = tumor core (TC).




4 Discussion



We demonstrated the benefits of replacing a standard convolutional block with a MobileNet inverted residual with linear bottlneck block inside the reversible block of the encoder. This more parameter efficient MBConvBlock results in faster convergence while still fitting in a 16 GB GPU. For the same computational budget, the MBConvBlock gives more expressive power by replacing a single convolution with multiple convolutions in the form of a bottleneck block which has shown to improve accuracy on image classification tasks with architectures such as ResNet-50. When comparing the Dice score for an equal number of training steps, the MBConv-Basic variant is higher than the baseline. This is despite the fact that hyperparameters were tuned on the baseline model and the same values were used on the MB-Conv variant without further tuning. A significant drawback however is that the depthwise separable convolutions that are the dominant computation in the MB-Conv Block are slow on GPU. This is because standard convolutions are optimized to make use of the reuse of a convolutional kernel’s weights on different inputs whereas in the depthwise separable convolutions does not have this optimization since each convolutional kernel is only applied to a single input. Therefore even though the MB-Conv block has fewer FLOPs than the standard one it is slower and results in longer wall clock time for each epoch. The fact that fewer epochs were needed for convergence suggests that the MB-Conv architecture is powerful and motivates optimizations to hardware that make depthwise separable convolutions efficient.






References



      
[1]

Bakas, S., Reyes, M., Jakab, A., Bauer, S., Rempfler, M., Crimi, A., Shinohara,
R.T., Berger, C., Ha, S.M., Rozycki, M., Prastawa, M., Alberts, E.,
Lipková, J., Freymann, J., Kirby, J., Bilello, M., Fathallah-Shaykh, H.,
Wiest, R., Kirschke, J., Wiestler, B., Colen, R., Kotrotsou, A., LaMontagne,
P., Marcus, D., Milchenko, M., Nazeri, A., Weber, M., Mahajan, A., Baid, U.,
Kwon, D., Agarwal, M., Alam, M., Albiol, A., Varghese, A., Tuan, T., Arbel,
T., Avery, A., Pranjal, B., Banerjee, S., Batchelder, T., Batmanghelich, N.,
Battistella, E., Bendszus, M., Benson, E., Bernal, J., Biros, G., Cabezas,
M., Chandra, S., Chang, Y.J., al., E.: Identifying the best machine learning
algorithms for brain tumor segmentation, progression assessment, and overall
survival prediction in the brats challenge. ArXiv abs/1811.02629
(2018)



      
[2]

Bakas, S., Akbari, H., Sotiras, A., Bilello, M., Rozycki, M., Kirby, J.,
Freymann, J., Farahani, K., Davatzikos, C.: Advancing the cancer genome atlas
glioma mri collections with expert segmentation labels and radiomic features.
Scientific Data 4 (2017)



      
[3]

Bakas, S., Akbari, H., Sotiras, A., Bilello, M., Rozycki, M., Kirby, J.,
Freymann, J., Farahani, K., Davatzikos, C.: Segmentation labels and radiomic
features for the pre-operative scans of the tcga-gbm collection. The Cancer
Imaging Archive (2017). https://doi.org/10.7937/K9/TCIA.2017.KLXWJJ1Q



      
[4]

Bakas, S., Akbari, H., Sotiras, A., Bilello, M., Rozycki, M., Kirby, J.,
Freymann, J., Farahani, K., Davatzikos, C.: Segmentation labels and radiomic
features for the pre-operative scans of the tcga-lgg collection. The Cancer
Imaging Archive (2017). https://doi.org/10.7937/K9/TCIA.2017.GJQ7R0EF



      
[5]

Bauer, S., Wiest, R., Nolte, L.P., Reyes, M.: A survey of mri-based medical
image analysis for brain tumor studies. Physics in medicine and biology
58, R97–R129 (06 2013)



      
[6]

Brügger, R., Baumgartner, C.F., Konukoglu, E.: A partially reversible u-net
for memory-efficient volumetric image segmentation. In: Shen, D., Liu, T.,
Peters, T.M., Staib, L.H., Essert, C., Zhou, S., Yap, P.T., Khan, A. (eds.)
Medical Image Computing and Computer Assisted Intervention – MICCAI 2019.
pp. 429–437. Springer International Publishing, Cham (2019)



      
[7]

Gomez, A.N., Ren, M., Urtasun, R., Grosse, R.B.: The reversible residual
network: Backpropagation without storing activations. In: Advances in Neural
Information Processing Systems 30, pp. 2214–2224. Curran Associates, Inc.
(2017)



      
[8]

Hanif, F., Muzaffar, K., Perveen, k., Malhi, S., Simjee, S.: Glioblastoma
multiforme: A review of its epidemiology and pathogenesis through clinical
presentation and treatment. Asian Pacific Journal of Cancer Prevention
18(1),  3–9 (2017)



      
[9]

He, K., Zhang, X., Ren, S., Sun, J.: Deep residual learning for image
recognition. In: 2016 IEEE Conference on Computer Vision and Pattern
Recognition, CVPR. pp. 770–778 (2016)



      
[10]

Iglovikov, V., Shvets, A.: Ternausnet: U-net with vgg11 encoder pre-trained on
imagenet for image segmentation (2018)



      
[11]

Isensee, F., Kickingereder, P., Wick, W., Bendszus, M., Maier-Hein, K.: No
new-net. In: Crimi, A., van
  - rev_ev_ed88d379a16313d0d8514a51 · wrk_5d5897e3c3dd5712a6b0b631 · parsed_9fce8589802f803a61d34141 [0, 8000): 
DIR-BHRNet: A Lightweight Network for Real-time Vision-based Multi-person Pose Estimation on Smartphones



Gongjin Lan

  

ID


  
Yu Wu

  
Qi Hao ✉
ID

††thanks: This work was supported in part by the National Natural Science Foundation of China (62261160654), the Shenzhen Fundamental Research Program (JCYJ20220818103006012), the Shenzhen Key Laboratory of Robotics and Computer Vision (ZDSYS20220330160557001), the GuangDong Basic and Applied Basic Research Foundation (2021A1515110641). (Corresponding author: Qi Hao.)††thanks: Gongjin Lan and Yu Wu are with the Department of Computer Science and Engineering, Southern University of Science and Technology, China††thanks: Qi Hao is with the Research Institute of Trustworthy Autonomous Systems, and the Department of Computer Science and Engineering, Southern University of Science and Technology, China. (e-mail: hao.q@sustech.edu.cn)


Abstract

    
Human pose estimation (HPE), particularly multi-person pose estimation (MPPE), has been applied in many domains such as human-machine systems.
However, the current MPPE methods generally run on powerful GPU systems and take a lot of computational costs.
Real-time MPPE on mobile devices with low-performance computing is a challenging task.
In this paper, we propose a lightweight neural network, DIR-BHRNet, for real-time MPPE on smartphones.
In DIR-BHRNet, we design a novel lightweight convolutional module, Dense Inverted Residual (DIR), to improve accuracy by adding a depthwise convolution and a shortcut connection into the well-known Inverted Residual, and a novel efficient neural network structure, Balanced HRNet (BHRNet), to reduce computational costs by reconfiguring the proper number of convolutional blocks on each branch.
We evaluate DIR-BHRNet on the well-known COCO and CrowdPose datasets.
The results show that DIR-BHRNet outperforms the state-of-the-art methods in terms of accuracy with a real-time computational cost.
Finally, we implement the DIR-BHRNet on the current mainstream Android smartphones, which perform more than 10 FPS.
The free-used executable file (Android 10), source code, and a video description of this work are publicly available on the page 11
          1
          
          
          
        https://github.com/wuyuuu/BalancedHighResolutionNetwork
to facilitate the development of real-time MPPE on smartphones.

  



Index Terms: 
Human pose estimation, Deep learning, Multi-person pose estimation, Real-time, Smartphones.




I Introduction



Multi-person Pose Estimation (MPPE) is a crucial task in computer vision, which detects the position and orientation of the person by predicting the location of keypoints like hands, head, shoulders, elbows, wrists, hips, knees, and ankles.
MPPE can improve human-computer interaction by enabling computers to recognize and understand human poses and movements.
It has been widely applied in various applications such as human-computer interaction, sports analysis, healthcare, robotics, and entertainment [1].
The current MPPE methods can be classified into two categories top-down and bottom-up methods.
Top-down methods generally perform real-time MPPE with a less computational cost for various numbers of persons (particularly crowds) since their computational costs significantly increase over the increasing number of detected persons.
Bottom-up methods [2, 3] identify all joint keypoints and group them into personal instances, which perform a relatively stable computational cost MPPE for various numbers of persons.
In real-world applications, the stability of computational costs is crucial for real-time MPPE on smartphones.
Bottom-up methods generally outperform top-down methods for real-time MPPE of various numbers of persons with a stable computational cost on low-performance computing hardware such as smartphones.
However, most current bottom-up methods are computationally intensive and are typically executed on powerful GPU platforms.
Although current lightweight neural networks such as MobileNets [4] and ShuffleNets [5] have demonstrated advanced accuracy in MPPE, these take a lot of computational costs and generally need powerful GPU systems.




In this work, we propose a novel bottom-up method lightweight network, DIR-BHRNet, for real-time MPPE on smartphones.
Specifically, a novel lightweight convolutional block, Dense Inverted Residual (DIR), is proposed to improve accuracy.
In DIR, we add an extra depthwise convolution and a shortcut connection to extend the well-known Inverted Residual [4], which extracts richer spatial features while maintaining similar computational cost.
In addition, a novel network architecture, Balanced HRNet (BHRNet) is proposed to reduce computational costs by reconfiguring the proper number of convolutional blocks on each branch of the network for a balanced distribution of computational costs.
Finally, the DIR module is integrated into the BHRNet architecture for developing the real-time MPPE network, i.e., DIR-BHRNet.
The framework of DIR-BHRNet is compared with the typical MPPE network as shown in Figure 1.



 Refer to caption 
Fig. 1: The comparison of the typical MPPE network and our DIR-BHRNet built by DIR modules and BHRNet architecture.


We evaluate the novel DIR module and BHRNet architecture on the well-known COCO and CrowdPose datasets.
The experimental results demonstrate that both the DIR module and BHRNet architecture contribute to the real-time MPPE.
In DIR, both the extra depthwise convolution and shortcut connection contribute to higher accuracy.
For the BHRNet architecture, DIR-BHRNet outperforms the network in that DIR modules are integrated within the well-known HRNet architecture (DIR-HRNet).
Furthermore, we compare the DIR-BHRNet with the state-of-the-art MPPE methods, such as EfficientHRNet [6], MobileNet V2 [4], and Lightweight OpenPose [3].
The results show that DIR-BHRNet significantly outperforms both MobileNet V2 and Lightweight OpenPose in terms of both accuracy and computational costs, and EfficientHRNet in terms of accuracy with twice GFLOPS.
Finally, we install and test the DIR-BHRNet on the current mainstream Android smartphones.
DIR-BHRNet performs more than 10 FPS on these smartphones.
The free-used executable file (Android 10), source code, and video description are publicly available.




The main contributions of this work for facilitating the real-time MPPE development on smartphones are summarized:


1. 

a novel convolutional module, DIR, with an extra depthwise convolution and shortcut connection to enhance the spatial feature for improving accuracy.




2. 

a novel network structure, BHRNet, with a balanced distribution of computation by reconfiguring the number of convolutional blocks to reduce computational costs.




3. 

the publicly available source code, executable file (Android 10), and implementation on Android smartphones.










II Related Work



In this section, we review the related work from real-time HPE and on-device MPPE.




II-A Real-time Human Pose Estimation



Although the state-of-the-art HPE approaches [3, 7] have performed advanced accuracy on datasets, they generally cost a lot of computation and hardly run on low-performance computation hardware.
OpenPose [3] and AlphaPose [8] first proposed real-time bottom-up and top-down MPPE methods, but these networks are run on powerful GPU systems.
Although Osokin [9] modified the costly VGG backbone of OpenPose to a lightweight MobileNet-based backbone for real-time MPPE, the network was still run on a powerful Intel CPU mobile device.
Neff et al. [6] combined model scaling and HRNet into a network for bottom-up MPPE, and run the network on powerful NVIDIA GPU systems.
Yu et al. [10] developed a Lite-HRNet by applying the efficient shuffle block of ShuffleNet [5] to HRNet, however the network was run on a super powerful 8 NVIDIA V100 GPU system.
Newell et al. [2] proposed the associative embedding method to predict tag values for each keyp
  - rev_ev_7aba78d3a8e9af97aeac0468 · wrk_5d5897e3c3dd5712a6b0b631 · parsed_9fce8589802f803a61d34141 [8000, 16000): oint and group them by connecting the keypoint pair with minimal Euclidean distance between tag values, which did not consider the real-time applications.
Many approaches [11] applied off-the-shelf detectors to estimate the bounding box of each human instance and followed by single-person pose estimation for the cropped bounding box regions, which investigated the MPPE accuracy and conducted on powerful GPU systems.
Recently, Zhuang et al. [12] proposed a real-time 3D pose estimation FasterVoxelPose+ by constructing a voxel feature volume and an Encoder-Decoder network.
Although these well-known studies contribute to real-time HPE, these networks take a lot of computational costs and are conducted on powerful GPU systems.
There is a lack of studies that conducted lightweight networks for real-time MPPE on smartphones.






II-B On-Device MPPE



The current studies focus on reducing the computational costs of deep neural networks for developing real-time MPPE on mobile devices.
Many studies manually designed or applied automated machine learning approaches to design advanced lightweight networks from scratch, such as MobileNets [4], ShuffleNets [5], and EifficientNet [13].
In addition, compression techniques, including compression-compilation [14], pruning [15], [16] and knowledge distillation [17] are used to design lightweight networks based on well-known networks.
However, these networks are conducted on powerful computers rather than smartphones, such as EfficientNet on a server-level Intel Xeon CPU computer.




Some studies utilized temporal technologies to accelerate HPE.
DeepMon [18] and DeepCache [19] cached internal calculated results in each layer for previous frames and then merged similar parts between frames for acceleration.
Many other studies leverage the hardware characteristics to accelerate neural network inference.
 \mu Layer [20] proposed channel-wise workload distribution for each layer of neural networks and used processor-friendly quantization on CPUs and GPUs for different data types.
Recently, Seunghyeon et al. [21] proposed a single-stage instance-aware pose estimation framework, MDPose, by modeling the joint distribution of human keypoints with a mixture density model.
Jiang et al. [22] proposed a direct regression-based human pose estimation YOLO-Rlepose that leverages Transformer to capture global dependencies for keypoint detection through a multi-head self-attention mechanism.
Tao et al. [23] proposed a top-down real-time MPPE network RTMPose that achieved a state-of-the-art performance with 72.2% AP on COCO and 70+ FPS on a Snapdragon 865 chip.
However, the computational cost of top-down methods such as RTMPose and Baidu PaddlePaddle TinyPose could significantly increase over the increasing number of detected persons.








III Methodology



In this section, we address the novel lightweight DIR-BHRNet in detail, including the DIR module, the balanced HRNet architecture, and loss function.




III-A Dense Inverted Residual



We propose a novel Dense Inverted Residual module that




Fig. 2: The DIR architecture. The light blue and black parts represent the added and typical IR, respectively.


adds an extra depthwise 3x3 convolution (D-Conv  3\times 3 ) and a shortcut connection into the well-known Inverted Residual for improving accuracy with a negligible increase of computational cost, as shown in Figure 2.
In this subsection, we first address the basic of Inverted Residual and then the details of the DIR module.




III-A1 Inverted Residual



Inverted Residual is originally introduced in MobileNet V2 [4].
It consists of two  1\times 1  standard convolutions, one  3\times 3  depthwise convolution and a shortcut connection, as the black parts shown in Figure 2.
The standard convolutions are expected to extract features across different channels, yet depthwise convolution is used to extract spatial features.
In Inverted Residual, the depthwise convolution and the standard convolution are expected to extract spatial and channel information, respectively.
The depthwise convolution and the shortcut connection have shown advanced performance in lightweight deep neural networks [4].






III-A2 Dense Inverted Residual (DIR)



The Dense Inverted Residual is expected to improve the performance of spatial feature extraction while bringing minor extra computational costs.
In general, spatial information could effectively improve the performance of MPPE networks.
In DIR as shown in Figure 2, we therefore add a  3\times 3  depthwise convolution to enhance the spatial information as an improved IR.
Furthermore, we add an extra shortcut connection between the two standard convolutions as it prevents gradient confusion with a negligible increase in computational costs.




For computational costs, the number of parameters and computational cost of a standard  3\times 3  convolution with shape  C  \times  H  \times  W  are  C^{2}  \times  3^{2}  and  H  \times  W  \times  C^{2}  \times  3^{2} .
However, for a  3\times 3  depthwise convolution, the number of parameters and computational cost are  C  \times  3^{2}  and  H  \times  W  \times  C  \times  3^{2} , respectively.
A  k\times k  depthwise convolution takes  1/C  computational cost of a  k  \times  k  standard convolution, and a shortcut connection requires computationally negligible addition.
Therefore, the DIR combining a depthwise convolution and a standard convolution extracts spatial and inter-channel features with merely  1/3^{2}  +  1/C  computational cost of a standard  3  \times  3  convolution.








III-B Balanced HRNet



III-B1 DIR-HRNet



HRNet is a state-of-the-art backbone network for human pose estimation [24].
In this work, we first design a bottom-up MPPE network by combining DIR modules with HRNet architecture, i.e., DIR-HRNet.
We develop the DIR-HRNet by proposing the novel DIR module and referring to the original HRNet architecture.
HRNet generally uses a high-resolution stream in the first stage.
The stride-2 convolutions are used as downsampling operations to create lower-resolution branches in the later stages.
In the end stage, downsampling and upsampling operations are used to exchange and fuse the information.
All stages employ residual modules as the basic convolution block.




Followed by the final stage, we use the state-of-the-art head module of Higher-HRNet [7] which consists of one deconvolution layer and three residual modules to produce heatmaps and tagmaps.
We chose the associative embedding [2] to group predicted keypoints into human instances, in which each keypoint is identified by taking the local peak of heatmaps.
Finally, the grouping algorithm connects the keypoint pairs with minimal Euclidean distance of tagmap values.
In DIR-HRNet, we implement a lightweight DIR-HRNet by substituting the residual modules in the HRNet backbone with the proposed DIR modules.
In our preliminary experiments, we note that the computation distribution of an n-stage lightweight HRNet is rather biased over feature maps with different resolutions, as shown in Table I.
The biased computation distribution could have computational redundancy and is improved for efficient MPPE in our lightweight network.






Resolution	
Layer	
#Channel	
#Conv Blocks	
Cost	


HRNet	
BHRNet	
HRNet	
BHRNet	
HRNet	
BHRNet	


 \frac{1}{4}\times\frac{1}{4} 	
stage 1	
32	
32	
2	
1	
40%	
	


stage 2	
32	
32	
2	
1	
	


stage 3	
32	
32	
2	
1	
	


stage 4	
32	
128	
2	
1	
20%	


 \frac{1}{8}\times\frac{1}{8} 	
stage 2	
64	
64	
2	
2	
30%	
	


stage 3	
64	
64	
2	
2	
	


stage 4	
64	
128	
2	
2	
30%	


 \frac{1}{16}\times\frac{1}{16} 	
stage 3	
128	
128	
2	
3	
20%	
	


stage 4	
128	
128	
2	
3	
20%	


 \frac{1}{32}\times\frac{1}{32} 	
stage 4	
256	
128	
2	
4	
10%	
20%	


TABLE I: Computation costs allocation on feature maps with different resolutions in HRNet and BHRNet.




III-B2 DIR-BHRNet



As shown in Table I, the HRNet backbone performs a biased computation distribution, w
  - rev_ev_3e16848ffc311fc20d35063d · wrk_5d5897e3c3dd5712a6b0b631 · parsed_9fce8589802f803a61d34141 [16000, 24000): hich specifically takes  40\%  of total computational resources on the feature maps with the largest resolution.
In contrast, the feature map with the smallest feature map merely costs  10\%  computational resources.
In this work, we propose a novel balanced HRNet (BHRNet) which reconfigures the number of convolutional blocks for a balanced distribution of computational costs and reduces computational costs.
We integrate the DIR module and BHRNet architecture to build the lightweight network, DIR-BHRNet.
Figure 3 shows the architecture of a DIR-BHRNet.




Instead of setting an equal number of convolutional blocks




Fig. 3: A diagram of DIR-BHRNet built by novel DIR modules and BHRNet architecture.  \frac{1}{n}  represents the DIR modules.


for each branch at every stage of an HRNet-structured network, we reconfigure the number of convolutional blocks so the computational cost on each branch is approximately equal.
In this work, we design a 4-stage Balanced HRNet architecture as the original HRNet, which performs a balanced computational cost on each branch, as shown in Table I.




We use a head module to produce heatmaps and tagmaps followed by the final stage of BHRNet.
In contrast to the DIR-HRNet, we use two different head modules to fully investigate the efficiency of DIR-BHRNet.
The first one is the well-known head module of Higher-HRNet [7], which produces higher accuracy but brings extra computational costs.
The second one consists of one single convolution layer.








III-C Loss Function



In this work, our bottom-up methods identify all joint keypoints and group them into personal instances.
For each personal instance in multi-person pose estimation, the network generates  K  \times  H  \times  W  keypoint heatmaps, where  K  is the defined number of keypoints for each person (e.g.,  K  =  17  in the COCO dataset).
Therefore, the heatmap value of  K  keypoint for  n  person can be calculated by:




	
 \small\mathcal{H}_{k,n}(p)=e^{\frac{\|p-p_{k,n}^{\prime}\|_{2}^{2}}{\sigma^{2}}},~\forall k=1,2,\ldots,K,~\forall n=1,2,\ldots,\mathcal{N}\\
 	
	
(1)	


where  p  represents the position  (x,y)  in the heatmap,  p^{\prime}_{k,n}  represents the position  (x^{\prime},y^{\prime})  of  k_{th}  keypoint of  n_{th}  person in the heatmap,  \sigma  is a constant that is 2 in this work as HRNet. The position with a maximum value in the heatmap is the joint keypoint.
Therefore, the heatmap value of the keypoints can be calculated by:




	
 \small\mathcal{H}^{\prime}_{k}(p)=\max_{n}\mathcal{H}_{k,n}(p),\forall n=1,2,\ldots,\mathcal{N} 	
	
(2)	





First, we calculate the loss function for predicting joint keypoints by considering the mean squared error between the predicted keypoint heatmaps  \mathcal{H}_{k}\in\mathbb{R}^{H\times W}  and the ground truth  \mathcal{H}_{k}^{*}\in\mathbb{R}^{H\times W} .
Therefore, the loss function ( \mathcal{L}_{\mathcal{H}} ) for predicting the keypoint heatmaps can be calculated by:




	
 \footnotesize\mathcal{L}_{\mathcal{H}}=\frac{1}{K\cdot H\cdot W}\sum_{k=1}^{K}\sum_{p\in\mathbb{Z}^{H\times W}}(\mathcal{H}^{\prime}_{k}(p)-\mathcal{H}_{k}^{*}(p))^{2} 	
	
(3)	





Second, we consider the tag error in the loss function to minimize the tag error of the keypoints for a personal instance and maximize the labeling error of the keypoints from different personal instances.
For the predicted tags  \mathcal{H}_{k}\in\mathbb{R}^{H\times W} , the loss function  \mathcal{L}_{T}  with tag error can be calculated by:




	
 \footnotesize\mathcal{L}_{\mathcal{T}}=\frac{1}{N}\sum_{n}\sum_{k}(\mathcal{T}_{k}(p_{n,k})-\bar{\mathcal{T}}_{n})^{2}+\frac{1}{N^{2}}\sum_{n}\sum_{n^{\prime}\neq n}e^{-(\bar{\mathcal{T}}_{n}-\bar{\mathcal{T}}_{n^{\prime}})^{2}/2\sigma^{2}} 	
	
(4)	


where  p_{k,n}  is the position of  k_{th}  keypoints for  n_{th}(n\in\mathbb{Z}^{N})  person,  \bar{\mathcal{T}_{n}}=\frac{1}{K}\sum_{k=1}^{K}\mathcal{T}_{p_{n,k}}  represents the mean tag value of  n_{th}  person.
The final loss function intergrates  \mathcal{L}_{\mathcal{H}}  and  \mathcal{L}_{T}  by the proper weight as:




	
 \centering\small\mathcal{L}=\alpha\mathcal{L}_{\mathcal{H}}+\beta\mathcal{L}_{\mathcal{T}}\@add@centering 	
	
(5)	


where  \alpha  and  \beta  are the weights that should be tuned during the training process since  \mathcal{L}_{\mathcal{H}}  and  \mathcal{L}_{T}  perform different scales.
In this work,  \alpha  and  \beta  are set as 0.99 and 0.01 respectively after the parameter tuning in our preliminary experiments, since  \mathcal{L}_{\mathcal{H}}  and  \mathcal{L}_{T}  perform the value at significant different scales.








IV Experiments



In this section, we address the details of the experiments for testing our methods and the state-of-the-art methods.
We conduct extensive comparison experiments and ablation studies on the well-known multi-person pose estimation datasets: COCO [25] and CrowdPose [26].
To validate the performance on crowded scenes, we evaluate the methods on the CrowdPose dataset which contains more crowded scenes than COCO.
Specifically, we investigate the effect of the lightweight DIR module and the architecture of HRNet and balanced HRNet, i.e., DIR-HRNet and DIR-BHRNet.
Finally, to demonstrate the performance of our lightweight networks on low-performance computing hardware, we implement the DIR-HRNet and DIR-BHRNet on Android smartphones via Android Studio.




IV-A Datasets and Evaluation Metrics



IV-A1 Datasets



In this work, we evaluate the methods on the well-known datasets: COCO [25] and CrowdPose [26].
The COCO dataset consists of over 200k images and 250k annotated person instances, which are divided into three sets, train2017, val2017, and test-dev2017 that contain 57k, 5k and 20k images respectively.
We train the networks on the COCO train2017 set and evaluate the trained networks on the COCO val2017 and COCO test-dev2017.
The CrowdPose dataset contains over 20k images and 80k annotated person instances.
The dataset is split into the training, validation, and testing sets with a ratio of 5:1:4.
Note that our methods are evaluated and compared with the state-of-the-art studies on COCO and CrowdPose datasets.




Furthermore, we apply data augmentation of random rotation ( [-30^{\circ},30^{\circ}] ), random scale  ([0.75,1.5]) , and random translation  ([-40,40])  to enrich the training datasets [2, 7].
In addition, we resize the image to various sizes (e.g.,  256\times 256 ,  384\times 384 ,  512\times 512 ) for both training and testing.






IV-A2 Evaluation Metrics



As the common metrics of the COCO and CrowdPose, we use the Object Keypoint Similarity ( \mathcal{OKS} )-based mean average precision (mAP) as our primary metric on both datasets.
For more details about  \mathcal{OKS} , please refer to the studies of COCO [25] and CrowdPose [26].
Furthermore, we evaluate the lightweight networks in terms of GFLOPS and FPS on the datasets and smartphones.








IV-B Experiments on Datasets



In this subsection, we present detailed experimental setups for DIR-HRNet and DIR-BHNRet.
The neural networks are trained by using the Adam optimizer, in which the learning rate is set to  1.5e-3  at the beginning and drops to  1e-4  and  1e-5  at the 200th epoch and 250th epoch, respectively.
The whole training process is conducted on PyTorch.
The images are resized to the same size as the input in the training setup.
We use flip testing in all the experiments [7].




IV-B1 DIR-HRNet



We investigate the effect of modules in DIR by testing various DIR setups.
Specifically, we investigate the effect of each component of the DIR module by comparing the performance of four basic convolutional blocks: 1) IR, 2) the combination of IR and an extra depthwise convolution, 3) the combination of IR and an extra skip connection, 4) the combination of IR, an extra depthwise convolution and an extra skip connection.
In addition, we conduct experiments to tune input size.
We set the network width 
  - rev_ev_3766377309fe239fc79a60e2 · wrk_5d5897e3c3dd5712a6b0b631 · parsed_9fce8589802f803a61d34141 [24000, 32000): to 32 and the number of stages to 4 according to the original HRNet [24].
Finally, we choose the best performance setup to compare with the state-of-the-art methods on the COCO and CrowdPose datasets.






IV-B2 DIR-BHRNet



We develop a novel DIR-BHRNet by replacing the structure of HRNet in DIR-HRNet with the BHRNet structure.
We use the same hyperparameter setup of DIR-HRNet to DIR-BHRNet (e.g., network width, the number of network stages).
To investigate the effectiveness of DIR-BHRNet, we apply two representative modules in the head module of DIR-BHRNet, the well-known HigherHRNet head module [7] and a head module of a single 3x3 convolutional layer due to their different performance in terms of accuracy and computational costs.
Finally, we compare the best DIR-BHRNet with DIR-HRNet and the state-of-the-art methods on the COCO and CrowdPose datasets.








IV-C Experiments on Smartphones



To demonstrate the lightweight DIR-BHRNet on smartphones for MPPE,
we develop the Android executable file on the integrated development environment of Android Studio and visualize the processed output/poses through Android AnativeWindow API to the user interface for evaluations.
Specifically, we convert the trained DIR-BHRNet into ONNX format, which is readable for various machine learning frameworks (e.g., PyTorch, TensorFlow and Keras).
In this work, we implement the DIR-BHRNet based on the NCNN framework [27].
Currently, NCNN is the fastest, cross-platform, third-party dependency-free, and open-source framework on mobile phone CPUs.
NCNN is a high-performance framework that is extremely optimized for mobile platforms.
Furthermore, NCNN is cross-platform in C++ without any third-party dependencies and runs faster than the current well-known open-source frameworks on mobile platforms.
Finally, NCNN covers the most well-known CNN networks such as the lightweight CNNs of MobileNet and ShuffleNet.




We implement MPPE program on Android smartphones and collect the computational cost of the MPPE program via the CPU Profiler of Android Studio that connects the Android smartphones.
We record the latency and used memory which are the two common factors to evaluate practical MPPE applications.
The experimental framework of implementation and evaluation on smartphones are shown in Figure 4.
We test the networks on the representative Android smartphones of Xiaomi 10, Xiaomi 12, and Redmi K40 with the CPUs (Memory) of Snapdragon 865 (8GB), Snapdragon 870 (8GB), and Snapdragon 8 (12GB) respectively.



Trained DIR-BHRNetONNXAndroid StudioC++JAVAAPK (smartphones) CPU ProfilerMemory usageLatencyPytorchNCNN
Fig. 4: The implementation and evaluation framework of our MPPE networks on smartphones.






V Results and Discussion



In this section, we present the experimental results on the datasets and Android smartphones.
The two proposed networks, DIR-based HRNet and DIR-BHRNet, are tested on the COCO and CrowdPose datasets.
We investigate ablation studies on datasets and compare the results with state-of-the-art methods.
Finally, we investigate the real-time performance and computational cost of our lightweight networks on Android smartphones.




V-A Results on Datasets



V-A1 DIR-HRNet



We validate the motivation for adding the depthwise convolutions in DIR-HRNet: adding more spatial extraction for higher accuracy.
We observe the performance of employing a different number of depthwise  3\times 3  convolutions in a DIR module, the results on the COCO and CrowdPose datasets as shown in Table II.
The DIR-HRNet with two depthwise convolutions performs the best mAP of 40.3 and 38.6 on COCO and CrowdPose datasets respectively.
The results show that the DIR-HRNet with two depthwise convolutions outperforms the DIR-HRNets with the configuration of the other number of depthwise convolutions.




Furthermore, we investigate the effect of each component in DIR via ablation studies.
Specifically, we conduct the experiments and compare the result of different lightweight networks based on four basic convolutional blocks as shown in Table III.
The results show that both an extra depthwise convolution and an extra shortcut connection in DIR contribute to significant mAP improvements.
On the COCO dataset, while the components of an extra depthwise convolution and shortcut connection improve the mAP value by 1.0 and 0.4 respectively, the proposed DIR with the combination of depthwise convolution and shortcut connection significantly improves the mAP value by 3.2.
On the CrowdPose dataset, while the single extra component hardly improves the performance, our DIR with the combination of depthwise convolution and shortcut connection performs an improved mAP value of 1.6.
The four convolutional blocks perform similar GFLOPS values, which demonstrates the extra depthwise convolution and shortcut connection cost negligible computational.
The combination of IR and an extra depthwise convolution performs the same computational cost of 2.36 GFLOPS with IR.
The DIR module with an extra depthwise convolution and an extra shortcut connection performs 2.44 GFLOPS which increases by  3\%  over the IR module.






Dataset	
#D-Convs	
#Params	
GFLOPs	
mAP	


COCO	
1	
2.43 M	
2.36	
37.5	


2	
2.51 M	
2.44	
40.3	


3	
2.58 M	
2.52	
38.0	


4	
2.65 M	
2.60	
32.7	


CrowdPose	
1	
2.43 M	
2.36	
37.1	


2	
2.51 M	
2.44	
38.6	


3	
2.58 M	
2.52	
38.0	


4	
2.65 M	
2.60	
32.5	


TABLE II: The results of DIR-HRNet on the COCO and CrowdPose datasets with different numbers of depthwise 3x3 convolutions in a basic convolutional block.




Dataset	
Conv Block	
#Params	
GFLOPS	
mAP	
 \text{AP}^{50} 	
 \text{AP}^{75} 	
 \text{AP}^{M} 	
 \text{AP}^{L} 	


COCO	
IR + Squeeze-excite connection	
2.73M	
2.46	
40.1	
68.1	
39.4	
29.1	
55.2	


IR	
2.43M	
2.36	
37.1	
64.7	
36.7	
27.2	
51.1	


IR + Extra depthwise Convolution	
2.51M	
2.44	
38.1	
65.8	
37.7	
27.7	
53.1	


IR + Extra shortcut connection	
2.43M	
2.36	
37.5	
65.4	
37.4	
27.2	
52.4	


IR + Extra depthwise Convolution & shortcut connection	
2.51M	
2.44	
40.3	
68.4	
40.1	
29.6	
56.1	


CrowdPose	
IR	
2.43M	
2.36	
37.0	
66.3	
34.7	
36.2	
49.5	


IR + Extra depthwise Convolution	
2.51M	
2.44	
36.9	
66.6	
34.4	
36.3	
49.0	


IR + Extra shortcut connection	
2.43M	
2.36	
37.1	
66.7	
35.1	
36.6	
49.1	


IR + Extra depthwise Convolution & shortcut connection	
2.51M	
2.44	
38.6	
68.3	
36.9	
38.3	
50.1	


TABLE III: The results of ablation studies on the components in our novel DIR module.


Furthermore, we investigate the effects of different input size values in DIR-HRNet.
The results show that the DIR-HRNet with the input size of  384  \times  384  performs the best mAP on both COCO and CrowdPose datasets, as shown in Table IV.
Generally, DIR-HRNet performs higher mAP and GFLOPs on large inputs than small ones.
Particularly, DIR-HRNet performs a slightly lower mAP value with the input size  512  \times  512  than the one with input size  384  \times  384 .




Finally, we compare the performance of DIR-HRNets and the state-of-the-art methods on COCO 2017val and CrowdPose val datasets.
The comparative results are shown in Table V.
As in the same notation, we use DIR-HRNet- k  to denote DIR-HRNet networks with width  k .
Compared to MobileNet V2 and Lightweight OpenPose, DIR-HRNet-32 performs better performance with  125.6\%  mAP and  111.7\%  of their average accuracy and  61\%  (5.49/9.0) of their GFLOPS.






V-A2 Balanced HRNet



We observe the DIR-HRNet and DIR-BHRNet training process on the COCO and CrowdPose datasets.
Both DIR-BHRNet and DIR-HRNet converge to a stable loss value for fair comparison.
DIR-BHRNet converges to a lower loss than DIR-HRNet within 300 training epochs, which generally indicates the performance of higher accuracy.




Furthermore, we compare the performance of the trained DIR-HRNet and DIR-BHRNet with different input sizes from the aspects of GFLOPS and mAP, as shown in Table VI.
The DIR-BHRNet significantly outperforms DIR-HRNet i
  - rev_ev_21044f03969be2a947598e73 · wrk_5d5897e3c3dd5712a6b0b631 · parsed_9fce8589802f803a61d34141 [32000, 40000): n terms of accuracy with approximately  15\%  extra computational costs which come from the rounding up operation in determining the number of basic convolutional blocks.






Dataset	
Input Size	
#Params	
GFLOPS	
mAP	


COCO	
 128\times 128 	
2.51M	
0.61	
14.9	


 256\times 256 	
2.51M	
2.44	
40.3	


 384\times 384 	
2.51M	
5.49	
47.8	


 512\times 512 	
2.51M	
9.77	
47.4	


CrowdPose	
 128\times 128 	
2.51M	
0.61	
18.2	


 256\times 256 	
2.51M	
2.44	
40.3	


 384\times 384 	
2.51M	
5.49	
45.2	


 512\times 512 	
2.51M	
9.77	
39.3	


TABLE IV: The experimental results of DIR-HRNet with a width of 32 on COCO 2017val and CrowdPose val.


We investigate the efficiency of DIR-BHRNet by reducing the network width to observe the GFLOPs and accuracy of DIR-BHRNet.
Specifically, we reduce the network width of DIR-BHRNet from the default value of 32 to 25 (denoted as DIR-BHRNet-25).
As the results in Table V and Table VI, DIR-HRNet and DIR-BHRNet perform the trade-off between the values of GFLOPs and FPS when the input size is  384\times 384 .






Dataset	
Networks	
Backbone	
Grouping Algorithms	
Input Size	
#Params	
GFLOPS	
Latency	
mAP	


COCO	
E2Pose [28]	
ResNet	
E2Pose[28]	
320x320	
23.9M	
-	
54.1ms‡	
43.9	


YOLObile [14]	
EfficientNet	
Part Affinity Fields [3]	
384x384	
1.68M	
4.7	
67.2ms	
41.6	


EfficientHRNet [6]	
EfficientHRNet	
Associative Embedding [2]	
384x384	
3.7M	
2.1	
30.0ms	
35.7	


EfficientHRNet	
Associative Embedding	
416x416	
6.9M	
4.2	
60.9ms	
44.8	


MobileNet V2 [4]	
MobileNet V2	
Associative Embedding	
512x512	
9.6M	
8.6	
121.1ms	
38.0	


Lightweight OpenPose [9]	
MobileNet V1	
Part Affinity Fields [3]	
368x368	
4.1M	
9.0	
38.5ms†	
42.8	


DIR-HRNet-24 (ours)	
DIR-HRNet(ours)	
Associative Embedding	
256x256	
1.64M	
2.44	
34.9ms	
36.2	


DIR-HRNet-48 (ours)	
DIR-HRNet	
Associative Embedding	
256x256	
5.51M	
3.68	
52.6ms	
44.9	


DIR-HRNet-32 (ours)	
DIR-HRNet	
Associative Embedding	
384x384	
2.51M	
5.49	
79.6ms	
47.8	


DIR-BHRNet∗-25 (ours)	
DIR-BHRNet	
Associative Embedding	
384x384	
3.4 M	
1.91	
27.3ms	
41.2	


DIR-BHRNet∗-32 (ours)	
DIR-BHRNet	
Associative Embedding	
384x384	
5.9 M	
3.23	
46.2ms	
45.2	


DIR-BHRNet-25 (ours)	
DIR-BHRNet	
Associative Embedding	
384x384	
4.7M	
5.10	
72.9ms	
49.5	


	
DIR-BHRNet-32 (ours)	
DIR-BHRNet	
Associative Embedding	
384x384	
6.03M	
6.32	
89.0ms	
50.5 ( 5.6\%\uparrow )	


CrowdPose	
E2Pose [28]	
ResNet	
E2Pose [28]	
320x320	
23.9M	
-	
54.1ms‡	
43.9	


EfficientHRNet [6]	
EfficientHRNet	
Associative Embedding	
416x416	
6.9M	
4.2	
60.9ms	
46.1	


DIR-HRNet-24 (ours)	
DIR-HRNet(ours)	
Associative Embedding	
256x256	
1.64M	
2.44	
34.9ms	
40.3	


DIR-HRNet-32 (ours)	
DIR-HRNet	
Associative Embedding	
384x384	
2.51M	
5.49	
79.6ms	
45.2	


DIR-BHRNet-25 (ours)	
DIR-BHRNet	
Associative Embedding	
384x384	
4.7M	
5.10	
72.9ms	
50.4	


DIR-BHRNet-32 (ours)	
DIR-BHRNet	
Associative Embedding	
384x384	
6.03M	
6.32	
89.0ms	
52.4(15.9%)	


TABLE V: The performance of the proposed and the state-of-the-art networks on the COCO 2017val and CrowdPose. ∗ indicates the networks with a head module of a single 3x3 convolutional layer. The latency values are mean on three smartphones.  \dagger  was tested on the powerful computer system with CPU i7-6850K.  \ddagger  was tested on the GPU system Jetson AGX Xavier.


Here, we test DIR-BHRNet-25 with an input size of  384\times 384  for observing a comparison, as the results shown in Table VI.
Although DIR-BHRNet-25 performs with lower accuracy than DIR-BHRNet-32, outperforms DIR-HRNet in terms of both accuracy and computational costs.






Dataset	
Model	
Input Size	
GFLOPS	
mAP	


CrowdPose	
DIR-HRNet	
256x256	
2.44	
40.3	


DIR-BHRNet	
256x256	
2.81	
44.0 ( 9.2\%\uparrow )	


DIR-HRNet	
384x384	
5.49	
45.2	


DIR-BHRNet	
384x384	
6.32	
52.4 ( 15.9\%\uparrow )	


DIR-BHRNet-25	
384x384	
5.10	
50.4 ( 11.5\%\uparrow )	


DIR-HRNet	
512x512	
9.77	
39.3	


DIR-BHRNet	
512x512	
11.23	
52.8 ( 34.4\%\uparrow )	


COCO	
DIR-HRNet	
256x256	
2.44	
36.2	


DIR-BHRNet	
256x256	
2.81	
39.2 ( 8.3\%\uparrow )	


DIR-HRNet	
384x384	
5.49	
47.8	


DIR-BHRNet	
384x384	
6.32	
50.5 ( 5.6\%\uparrow )	


DIR-BHRNet-25	
384x384	
5.10	
49.5 ( 3.6\%\uparrow )	


DIR-HRNet	
512x512	
9.77	
47.3	


DIR-BHRNet	
512x512	
11.23	
53.2 ( 12.5\%\uparrow )	


TABLE VI: The comparison results (ablation studies) of DIR-HRNet and DIR-BHRNet on COCO and CrowdPose datasets.


Finally, we compare the performance of DIR-BHRNet with state-of-the-art methods on COCO and CrowdPose datasets, as shown in Table V.
The results show that DIR-BHRNet with the head module of a single 3x3 convolutional layer (tagged by *) outperforms the EfficientHRNet models with GFLOPs <= 4.2.
For example, considering EfficientHRNet with 2.1 GFLOPs, the DIR-BHRNet∗-25 with 1.91 GFLOPS perform a  9\%  improvement in terms of GFLOPS and a  15.4\%  improvement in terms of mAP.
Compared to EfficientHRNet with 4.2 GFLOPs, DIR-BHRNet∗-32 performs an approximately  23.1\%  reduction in GFLOPs (3.23) and a 0.9% improvement in terms of mAP.
DIR-BHRNet-25 performs 49.5 mAP which is much higher than the state-of-the-art methods, EfficientHRNet, MobileNet, Lightweight OpenPose, and performs 5.10 GFLOPS which is much lower than the MobileNet and Lightweight OpenPose.
Furthermore, DIR-BHRNet-32 performs a higher mAP of 50.5 with 6.32 GFLOPS.
We observed that DIR-HRNet-32 performs similarly to DIR-BHRNet-32 in terms of GFLOPS (5.49 vs 6.32) and average latency (79.6ms vs 89.0ms, i.e., > 10 FPS).
DIR-BHRNet-32 outperforms DIR-HRNet-32 with an improvement of 5.6% (50.5/47.8) mAP.
We tend to prefer the network with a higher mAP value when the network achieves a real-time performance (>10 FPS).
In this work, we use DIR-BHRNet-32 as the default lightweight network by considering a balanced performance of GFLOPS and mAP.




Fig. 5: The comparison (Pareto) between our lightweight networks and the state-of-the-art real-time MPPE methods.


The higher mAP value indicates better performance and the lower GFLOPs indicate lower computational cost/latency.
In this work, we expect a high value of mAP with low GFLOPs, which is a Pareto efficiency problem.
Therefore, we visually compare the performance of our lightweight networks with the state-of-the-art methods, as shown in Figure 5.
The results show that DIR-BHRNet basically occupies the upper left, which means that DIR-BHRNet dominates the other methods.
Exceptionally, EfficientHRNet performs a 52.8 mAP with 7.7 GFLOPs.
However, the network with 7.7 GFLOPs hardly performs real-time MPPE on mainstream smartphones.
In contrast, our DIR-BHRNet performs a balance performance of 50.5 mAP and 6.32 GFLOPs, which performs more than 10 FPS on mainstream smartphones (see subsection V-B).








V-B Results on Smartphones



In this work, we integrate the trained DIR-HRNet and DIR-BHRNet into an Android executable file that runs on smartphones, as the framework in Figure 4.
The program collects images from the camera of smartphones as the input of DIR-BHRNet.
The visualization of the program with DIR-BHRNet on Android smartphones is shown in Figure 6.
We evaluate the proposed methods, DIR-HRNet and DIR-BHRNet, from the aspects of latency and memory usage on smartphones.






	
 Refer to caption 	


Fig. 6: Visualization of the Android UI on smartphones with the DIR-BHRNet for real-time MPPE. For more details, please refer to the video description 1.


V-B1 Memory Usage



Memory usage is a crucial factor for real-time applications on mobile devices.
The memory usage of a network in a program is approximately proportional to the number of network parameters.






Programs	
Input size	
Memory usage	
Percentage	


/8G (%)	
/12G (%)	


DIR-HRNet	
 256\times 256 	
80MB	
1.0%	
0.67%	


 384\times 384 	
112MB	
1.4%	
0.93%	


 512\times 512 	
148MB	
1.85%	
1.23%	


DIR-BHRNet	
 256\times 256 	
90MB	
1.13%	
0.75%	


 384\times 384 	
125MB	
1.56%	
1.04 %	


 512\times 512 	
172MB	
2.1%	
1.43 %	


TABLE VII: Memory usage
  - rev_ev_780a1fce280b79184583f22e · wrk_5d5897e3c3dd5712a6b0b631 · parsed_9fce8589802f803a61d34141 [40000, 48000):  of our MPPE methods on Android smartphones which are observed in Android Studio.


We therefore observe the memory usage of DIR-HRNet and DIR-BHRNet programs on Android smartphones rather than all other state-of-the-art networks.
Specifically, we collect the memory usage by using CPU Profiler, as shown in Table VII.
The memory usage of DIR-HRNet and DIR-BHRNet programs with









Networks

(input size)
	
Smartphones	
#Params	
GFLOPS	
FPS(Latency/ms)	


 


DIR-HRNet

 (256\times 256) 
	
Redmi K40	
2.51M	
2.44	
24.7 / (40.5)	


Xiaomi 10	
29.2 / (34.2)	


Xiaomi 12	
32.3 / (31.0)	


 


DIR-BHRNet

 (256\times 256) 
	
Redmi K40	
6.03M	
2.81	
21.4 / (46.7)	


Xiaomi 10	
25.3 / (39.5)	


Xiaomi 12	
27.9 / (35.8)	
	


 


DIR-HRNet

 (384\times 384) 
	
Redmi K40	
	
	
10.8 / (92.6)	


Xiaomi 10	
2.51M	
5.49	
13.2 / (75.8)	


Xiaomi 12	
	
	
13.7 / (73.0)	


	
Redmi K40	
	
	
10.5 / (95.2)	


	
Xiaomi 10	
6.03M	
6.32	
11.4 / (87.7)	


 


DIR-BHRNet

 (384\times 384) 
	
Xiaomi 12	
	
	
11.8 / (84.7)	


 


DIR-HRNet

 (512\times 512) 
	
Redmi K40	
2.51M	
9.77	
4.0 / (250.0)	


Xiaomi 10	
5.1 / (196.1)	


Xiaomi 12	
5.4 / (185.2)	


 


DIR-BHRNet

 (512\times 512) 
	
Redmi K40	
6.03M	
11.23	
3.4 / (294.1)	


Xiaomi 10	
4.1 / (244.0)	


Xiaomi 12	
4.3 / (232.6)	


TABLE VIII: The FPS and latency results of our networks with various input sizes on Android smartphones.


different input sizes ranges from 80MB to 172MB, which is from  0.67\%  to  2.1\%  of the used smartphones with 8G or 12G memory usage.
The results demonstrate that the memory usage of our lightweight model is reasonable for real-time applications on the current mainstream smartphones.






V-B2 Latency



To evaluate the latency of our methods, we test DIR-HRNet and DIR-BHRNet on Android smartphones with the input sizes of  256  \times  256 ,  384  \times  384  and  512  \times  512 .
We measure the frames per second of these methods on Android smartphones, as the results in Table VIII.
The DIR-HRNet with an input size of  384  \times  384  performs 10.8 FPS, 13.2 FPS, and 13.7 FPS on the Android smartphones Redmi K40, Xiaomi 10, and Xiaomi 12, respectively.
For the same setup, DIR-BHRNet performs a reasonable speed of 10.5 FPS, 11.4 FPS, and 11.8 FPS for real-time MPPE.
In summary, DIR-HRNet and DIR-BHRNet perform real-time MPPE with a speed of more than 10 FPS on the current mainstream smartphones.










VI Conclusions



In this work, we propose a novel lightweight network, DIR-BHRNet, for real-time multi-person pose estimation on smartphones.
Specifically, we design a new convolution module, DIR, by adding an extra depthwise convolution and shortcut connection to enhance the spatial feature for improving accuracy.
Furthermore, we propose a novel network structure, BHRNet, to balance the distribution of computational costs and reduce computational costs by reconfiguring the number of convolutional blocks.
We integrate the DIR module and BHRNet structure to build the novel lightweight network, DIR-BHRNet, for real-time MPPE.




We investigate the performance of the proposed DIR module and the lightweight DIR-BHRNet on the well-known COCO and CrowdPose datasets.
The results demonstrate that the novel DIR module and BHRNet structure in DIR-BHRNet contribute to a higher accuracy with a similar computational cost than the state-of-the-art methods.
Furthermore, we implement the lightweight DIR-BHRNet on mainstream Android smartphones for real-time MPPE with a speed of more than 10 FPS.
Finally, we release the Android executable file and source code to facilitate the development of real-time MPPE on smartphones.
In the future, we will investigate the attention mechanism in lightweight networks for improving the accuracy of real-time MPPE.
Furthermore, we will extend the proposed lightweight networks for real-time 3D MPPE and implement these methods on smartphones.






References



      
[1]

G. Lan, Y. Wu, F. Hu, and Q. Hao, “Vision-based human pose estimation via deep learning: A survey,” IEEE Transactions on Human-Machine Systems, vol. 53, no. 1, pp. 253–268, 2023.



      
[2]

A. Newell, Z. Huang, and J. Deng, “Associative embedding: End-to-end learning for joint detection and grouping,” in Advances in neural information processing systems, 2017, pp. 2277–2287.



      
[3]

Z. Cao, G. Hidalgo, T. Simon, S.-E. Wei, and Y. Sheikh, “OpenPose: realtime multi-person 2D pose estimation using part affinity fields,” IEEE transactions on pattern analysis and machine intelligence, vol. 43, no. 1, pp. 172–186, 2019.



      
[4]

M. Sandler, A. Howard, M. Zhu, A. Zhmoginov, and L.-C. Chen, “MobileNetV2: Inverted residuals and linear bottlenecks,” in Proceedings of the IEEE CVPR, 2018, pp. 4510–4520.



      
[5]

X. Zhang, X. Zhou, M. Lin, and J. Sun, “ShuffleNet: An extremely efficient convolutional neural network for mobile devices,” in Proceedings of the IEEE CVPR, 2018, pp. 6848–6856.



      
[6]

C. Neff, A. Sheth, S. Furgurson, and H. Tabkhi, “EfficientHRNet: Efficient scaling for lightweight high-resolution multi-person pose estimation,” arXiv preprint arXiv:2007.08090, 2020.



      
[7]

B. Cheng, B. Xiao, J. Wang, H. Shi, T. S. Huang, and L. Zhang, “HigherHRNet: Scale-aware representation learning for bottom-up human pose estimation,” in Proceedings of the IEEE CVPR, 2020, pp. 5386–5395.



      
[8]

H.-S. Fang, J. Li, H. Tang, C. Xu, H. Zhu, Y. Xiu, Y.-L. Li, and C. Lu, “AlphaPose: Whole-body regional multi-person pose estimation and tracking in real-time,” IEEE Transactions on Pattern Analysis and Machine Intelligence, 2022.



      
[9]

D. Osokin, “Real-time 2D multi-person pose estimation on CPU: Lightweight OpenPose,” arXiv preprint arXiv:1811.12004, 2018.



      
[10]

C. Yu, B. Xiao, C. Gao, L. Yuan, L. Zhang, N. Sang, and J. Wang, “Lite-HRNet: A lightweight high-resolution network,” arXiv preprint arXiv:2104.06403, 2021.



      
[11]

B. Xiao, H. Wu, and Y. Wei, “Simple baselines for human pose estimation and tracking,” in Proceedings of the European conference on computer vision (ECCV), 2018, pp. 466–481.



      
[12]

Z. Zhuang and Y. Zhou, “Fastervoxelpose+: Fast and accurate voxel-based 3d human pose estimation by depth-wise projection decay,” in Asian Conference on Machine Learning. PMLR, 2024, pp. 1763–1778.



      
[13]

M. Tan and Q. Le, “EfficientNet: Rethinking model scaling for convolutional neural networks,” in International Conference on Machine Learning. PMLR, 2019, pp. 6105–6114.



      
[14]

Y. Cai, H. Li, G. Yuan, W. Niu, Y. Li, X. Tang, B. Ren, and Y. Wang, “Yolobile: Real-time object detection on mobile devices via compression-compilation co-design,” in Proceedings of the AAAI conference on artificial intelligence, vol. 35, no. 2, 2021, pp. 955–963.



      
[15]

Y. He, X. Zhang, and J. Sun, “Channel pruning for accelerating very deep neural networks,” in Proceedings of the IEEE international conference on computer vision, 2017, pp. 1389–1397.



      
[16]

X. Shen, G. Yuan, W. Niu, X. Ma, J. Guan, Z. Li, B. Ren, and Y. Wang, “Towards fast and accurate multi-person pose estimation on mobile devices,” arXiv preprint arXiv:2106.15304, 2021.



      
[17]

D. Chen, Y. Li, M. Qiu, Z. Wang, B. Li, B. Ding, H. Deng, W. Lin, and J. Zhou, “Adabert: Task-adaptive bert compression with differentiable neural architecture search,” arXiv preprint arXiv:2001.04246, 2020.



      
[18]

L. N. Huynh, Y. Lee, and R. K. Balan, “DeepMon: Mobile GPU-based deep learning framework for continuous vision applications,” in Proceedings of the 15th Annual International Conference on Mobile Systems, Applications, and Services, 2017, pp. 82–95.



      
[19]

M. Xu, M. Zhu, Y. Liu, and X. Liu, “DeepCache: Principled cache for mobile deep vision,” in Proceedings of the 24th Annual International Conference on Mobile Computing and Networking, 2018, pp. 129–144.



      
[20]

Y. Kim, J. Kim, D. Chae, D. Kim, and J. Kim, “ \mu Layer: Low latency on-device
  - rev_ev_56720bbcba4cc8bbe6ea6f8f · wrk_36aa480212e550acac87c352 · parsed_32058fabfd2d20adec8baf44 [0, 8000): 
HierLight-YOLO: A Hierarchical and Lightweight Object Detection Network for UAV Photography

Journal: xxxxxxxxxx


Defan Chen

Affiliation: School of Mathematical Sciences, Shenzhen University, Shenzhen, 518060, Guangdong, China

  
Yaohua Hu

Affiliation: School of Mathematical Sciences, Shenzhen University, Shenzhen, 518060, Guangdong, China

  
Luchan Zhang

Email: zhanglc@szu.edu.cn

Corresponding author: Corresponding author

Affiliation: School of Mathematical Sciences, Shenzhen University, Shenzhen, 518060, Guangdong, China



Abstract

    
The real-time detection of small objects in complex scenes, such as the unmanned aerial vehicle (UAV) photography captured by drones,
has dual challenges of detecting small targets ( < 32×32 pixels) and maintaining real-time efficiency on resource-constrained platforms.
While YOLO-series detectors have achieved remarkable success in real-time large object detection, they suffer from significantly higher false negative rates for drone-based detection where small objects dominate, compared to large object scenarios.
This paper proposes HierLight-YOLO, a hierarchical feature fusion and lightweight model that enhances the real-time detection of small objects, based on the YOLOv8 architecture.
We propose the Hierarchical Extended Path Aggregation Network (HEPAN), a multi-scale feature fusion method through hierarchical
cross-level connections, enhancing the small object detection accuracy.
HierLight-YOLO includes two innovative lightweight modules: Inverted Residual Depthwise Convolution Block (IRDCB) and Lightweight Downsample (LDown) module, which significantly reduce the model’s parameters and computational complexity without sacrificing detection capabilities.
Small object detection head is designed to further enhance spatial resolution and feature fusion to tackle the tiny object (4×4 pixels) detection.
Comparison experiments and ablation studies on the VisDrone2019 benchmark demonstrate state-of-the-art performance of HierLight-YOLO:
the nano-scale HierLight-YOLO-N maintains strong detection capability (35.8% AP0.5) at just 2.2M parameters (26.7% fewer than YOLOv8-N), proving its suitability for edge deployment;
the small-scale HierLight-YOLO-S achieves the state-of-the-art accuracy 44.9% AP0.5 among S-scale models with only 7.8M parameters (29.7% fewer than YOLOv8-S);
the medium-scale variant HierLight-YOLO-M outperforms other M-scale models by 50.2% AP0.5 (surpassing YOLOv8-M by 5.6%), with competitive 17.9M parameters.
Ablation studies validate each component’s contribution, with HEPAN improving AP0.5 by 0.8% over conventional feature pyramids and IRDCB reducing parameters by 22.1% without accuracy loss.

  



Keywords: 

Small object detection , Hierarchical feature fusion , Lightweight module design , UAV photography




1 Introduction



As drone technology rapidly advances, aerial photography has become an essential tool in various fields, such as disaster monitoring, traffic management, search and rescue, and agricultural oversight.
Unlike traditional ground-based methods, drone imagery provides a high-altitude perspective, wide coverage, and reduced operational costs.
Real-time, accurate detection is crucial for effective drone deployment across these applications - whether identifying survivors and hazards in disaster response or detecting subtle anomalies for precision crop management.
However, small object detection in drone imagery presents significant challenges, including complex backgrounds, low-contrast objects, and dynamic environmental conditions, which frequently result in missed detections and false alarms [1, 2].
Overcoming these limitations would enable more reliable and efficient drone operations, maximizing their potential in demanding real-world scenarios.




Existing object detection methods can be broadly categorized into two approaches: two-stage models, which first generate region proposals and then classify and refine them, such as the R-CNN series [3, 4, 5], and single-stage models, which perform detection in a single pass by treating object detection as a regression problem, such as the YOLO series [6, 7, 8, 9, 10, 11, 12, 13, 14].
While two-stage methods offer high accuracy through region proposal networks, their computational complexity often hinders real-time performance. In contrast, single-stage models achieve faster inference, though traditionally with some accuracy trade-offs.
Recent advancements of the YOLO family have bridged critical performance gaps through anchor-free detection and enhanced feature fusion to achieve a speed-accuracy balance for real-time applications.




Significant challenges remain in detecting small objects within complex aerial scenes.
These limitations persist due to inherent difficulties in capturing discriminative features from low-resolution objects among cluttered backgrounds and scale variations.




Recent studies have pursued several architectural strategies to enhance small object detection.
Multi-scale feature fusion approaches have evolved from the seminal Feature Pyramid Network (FPN) [15], which established hierarchical feature combination through top-down pathways with lateral connections, to more sophisticated variants like Path Aggregation Network (PANet) [16] that introduced complementary bottom-up information flow.
The field further advanced with Bidirectional FPN (BiFPN)’s learnable cross-scale feature weighting, enabling dynamic importance allocation across resolution levels [17].
Parallel developments in attention mechanisms have introduced content-aware feature modulation, allowing networks to focus computational resources on semantically salient regions [18].
Meanwhile, lightweight design paradigms have emerged through architectural innovations such as depthwise separable convolutions in MobileNets [19, 20, 21], channel shuffling operations in ShuffleNets [22, 23], and neural architecture search-derived scaling principles in EfficientNets [24, 25].
While these methods perform well in reducing computational overhead for general object detection, they remain insufficient to deal with extremely small object detection against cluttered backgrounds and varying scales in drone-specific scenarios.
These persistent challenges highlight the need for specialized solutions in aerial imagery analysis.




To address the limitations of existing models in small object detection of the complex drone-captured scenarios, we propose HierLight-YOLO, an enhanced lightweight architecture based on YOLOv8 that significantly improves small object detection while maintaining computational efficiency for resource-constrained devices.




The major contributions of this work include:


1. 

Hierarchical Feature Fusion Architecture: We propose the Hierarchical Extended Path Aggregation Network (HEPAN), which extends conventional PANet through two key innovations: (1) intermediate convolutional blocks with residual connections to strengthen gradient propagation, and (2) bidirectional multi-scale feature fusion that preserves both high-resolution details and rich semantic information. It enhances multi-scale feature fusion through hierarchical cross-level connections, substantially improving small object recognition.




2. 

Lightweight Network Optimization: Our redesigned Inverted Residual Depthwise Convolution Block (IRDCB) module combines depthwise separable convolutions [26] with an inverted residual structure [20], achieving 22.1% fewer parameters than the original C2f module while maintaining comparable accuracy.
The introduced Lightweight Downsample (LDown) module further reduces parameter count by 11.4% through optimized channel compression, enabling real-time operation on edge devices with limited computational resources.




3. 

Small Object Detection Head: We introduce an additional detection head specifically designed for small objects. By strategically fusing shallow spatial features with deep semantic features through cross-l
  - rev_ev_0bf6324bc02bcf71a3921729 · wrk_36aa480212e550acac87c352 · parsed_32058fabfd2d20adec8baf44 [8000, 16000): ayer connections, this enhancement significantly improves detection recall for objects smaller than 32×32 pixels while maintaining computational efficiency.








Through comprehensive evaluation on the VisDrone2019 benchmark [27], our proposed HierLight-YOLO models demonstrates significant improvements over baseline YOLOv8 models across multiple metrics.
The proposed architecture achieves a 3.3% increase in average precision (AP) for small objects ( < 32×32 pixels) while maintaining real-time processing speeds of 133 FPS on an NVIDIA RTX 6000 Ada.
As visualized in Fig. 1, our model’s class activation heatmaps reveal two critical advantages: (1) stronger thermal responses concentrated on small objects (3-5× higher intensity values compared to baseline YOLOv8), and (2) more precise spatial localization evidenced by tighter heat distribution around object boundaries.
These visualizations quantitatively confirm that HEPAN’s hierarchical feature fusion and the improved lightweight modules effectively enhance the model’s ability to capture fine-grained features in challenging drone scenarios.



 Refer to caption 
Figure 1: Comparison of heat maps between baseline YOLOv8-S model and our proposed HierLight-YOLO-S model.
The color spectrum (blue → red) indicates relative attention intensity, with red regions denoting high model focus.
Our HierLight-YOLO-S model shows significantly improved attention allocation to small objects and their surroundings compared to the baseline YOLOv8-S.
The red bounding boxes highlight regions where HierLight-YOLO-S achieves superior small object detection.





2 Related Work



A fundamental challenge in object detection lies in effectively recognizing objects across varying scales, particularly small objects that often comprise fewer than 0.1% of an image’s pixels.
These small objects suffer from severe feature degradation during repeated convolution operations in deep convolutional networks, making them prone to being lost in deeper layers.
The research community has progressively developed increasingly sophisticated multi-scale feature fusion approaches to address this limitation.
Early detection frameworks such as R-CNN [3] and Fast R-CNN [4] relied on single-scale feature extraction, inherently limiting their multi-scale detection capability.
While Faster R-CNN [5] introduced the Region Proposal Network (RPN) for candidate generation, it remained constrained by fixed-scale feature processing.
A breakthrough came with the FPN [15], which established the now-standard paradigm of top-down multi-resolution feature fusion through lateral connections.
Subsequent innovations have further refined this approach: PANet [16] augmented FPN with bottom-up path augmentation to strengthen feature flow, while Adaptively Spatial Feature Fusion (ASFF) [28] introduced adaptive spatial weighting to dynamically emphasize the most discriminative features across scales.
The field has also explored automated architecture design with Neural Architecture Search Feature Pyramid Network (NAS-FPN) [29], though at considerable computational expense.
Currently, BiFPN [17] represents the state-of-the-art through its learnable cross-scale feature weighting mechanism, demonstrating that carefully designed fusion strategies can significantly boost small object detection without prohibitive computational overhead.




Recent advances in lightweight network design have significantly enhanced the deployment of deep learning models in resource-constrained environments.
The field has evolved through several key innovations: MobileNet [19] pioneered the use of depthwise separable convolutions, reducing computational complexity by up to 8-9× compared to standard convolutions while maintaining competitive accuracy.
ShuffleNet [23] advanced this paradigm by introducing channel shuffling operations to enable efficient cross-group information exchange in grouped convolutions.
A major breakthrough came with EfficientNet [24], which established a principled compound scaling method to jointly optimize network width, depth, and resolution.
Subsequent architectures like CSPNet [30] demonstrated that cross-stage partial connections could simultaneously reduce computation by 20% while enhancing gradient flow.
GhostNet [31] further pushed efficiency boundaries through its ghost module, which generates additional feature maps via cheap linear operations rather than expensive convolutions.
These innovations collectively represent an evolutionary trajectory where each new architecture builds upon and refines the core ideas of its predecessors, progressively improving the trade-off between computational efficiency and model performance for edge deployment scenarios.




Real-time end-to-end object detection has achieved remarkable progress through the dual evolution of YOLO-series architectures and transformer-based approaches. The YOLO family [6, 7, 8, 9, 10, 11, 14, 12] established the dominant paradigm for efficient detection via unified regression frameworks. Recent innovations like YOLOv10 [13] demonstrate further improvements through introducing transformer-enhanced hybrid encoders that eliminate non-maximum suppression (NMS) bottlenecks while maintaining <2ms latency on GPU hardware. RT-DETR [32] further revolutionized this field by employing CNN backbones with a transformer-based hybrid encoder (featuring scale-aware feature fusion via AIFI and CCFM modules) and decoder, enhanced through uncertainty-minimal query selection.
Parallel advancements in training efficiency include DEIM [33], which reduces convergence time by 40% through dense one-to-one matching, and D-FINE [34] that improves occlusion handling by 18% AP through decoupled position-size prediction. These developments collectively push the boundaries of real-time detection in complex scenarios.
The latest YOLOv12 [35] integrates area attention mechanism and residual ELAN module to optimize multi-scale perception, and surpasses a number of models through flash attention mechanism optimization.
These developments collectively push the boundaries of real-time detection in complex scenarios.






3 Methodology



In this section, we present the details of the network design of our HierLight-YOLO model.
Our goal is to improve the detection performance of the YOLOv8 model, especially on the challenging task of small object detection in drone imagery.
We enhance the small object detection by focusing on optimizing the multi-scale feature fusion mechanism and introducing lightweight modules.
These innovations enable the model to capture the key feature information of small objects while maintaining excellent accuracy in complex and cluttered backgrounds.
In the following subsections, we will present the core aspects of these enhancements and explore their detailed implementation.
The overall structure of our enhanced network is demonstrated in Fig. 2.
It consists of three main components: the Backbone, the Neck, and the Head. The Backbone includes standard convolution (Conv), C2f, and our lightweight IRDCB modules, responsible for feature extraction and compression. The Neck uses the HEPAN to fuse multi-scale features, enhancing small object detection. The Head contains four detection layers of different scales to ensure that the model can accurately identify objects at multiple scales.




Figure 2: HierLight-YOLO architectural overview: (a) Backbone with IRDCB feature extraction block and LDown downsampling module;
(b) Hierarchical feature fusion via HEPAN neck; (c) Multi-scale detection head.


3.1 Hierarchical Feature Fusion Architecture



We propose the Hierarchical Extended Path Aggregation Network (HEPAN) to optimize feature fusion for small object detection, as shown in Fig. 3.
By introducing additional 1×1 convolutional layers in the neck network, HEPAN enhances feature extraction and representation capabilities, while dense residual connections are included to improve gradient flow stability.
Compared
  - rev_ev_ba851800f42daa52b97e6150 · wrk_36aa480212e550acac87c352 · parsed_32058fabfd2d20adec8baf44 [16000, 24000):  to traditional PANet and BiFPN structures, HEPAN achieves superior detection accuracy, particularly for small objects in complex backgrounds, through more detailed feature connections and efficient information flow.




Figure 3: HEPAN architecture:
(a) HFCC compresses input features  {F}_{\text{in}}  via 1×1 convolutions;
(b) Bidirectional feature fusion with dense skip connections.



Hierarchical Feature Channel Compression (HFCC)



Our hierarchical channel compression design, implemented through 1×1 convolutional layers at backbone outputs (P2-P5), is theoretically grounded in the Information Bottleneck Principle [36, 37, 38],
which states that effective feature representation requires compressing redundant information while preserving task-relevant semantics. For each hierarchical input feature  {F}_{\text{in}} , the channel compression operation performed by the 1×1 convolution to the compressed features  \tilde{F}_{\text{in}}  as




	
 \tilde{F}_{\text{in}}=\text{Conv}^{({\text{in}})}_{1\times 1}(F_{\text{in}}). 	
	
(1)	


This operation serves two key purposes: (1) it maximizes the mutual information  I(Y;\tilde{F}_{\text{in}})  between the compressed features  \tilde{F}_{\text{in}}  and the detection object  Y , while (2) minimizing  I(\tilde{F}_{\text{in}};F_{\text{in}})  to filter out irrelevant background noise and textures.
Through strategic channel dimension reduction (for example, compressing the P5 features from 1024 to 512 channels), the model maintains efficient computation while prioritizing the most important spatial and semantic information needed for accurate multi-scale object detection, particularly beneficial for lightweight network architectures.






Cross-Layer Dense Skip Connections



Building upon dense connection theory [39], our architecture employs cross-layer skip connections to enhance gradient propagation efficiency in deep networks. For shallow features  F_{l} , gradients flow to deeper fusion nodes  F_{l+j},j=1,\cdots,m  through




	
 \frac{\partial\mathcal{L}}{\partial F_{l}}=\sum_{j=1}^{m}\frac{\partial\mathcal{L}}{\partial F_{l+j}}\frac{\partial F_{l+j}}{\partial F_{l}}. 	
	
(2)	


This mechanism preserves high-resolution details in deep feature computation while mitigating gradient vanishing, particularly benefiting small object parameter updates.




We extend the bidirectional flow philosophy from PANet through a cross-layer aggregation structure that combines P2’s fine-grained details and P5’s global context, resolving spatial-semantic disparities to ensure robust scale variation handling.




The combined operation of channel compression and skip connections achieves optimal efficiency-representation balance.
The 1×1 convolutions serve as information filters, while cross-layer links create dense feedback loops that emphasize salient multi-scale features - a critical capability for small-object detection in complex environments.








3.2 Improved Lightweight Module



In the small object detection tasks, the computational complexity and parameter size of the model have a crucial impact on real-time performance and efficiency, especially when deployed on resource-constrained devices.
Consequently, lightweight model design is essential for enhancing detection speed and reducing power consumption.
We optimize the model architecture to reduce redundant computations while maintaining detection accuracy.
By designing a novel feature extraction module, we significantly decrease both the number of model parameters and computational costs without compromising performance.




Inverted Residual Depthwise Convolution Block (IRDCB)



The IRDCB module reconstructs feature fusion through an efficient architecture combining depthwise separable convolutions and channel rearrangement, achieving significant computational cost reduction while preserving feature representation quality.
Building upon MobileNetV2’s inverted residual structure [20], our module design specifically addresses multi-scale feature requirements in object detection.




Figure 4: IRDCB module structure.



As demonstrated in Fig. 4, our IRDCB module implements an efficient feature transformation  \mathcal{F}  for the input feature  \mathbf{x}_{\text{in}}  through three sequential phases with channel dimensions  c_{1}  (input) and  c_{2}  (output):




	
 \mathcal{F}(\mathbf{x}_{\text{in}})=\underbrace{\text{Conv}_{1\times 1}^{\downarrow}}_{\text{Compress}}\circ\underbrace{\text{DWConv}_{3\times 3}\circ\text{DWConv}_{3\times 3}}_{\text{Filter}}\circ\underbrace{\text{Conv}_{1\times 1}^{\uparrow}}_{\text{Expand}}(\mathbf{x}_{\text{in}}). 	
	
(3)	






1. 

Expand Phase. An 1×1 convolution projects input channels  c_{1}  to expanded dimension  c^{*}=\lfloor c_{1}t\rfloor  (expansion factor  t\geq 1 ). This operation achieves dual objectives: (1) preventing the feature degradation through richer channel space, which enhances fine-grained detail capture in subsequent depthwise convolutions; (2) improving the computation efficiency, as the 1×1 convolution cost ( c_{1}c^{*}HW ) substantially lower than standard convolution ( k^{2}c_{1}c^{*}HW  for kernel size  k ).




2. 

Filter Phase. The  c^{*}HW  expanded features are input into dual-layer depthwise convolution (DWConv) with the group number  c^{*}  in each layer, implementing channel-wise spatial filtering.
The computation complexity of our channel spatial filtering DWConv is  c^{*}k^{2}HW , which achieves a significant computaitonal efficiency improvement from the standard convolution with complexity  c^{*2}k^{2}HW .
Additionally, it enhances nonlinear representation through two independent spatial filtering operations using 3×3 kernels with stride 1 and padding 1, effectively capturing complex local patterns such as edges and textures while mitigating gradient vanishing in deep networks.




3. 

Compress Phase. The filtered features  c^{*}HW  are compressed back to the object channel number  c_{2}  via a 1×1 convolution, which simultaneously performs feature selection and dimensionality alignment.
This operation functions as an efficient channel attention mechanism, where learnable kernels selectively preserve shallow spatial detail channels critical for small object detection while suppressing redundant background textures.
The transformation ensures output compatibility ( c_{2}  channels) for subsequent fusion operations with other backbone features, maintaining both representational quality and architectural flexibility.




4. 

Residual Connection. The module implements a conditional residual path governed by channel dimensions,




	
 \mathbf{x}_{\text{out}}=\begin{cases}\mathbf{x}_{\text{in}}+\mathcal{F}(\mathbf{x}_{\text{in}}),&\text{if }c_{1}=c_{2}\\
\mathcal{F}(\mathbf{x}_{\text{in}}),&\text{otherwise}\end{cases} 	
	
(4)	


where  \mathbf{x}_{\text{in}}  is the input feature with dimension  c_{1} , and  \mathbf{x}_{\text{out}}  is the output feature with dimension  c_{2} .
This design provides dual-mode operation: identity mapping with skip connection when  c_{1}=c_{2}  to preserve gradient flow in deep networks; and pure transformation when channel dimensions mismatch (e.g., during cross-level feature fusion), ensuring optimal feature adaptation throughout the network hierarchy.










Lightweight Downsample (LDown) Module



The LDown module is designed to efficiently reduce both spatial dimensions and channel capacity of feature maps, optimizing computational efficiency while preserving critical multi-scale information.
It consists of two cascaded convolutional layers: a spatial-refining layer and a channel-compressing layer, with configurable kernel size  k  and stride  s  to control downsampling strength,




	
 F_{\text{out}}=\text{Conv}_{1\times 1}^{(2)}\circ\text{Conv}_{k\times k,s}^{(1)}(F_{\text{in}}), 	
	
(5)	


where  F_{\text{in}}  is the input feature, and  F_{\text{out}}  is the output feature.
The first layer  \text{Conv}_{k\times k,s}^{(1)}  applies a  k\time
  - rev_ev_c671e193013ee73a22a16c77 · wrk_36aa480212e550acac87c352 · parsed_32058fabfd2d20adec8baf44 [24000, 32000): s k  convolution with stride s and group size  g=c_{1}  (equivalent to a depthwise convolution).
With stride  s , the  k\times k  kernel reduces the spatial resolution of the input feature map (e.g.,  H\times W\to\lfloor H/s\rfloor\times\lfloor W/s\rfloor ), enabling the model to capture coarser-grained context at lower computational cost.
The second layer  \text{Conv}_{1\times 1}^{(2)}  follows with a 1×1 convolution to transform the channel dimension from  c_{1}  to  c_{2} . The 1×1 kernel operates on each spatial position independently, mixing channel information without altering spatial resolution. Its lower complexity ensures subsequent layers process fewer but more informative features.








3.3 Small Object Detection Head



To address the challenge of detecting objects smaller than 32×32 pixels in UAV images, we introduce a dedicated small object detection head to enhance spatial resolution and feature fusion. This method extends the traditional P3-P5 hierarchy with a high-resolution (160×160) layer.
The small object detection layer operates through a two-stage feature transformation framework, defined as a composition of upsampling and fusion operations.




The upsampling operation  \phi_{s}  is designed as the nearest-neighbor upsampling with a scaling factor  s ,




	
 F_{\text{upsamp}}(c,x,y)=\phi_{s}(F)=F\left(c,\left\lfloor\frac{x}{s}\right\rfloor,\left\lfloor\frac{y}{s}\right\rfloor\right), 	
	
(6)	





where for an input feature map  F\in\mathbb{R}^{C\times H\times W} , the upscaled output  \phi_{s}(F)\in\mathbb{R}^{C\times sH\times sW} is computed by replicating each pixel  (c,i,j)  in  F  to an  s\times s  block in the output.




In the first stage of our feature upsampling, we employ upsampling operation  \phi_{2}  in which the nearest-neighbor interpolation transform the  80\times 80  resolution features  F_{\text{P3}}\in\mathbb{R}^{C\times 80\times 80}  from the neck network’s P3 layer into a  160\times 160  feature map.




It ensures that each  2\times 2  block in the upsampled feature map corresponds to a single pixel in the original feature map, preserving the original pixel values without introducing any interpolation artifacts. This upsampling step elevates the spatial resolution of the feature map, enabling better alignment with higher-layer features in subsequent fusion stages and retaining fine-grained details critical for small object detection.




In the second stage, we obtain a merged concatenated feature by using the channel-wise concatenation to combine the upsampled features  \phi_{2}(F_{\text{P3}})\in\mathbb{R}^{C_{1}\times 160\times 160}  with shallow P2 features  F_{\text{P2}}\in\mathbb{R}^{C_{2}\times 160\times 160}  from the backbone network,




	
 F_{\text{merge}}=\text{Concat}(\phi_{2}(F_{\text{P3}}),F_{\text{P2}}). 	
	
(7)	


This fusion process concatenates feature maps along the channel dimension, preserving both spatial information and channel-wise semantics.




This approach effectively merges the spatial detail features from the shallow P2 layer, which capture edge and texture information, with the semantic context features from the deeper neck layers.




The resultant 160×160 feature map offers a spatial sampling density fourfold higher than the standard P3 layer. The increased sampling density endows the model with several advantages. It enables the model to detect objects as small as 4×4 pixels, corresponding to 1/40 of a feature map cell. This finer granularity reduces the likelihood of false negatives that often occur due to missed annotations of small objects.








4 Experiments and Analysis



4.1 Dataset



We conduct our experiments using the VisDrone2019 dataset [27], an aerial imagery benchmark developed by Tianjin University. This dataset contains 10,209 annotated images (2000×1500 to 480×360 resolution) captured from drone perspectives, with official splits for training (6,471 images), validation (548 images), test (1610 images), and competition sets (1580 images).




Compared to ground-level datasets like MS COCO [40] and Pascal VOC2012 [41], VisDrone presents unique challenges including distinct camera angles (nadir and oblique views), diverse lighting/weather conditions, and complex backgrounds (urban, park, and school environments).
The dataset annotates 10 object categories critical for drone applications, including pedestrians, cars, bicycles, and traffic devices, making it particularly suitable for evaluating small object detection in real-world scenarios.






4.2 Experimental Environment



Our experiments were conducted on an Ubuntu 24.04.1 system with Python 3.10.14, PyTorch 2.3.1, and CUDA 11.8, utilizing an NVIDIA RTX 6000 Ada GPU. Based on the Ultralytics YOLOv8 framework, we trained models for 600 epochs with 640×640 input resolution, employing the Adam optimizer (lr=0.001, momentum=0.9) and early stopping (patience=20).
Evaluation followed COCO metrics including AP0.5:0.95 (IoU thresholds 0.50–0.95), AP50 (IoU thresholds 0.50),
ensuring comprehensive performance assessment under standardized conditions.






4.3 Comparison with State-of-the-arts



Table 1: Experimental results compared with other models in VisDrone2019-val.



Model	
AP {}_{0.5}(\%) 	
AP {}_{0.5:0.95}(\%) 	
Params(M)	
FLOPs(G)	


D-FINE-HGNETv2-N [34]	
36.2	
20.1	
3.7	
7.1	


DEIM-HGNETv2-N [33]	
36.1	
20.1	
3.7	
7.1	


YOLOv8-N [14]	
33.4	
19.4	
3.0	
8.1	


YOLOv8-N-P2 [14]	
35.3	
20.8	
2.9	
12.2	


YOLOv9-T [12]	
33.7	
19.5	
2.0	
7.6	


YOLOv10-N [13]	
32.1	
18.6	
2.7	
8.2	


YOLOv11-N [14]	
32.0	
18.6	
2.6	
6.3	


YOLOv12-N [35]	
33.5	
19.6	
2.6	
6.3	


HierLight-YOLO-N (Ours)	
35.8	
21.0	
2.2	
11.7	


DEIM-HGNETv2-S [33]	
44.8	
26.8	
10.2	
25.0	


HIC-YOLOv5 [42]	
44.3	
26.0	
9.3	
30.9	


TPH-YOLOv5-S [43]	
43.1	
26.3	
7.5	
36.7	


YOLOv8-S [14]	
40.9	
24.3	
11.1	
28.5	


YOLOv8-S-P2 [14]	
44.1	
26.5	
10.6	
36.7	


YOLOv9-S [12]	
40.0	
23.7	
7.2	
26.7	


YOLOv10-S [13]	
39.1	
23.1	
8.0	
24.5	


YOLOv11-S [14]	
39.4	
23.5	
9.4	
21.3	


YOLOv12-S [35]	
40.2	
24.2	
9.2	
21.2	


HierLight-YOLO-S (Ours)	
44.9	
27.3	
7.8	
33.7	


RT-DETRv2-S [44]	
46.0	
27.5	
19.9	
59.9	


RT-DETRv2-M* [44]	
48.2	
28.6	
31.1	
91.9	


DEIM-RTDETRv2-R18 [33]	
46.9	
28.0	
19.9	
59.9	


DEIM-HGNETv2-M [33]	
50.1	
30.4	
19.2	
56.4	


UAV-DETR-EV2 [45]	
47.0	
28.2	
13.0	
42.9	


UAV-DETR-R18 [45]	
49.4	
30.4	
21.3	
72.5	


YOLOv8-M [14]	
44.6	
27.3	
25.8	
78.7	


YOLOv8-M-P2 [14]	
49.2	
30.3	
25.0	
98.0	


YOLOv9-M [12]	
45.3	
27.7	
20.0	
76.5	


YOLOv10-M [13]	
44.7	
27.4	
16.5	
63.5	


YOLOv11-M [14]	
45.3	
27.8	
20.0	
67.7	


YOLOv12-M [35]	
44.9	
27.3	
20.1	
67.2	


HierLight-YOLO-M (Ours)	
50.2	
31.0	
17.9	
88.2	





We present a performance comparison between HierLight-YOLO and other available popular object detection models, as demonstrated in Table 1.
HierLight-YOLO achieves state-of-the-art object detection accuracy performance for three different scale variants (HierLight-YOLO-N/S/M), while maintaining competitive computational efficiency.




For nano-scale models, HierLight-YOLO-N attains 35.8% AP0.5 and 21.0% AP0.5:0.95, outperforming the YOLO variants YOLOv8-N [14], YOLOv8-N-P2 [14], YOLOv9-T [12], YOLOv10-N [13], YOLOv11-N [14], and YOLOv12-N [35] by 2.4%, 0.5%, 2.1%, 3.7%, 3.8%, 2.3% in AP0.5,
while having fewer parameters (2.2M) than most counterparts.




For small-scale models, HierLight-YOLO-S achieves the highest detection accuracy 44.9% AP0.5 and 27.3% AP0.5:0.95 among all compared S-size models.
It surpasses DEIM-HGNETv2-S [33], HIC-YOLOv5 [42], TPH-YOLOv5-S [43], YOLOv8-S [14], YOLOv8-S-P2 [14], YOLOv9-S [12], YOLOv10-S [13], YOLOv11-S [14], and YOLOv12-S [35]
by 0.1%, 0.6%, 1.8%, 4.0%, 0.8%, 4.9%, 5.8%, 5.5%, 4.7% in AP0.5,
while maintaining comparable or even fewer computations and parameters (7.8M).




For medium-scale models, HierLight-YOLO-M attains 50.2% AP0.5 and 31.0% AP0.5:0.95, outperforming the compared models including RT-DETRv2-S [44], RT-DETRv2-M* [44], DEIM-RTDETRv2-R18 
  - rev_ev_aa07168602db93ae60046539 · wrk_db6f245bb782a83b67559136 · abs_e26127a2ac2ffb6652ff2e98 [0, 1844): Large-kernel Convolutional Neural Networks (CNNs) deliver remarkable performance in vision tasks by significantly expanding receptive fields, yet their quadratic parameter growth critically impedes storage-efficient edge deployment. While existing efficient architectures adopt parameter-efficient depthwise separable convolution backbones that leverage techniques like low-rank approximation and weight sharing to compress depthwise convolutions, we identify a critical oversight: pointwise convolutions dominate parameter volume (>87% in models like RepLKNet-31B) and constitute the primary deployment bottleneck on resource-constrained edge devices. This results in prohibitive storage costs and severe memory-loading constraints on resource-limited devices (e.g., smartphones with 4-12 GB Random Access Memory (RAM)). To overcome this, we propose Channel Group-Shared (CGS) low-rank approximation, a novel Singular Value Decomposition (SVD)-based parameter-sharing strategy. CGS constructs a structured low-rank paradigm isomorphic to SVD decomposition, comprising shared (high-parameter-cost) down/up-projection matrices across channel groups within a layer and channel-group-specific (low-parameter-cost) scalable diagonal matrices. This group-sharing design achieves significant parameter reduction. Extensive experiments demonstrate that large-kernel CNNs (RepLKNet, ConvNeXt, SLaK) enhanced with CGS strike an empirically favorable balance between competitive performance and substantially reduced storage costs. Crucially, by alleviating storage constraints, reducing memory bandwidth pressure during loading, and minimizing model loading latency, CGS enables the feasible deployment of pre-trained large-kernel CNN models on edge devices, thereby bridging the gap between high-performance vision models and practical edge deployment.
  - rev_ev_d094f832cbe1fb02e6758632 · wrk_bc442bb57f0c6702b6c49e74 · parsed_48c71e9ce6d12da27aa1a241 [0, 8000): 
EDEA:
Efficient
Dual-Engine
Accelerator
for Depthwise Separable Convolution with Direct Data Transfer




Yi Chen, Jie Lou, Malte Wabnitz, Johnson Loh and Tobias Gemmeke

Affiliation: 
Chair of Integrated Digital Systems and Circuit Design,
RWTH Aachen University, Germany

Email: {chen, lou, wabnitz, loh, gemmeke}@ids.rwth-aachen.de




Abstract

    
Depthwise separable convolution (DSC) has emerged as a crucial technique, especially for resource-constrained devices.
In this paper, we propose a dual-engine for the DSC hardware accelerator, which enables the full utilization of depthwise convolution (DWC) and pointwise convolution (PWC) processing elements (PEs) in all DSC layers.
To determine the optimal dataflow, data reuse, and configuration of the target architecture, we conduct a design space exploration using MobileNetV1 with the CIFAR10 dataset.
In the architecture, we introduce an additional non-convolutional unit, which merges the dequantization, batch normalization (BN), ReLU, and quantization between DWC and PWC into a simple fixed-point multiplication and addition operation.
This also reduces the intermediate data access between the DWC and PWC, enabling streaming operation and reducing latency.
The proposed DSC dual-engine accelerator is implemented using the 22nm FDSOI technology from GlobalFoundries, occupying an area of 0.58  \text{mm}^{2} .
After signoff, it can operate at 1 GHz at TT corner,
achieving a peak energy efficiency of 13.43 TOPS/W with a throughput of 973.55 GOPS with 8-bit precision.
The average energy efficiency of all DSC layers on MobileNetV1 is 11.13 TOPS/W, demonstrating substantial hardware efficiency improvements for DSC-based applications.

  



Index Terms: 
Lightweight CNNs, depthwise separable convolution, dual engines, ASIC accelerator




I Introduction



Lightweight CNNs leverage depthwise separable convolution (DSC) to streamline model architectures. DSC decomposes standard convolution (SC) into depthwise convolution (DWC) and pointwise convolution (PWC) [1], significantly enhancing model efficiency and reducing computational footprint, which is crucial for AI applications on resource-constrained edge devices.




Efficient hardware implementation is crucial to fully leverage the benefits of DSC.
Although unified convolution engines for both DWC and PWC have been proposed [2] [3] [4], achieving full utilization of processing elements (PEs) for both DWC and PWC remains a challenge.
The differing proportions of DWC and PWC across layers in various architectures introduce a workload imbalance [5].
Efforts have been made to address this challenge.
For instance, a separate engine for DWC and PWC was proposed, enhancing efficiency by mitigating imbalances [6].
However, this approach does not allow for parallel execution of DWC and PWC.
Although separate DWC and PWC engines capable of parallel operation have been proposed [7] [8], these designs were primarily optimized for FPGA platforms.
However, FPGAs introduce overhead that obfuscates the actual throughput and energy efficiency potential of a specific architecture [9].
In the end, literature on ASIC implementations for energy-efficient DSC accelerators is scarce.




While DSC effectively reduces the number of parameters, DWC operates as a channel-wise convolution and PWC as an element-wise convolution, both exhibiting limitations in data reuse.
Therefore, the elimination of intermediate data transfer between DWC and PWC becomes crucial for further reduction of data movement.
Given the numerous design options for DSC, employing improper strategies may restrict the circuit-level design space, consequently limiting hardware performance.
Therefore, comprehensive early-stage design space exploration is vital, coupled with identifying appropriate quantization and mapping strategies to enhance hardware performance [10] [11]. The main contributions of this work are as follows:





• 

We conduct a design space exploration to characterize the workload requirements of MobileNetV1 [12] on the CIFAR10 dataset, aiming to achieve balanced operation in reconfigurable PEs. We determine optimal processing directions and PE sizes to minimize data movement and maximize PE utilization across different layers.




• 

A separate DSC engine is proposed. It supports parallel operation for DWC and PWC, reducing latency, and eliminating data movements of intermediate results. Additionally, it maintains 100% PE utilization for all DSC layers and is friendly to scaling PE sizes without impacting performance.




• 

The dequantization, BN, ReLU, and quantization units are merged into a simple fixed-point multiplication and addition operation.
This approach reduces the overall number of operations, minimizes data movement, and facilitates data transfer between DWC and PWC.




• 

A DSC accelerator is implemented in 22nm FDSOI technology. The post-layout results indicate that the dual-engine DSC accelerator can achieve the peak energy efficiency of 13.43 TOPS/W with a throughput of 973.55 GOPS at 0.8V. The average energy efficiency across all DSC layers on MobiltNetV1 is 11.13 TOPS/W, with an average throughput of 981.42 GOPS.








Fig. 1: Data flow and tile mapping in DWC and PWC.




II Design Space Exploration



The performance of accelerators is significantly impacted by memory footprint, with dataflow and layer tiling playing essential roles in determining computation sequence and optimizing memory utilization.
However, due to constraints in on-chip resources, it is impractical to store all layer parameters within on-chip memory.
Hence, identifying optimal dataflow and tile configurations for each layer becomes crucial to maximize accelerator performance [13].
Fig. 1 depicts a typical DSC layer, with DWC shown on the left and PWC on the right.
The input feature map (ifmap) size of DWC is  R  \times  C  \times  D , with corresponding kernel size  H  \times  W  \times  D , resulting in an output feature map (ofmap) size of  N  \times  M  \times  D .
The ofmap of the DWC, after batch normalization (BN) and ReLU, servers as the input for the PWC.
It convolves with  K  kernels of size  1  \times  1  \times  D  and yields an output with the size of  N  \times  M  \times  K .




To accommodate input data larger than the PE array, the layer should be partitioned into smaller tiles.
As depicted in Fig. 1, the process begins with DWC, where the ifmap is partitioned into tiles of size  T_{\rm r}  \times  T_{\rm c}  \times  T_{\rm d} , and the kernel is partitioned into tiles of size  H  \times  W  \times  T_{\rm d} , resulting in an output dimension of  T_{\rm n}  \times  T_{\rm m}  \times  T_{\rm d} .
The PWC ifmap undergoes convolutions with  T_{\rm k}  kernels, where each kernel has a tile size of  1  \times  1  \times  T_{\rm d} , resulting in a PWC output size  T_{\rm n}  \times  T_{\rm m}  \times  T_{\rm k} .




The sequence of data processing will indeed impact data reuse.
To achieve optimal performance, we investigate various dataflow configurations employing dedicated engines.
Specifically, five levels of convolution loops are considered.
Loop1: MAC within a convolution window size of  T_{r}  \times  T_{c}  for DWC ( T_{n}  \times  T_{m}  for PWC);
Loop2: Iterating across the ifmap size of  T_{d} ;
Loop3: Scanning the ifmap along the dimensions  R  \times  C  for DWC ( N  \times  M  for PWC);
Loop4: Iterating across the ifmap size of  D ;
Loop5: Iterating across the ofmap size of  K .




To determine the optimal design space on the hardware, we conducted an analysis encompassing both tiling size and data processing sequence within the DSC layers of MobileNetV1, utilizing the CIFAR10 dataset.
The loop order is segmented into two distinct sequences,
La: Loop1  \to  Loop2  \to  Loop3  \to  Loop4  \to  Loop5;
Lb: Loop1  \to  Loop2  \to  Loop4  \to  Loop3  \to  Loop5.
Only Loop3 and Loop4 are variable here due to data dependencies, while Loop5 is exclusive to PWC.
To accommod
  - rev_ev_b185f563e731e9b0d6efa2c5 · wrk_bc442bb57f0c6702b6c49e74 · parsed_48c71e9ce6d12da27aa1a241 [8000, 16000): ate all layers within the network, especially the later layers such as layers 11 and 12 with an ifmap size of 2, we constrained the tiled size to  T_{\rm n} = T_{\rm m} =1 or 2.
Hence, we categorize our exploration into four distinct groups, encompassing various loop orientations and tiling sizes.
To account for the diverse channel lengths and kernel sizes across different layers, each group is futher subdivided into 6 distinct cases, as outlined in Table I.




TABLE I: Seleted tiling sizes.


Case	
 T_{d} 	
 T_{k} 	


Case1	
4	
4	


Case2	
4	
8	


Case3	
4	
16	


Case4	
8	
4	


Case5	
8	
8	


Case6	
8	
16	







(a) 



(b) 



Fig. 2: Design space exploration (a) PE array size (b) Activation and weight access count (upper bar: activation, lower bar: weight).


The memory footprint results of different cases, including all DSC layers of MobileNetV1, are illustrated in Fig. 2.
The required PE array size exhibits a linear relationship with the tiling size  T_{\rm n} ,  T_{\rm m} ,  T_{\rm d}  and  T_{\rm k} .
The loop order La consistently demonstrates higher activation access count, while Lb consistently exhibits higher weight access count.
For the MobileNetV1 architecture, weight access count significantly outweighs activation access count (Fig. 2(b)).
Overall, loop order La with  T_{\rm n} = T_{\rm m} =2, in Case6 ( T_{\rm d} =8,  T_{\rm k} =16) achieves the lowest access count being our preferred choice for hardware implementation.
The corresponding equations are shown in Table II.




TABLE II: Equations for loop order La with  T_{\rm n} = T_{\rm m} =2.



Conv	
PE Array	
Activation Access	
Weight Access	


DWC	
 T_{\rm d}  \times  H  \times  W  \times  T_{\rm n}  \times  T_{\rm m} 	
 T_{\rm r}  \times  T_{\rm c}  \times  D  \times  \frac{N\times M}{T_{\rm n}\times T_{\rm m}} 	
 H  \times  W  \times  D 	


PWC	
 T_{\rm d}  \times  T_{\rm k}  \times  T_{\rm n}  \times  T_{\rm m} 	
N \times M \times D \times  \frac{K}{T_{\rm k}} 	
D \times K	






Fig. 3: Activation access count and reduction percentage


To further reduce memory accesses, minimizing intermediate data movement within the DSC layer is crucial.
In Fig. 3, we consider the reduction of memory accesses by eliminating external storage of intermediate activations.
For the baseline, we consider the total activation memory access to include both the input and output memory access of DWC and PWC.
After eliminating the intermediate data access, the total memory access changes to the sum of DWC input and PWC output.
Fig. 3 illustrates that eliminating the intermediate data access can achieve an access count reduction ranging from 15.4% to 46.9% compared to the baseline across different layers on MobileNetV1, with an total access reduction of 34.7%.






III Proposed Hardware Architecture



III-A Overall Architecture



Figure 4 illustrates the architecture of the proposed DSC accelerator, which consists of two convolution engines (DWC and PWC), along with a non-convolutional (Non-Conv) unit and two on-chip buffers.
These two on-chip buffers are dedicated to DWC and PWC, respectively.
The former consists of the DWC ifmap buffer, DWC weight buffer and an offline buffer dedicated to storing Non-Conv unit parameters.
The latter comprises an intermediate buffer and PWC weight buffer.
To alleviate the necessity of writing DWC activation to external memory and reading PWC activation from external memory, an intermediate buffer is inserted.
Additionally, to address the BN and ReLU between DWC and PWC, as well as to quantize the PWC input to the required precision, a Non-Conv unit is introduced.
The unit converts DWC’s output into PWC’s input by performing a single fixed-point multiplication and addition.




Fig. 4: Proposed system architecture.




III-B Dual Engines






(a) 



(b) 



Fig. 5: DSC dual engines (a) DWC engine (b) PWC engine.


The proposed DWC and PWC engine are depicted in Fig. 5(a) and Fig. 5(b).
The DWC engine consists of a fully parallel PE arrays capable of simultaneously computing 8 channels of ifmap, resulting in a total of 288 MAC operations.
Each column of PE performs 3 \times 3 MACs using an adder tree and produces the output of DWC, as illustrated in Fig. 5(a).
The DWC engine utilizes an ifmap of size 4 \times 4 \times 8 (5 \times 5 \times 8 when stride is 2) and a tiled kernel of size 3 \times 3 \times 8, and generates an ofmap of size 2 \times 2 \times 8.
The DWC ofmap has the same size as the PWC ifmap.
The PWC engine incorporates a total of 512 MAC operations.
It operates on an ifmap with dimensions 2 \times 2 \times 8 and a tiled kernel of size 1 \times 1 \times 8 \times 16, producing an ofmap with dimensions 2 \times 2 \times 16 (Fig. 5(b)).
Notably, this configuration is applicable to all layers of MobileNetV1 while maintaining 100% PE utilization.
In addition, PE arrays are friendly to scaling to enhance parallelism without reducing utilization.
Specifically, in DWC, the number of channels can be scaled, while in PWC, both the number of channels and kernels can be scaled.






III-C Non-Convolutional Unit



Between DWC and PWC, there are BN and ReLU functions.
Additionally, to maintains the same word length for PWC activation input as well as DWC activation output, quantization is required.
To facilitate the data transfer from DWC to PWC, a Non-Conv unit is introduced, encompassing dequantization, BN, ReLU and quantization.
In inference, all BN parameters ( \gamma ,  \beta ,  \mu ,  \sigma ,  \epsilon ) and quantization scaling factors ( s_{a} ,  s_{w} ) are fixed and can be pre-computed [14] [15].
As depicted in Fig. 6, these parameters and scaling factors can be simplified into a multiplication and addition:  y = k  \times  x + b , significantly reducing the number of operations.
The introduced Non-Conv unit not only reduces the amount of data needed to be stored in on-chip buffer but also minimizes data movement overhead, facilitating direct data transfer from DWC to PWC.
To cover all possible ranges of the values for  k  and  b  without losing precision, we select  k  and  b  as 24-bit fixed-point numbers with 8 integer bits and 16 fractional bits.



 Refer to caption 
Fig. 6: Integration of the Non-Conv unit.




III-D Timing



Figure 7 illustrates the timing of the dual convolution units.
The DWC and PWC can work in parallel, reducing overall latency and enhancing performance.
As shown in Fig. 7, the initiation takes 9 clock cycles before generating the first PWC output result.
The tiles latency ( Lat_{\rm tile} ) can be calculated using Eq. 1.
Due to the limitation posed by the ifmap buffer size, layers with larger dimensions must be partitioned into multiple tiled ifmaps to accommodate the buffer constraints.
The total latency ( Lat_{\rm total} ) of the layer can be calculated using Eq. 2. where  N  represents the number of tiled ifmaps.
The DWC PE arrays encounter more idle time due to fewer MAC operations in DWC compared to PWC.
For different layers, the 9 initiation cycles remain constant.
However, due to the change in ifmap/ofmap size, the initiation cycles account for a different contribution.




	
 Lat_{\rm tile}=(9+\lceil\frac{N}{T_{\rm n}}\rceil\times\lceil\frac{M}{T_{\rm m}}\rceil\times\lceil\frac{K}{T_{\rm k}}\rceil)\times T_{\rm period} 	
	
(1)	





	
 Lat_{\rm total}=Lat_{\rm tile}\times N\times\lceil\frac{D}{T_{\rm d}}\rceil 	
	
(2)	





Fig. 7: Pipeline timing of separate convolution units.






IV Experimental Results



The proposed DSC accelerator is realized using GlobalFoundries’ 22nm FDSOI technology.
After signoff, it can operate at a clock frequency of 1 GHz at typical (TT) corner.
The accelerator is simulated using QuestaSim, synthesized using Design Compiler, and place and route (P&R) is done with Innovus.
The power consumption is conducted using Primetime.
We trained the MobileNetV1 neural network on the CIFAR10 dataset using the PyTorch framework.
Afterwards, we quantized the weights and activations to 8 bits using
  - rev_ev_98065d4bbd9cc7c48545a295 · wrk_bc442bb57f0c6702b6c49e74 · parsed_48c71e9ce6d12da27aa1a241 [16000, 24000):  the LSQ [14] technique.
Fig. 8 illustrates the layout view of the DSC accelerator, occupying dimensions 825.032 µm \times 699.52 µm.
The area ratio of PWC to DWC is approximately 1.7X, which closely aligns with the PWC to DWC PE ratio of 1.8X (512 and 288).



 Refer to caption 
Fig. 8: Layout view.


Figure 9 illustrates the area and power breakdown of the proposed accelerator.
In terms of area, the DWC PE engine occupies 28.37 \%  of the total area, while the PWC PE engine occupies 47.90 \% .
Additionally, the Non-Conv unit accounts for 14.87 \%  of the total area.
Concerning power consumption, the PWC engine accounts for 66.23 \%  of the total power, followed by the DWC engine at 15.70 \% .
The others part in the power breakdown represents the power consumed by the clock tree.




Fig. 9: Area (left) and power (right) breakdown.


IV-A Latency and Power



Figure 10 illustrates the layerwise MAC operations and total latency.
There is a strong correlation between the number of MAC operations and the total latency.
Specifically, layers 1, 3, 5 and 11 exhibit a reduced number of MAC operations due to the stride of 2.
The ifmap/ofmap sizes for later layers are smaller.
According to Eq. 1, the initiation stage, which takes 9 cycles, accounts for a larger contribution, resulting in a slightly increased latency.
Fig. 11 illustrates the power and activation zero percentage of different layers.
The power reduces as the zero percentage increases.
Layer1 exhibits the highest power consumption of 117.7 mW.
In contrast, layer12 demonstrates the lowest power consumption of 67.7 mW, while the zero percentage for DWC and PWC are 97.4% and 95.3%, respectively.




Fig. 10: MAC operations and latency on different layers.


Fig. 11: Power and zero percentage on different layers.




IV-B Energy Efficiency and Throughput



Figure 12 shows the energy efficiency across different layers.
Layer10 demonstrates the highest energy efficiency of 13.43 TOPS/W, attributed to the high zero percentage (cf. Fig. 11).
Conversely, layer1 has the lowest energy efficiency of 8.7 TOPS/W.
The average energy efficiency of all layers is 11.13 TOPS/W.
The throughput across different layers is shown in Fig. 13.
Layers 0 to 4 achieve the highest throughput of 1024 GOPS.
As the number of layers increases, throughput slightly reduces due to the initiation cycles.
The lowest throughput in layers 11 and 12 is 905.6 GOPS.




Fig. 12: Energy efficiency on different layers.


Fig. 13: Throughput on different layers.




IV-C Comparison with previous works





[b]



TABLE III: Comparison with state-of-the-art works.



	
ISVLSI’19 [16]	
TCCE-TW’21 [17]	
TCASI’24 [18]	
VLSI-SoC’23 [4]	
This Work	


Technology	
65 nm	
40 nm	
28 nm	
22 nm	
22 nm	


Precision	
8 bit	
16 bit	
8 bit	
8 bit	
8 bit	


Voltage (V)	
1.08	
0.9	
0.9	
0.8	
0.8	


PE Count	
256	
128	
288	
72	
800	


Benchmark	
MobileNetV1	
MobileNetV1	
DTN†	
MobileNetV1	
MobileNetV1	


Conv Type	
DWC+PWC	
DWC+PWC	
SC+DSC	
DWC	
PWC	
DWC+PWC	


Power (mW)	
55.4	
112.5	
43.6	
25.6	
29.16	
72.5	


Frequency(MHz)	
100	
200	
200	
1000	
1000	
1000	


Area ( {\rm mm}^{2} )	
3.24	
2.168	
1.485	
0.25	
0.25	
0.58	


Throughput (GOPS)	
51.2	
38.8 (155.2‡ )	
215.6	
129.8	
115.38	
973.55	


Energy Efficiency	
0.92	
0.34 (1.36‡ )	
4.94	
5.07	
3.96	
13.43	


(TOPS/W)	


Area Efficiency	
15.8	
17.9 (71.6‡ )	
145.28	
519.2	
461.52	
1678.53	


(GOPS/ {\rm mm}^{2} )	


Normalized Energy	
7.73	
1.08 (4.32‡ )	
9.9	
5.07	
3.96	
13.43	


Efficiency (TOPS/W)	


Normalized Area	
266.86	
72.53 (290.12‡ )	
255	
519.2	
461.52	
1678.53	


Efficiency (GOPS/ {\rm mm}^{2} )	





† 

Depthfused trilateral network  ‡ Normalized to 8 bits using  (\frac{\rm Precision}{8})^{2} 









Table III presents the comparison with state-of-the-art (SotA) works.
To ensure a fair comparison, all selected references are based on post P&R results and peak performance.
Our work achieves the peak energy efficiency of 13.43 TOPS/W with a throughput of 973.55 GOPS and an area efficiency of 1678.53 GOPS/ \text{mm}^{2} .
Before technology scaling, our work surpasses [16], [17], [18], [4] by 14.6X, 9.87X, 2.72X, 2.65X in energy efficiency, respectively. Post-scaling to 22nm at 0.8V following the methodology in [19], our study maintains its advantage, outperforming them by 1.74X, 3.11X, 1.37X, 2.65X in energy efficiency and by 6.29X, 7.79X, 6.58X, 3.23X in area efficiency, respectively. Our research illustrates superior energy and area efficiency relative to existing works.
Specifically, when compared to [4], which realized a unified DSC engine using the same 22nm technology, our work not only demonstrates better results but also maintains high utilization and performance for all layers.








V Conclusion



In this paper, we first conduct design space exploration using the MobileNetV1 architecture on the CIFAR10 dataset to identify the optimal dataflow and tiling size considering all layers.
We then present a DSC accelerator with dual engines for DWC and PWC, supporting streaming operation and achieving 100% PE utilization.
A Non-Conv unit is introduced between DWC and PWC to facilitate data transfer, reduce data movement, and simplify computation.
Our results demonstrate the peak energy efficiency of 13.43 TOPS/W and the peak throughput of 1024 GOPS, with an average energy efficiency and throughput of 11.13 TOPS/W and 981.42 GOPS, respectively.
This dataflow is applicable to other datasets, and the accelerator is also suitable for other DSC-based networks.






Acknowledgment



This work is partially funded by the German Federal Ministry of Education and Research under grants 03ZU1106CA (NeuroSys) and 16ME0399 (NEUROTEC II), and by the German Federal Ministry for the Environment, Nature Conservation, Nuclear Safety and Consumer Protection under grant 67KI32006A (RESCALE).






References



      
[1]

W. Jiang et al., “A high-throughput full-dataflow MobileNetv2
accelerator on edge FPGA,” IEEE Trans. Comp.-Aided Des. Integ.
Cir. Sys. (TCAD), vol. 42, no. 5, pp. 1532–1545, 2023.



      
[2]

S. Yan et al., “An FPGA-based MobileNet accelerator considering
network structure characteristics,” in 31st Int. Conf. on Field
Programmable Logic and Appl. (FPL), 2021, pp. 17–23.



      
[3]

L. Xuan et al., “An FPGA-based energy-efficient reconfigurable
depthwise separable convolution accelerator for image recognition,”
IEEE Trans. on Circuits Syst. II, vol. 69, no. 10, pp. 4003–4007,
2022.



      
[4]

Y. Chen et al., “An energy-efficient and area-efficient depthwise
separable convolution accelerator with minimal on-chip memory access,” in
IFIP/IEEE 31st Int. Conf. on VLSI. (VLSI-SoC), 2023, pp. 1–6.



      
[5]

B. Li et al., “Dynamic dataflow scheduling and computation mapping
techniques for efficient depthwise separable convolution acceleration,”
IEEE Trans. Circuits Syst. I, vol. 68, no. 8, pp. 3279–3292, 2021.



      
[6]

X. Sang et al., “A real-time and high-performance MobileNet
accelerator based on adaptive dataflow scheduling for image classification,”
J. Real-Time Image Process., vol. 21, no. 1, 2023.



      
[7]

D. Wu et al., “A high-performance CNN processor based on FPGA for
MobileNets,” in 29th Int. Conf. on Field Programmable Log. and Appl.
(FPL), 2019, pp. 136–143.



      
[8]

J. Knapheide et al., “A high throughput MobileNetV2 FPGA
implementation based on a flexible architecture for depthwise separable
convolution,” in 30th Int. Conf. on Field Programmable Log. and Appl.
(FPL), 2020, pp. 277–283.



      
[9]

Y.-H. Chen et al., “Eyeriss: An energy-efficient reconfigurable
accelerator for deep convolutional neural networks,” IEEE J.
Solid-State Circuits (JSSC), vol. 52, no. 1, pp. 127–138, 2017.



      
[10]

S. Huang et al., “Hardware-aware quantization/mapping strategies for
compute-in-memory accelerators,” ACM Trans. Des. Autom. Electron.
Syst., vol. 28, no. 3, 2023.



      
[11]

M. Wabnitz et al., “Toolflow for the algorithm-hardware co-design of
mem

### NP-3 · 比较证据不足，尚不能作出新颖性判断

提出面向移动端推理的分块累加实现：利用瓶颈块内部变换逐通道的性质，将中间张量拆分为多个块并逐块计算、累加，从而避免完整物化大型中间张量。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有卡片均为 unknown：所读材料分别涉及缓冲区生命周期与内存规划、张量分配，以及按独立神经元组处理和中间张量释放。这些内容可说明相关工作关注推理内存管理，但不能据此确认或排除目标所述的中间张量分块执行、逐块累加及其算子适用条件。现有证据也未显示任何一篇参考文献披露了这些特征的完整组合；由于关键机制尚未核实，不能据此作出新颖性裁定。  
**置信度：** 0.98  
**报告摘要：** 已有研究从不同层面处理推理内存：LATTICE通过调度、内存布局及缓冲区生命周期管理降低峰值内存；Memory Planning for Deep Neural Networks通过静态分配规划管理中间张量；Fast and Scalable Abstract Interpretation for Deep Neural Networks则在抽象解释中按独立神经元组处理并提前释放大型中间张量。这些工作与本点同样关注中间数据及内存占用，但现有材料未确认其采用将瓶颈块中间张量分块、逐块执行并累加输出的机制，也未核实相应算子条件。因此目前尚不能据此作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_ec8dfbafacafb87ba6a96d0f：已读材料可用于比较 LATTICE 对 NPU 命令 DAG 的生命周期调度、分层内存放置及溢出/重载计划管理，并确认其报告降低峰值内存等效果。已读正文描述的是缓冲区驻留、地址复用约束和调度优化；没有确认将内部中间张量拆成拼接块并逐块执行，也没有确认逐块累加输出、仅保留一个中间块或相关算子条件。
F1：正文说明 LATTICE 将逻辑缓冲区映射为物理驻留，并通过生命周期、溢出/重载及地址复用约束管理内存；这些内容未说明内部中间张量被表示为较小张量的拼接并逐块执行变换，因此该机制无法确认。
F2：已读正文描述的是缓冲区驻留、溢出/重载和内存计划约束，未确认逐块累加输出、仅保留一个中间块，也未说明逐通道内部变换或相邻算子的尺寸比例条件；故不足以判断该特征。 (cards: card_5bd124d909a8d5d2c6f3dfc7)
  - wrk_6102d446e7c30ba03544b7a8：已读材料可用于有限比较 MemoMalloc 的 DNN 推理内存管理方式：其通过运行时捕获分配及静态内存规划，为中间张量安排内存，并讨论峰值与平均内存使用。已读内容未确认将某个内部中间张量拆成较小块顺序执行，也未确认逐块累加输出或相应的逐通道算子及尺寸比例条件；因此不能据此判断这些具体机制是否存在于未读部分。
F1：已读原文说明 MemoMalloc 根据张量大小和生命周期规划分配，并在运行时为算子安排内存偏移；这确认的是内存分配规划，而非将内部中间张量拆成较小张量并逐块执行变换，故该特征的机制仍无法确认。
F2：已读原文描述静态分配计划及其内存使用权衡，但未确认逐块累加、仅保留一个中间块，或逐通道变换与相邻算子尺寸比例条件；这些机制在当前已读材料中无法判断。 (cards: card_1e8811a34b796fc9fb2db06e)
  - wrk_1a03a7443893cfdcb41cbc2c：已读材料可用于有限比较：论文说明 Scepter 将抽象解释中的结构计算与数值计算分离，并通过张量编译、内存规划及按独立神经元组处理来减少存储或提前释放大型中间张量；还报告峰值 GPU 内存降低。已读内容未确认将某个内部中间张量拆成较小张量后逐块执行并累加，也未说明逐通道变换及相邻算子的尺寸比例条件。
F1：已读材料描述 g-BCSR 对稀疏系数张量的块表示，以及结构语义生成张量程序；但没有确认把内部中间张量拆成较小张量并逐块执行变换，因此该特征的机制无法判断。
F2：已读材料提到按独立神经元组处理并在组间释放大型中间张量，也提到张量编译与内存规划；但未说明逐块累加输出、仅保留一个中间块，或逐通道变换及相邻非逐通道算子的尺寸比例条件，故不足以判断该特征。 (cards: card_3c00d02f04c26773b2a164cd)

**原文核验证据：**
  - rev_ev_b071fecbe14c95070b54ab40 · wrk_ec8dfbafacafb87ba6a96d0f · parsed_f17adb2d6c3f20f080fafb78 [0, 8000): 
LATTICE: Constraint-Directed Scheduling, Memory Planning, and
Pipeline Refinement for NPUs



Runhao Liu16,
Minnan Pei26,
Fei Ding3,
Guangzhen Yao4,
You Li5,
Peng Xiao1,
Gang Li2, and
Peng Zhang1

Affiliation: 1Zhejiang University  2Institute of Automation, Chinese Academy of Sciences

3Alibaba Group  4Northeast Normal University  5Guangdong Polytechnic Normal University

runhaoliu@zju.edu.cn, peiminnan19@mails.ucas.ac.cn



Abstract

    
General-purpose NPUs execute fine-grained command DAGs across heterogeneous
compute and memory-transfer engines backed by finite, explicitly managed
on-chip memories. This execution model creates a directed dependency between
scheduling and memory planning: different legal topological orders induce
different lifetime overlap, placement opportunities, and spill behavior,
while a materialized layout introduces physical-address reuse constraints
absent from the input precedence DAG. Command order therefore shapes the
feasible memory plan, and the realized plan in turn defines the legal space
for subsequent timing refinement.

    
We present Lattice, a deterministic constraint-directed compiler pipeline.
Memory-Pressure-Aware Topological Scheduling reshapes lifetime geometry before
address binding; Deterministic Linear Repackaging materializes tiered
placement, spill/reload events, and plan-induced reuse constraints; and
Critical Path Enhancement recovers pipeline parallelism while preserving the
selected memory plan. Every accepted schedule passes independent memory and
timing verification. Across six artifact-provided command traces labeled as
derived from a Da Vinci NPU flow, Lattice achieves the best or tied-best
result in all 24 evaluated workload–metric
comparisons. Relative to the best evaluated baseline for each workload and
metric, it reduces peak memory, extra DDR traffic, spill count, and modeled
makespan by 18.3% lower,
20.4% lower, 14.1% lower, and
16.3% lower, respectively. Plan-preserving CPE
further reduces makespan by 12.1% over Freeze while
leaving placement and memory traffic unchanged, establishing the static
memory plan as a verifiable scheduling contract between memory planning and
pipeline optimization.

  

66footnotetext: Runhao Liu and Minnan Pei contributed equally to this work.

I Introduction



General-purpose NPUs increasingly execute a mixture of convolution,
matrix multiplication, attention, and generative workloads
 [46, 3, 9, 8].
To support this range within one core, modern NPUs combine heterogeneous
Cube, Vector, and Scalar engines, multiple memory-transfer engines (MTEs),
and a hierarchy of explicitly managed on-chip buffers
 [44, 54, 52].
After lowering, operators are represented as fine-grained command DAGs
distributed across these compute and transfer pipelines. Decoupled engines
expose compute–transfer overlap, but finite scratchpad capacity forces
physical-address reuse and occasional off-chip movement
 [13, 11, 24, 25].
Efficient execution therefore requires the compiler to coordinate command
order, data movement, and physical memory planning rather than optimizing
each in isolation.




Figure 1 summarizes the two inter-stage effects that
motivate Lattice.



 Refer to caption 
Fig. 1: Motivation and Lattice overview.
Legal order changes lifetime overlap and memory behavior, while
physical-address reuse introduces constraints absent from the input DAG.
Mpas shapes lifetime geometry, Dlr materializes the memory plan, and
Cpe refines timing while preserving that plan.


The coupling follows a directed constraint chain.
Command order first determines when each object is allocated, accessed, and
released, thereby shaping the lifetime geometry exposed to memory planning.
The planner then binds these lifetimes to physical intervals and inserts
spill/reload events. Once materialized, these decisions restrict subsequent
timing: two residencies that reuse the same physical interval cannot own it
concurrently, and an access cannot execute before the event that establishes
its residency. Thus, order shapes the feasible memory plan, and the realized
memory plan in turn defines the legal space for pipeline refinement.




Observation 1: topological legality does not imply memory
equivalence.
Different legal orders of the same command DAG preserve every original
precedence edge but change allocation-to-release overlap. They consequently
produce different logical peaks, placement opportunities, spill decisions,
and off-chip traffic. Under an otherwise identical downstream backend, four
deterministic legal orders exhibit a 21.2%–81.2% per-workload
range in logical L1+UB peak and a 49.5%–67.7% range in extra DDR
traffic. A legal order is therefore not merely an interchangeable
serialization of a fixed memory behavior; it selects the lifetime geometry
from which the physical plan is constructed. Prior memory-aware scheduling
methods exploit this pre-placement ordering freedom, but a complementary
question arises after planning: once one order has been materialized into
physical addresses and spill/reload epochs, subsequent timing passes can no
longer reason from the original DAG alone.




Observation 2: memory feasibility does not imply scheduling
freedom.
When two physical residencies reuse an overlapping address interval, the
earlier residency’s final accesses and closing spill or release must precede
acquisition of the later residency. These plan-induced constraints may span
Cube, Vector, and MTE pipelines even when the corresponding commands are
independent in the input DAG. Removing only these reuse constraints produces
36,399 ownership violations: the resulting schedules
appear faster but are not executable. Conversely, freezing the complete
planner order is safe but retains resource serialization unrelated to memory
ownership. The legal timing space therefore lies between these two extremes:
it must preserve the materialized memory plan while releasing the remaining
pipeline-order freedom.




Lattice exposes this missing inter-stage interface by treating the static
memory plan as a first-class scheduling contract. Following the direction in
which the constraints arise, Mpas first selects a legal order and reshapes
lifetime overlap before address binding; Dlr then materializes the resulting
lifetime geometry into tiered placement, spill/reload events, and plan-induced
reuse constraints; and Cpe refines only the remaining resource order while
preserving the selected memory plan. This constraint-directed decomposition
allows scheduling, memory planning, and timing refinement to optimize their
respective decision spaces without requiring one monolithic search or
sacrificing execution validity.




This paper makes three contributions:


• 

Plan-dependent execution semantics.
We identify and quantify both directions of the inter-stage dependency:
legal command orders induce different lifetime and memory behavior, while
physical-address reuse introduces execution constraints absent from the
input precedence DAG.




• 

Constraint-directed NPU compilation.
We present Lattice, a deterministic MPAS–DLR–CPE pipeline in which DLR
exports an explicit memory-plan contract and CPE recovers compute–transfer
overlap without invalidating the selected placement or spill/reload
behavior.




• 

End-to-end gains with independent validity evidence.
Among four evaluated baselines, Lattice achieves the best or tied-best
result in all 24 workload–metric comparisons.
Relative to the best evaluated external method for each workload and
metric, it reduces peak memory, extra DDR traffic, spill count, and modeled
makespan by 18.3% lower, 20.4% lower,
14.1% lower, and 16.3% lower, respectively.
Controlled Ignore/Freeze/CPE diagnostics and an independent verifier
establish that these gains come from executable, plan-preserving schedules.










II Background and Motivation



Fig. 2: Inter-stage effects.
(a) Different legal orders of the same command DAG induce different
logical L1+UB peaks under a commo
  - rev_ev_9b09db416c67fe0128dbb50c · wrk_ec8dfbafacafb87ba6a96d0f · parsed_f17adb2d6c3f20f080fafb78 [8000, 16000): n backend.
(b) Removing plan-induced reuse constraints yields infeasible timing;
Freeze and CPE preserve the realized memory plan.


II-A Intra-Core Execution Model



Figure 3 summarizes the Da Vinci-derived
target core. General-purpose NPUs integrate heterogeneous compute and
data-movement pipelines within each core: Cube executes matrix-intensive
commands, Vector handles element-wise and reduction operations, Scalar
performs lightweight control, and memory-transfer engines (MTEs) move data
through an explicitly managed memory hierarchy
 [44, 54]. DDR provides off-chip backing
storage; L1 and UB serve as relatively large on-chip staging buffers; and
L0A/L0B/L0C are smaller operand and result scratchpads close to the compute
engines. In our model, MTE2 performs loads and reloads, whereas MTE3 performs
stores and spill-outs.




Unlike a transparent cache hierarchy, these buffers are managed explicitly by
the compiler. Each pipeline is single issue, but commands assigned to different
pipelines may execute concurrently. Performance therefore depends not only on
the amount of computation, but also on when operands become resident, how long
they occupy on-chip storage, and whether data movement can overlap with
computation. Finite capacity further requires different logical objects to
reuse physical address ranges, coupling pipeline timing with memory placement.




The compiler input is a lowered command DAG
 G=(V,E_{\mathrm{prec}}) . Each vertex records its operation, assigned
pipeline, modeled latency, accessed-buffer set, and any ALLOC/FREE action;
buffer metadata provides size and home tier.
 E_{\mathrm{prec}}  contains the mandatory data and execution precedence
known before memory planning. A logical buffer remains live from allocation
through its final access and release, while spilling and reloading may later
split this logical lifetime into multiple physical residencies.




Physical addresses and residency epochs become explicit downstream of the
input DAG, after the compiler selects a legal command order and
constructs a finite-capacity tiered memory plan. We hold the lowered DAG fixed
and study this low-level boundary, where command ordering first shapes memory
behavior and the resulting physical plan subsequently restricts timing
optimization.






II-B Observation 1: Topological Legality Does Not Imply Memory
Equivalence



A legal topological order preserves every edge in
 E_{\mathrm{prec}} , yet changes when buffers are allocated, accessed, and
released. It therefore changes lifetime overlap, peak logical pressure, the
address holes exposed to placement, and the victim sequence selected during
spilling. The same input DAG can consequently induce different physical
memory plans before any hardware parameter or data dependency changes.




Figure 2(a) compares Stable, Memory-first,
Criticality-first, and MPAS under the same downstream DLR/CPE backend.
Changing the legal order produces a
21.2%–81.2% per-workload range in logical L1+UB peak and a
49.5%–67.7% range in extra DDR traffic. Thus, a legal order is
a first-class memory-planning decision that determines the lifetime geometry
presented to the downstream planner.




Prior memory-aware schedulers exploit this upstream ordering freedom
 [1, 20, 24, 50, 51]. LATTICE builds on this insight but focuses on
the complementary downstream question: after one order has been materialized
as a concrete physical memory plan, which timing transformations remain legal?






 Refer to caption 
Fig. 3: Target architecture and Lattice workflow: Mpas shapes
lifetimes, Dlr plans memory, and Cpe overlaps compute and DMA.



TABLE I: Notation used in formulation and algorithms.





Symbol
	


Meaning
	






 G=(V,E_{\mathrm{prec}}) 
	


Command DAG with precedence edges
	




 v,q(v),c_{v} 
	


Command, assigned pipeline, and execution latency
	




 b,s_{b},\tau(b) 
	


Buffer, size, and home tier
	




 \sigma,I_{b}(\sigma) 
	


Legal order and induced lifetime interval
	




 M_{\max} 
	


Logical L1/UB live peak before placement
	




 r,x(r) 
	


Physical residency and assigned
 (\mathrm{tier},\mathrm{offset},\mathrm{size}) 
	




 \Lambda 
	


Lifecycle and spill/reload event plan
	




 M_{\mathrm{res}} 
	


Physical resident peak after placement
	




 P_{\mathrm{mem}} 
	


Fixed memory-plan contract
	




 E_{\mathrm{fixed}} 
	


Immutable precedence, spill, and reuse constraints
	




 T_{\mathrm{exec}} 
	


Memory-valid modeled makespan
	










II-C Observation 2: Memory Feasibility Does Not Imply Scheduling
Freedom



A physical memory plan couples tier assignments and offsets with ownership
epochs.
If two residencies reuse an overlapping address interval, every access and
closing spill or release of the earlier residency must complete before the
later residency acquires that interval. Such a handoff can connect Cube,
Vector, and MTE commands that are independent in the input DAG. Physical
address reuse therefore introduces plan-induced ordering constraints that
cannot be inferred from  E_{\mathrm{prec}}  alone.




The selected plans contain 550,492 strict access-level
reuse constraints. Figure 2(b) removes only these
constraints in Ignore, while retaining input precedence, lifecycle,
transfer, and pipeline-resource constraints. The resulting timings appear
shorter, but produce 36,399 ownership conflicts and
are rejected by the independent verifier. This diagnostic confirms that
topological legality alone does not preserve an already materialized memory
plan.




Freeze provides a verified reference by preserving the complete
Stage-2 resource order, including serialization beyond residency and address
ownership requirements. CPE preserves the plan-induced constraints while
reducing geometric-mean makespan by 12.1% relative
to Freeze.
Post-placement timing freedom is therefore neither the unconstrained space of
the input DAG nor the fully frozen planner order; it is the space left legal
by the realized memory plan.






II-D Our Approach



The two observations expose a directed compiler interface:
command order shapes lifetime geometry, memory planning materializes
that geometry into physical execution constraints, and timing refinement must
inherit those constraints. Lattice realizes this interface through three
deterministic stages. Mpas selects a memory-aware legal order before address
binding; Dlr converts the resulting lifetime geometry into tiered placement,
lifecycle and spill/reload events, and plan-induced reuse constraints; and
Cpe refines only the resource-order freedom left by the fixed memory plan,
accepting candidates that improve timing and pass independent verification.




This constraint-directed organization avoids a monolithic search over
scheduling, placement, and timing while preserving end-to-end validity.
The materialized memory plan becomes a first-class compiler interface,
allowing each stage to optimize its own decision space under a shared legality
boundary. Figure 3 shows where Mpas, Dlr,
and Cpe act across the command, memory, and compute–transfer layers.








III Problem Formulation



Table 3 summarizes the notation used throughout the
formulation and algorithms.




III-A Order-Dependent Lifetime Semantics



We model the lowered execution as a command DAG
 G=(V,E_{\mathrm{prec}}) .
Each command  v  is associated with a pipeline  q(v) , execution latency
 c_{v} , and accessed buffers. Before physical placement, the compiler can
select any legal topological order:




	
 \mathcal{T}(G)=\{\sigma\mid\sigma(u)<\sigma(v),\forall(u,v)\in E_{\mathrm{prec}}\}. 	
	
(1)	





For a buffer  b  with size  s_{b}  and home tier  \tau(b) , let  a_{b}  and
 f_{b}  denote its allocation and release commands. A legal order determines
its lifetime interval:




	
 I_{b}(\sigma)=[\sigma(a_{b}),\sigma(f_{b})]\cap\mathbb{Z}. 	
	
(2)	





Therefore, command ordering determines the lifetime geometry exposed to
memory planning. The logical footprint of tier  m  at posit
  - rev_ev_34099b4e5fd8e6d115124347 · wrk_ec8dfbafacafb87ba6a96d0f · parsed_f17adb2d6c3f20f080fafb78 [16000, 24000): ion  k  is




	
 R_{m}(k;\sigma)=\sum_{b:\tau(b)=m}s_{b}\mathbf{1}[k\in I_{b}(\sigma)], 	
	
(3)	


and the pre-placement upper-tier peak is




	
 M_{\max}(\sigma)=\max_{k}\sum_{m\in\{\mathrm{L1},\mathrm{UB}\}}R_{m}(k;\sigma). 	
	
(4)	







III-B Memory Plan Contract



A memory planner converts the selected lifetime structure into a physical
plan. Due to spilling and reloading, one logical buffer may generate
multiple physical residencies. Each residency  r  is assigned:




	
 x(r)=(m_{r},o_{r},s_{r}). 	
	
(5)	





A valid placement requires that simultaneously active residencies in the
same tier occupy disjoint address ranges:




	
	
 \displaystyle\mathrm{TimeOverlap}(r_{i},r_{j})\land m_{r_{i}}=m_{r_{j}} 	
	


	
	
 \displaystyle\Rightarrow[o_{i},o_{i}+s_{i})\cap[o_{j},o_{j}+s_{j})=\varnothing. 	
	
(6)	





Let  J_{r}  be the acquire-to-release interval of residency  r  in the
replayed plan. The resulting physical resident peak is:




	
 M_{\mathrm{res}}=\max_{k}\sum_{r:m_{r}\in\mathcal{M}_{\mathrm{on}}}s_{r}\mathbf{1}[k\in J_{r}]. 	
	
(7)	





After placement, the selected layout  x^{\star} , event stream
 \Lambda^{\star} , and physical-address reuse relations
 E_{\mathrm{reuse}}  are fixed. We define the memory-plan contract as:




	
 P_{\mathrm{mem}}=(x^{\star},\Lambda^{\star},E_{\mathrm{reuse}}). 	
	
(8)	





This contract specifies the memory behavior that subsequent timing
refinement must preserve.






III-C Plan-Constrained Timing



Spill, reload, and lifecycle events are promoted to timing vertices:




	
 V^{\prime}=V\cup V_{\Lambda}. 	
	
(9)	





The immutable constraints induced by the original DAG and memory plan are:




	
 E_{\mathrm{fixed}}=E_{\mathrm{prec}}\cup E_{\mathrm{spill}}\cup E_{\mathrm{reuse}}. 	
	
(10)	





A timing refinement is expressed through resource-order constraints:




	
 G_{\mathrm{aug}}(\rho)=(V^{\prime},E_{\mathrm{fixed}}\cup E_{\mathrm{pipe}}(\rho)). 	
	
(11)	





Let  \theta_{v}  and  \phi_{v}=\theta_{v}+c_{v}  denote the start and finish time
of command  v . A schedule is valid when it satisfies the fixed graph,
memory feasibility, and pipeline resource constraints. The corresponding
memory-valid modeled execution time is:




	
 T_{\mathrm{exec}}=\max_{v\in V^{\prime}}\phi_{v}. 	
	
(12)	





Based on this formulation, LATTICE implements three deterministic stages:
MPAS selects an order that shapes lifetime geometry, DLR materializes the
memory-plan contract, and CPE optimizes timing over the feasible region
defined by that contract.



 Refer to caption 
Fig. 4: Constraint-directed Lattice flow.
Mpas selects a legal order and reshapes lifetime geometry before address
binding. Dlr materializes tiered placement, spill/reload events, and
plan-induced reuse constraints. Cpe refines resource order while
preserving the resulting memory plan.






IV LATTICE Design



IV-A Overview



Figure 4 shows the three-stage Lattice pipeline.
Stage 1, Memory-Pressure-Aware Topological Scheduling (Mpas),
selects a legal command order  \sigma^{(1)}  and reshapes the lifetime
geometry exposed to memory planning. Stage 2, Deterministic Linear
Repackaging (Dlr), binds this geometry to tiered addresses and explicit
spill/reload events, producing the fixed memory-plan contract




	
 P_{\mathrm{mem}}=(x^{\star},\Lambda^{\star},E_{\mathrm{reuse}}). 	
	
(13)	


Here,  x^{\star}  is the physical layout,  \Lambda^{\star}  is the lifecycle and
spill/reload event plan, and  E_{\mathrm{reuse}}  captures the ordering
required by physical-address reuse. Stage 3, Critical Path
Enhancement (Cpe), refines the resource-order edges
 E_{\mathrm{pipe}}(\rho)  subject to the fixed memory plan.




The stage boundaries therefore encode explicit compiler semantics:
Mpas passes lifetime geometry to Dlr; Dlr materializes the memory
semantics that later scheduling must preserve; and Cpe extracts the timing
freedom permitted by that plan. Every accepted output passes the independent
memory and timing verifier described in Section IV-E.






IV-B Memory-Pressure-Aware Topological Scheduling



Mpas exploits the fact that different legal orders induce different
allocation-to-release overlap. It performs a deterministic Kahn traversal
and selects the next command only from the current ready set.




For a lifecycle command  v , let  b(v)  denote its associated buffer. We
define




	
 \displaystyle L(v) 	
 \displaystyle=\begin{cases}0,&v\text{ is FREE},\\
1,&v\text{ is an ordinary command},\\
2,&v\text{ is ALLOC},\end{cases} 	
	
(14)	


	
 \displaystyle\Delta(v) 	
 \displaystyle=\begin{cases}-s_{b(v)},&v\text{ is FREE},\\
+s_{b(v)},&v\text{ is ALLOC},\\
0,&\text{otherwise}.\end{cases} 	
	
(15)	


The lifecycle class advances releases and delays allocations, while
 \Delta(v)  favors larger releases and smaller allocations within the same
class. To avoid unnecessarily delaying long dependency chains, Mpas also
uses the downstream bottom level




	
 C(v)=c_{v}+\max_{w\in\mathrm{succ}(v)}C(w), 	
	
(16)	


where the maximum is zero for a sink. The next ready command minimizes




	
 K_{\mathrm{MPAS}}(v)=\left(L(v),\Delta(v),-C(v),\mathrm{inputpos}(v),\mathrm{id}(v)\right) 	
	
(17)	


lexicographically. The final two fields provide stable tie breaking.




Because commands are selected only after all predecessors have been issued,
the resulting  \sigma^{(1)}  is legal by construction. Mpas determines only
command order and the induced lifetime intervals; physical placement and
spill decisions remain deferred to Dlr.




Algorithm 1  Memory-Pressure-Aware Topological Scheduling


              0:
              
              
             Command DAG  G=(V,E_{\mathrm{prec}}) 




              0:
              
              
             Legal deterministic order  \sigma^{(1)} 




              1:
              
              
             Compute  C(v)  for all  v  in reverse topological order




              2:
              
              
             Initialize indegrees and ready heap
 Q\leftarrow\{v\mid\mathrm{indeg}(v)=0\} 
using Eq. (17)




              3:
              
              
              \sigma^{(1)}\leftarrow[~] 




              4:
              
              
             while  Q\neq\emptyset  do






              5:
              
              
               v\leftarrow\mathrm{popmin}(Q) ; append  v  to  \sigma^{(1)} 




              6:
              
              
              for all  w\in\mathrm{succ}(v)  do






              7:
              
              
                \mathrm{indeg}(w)\leftarrow\mathrm{indeg}(w)-1 




              8:
              
              
               if  \mathrm{indeg}(w)=0  then






              9:
              
              
                Insert  w  into  Q 




              10:
              
              
               end if



              11:
              
              
              end for



              12:
              
              
             end while



              13:
              
              
             Reject unless  \sigma^{(1)}  contains every vertex exactly once




              14:
              
              
             return   \sigma^{(1)} 









IV-C Deterministic Linear Repackaging



Given  \sigma^{(1)} , Dlr scans the command stream and maintains an
offset-ordered free list and resident map for every memory tier. For a
requested residency of size  s_{b}  in its home tier  \tau(b) , the feasible
holes are




	
 \mathcal{C}_{b}=\left\{[o,o+\ell)\in\mathcal{F}_{\tau(b)}\mid\ell\geq s_{b}\right\}. 	
	
(18)	


When  \mathcal{C}_{b}  is nonempty, deterministic best fit selects




	
 [o^{\star},o^{\star}+\ell^{\star})=\arg\min_{[o,o+\ell)\in\mathcal{C}_{b}}\left(\ell-s_{b},\;o\right), 	
	
(19)	


where the comparison is lexicographic. Operands of the current command are
pinned while its memory state is prepared, preventing their eviction.




When no feasible interval exists, Dlr selects a victim from
  - rev_ev_3d09946b1c268946b5fcfae1 · wrk_ec8dfbafacafb87ba6a96d0f · parsed_f17adb2d6c3f20f080fafb78 [24000, 32000):  the unpinned
residencies in the requested tier. Let  \nu_{b}(k)  be the next access to
buffer  b  after scan position  k , let  \ell_{b}  be its final access
position, and define the implemented writeback cost




	
 W_{b}=(\alpha+\beta s_{b})+s_{b}. 	
	
(20)	


For L1 and UB, victims are ranked by




	
 K_{\mathrm{victim}}(b,k)=\left(\mathbf{1}_{\mathrm{noWB}}(b),\frac{\nu_{b}(k)-k}{\max(1,W_{b})},-\ell_{b},-\mathrm{id}_{b}\right), 	
	
(21)	


and the lexicographically largest key is selected.
 \mathbf{1}_{\mathrm{noWB}}(b)  marks a dead or safely rematerializable
residency, and  \nu_{b}(k)=+\infty  when no future access exists. The policy
therefore avoids unnecessary writeback first and otherwise balances reuse
distance with spill cost. LRU is retained as the controlled alternative in
the Stage-2 ablation. For L0A/L0B/L0C, Dlr applies eager flushing to
unpinned near-compute residencies, preferring no-future-use and then
farthest-next-use victims.




A victim is dropped when a future materialization can reconstruct it;
otherwise, Dlr emits an explicit SPILL_OUT. A later access emits
SPILL_IN only when a valid backing copy exists. Each allocation,
materialization, spill, reload, drop, and release is anchored to a command
phase, producing the event plan  \Lambda^{\star}  and the associated
residency epochs.




Memory-plan contract.



The Stage-2 output is more than an offset assignment. Acquisition, access,
spill, reload, and release relations form  E_{\mathrm{spill}} , which bounds
each access by a valid residency and backing epoch. If two same-tier
residencies reuse overlapping physical intervals, Dlr orients their
ownership handoff according to the realized plan and expands it into
explicit access-level ownership barriers  E_{\mathrm{reuse}} . It then constructs




	
 G_{\mathrm{fixed}}=\left(V^{\prime},E_{\mathrm{prec}}\cup E_{\mathrm{spill}}\cup E_{\mathrm{reuse}}\right). 	
	
(22)	


Thus, Dlr converts the lifetime geometry selected by Mpas into the physical
layout, event plan, and fixed dependencies consumed by Cpe.




Algorithm 2  Deterministic Linear Repackaging


                0:
                
                
                G , legal order  \sigma^{(1)} , tier capacities  \mathbf{C} 




                0:
                
                
               Fixed memory-plan contract  P_{\mathrm{mem}} 




                1:
                
                
               Initialize one free list and resident map per tier




                2:
                
                
               for command  v  in  \sigma^{(1)}  do






                3:
                
                
                Apply the ALLOC/FREE action associated with  v 




                4:
                
                
                Pin all operands required by  v 




                5:
                
                
                for all required object  b  that is not resident do






                6:
                
                
                 while no best-fit interval exists for  b  do






                7:
                
                
                  Select a deterministic same-tier unpinned victim




                8:
                
                
                  Emit DROP or SPILL_OUT and release its interval




                9:
                
                
                 end while



                10:
                
                
                 Assign the best-fit interval




                11:
                
                
                 Emit ALLOCATE, MATERIALIZE, or SPILL_IN as required




                12:
                
                
                end for



                13:
                
                
                Record accesses and update backing-state validity




                14:
                
                
               end for



                15:
                
                
               Derive address-reuse ownership order




                16:
                
                
               Construct  E_{\mathrm{spill}} ,  E_{\mathrm{reuse}} ,
and  G_{\mathrm{fixed}} 




                17:
                
                
               return   (x^{\star},\Lambda^{\star},E_{\mathrm{reuse}}) 











IV-D Plan-Preserving Critical Path Enhancement



Cpe starts from the complete safe Stage-2 resource order  \rho_{0} , denoted
Freeze. Freeze preserves the memory plan but may retain
single-pipeline serialization that is not required by
 E_{\mathrm{fixed}} .




Let  \underline{\theta}_{v}  be the earliest start time of command  v  under
 G_{\mathrm{fixed}} , and let  \theta_{v}^{0}  be its start time under Freeze.
The resource-order slack is




	
 \mathrm{slack}(v)=\theta_{v}^{0}-\underline{\theta}_{v}. 	
	
(23)	


Positive slack identifies delay introduced by pipeline order rather than by
the fixed memory constraints.




Cpe first constructs one deterministic list-scheduling seed over
 G_{\mathrm{fixed}} , using predicted finish time, downstream criticality,
slack, resource idle gap, and stable input order. The seed exclusively refines
 E_{\mathrm{pipe}}(\rho)  and is retained when it preserves
 P_{\mathrm{mem}} , passes verification, and improves Freeze.




Starting from the better valid order, Cpe extracts one critical chain and
enumerates adjacent same-pipeline swaps within a bounded neighborhood of that
chain. A candidate  \rho^{\prime}  is accepted only if:





1. 

 G_{\mathrm{aug}}(\rho^{\prime})  is acyclic and preserves
 E_{\mathrm{fixed}} ;




2. 

every real pipeline remains single issue;




3. 

 x^{\star} ,  \Lambda^{\star} , reuse orientation, physical resident
peak, spill count, and DDR traffic remain unchanged;




4. 

the independent verifier accepts the execution; and




5. 

 T_{\mathrm{exec}}(\rho^{\prime})<T_{\mathrm{exec}}(\rho) .








The search stops at the fixed pass bound or when no valid move improves
makespan. Freeze is returned as the non-regressing fallback. Therefore,
Cpe recovers beneficial overlap within its bounded neighborhood while
preserving every memory-induced dependency of the materialized plan.




Algorithm 3  Plan-Preserving Critical Path Enhancement


              0:
              
              
              G_{\mathrm{fixed}} ,  P_{\mathrm{mem}} ,
frozen resource order  \rho_{0} 




              0:
              
              
             Verified non-regressing order  \widehat{\rho} 




              1:
              
              
              \rho\leftarrow\rho_{0} ; evaluate verified makespan  T 




              2:
              
              
             Compute fixed-graph criticality and slack




              3:
              
              
             Construct deterministic slack-guided seed  \rho_{s} 




              4:
              
              
             if  \rho_{s}  preserves  P_{\mathrm{mem}} , passes verification,
and  T(\rho_{s})<T  then






              5:
              
              
               \rho\leftarrow\rho_{s} ;  T\leftarrow T(\rho_{s}) 




              6:
              
              
             end if



              7:
              
              
             for  p=1  to the bounded local-pass count do






              8:
              
              
              Extract a critical chain from  G_{\mathrm{aug}}(\rho) 




              9:
              
              
              Enumerate bounded adjacent swaps near the chain




              10:
              
              
              Discard candidates violating fixed edges or the memory plan




              11:
              
              
              Select the valid candidate with the smallest  T^{\prime} 




              12:
              
              
              if no candidate satisfies  T^{\prime}<T  then






              13:
              
              
               break




              14:
  
  - rev_ev_a1b8acbc75cc3f75d872cd0d · wrk_ec8dfbafacafb87ba6a96d0f · parsed_f17adb2d6c3f20f080fafb78 [32000, 40000):             
              
              end if



              15:
              
              
               \rho\leftarrow\rho^{\prime} ;  T\leftarrow T^{\prime} 




              16:
              
              
             end for



              17:
              
              
             return   \widehat{\rho}\leftarrow\rho 









IV-E Validity, Determinism, and Complexity



A plan-level replay checks command coverage, event anchors, tier capacity,
residency transitions, valid backing copies, operand availability, and
physical address non-overlap. A timing-level replay verifies all edges in
 E_{\mathrm{fixed}}\cup E_{\mathrm{pipe}}(\rho) , ownership handoffs,
single-issue execution, and graph acyclicity. Both replays recompute physical
resident peak, DDR traffic, and spill count; an accepted CPE result must match
the Stage-2 plan on all three metrics.




Determinism follows from fixed metadata and capacities, lexicographic keys,
stable traversal order, deterministic placement and victim selection,
bounded candidate enumeration, and strict-improvement acceptance.




Mpas runs in
 O((|V|+|E_{\mathrm{prec}}|)\log|V|)  with a ready heap.
Dlr performs one command/event scan plus per-tier free-list and victim
operations. Fixed-edge construction depends on the number of reuse-related
residency and access pairs. With at most  K  evaluated timing candidates,
Cpe costs




	
 O\!\left(K\left(|V^{\prime}|+|E_{\mathrm{aug}}|\right)\right), 	
	
(24)	


where  K  is bounded by the configured seed and local-search limits.
All costs are incurred offline; disabling Cpe retains the verified
MPAS+Dlr Freeze plan.








V Experimental Setup



We evaluate end-to-end compiler-policy baselines and controlled Lattice variants over the same low-level command traces and target execution model. The
end-to-end comparison preserves each method’s ordering and memory-policy
decisions, whereas the controlled studies share the Lattice backend to
isolate individual stages and constraints.




V-A Workloads and Baselines



Workloads.



We use six artifact-provided command DAGs from Da Vinci-derived NPU execution
flows: Case0 and Case1 traces for convolution,
FlashAttention, and matrix multiplication. The common loader reconstructs
82,470 commands, 165,562 input-precedence edges, and 25,920 explicit
allocations totaling 2,377,703 trace storage units. Each command records its
operation, execution pipeline, modeled latency, accessed buffers, and
ALLOC/FREE action; buffer metadata provides size and home tier.




Fig. 5: Workload characterization.
(a) Command composition and DAG scale, excluding ALLOC/FREE commands.
(b) Allocation-size distributions in trace storage units.
(c) ALLOC-to-last-access spans in the stable input order.
 V  and  E  denote command vertices and input-precedence edges.


Figure 5 shows substantial variation in
graph scale, command composition, allocation granularity, and access span.
The traces range from 1.7K commands and 2.7K edges to 36.1K commands and
85.7K edges. Convolution mixes DDR movement, on-chip movement, and
computation; FlashAttention is compute-intensive; and matrix multiplication
contains a larger fraction of on-chip movement. These differences expose
distinct lifetime-overlap, fragmentation, and pipeline-overlap conditions.




The artifact exposes the low-level command, buffer, tier, and timing fields
required for controlled compiler analysis. Because the source network,
tensor shapes, chip SKU, and compiler version are not encoded, we report the
artifact’s native storage units and modeled cycles, keeping every metric tied
to directly observable trace semantics.






End-to-end baselines.



We compare Lattice with command-level policy instantiations of
HMCOS [49], COSMA [27],
MAGIS [5], and EDA [33].
All methods process the same workloads and are evaluated with the same target
tiers, transfer model, timing semantics, and metric definitions, while
retaining their own ordering and memory-policy decisions.




HMCOS follows the scheduling structure exposed by its public implementation;
COSMA instantiates its joint scheduling, allocation, and replacement policy
through the deterministic common backend; MAGIS applies its graph-reordering
policy to the available command DAG; and EDA follows its published traversal
strategy. These command-level instantiations preserve the defining policy
decisions represented in the shared low-level IR, enabling controlled
end-to-end replay under identical timing and memory semantics. The comparison
therefore isolates policy behavior from toolchain-specific engineering.
Base is the stable-order reference policy with no Lattice stages and
provides the normalization reference.






Controlled variants.



Full LATTICE combines MPAS, cost-aware DLR, and plan-preserving CPE.
Stage attribution starts from Original+LRU+Freeze and progressively
enables MPAS, the DLR victim policy, and CPE. LATTICE w/o CPE
retains the complete safe Stage-2 resource order, while
LATTICE-LRU w/o CPE additionally replaces DLR’s victim policy with
LRU.




For order sensitivity, Stable, Memory-first, Criticality-first, and MPAS use
the same DLR/CPE backend. For constraint diagnostics, Ignore removes
 E_{\mathrm{reuse}}  from a fixed MPAS+DLR plan, Freeze retains its
complete Stage-2 resource order, and CPE changes only resource-order edges
while preserving  E_{\mathrm{fixed}} . The phase-direction counterfactual
reuses an MPAS+DLR event/address plan under the Stable command order without
replanning.








V-B Replay Model and Metrics



Our deterministic compiler-replay prototype comprises a common trace loader,
tiered-memory planning, augmented-graph timing, and the independent verifier
described in Section IV-E. ALLOCATE, FREE, DROP, and other
zero-latency lifecycle events consume no execution pipeline. SPILL_OUT and
SPILL_IN are explicit timed vertices assigned to MTE3 and MTE2,
respectively. Each real pipeline is single issue, while commands on distinct
pipelines may overlap. Earliest feasible timing over the augmented graph
determines modeled makespan and compute–MTE overlap.




TABLE II: Default memory and transfer model in trace units.



Item	
Value	




On-chip tiers	
L1, UB, L0A, L0B, L0C	


Capacities	
4096, 1024, 256, 256, 512	


Spill-out/reload pipeline	
MTE3/MTE2	


Added-transfer cost	
 150+2q_{e}  modeled cycles	


Per-pipeline issue	
Single issue	


Cross-pipeline execution	
Overlap permitted	


CPE local-search bound	
2 passes, at most 4 candidate moves	


CPE initial candidate	
One deterministic slack-guided seed	




 Refer to caption 
Fig. 6: End-to-end comparison under unified replay.
(a) Geometric means normalized to Base; lower is better.
(b) Lattice reduction relative to the best evaluated external method
for each workload and metric; higher is better.


All controlled Lattice variants use the configuration in
Table II, identical event semantics, and the same
planner, timing backend, and verifier. An accepted CPE output must preserve
the Stage-2 layout, event plan, physical resident peak, spill count, and DDR
traffic while satisfying all fixed and resource-order constraints.




The end-to-end comparison reports peak memory, planner-introduced two-way DDR
transfer units, spill count (SPILL_OUT events), and modeled makespan. Controlled diagnostics
additionally distinguish the pre-placement logical L1+UB peak from the
post-placement physical resident peak across all five on-chip tiers.




Normalized aggregate results use geometric means of per-workload ratios.
Improvements over external methods are arithmetic means of per-workload
percentage reductions relative to the best evaluated external method for the
corresponding workload and metric. CPE improvement uses the geometric mean
of per-workload CPE/Freeze makespan ratios. Each percentage identifies its
reference in the accompanying text or caption.




The evaluation focuses on static, single-core command streams to isolate
compiler dec
  - rev_ev_4e7637103cf422aa2feca2f0 · wrk_ec8dfbafacafb87ba6a96d0f · parsed_f17adb2d6c3f20f080fafb78 [40000, 48000): isions from device-specific runtime variation. The replay model
abstracts dynamic arrivals, continuous batching, sub-buffer access phases, and
multi-core compilation; whole-residency ownership supplies a strict,
architecture-neutral safety criterion at this compiler boundary.








VI Experimental Results



VI-A Overall Comparison



Figure 6(a) compares the complete compiler
policies under the unified replay protocol. Relative to Base, Lattice reduces peak memory, extra DDR traffic, spill count, and modeled makespan by
38.3% lower, 62.0% lower,
64.9% lower, and
57.5% lower, respectively. The coordinated gains across
all four metrics show that the three stages improve memory efficiency and
execution time simultaneously.




Figure 6(b) compares Lattice with the best
evaluated external method separately for each workload and metric. Lattice is best or tied-best in all 24
workload–metric comparisons. Averaged across the six workloads, it reduces
peak memory by 18.3% lower, extra DDR traffic by
20.4% lower, spill count by
14.1% lower, and makespan by
16.3% lower. Two matrix-multiplication peak-memory
cells match the strongest external result; all other cells are strict
improvements. The largest joint gain occurs on Conv-0, where Lattice reduces peak memory by 53.7%, extra DDR traffic by 42.7%, spill count by
8.5%, and makespan by 30.3% relative to the corresponding strongest
external results.






VI-B Stage and Order Analysis






 Refer to caption 


Fig. 7: Stage and order analysis.
Top: direct effect of each Lattice stage under the final configuration.
Bottom: sensitivity to four legal orders using the same DLR/CPE backend;
positive values denote reductions relative to Stable.


The top of Figure 7 isolates the contribution
of each stage along the directed compiler interface. MPAS directly targets
the pre-placement order and reduces the geometric-mean logical peak by
53.4% lower. With the MPAS order fixed, DLR’s
cost-aware victim policy reduces DDR traffic by
6.6% lower and spill-out count by
4.4% lower relative to LRU. With the complete DLR plan
fixed, CPE reduces geometric-mean makespan by
12.1%.




The per-workload results reflect the different structural bottlenecks shown
in Figure 5. MPAS produces its largest
logical-pressure reductions on Conv-0 and the matrix-multiplication traces,
where lifetime overlap is more pronounced. CPE contributes most strongly on
the two FlashAttention traces, whose heterogeneous pipelines expose more
timing slack. CPE leaves the layout, event stream, physical resident peak,
DDR traffic, and spill count unchanged on every workload, so its improvements
come exclusively from resource-order refinement.




The bottom of Figure 7 evaluates the four legal
orders under an otherwise identical backend. Across the four orders, the
per-workload variation reaches 21.2%–81.2% in logical peak,
1.0%–77.2% in physical resident peak,
49.5%–67.7% in DDR traffic,
44.1%–60.8% in spill count, and
45.6%–61.7% in makespan. All 24 order–workload
combinations remain topologically legal and produce verified plans.




Criticality-first leaves logical peak unchanged but can reduce traffic and
makespan by advancing long dependency chains. Memory-first and MPAS reduce
both lifetime pressure and downstream plan cost; MPAS further improves the
two matrix-multiplication logical peaks by incorporating criticality after
its lifecycle priorities. The changing rankings across metrics confirm that
a legal order selects a distinct lifetime geometry and hence a distinct
physical memory and timing operating point.






VI-C Memory-Plan Correctness and Timing Recovery


 Refer to caption 
Fig. 8: Materialized plans and timing refinement.
Top: verified DLR address–time residency maps
(blue: allocated residency; white: unoccupied space).
Bottom: per-pipeline activity under Freeze and CPE on a common
Freeze-normalized time axis (orange: compute; teal: MTE).



TABLE III: Constraint-propagation diagnostics.
Ignore removes reuse constraints; Post-plan reorder changes command order
without replanning. Makespan in (a) is normalized to Freeze.

(a) Reuse enforcement on fixed MPAS+DLR plans.






Policy
Valid
Reuse violations
MS/Freeze



Ignore
0/6
36,399
0.533 (infeasible)

Freeze
6/6
0
1.000

CPE
6/6
0
0.879





(b) Phase-direction counterfactuals.







Sequence
Valid
Static errors
Reuse violations



Post-plan reorder
0/6
265,988
–

Timing without reuse
0/6
0
36,399

MPAS \rightarrow DLR \rightarrow CPE
6/6
0
0







The top of Figure 8 visualizes representative
DLR plans. The horizontal axis follows normalized command order, while the
vertical ranges represent normalized UB and L1 address space. Conv-0
develops dense late-stage reuse in L1; FA-0 uses shorter, more interleaved
residencies across UB; and MM-0 retains several long-lived L1 allocations.
Repeated use of the same address range at disjoint command intervals exposes
the ownership epochs from which DLR constructs  E_{\mathrm{reuse}} .
Independent replay confirms that no address–time cell is simultaneously
owned by two residencies.




Table III(a) tests whether these induced
constraints are required for valid execution. Ignore removes only
 E_{\mathrm{reuse}}  while retaining input precedence, lifecycle, transfer,
residency, and resource constraints. The verifier detects
36,399 ownership violations despite the apparent
timing reduction and rejects the resulting schedules for all
6 workloads.
Freeze preserves the
complete safe Stage-2 order, whereas CPE preserves  E_{\mathrm{fixed}}  but
refines the remaining resource order. CPE remains valid and strictly
improves all 6 workloads.




Table III(b) verifies the direction of the
stage interfaces. Reusing the event and address plan generated for the MPAS
order after replacing that order with Stable causes the verifier to identify
265,988 event-anchor, residency, backing-state,
capacity, or address errors across
6/6 plans. Optimizing timing before
materializing reuse constraints reproduces the
36,399 unconstrained ownership handoffs. In contrast,
MPAS \rightarrow DLR \rightarrow CPE passes both replay layers on all six
workloads. Once a memory plan has been materialized, later ordering changes
must therefore preserve its contract or trigger replanning.




The bottom of Figure 8 illustrates how CPE
recovers valid overlap. On Conv-0, FA-0, and FA-1, it reduces makespan by
6.0%, 28.2%, and 27.7%, respectively, by changing cross-pipeline
alignment and local single-issue order. The before/after replay confirms
identical placement, lifecycle and spill/reload events, physical resident
peak, DDR traffic, and spill count. Thus, the shorter schedules capture the
timing freedom permitted by the fixed memory plan.






VI-D Compiler Overhead



Fig. 9: Compiler-time composition; totals appear above the bars.


Figure 9 decomposes compilation into MPAS, DLR,
fixed-graph construction, CPE, and verification. Total compile time ranges
from 2,353.7–434,607.5 ms. MPAS and DLR remain lightweight; CPE
accounts for the largest share because it performs full timing evaluation and
verification for alternative resource orders.




This cost is incurred offline and can be amortized across repeated executions
of the generated plan. CPE is also optional: disabling it returns the
verified MPAS+DLR+Freeze plan, while full Lattice applies one deterministic
seed and a bounded four-candidate local search. This fixed optimization
envelope provides a direct search-quality–compile-time knob while preserving the
Stage-2 memory plan and its validity.








VII Related Work



Memory-aware scheduling and planning.
Prior work reduces tensor residency through memory-aware graph ordering and
scheduling [1, 20, 26, 50], including hierarchical scheduling, capacity-aware block
grouping, energy-aware compilation, and pass orchestration
 [49, 24, 33, 51].
A complementary body of work addresses placement, spilling, offloading, and
rematerialization [16, 38, 48, 19, 37], while Moccasin
  - rev_ev_33bb2c459627a4459a581e0d · wrk_ec8dfbafacafb87ba6a96d0f · parsed_f17adb2d6c3f20f080fafb78 [48000, 56000): ,
TelaMalloc, COSMA, and recent static planners coordinate allocation with
replacement or scheduling decisions [2, 30, 27, 22, 41]. These studies establish the upstream coupling between
order and memory behavior. Lattice targets the downstream boundary:
after a concrete layout and spill plan have been materialized, their
reuse-induced constraints become legality conditions for subsequent pipeline
refinement.




ML/NPU compilation and execution.
General ML compiler systems optimize graph lowering, tensor programs,
operator scheduling, and memory access
 [6, 39, 53, 29, 55, 40, 5]. Timeloop and VTA provide
architecture and mapping abstractions [34, 32], while Tensor Comprehensions, TASO, PET, Optimus, and
learning-based optimization expand the transformation space
 [45, 18, 47, 4, 7]. Accelerator-specific systems study PIM compilation, fused
dataflows, and NPU layout mapping
 [42, 43, 25].
Inter-operator GPU and multi-NPU schedulers exploit coarser-grained
concurrency [12, 31], and NPU simulators,
compiler-space studies, platform benchmarks, and heterogeneous NPU–PIM
inference systems support broader architecture exploration
 [14, 15, 17, 21, 13]. Lattice operates after operator lowering
on a static intra-core command DAG and is complementary to these higher-level
mapping, batching, and runtime decisions.




Dependence-aware refinement.
Compiler scheduling has long represented anti- and output dependencies
created by storage reuse, while integrated schedulers enforce memory,
register, and resource constraints
 [10, 28, 23].
Lattice applies this principle to explicitly managed NPU memories: it derives
reuse dependencies from a tiered spill plan, propagates them across
MPAS/DLR/CPE, and distinguishes infeasible overlap from plan-preserving timing
refinement through the Ignore, Freeze, and CPE comparisons.






VIII Conclusion



Lattice treats a static NPU memory plan as a first-class scheduling
contract. Mpas shapes order-dependent lifetimes before address binding,
Dlr materializes placement, spill/reload behavior, and plan-induced reuse
constraints, and Cpe recovers pipeline parallelism while preserving the
selected plan. Relative to the best evaluated external method for each
workload and metric, Lattice reduces peak memory, extra DDR traffic, spill
count, and modeled makespan by 18.3% lower,
20.4% lower, 14.1% lower, and
16.3% lower, respectively; plan-preserving Cpe further reduces makespan by 12.1% over Freeze while
preserving every memory metric. The correctness diagnostics confirm that
the propagated memory constraints are necessary for executable timing.
More broadly, Lattice suggests that compilers for architectures with
explicitly managed memories and decoupled compute–transfer pipelines should
export memory-planning decisions as execution semantics, allowing subsequent
optimizations to proceed while retaining plan validity by construction.






References



      
[1]

B. H. Ahn, J. Lee, J. M. Lin, H.-P. Cheng, J. Hou, and H. Esmaeilzadeh,
“Ordering chaos: Memory-aware scheduling of irregularly wired neural
networks for edge devices,” Proceedings of Machine Learning and
Systems, vol. 2, pp. 44–57, 2020.



      
[2]

B. Bartan, H. Li, H. Teague, C. Lott, and B. Dilkina, “Moccasin: efficient
tensor rematerialization for neural networks,” in International
Conference on Machine Learning. PMLR,
2023, pp. 1826–1837.



      
[3]

T. Brown, B. Mann, N. Ryder, M. Subbiah, J. D. Kaplan, P. Dhariwal,
A. Neelakantan, P. Shyam, G. Sastry, A. Askell, S. Agarwal, A. Herbert-Voss,
G. Krueger, T. Henighan, R. Child, A. Ramesh, D. Ziegler, J. Wu, C. Winter,
C. Hesse, M. Chen, E. Sigler, M. Litwin, S. Gray, B. Chess, J. Clark,
C. Berner, S. McCandlish, A. Radford, I. Sutskever, and D. Amodei, “Language
models are few-shot learners,” in Advances in Neural Information
Processing Systems, H. Larochelle, M. Ranzato, R. Hadsell, M. Balcan, and
H. Lin, Eds., vol. 33. Curran
Associates, Inc., 2020, pp. 1877–1901. [Online]. Available:
https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf



      
[4]

X. Cai, Y. Wang, and L. Zhang, “Optimus: An operator fusion framework for deep
neural networks,” ACM Transactions on Embedded Computing Systems,
vol. 22, no. 1, pp. 1–26, 2022.



      
[5]

R. Chen, Z. Ding, S. Zheng, C. Zhang, J. Leng, X. Liu, and Y. Liang, “Magis:
Memory optimization via coordinated graph transformation and scheduling for
dnn,” in Proceedings of the 29th ACM International Conference on
Architectural Support for Programming Languages and Operating Systems, Volume
3, 2024, pp. 607–621.



      
[6]

T. Chen, T. Moreau, Z. Jiang, L. Zheng, E. Yan, H. Shen, M. Cowan, L. Wang,
Y. Hu, L. Ceze, C. Guestrin, and A. Krishnamurthy, “TVM: An automated
End-to-End optimizing compiler for deep learning,” in 13th USENIX
Symposium on Operating Systems Design and Implementation (OSDI 18). Carlsbad, CA: USENIX Association, Oct. 2018,
pp. 578–594.



      
[7]

T. Chen, L. Zheng, E. Yan, Z. Jiang, T. Moreau, L. Ceze, C. Guestrin, and
A. Krishnamurthy, “Learning to optimize tensor programs,” Advances in
Neural Information Processing Systems, vol. 31, 2018.



      
[8]

T. Dao, “Flashattention-2: Faster attention with better parallelism and work
partitioning,” arXiv preprint arXiv:2307.08691, 2023.



      
[9]

T. Dao, D. Fu, S. Ermon, A. Rudra, and C. Ré, “Flashattention: Fast and
memory-efficient exact attention with io-awareness,” in Advances in
Neural Information Processing Systems, S. Koyejo, S. Mohamed, A. Agarwal,
D. Belgrave, K. Cho, and A. Oh, Eds., vol. 35. Curran Associates, Inc., 2022, pp. 16 344–16 359. [Online].
Available:
https://proceedings.neurips.cc/paper_files/paper/2022/file/67d57c32e20fd0a7a302cb81d36e40d5-Paper-Conference.pdf



      
[10]

K. Desnos, M. Pelcat, J.-F. Nezan, and S. Aridhi, “Pre- and post-scheduling
memory allocation strategies on mpsocs,” in Electronic System Level
Synthesis Conference (ESLsyn). Austin, TX, USA: IEEE, 2013, pp. 1–6. [Online]. Available:
https://hal.archives-ouvertes.fr/hal-00868945/file/ESLSyn13.pdf



      
[11]

A. Gholami, Z. Yao, S. Kim, C. Hooper, M. W. Mahoney, and K. Keutzer, “Ai and
memory wall,” IEEE Micro, vol. 44, no. 3, pp. 33–39, 2024.



      
[12]

S. Guo, Z. Xu, J. Liu, J. Zhang, Q. Qi, H. Sun, J. Huang, J. Liao, and J. Wang,
“Efficient inter-operator scheduling for concurrent recommendation model
inference on gpu,” in Proceedings of the Thirty-Fourth International
Joint Conference on Artificial Intelligence, 2025, pp. 2856–2864.



      
[13]

G. Heo, S. Lee, J. Cho, H. Choi, S. Lee, H. Ham, G. Kim, D. Mahajan, and
J. Park, “Neupims: Npu-pim heterogeneous acceleration for batched llm
inferencing,” in Proceedings of the 29th ACM International Conference
on Architectural Support for Programming Languages and Operating Systems,
Volume 3, 2024, pp. 722–737.



      
[14]

S. Hwang, S. Lee, J. Kim, H. Kim, and J. Huh, “mnpusim: Evaluating the effect
of sharing resources in multi-core npus,” in 2023 IEEE International
Symposium on Workload Characterization (IISWC). IEEE, 2023, pp. 167–179.



      
[15]

F. Indirli, A. C. Ornstein, G. Desoli, A. Buschini, C. Silvano, and
V. Zaccaria, “Layer-wise exploration of a neural processing unit compiler’s
optimization space,” in Proceedings of the 2024 10th International
Conference on Computer Technology Applications, 2024, pp. 20–26.



      
[16]

P. Jain, A. Jain, A. Nrusimha, A. Gholami, P. Abbeel, J. Gonzalez, K. Keutzer,
and I. Stoica, “Checkmate: Breaking the memory wall with optimal tensor
rematerialization,” Proceedings of Machine Learning and Systems,
vol. 2, pp. 497–511, 2020.



      
[17]

R. Jayanth, N. Gupta, and V. Prasanna, “Benchmarking edge ai platforms for
high-performance ml inference,” in 2024 IEEE High Performance Extreme
Computing Conference (HPEC). IEEE,
2024, pp. 1–7.



      
[18]

Z. Jia, O. Padon, J. Thomas, T. Warszawski, M. Zaharia, and A. Aiken, “Taso:
optimizi
  - rev_ev_d4775d6059742fdcd392d7fa · wrk_6102d446e7c30ba03544b7a8 · parsed_62fb339a6796a0d53f01a0b3 [0, 8000): 
\department
Computer Science
\divisionPhysical Sciences
\degreeMaster of Science

\dedicationDedication
\epigraphEpigraph



Memory Planning for Deep Neural Networks



Maksim Levental


Winter 2022


Abstract

    
We study memory allocation patterns in DNNs during inference, in the context of large-scale systems.
We observe that such memory allocation patterns, in the context of multi-threading, are subject to high latencies, due to mutex contention in the system memory allocator.
Latencies incurred due to such mutex contention produce undesirable bottlenecks in user-facing services.
Thus, we propose a “memorization” based technique, MemoMalloc, for optimizing overall latency, with only moderate increases in peak memory usage.
Specifically, our technique consists of a runtime component, which captures all allocations and uniquely associates them with their high-level source operation, and a static analysis component, which constructs an efficient allocation “plan”.
We present an implementation of MemoMalloc in the PyTorch deep learning framework and evaluate memory consumption and execution performance on a wide range of DNN architectures.
We find that MemoMalloc outperforms state-of-the-art general purpose memory allocators, with respect to DNN inference latency, by as much as 40%.

  






Acknowledgements.
Portions of this work were done at Facebook, Inc., between June 2021 and February 2022, in close collaboration with Bin Bao, Nick Korovaiko, Elias Ellison, Don Jang, and Peng Wu.




Chapter 0 Introduction



Deep neural networks (DNNs) are ubiquitous as components of research and
production systems; they are employed to fulfill tasks across a broad
range of domains, including image classification [AFFONSO2017114], object detection [8627998],
speech recognition [amodei2016deep], and content recommendation [da2020recommendation].
Traditionally, DNNs are deployed to multi-processor (or multi-core processor) server-class
platforms, such as those found in commercial data centers and scientific
high-performance clusters.
This is because DNNs, generally, are resource-intensive, in terms of compute, memory, and network usage;
see Table 1 for representative DNN workloads at Facebook, Inc., a large social media services company that employs DNNs in many of its products.







Category	


Model Type
	


Model Size 

(# params)
	


Typical 

Batch Size
	


Max # Live 

Activations
	


Latency 

(constraint)
	


Ranking	


Linear
	


1 - 10M
	


1 - 100
	


 > 10K
	


 \sim  10 ms
	


	


Embedding
	


 > 10 billion
	


1 - 100
	


 > 10K
	


 \sim  10 ms
	


Vision	


ResNet50
	


25M
	


1 (image)
	


2M
	


N/A
	


	


ResNeXt-101-32x4
	


43 - 829M
	


1 (image)
	


2.4 - 29M
	


N/A
	


	


FasterRCNN
	


6M
	


1 (image)
	


13.2M
	


N/A
	


	


ResNeXt3D-101
	


21M
	


1 (movie clip)
	


58M
	


N/A
	


Language	


Seq2seq
	


100M - 1B
	


1 - 8 tokens
	


 > 100K
	


 \sim  10 ms
	



Table 1: Resource requirements of representative DNN inference workloads implemented
on CPU. Reprinted with permission from [park2018deep].


Indeed, as a result of latency constraints imposed by quality-of-service guarantees,
data center deployments usually target CPU architectures (and corresponding
memory hierarchies), as opposed to GPGPU architectures [park2018deep].
This is a consequence of the fact that CPUs are better suited for low latency applications, owing to their high clock speeds and synchronous execution model, as opposed to GPUs, which typically have lower clock speeds and an asynchronous execution model.
Further, new DNN techniques, such as Transformers [brown2020language]
and Mixture-of-Experts [shazeer2017outrageously], lead to networks
with billions, or even trillions [fedus2021switch], of floating-point parameters (called weights), thus indicating (current) upper bounds on potential memory consumption; for instance, training BERT networks (a transformer) requires up to 16TB of memory [shoeybi2020megatronlm]. Applying
such complex DNNs effectively in high traffic services necessitates
managing system resources carefully. To be specific, managing memory
usage is important, both for preventing failures (such as out-of-memory conditions), and, as we discuss in the following,
reducing latencies.




In this work, we focus on the implications of memory management for
execution performance in server-class deployments of DNNs. It is well-known
that in multithreaded environments, with many non-uniform
service requests, heap synchronization routines can lead to blocking
that inhibits scaling performance gains [271328]. Specifically,
we refer to contention on locks (i.e., mutexes) held to enforce
mutual exclusion on code that modifies the heap data structure (i.e.,
malloc and free). The standard mitigation of such issues is replacing system malloc with a caching allocator such as jemalloc [evans2011scalable], tcmalloc [ghemawat2009tcmalloc],
or SuperMalloc [10.1145/2754169.2754178]. Caching allocators
such as these alleviate lock contention by maintaining many independent heaps, each with
its own mutexes, and distributing memory requests among them,
thereby reducing pressure on any single lock.
These allocators can be effective for many workloads and memory allocation patterns,
but they are not a panacea. In the case of diverse DNN workloads on
servers, where a process may exhibit  2\times 10^{7} 
malloc requests per second, distributed across 2,000 concurrent
threads [fbdatacenter], it is still possible for a program to
experience significantly reduced performance due to lock contention.
For DNNs with many allocation requests,
spanning a wide range of sizes, this can readily be observed (see
Section 2).




It is important to note that DNNs allocate memory in addition to that needed for just their weights; substantial temporary memory is associated with buffers (known as tensors) that correspond to intermediate results created during the evaluation of layers of the DNN.
We observe that even with reasonable input sizes, the intermediate tensors of resnext101_32x8d [xie2017aggregated] comprise 27% of the total 13GB run-time memory, 57% (of 760MB) for squeezenet1_0 [iandola2016squeezenet], and 66% (of 2473MB) for mnasnet0_75 [tan2019mnasnet].
Similar figures have been reported in prior work [pisarchyk2020]. These intermediates are often short-lived (serving only to propagate
results between sequential operations) and overlap with only
a small subset of the lifetimes of other intermediates. Thus, the
effective memory needed to materialize the entire collection of intermediates
is often much less than the sum total of the individual memories.
Given foreknowledge of all lifetimes and sizes of intermediate tensors,
and a strategy for computing corresponding offsets, memory
can be allocated statically (or, at worst, just prior to inference).
More importantly, as it pertains to performance, this single batch
allocation effectively eliminates lock contention. Such an
approach is called static memory planning, or static
allocation. Unfortunately, due to pointer aliasing and control flow,
comprehensive and robust lifetime and size data are difficult to derive
statically (i.e., correctly, completely, and prior to any execution).




Hence, to reduce allocations while satisfying peak memory usage constraints,
we propose a hybrid static-runtime memory management solution, called
MemoMalloc, that makes use of both the statically known structure
of the neural network and a single profiling pass. Specifically, our
method uses a convenient representation of the neural network,
along with lightweight stack tracing and pointer tagging, to reconstruct the lifetimes, sizes, and aliasing relationships of all intermediate tensors completely and accurately.
Our system then constructs memory plans using one of several performant strategies. We present an implementation
of the technique in the PyTorch [paszke2019pytorch] deep learning
framework and evaluate our implementation
  - rev_ev_fead2938c682d376f3d3ca9b · wrk_6102d446e7c30ba03544b7a8 · parsed_62fb339a6796a0d53f01a0b3 [8000, 16000):  on a large and representative set of DNNs.
In terms of execution performance (as measured by latency) our
solution outperforms PyTorch+jemalloc (i.e., PyTorch backed by the state-of-the-art caching
allocator jemalloc). Specifically, across almost all input
sizes and threading configurations (in terms of the number of threads)
we observe, on average 20% lower inference latencies, and at best
40% lower latencies.




In summary, the principal contributions of this work are:


1. 

A study of the memory allocation patterns of a wide range of DNN architectures.




2. 

A study of several different exact and heuristic static allocation
strategies, as they pertain to DNNs.




3. 

An implementation and evaluation of MemoMalloc, a system
for managing memory for DNNs, which outperforms jemalloc.








The remainder of this thesis is organized as follows: Chapter 1
gives necessary background on representations of DNNs and memory allocators, along
with a discussion of worst-case results concerning caching allocators and DNNs. Chapter 2
discusses our implementation, with a particular focus on how we resolve
aliases exactly and performantly. Chapter 3
presents a thorough evaluation of our implementation, across various
representative DNN architectures and workloads (in terms of input
sizes and threading environment). Chapter 4 discusses
the evaluation and the insights garnered thereof. Finally,
Chapter 5 reviews prior work in this area and
Chapter 6 concludes and discusses future work, including dynamics, training, GPUs, and applications
to edge device deployments.






Chapter 1 Background



We review the necessary background for our work. This includes a discussion of how DNNs are represented in deep learning frameworks (i.e., PyTorch) as it pertains to our manipulation of those representations. We then discuss the memory allocation issues addressed by caching allocators (including an empirical study of worst-case performance). Finally, we define memory planning formally and introduce the memory planning strategies that inform the design of the static memory planning component of MemoMalloc.




1 Representations of DNNs



Deep neural networks are typically specified using high-level frameworks that can be compiled into low-level platform and hardware specialized code.
For example, TVM [chen2018tvm] generates highly optimized, hardware-specific code for various hardware backends by efficiently exploring the space of possible DNN transformations (specifically, with respect to kernel fusion).
Such transformations are carried out on a representation of the DNN (Relay [2018relayir] of TVM, HLO of TensorFlow [tfhlo], TorchScript [tsir] of PyTorch) that captures the data and control flow dependencies between individual layers, as well as attributes of the data (i.e., tensors), such as type (e.g., float32, int, or bfloat16), memory layout (e.g., contiguous, strided, or sparse), and shape.
Note that inputs to DNNs are characterized by their shape, i.e., the sizes of the dimensions of the input tensors, represented as arrays; a common shape corresponding to an image input for computer vision networks is  \left(N,C,H,W\right) , with11
              1
              
              
              
             N,C,H,W  correspond to the batch size, number of channels, height, and width of the input, respectively. corresponding size  N\times C\times H\times W\times size(\mathtt{dtype}) , where  size(\mathtt{dtype})  is the width of the data type (e.g., 4 bytes for float32).
This representation is called an intermediate representation (IR) since it functions as an intermediary between the high-level specification and the lower-level hardware characteristics.




TorchScript (TS) is a compiler infrastructure within the PyTorch deep
learning framework that produces a type-annotated, static single assignment
(SSA) IR (called TS IR). TorchScript is executed using an interpreter attached to
a Just in Time (JIT) optimizer and compiler. There are two ways to
generate TS IR from a PyTorch specified DNN:





• 

torch.jit.trace,
which executes a forward pass iteration of a DNN and records the PyTorch operators (corresponding to the conceptual layers that comprise the DNN) that are invoked, thus “freezing” the code path of the DNN and hence eliminating control flow;




• 

torch.jit.script,
which analyzes the Python abstract syntax tree representation of the DNN and lowers
it to TS IR.





In this work we exclusively make use of the torch.jit.trace path.
Consider the example neural network, specified as a PyTorch model, presented in Listing 1.
Given an input tensor with shape  \left(3,4\right) , it is “traced” to the TS IR presented in Listing 2.




Within TS IR, identifiers on the left-hand sides of assignments are called values, and identifiers on the right-hand sides are the operators invoked during execution.
As prescribed by SSA semantics, each value is assigned only once, and thus the TS IR representation permits a one-to-one mapping with a directed, acyclic, control and data flow graph (hence, the pairing of operator and output are considered a node in this graph).
Note, as well, that all values have type annotations of varying levels of specificity;
for example (cf. Listing 2), the concrete annotation Float(3, 4, strides=[4, 1]) uniquely determines the size of the intermediate tensor %11 as  3\times 4\times size(\mathtt{Float})=48  bytes (strides=[4, 1] indicates the tensor is arranged contiguously in memory) while the abstract annotation Tensor indicates value %12’s type cannot be determined until runtime.




⬇

class Net(torch.nn.Module):


    def __init__(self):


        super(Net, self).__init__()


        self.linear = nn.Linear(4, 4)


        self.relu = nn.ReLU()





    def forward(self, x, h):


        y = self.linear(x) + h


        y = self.relu(y)


        return y




Figure 1: Example neural network


⬇

graph(%x : Tensor, %h : Tensor):


  %6: int = prim::Constant[value=1]()


  %linear_weight: Float(4, 4, strides=[4, 1])


    = prim::Constant[value=<Tensor>]()


  %linear_bias: Float(4, strides=[1]) = prim::Constant[value=<Tensor>]()


  %11: Float(3, 4, strides=[4, 1]) = aten::linear(


    %x, %linear_weight, linear_bias


  )


  %12: Tensor = aten::add(%11, %h, %6)


  %13: Tensor = aten::relu(%12)


  return (%13)




Figure 2: TS IR representation of neural network in Listing 1 


The TS compiler has facilities for traversing and transforming these
representations of DNNs. In particular one can implement graph rewrite
passes that arbitrarily insert, remove, and rearrange nodes. We make
use of these facilities in our implementation to augment the IR with
memory allocation nodes that are then executed by the TS JIT and effectuate
the memory plan (see Chapter 2).






2 Caching Allocators and Lock Contention



Caching allocators [252795] address performance issues with memory allocation and deallocation, at runtime.
Specifically total memory usage (i.e., reduction of internal and external fragmentation of allocated memory), cache locality of sequences of allocations, and overall latency in allocating memory for complex objects.
They accomplish their goals by caching recent allocations (typically for configurable lengths of time called decay times) in order to reduce the number of expensive system calls (sbrk and mmap).
An implicit concern of allocators is the performance overhead of the use of the allocator itself. An allocator that allocates optimally (either in terms of cache locality or total usage) but does so at the cost of excessive blocking times per allocation is of questionable value for typical users.




In the context of multi-threaded applications running on multiprocessor systems, blocking occurs during synchronization to prevent race conditions on the cache data structures.
Caching allocators balance these costs (against those associated with fragmentation) by deploying multiple, independently
managed caches (called a
  - rev_ev_ddd8798d614b4386e8b0a818 · wrk_6102d446e7c30ba03544b7a8 · parsed_62fb339a6796a0d53f01a0b3 [16000, 24000): renas) and distributing allocation
requests among them (thereby reducing request service and synchronization
pressure on any one cache).
In principle, this solution is in direct contradiction with the stated aim of reducing fragmentation: many independently managed caches managed by a single caching allocator degenerate to the same fragmentation pattern as many independent non-caching allocators managing their own subsets of system memory.
Thus, care must be taken with respect to large allocations (typical of DNNs) to prevent severe fragmentation (i.e., mixing of small and large allocations in the same regions of memory).




“Per-thread” caching allocators, such as jemalloc, tcmalloc, and SuperMalloc, support thread-specific caching, in addition to maintaining multiple caches (called, appropriately, thread caches).
That is to say, they maintain unique caches for each live thread executing on a system.
This enables those allocations that can be serviced by the thread cache to happen without any synchronization and therefore very efficiently.
This leads to very fast allocation in the common case, but also increases memory usage and fragmentation since a fixed number of objects can persist in each thread cache over the course of the entire execution of the
program [10.1145/2887746.2754178].
Effectively, this is the same failure mode (writ small) as
that which betides conventional caching allocators operating many
caches. To account for such fragmentation, thread caches are
usually configured to be quite small; the default thread
cache for jemalloc is 32KB in size.
In addition, as in the case of DNN workloads, it is common to instantiate a manually managed arena for “oversized” allocations that has no thread cache at all; typical allocation size thresholds for this oversized arena are 1MB, 2MB, or 4MB.




To further illustrate the challenge posed by memory allocation patterns
in the context of DNN workloads, with respect to latency, we perform
a worst-case analysis; we exercise some common networks with jemalloc
as the allocator with no thread cache and a single arena for all allocations.
To be precise, we execute ten iterations of a forward pass on inputs sized  \left(1,3,128,128\right)\approx 192 KB
and record (using perf) time spent in malloc_mutex_lock_slow
(a jemalloc utility function related to locking). See Figure 3.
The result is that even at moderate concurrency (16 threads on our 32-core test platform; see Chapter 3) most
iterations spend considerable time contending with locks. We can further
investigate lock contention by collecting statistics on blocking wait times for lock acquisition (as recorded by mutexes.ctl.total_wait_time and mutexes.ctl.max_wait_time22
                2
                
                
                
              http://jemalloc.net/jemalloc.3.html#tuning).
The results, shown in Figure 4, can be understood
given consideration of the sizes and frequencies of the intermediate
allocations made by these DNNs.
We observe that the DNNs most affected
make many allocations, most below 1MB (see Figure 5), and incur high request
rates on jemalloc and locks related to those allocation sizes, evident from statistics on individual arena bins (jemalloc partitions arenas into bins of size  2^{k} ,
and distributes allocations requests amongst those bins). We make use of this data to tune jemalloc during our evaluation (see Chapter 3).




Figure 3: Total runtime (dashed line) and percent (solid line) of compute time spent in malloc_mutex_lock_slow as a function of the number of concurrent threads.


Figure 4: Maximum (dashed line) and total (solid line) lock wait times for the entire jemalloc arena.


Figure 5: Distributions of intermediate allocations for various DNNs. Note that size is log scaled.




3 Memory Planning



In general, memory planning can be framed as an instance of the offline
dynamic storage allocation (DSA) problem. To be precise, given static
knowledge of all intermediate tensor sizes and lifetimes, we seek
to determine the initial allocation size and the set of suitable offsets
such that all intermediate tensors fit within the allocation. Therefore,
the offsets can be computed by solving the mixed-integer program (MIP)
formulation of offline DSA [sekiyama2018profileguided]:




	
 \displaystyle\min 	
 \displaystyle\mathtt{total\_mem} 	
	
(1)	


	
 \displaystyle\text{s.t.} 	
 \displaystyle\mathtt{offset}_{i}+\mathtt{mem}_{i}\leq\mathtt{total\_mem} 	
	


where tensors with overlapping lifetimes are constrained to be ordered
in memory by




	
 \displaystyle\mathtt{offset}_{i}+\mathtt{mem}_{i} 	
 \displaystyle\leq\mathtt{offset}_{j}+z_{ij}*\mathtt{total\_mem} 	
	


	
 \displaystyle\mathtt{offset}_{j}+\mathtt{mem}_{j} 	
 \displaystyle\leq\mathtt{offset}_{i}+\left(1-\text{$z_{ij}$}\right)*\mathtt{total\_mem} 	
	


Here  z_{ij}  are decision variables, defined as




	
 z_{ij}:=\begin{cases}0&\text{if }\mathtt{offset}_{i}+\mathtt{mem}_{i}\leq\mathtt{offset}_{j}\\
1&\text{if }\mathtt{offset}_{j}+\mathtt{mem}_{j}\leq\mathtt{offset}_{i}\end{cases} 	
	


that determine ordering (in address space) of allocations that overlap in lifetime.




While the offsets that comprise the solution to the MIP formulation are provably correct and optimal, the MIP is, in
general, computationally intractable [approxmem]. The best-known
polynomial-time approximation is  2+\varepsilon  by Buchsbaum [10.1145/780542.780624],
over the previously  3+\varepsilon  best by Gergov [gergov1999algorithms].
There also exist simpler heuristics that generally perform well in terms of peak memory usage, fragmentation, and planning time.
In this work, we consider five distinct memory planning strategies:


• 

bump_allocation, the baseline allocation strategy that consists of iterating through all allocations and maintaining a maximum offset, which is incremented (“bumped”) for each new allocation;




• 

mip [sekiyama2018profileguided], i.e., offsets computed by solving the MIP optimization specified by Eqns. 1;




• 

gergov [gergov1999algorithms], Gergov’s  3+\varepsilon  approximation, based on constructing an infeasible solution and then transforming to a feasible solution using the Best Fit heuristic for interval graph coloring;




• 

greedy_by_size [pisarchyk2020], that operates by sorting all intermediate allocations by size and then proceeding to assign offsets for overlapping (in lifetime) tensors according to a best fit criterion;




• 

mincost_flow [lee2019ondevice], which frames the allocation problem as a minimum cost flow problem (with edges in the flow network corresponding to memory reuse).





We evaluate these strategies for the purposes of designing the memory planning
component of MemoMalloc (see Section 2).








Chapter 2 Implementation



Our implementation consists of three components:


• 

A hybrid static analysis and profiling component that captures sizes and lifetimes of all memory allocations;




• 

A memory planner that constructs structured plans, consisting of an initial memory allocation and offsets for allocations associated with each operator of the DNN;




• 

A runtime component that effectuates the memory plan by computing runtime offsets
and instantiating tensors, which are then consumed by operators.





We describe each component in turn.




1 Profiling



Recall the ultimate goal of our system: statically allocating all memory necessary for a forward pass iteration of a DNN.
In order to accomplish this goal, it is necessary to describe accurately and uniquely all allocations made during a forward pass.
Initial implementations involved recovering sizes of intermediate tensors wholly from the TS IR representation of a DNN.
While practical and conceptually straightforward (involving propagating input shapes on tensors and computing tensor sizes from outputs of operators) it suffers from a critical flaw: since TS IR is a higher-level representation of the DNN than the kernel-level implementati
  - rev_ev_65469d10e450d16e70c6c555 · wrk_6102d446e7c30ba03544b7a8 · parsed_62fb339a6796a0d53f01a0b3 [24000, 32000): ons, it does not capture all allocations made during the execution of the DNN (see Table 1).
Primarily, this a product of operators that delegate to generic implementations; for example, a max_pool2d operation could appear in the TS IR as

⬇

%input.177 : Float(1, 512, 15, 15, strides=[…])


                        = aten::max_pool2d(%input.151, %4, %3, %3, %3, %6)




and reflect only a single output tensor, but whose actual implementation (see Listing 1) delegates to one of various specializations, and then, potentially, immediately frees parts of the results.
Such implementation-dependent allocations are not reflected at the IR level and are fairly common.
While it might be argued that such issues should be handled in a principled manner (e.g., by refactoring max_pool2d_with_indices) such delegation is necessary given the breadth of operators that PyTorch supports.11
              1
              
              
              
            Over 2,000 as of this writing.




⬇

Tensor max_pool2d(


    const Tensor& self,


    IntArrayRef kernel_size,


    IntArrayRef stride,


    IntArrayRef padding,


    IntArrayRef dilation,


    bool ceil_mode) {


  if (self.is_quantized()) {


    return at::quantized_max_pool2d(


      self, kernel_size, stride, padding, dilation, ceil_mode


    );


  }


  if (self.is_mkldnn()) {


    return at::mkldnn_max_pool2d(


      self, kernel_size, stride, padding, dilation, ceil_mode


    );


  }


  auto output_and_indices = at::max_pool2d_with_indices(


    self, kernel_size, stride, padding, dilation, ceil_mode


  );


  return std::get<0>(output_and_indices);


}




Figure 1: max_pool2d C++ implementation. Note, in the case of delegating to at::max_pool2d_with_indices, an immediate free occurs when std::get<0>(output_and_indices) is tail called. 


Another complication involved in using TS IR to reconstruct all
tensor lifetimes is the inherent aliasing of names; while TS is equipped
with alias analysis infrastructure, it is, by necessity, conservative.
For example, TS does not attempt to analyze aliasing of tensors that
are inserted into containers (such as Dict, List, and Tuple).
Nor is it able to precisely infer aliasing relationships between tensors that are never materialized but are actually views on tensors (e.g., slices of tensors). In fact, memory planning in the context of this type of aliasing leads to “overplanning”, i.e., overestimation of memory needs due to planning for tensors that do not correspond to unique allocations.




Note that the diametrically opposed alternative, namely a purely memorization-based approach that depends solely on the order of allocations, would be brittle with respect to relationships between operators and allocations.
This is because such relationships are critical for adjusting memory plans post any optimization passes (such as those performed by an optimizing JIT) that occur after constructing a memory plan.
Consider a “ResBlock” in a ResNet (see Figure 2) where control flow diverges after the MaxPool activation layer; since there is no total order of operations on distinct paths, a JIT compiler is free to reorder them.
This has implications for the allocations performed by those operators. Consider the Conv + BatchNormalization pairs of operators, which make intermediate allocations of the same sizes but with differing lifetimes.
If a given memory plan assigns memory addresses  \left[\mathtt{offset}_{1},\mathtt{offset}_{1}+size\right)  to the intermediate tensor in Group 1, computed under the assumption that its lifetime covers (see Figure 3(a)) the lifetime of the intermediate tensor in Group 2 (with assigned memory addresses  \left[\mathtt{offset}_{2},\mathtt{offset}_{2}+size\right) ), then a reordering of those operations such that Group 1’s BatchNormalization operator executes prior to Group 2’s (see Figure 3(b)) would lead to an illegal address access by Group 2’s BatchNormalization operator.
This cannot be averted, since, at the time of allocation, a purely order-based solution could only distinguish allocations according to lifetime  start s and tensor  size s.
In the structured approach (i.e., one that unambiguously associates allocations with operators),  \mathtt{offset}_{1}  and  \mathtt{offset}_{2}  would be effectively reordered along with their respective operators, thus avoiding any illegal memory accesses.




 Refer to caption 

Figure 2: A “ResBlock” in a ResNet DNN, where the final Conv and BatchNormalization layers along both paths require allocations of the same size, but which can be made in arbitrary order (figure created using Netron [netron]).





(a) Group 1’s intermediate allocation covers Group 2’s.



(b) Group 2’s intermediate allocation outlives Group 1’s.



Figure 3: Problematic orderings of operators. If a given memory plan assumes the ordering of operators in Figure 3(a) then a reordering such as that of Figure 3(b) leads to the BatchNormalization operator in Group 2 performing an illegal memory access (because its allocation should only “last” until time  =11 ).


Table 1: Statistics on captured intermediate allocations (total number and total memory),
by TS IR versus allocations captured by our profiling approach.



Model	
TS IR #	
TS IR memory (MB)	
Profiling #	
Profiling memory (MB)	




mnasnet0_75	
98	
11	
12,931	
44	


wide_resnet50_2	
121	
41	
662	
71	


efficientnet_b4	
379	
50	
57,238	
190	


resnext101_32x8d	
240	
87	
3370	
194	


googlenet	
138	
11	
788	
24	





As a result of all of these complexities, we refined our approach
and designed a hybrid solution: we use profiling to capture all allocation
sizes and lifetimes and avail ourselves of the TS IR representation of the DNN.
We do so by instrumenting the allocator to record pointer values associated with sizes.
We capture this information in tandem with lightweight stack tracing that establishes the provenance
of an allocation (i.e., the operator and kernel within whose scope that allocation was made).
The stack tracing is “lightweight” in the sense that it does not unwind the stack but maintains an auxiliary stack (which only records calls to functions in the aten namespace of the PyTorch library).




One challenging aspect of this approach is in the capture of lifetime endpoints;
since calls to free only receive a void* pointer (and no other
metadata about the use of the memory pointed to), there is, in principle,
no way to bracket the lifetime of a tensor (i.e., associate mallocs
with corresponding frees).
A naive solution could rely on pointer
values themselves (in combination with a lookup table that records the size corresponding to a pointer) to make this identification, but this approach fails when the system allocator (that has been instrumented) reuses an address (which one hopes it often does!).




Instead, we employ a tagged pointer [10.1145/3359789.3359799] approach.
Specifically, we make use of the fact that, on x86_64 architectures, pointers only occupy the lower six bytes of an 8-byte word (on AArch64, this feature is called Top Byte Ignore [tbi]).
Making full use of the upper two bytes, we store a unique identifier, corresponding to each allocation (up to  2^{16}  unique allocations) made during the profiling pass.
This identifier is then used to uniquely identify frees with their corresponding mallocs.
Note, x86_64 requires pointers to be in “canonical form” before they are dereferenced (otherwise a “stack fault” is generated).
We resolve this issue by encapsulating the tagged pointers in a smart pointer that canonicalizes (in a standards-compliant way) on dereference (see Listing 4).




⬇

inline void* canonicalize(void* ptr) {


  uintptr_t p2 = (((uintptr_t)ptr & ((1ull << 48) - 1)) |


                ~(((uintptr_t)ptr & (1ull << 47)) - 1));


  return (void*)(p2);


}




Figure 4: Standards-compliant method of canonicalizing a tagged pointer. The first bitwise AND (&) clears the upper 16 bits of the pointer. Then, if bit 
  - rev_ev_2bd106514368907d4af7e55e · wrk_6102d446e7c30ba03544b7a8 · parsed_62fb339a6796a0d53f01a0b3 [32000, 40000): 47 is 1, the bitwise OR (|) sets bits 47 through 63, but if bit 47 is 0, the bitwise OR is a no-op (since it is an OR with 0).


In addition to enabling us to determine tensor lifetimes, tagged pointers enable us to completely resolve aliases (by querying for this tag at operator and kernel boundaries).
Using fully the resolved aliasing relationships, we can reconstruct relationships between operators and the kernels to which they delegate.






2 Memory Planner



After profiling to collect unambiguous tensor lifetimes and sizes, we statically plan memory allocation for subsequent forward pass iterations. In designing this aspect of the system, we considered the strategies discussed in Chapter 1.
In order to evaluate the best planning strategy, we compared execution times and errors (relative to the optimum produced by the MIP).
We observed that greedy_by_size generally achieves near-optimal results in terms of memory usage.
We also evaluated the fragmentation incurred by various memory planning strategies (see Appendix 2) and observed that greedy_by_size generally has acceptable fragmentation.
In addition to being efficient with respect to peak memory usage, greedy_by_size is performant enough to be executed prior to every forward pass of a DNN (see Figure 5).
Our memory planner executes the greedy_by_size strategy by default but can be configured to use any of the other aforementioned planning strategies.




Figure 5: Runtimes for memory management strategies across various DNNs (i.e., various numbers of intermediate tensors). Note that mip and mincost_flow both time out for large numbers of intermediates.


Figure 6: Peak memory usage for intermediate tensors for various DNNs, per memory planning strategy, for input shape  (1,3,128,128) .




3 Runtime



After performing memory planning, we use the TS IR to “scope” the allocations to each operator,
in order to preserve the structure of the allocations (i.e., groupings
of allocations made in the service of carrying out an operation).
On subsequent inference passes, we leverage that
structure to assign offsets to tensors requested by operators.
As already discussed, the alternative, simply assigning offsets on subsequent execution
passes in some fixed order, was deemed to be brittle because it prevents plans from being transformed by IR passes that optimize the DNN, i.e., passes that potentially reorder operators and their concomitant allocations (see the discussion in Section 1).
Our extension of TS IR (and the corresponding TS runtime) includes two new primitive operators:


• 

prim::AllocateSlab, borrowing terminology common in the allocator
literature, is an operator that allocates all the memory that will
be necessary for the duration of the inference pass of the DNN. It
takes, as an attribute, the total_size and returns a Storage
value (called %memory) backed by this allocation.




• 

prim::AllocateTensor, which takes, as attributes, the size and offset for the planned allocation that will be requested
by the immediately subsequent operator and takes as input the %memory
value. Internally, it functions in one of two ways: it either constructs
a Tensor with manually set address (using pointer arithmetic to calculate  \mathtt{offset}^{\prime}=\mathtt{offset}+start( % \mathtt{memory}) )
if the subsequent operator can directly consume the allocation (i.e.,
it is an out variant operator) or it queues allocations
that will be made implicitly by the operator (using, counterintuitively, a stack structure owned by an instance of MemoMalloc).





See Listing 7 for a simple example.
Note that tensors returned to the user (such as %5 in Listing 7) are not managed since the solution aims to be orthogonal to other aspects of the PyTorch runtime (i.e., MemoMalloc should not own tensors that “escape” the DNN).




⬇

graph(%w : Tensor, %x: Tensor, %h: Tensor):


  %memory: Storage = prim::AllocateSlab[total_size=1344]()


  %1: Tensor = prim::AllocateTensor[size=448, offset=0](%memory)


  %2: Tensor = aten::mm(%w, %x, %1)


  %3: Tensor = prim::AllocateTensor[size=448, offset=488](%memory)


  %4: Tensor = aten::add(%2, %h, %3)


  %5: Tensor = aten::relu(%4)


  return (%5)




Figure 7: Simple memory planning example.






Chapter 3 Evaluation



We evaluate our system (here denoted PyTorch+MemoMalloc) on several DNNs that are designed for various computer vision tasks; DCGAN [radford2016unsupervised] is used for representation learning; DeepLabv3 [chen2017rethinking] and FCN [shelhamer2016fully] are used for semantic segmentation; GoogLeNet [szegedy2014going], WideResNet [wideresnet], VGG16 [vgg16net], InceptionV3 [inceptionv3net], RegNet [regnet], and SqueezeNet [squeezenet] are used for image classification.
Due to shifting compute resources available, we made use of two test platforms over the course of our analysis (see Tables 4, 4), with slightly differing design matrices on each (see Tables 4, 4).




We evaluate our system against a baseline of PyTorch with memory managed by jemalloc (a common pairing in deployments of PyTorch).
For PyTorch+jemalloc, we set the oversize arena (informed by our analysis in Section 2) threshold at 1MB, i.e., all allocations with sizes below 1MB are managed by jemalloc in the default way, making full use of the thread cache and  n\times 4  arenas (where  n  is the number of processor cores, including hyperthreading, on each test platform).
For allocations greater than 1MB, the PyTorch+jemalloc configuration uses one arena with no thread cache and default decay rates.
These configuration parameters are comparable to those typical of PyTorch deployments on server-class platforms [fbdatacenter].
For PyTorch+MemoMalloc, neither a caching allocator nor an oversize arena is used (i.e., only the single static allocation in combination with a memory plan).





Table 1: Test platform 1 characteristics.




Component	
Value	




CPU	
AMD(R) Threadripper(R) 3975WX 32-Cores (64 threads)	


RAM	
128GB DDR4	


Hard drive	
1.9T Samsung MZVLB2T0HALB-000L7	





Table 2: Test platform 2 characteristics.




Component	
Value	




CPU	
Intel(R) Xeon(R) Platinum 8339HC 24-Core (48 threads)	


RAM	
376GB DDR4	







We run each design configuration in a multithreaded fashion (with the number of threads being a design parameter).
Each configuration performs num_iterations iterations of its forward pass on inputs with dimensions ranging in batch size and characteristic height/width (i.e., input images are square).
Additionally, the configuration with jemalloc is run for a warmup period of 10 iterations.
We repeat each configuration num_repeats times and collect the average execution time across all non-warmup iterations.
We report the ratio of execution time between PyTorch+jemalloc and PyTorch+MemoMalloc.
See tables 4, 4 for our design matrices.
Note that since batch_size and height_width completely determine input size we group results by input sizes, i.e.,  \texttt{input\_size}=4\times 3\times\texttt{batch\_size}\times\texttt{height\_width}^{2}  (since all tensors are float32 tensors, each element comprising 4 bytes, and all inputs have 3 channels).
We report input size in terms kilobytes to reduce clutter on plots.





Table 3: Design matrix for evaluation on test platform 1.




Dimension	
Values	




batch_size	
 \left[1,4,8\right] 	


height_width	
 \left[128,256\right] 	


num_threads	
 \left[1,32,64,128\right] 	


num_iterations	
10	


num_repeats	
10	





Table 4: Design matrix for evaluation on test platform 2.




Dimension	
Values	




batch_size	
 \left[1,4,8\right] 	


height_width	
 \left[64,128,256,512\right] 	


num_threads	
 \left[1,2,4,8,16,32,48,64\right] 	


num_iterations	
32	


num_repeats	
32	










(a) Actual runtimes.



(b) Relative runtimes.



Figure 1: Evaluation on alexnet on platform 2.





(a) Actual runtimes.



(b) Relative runtimes.



Figure 2: Evaluation on densenet161 on platform 2.





(a) Actual runtimes.



(b) Relative runtimes
  - rev_ev_a0d6d935d0704d2d7a67f03d · wrk_6102d446e7c30ba03544b7a8 · parsed_62fb339a6796a0d53f01a0b3 [40000, 48000): .



Figure 3: Evaluation on dcgan on platform 1.





(a) Actual runtimes.



(b) Relative runtimes.



Figure 4: Evaluation on fcn_resnet50 on platform 1.





(a) Actual runtimes.



(b) Relative runtimes.



Figure 5: Evaluation on regnet_x_8gf on platform 1.


We tabulate performance statistics for the remaining DNNs in appendix 1.






Chapter 4 Discussion



We observe that PyTorch+MemoMalloc robustly performs better than PyTorch+jemalloc, in terms of latency, for almost all input sizes and thread counts.
How large that performance advantage is, varies amongst the networks, most likely as a function of the arithmetic intensity of the kernels of those networks.
In the instances that MemoMalloc performs worse, it is the case that most allocations made by those networks fall below the 1MB oversize threshold (see Figure 1) and thereby have allocations serviced primarily by jemalloc’s thread cache.
See Appendix 3 for allocation distribution plots for the remaining DNNs.
That is to say, those allocations can be performed with low latency overheads by jemalloc’s thread cache, and thus jemalloc does not incur any overhead relative to MemoMalloc.




Figure 1: Distributions of intermediate allocations for DNNs for which PyTorch+MemoMalloc underperforms PyTorch+jemalloc at input size  =128 .


One notable feature of the performance trends is the reduction in relative performance with increasing thread count.
That is to say, MemoMalloc performs well at 32 threads on platform 1 and 24 threads on platform 2, but then that relative performance slowly decays.
This is most likely because the processors on our test platforms in fact possess fewer physical cores than reported to the operating system (due to hyperthreading).
The limited number of cores (relatively speaking) acts as a natural “speed bump” on the number of operations a given thread can perform over the course of executing the DNN (thus constraining the maximum amount of mutex contention in the PyTorch+jemalloc configuration).
This is evident from the overall increase in runtime experienced for all input sizes as a function of thread count.




Finally, it is important to consider the tradeoffs made in deploying MemoMalloc over jemalloc.
MemoMalloc trades latency for, potentially, higher average memory usage; while peak usage should be comparable (both allocators need to accommodate the maximum necessary memory at any given time), average usage should be higher with MemoMalloc because it does not perform any frees over the course of the forward pass.
To investigate this tradeoff, we collect statistics on the total number of bytes in active extents actually mapped by jemalloc (gathered using mallctl).
Note that jemalloc always allocates aligned memory, while MemoMalloc only sometimes allocates aligned memory (depending on adjacent allocations), and thus the comparison is only approximate.
Consider googlenet for input size  =128  (see Figure 2).
Indeed, we observe that peak usage by MemoMalloc is comparable to that of jemalloc, average usage is higher (see in Appendix 2 for the same comparison for other DNNs).
This internal fragmentation is acceptable in environments that have ample memory, or in instances where DNN processes take priority, but could prevent the use of MemoMalloc in resource-constrained environments such as embedded devices (see Section 6).







(a) Total number of bytes in active extents actually mapped by jemalloc for googlenet for input size  =128 .




(b) Heap map for MemoMalloc with greedy_by_size strategy for googlenet for input size  =128 .



Figure 2: Comparing memory usage for googlenet by jemalloc versus MemoMalloc. Note that the entire  \sim 3.5MB is kept allocated for the duration of the forward pass.




Chapter 5 Related work



There is ample related work in this area.
Sekiyama et al. [sekiyama2018profileguided] propose a profiling approach similar to ours.
They formally define the offline DSA problem (we make use of their formalization in Section 3) and then solve it using a “Best-Fit” heuristic (from [burke2004new]) for a related problem (the orthogonal strip-packing problem).
They observe a moderate reduction in intermediate memory allocations across batch sizes and a commensurate reduction in inference latency due to how their framework of choice (Chainer [tokui2019chainer]) performs intermediate allocations.
Their approach is distinct from ours in that it does not attempt to recover the structure of the DNN.




Lee et al. [lee2019ondevice] study memory management for DNNs in the context of deployment to mobile devices.
In this context, they aim to reduce peak memory usage such that networks may satisfy the memory constraints of on-device accelerators on various mobile phones.
To this end, they describe two memory management algorithms: a greedy memory management algorithm that allocates a pool of shared objects on an operator-by-operator basis, and the mincost_flow strategy we described in Section 3.
They report satisfactory performance improvements but primarily due to successfully migrating from CPU to the on-device accelerators.
They do not attempt to capture allocations made by kernel implementations of operators (which do occur in their framework of choice, TensorFlow Lite).




Pisarchyk et al. [pisarchyk2020] also study memory management in the context of DNNs but with respect to peak usage rather than execution latency.
They evaluate the same set of memory planning strategies as us, in addition to a strategy called Greedy by Breadth.
Greedy by Breadth operates under the assumption that intermediate tensors of large sizes typically cluster, on an operator-by-operator basis (i.e., large inputs to operators produce large outputs).
Thus, they sort (in decreasing order) operators by a measure they define as breadth (the sum of sizes of input and output tensors) and assign offsets in this order.
Pisarchyk et al. evaluate their strategies on various DNNs tailored to deployment on edge devices.
While they observe that Greedy by Size achieves near optimal results (in concordance with our evaluation) they do not make any use of the additional structure of the DNN, nor do they attempt to perform alias analysis of tensors.




Nimble [shen2021nimble] does make use of the intermediate representation of the DNN and similarly inserts primitive allocation operations into the IR, but, critically, Nimble does not introspect into implementations of operators and therefore elides any implicit allocations.
Notably, TVM (closely related to Nimble) began discussions11
            1
            
            
            
          [Discussion/Alignment] Memory Planning regarding static memory planning at approximately the same time as this project began.




One important body of work possessing high affinity with our own is the Multi-level Intermediate Representation (MLIR) project [lattner2020mlir].
In the MLIR framework, there exist many intermediate representations (called dialects), that enable the specification of DNNs at various levels of abstraction.
In particular, in the linalg dialect, sequences of DNN operators are decomposed in terms of the corresponding linear algebra; consider the representation of conv in Listing 1.
The important feature of this representation to note is that the allocation %3 = memref.alloc() for the output of the convolution is explicitly represented, along with its shape memref<1x32x112x112xf32> (along with the shapes of all other tensors).
This straightforwardly enables the writing of a compiler pass that implements static memory planning; indeed in MLIR this is called a ‘‘comprehensive bufferization’’22
            2
            
            
            
          mlir/lib/Dialect/Linalg/Transforms/ComprehensiveBufferizePass.cpp and uses essentially the mincost_flow strategy.




⬇

func @conv(%input: tensor<1x3x225x225xf32>, %filter: tensor<32x3x3x3xf32>,


           %output: tensor<1x32x112x112xf32>)


  -> tensor<1x32x112x112xf32>
  - rev_ev_cb7d8dcc073742477ec5a5b8 · wrk_6102d446e7c30ba03544b7a8 · parsed_62fb339a6796a0d53f01a0b3 [48000, 56000):  {


    %0 = bufferization.to_memref %input : memref<1x3x225x225xf32>


    %1 = bufferization.to_memref %filter : memref<32x3x3x3xf32>


    %2 = bufferization.to_memref %output : memref<1x32x112x112xf32>


    %3 = memref.alloc() : memref<1x32x112x112xf32>


    linalg.copy(%2, %3) : memref<1x32x112x112xf32>,memref<1x32x112x112xf32>


    linalg.conv_2d_nchw_fchw


      {


        dilations = dense<1> : tensor<2xi64>,


        strides = dense<2> : tensor<2xi64>


      }


      ins(%0, %1: memref<1x3x225x225xf32>, memref<32x3x3x3xf32>)


      outs(%3: memref<1x32x112x112xf32>)


    %4 = bufferization.to_tensor %3 : memref<1x32x112x112xf32>


    return %4 : tensor<1x32x112x112xf32>


  }




Figure 1: Representation of conv in the linalg dialect of MLIR.




Chapter 6 Conclusion



We studied the memory allocation patterns of DNNs, with respect to latencies incurred by synchronization mechanisms in conventional caching allocators.
We then proposed and implemented a memory planning system for reducing such latencies (during inference) for DNNs.
We evaluated our system and observed that it performs better than jemalloc for typical DNN workloads.
Our implementation is open-source and in the process of being upstreamed to PyTorch.11
            1
            
            
            
          https://github.com/pytorch/pytorch/pull/64347
In the future, we intend to factor out MemoMalloc into an independent module with a uniform API such that it can be plugged into any of the popular deep learning frameworks.




Future work in this area includes several directions:


• 

Dynamics. All of our work here assumes that there is no control flow and that all intermediate tensor sizes are fixed.
In practice, this is only the case in certain environments and it would be preferable to be able to perform memory planning in the context of both control flow and dynamic intermediate tensor sizes.
Our preliminary work indicates that in fact, this is possible; for DNNs where intermediate tensor sizes can be algebraically inferred from input shapes, it is possible to construct memory plans ahead-of-time (and to cache them) for common input shapes.
Such a regime is called symbolic memory planning, owing to the employment of symbolic shape inference in order to derive algebraic relationships between input shapes and intermediate tensor sizes.
The simplest example of this is symbolic memory planning in the context of a dynamic batch size; in this context it can be analytically proven that the MIP solution scales linearly with batch size, thus enabling amortized MIP memory planning.




• 

Training. Our work here has targeted primarily DNN inference, on the assumption that latency matters most in this context.
While it is the case that service-level agreements and quality-of-service guarantees impose hard constraints on inference latencies, it is also the case that during training of DNNs, lower latencies could proportionally reduce costs (associated with the research process).
The added complexities of training are twofold: firstly, the graph corresponding to backpropagation of gradients must be obtained (i.e., the backwards graph), and secondly, intermediate tensors must be kept alive (or stored) in order to be available during gradient computation.
Both of these aspects present new challenges for static memory planning.
Obtaining the backwards graph in TS IR is currently not possible but alternative tracing mechanisms, such as LazyTensor [suhan2021lazytensor], could be used.
Under current assumptions for heuristics memory planning strategies (such as greedy_by_size), intermediate tensors that need to be persisted or stored undoubtedly lead to highly fragmented memory plans.
Thus, training necessitates a distinct set of heuristics for computing offsets.




• 

GPUs. Motivated by current deployment practices, we have only considered CPU deployment.
But it is the case that GPUs are in fact, slowly being adopted as deployment targets for inference.
GPUs introduce many novel complications, due to exotic scheduling environments and complicated memory hierarchies;
for example, on NVIDIA devices, execution of a group of threads will block on data being absent from shared memory.
Despite such complications, there is reason to believe that static memory planning could be feasible on GPUs as well; NVIDIA has recently released an extension to the CUDA API called CUDA Graphs22
                  2
                  
                  
                  
                https://developer.nvidia.com/blog/cuda-graphs/ whose use entails “freezing” and reusing fixed sets of memory addresses for multiple iterations of arbitrary sequences of kernels.
Preliminary exploration of this API has shown that it does in fact reduce many of the latencies associated with allocation.




• 

Edge Devices. Recently edge platforms (mobile phones, wearables, IoT sensors) have also become feasible deployment targets for DNNs, owing to advances in research on DNN architectures that maintain accuracy while reducing resource consumption (such as quantized [wu2016quantized] and sparse networks [xu2018hybrid]).
These advances notwithstanding, those platforms reproduce many of the phenomena of their larger scale analogues [10.1145/3412841.3441993].
Namely, memory consumption of DNNs on edge devices is of significant importance, due to proportionally scaled memories (i.e., relatively small), limited memory bandwidth capacities [8675201], and less powerful memory management units [ammu].
Simultaneously, limited threading capabilities impose constraints on the complexity (and therefore sophistication) of possible memory management schemes, such as dynamic allocators [4717922] and software virtual memory [memmu].
We are investigating deploying MemoMalloc on such platforms.







\makebibliography





Chapter 7 Appendix



1 Runtime comparison



Evaluation of MemoMalloc vs. jemalloc with respect to inference latency.
Note:


• 

Dotted lines correspond to MemoMalloc and solid lines correspond to jemalloc.




• 

Input sizes are measured in kilobytes.




• 

Platforms 1 and 2 are described in Tables 2, 2.








1 Platform 1






(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on dcgan.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on deeplabv3_resnet50.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on fcn_resnet50.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on googlenet.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on inception_v3.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on regnet_x_8gf.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on vgg16.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on wide_resnet50_2.




2 Platform 2






(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on alexnet.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on densenet161.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on regnet_x_32gf.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on resnet50.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on squeezenet1_0.





(a) Actual runtimes.



(b) Relative runtimes.



Evaluation on vgg13_bn.








2 Heap Maps for Memory Planning Strategies



We present “heap maps” generated by memory planning strategies for input size  =128 .
We pair these with the mapped statistics reported by jemalloc for the same configuration.




alexnet



Figure 15: jemalloc


Figure 16: bump_allocation


Figure 17: gergov


Figure 18: greedy_by_size


Figure 19: mincost_flow


Figure 20: mip




dcgan



Figure 21: jemalloc


Figure 22: bump_allocation


Figure 23: gergov


Figure 24: mincost_flow


Figure 25: mip




deeplabv3_resnet50



Figure 26: jemalloc


Figure 27: bump_allocation


Figure 28: gergov


Figure 29: greedy_by_size


Figure 30: mi
  - rev_ev_8dbda873c220d6dd9fe44ebf · wrk_1a03a7443893cfdcb41cbc2c · parsed_d4a3fbe9d14975e01eeee56e [0, 8000): 
Fast and Scalable Abstract Interpretation for Deep Neural Networks



Avaljot Singh

Note: Equal Contribution

email: avaljot2@illinois.edu

Affiliation: University of Illinois Urbana-Champaign, USA

, 
Dushyant Bharadwaj

Affiliation: University of Illinois Urbana-Champaign, USA

email: db50@illinois.edu

, 
Yasmin Chandini Sarita

Affiliation: University of Illinois Urbana-Champaign, USA

email: ysarita2@illinois.edu

, 
Heng Zhong

Affiliation: University of Illinois Urbana-Champaign, USA

email: hengz2@illinois.edu

, 
Charith Mendis

Affiliation: University of Illinois Urbana-Champaign, USA

email: charithm@illinois.edu

 and 
Gagandeep Singh

Affiliation: University of Illinois Urbana-Champaign, USA

email: ggnds@illinois.edu



Abstract.

    
Abstract interpretation can certify properties of Deep Neural Networks
(DNNs), but precise analyses remain expensive. General implementations
repeat work when analyzing the same architecture under different inputs
and properties. Interleaving this work with numerical operations limits
GPU utilization and restricts how much of the analysis a tensor compiler
can process together.

    
We present Scepter, a framework for specializing DNN abstract interpreters
through structural semantics. The semantics determines the
structure of intermediate abstract values while deferring their numerical
evaluation. Structural computations from successive operations can
therefore be performed together before certification, generating an
executable tensor program for the numerical computation. With the
interpreter, architecture, and input and batch shapes fixed, the program
can be reused with different weights and input regions. We prove that
it computes the same bounds as the general interpreter in exact
arithmetic. The generated program also exposes operations and their
dependencies for tensor compilation and memory planning. We implement
Scepter for the tensor programs that Neuton generates from ConstraintFlow specifications.

    
We evaluate Scepter on eight abstract interpreters and 44 DNNs against
six baseline systems on GPUs and CPUs. Across the evaluated analyses,
Scepter handles networks with up to  153\times  as many neurons as the
largest completed by the corresponding baselines. It completes
DeepPoly on ResNet50 and VGG-16, whereas none of the evaluated
DeepPoly baselines completes either network. On configurations completed
by both systems, GPU geometric-mean speedups over Neuton range from
 11.9\times  to  44.4\times  across eight analyses, with a
 2.60\times  geometric-mean reduction in peak memory. In an input-splitting
case study, Scepter proves 68 properties for which the baselines
time out.

    
Our code is available at https://github.com/uiuc-focal-lab/constraintflow.git

  



1. Introduction



Abstract interpretation (Cousot and Cousot, 1977) is widely used for formal certification
of Deep Neural Networks (DNNs). A DNN abstract interpreter propagates
constraints on neuron values to establish properties over large,
potentially infinite sets of inputs. As for programs, there is a tradeoff between the cost and precision of a DNN abstract interpreter. Interval Bound Propagation (IBP) maintain
independent bounds on each neuron, whereas polyhedral analyzers such as DeepZ (Singh et al., 2018a) and
DeepPoly (Singh et al., 2019) capture relationships between neurons. These
relationships can establish properties that intervals alone cannot.
However, maintaining and combining them requires substantial computation
and memory. On larger networks, users may therefore have to resort to
simpler analyses that lack the precision needed to prove the desired
properties. Making precise analyses practical at scale remains a
central challenge in DNN certification.




Substantial research and engineering effort has made DNN abstract
interpreters increasingly efficient, with hand-written implementations
such as auto_LiRPA (Xu et al., 2018), IVAN (Ugare et al., 2023), LUNA (LeCates and Wu, 2027) and
GPUPoly (Müller et al., 2021), and frameworks such as Neuton (Singh et al., 2026).
These implementations exploit the dependencies encoded in abstract
values to avoid unnecessary storage and computation. However, these
dependencies evolve as the abstract interpreter combines and refines bounds.
The implementation must therefore determine how each intermediate
abstract value is computed from the preceding ones.
This introduces work beyond the numerical evaluation of the bounds.
General implementations perform both kinds of work together and repeat
the decisions about these relationships during every analysis. Further, when the
same DNN is certified for different properties or the subregions produced
by input splitting, much of this non-numerical work remains unchanged, although the numerical bounds differ.
The challenge is to scale precise abstract interpreters to larger DNNs
without repeatedly computing information that can be determined from the
network architecture.




This work.
We present Scepter, a framework that scales precise DNN abstract interpreters
to networks beyond the reach of existing implementations. Scepter specializes the interpreter to a given architecture, resolving the
computation determined by that architecture ahead of certification and
generating executable certifier code for that architecture. For instance, Scepter executes DeepPoly (Singh et al., 2019), one of the most widely
used DNN certifiers, on ResNet50 (Engstrom et al., 2019) with 2.94 million
neurons and VGG-16 (Bak, ) with 13.6 million neurons.
None of the compared DeepPoly baselines completes either network. The largest
network in our suite completed by any of them is ResNet34 with about
968K neurons. Scepter therefore executes the same analysis on networks with  3.0\times  and
 14\times  as many neurons, respectively. Across other networks and
certifiers in our evaluation, we observe runtime speedups of one to two
orders of magnitude (§6).




The key insight is that, for a fixed abstract interpreter, the structure
of intermediate abstract values often depends on the DNN architecture
rather than the weights or input regions. We call the work that determines
these patterns and the operations on them structural computation. The
coefficients and bounds change with the weights and input regions, but
this structural computation can be reused. However,
separating the two computations is nontrivial because the abstract interpreter
interleaves them throughout its execution. Each operation can change
the structure of the abstract values used by subsequent operations.
We must determine how these intermediate structures evolve without
computing their numerical values, identify which structural computations
can be performed in advance, and bring them together before numerical
execution.




We develop novel structural semantics for DNN abstract interpreters
to perform this separation. The semantics makes the structural information
in abstract values explicit and defines how each operation transforms
this information. We define the structural semantics for composable operations that hold across abstract domains and abstract transformers. Its rules derive each result’s structure from the
structures of its inputs, while recording code required for the numerical
computation. We also
reformulate coefficient-dependent control so that structural execution
can proceed through the abstract interpreter without knowing the bounds.
Executing these rules for a fixed DNN architecture brings together the
structural computation before numerical evaluation. The output is
executable certifier code specialized to that architecture, reusable with
different weights, input regions, and perturbation specification. We prove that
specialization preserves the general interpreter’s bounds. Decisions that still require numerical values remain in the
generated code, with the computations they invoke specialized separately.




This separation is particularly useful on GPUs. Numer
  - rev_ev_e1e1bbd47104e9b05dcba3c0 · wrk_1a03a7443893cfdcb41cbc2c · parsed_d4a3fbe9d14975e01eeee56e [8000, 16000): ical operations
can execute quickly, making the intervening CPU work a bottleneck.
When a CPU decision reads a GPU result, the next GPU operation must
wait for that decision even if transferring the result takes negligible
time. Specialization also exposes larger
sequences of numerical operations to a tensor compiler, allowing it to
combine operations and eliminate intermediate storage. We further use
the dependencies in the generated program to process independent groups
of neurons separately and release their large intermediate tensors
earlier.




The structural patterns captured by our semantics arise across DNN
certifier implementations. For example, auto_LiRPA uses
convolutional patches (Xu et al., 2018), IVAN applies diagonal ReLU
transformations through neuronwise coefficients (Ugare et al., 2023),
and GPUPoly stores coefficients within dependence sets determined by
the network architecture (Müller et al., 2021). These implementations use
different data structures to exploit similar structural patterns,
combining computation on these structures with arithmetic on coefficient
values. The generalized block compressed sparse representation (g-BCSR),
introduced by Neuton (Singh et al., 2026), provides a unified representation
of these patterns. We build our structural semantics on this
representation and implement Scepter for the tensor programs generated by
Neuton from ConstraintFlow (Singh et al., 2024) specifications, providing one
specialization procedure for different abstract domains and
certification algorithms.



Eight horizontal blue bars show geometric-mean GPU speedups
of 2.0 for IBP, 2.5 for BoxPoly, 3.2 for DeepZ, 4.0 for DeepPoly,
5.1 for CROWN-IBP, 12.0 for ReuseCert, 18.3 for SkipPoly, and 35.3
for ZID. The baseline is selected separately for each network.
The axis is logarithmic and network counts appear beside the labels.

Figure 1. Scepter’s
geometric-mean GPU speedup over the fastest evaluated baseline on
each network. Parentheses indicate the number of networks completed
by at least one baseline. Eight horizontal blue bars show geometric-mean GPU speedups
of 2.0 for IBP, 2.5 for BoxPoly, 3.2 for DeepZ, 4.0 for DeepPoly,
5.1 for CROWN-IBP, 12.0 for ReuseCert, 18.3 for SkipPoly, and 35.3
for ZID. The baseline is selected separately for each network.
The axis is logarithmic and network counts appear beside the labels.


We evaluate Scepter on eight abstract interpreters and 44 DNNs against
six baseline systems on GPUs and CPUs. Across the analyses, Scepter handles networks with up to  153\times  as many neurons as the largest
completed by the corresponding baselines, and completes 20
certifier–network pairs that no corresponding baseline completes.
On GPUs, speedups over Neuton range from  11.9\times  to  44.4\times 
across all eight analyses. For DeepPoly, Scepter is
 5.69\times  faster than auto_LiRPA,  6.57\times  faster than GPUPoly,
and  22.3\times  faster than IVAN. The gains also extend to CPU
execution, where Scepter is  87.4\times  faster than ERAN for DeepPoly and  522\times  faster for DeepZ.
Scepter also reduces peak GPU memory by a factor of  2.60\times  relative
to Neuton over shared configurations. The runtime gains have a direct
benefit for input splitting, where the same network is repeatedly
analyzed over smaller regions. Using Scepter and auto_LiRPA as DeepPoly backends for the same splitting procedure, Scepter proves 68 properties
within a 25-second budget per instance for which the auto_LiRPA backend
times out.
Fig. 1 shows Scepter’s geometric-mean GPU speedup
for each abstract interpreter. We divide the fastest evaluated baseline’s
runtime by Scepter’s runtime separately on each network, then take the
geometric mean over networks where at least one baseline completes.




Main contributions.


• 

We develop novel structural semantics for DNN abstract interpreters
that separates structural computation from numerical evaluation
and generates executable certifier code specialized to a
fixed architecture. We prove that specialization preserves the original
output.




• 

We implement these semantics in Scepter for abstract interpreters
generated by Neuton from ConstraintFlow specifications. Scepter provides a common
specialization procedure for different abstract domains and certification
algorithms, and exposes the generated numerical code to tensor
compilation and memory planning.




• 

We evaluate Scepter on eight abstract interpreters and 44 DNNs.
Scepter completes 20 certifier–network pairs that no corresponding baseline
completes and enables analyses to process networks with up to  153\times 
as many neurons as the largest completed by their baselines. We also
observe runtime speedups of one to two orders of magnitude.










2. Background



We introduce DNN abstract interpreters, tensor computation, and the
g-BCSR representation.




DNNs and Certification. 
A feedforward DNN is a Directed Acyclic Graph (DAG) whose nodes are
neurons. Each neuron applies an operation to the values of its
predecessors. For example, an affine neuron computes
 n=b+\sum_{j}w_{j}n_{j} , and a ReLU neuron computes  n=\max(0,n_{1}) .
Neurons are grouped into layers. Fully connected and convolutional layers
are both affine layers: their outputs are weighted sums of inputs,
possibly with a bias. Activation layers apply functions such as ReLU.
The architecture specifies these operations, their connectivity,
and their dimensions. Learned weights and biases supply their numerical
parameters. A connection remains in the architecture even when its weight is zero.




A certification problem consists of a DNN  \mathcal{N} , an input region
 \mathcal{X} , and an output property  \psi , represented as a set of
permitted outputs. The goal is to establish
 \mathcal{N}(\mathcal{X})\subseteq\psi . For local robustness, every input in a perturbation region around
 \mathbf{x}_{0}  must receive the same classification  t .




Abstract Values and Tensor Computation. 

Abstract interpretation (Cousot and Cousot, 1977) reasons about possibly infinite sets of
neuron values using abstract values. An abstract transformer
computes an abstract value for an operation’s outputs from those of its
inputs. A sound transformer over-approximates the operation, retaining
every result possible for the input abstraction. Starting from an
abstraction containing  \mathcal{X} , an abstract interpreter therefore
computes an output abstraction  a_{\mathrm{out}}  such that
 \mathcal{N}(\mathcal{X})\subseteq\gamma(a_{\mathrm{out}}) ,
where  \gamma  maps an abstract value to the concrete values it represents.
The property is certified if  \gamma(a_{\mathrm{out}})\subseteq\psi .
Otherwise, the approximation may be too coarse to establish the property.




Abstract interpreters use different representations for these constraints.
Intervals retain a lower and upper bound for each neuron independently.
DeepPoly (Singh et al., 2019) uses affine lower and upper bounds that relate
neurons to other neurons in the network. DeepZ (Singh et al., 2018a) uses
zonotopes, whose shared symbolic variables capture relationships between
neuron values. These representations lead to different numerical
computations and different storage requirements.




For example, consider affine lower bounds for the network’s neurons  n_{p} :
 n_{p}\ \geq\ b_{p}+\sum_{q}L[p,q]n_{q} , where coefficients form a tensor  L , with rows and columns indexed by
network neurons. Constants are stored separately.
Operations on these bounds become tensor operations on their coefficients.
If a bound does not refer to a neuron, its coefficient is zero. For a
convolution, each output refers to a local window of inputs, and the same
weights are used at different positions. So, coefficient tensors contain
both sparse regions and repeated values.




Existing Specification and Execution Frameworks. 
ConstraintFlow (Singh et al., 2024) is a domain-specific language for specifying
abstract interpreters at the ne
  - rev_ev_4dd7e6915c414394d213a4dd · wrk_1a03a7443893cfdcb41cbc2c · parsed_d4a3fbe9d14975e01eeee56e [16000, 24000): uron level. A specification describes
abstract values, transformers, and how they are applied across a DNN.
Neuton (Singh et al., 2026) translates these specifications into tensor programs
that process entire layers. We call such an executable a general
program: its code supports different DNN architectures and determines
the required tensor operations from the DNN supplied at run time.




g-BCSR Tensors. 
Neuton introduced the generalized block compressed sparse representation
(g-BCSR) for the tensors used by these programs (Singh et al., 2026). A
g-BCSR tensor is a tuple  \mathcal{T}=(d,S,B,Z) , where  d  is the background
value,  Z  is its shape, and  B=\{B_{k}\}_{k=1}^{m}  is a list of blocks at
start indices  S=\{s_{k}\}_{k=1}^{m} . The blocks occupy pairwise disjoint
boxes. The dense tensor represented by  \mathcal{T}  is




	
 \llbracket\mathcal{T}\rrbracket[\mathbf{i}]=\begin{cases}\llbracket B_{k}\rrbracket[\mathbf{i}-s_{k}],&\mathbf{i}\text{ lies in the box of }B_{k},\\
d,&\mathbf{i}\text{ lies in no block}.\end{cases} 	
	


Here  \llbracket B_{k}\rrbracket  denotes the dense block represented by  B_{k} .
The background can be zero, or a value such as  +\infty  or  -\infty 
used to initialize bounds. A block’s type determines how its core is
interpreted. For example, a StencilBlock stores the kernel weights shared
across convolution windows, a DiagonalBlock stores diagonal entries, and a
WindowBlock stores coefficients within windows without requiring them to be
shared. The represented tensor can therefore be much larger than the
stored numerical data.
Neuton proved that operations on g-BCSR match their dense counterparts.
§4 refines the block model to separate structure from
numerical values and justify specialization.






3. Overview



We illustrate Scepter on a small convolutional network, describing the
computation of output bounds, its execution using g-BCSR, and its
specialization.




3.1. Computing Output Bounds




 x_{0}  x_{1}  x_{2}  x_{3}  x_{4}  x_{5}  x_{6}  h_{0}  r_{0}  h_{1}  r_{1}  h_{2}  r_{2}  h_{3}  r_{3}  h_{4}  r_{4}  y_{0}  y_{1}  y_{2}  x_{1}  x_{2}  x_{3}  h_{1}  v_{0}  v_{1}  v_{2}  r_{1}  r_{2}  r_{3}  y_{1}  w_{0}  w_{1}  w_{2}  \ell_{1}:x  \ell_{2}:h  \ell_{3}:r  \ell_{4}:y Conv.  k_{1} ReLUConv.  k_{2} 



Figure 2. The running network. Solid blue edges
mark one window per convolution. Other connections are dashed.A network with seven input neurons, five first-convolution
neurons, five ReLU neurons, and three output neurons. Solid dark
blue edges identify one three-input window in each convolution.
Other connections use lighter blue dashed edges.


The running example. 
Consider the network in Fig. 2: a convolution, a ReLU,
and a second convolution. Its layers  1 ,  2 ,  3 , and  4  contain the neurons
 x=(x_{0},\ldots,x_{6}) ,  h=(h_{0},\ldots,h_{4}) ,
 r=(r_{0},\ldots,r_{4}) , and  y=(y_{0},y_{1},y_{2}) , respectively. We use
one-dimensional convolutions, so each layer is a row of values. Both
convolutions have one input channel and one output channel. Their kernels
 k_{1},k_{2}\in\mathbb{R}^{1\times 1\times 3}  have three weights each, where the
dimensions are output channels, input channels, and kernel width. Write
these weights as  (v_{0},v_{1},v_{2})  and  (w_{0},w_{1},w_{2}) . With stride  1 ,
no padding, and biases omitted, the network computes
 h_{j}=\sum_{t=0}^{2}v_{t}x_{j+t} ,
 r_{j}=\max(0,h_{j}) ,
 y_{a}=\sum_{t=0}^{2}w_{t}r_{a+t} ,
where  j\in\{0,\ldots,4\}  and  a\in\{0,1,2\} .




Bounds as coefficient tensors. 
A common computation in DNN abstract interpretation is to express bounds
on output neurons in terms of input neurons. The input region can then be
used to obtain numerical output bounds. We illustrate this computation
using affine lower bounds.
Similar bound computation arises in several abstract interpreters.
DeepPoly and CROWN-IBP use affine bounds over network
neurons (Singh et al., 2019; Zhang et al., 2020). DeepZ instead expresses neuron values
using shared noise variables (Singh et al., 2018a). Its affine transformers also
update coefficient tensors through matrix multiplication, although the
coefficient columns denote noise variables.
With arbitrary weight signs, polyhedral interpreters use numerical tensor
operations to select lower or upper bounds when substituting neuron
terms. We assume non-negative weights in the second convolution to
illustrate the resulting tensor computations using only lower bounds.




Suppose the abstract interpreter has chosen slopes  \lambda_{j}  such that
 \lambda_{j}h_{j}  is a lower bound for the ReLU output  r_{j} . Combining
these bounds with the affine layers gives  y_{a}\ \geq\ \sum_{t=0}^{2}\sum_{q=0}^{2}w_{t}\lambda_{a+t}v_{q}x_{a+t+q}. 
Tensor implementations compute such lower bounds through matrix
multiplications. We write  L_{i}^{j}\in\mathbb{R}^{m_{i}\times m_{j}}  for the
coefficients of lower bounds on layer  i  in terms of layer  j , where
 m_{i}  is the number of neurons in layer  i . Thus the subscript identifies
the layer being bounded, and the superscript identifies the layer of the neurons used in the bounds. In our example,  L_{2}^{1}\in\mathbb{R}^{5\times 7}  and
 L_{4}^{3}\in\mathbb{R}^{3\times 5}  contain the convolution coefficients, while
 L_{3}^{2}=\operatorname{diag}(\lambda_{0},\ldots,\lambda_{4})  contains the ReLU
bound coefficients. Constants are stored separately and omitted here.
Starting with  L_{4}^{3} , we compute the output bounds in terms of
successively earlier layers using  L_{4}^{i-1}=L_{4}^{i}\mathbin{@}L_{i}^{i-1} 
for  i=3,2 . Thus we first compute  L_{4}^{2}=L_{4}^{3}\mathbin{@}L_{3}^{2}  over
layer  2 , then  L_{4}^{1}=L_{4}^{2}\mathbin{@}L_{2}^{1}  over the input layer.
The final block  L_{4}^{1}  contains the coefficients relating the output bounds to the input neurons,  w_{t}\lambda_{a+t}v_{q} .




The tensor program performs these computations on whole sparse tensors.
The full coefficient tensor  L_{i}\in\mathbb{R}^{m_{i}\times n}  stores the
coefficients of lower polyhedral bounds on layer  i  and has columns for
all  n  neurons in the network ( n=20  here). Its block  L_{i}^{j} 
occupies the columns for layer  j . Columns not used by the bounds contain
zeros.
Stacking the initial lower-bound tensors for all layers gives the
network-wide tensor  L\in\mathbb{R}^{n\times n} , which remains fixed during
this computation.




At the step for layer  i , the current output-layer tensor  L_{4}  contains
 L_{4}^{i}  in the columns for layer  i , and zeros elsewhere. The whole-tensor
call  L_{4}\mathbin{@}L  selects the block product  L_{4}^{i}\mathbin{@}L_{i}^{i-1}  and
returns a tensor containing  L_{4}^{i-1}  in the columns for layer  i-1 .
The result is used at the next step.
Thus the recurrence above
describes the matrix multiplications that compute the changing
coefficient block, while  L_{4}  denotes the full tensor that stores it.
Each operation has operand shapes  3\times n  and  n\times n .
The sparse representation stores the blocks directly without allocating
the dense  n\times n  tensor.






3.2. Interleaved Computation






 L\in\mathbb{R}^{20\times 20}  x  x  h  h  r  r  y  y  L_{2}^{1}  :  5\times 7  L_{3}^{2}  5\times 5  L_{4}^{3}  :  3\times 5 Stored blockPossible nonzero

A twenty-by-twenty tensor with blocks for the bounds
on layer two over one, layer three over two, and layer four
over three. The seven unused input-neuron rows form a vertically
compressed, unfilled grid.

(a) Initial layer bounds in  L .



Output-layer tensors ( 3\times 20 ) x  h  r  y boundsover  r block  L_{4}^{3} match  r multiply by  L boundsover  h block  L_{4}^{2} match  h multiply by  L boundsover  x block  L_{4}^{1} 

Three full three-by-twenty output-layer tensors. Their
highlighted blocks express bounds over r, then h, then x.
The block labels identify the successive reference layers.

(b) Output-layer tensor  L_{4}  at successive stages.



Figure 3. The initial tensor
 L  and successive full ou
  - rev_ev_1f1eabad4dc821fbfb36f5d7 · wrk_1a03a7443893cfdcb41cbc2c · parsed_d4a3fbe9d14975e01eeee56e [24000, 32000): tput-layer tensors. In (b),  L_{4}^{3} ,  L_{4}^{2} , and  L_{4}^{1}  label the highlighted
blocks within the full tensors. The two convolution blocks in (a)
use different hues, with repeated shades indicating shared
weights within each block. Distinct colors in the result blocks show different values. 


Fig. 3(a) shows  L  and
Fig. 3(b) shows the full output-layer tensor
at three stages, containing  L_{4}^{3} ,  L_{4}^{2} , and  L_{4}^{1} , respectively. Each surrounding grid has columns
for all  20  network neurons.
Most entries are zero. Within each convolution block, a row contains three
potentially nonzero coefficients, and the same kernel weights are shared
across rows. The ReLU block is diagonal. The g-BCSR representation described in Neuton (Singh et al., 2026) exploits the sparsity and repeated values in the  L  tensors to avoid materializing the dense coefficient tensors.
It records
the sparsity patterns:  L_{2}^{1}  and  L_{4}^{3}  use the StencilBlock type, while  L_{3}^{2} 
uses the DiagonalBlock type.
The result block  L_{4}^{2}  still has windows of width  3 , but its entries
 w_{t}\lambda_{a+t}  need not be shared across rows. It therefore uses a
WindowBlock. The final tensor contains the block  L_{4}^{1} , a
WindowBlock of width  5  in the columns of  x .




While the g-BCSR representation reduces the storage and computation in §3.1, the calls  L_{4}\mathbin{@}L  must determine which blocks contribute and how to represent each
result. The first call matches the columns for  r  in  L_{4}  with the rows
for  r  in  L , selects  L_{4}^{3}  and  L_{3}^{2} , and determines that their
product has windows of width three in the columns for  h . The next call
receives a different intermediate representation. It matches the columns
for  h , selects  L_{4}^{2}  and  L_{2}^{1} , and determines the width-five windows
of  L_{4}^{1} . These decisions are made during execution, alongside computing
the coefficient values.




Making these decisions during execution introduces dependencies between
the CPU and GPU. The CPU matches blocks and selects the numerical
operations that the GPU will perform. When a decision also reads
computed coefficients, the CPU must wait for the corresponding GPU
result before selecting and issuing the next operation. The GPU must
then wait for the CPU to complete this work. These dependencies can
leave the GPU idle even when transferring the result takes negligible
time. They also restrict the sequence of tensor operations available to
a compiler, limiting its ability to combine operations across such
decisions.




A further inefficiency is that these decisions are repeated across
certification runs. The same abstract interpreter often analyzes one
DNN for different properties or for the subregions produced by input
splitting. New input regions can change the ReLU slopes and coefficient
values. Nevertheless, whenever an operation executes, the program again
matches the same layer ranges and determines the same convolution
windows and admissible result layouts. Thus, compact coefficient storage
still requires repeated computation of information that remains valid
across runs.
We now show how Scepter specializes the interpreter to a fixed DNN
architecture to separate these representation decisions from coefficient
computation. Their results can then be computed once and reused across
certification runs.






3.3. Specializing to DNN Architecture



We distinguish two kinds of computation in the running example.
First, structural computation involves matching the operand
blocks, determining the result’s positions and internal representation,
and selecting the arithmetic to perform. Second, numerical
computation evaluates the arithmetic on weights, bounds, and relaxation
parameters. For the first multiplication, determining that  L_{4}^{2}  uses
width-three windows is structural computation, while evaluating its
entries  w_{t}\lambda_{a+t}  is numerical computation.
Fig. 4 illustrates this distinction.
In the general GPU implementation, structural computation executes on
the CPU, while numerical computation operates on coefficient arrays
using GPU kernels.







Structural computation1. Match blocks L_{4}^{3}  with  L_{3}^{2} Columns  r  match rows  r 2. Determine result layoutColumns  h ; windows of width  3 WindowBlock3. Select a routineScale columns bythe diagonal entries of  L_{3}^{2} Numerical computationWeights  w_{0},w_{1},w_{2} Slopes  \lambda_{0},\ldots,\lambda_{4} Scale columns L_{4}^{2}[a,a+t]=w_{t}\lambda_{a+t} Routine and layout x  h  r  y Result  L_{4} Stored block  L_{4}^{2} 


Figure 4. Computing
 L_{4}^{2}  with the whole-tensor call  L_{4}\mathbin{@}L . 


Our solution is based on two observations. First, for a fixed abstract
interpreter, the DNN architecture determines
the structural patterns used by these tensor operations. In the example,
the layer dimensions determine the block positions, while the convolution
and ReLU operations determine the value-sharing patterns.
Changing the weights or input region changes the coefficients, but the
dimensions of  L_{4}^{2}  and  L_{4}^{1}  remain constant.
Second, the structure of an intermediate result can determine the
structure needed by the next operation without evaluating the
intermediate coefficients. Knowing the dimensions of
 L_{4}^{2}  and the convolution kernel size of  L_{2}^{1}  is sufficient to
determine the width-five representation of  L_{4}^{1} . We can therefore
delay the numerical computation of  L_{4}^{2}  and first perform the
structural computation for both multiplications. This structural computation can be reused across runs with different numerical inputs.




Scepter formalizes this separation using novel structural semantics for DNN abstract interpreters. Each tensor
has a descriptor recording its structure and a payload containing its
numerical values. A structural rule computes the result descriptor from
the operand descriptors and records the numerical code to execute later.
Applying these rules successively determines intermediate descriptors
without evaluating their payloads. The recorded code preserves
dependencies between numerical operations.
Structural execution applies these rules to the interpreter and assembles
the recorded numerical code into an executable for the fixed
architecture. Fig. 5 illustrates this separation.
The resulting numerical code consists of tensor operations whose
dependencies are available before certification begins. A tensor
compiler can therefore apply kernel fusion and memory planning across
these operations. The same information also allows Scepter to process
independent neuron computations in groups, retaining their final bounds
while releasing large intermediate tensors between groups. Structural
computation is performed once, and the executable can be reused with
different weights and input regions, including the subregions produced
by input splitting.







CPUGPUTimeRepeated for each certification runStructure  1  \kappa_{1} WaitingStructure  2  \kappa_{2} WaitingStructure  3  \kappa_{3} Waiting

Three structural computations on the CPU alternate with
three numerical GPU operations. Arrows show the dependencies
between them.

(a) General execution interleaves structural and numerical computation.




CPUGPUTimeOnce per architectureEach certification runStructure  1  \kappa_{1} Structure  2  \kappa_{2} Structure  3  \kappa_{3} Numerical work deferredNo repeated structural work

The same three structural computations are contiguous
on the left of the CPU timeline. The three numerical operations
begin to their right, after the structural phase ends.

(b) All structural computation precedes the numerical phase.



Figure 5. Execution before and after
specialization for a sequence of numerical calls
 \kappa_{i} . Subfigure (a) includes CPU decisions that consume GPU
results. In (b), all structural work precedes numerical execution.
Two separately captioned CPU and GPU timelines show
interleaved
  - rev_ev_a0966ccf6f9d3558551f015d · wrk_1a03a7443893cfdcb41cbc2c · parsed_d4a3fbe9d14975e01eeee56e [32000, 40000):  execution and execution with a complete structural
phase before the numerical phase.


§4 defines structural semantics for tensor operations
and proves its correctness.
§5 uses these structural semantics to specialize DNN abstract interpreters and proves preservation of the computed bounds.
§6 evaluates Scepter, and §7
discusses related work.








4. Structural Semantics of g-BCSR



We define structural semantics that determine the result descriptor
and numerical calls of a tensor operation from its input descriptors. We develop it for the g-BCSR representation introduced by Neuton (Singh et al., 2026). We first give
meaning to its descriptors, then define rules for tensor
operations and prove their correspondence with numerical execution.
The resulting semantics can be applied successively to a fixed sequence
of operations. §5 extends it to the control of an abstract
interpreter.




4.1. Descriptor and Payload of a g-BCSR Tensor



A g-BCSR tensor  \mathcal{T}=(d,S,B,Z)  stores background  d , shape
 Z , and blocks  B=\{B_{k}\}_{k=1}^{m}  at positions  S=\{s_{k}\}_{k=1}^{m} 
(§2). Each block has a structural support
 \mathcal{S}  of positions that may be nonzero and an equivalence relation
 \approx  specifying which positions share a stored value. A structural
type describes all arrays satisfying these constraints.




Definition 4.1 (Structural model of a g-BCSR block).


Let  \overline{\mathbb{R}}=\mathbb{R}\cup\{-\infty,+\infty\}  be the extended reals.
A block is a tuple  B=(\Omega,\mathcal{S},\approx,b) , where  \Omega  is
a finite rectangular index domain,  \mathcal{S}\subseteq\Omega  is its
structural support,  \approx  is an equivalence relation on
 \mathcal{S} , and the core  b:\mathcal{S}/{\approx}\to\overline{\mathbb{R}} 
assigns a value to each equivalence class. Write  [\iota]_{\approx}  for
the class containing  \iota . For  \iota\in\Omega , the block denotes
 \llbracket B\rrbracket[\iota]=b[[\iota]_{\approx}]  if  \iota\in\mathcal{S} , and zero
otherwise. Its structural type is the projection
 \tau=(\Omega,\mathcal{S},\approx) . The denotation  \llbracket\tau\rrbracket  consists
of arrays  A:\Omega\to\overline{\mathbb{R}}  satisfying  A[\iota]=0  for
 \iota\in\Omega\setminus\mathcal{S} , and  A[\iota]=A[\iota^{\prime}]  whenever
 \iota\approx\iota^{\prime} .






Definition 4.2 (Descriptor and payload of a g-BCSR tensor).


For a tensor  \mathcal{T}=(d,S,B,Z)  with blocks
 B_{k}=(\Omega_{k},\mathcal{S}_{k},\approx_{k},b_{k})  and types
 \tau_{k}=(\Omega_{k},\mathcal{S}_{k},\approx_{k}) , its descriptor and
payload are, respectively,




(1)	
	
 \pi(\mathcal{T})=\bigl(d,Z,\{(s_{k},\tau_{k})\}_{k=1}^{m}\bigr),\qquad\varrho(\mathcal{T})=\{b_{k}\}_{k=1}^{m}. 	
	


The descriptor records the background, tensor shape, block positions,
and block types, including their index domains. The payload contains
the numerical cores. The background is a fixed representation parameter.
Values that vary across certification runs belong to the payload.
Together the two projections determine  \mathcal{T}  and extend
componentwise to tuples and environments of tensors.








4.2. Structural Rules for Tensor Operations



We represent a block during structural evaluation by  \beta=(\tau,u) .
Here  \tau  is its structural type, and  u  is a variable that will hold
its numerical core when the generated code runs. Structural evaluation
uses this variable without reading the core.
An arrow above a symbol denotes a tuple. We first define operations
on two blocks over a common rectangular region  r . The tensor operation below constructs these regions when
operand blocks occupy different positions.




Operations on blocks. 
An operand over  r  is either a symbolic block  (\tau_{\ell},u_{\ell})  or
 \underline{d_{\ell}} , meaning the operand has its background
value throughout  r . With operator  \odot  and output background  d^{\prime} 
fixed, the block judgment is
 \vec{\beta}\xRightarrow[r]{\odot}(\beta,\kappa) , where
 \vec{\beta}=(\beta_{1},\beta_{2}). 
It produces a symbolic result block
 \beta  and recorded numerical calls  \kappa . The result  \beta=\bot 
means that no output block is needed because the region equals  d^{\prime} .
We write  \epsilon  for an empty call sequence. Fig. 6
defines the three cases.




 \displaystyle\begin{array}[]{@{}c@{\quad}c@{\quad}c@{}}\textsc{B-Identity}\hfil\hskip 9.24994pt&\textsc{B-Annihilator}\hfil\hskip 9.24994pt&\textsc{B-Compute}\\
\dfrac{\begin{gathered}\beta_{i}=(\tau_{i},u_{i})\\
\beta_{j}=\underline{d_{j}}\\
\mathsf{id}_{j}(\odot,d_{j})\end{gathered}}{\vec{\beta}\xRightarrow[r]{\odot}(\beta_{i},\epsilon)}\hfil\hskip 9.24994pt&\dfrac{\begin{gathered}\beta_{i}=(\tau_{i},u_{i})\\
\beta_{j}=\underline{d_{j}}\\
\neg\mathsf{id}_{j}(\odot,d_{j}),\hskip 9.24994pt\mathsf{ann}(\odot,d_{j})\\
d_{j}=d^{\prime}\end{gathered}}{\vec{\beta}\xRightarrow[r]{\odot}(\bot,\epsilon)}\hfil\hskip 9.24994pt&\dfrac{\begin{gathered}(\vec{\tau},\vec{u},\lambda)=\operatorname{Lift}_{r}(\vec{\beta})\\
\tau=\tau_{1}\mathbin{\odot^{\tau}}\tau_{2}\\
\kappa=\lambda;[u\leftarrow K_{\odot,\vec{\tau},\tau}(\vec{u})]\end{gathered}}{\vec{\beta}\xRightarrow[r]{\odot}((\tau,u),\kappa)}\end{array} 

Figure 6. Structural
rules for two operands over a common region  r .  \{i,j\}=\{1,2\} .
Three inference rules arranged horizontally reuse a
block under an identity, omit an annihilated result, or record
the numerical computation of a new block.


B-Identity applies when one operand is a block and the other
supplies its background value  d_{j} . If combining with this background leaves the
block unchanged, as tested by  \mathsf{id}_{j}(\odot,d_{j})  on operand side  j ,
the rule reuses the block’s type and core and emits  \epsilon .
B-Annihilator applies when the operation produces
 d_{j}  at every position regardless of the block’s entries, expressed by
 \mathsf{ann}(\odot,d_{j}) . If  d_{j}=d^{\prime} , the output background already
represents this result, so the rule returns  \bot  and emits  \epsilon .




B-Compute handles the remaining cases. Its helper
 \operatorname{Lift}_{r}  retains block
operands and replaces a background operand with a constant block,
recording its core construction in  \lambda . The rule then selects
an admissible result type  \tau=\tau_{1}\mathbin{\odot^{\tau}}\tau_{2} 
and records the numerical conversions and arithmetic in the kernel
call  K_{\odot,\vec{\tau},\tau} . The new block is  (\tau,u) , where
 u  will hold that call’s result. Fig. 7(a) gives the constraints
used to select the result type for addition and multiplication. It uses the union of supports for addition
and their intersection for multiplication. Sharing is retained where both
operands guarantee equality. The extension  \widehat{\approx}_{\ell} 
also relates positions outside  \mathcal{S}_{\ell} , which are known zeros.
Restriction to  \mathcal{S}_{\odot}  keeps only pairs in the result support.
Appendix A.2.1 explains all three rules in detail,
and Appendix A.2.2 gives the result-type selection
using the block-type order and tables.




Operations on g-BCSR tensors. 
We now define an operation  f  on
complete tensors  \vec{\mathcal{T}}=(\mathcal{T}_{1},\ldots,\mathcal{T}_{q}) .
Given their descriptors
 \vec{\pi}=\pi(\vec{\mathcal{T}}) ,
structural evaluation produces a result descriptor  \pi^{\prime}  and code
 \kappa , written  \vec{\pi}\xRightarrow{f}(\pi^{\prime},\kappa) .
For an element-wise operation  f=\odot , the two operands have common
shape  Z  and backgrounds  d_{1},d_{2} . T-Elementwise in Fig. 7
first uses  \operatorname{Refine}  to choose ordered, disjoint regions
covering their blocks. For each region  r ,  \operatorname{Align} 
describes both operands in  \vec{\beta}_{r}  using the background value when no block is defined, and records any restriction or
materialization calls in  \alpha_{r} . The block rules then produce  \beta_{r}  and
 \kappa_{r}  for each region. For each  r\in\mathcal{G}  with  \beta_{r}=(\tau_{r},u_{r}) , the
  - rev_ev_ad97eac05c39991596c47eac · wrk_1a03a7443893cfdcb41cbc2c · parsed_d4a3fbe9d14975e01eeee56e [40000, 48000):  descriptor
retains  (s_{r},\tau_{r})  and the return retains  u_{r} . The output background
is  d^{\prime}=d_{1}\odot d_{2}  when defined, and zero otherwise. The recorded
program concatenates each region’s alignment calls  \alpha_{r}  and block
calls  \kappa_{r}  in order. Alignment calls remain even when a block rule
emits  \epsilon . These choices depend only on descriptors. The recorded code computes
the numerical values when executed on the input payloads. Appendix A.2.3
defines the auxiliary functions and gives an example of the complete
operation.










	
 \displaystyle\begin{gathered}\widehat{\approx}_{\ell}=\;\approx_{\ell}\;\cup\;\bigl((\Omega\setminus\mathcal{S}_{\ell})\times(\Omega\setminus\mathcal{S}_{\ell})\bigr),\\
\mathcal{S}_{+}=\mathcal{S}_{1}\cup\mathcal{S}_{2},\\
\mathcal{S}_{\times}=\mathcal{S}_{1}\cap\mathcal{S}_{2},\\
\approx_{\odot}=(\widehat{\approx}_{1}\cap\widehat{\approx}_{2})\big|_{\mathcal{S}_{\odot}},\\
\odot\in\{+,\times\}.\end{gathered} 	
	


(a) Block-type transfer.



 \displaystyle\begin{gathered}\textsc{T-Elementwise}\\
\dfrac{\begin{gathered}\mathcal{G}=\operatorname{Refine}(\vec{\pi})\hskip 18.49988pt(\vec{\beta}_{r},\alpha_{r})=\operatorname{Align}(r,\vec{\pi})\\
\vec{\beta}_{r}\xRightarrow[r]{\odot}(\beta_{r},\kappa_{r})\hskip 9.24994pt(r\in\mathcal{G})\\
\pi^{\prime}=(d^{\prime},Z,\{(s_{r},\tau_{r})\mid r\in\mathcal{G},\ \beta_{r}=(\tau_{r},u_{r})\})\\
\kappa=\bigl(\mathop{;}_{r\in\mathcal{G}}(\alpha_{r};\kappa_{r})\bigr);[\mathbf{return}\ (u_{r})_{\beta_{r}\neq\bot}]\end{gathered}}{\vec{\pi}\xRightarrow{\odot}(\pi^{\prime},\kappa)}\end{gathered} 

(b) Operation on complete tensors.



Figure 7. The type
calculation used by B-Compute and (b) shows the tensor rule
that applies the block rules across regions.
Two panels show support and sharing calculations for
block types and an inference rule combining regional results
into a complete tensor descriptor and numerical program.


Tensor multiplication. 
For zero backgrounds, block pairs contribute when the left block’s
column range overlaps the right block’s row range. We partition their
output boxes into disjoint regions, determine
each product’s support from its operand types, and accumulate
contributions using the addition rule. Nonzero backgrounds instead require
a dense fallback. Appendix A.2.5 gives the full procedure.
Both constructions use fixed region, type-selection, and accumulation
policies.






4.3. Correctness and Composition



The structural rules separate a tensor operation into descriptor
computation and numerical calls. Correctness requires that executing
these calls and combining their result with the computed descriptor
gives the same tensor values as direct dense evaluation and the existing
g-BCSR operation. This must hold for every numerical payload compatible
with the input descriptors. We write  \operatorname{Pack}(\pi,\rho) 
for the tensor reconstructed from descriptor  \pi  and compatible payload
 \rho . Thus
 \operatorname{Pack}(\pi(\mathcal{T}),\varrho(\mathcal{T}))=\mathcal{T} .
Both reconstruction and denotation extend componentwise to tuples and
environments of tensors.




We use  f  for the operation defined by the structural rules and its dense
counterpart, distinguished by their operands, and  f_{\mathrm{gb}}  for
the existing g-BCSR operation.
We fix compatible shapes, operation
parameters, and structural policies, and use exact arithmetic. We define contracts for the semantics of procedures such as  \operatorname{Align},\operatorname{Refine},  and  \operatorname{Lift}_{r} . Numerical kernels also must terminate and compute their specified operations correctly
whenever the corresponding dense computation is defined.
Appendix A.3 states these contracts and proves the following theorem.




Theorem 4.3 (Correctness of the structural rules).


Let  f  be an operation defined by the rules of
Figs. 6 and 7 or
the multiplication construction of Appendix A.2.5.
Under the contracts above, structural evaluation of compatible operand
descriptors  \vec{\pi}  terminates with
 \vec{\pi}\xRightarrow{f}(\pi^{\prime},\kappa) , independently of payloads.
For every tensor tuple  \vec{\mathcal{T}}  with
 \pi(\vec{\mathcal{T}})=\vec{\pi}  whose dense computation is defined,
executing  \kappa(\varrho(\vec{\mathcal{T}}))  terminates with a payload
 \rho^{\prime}  compatible with  \pi^{\prime}  such that




	
 \llbracket\operatorname{Pack}(\pi^{\prime},\rho^{\prime})\rrbracket=f(\llbracket\vec{\mathcal{T}}\rrbracket)=\llbracket f_{\mathrm{gb}}(\vec{\mathcal{T}})\rrbracket. 	
	







The equality concerns tensor values. The structural rules retain
redundant blocks that the existing operation may remove, so their result
descriptor requires no numerical tests. Fig. 8(a) shows
the descriptor computation for the rule-defined operation.




Composition of tensor operations. 
To extend the theorem to a sequence, we must determine each operation’s
result descriptor and numerical calls before evaluating the operation on
its input payloads.
The following definition states these requirements using the judgment
defined in §4.2.




Definition 4.4 (Supported operations).


An operation  f  with fixed parameters and policies is supported
if, for every compatible input descriptor tuple  \vec{\pi} , structural
evaluation determines  \vec{\pi}\xRightarrow{f}(\pi^{\prime},\kappa)  in finitely
many steps without reading payloads, and the following hold for every
 \vec{\mathcal{T}}  with  \pi(\vec{\mathcal{T}})=\vec{\pi}  whose dense
computation is defined.


(i) 

Dense equivalence:  f(\vec{\mathcal{T}})  terminates and
 \llbracket f(\vec{\mathcal{T}})\rrbracket=f(\llbracket\vec{\mathcal{T}}\rrbracket) .




(ii) 

Descriptor separation:
 \pi(f(\vec{\mathcal{T}}))=\pi^{\prime} .




(iii) 

Fixed numerical calls:  \kappa  has a fixed finite sequence
of numerical calls and fixed structural index arguments. On
 \varrho(\vec{\mathcal{T}}) , it terminates with
 \varrho(f(\vec{\mathcal{T}})) .










Theorem 4.3 establishes these properties
for the rule-defined operations. Fig. 8(b) shows how they
allow structural computation to proceed through a sequence before any
numerical calls execute. Let  E_{j}  contain the inputs and first  j 
results of a fixed sequence  f_{1},\ldots,f_{N} , with each operation reading
inputs or earlier results. Starting from  \pi(E_{0}) , each structural
judgment adds the next result descriptor to the environment and records
its calls  \kappa_{j} . Condition (ii) permits later operations to use this
descriptor without computing the payload. Condition (iii) supplies the
calls to execute once the payloads are available. §5
formalizes this composition for tensor programs, including branches and
loops, and proves correctness of the generated code.








Tensor operationStructural rules \vec{\mathcal{T}}  \mathcal{T}^{\prime}  \pi(\vec{\mathcal{T}})  \pi(\mathcal{T}^{\prime})  f  \pi  \pi  f 


(a) One operation.






Compile timeRun time \pi(E_{0})  \pi(E_{1})  \cdots  \pi(E_{N-1})  \pi(E_{N})  f_{1}  f_{N}  \varrho(E_{0})  \kappa_{1}  \cdots  \kappa_{N}  \varrho(E_{N})  \vec{\pi}_{1},\pi_{1} Fixed descriptors \vec{\pi}_{N},\pi_{N} 


(b) A sequence of operations.



Figure 8. Structural
evaluation of one operation (a) and a fixed sequence (b). (a) shows the descriptor component of
 \vec{\pi}\xRightarrow{f}(\pi^{\prime},\kappa) .
(b) shows the intermediate descriptors
and calls  \kappa_{j}  generated for later numerical execution.A commuting square shows agreement of result descriptors.
A second panel separates the structural evaluation of a fixed
operation sequence from execution of its recorded numerical calls.






5. Structural Execution and Specialization



§4 separates structural and numerical computation
when the sequence of tensor operations is fixed. To apply this result
to an abstract interpreter, we must determine which operations it
executes without computing numerical values. Let  P  be a tensor program that Neuton ge
  - rev_ev_3672a58d3c2d40e982b483fd · wrk_1a03a7443893cfdcb41cbc2c · parsed_d4a3fbe9d14975e01eeee56e [48000, 56000): nerates from a ConstraintFlow specification. Numerical inputs  \mathbf{b}  contain
weights, biases, input region bounds and perturbation
radii. The architecture determines the layer sequence and the
transformer applied at each layer. Given a fixed DNN architecture, we unroll these calls and inline
them in topological order. A transformer may contain loops
that traverse the DNN and depend on computed coefficients. So, we first replace DNN
traversals that select neurons using coefficients with traversals that
select them using structural information. Then, we use the structural semantics on the transformed program to generate the numerical code.




5.1. Specializing DNN Traversals



DNN certifiers often refine a bound by traversing the network and
replacing neuron terms with bounds over other neurons. The traversal
repeats these substitutions until it reaches a stopping condition.
Backsubstitution in DeepPoly (Singh et al., 2019) and the backward bounding
pass used in CROWN-IBP (Zhang et al., 2020) follow this pattern. We consider a traversal
that selects terms with nonzero coefficients and stops when none require
further substitution. Each selection therefore depends on coefficients
computed by earlier iterations. We replace these numerical tests with
selections based on tensor descriptors and DNN connectivity.




Numerical traversal. 
Write  E=(E_{i})_{i} , where  E_{i}=d_{i}+\sum_{j}c_{i,j}n_{j}  is a bound
expression for neuron  i , and let  C=(c_{i,j})  be the coefficient tensor.
These expressions describe the rows of a tensor updated
by Neuton. Each iteration applies the replacements to all rows together.
The neuron indices below specify the entries affected by this tensor
computation. They do not introduce a separate execution for each neuron.
The function  g(n,c)  replaces the term  cn . The priority
 \mathit{pri}  orders substitutions, and  \mathit{stop}  identifies
neurons requiring no further substitution. A traversal direction selects
which network edges to follow. In ConstraintFlow, these four components specify
the traverse construct. A term is active when its coefficient is nonzero
and its neuron has not reached the stopping condition, giving
 A_{i}(E)=\{j:c_{i,j}\neq 0\land\neg\mathit{stop}(n_{j})\} .
The loop selects the highest priority among all active terms. For
nonempty  \bigcup_{i}A_{i}(E) , let
 p(E)=\max_{j\in\bigcup_{i}A_{i}(E)}\mathit{pri}(n_{j})  and
 \Sigma_{i}(E)=\{j\in A_{i}(E):\mathit{pri}(n_{j})=p(E)\} .
One iteration computes
 E^{\prime}_{i}=d_{i}+\sum_{j\notin\Sigma_{i}(E)}c_{i,j}n_{j}+\sum_{j\in\Sigma_{i}(E)}g(n_{j},c_{i,j}) .
The loop ends when all active sets are empty. We require
 \mathit{pri}  and  \mathit{stop}  to depend only on structure.
Any numerical choices within  g , such as
selecting lower or upper bounds by coefficient sign, remain at runtime.
We also require the following replacement conditions.




Definition 5.1 (Replacement conditions).


A replacement  g  is zero-preserving if  g(n,0)=0  for every
neuron  n . It follows the DNN if every nonstopped neuron  n_{j} 
mentioned by  g(n,c)  is reachable from  n  in the traversal direction
by a nonempty path whose intermediate neurons are unstopped and have
priority strictly greater than  \mathit{pri}(n_{j}) .






Structural traversal. 
Assume these conditions and a finite acyclic network. The structural
traversal maintains a set  B  of neuron positions to visit. It selects
the highest-priority positions and replaces them with their neighbors. Let
 \mathcal{U}=\{j:\neg\mathit{stop}(n_{j})\}  and let  \mathrm{nbr}(J) 
be the neighbors of  J  in the traversal direction. Initialize
 B^{0}=\mathcal{U}\cap\mathrm{cols}(\pi(C)) , where  \mathrm{cols} 
contains all columns covered by stored blocks, or all columns when the
background is nonzero. For nonempty  B^{m} , select and update




(2)	
	
 \displaystyle\Sigma^{m} 	
 \displaystyle=\{j\in B^{m}:\mathit{pri}(n_{j})=\max_{k\in B^{m}}\mathit{pri}(n_{k})\}, 	
	


(3)	
	
 \displaystyle B^{m+1} 	
 \displaystyle=(B^{m}\setminus\Sigma^{m})\cup(\mathrm{nbr}(\Sigma^{m})\cap\mathcal{U}). 	
	


We apply the numerical traversal’s update with  \Sigma^{m}  in place of
each  \Sigma_{i}(E)  and stop when  B  is empty. The traversal therefore
selects substitutions without computing coefficients. A stored bound
may skip layers, so an active term need not yet belong to  B . However,
it remains reachable from  B  through unstopped positions of higher
priority. This ordering ensures that whenever a structural iteration
selects a nonzero coefficient, it selects exactly the original loop’s
maximum-priority active terms. The additional substitutions all have
coefficient zero and leave the expression unchanged.
Appendix B.3 proves that the traversal covers the active
terms, preserves the bound expressions, and terminates.




Let  \sigma  collect the fixed interpreter and architecture, input and
batch shapes, element type, and structural constants and policies.
Combining the fixed layer sequence with the structural traversals gives
 P_{s}=\operatorname{Structuralize}(P,\sigma) . Its tensor operations retain
redundant blocks so that numerical tests do not change their descriptors.
These transformations preserve tensor values and bound expressions.
The original program  P  observes tensors through their dense values,
so  \llbracket P_{s}(\mathbf{b})\rrbracket=\llbracket P(\mathbf{b})\rrbracket  when both executions are
defined. The program  P_{s}  still contains traversal loops, but their
selection and stopping decisions now depend on structural information.
The remaining code consists of finite sequences of tensor operations,
assignments, and conditionals. Structural execution will evaluate these
loops while generating the code for their numerical computations.






5.2. Generating Specialized Code by Structural Execution



We now specialize the transformed program  P_{s}  from §5.1
to the fixed inputs  \sigma . We first consider programs whose remaining
control depends only on structural information. Numerical decisions
that remain in program control are handled by specializing the regions
they invoke, as discussed below. The complete specialization is written
 (P,\sigma)\leadsto G_{\sigma} , where  G_{\sigma}  is executable tensor
code. Each certification run supplies numerical inputs  \mathbf{b}  to
this code to compute its bounds. We define structural execution using
big-step rules for expressions and statements, following the tensor
execution semantics of Neuton (Singh et al., 2026). This is partial
evaluation (Jones et al., 1993), with structural computations evaluated during
specialization and numerical computations recorded for later execution.




Structural environment. 
We distinguish tensor variables  x  from structural variables  z .
The environment  \Gamma  maps each tensor variable to its descriptor and
each structural variable to its known value. These values include layer
indices and the sets maintained by structural traversals. The fixed
inputs determine the initial environment  \Gamma_{0}(\sigma) . A structural
expression  a  reads known values or descriptor fields from  \Gamma .
Its value, written  \llbracket a\rrbracket_{\Gamma} , must agree with the corresponding
computation in  P_{s}  for every compatible numerical input. Such
expressions determine operation parameters, update traversal variables,
and evaluate guards. Numerical decisions within tensor operations,
such as selecting bounds by coefficient sign, remain in the generated
code.




Definition 5.2 (Descriptor-determined program).


A program is descriptor-determined if its structural environment
determines all guards, structural assignments, and tensor-operation
parameters at every reached statement, independently of numerical payloads.






Tensor expressions. 
We first define specialization of a tensor expression  i_{e} . It reads
 \Gamma  and produces a result descriptor  \pi  and an expression
 i_{e}^{\prime}  that computes the result’s payl

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-1：文献比较评审发生技术错误，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-3：比较证据不足，尚不能作出新颖性判断。
- NP-3：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_b16d05e6e267ac24c5e91803: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 2 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-3：已记录检索执行：arxiv 成功 9 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- 部分单卡核验已保存，但查新点汇总未完成；局部核验不能替代最终裁定。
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

- card_b16d05e6e267ac24c5e91803：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- HierLight-YOLO: A Hierarchical and Lightweight Object Detection Network for UAV Photography：[https://arxiv.org/pdf/2509.22365](https://arxiv.org/pdf/2509.22365)
- Group-Shared Low-Rank Approximation for Mobile-Efficient Pointwise Convolutions in Large-Kernel CNNs：[https://arxiv.org/pdf/2608.26069](https://arxiv.org/pdf/2608.26069)
- DIR-BHRNet: A Lightweight Network for Real-time Vision-based Multi-person Pose Estimation on Smartphones：[https://arxiv.org/pdf/2407.13777](https://arxiv.org/pdf/2407.13777)
- CNNs in the Air via Reconfigurable Intelligent Surfaces：[https://arxiv.org/pdf/2510.25389](https://arxiv.org/pdf/2510.25389)
- Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation：[https://arxiv.org/pdf/2104.09648](https://arxiv.org/pdf/2104.09648)
- PROM: Prioritize Reduction of Multiplications Over Lower Bit-Widths for Efficient CNNs：[https://arxiv.org/pdf/2505.03254](https://arxiv.org/pdf/2505.03254)
- MobileNetV2: Inverted Residuals and Linear Bottlenecks：[https://arxiv.org/pdf/1801.04381](https://arxiv.org/pdf/1801.04381)
- EDEA: Efficient Dual-Engine Accelerator for Depthwise Separable Convolution with Direct Data Transfer：[https://arxiv.org/pdf/2503.11707](https://arxiv.org/pdf/2503.11707)
- Fast and Scalable Abstract Interpretation for Deep Neural Networks：[https://arxiv.org/pdf/2611.33259](https://arxiv.org/pdf/2611.33259)
- LATTICE: Constraint-Directed Scheduling, Memory Planning, and Pipeline Refinement for NPUs：[https://arxiv.org/pdf/2607.17422](https://arxiv.org/pdf/2607.17422)
- Memory Planning for Deep Neural Networks：[https://arxiv.org/pdf/2203.00448](https://arxiv.org/pdf/2203.00448)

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
| 任务读取、构建及补正审计 | research-runs/NP-3/T-1/attempt-1.json | [查看文件](<../research-runs/NP-3/T-1/attempt-1.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-R2-COUNT-1/attempt-2.json | [查看文件](<../research-runs/NP-3/T-R2-COUNT-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-R2-QUERY-1/attempt-2.json | [查看文件](<../research-runs/NP-3/T-R2-QUERY-1/attempt-2.json>) |

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
