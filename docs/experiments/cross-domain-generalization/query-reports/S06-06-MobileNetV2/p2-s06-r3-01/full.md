# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | MobileNetV2: Inverted Residuals and Linear Bottlenecks |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T09:32:18+00:00 |
| 材料所属时间 | 2026-11-30T08:32:53+00:00 至 2026-11-30T09:32:18+00:00 |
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

- 提出倒置残差与线性瓶颈模块：将低维瓶颈表示先扩展至高维，经轻量级深度卷积处理后再线性投影回低维，并在薄瓶颈层之间设置捷径连接。
- 提出在窄瓶颈层中移除非线性变换的设计，以避免低维表示中的信息损失；非线性处理保留在扩展后的高维中间表示上。
- 提出面向瓶颈残差块的分块推理方法：将逐通道的内部变换按通道拆分，逐块计算并累加输出，使推理时仅需保留一个较小的中间表示块。
- 提出移动友好的目标检测框架 SSDLite：将 SSD 预测层中的常规卷积替换为深度可分离卷积，以降低检测模型的计算量和参数量。
- 提出移动语义分割方案 Mobile DeepLabv3，通过简化 DeepLabv3 构建适用于移动设备的语义分割模型。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p2-s06-r3-01 |
| 输入来源 | mineru |
| 页数 | 14 |
| 参考文献数量 | 51 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出倒置残差与线性瓶颈模块：将低维瓶颈表示先扩展至高维，经轻量级深度卷积处理后再线性投影回低维，并在薄瓶颈层之间设置捷径连接。 | We propose an inverted residual with linear bottleneck module: a low-dimensional bottleneck representation is expanded to a higher dimension, processed by lightweight depthwise convolution, and linearly projected back to a low dimension, with shortcut connections between thin bottleneck layers. |
| NP-2 | 提出在窄瓶颈层中移除非线性变换的设计，以避免低维表示中的信息损失；非线性处理保留在扩展后的高维中间表示上。 | We propose removing nonlinearities from narrow bottleneck layers to avoid information loss in low-dimensional representations, while retaining nonlinear processing on the expanded high-dimensional intermediate representation. |
| NP-3 | 提出面向瓶颈残差块的分块推理方法：将逐通道的内部变换按通道拆分，逐块计算并累加输出，使推理时仅需保留一个较小的中间表示块。 | We propose a chunked inference method for bottleneck residual blocks: split the per-channel inner transformation across channels, compute each chunk and accumulate the outputs, so that inference needs to retain only a smaller intermediate block at a time. |
| NP-4 | 提出移动友好的目标检测框架 SSDLite：将 SSD 预测层中的常规卷积替换为深度可分离卷积，以降低检测模型的计算量和参数量。 | We introduce SSDLite, a mobile-friendly object detection framework that replaces regular convolutions in SSD prediction layers with depthwise separable convolutions to reduce computation and parameter count. |
| NP-5 | 提出移动语义分割方案 Mobile DeepLabv3，通过简化 DeepLabv3 构建适用于移动设备的语义分割模型。 | We propose Mobile DeepLabv3, a mobile semantic segmentation approach built from a reduced form of DeepLabv3. |

最终落盘查新点：5 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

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
  - `(all:"inverted residual" OR all:"linear bottleneck") AND (all:"depthwise separable convolution" OR all:"pointwise convolution")`（arxiv；有命中）
  - `(all:"inverted residual" OR all:"linear bottleneck") AND (all:"depthwise separable convolution" OR all:"pointwise convolution") AND all:"MobileNetV2"`（arxiv；有命中）
  - `(all:"depthwise convolution" OR all:"depthwise separable convolution") AND (all:"channel expansion" OR all:"pointwise convolution")`（arxiv；执行失败）
- **NP-2**
  - `(all:"linear bottleneck" OR all:"linear bottlenecks") AND (all:"inverted residual" OR all:"bottleneck layer")`（arxiv；有命中）
  - `(all:"linear bottleneck" OR all:"linear bottlenecks") AND (all:"inverted residual" OR all:"bottleneck layer") AND (all:"activation function" OR all:"nonlinear activation")`（arxiv；执行失败）
- **NP-3**
  - `(all:"bottleneck residual block" OR all:"inverted residual block") AND (all:"channel chunking" OR all:"channel partitioning")`（arxiv；零命中）
  - `(all:"depthwise convolution" OR all:"channel-wise convolution") AND (all:"channel partitioning" OR all:"channel-wise processing")`（arxiv；零命中）
  - `(all:"activation memory" OR all:"peak memory") AND (all:"inference optimization" OR all:"memory-efficient inference")`（arxiv；有命中）
  - `(all:"activation memory" OR all:"peak memory") AND (all:"inference optimization" OR all:"memory-efficient inference") AND (all:"operator fusion" OR all:"layer fusion")`（arxiv；执行失败）
  - `(all:"bottleneck residual block" OR all:"inverted residual block") AND (all:"channel chunking" OR all:"channel partitioning")`（arxiv；零命中）
  - `(all:"depthwise separable convolution" OR all:"depthwise convolution") AND (all:"channel-wise processing" OR all:"channel partitioning")`（arxiv；零命中）
  - `(all:"memory-efficient inference" OR all:"inference memory optimization") AND (all:"activation recomputation" OR all:"operator fusion")`（arxiv；零命中）
- **NP-4**
  - `(all:"SSD" OR all:"Single Shot MultiBox Detector") AND (all:"depthwise separable convolution" OR all:"depthwise separable convolutions")`（arxiv；有命中）
  - `(all:"SSD" OR all:"Single Shot MultiBox Detector") AND (all:"depthwise separable convolution" OR all:"depthwise separable convolutions") AND (all:"prediction layer" OR all:"detection head")`（arxiv；执行失败）
  - `(all:"Single Shot MultiBox Detector" OR all:"SSD") AND (all:"depthwise separable convolution" OR all:"depthwise separable convolutions")`（arxiv；有命中）
  - `(all:"Single Shot MultiBox Detector" OR all:"SSD") AND (all:"depthwise separable convolution" OR all:"depthwise separable convolutions") AND (all:"prediction layer" OR all:"prediction layers" OR all:"detection head")`（arxiv；零命中）
  - `(all:"depthwise separable convolution" OR all:"depthwise separable convolutions") AND (all:"pointwise convolution" OR all:"1×1 convolution")`（arxiv；部分成功）
  - `(all:"Single Shot MultiBox Detector" OR all:"SSD") AND (all:"MobileNet" OR all:"mobile network")`（arxiv；执行失败）
- **NP-5**
  - `(all:"MobileNet" OR all:"MobileNetV2") AND (all:"DeepLabv3" OR all:"semantic segmentation")`（arxiv；执行失败）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-R2-SEMANTIC-1 | feature_supplement | 2 | 因 Reviewer 指出语义证据缺口，补充核实相关文献是否针对瓶颈残差块披露内部变换的通道分块对象与计算流程、各块变换结果是否逐项累加，以及是否利用内部非线性和深度卷积的逐通道性质避免物化完整高维中间张量；同时核对是否有单篇文献披露这些特征的完整组合。此前尝试主要覆盖一般推理内存优化、低秩 FFN 分块或其他缓存机制，未确认目标瓶颈残差块及其逐通道机制；本任务聚焦这些具体缺失关系。 |
| NP-4 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-4 | T-R2-SEMANTIC-1 | feature_supplement | 2 | 因 Reviewer 指出语义证据缺口，补充核实相关文献是否明确说明 SSD 预测层中被替换的常规卷积位置，以及以深度卷积后接 1×1 投影构成的深度可分离卷积替换该层的结构；并核对该预测层设计是否用于 MobileNet 等移动网络、计算成本和参数量变化是否归因于该设计，以及是否有单篇文献披露上述特征的完整组合。此前材料虽涉及 SSD、深度可分离卷积和 MobileNet，但未确认预测层级替换及效果归因；本任务针对这些具体关系补足证据。 |
| NP-5 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |

### 5.5 元数据核验来源

arxiv、Crossref、DataCite、DOI.org

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 2 轮检索计划，生成 24 张原始证据卡；Validator 通过 17 张，报告采用 16 张，拒绝 7 张。

### 6.2 相关文献

### card_364239df86ecb5b50190103d · AsymmNet: Towards ultralight convolution neural networks using asymmetrical bottlenecks

- 查新点：NP-1
- 主要贡献：提出非对称瓶颈设计：调整倒置残差块中第一个逐点卷积的维度，通过特征复用丰富信息流，并将节省的计算量转移至第二个逐点卷积；该模块可替换现有 CNN 块，并用于构建 AsymmNet。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - AsymmNet: Towards ultralight convolution neural networks using asymmetrical bottlenecks：https://arxiv.org/pdf/2104.07770
    - 引文：Deep convolutional neural networks (CNN) have achieved astonishing results in a large variety of applications. However, using these models on mobile or embedded devices is difficult due to the limited memory and computation resources. Recently, the inverted residual block becomes the dominating solution for the architecture design of compact CNNs. In this work, we comprehensively investigated the existing design concepts, rethink the functional characteristics of two pointwise convolutions in the inverted residuals. We propose a novel design, called asymmetrical bottlenecks. Precisely, we adjust the first pointwise convolution dimension, enrich the information flow by feature reuse, and migrate saved computations to the second pointwise convolution. By doing so we can further improve the
    - 位置：artifact abs_ce54620371f29bf7e00dc988 chars:0-798
  - AsymmNet: Towards ultralight convolution neural networks using asymmetrical bottlenecks：https://arxiv.org/pdf/2104.07770
    - 引文：accuracy without increasing the computation overhead. The asymmetrical bottlenecks can be adopted as a drop-in replacement for the existing CNN blocks. We can thus create AsymmNet by easily stack those blocks according to proper depth and width conditions. Extensive experiments demonstrate that our proposed block design is more beneficial than the original inverted residual bottlenecks for mobile networks, especially useful for those ultralight CNNs within the regime of <220M MAdds. Code is available at https://github.com/Spark001/AsymmNet
    - 位置：artifact abs_ce54620371f29bf7e00dc988 chars:799-1344

### card_0b06cd4b79588cbbbc5369f6 · Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation

- 查新点：NP-1
- 主要贡献：将可逆层与 U-Net 及 MobileNetV2 风格的 MBConv 结合，用于脑肿瘤 3D 分割，以降低训练激活内存并支持更大体积或更复杂的模型；文中也说明了 MBConv 的倒置瓶颈结构。
- 相关性：0.94
- 置信度：0.98
- 来源：
  - Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation：10.1007/978-3-030-72087-2_34
    - 引文：The second important feature of the MBConvBlock is the inverted residual with linear bottleneck block. In a conventional bottleneck block found in residual architectures such as ResNet-50 [9], the input to the block has a large number of channels and undergoes dimensionality reduction from convolutional layers with reduced number of channels before the final convolutional layer restores the original dimensionality. In an inverted residual block, the input has low dimensionality but the first convolutional layer consists of a pointwise convolution that results in expansion to a higher number of channels where the increase in dimensionality is given by a parameter called the expand ratio. This is followed by a depthwise separable convolution with the depthwise convolution occurring in the
    - 位置：artifact parsed_3b6789b1f0f9069b2c06a4dc chars:12628-13425
  - Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation：10.1007/978-3-030-72087-2_34
    - 引文：high dimensional space and the subsequent pointwise convolution projecting back into the lower dimensional space. This inverted bottleneck results in fewer number of parameters than a standard bottleneck block but also reduces the representational capacity of the network. To compensate for this, the nonlinear ReLU activation after the final convolutional layer is eliminated which was shown to improve accuracy in [16].
    - 位置：artifact parsed_3b6789b1f0f9069b2c06a4dc chars:13426-13847
  - Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation：10.1007/978-3-030-72087-2_34
    - 引文：We propose combining memory saving techniques with traditional U-Net architectures to increase the complexity of the models on the Brain Tumor Segmentation (BraTS) challenge. The BraTS challenge consists of a 3D segmentation of a 240x240x155x4 input image into a set of tumor classes. Because of the large volume and need for 3D convolutional layers, this task is very memory intensive. To address this, prior approaches use smaller cropped images while constraining the model's depth and width. Our 3D U-Net uses a reversible version of the mobile inverted bottleneck block defined in MobileNetV2, MnasNet and the more recent EfficientNet architectures to save activation memory during training. Using reversible layers enables the model to recompute input activations given the outputs of that
    - 位置：artifact abs_7d5281042d80d6b55b37df9f chars:0-795

### card_95382af092405c1e301ccb4d · OnDev-LCT: On-Device Lightweight Convolutional Transformers towards federated learning

- 查新点：NP-1
- 主要贡献：提出面向设备端视觉任务和联邦学习的轻量级卷积 Transformer（OnDev-LCT），利用 LCT tokenizer 中的深度可分离卷积残差线性瓶颈块提取局部特征，并由编码器中的多头自注意力捕获全局图像表示。
- 相关性：0.78
- 置信度：0.90
- 来源：
  - OnDev-LCT: On-Device Lightweight Convolutional Transformers towards federated learning：10.1016/j.neunet.2023.11.044
    - 引文：between model size, computational efficiency, and the ability to adapt to the diverse and non-IID data distributions encountered in FL. To address these challenges, we propose OnDev-LCT: Lightweight Convolutional Transformers for On-Device vision tasks with limited training data and resources. Our models incorporate image-specific inductive biases through the LCT tokenizer by leveraging efficient depthwise separable convolutions in residual linear bottleneck blocks to extract local features, while the multi-head self-attention (MHSA) mechanism in the LCT encoder implicitly facilitates capturing global representations of images. Extensive experiments on benchmark image datasets indicate that our models outperform existing lightweight vision models while having fewer parameters and lower
    - 位置：artifact abs_04afb8a998b016c4245f00e0 chars:793-1589

### card_089e90547c0bf3eef11519be · A Two-Stage Efficient 3-D CNN Framework for EEG Based Emotion Recognition

- 查新点：NP-1
- 主要贡献：提出用于 EEG 情绪识别的两阶段高效框架：第一阶段构建采用倒置残差块和深度可分离卷积的 EEGNet 模型，第二阶段将模型二值化以进一步压缩并便于边缘部署。
- 相关性：0.72
- 置信度：0.95
- 来源：
  - A Two-Stage Efficient 3-D CNN Framework for EEG Based Emotion Recognition：https://arxiv.org/pdf/2208.00883
    - 引文：This paper proposes a novel two-stage framework for emotion recognition using EEG data that outperforms state-of-the-art models while keeping the model size small and computationally efficient. The framework consists of two stages; the first stage involves constructing efficient models named EEGNet, which is inspired by the state-of-the-art efficient architecture and employs inverted-residual blocks that contain depthwise separable convolutional layers. The EEGNet models on both valence and arousal labels achieve the average classification accuracy of 90%, 96.6%, and 99.5% with only 6.4k, 14k, and 25k parameters, respectively. In terms of accuracy and storage cost, these models outperform the previous state-of-the-art result by up to 9%. In the second stage, we binarize these models to
    - 位置：artifact abs_d639ab20ef0007de4cf53064 chars:0-796
  - A Two-Stage Efficient 3-D CNN Framework for EEG Based Emotion Recognition：https://arxiv.org/pdf/2208.00883
    - 引文：further compress them and deploy them easily on edge devices. Binary Neural Networks (BNNs) typically degrade model accuracy. We improve the EEGNet binarized models in this paper by introducing three novel methods and achieving a 20\% improvement over the baseline binary models. The proposed binarized EEGNet models achieve accuracies of 81%, 95%, and 99% with storage costs of 0.11Mbits, 0.28Mbits, and 0.46Mbits, respectively. Those models help deploy a precise human emotion recognition system on the edge environment.
    - 位置：artifact abs_d639ab20ef0007de4cf53064 chars:797-1319

### card_c563906bff3777bc5389439e · FaSTExt: Fast and Small Text Extractor

- 查新点：NP-1
- 主要贡献：提出一种小型且较精确的文本提取方法，采用全卷积网络在多个尺度预测像素是否属于文字、文字几何信息及其与同尺度和跨尺度邻居的关系；通过深度可分离卷积、线性瓶颈和倒置残差降低模型复杂度。
- 相关性：0.82
- 置信度：0.90
- 来源：
  - FaSTExt: Fast and Small Text Extractor：10.1109/ICDARW.2019.30064
    - 引文：Text detection in natural images is a challenging but necessary task for many applications. Existing approaches utilize large deep convolutional neural networks making it difficult to use them in real-world tasks. We propose a small yet relatively precise text extraction method. The basic component of it is a convolutional neural network which works in a fully-convolutional manner and produces results at multiple scales. Each scale output predicts whether a pixel is a part of some word, its geometry, and its relation to neighbors at the same scale and between scales. The key factor of reducing the complexity of the model was the utilization of depthwise separable convolution, linear bottlenecks, and inverted residuals. Experiments on public datasets show that the proposed network can
    - 位置：artifact abs_94ad1904961177980b41c9cc chars:0-794

### card_07df92e13317eb7c83ddc16d · Rethinking Bottleneck Structure for Efficient Mobile Network Design

- 查新点：NP-2
- 主要贡献：提出沙漏块（sandglass block）及 MobileNeXt：将残差捷径连接到高维表示，并把深度卷积置于残差路径两端的高维空间，以缓解信息损失和梯度传播问题，同时提升轻量移动网络的表现与效率。
- 相关性：0.91
- 置信度：0.98
- 来源：
  - Rethinking Bottleneck Structure for Efficient Mobile Network Design：https://arxiv.org/pdf/2007.02269
    - 引文：Motivated by the above questions, we present and evaluate a new bottleneck design, termed the sandglass block.<br>Unlike the inverted residual block that builds shortcuts between linear bottlenecks, our sandglass block puts shortcut connections between linear high-dimensional representations, as shown in Figure 2(c).<br>Such structure preserves more information delivered<br>between blocks compared to the inverted residual block and propagates more gradients backward to better optimize network training because of the high-dimensional residuals [32].<br>Furthermore, to learn more expressive spatial representation,<br>instead of putting the spatial convolutions in the bottleneck with compressed channels,<br>we propose to apply them in the expanded high dimensional feature space,<br>which we find is an effective
    - 位置：artifact parsed_be6240b2bf80b9d4742f1daf chars:5091-5889
  - Rethinking Bottleneck Structure for Efficient Mobile Network Design：https://arxiv.org/pdf/2007.02269
    - 引文：Activation layers<br>It has been demonstrated in [31] that using linear bottlenecks can help prevent the feature values from being zeroed and hence reduce information loss.<br>Following this suggestion, we do not add any activation layer<br>after the reduction layer (the first pointwise convolutional layer).<br>It should also be noted that though the output of our<br>building block is high-dimensional, we empirically find<br>adding an activation layer after the last convolution can<br>negatively influence the classification performance.<br>Therefore, activation layers are only added after the first<br>depthwise convolutional layer and the last pointwise convolutional layer.<br>We will give more explanations in our experiments on this.
    - 位置：artifact parsed_be6240b2bf80b9d4742f1daf chars:21655-22369

### card_c14f05cdb77d6eb150306e22 · How far can we go without convolution: Improving fully-connected networks

- 查新点：NP-2
- 主要贡献：提出并评估全连接网络中的线性瓶颈层，并结合无隐藏单元偏置的自编码器无监督预训练，以改善梯度流、减少稀疏性并提升性能；文中还讨论线性层对参数量的影响。
- 相关性：0.88
- 置信度：0.96
- 来源：
  - How far can we go without convolution: Improving fully-connected networks：https://arxiv.org/pdf/1511.02580
    - 引文：This view of sparsity motivates us to revisit a simple, but as we shall show surprisingly<br>effective, approach to retaining the benefits of sparsity without preventing gradient-flow.<br>The idea is to inter-leave linear, low-dimensional layers with the sparse,<br>high-dimensional layers containing ReLU or sigmoid activations.<br>We show that this approach outperforms equivalent PReLU and Maxout networks on the fully supervised, permutation invariant CIFAR-10 task.
    - 位置：artifact parsed_ceef0df58d707f2704820406 chars:4786-5244
  - How far can we go without convolution: Improving fully-connected networks：https://arxiv.org/pdf/1511.02580
    - 引文：We propose ways to improve the performance of fully connected networks. We found that two approaches in particular have a strong effect on performance: linear bottleneck layers and unsupervised pre-training using autoencoders without hidden unit biases. We show how both approaches can be related to improving gradient flow and reducing sparsity in the network. We show that a fully connected network can yield approximately 70% classification accuracy on the permutation-invariant CIFAR-10 task, which is much higher than the current state-of-the-art. By adding deformations to the training data, the fully connected network achieves 78% accuracy, which is just 10% short of a decent convolutional network.
    - 位置：artifact abs_43260ba67044fb9825e5b008 chars:0-707
  - How far can we go without convolution: Improving fully-connected networks：https://arxiv.org/pdf/1511.02580
    - 引文：Besides helping with back propagation, it is important to note that linear layers also reduce the total number of parameters.<br>Suppose a linear layer with  L  units is inserted between two nonlinear layers with  N  units each. The total number of parameters would become  2NL+L+N . This is much less than the number of parameters that would result from directly connecting the two nonlinear layer, which would amount to  N^{2}+N  parameters.<br>Convolutional network also reduces the number of parameters by convolution kernels. Note that for any trained convolutional network, we can always find a fully connected network with the same accuracy by expanding the convolutional kernels.
    - 位置：artifact parsed_ceef0df58d707f2704820406 chars:14976-15657

### card_5aea8478b7161ede76740b30 · A note on Linear Bottleneck networks and their Transition to Multilinearity

- 查新点：NP-2
- 主要贡献：分析线性瓶颈网络在非瓶颈层宽度趋于无穷时的参数函数形式：一个瓶颈对应双线性函数，含 B−1 个瓶颈时转为 B 次多线性函数，且次数取决于瓶颈数量而非网络总深度。
- 相关性：0.48
- 置信度：0.98
- 来源：
  - A note on Linear Bottleneck networks and their Transition to Multilinearity：https://arxiv.org/pdf/2206.15058
    - 引文：Randomly initialized wide neural networks transition to linear functions of weights as the width grows, in a ball of radius  O(1)  around initialization. A necessary condition for this result is that all layers of the network are wide enough, i.e., all widths tend to infinity. However, the transition to linearity breaks down when this infinite width assumption is violated. In this work we show that linear networks with a bottleneck layer learn bilinear functions of the weights, in a ball of radius  O(1)  around initialization. In general, for  B-1  bottleneck layers, the network is a degree  B  multilinear function of weights. Importantly, the degree only depends on the number of bottlenecks and not the total depth of the network.
    - 位置：artifact parsed_b0bc43f64c1f75e8da31fd5e chars:145-885

### card_085a322a8703ae934481b785 · Low-Rank Learning by Design: the Role of Network Architecture and Activation Linearity in Gradient Rank Collapse

- 查新点：NP-2
- 主要贡献：研究深度神经网络中的梯度秩，理论分析全连接、循环和卷积网络的梯度秩界，并从理论与实证角度考察激活函数线性、瓶颈层、卷积步幅和序列截断等设计选择对梯度秩界的影响。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - Low-Rank Learning by Design: the Role of Network Architecture and Activation Linearity in Gradient Rank Collapse：https://arxiv.org/pdf/2402.06751
    - 引文：under-explored. In this paper, we conduct a comprehensive study of gradient rank in DNNs, examining how architectural choices and structure of the data effect gradient rank bounds. Our theoretical analysis provides these bounds for training fully-connected, recurrent, and convolutional neural networks. We also demonstrate, both theoretically and empirically, how design choices like activation function linearity, bottleneck layer introduction, convolutional stride, and sequence truncation influence these bounds. Our findings not only contribute to the understanding of learning dynamics in DNNs, but also provide practical guidance for deep learning engineers to make informed design decisions.
    - 位置：artifact abs_58a848bb2f8fcfd605d5e762 chars:791-1490

### card_34580c635df26c3292faef0c · FluidML: Fast and Memory Efficient Inference Optimization

- 查新点：NP-3
- 主要贡献：FluidML提出通用的推理运行时内存管理与优化框架，联合优化计算图中的算子内存布局与执行安排，并通过内存分配策略降低推理峰值内存，同时改善执行效率。
- 相关性：0.76
- 置信度：0.96
- 来源：
  - FluidML: Fast and Memory Efficient Inference Optimization：https://arxiv.org/pdf/2411.09242
    - 引文：In this paper, we present FluidML, a generic memory management and optimization framework that can flexibly transform the execution blueprint to achieve faster and more memory-efficient inference. Specifically, FluidML 1) jointly optimizes the operator memory layout throughout the entire graph, 2) speeds up both operator and end-to-end graph execution by producing a memory access-friendly execution blueprint, 3) reduces peak memory usage by carefully allocating resources according to the optimized runtime, 4) provides a VM to collect real-world data and helps the compiler to find the best schedule.
    - 位置：artifact parsed_6f547946045b6c4e576610be chars:3629-4234
  - FluidML: Fast and Memory Efficient Inference Optimization：https://arxiv.org/pdf/2411.09242
    - 引文：FluidML leverages a Greedy-by-Size strategy to solve this problem as shown in Figure 3. At the beginning, we sort all tensors by size in a queue. Then, we take the tensor with the most significant size from the queue every time, try to find the most suitable slot in the current memory space, and allocate it for the tensor. If no slot can hold the tensor, we will increase our current memory space until the free slot at the end is large enough to hold the tensor. Figure 3 shows that the peak memory usage is less than the naive allocation. More algorithm details are in the pseudo-code Alg. 4.
    - 位置：artifact parsed_6f547946045b6c4e576610be chars:21475-22071

### card_0ab918d8f6e208a4ece99ee1 · Accelerating Suffix Jailbreak attacks with Prefix-Shared KV-cache

- 查新点：NP-3
- 主要贡献：提出 Prefix-Shared KV Cache（PSKV），针对后缀越狱生成，通过共享候选提示中重复的前缀 KV cache 减少冗余推理，并支持更积极的批处理。
- 相关性：0.68
- 置信度：0.98
- 来源：
  - Accelerating Suffix Jailbreak attacks with Prefix-Shared KV-cache：https://arxiv.org/pdf/2603.13420
    - 引文：Suffix jailbreak attacks serve as a systematic method for red-teaming Large Language Models (LLMs) but suffer from prohibitive computational costs, as a large number of candidate suffixes need to be evaluated before identifying a jailbreak suffix. This paper presents Prefix-Shared KV Cache (PSKV), a plug-and-play inference optimization technique tailored for jailbreak suffix generation. Our method is motivated by a key observation that when performing suffix jailbreaking, while a large number of candidate prompts need to be evaluated, they share the same targeted harmful instruction as the prefix. Therefore, instead of performing redundant inference on the duplicated prefix, PSKV maintains a single KV cache for this prefix and shares it with every candidate prompt, enabling the parallel
    - 位置：artifact abs_bf46a70b6b970f339199dec4 chars:0-797
  - Accelerating Suffix Jailbreak attacks with Prefix-Shared KV-cache：https://arxiv.org/pdf/2603.13420
    - 引文：inference of diverse suffixes with minimal memory overhead. This design enables more aggressive batching strategies that would otherwise be limited by memory constraints. Extensive experiments on six widely used suffix attacks across five widely deployed LLMs demonstrate that PSKV reduces inference time by 40\% and peak memory usage by 50\%, while maintaining the original Attack Success Rate (ASR). The code has been submitted and will be released publicly.
    - 位置：artifact abs_bf46a70b6b970f339199dec4 chars:798-1258

### card_8abaa5f5f8710c2f18a5538c · Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN

- 查新点：NP-4
- 主要贡献：提出面向边缘设备实时监控的人体检测轻量级 CNN（L-CNN），结合深度可分离卷积、针对人体检测缩减网络滤波器，并采用 SSD 检测架构；在 Raspberry Pi 3 上实现原型并以真实监控视频评估。
- 相关性：0.84
- 置信度：0.95
- 来源：
  - Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN：https://arxiv.org/pdf/1805.00330
    - 引文：In this work, the L-CNN is proposed to fit in the edge computing devices. The first step of the L-CNN is employing the Depthwise Separable Convolution  [14] to reduce the computational cost of the CNN itself, without much sacrificing the accuracy of the whole network. Also, the network is specialized for human detection to reduce the unnecessary huge filter numbers in each layer. Secondly, because the main goal here is to have the surveillance system that can protect humans, the light weighted architecture with the best performance is chosen. The accurate position of the pedestrian is needed to make decisions based on their movement. Thus, state of the art SSD architecture is fused to CNN architecture have fast and reliable results for object detection.
    - 位置：artifact parsed_390ba6cab387133ceb7a8046 chars:10939-11702
  - Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN：https://arxiv.org/pdf/1805.00330
    - 引文：A prototype of the L-CNN algorithm has been implemented on a Raspberry PI node as the edge device and tested using real-world surveillance videos; and
    - 位置：artifact parsed_390ba6cab387133ceb7a8046 chars:5702-5852
  - Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN：https://arxiv.org/pdf/1805.00330
    - 引文：Figure 1 compares the depthwise separable convolution and the regular convolution. As shown in the figure, the depthwise separable convolution contains two pieces. First part is  M  channels of  D_{k}\times D_{k}\times 1  filters that will result in  M  outputs. This is called a depthwise convolution layer. In second part, filters are of size  N  channels of  1\times 1  filters and it is called a pointwise convolution layer.
    - 位置：artifact parsed_390ba6cab387133ceb7a8046 chars:12681-13109

### card_7fa3b74393922e5473ce4656 · Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN

- 查新点：NP-4
- 主要贡献：提出面向边缘设备实时行人检测的轻量级 L-CNN，将深度可分离卷积用于降低 CNN 计算成本，并结合 SSD 检测架构；实现了 Raspberry Pi 原型并以真实监控视频评估其性能。
- 相关性：0.83
- 置信度：0.96
- 来源：
  - Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN：https://arxiv.org/pdf/1805.00330
    - 引文：In this work, the L-CNN is proposed to fit in the edge computing devices. The first step of the L-CNN is employing the Depthwise Separable Convolution  [14] to reduce the computational cost of the CNN itself, without much sacrificing the accuracy of the whole network. Also, the network is specialized for human detection to reduce the unnecessary huge filter numbers in each layer. Secondly, because the main goal here is to have the surveillance system that can protect humans, the light weighted architecture with the best performance is chosen. The accurate position of the pedestrian is needed to make decisions based on their movement. Thus, state of the art SSD architecture is fused to CNN architecture have fast and reliable results for object detection.
    - 位置：artifact parsed_390ba6cab387133ceb7a8046 chars:10939-11702
  - Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN：https://arxiv.org/pdf/1805.00330
    - 引文：The recently released MobileNet works on resource constrained devices [6]. It presents not only high memory efficiency, but also a very fast forward path. This is reached by a mathematically proven, convolutional model less computational burden while having fewer parameters. MobileNet produces results that are comparable to GoogleNet and ResNet [4], [5]. The basic idea of the MobileNet is separating regular convolution into two parts, the Depthwise convolutional layer and the Pointwise convolutional layer, to reduce the complexity and accelerate the speed. Due to its high performance, the MobileNet is selected as the base on which our L-CNN algorithm is developed.
    - 位置：artifact parsed_390ba6cab387133ceb7a8046 chars:9766-10438
  - Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN：https://arxiv.org/pdf/1805.00330
    - 引文：A prototype of the L-CNN algorithm has been implemented on a Raspberry PI node as the edge device and tested using real-world surveillance videos; and
    - 位置：artifact parsed_390ba6cab387133ceb7a8046 chars:5702-5852

### card_28b0d0ecc9d760e581bfa63b · Group-Shared Low-Rank Approximation for Mobile-Efficient Pointwise Convolutions in Large-Kernel CNNs

- 查新点：NP-4
- 主要贡献：提出 Channel Group-Shared（CGS）低秩近似，通过在通道组间共享投影矩阵并为各组保留可缩放对角矩阵，减少大核 CNN 点卷积的参数与存储成本，促进预训练大核 CNN 在边缘设备上的部署。
- 相关性：0.48
- 置信度：0.96
- 来源：
  - Group-Shared Low-Rank Approximation for Mobile-Efficient Pointwise Convolutions in Large-Kernel CNNs：https://arxiv.org/pdf/2608.26069
    - 引文：Access Memory (RAM)). To overcome this, we propose Channel Group-Shared (CGS) low-rank approximation, a novel Singular Value Decomposition (SVD)-based parameter-sharing strategy. CGS constructs a structured low-rank paradigm isomorphic to SVD decomposition, comprising shared (high-parameter-cost) down/up-projection matrices across channel groups within a layer and channel-group-specific (low-parameter-cost) scalable diagonal matrices. This group-sharing design achieves significant parameter reduction. Extensive experiments demonstrate that large-kernel CNNs (RepLKNet, ConvNeXt, SLaK) enhanced with CGS strike an empirically favorable balance between competitive performance and substantially reduced storage costs. Crucially, by alleviating storage constraints, reducing memory bandwidth
    - 位置：artifact abs_e26127a2ac2ffb6652ff2e98 chars:800-1594
  - Group-Shared Low-Rank Approximation for Mobile-Efficient Pointwise Convolutions in Large-Kernel CNNs：https://arxiv.org/pdf/2608.26069
    - 引文：pressure during loading, and minimizing model loading latency, CGS enables the feasible deployment of pre-trained large-kernel CNN models on edge devices, thereby bridging the gap between high-performance vision models and practical edge deployment.
    - 位置：artifact abs_e26127a2ac2ffb6652ff2e98 chars:1595-1844

### card_0a1db3101daab8246310f159 · EDEA: Efficient Dual-Engine Accelerator for Depthwise Separable Convolution with Direct Data Transfer

- 查新点：NP-4
- 主要贡献：提出面向深度可分离卷积的双引擎硬件加速器，旨在充分利用深度卷积与逐点卷积处理单元，并通过数据流设计和融合两者之间的非卷积操作来提升硬件效率。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - EDEA: Efficient Dual-Engine Accelerator for Depthwise Separable Convolution with Direct Data Transfer：10.1109/SOCC62300.2024.10737823
    - 引文：Depthwise separable convolution (DSC) has emerged as a crucial technique, especially for resource-constrained devices. In this paper, we propose a dual-engine for the DSC hardware accelerator, which enables the full utilization of depthwise convolution (DWC) and pointwise convolution (PWC) processing elements (PEs) in all DSC layers. To determine the optimal dataflow, data reuse, and configuration of the target architecture, we conduct a design space exploration using MobileNetV1 with the CIFAR10 dataset. In the architecture, we introduce an additional non-convolutional unit, which merges the dequantization, batch normalization (BN), ReLU, and quantization between DWC and PWC into a simple fixed-point multiplication and addition operation. This also reduces the intermediate data access
    - 位置：artifact abs_5918e59d4163c7e08577a71f chars:0-796
  - EDEA: Efficient Dual-Engine Accelerator for Depthwise Separable Convolution with Direct Data Transfer：10.1109/SOCC62300.2024.10737823
    - 引文：between the DWC and PWC, enabling streaming operation and reducing latency. The proposed DSC dual-engine accelerator is implemented using the 22nm FDSOI technology from GlobalFoundries, occupying an area of 0.58 $mm^2$. After signoff, it can operate at 1 GHz at TT corner, achieving a peak energy efficiency of 13.43 TOPS/W with a throughput of 973.55 GOPS with 8-bit precision. The average energy efficiency of all DSC layers on MobileNetV1 is 11.13 TOPS/W, demonstrating substantial hardware efficiency improvements for DSC-based applications.
    - 位置：artifact abs_5918e59d4163c7e08577a71f chars:797-1342

### card_53003970eb5c2c340502f632 · PROM: Prioritize Reduction of Multiplications Over Lower Bit-Widths for Efficient CNNs

- 查新点：NP-4
- 主要贡献：提出 PROM，一种面向现代深度可分离卷积网络的量化方法：对逐点卷积采用三值权重，对其他模块采用 8 位权重，并将激活量化为 8 位，以减少乘法、能耗和存储需求。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - PROM: Prioritize Reduction of Multiplications Over Lower Bit-Widths for Efficient CNNs：https://arxiv.org/pdf/2505.03254
    - 引文：Convolutional neural networks (CNNs) are crucial for computer vision tasks on resource-constrained devices. Quantization effectively compresses these models, reducing storage size and energy cost. However, in modern depthwise-separable architectures, the computational cost is distributed unevenly across its components, with pointwise operations being the most expensive. By applying a general quantization scheme to this imbalanced cost distribution, existing quantization approaches fail to fully exploit potential efficiency gains. To this end, we introduce PROM, a straightforward approach for quantizing modern depthwise-separable convolutional networks by selectively using two distinct bit-widths. Specifically, pointwise convolutions are quantized to ternary weights, while the remaining
    - 位置：artifact abs_d4129eb81ec63b023d47652a chars:0-796
  - PROM: Prioritize Reduction of Multiplications Over Lower Bit-Widths for Efficient CNNs：https://arxiv.org/pdf/2505.03254
    - 引文：modules use 8-bit weights, which is achieved through a simple quantization-aware training procedure. Additionally, by quantizing activations to 8-bit, our method transforms pointwise convolutions with ternary weights into int8 additions, which enjoy broad support across hardware platforms and effectively eliminates the need for expensive multiplications. Applying PROM to MobileNetV2 reduces the model's energy cost by more than an order of magnitude (23.9x) and its storage size by 2.7x compared to the float16 baseline while retaining similar classification performance on ImageNet. Our method advances the Pareto frontier for energy consumption vs. top-1 accuracy for quantized convolutional models on ImageNet. PROM addresses the challenges of quantizing depthwise-separable convolutional
    - 位置：artifact abs_d4129eb81ec63b023d47652a chars:797-1591
  - PROM: Prioritize Reduction of Multiplications Over Lower Bit-Widths for Efficient CNNs：https://arxiv.org/pdf/2505.03254
    - 引文：networks to both ternary and 8-bit weights, offering a simple way to reduce energy cost and storage size.
    - 位置：artifact abs_d4129eb81ec63b023d47652a chars:1592-1697

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 5 | 有证据 |
| NP-2 | 4 | 有证据 |
| NP-3 | 3 | 有证据 |
| NP-4 | 5 | 有证据 |
| NP-5 | 0 | 0 Card |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 6 |
| NP-2 | T-1 | partial | 8 |
| NP-3 | T-1 | completed | 3 |
| NP-4 | T-1 | completed | 3 |
| NP-5 | T-1 | completed | 0 |
| NP-3 | T-R2-SEMANTIC-1 | completed | 0 |
| NP-4 | T-R2-SEMANTIC-1 | completed | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 24 | 24 | 52 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 24 |
| Validator 通过卡 | 17 |
| 最终 accepted 卡 | 17 |
| 拒绝记录 | 7 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_fad22f464ed3c28dad88bdf1 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_1bb3759ec12cd7e2c4acffe0 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_0b8e93960dec1f84c3981ef3 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_ab01db572084d6daba838225 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_0259e2176439f7a8a97fbdc9 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_3aa5da7790443e23d6b05f0b | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_5b529fd1481acfdcf423bbd2 | retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 2：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 2：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 2：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有卡片中，只有《Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation》对 F1 的完整机制提供了直接支持：低维输入扩展、在高维空间进行深度卷积、再线性投影回低维。其他卡片对 F1 仅有部分支持或信息不足。对于 F2，所有保留卡片均未确认捷径连接是否位于薄瓶颈层之间而非扩展层之间。因而现有证据既不能确认目标所述两项特征的完整组合已由单篇参考文献披露，也不能据此认定该组合具有新颖性；关键的捷径连接位置仍未核实。 | semantic_evidence | 0 | 10 |
| NP-2 | insufficient_evidence | — | 现有卡片对两项结构特征提供了部分依据：两篇文献分别报告窄低维层采用线性变换，且非线性激活出现在后续高维层或路径中。但现有判断均未确认该安排是否以避免窄表示的信息损失、维持表示能力为设计机制；另两篇关于线性瓶颈网络或梯度秩的材料也不足以判定完整组合。因而无法据此判断目标设计是否已由单篇文献披露，或其关键机制是否构成差异。 | semantic_evidence | 0 | 20 |
| NP-3 | insufficient_evidence | — | 现有保留判断均为 unknown：FluidML 的已读材料涉及计算图级内存布局与张量生命周期分配；另一篇文献涉及 Transformer 前缀 KV 缓存的临时扩展与丢弃。它们都未核实目标所述瓶颈残差块内部按通道分块、逐块变换并累加，也未核实利用内部非线性和深度卷积的逐通道性质避免完整高维中间张量物化。因而不能据此确认这些特征与既有方法相同或不同，也不能判断是否有单篇文献披露完整组合。另有一张参考卡未完成，不能作为结论依据。 | budget_exhausted | 0 | 12 |
| NP-4 | insufficient_evidence | — | 现有保留判断仅能支持局部比较：一篇文献披露了深度可分离卷积、MobileNet 基础网络及 SSD 融合，但没有确认该卷积替换发生在 SSD 预测层，也未将检测模型计算量和参数量变化归因于该预测层设计。其他文献涉及深度可分离卷积、移动网络或效率优化，但同样未披露所述完整组合。关键差异仍未核实，因此不能据此判定该查新点新颖或不新颖。 | semantic_evidence | 0 | 19 |
| NP-5 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_364239df86ecb5b50190103d | completed | partially_usable | 已读摘要确认该文讨论紧凑型 CNN 的倒置残差，并提出调整首个逐点卷积维度、通过特征复用丰富信息流及将节省的计算转移至第二个逐点卷积的非对称瓶颈设计；可用于比较其总体设计背景和逐点卷积维度分配。摘要未说明深度卷积的处理顺序、线性投影条件或捷径连接具体位于何处，因此这些结构细节仍需正文依据。 |
| card_0b06cd4b79588cbbbc5369f6 | completed | usable | 已读摘要及方法部分确认该文采用的 MBConv 机制：低维输入经逐点卷积扩展，在高维空间进行深度卷积，再由逐点卷积投影回低维，并去除最终卷积后的 ReLU 以形成线性瓶颈。材料还说明该文将 MBConv 用作可逆块的组成部分。已读内容未明确说明 MBConv 残差捷径相对于薄瓶颈层或扩展层的连接位置，因此该连接细节仍无法判断。 |
| card_95382af092405c1e301ccb4d | completed | partially_usable | 已读摘要及正文片段确认 OnDev-LCT tokenizer 使用深度可分离卷积，并说明其残差线性瓶颈块先以 1×1 卷积缩减特征图，再经 LinearDWS 映射回与输入相同的维度，且输出与输入相加形成残差连接。材料足以比较其瓶颈块的缩减、深度可分离卷积及残差连接；但未确认该块先将低维输入扩展至高维，也未确认捷径连接具体位于薄瓶颈层之间而非扩展层之间。 |
| card_089e90547c0bf3eef11519be | completed | partially_usable | 已读摘要确认该文提出的 EEGNet 采用倒置残差块，并包含深度可分离卷积；这可用于有限比较其模块主题及卷积类型。摘要未说明低维输入扩展、高维深度卷积后的线性投影，也未说明捷径连接相对于薄瓶颈层或扩展层的位置，因此这些结构细节仍无法判断。 |
| card_c563906bff3777bc5389439e | completed | partially_usable | 已读摘要确认该文献作者在文本提取网络中采用深度可分离卷积、线性瓶颈和倒置残差以降低模型复杂度；但摘要未说明模块的扩展—深度卷积—线性投影顺序，也未说明捷径连接的位置，因此只能支持有限的结构术语比较，不能确认这两项具体机制。 |
| card_07df92e13317eb7c83ddc16d | completed | usable | 已读材料包括摘要、引言及方法部分，足以有限比较该文的沙漏块结构和激活配置：文中明确说明降维点卷积后不加激活，并在高维路径的首个深度卷积后及末端点卷积后设置激活；同时说明深度卷积被置于高维空间。材料未确认高维激活空间中的非线性处理是否用于维持表示能力这一完整机制，且所读正文并非全文。 |
| card_c14f05cdb77d6eb150306e22 | completed | usable | 已读摘要及正文片段确认该文由作者提出并采用线性低维层与含 ReLU 或 sigmoid 激活的高维层交错的结构；正文还说明线性层位于两个 ReLU 层之间，并讨论其对梯度更新和参数量的影响。这些材料可用于比较线性瓶颈及高维激活层的结构安排，但未明确说明该设计是为避免窄低维表示的信息损失，也未确认高维激活空间承载非线性处理是为了维持表示能力。 |
| card_5aea8478b7161ede76740b30 | completed | partially_usable | 已读摘要及正文片段可确认该文研究的是线性激活瓶颈网络，并分析非瓶颈层宽度趋于无穷时网络函数关于权重的多线性近似；正文还明确给出瓶颈宽度远小于非瓶颈宽度的设定。材料未确认在窄表示上移除非线性、同时在扩展高维激活空间保留非线性处理的设计；相关机制与表示能力目的仍未见说明。 |
| card_085a322a8703ae934481b785 | completed | partially_usable | 已读摘要及正文涵盖理论方法、线性网络梯度秩界、Leaky-ReLU 激活分析、瓶颈层实验和讨论，可用于有限比较：文献明确研究线性激活网络中的瓶颈层及非线性激活对梯度秩的影响，并报告瓶颈层实验。但已读内容没有确认其在窄低维表示上专门移除非线性，也没有描述在扩展后的高维激活空间承载非线性处理的机制；文献讨论的重点是梯度秩而非该设计的信息损失动机。 |
| card_34580c635df26c3292faef0c | completed | partially_usable | 已读材料可用于确认 FluidML 采用面向整个计算图的算子内存布局优化、按张量生命周期进行静态内存分配，并以降低推理峰值内存为目标；其已读算法和实现描述仍未确认瓶颈残差块内部按通道分块、逐块变换并累加，也未确认利用逐通道非线性与深度卷积避免物化完整高维中间张量。该卡可支持一般推理内存管理机制的有限比较，不能据此推及未读全文或认定其不存在这些机制。 |
| card_0ab918d8f6e208a4ece99ee1 | completed | partially_usable | 已读材料可用于有限比较：该文献描述 PSKV 在 suffix jailbreak 评估中共享前缀 KV cache，并在每层临时扩展、层计算后丢弃扩展张量，以减少持久缓存占用；但其对象是 Transformer 的前缀 KV 缓存，而非瓶颈残差块的内部通道变换。已读内容未确认通道块变换及逐块累加，也未涉及内部非线性与深度卷积的逐通道性质。 |
| card_8abaa5f5f8710c2f18a5538c | completed | partially_usable | 已读材料可确认该文献采用深度可分离卷积构建面向边缘设备的人体检测 L-CNN，并融合 SSD；正文还说明深度卷积后接 1×1 逐点卷积的结构及其降低卷积计算复杂度的机制，也说明 MobileNet 被选作 L-CNN 的基础网络。但已读内容没有确认 SSD 预测层中的常规卷积被该结构替换，也没有把预测层改动与检测模型计算成本、参数量变化建立因果联系；因此只能作局部比较，不能确认所述完整组合。 |
| card_7fa3b74393922e5473ce4656 | completed | partially_usable | 已读材料可确认该文将深度可分离卷积用于其轻量级 CNN，并说明其由深度卷积与逐点卷积构成、可降低计算复杂度；文中也将 MobileNet 作为 L-CNN 的基础网络，并报告 L-CNN 与 SSD 架构结合及边缘设备实验。但材料没有确认深度可分离卷积替换的是 SSD 预测层中的常规卷积，也未确认该预测层设计用于 MobileNet 或其计算量、参数量效果归因于该设计；因此只能作有限比较，不能据此判断这些具体关系。 |
| card_28b0d0ecc9d760e581bfa63b | completed | partially_usable | 已读摘要及正文片段可用于有限比较：该文讨论大核 CNN 的点卷积压缩，说明深度可分离卷积由深度卷积与 1×1 点卷积组成，并介绍其 CGS 低秩参数共享方法及边缘/移动设备部署背景。但已读内容没有确认 SSD 预测层中的卷积替换，也没有披露将该预测层设计用于 MobileNet 检测模型及其计算成本、参数量变化的归因；因此不能据此判断这些具体特征。 |
| card_0a1db3101daab8246310f159 | completed | partially_usable | 已读摘要确认该文献提出面向深度可分离卷积的双引擎硬件加速器，使用 MobileNetV1 进行设计探索，并报告其硬件能效与延迟相关结果；这些材料可用于比较深度可分离卷积及其在 MobileNet 上的硬件处理背景。但摘要未涉及 SSD 预测层的卷积替换，也未确认检测模型计算量或参数量因该预测层设计而降低。 |
| card_53003970eb5c2c340502f632 | completed | partially_usable | 已读材料可确认 PROM 采用深度可分离卷积网络的量化方案，描述了逐点卷积与深度卷积的结构，并报告 MobileNetV2 上的能耗和存储结果；但其讨论的是分类模型量化，不涉及 SSD 检测预测层的卷积替换，也未报告检测模型计算成本或参数量因该预测层设计而变化。 |

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | complete | passed | — |
| NP-2 | complete | passed | — |
| NP-3 | complete | passed | — |
| NP-4 | complete | passed | — |
| NP-5 | unavailable | passed | — |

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
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year | incomplete | manual |
| validate_evidence | NP-4；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| provider.request | NP-1；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| reviewer.model | NP-1；— | harness.budget_exhausted | Reviewer execution incomplete | incomplete | stop |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| provider.request | NP-2；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| harness.finalize | NP-2；T-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | NP-2；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| provider.request | NP-3；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | NP-3；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| provider.request | NP-4；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | NP-4；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| provider.request | NP-5；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-5；T-1 | execution.unknown | A tool operation failed; successful observations from this task remain available. | incomplete | manual |
| — | NP-5；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | partial | none |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | partial | none |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | retrieval.budget.requests_exhausted | 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | retrieval.budget.requests_exhausted | 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | retrieval.budget.requests_exhausted | 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | retrieval.budget.requests_exhausted | 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | retrieval.budget.requests_exhausted | 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | retrieval.budget.requests_exhausted | 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | retrieval.budget.requests_exhausted | 来源项 2：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | retrieval.budget.requests_exhausted | 来源项 2：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-4；T-R2-SEMANTIC-1 | retrieval.budget.requests_exhausted | 来源项 2：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | NP-2；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| reviewer.model | NP-3；— | harness.budget_exhausted | Reviewer execution incomplete | incomplete | stop |
| — | NP-3；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |
| provider.request | NP-4；T-R2-SEMANTIC-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | NP-4；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | NP-5；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-2 | review.missing_features | stop | not_requested | — | An explicit execution budget denial prevents automatic continuation. |
| 1 | NP-3 | review.missing_features | research_gap | planned | T-R2-SEMANTIC-1 | Reviewer 已明确指出现有证据未能确认瓶颈残差块中按通道分块、逐块变换并累加的具体机制，也未确认是否利用内部非线性与深度卷积的逐通道性质避免完整高维中间张量物化。已有材料中的 FlashSVD 虽有特征维度分块和累加，但对象及机制不同；FluidML 与 KV 缓存共享也未覆盖这些特征。应针对缺失特征及其在单篇相关文献中的完整组合补充核实，区别于此前较宽泛的推理内存优化检索。 |
| 1 | NP-4 | review.missing_features | research_gap | planned | T-R2-SEMANTIC-1 | Reviewer 已确认现有相关材料涉及深度可分离卷积、SSD 和 MobileNet，但未能确认深度可分离卷积是否替换 SSD 预测层中的常规卷积，也未确认该预测层设计与移动网络的结合及计算量、参数量变化是否由该设计导致。此前材料主要是边缘人体检测网络，且已有检索未能核实预测层级的具体结构与效果归因；应针对这些语义缺口及单篇文献中的完整组合补充核实，而非重复一般 SSD 与深度可分离卷积的宽泛关联。 |
| 1 | NP-5 | evidence.missing | stop | not_requested | — | Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding. |
| 2 | NP-1 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-2 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-3 | coverage.no_match | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-4 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-5 | evidence.missing | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 比较证据不足，尚不能作出新颖性判断

提出倒置残差与线性瓶颈模块：将低维瓶颈表示先扩展至高维，经轻量级深度卷积处理后再线性投影回低维，并在薄瓶颈层之间设置捷径连接。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有卡片中，只有《Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation》对 F1 的完整机制提供了直接支持：低维输入扩展、在高维空间进行深度卷积、再线性投影回低维。其他卡片对 F1 仅有部分支持或信息不足。对于 F2，所有保留卡片均未确认捷径连接是否位于薄瓶颈层之间而非扩展层之间。因而现有证据既不能确认目标所述两项特征的完整组合已由单篇参考文献披露，也不能据此认定该组合具有新颖性；关键的捷径连接位置仍未核实。  
**置信度：** 0.91  
**报告摘要：** 已有研究涉及倒置残差、线性瓶颈及深度可分离卷积。《Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation》明确描述低维输入扩展、在高维空间进行深度卷积并投影回低维的结构；《OnDev-LCT: On-Device Lightweight Convolutional Transformers towards federated learning》则涉及残差线性瓶颈和深度可分离卷积，但其块先缩减特征，结构安排并不相同。其他文献也涉及倒置残差或线性瓶颈，但现有材料未明确其完整运算顺序。关键在于，现有证据均未核实捷径连接是否位于薄瓶颈层之间，因此尚不能判断所述模块的完整组合是否已被披露，也不能据此作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_b3caf33bb3eda40897701aa3：已读摘要确认该文讨论紧凑型 CNN 的倒置残差，并提出调整首个逐点卷积维度、通过特征复用丰富信息流及将节省的计算转移至第二个逐点卷积的非对称瓶颈设计；可用于比较其总体设计背景和逐点卷积维度分配。摘要未说明深度卷积的处理顺序、线性投影条件或捷径连接具体位于何处，因此这些结构细节仍需正文依据。
F1：摘要说明作者调整倒置残差中的首个逐点卷积维度并重新分配计算，但没有确认低维输入扩展、深度卷积滤波及线性投影回低维的完整顺序和条件；因此不足以判断该特征。
F2：摘要提及倒置残差及非对称瓶颈设计，却未说明残差捷径连接相对于薄瓶颈层或扩展层的位置，故不足以判断该特征，也不能据此认定不符。 (cards: card_364239df86ecb5b50190103d)
  - wrk_c728d35c6b12372f016e0fe7：已读摘要及方法部分确认该文采用的 MBConv 机制：低维输入经逐点卷积扩展，在高维空间进行深度卷积，再由逐点卷积投影回低维，并去除最终卷积后的 ReLU 以形成线性瓶颈。材料还说明该文将 MBConv 用作可逆块的组成部分。已读内容未明确说明 MBConv 残差捷径相对于薄瓶颈层或扩展层的连接位置，因此该连接细节仍无法判断。
F1：原文明确描述低维输入经逐点卷积扩展，在高维空间进行深度卷积，随后以逐点卷积投影回低维，并去除最终卷积后的 ReLU；这些机制对应所述扩展、深度卷积处理及线性投影。轻量化由深度可分离卷积的描述支持。
F2：已读方法部分说明 MBConv 的倒置瓶颈机制及其作为可逆块组件的用法，但没有明确交代 MBConv 残差捷径连接在薄瓶颈层之间还是扩展层之间；因此连接位置无法确认，不能据此判为披露或不符。 (cards: card_0b06cd4b79588cbbbc5369f6)
  - wrk_97d037bdd2e6159eb4f68720：已读摘要及正文片段确认 OnDev-LCT tokenizer 使用深度可分离卷积，并说明其残差线性瓶颈块先以 1×1 卷积缩减特征图，再经 LinearDWS 映射回与输入相同的维度，且输出与输入相加形成残差连接。材料足以比较其瓶颈块的缩减、深度可分离卷积及残差连接；但未确认该块先将低维输入扩展至高维，也未确认捷径连接具体位于薄瓶颈层之间而非扩展层之间。
F1：正文明确说明瓶颈块先用 1×1 卷积缩减特征图，再以 LinearDWS 处理并映射回输入维度，且 LinearDWS 包含深度卷积和线性点卷积；这确认了深度卷积处理及线性投影等部分机制，但未确认低维输入先扩展至高维，因此不能确认完整特征。
F2：正文确认瓶颈块输出与输入相加形成残差连接，但所述块先缩减特征图，未说明捷径连接是否具体跨接薄瓶颈层、以及是否排除扩展层之间的连接；因此不足以判断该特征。 (cards: card_95382af092405c1e301ccb4d)
  - wrk_fe291d0051a470005c51ce80：已读摘要确认该文提出的 EEGNet 采用倒置残差块，并包含深度可分离卷积；这可用于有限比较其模块主题及卷积类型。摘要未说明低维输入扩展、高维深度卷积后的线性投影，也未说明捷径连接相对于薄瓶颈层或扩展层的位置，因此这些结构细节仍无法判断。
F1：摘要称 EEGNet 采用倒置残差块及深度可分离卷积，但未交代低维表示如何扩展、卷积后是否线性投影回低维，故不足以确认该特征的完整机制；已读材料也未明确方法归属细节。
F2：摘要仅提及倒置残差块，没有说明捷径连接位于薄瓶颈层之间还是扩展层之间，因此无法判断连接位置；已读材料不足以确认该具体机制的归属。 (cards: card_089e90547c0bf3eef11519be)
  - wrk_40e2f5bf63b1f5e6e99812c4：已读摘要确认该文献作者在文本提取网络中采用深度可分离卷积、线性瓶颈和倒置残差以降低模型复杂度；但摘要未说明模块的扩展—深度卷积—线性投影顺序，也未说明捷径连接的位置，因此只能支持有限的结构术语比较，不能确认这两项具体机制。
F1：摘要称该文献采用深度可分离卷积、线性瓶颈和倒置残差，但未交代低维输入扩展、高维深度卷积处理及线性投影回低维的具体顺序与条件，故不足以确认该特征。
F2：摘要仅提及线性瓶颈和倒置残差，未说明残差捷径连接于薄瓶颈层之间还是扩展层之间，因此无法判断连接位置。 (cards: card_c563906bff3777bc5389439e)

**原文核验证据：**
  - rev_ev_ed803d2efd51cc3cff4954f2 · wrk_b3caf33bb3eda40897701aa3 · abs_ce54620371f29bf7e00dc988 [0, 1344): Deep convolutional neural networks (CNN) have achieved astonishing results in a large variety of applications. However, using these models on mobile or embedded devices is difficult due to the limited memory and computation resources. Recently, the inverted residual block becomes the dominating solution for the architecture design of compact CNNs. In this work, we comprehensively investigated the existing design concepts, rethink the functional characteristics of two pointwise convolutions in the inverted residuals. We propose a novel design, called asymmetrical bottlenecks. Precisely, we adjust the first pointwise convolution dimension, enrich the information flow by feature reuse, and migrate saved computations to the second pointwise convolution. By doing so we can further improve the accuracy without increasing the computation overhead. The asymmetrical bottlenecks can be adopted as a drop-in replacement for the existing CNN blocks. We can thus create AsymmNet by easily stack those blocks according to proper depth and width conditions. Extensive experiments demonstrate that our proposed block design is more beneficial than the original inverted residual bottlenecks for mobile networks, especially useful for those ultralight CNNs within the regime of <220M MAdds. Code is available at https://github.com/Spark001/AsymmNet
  - rev_ev_ad6a144f89e8584bd9060247 · wrk_c728d35c6b12372f016e0fe7 · parsed_3b6789b1f0f9069b2c06a4dc [0, 8000): 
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
  - rev_ev_1317f842afa45648d17f544e · wrk_c728d35c6b12372f016e0fe7 · parsed_3b6789b1f0f9069b2c06a4dc [8000, 16000): ge volumetric images result in a high memory footprint to store the activations at the intermediate layers of the U-Net, which in effect limits the size of the network that can be used within the memory budget of modern deep learning accelerators. One approach for addressing this limitation is to crop the image volume into patches sampled at different scales to reduce activation memory [12]. However, this strategy has limitations since it requires stitching together several cropped regions during inference which can be problematic at the border of these regions. Furthermore, cropping discards contextual information due to the lack of global context that can be used to increase the accuracy of the segmentation [11]. Another memory saving technique is to use multiple 2D slices and a less memory intensive 2D network but this also prevents full utilization of the entire context and can limit the power of the model.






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
  - rev_ev_d06fddfb00462aa053850b77 · wrk_97d037bdd2e6159eb4f68720 · parsed_8bd5a0e3a1618bac27ff882b [0, 8000): 
OnDev-LCT: On-Device Lightweight Convolutional Transformers

towards Federated Learning

Journal: Neural Networks


Chu Myaet Thwal

Email: chumyaet@khu.ac.kr

Affiliation: Department of Computer Science and Engineering, Kyung Hee University, Yongin-si, Gyeonggi-do 17104, South Korea

  
Minh N. H. Nguyen

Email: nhnminh@vku.udn.vn

Affiliation: Vietnam - Korea University of Information and Communication Technology, Danang, Vietnam

  
Ye Lin Tun

Email: yelintun@khu.ac.kr

Affiliation: Department of Computer Science and Engineering, Kyung Hee University, Yongin-si, Gyeonggi-do 17104, South Korea

  
Seong Tae Kim

Email: st.kim@khu.ac.kr

Affiliation: Department of Computer Science and Engineering, Kyung Hee University, Yongin-si, Gyeonggi-do 17104, South Korea

  
My T. Thai

Email: mythai@cise.ufl.edu

Affiliation: Department of Computer and Information Science and Engineering, University of Florida, Gainesville, Florida 32611, USA

  
Choong Seon Hong

Email: cshong@khu.ac.kr

Affiliation: Department of Computer Science and Engineering, Kyung Hee University, Yongin-si, Gyeonggi-do 17104, South Korea

Corresponding author: Corresponding author



Abstract

    
Federated learning (FL) has emerged as a promising approach to collaboratively train machine learning models across multiple edge devices while preserving privacy.
The success of FL hinges on the efficiency of participating models and their ability to handle the unique challenges of distributed learning.
While several variants of Vision Transformer (ViT) have shown great potential as alternatives to modern convolutional neural networks (CNNs) for centralized training, the unprecedented size and higher computational demands hinder their deployment on resource-constrained edge devices, challenging their widespread application in FL.
Since client devices in FL typically have limited computing resources and communication bandwidth, models intended for such devices must strike a balance between model size, computational efficiency, and the ability to adapt to the diverse and non-IID data distributions encountered in FL.
To address these challenges, we propose OnDev-LCT: Lightweight Convolutional Transformers for On-Device vision tasks with limited training data and resources.
Our models incorporate image-specific inductive biases through the LCT tokenizer by leveraging efficient depthwise separable convolutions in residual linear bottleneck blocks to extract local features, while the multi-head self-attention (MHSA) mechanism in the LCT encoder implicitly facilitates capturing global representations of images.
Extensive experiments on benchmark image datasets indicate that our models outperform existing lightweight vision models while having fewer parameters and lower computational demands, making them suitable for FL scenarios with data heterogeneity and communication bottlenecks.

  



Keywords: 

convolutional transformer , lightweight , computer vision , federated learning , data heterogeneity




1 Introduction



Recent trends in deep learning enable artificial intelligence to make significant strides, even surpassing humans in many tasks.
When it comes to image understanding, convolutional neural networks (CNNs) have become the de facto among numerous types of deep neural architectures.
Along with the tremendous size of publicly available image datasets, i.e., ImageNet (Deng et al., 2009) and Microsoft COCO (Lin et al., 2014), deep CNNs like ResNet (He et al., 2016) and its variants have been dominating the field of computer vision for decades.
Evidently, lightweight CNNs, such as MobileNets (Howard et al., 2017; Sandler et al., 2018; Howard et al., 2019) and their extensions (Han et al., 2020; Li et al., 2021b), have achieved state-of-the-art performance for many on-device vision tasks since image-specific inductive biases (Lenc and Vedaldi, 2015; Mitchell et al., 2017) allow them to learn visual representations and recognize complex patterns with fewer parameters.
CNNs, however, are spatially local (Zuo et al., 2015), making them hard to capture global representations, i.e., contextual dependencies between different image regions.




Figure 1: Performance comparison on CIFAR-10 dataset in the centralized scenario. The comparison is performed among small model variants, i.e., #Params  <  1.3M, while constraining the computational budget within  0.1\times 10^{9}  MACs. Each bubble’s area is proportional to the model size.


Parallel to the widespread use of CNNs in computer vision, transformer architectures (Vaswani et al., 2017), which exploit the multi-head self-attention mechanism, have emerged to become an integral part of natural language processing (NLP).
In response to the dominant success of transformers in large-scale language modeling, attention-based architectures have recently piqued a growing interest in computer vision.
Attention-embedded CNN models (Wang et al., 2017; Hu et al., 2018; Bello et al., 2019), transformer-based networks (Parmar et al., 2018; Dosovitskiy et al., 2021; Touvron et al., 2021), and most recently, hybrid architectures of convolutional transformers (Wu et al., 2021a; Hassani et al., 2021; Mehta and Rastegari, 2022; Graham et al., 2021; Chen et al., 2022b) have shown their potential in a wide range of vision tasks.
Vision Transformer (ViT) (Dosovitskiy et al., 2021), adapting the encoder design of NLP transformer (Vaswani et al., 2017) with minimum modifications, shows its superior performance over cutting-edge CNNs in several benchmark tasks.
Hence, ViT becomes more prevalent in computer vision for its ability to learn global representations through attention mechanisms.




Conversely, the general trend towards improving the performance of transformers is to increase the number of parameters, which demands a vast amount of computational resources.
Thus, the unprecedented size of ViT hinders its applications on resource-constrained devices.
Moreover, ViT requires pre-training on large-scale image datasets, i.e., ImageNet-21K or JFT-300M, to learn generalizable visual representations since it lacks some inductive biases inherent in CNNs (Dosovitskiy et al., 2021), such as translation equivariance and locality.
Recent studies focus on combining the strengths of CNNs with transformers and have become acknowledged for their high-performing hybrid architectures of convolutional transformers (Wu et al., 2021a; Hassani et al., 2021; Mehta and Rastegari, 2022; Graham et al., 2021; Chen et al., 2022b).
However, these hybrid models still have a huge number of parameters or require extensive data augmentation techniques, demanding higher computational resources for training to perform at the same level as CNNs in low-data regimes.




On the other hand, for many domains including science and medical research (Varoquaux and Cheplygina, 2022; Ghassemi et al., 2020), it is costly to get a large quantity of annotated data with the size of ImageNet (Deng et al., 2009) for training.
Due to the privacy-sensitive nature of user data in such domains, collecting and centralizing the training data also turn out to be challenging.
Federated learning (FL) is a distributed model training strategy that guarantees user privacy without the need for data collection.
FL enables multiple client devices to collaboratively train their local models without exposing the sensitive data of each client.
The vanilla FL algorithm called federated averaging (FedAvg) (McMahan et al., 2017) learns a shared global model by iteratively averaging the local model updates of participating clients.
A successful FL implementation can yield promising results for on-device applications, especially in certain domains where data privacy and confidentiality are crucial.
Nonetheless, FL introduces several core challenges, including communication bottlenecks and data heterogeneity (Li et al., 2020a), which need to be considered before it can be applied in real-world distributed systems.
Moreover, since 
  - rev_ev_36fd28086725c62080413e2c · wrk_97d037bdd2e6159eb4f68720 · parsed_8bd5a0e3a1618bac27ff882b [8000, 16000): client devices can only offer a limited amount of computing resources, models intended for those devices should be lightweight and capable of on-device applications.
As a result, it demands an open research question: “Whether a powerful lightweight vision transformer can be efficiently designed for resource-constrained devices?".




In light of this demand, we propose OnDev-LCT: On-Device Lightweight Convolutional Transformers for vision tasks, inspired by the idea of employing an early convolutional stem in transformers.
We introduce image-specific inductive priors to our models by incorporating a convolutional tokenizer before the transformer encoder.
Specifically, we leverage efficient depthwise separable convolutions in our LCT tokenizer for extracting local features from images.
The multi-head self-attention (MHSA) mechanism in our LCT encoder implicitly enables our models to learn global representations of images.
Hence, benefiting from both convolutions and attention mechanisms, we design our OnDev-LCTs for on-device vision tasks with limited training data and resources.
We analyze the performance of our models on various image classification benchmarks in comparison with popular lightweight vision models in the centralized scenario.
We further explore our OnDev-LCT models in FL scenarios to empower client devices for vision tasks while coping with data heterogeneity, resource constraints, and user privacy (Li et al., 2020a).
Since data augmentations during local training can incur additional computation overhead for resource-constrained FL devices, we compare our models with the baselines in FL scenarios without applying data augmentation techniques.
Our empirical analysis indicates that OnDev-LCTs significantly outperform the other baseline models in both centralized and FL scenarios under various data heterogeneity settings.
Additionally, we provide detailed discussions based on our observations from various performance analyses to demonstrate the efficiency and effectiveness of our OnDev-LCTs.
Figure 1 depicts the image classification performance on the CIFAR-10 (Krizhevsky et al., 2009) dataset for different model families with variants of comparable sizes, i.e., #Params  <  1.3M (millions) and multiply-accumulate or MACs  <  0.1G (billions), in the centralized scenario.
Compared to the other baselines, we can observe that our OnDev-LCTs can achieve better accuracy with fewer parameters and lower computational demands.






2 Related Works



In this section, we highlight the evolution of prior research efforts in computer vision.
Then, we give an overview of how FL can be applied for on-device vision applications.




Convolutional neural networks



Since AlexNet’s (Krizhevsky et al., 2012) record-breaking achievement on ImageNet (Deng et al., 2009), CNN architectures have gained a great deal of traction in computer vision.
As the general trend towards better accuracy is to develop deeper and wider networks (Li et al., 2021c), deep CNNs (He et al., 2016; Simonyan and Zisserman, 2014; Szegedy et al., 2015) that can extract complex features from images have become popular for vision applications.
The residual attention networks proposed by Wang et al. (2017) build attention-aware feature maps to provide different representations of focused image patches as they embed the power of attention mechanisms in CNNs for better classification.
However, these improvements in accuracy do not always result in more efficient networks in terms of computation, speed, and size (Khan et al., 2020).
Real-world applications, such as medical imaging (Varoquaux and Cheplygina, 2022), self-driving cars (Parekh et al., 2022), robotics (Roy et al., 2021; Neuman et al., 2022), and augmented reality (AR) (Mutis and Ambekar, 2020) require edge devices to run vision tasks promptly under limited resources.
In response to these challenges, several lightweight CNNs (Howard et al., 2017; Sandler et al., 2018; Howard et al., 2019; Han et al., 2020; Li et al., 2021b; Hu et al., 2018; Iandola et al., 2016; Park et al., 2020) have been developed as their flexible and simple-to-train nature may easily replace deep CNN backbones while minimizing the network size and improving latency.
Yet, CNNs have one major drawback: as they are spatially local, it makes them hard to extract complex global interactions among the spatial features of images on a broader range (Zuo et al., 2015; LeCun et al., 2015).






Transformers in vision



Dosovitskiy et al. (2021) introduced Vision Transformer (ViT) as the first notable example of using a pure transformer backbone for computer vision tasks.
However, lacking some inductive priors makes it difficult for ViT to enhance its generalization ability for out-of-distribution data samples when training data is insufficient.
Hence, transformers are data-hungry, demanding extremely large pre-training datasets, such as ImageNet-21K or JFT-300M, to compete with their convolutional counterparts (Khan et al., 2021).
This has led to an explosion in model and dataset sizes, limiting the use of ViT among practitioners in low-data regimes.
In the context of lightweight and efficient vision transformers, parallel lines of research have emerged, exploring different strategies to accomplish high-performance on-device vision tasks.
Researchers have delved into techniques such as knowledge distillation (Touvron et al., 2021), quantization (Li et al., 2022; Lin et al., 2022), pruning (Zhu et al., 2021; Fang et al., 2023), and architectural modifications (Mehta and Rastegari, 2022; Graham et al., 2021) to enhance the efficiency of transformers on vision tasks.
In an effort to improve upon ViT, the Data-efficient image Transformer (DeiT) (Touvron et al., 2021) introduced a transformer-specific distillation strategy that does not require a large quantity of training data.
For a given parameter constraint, DeiT still requires huge computational resources, with its performance slightly below that of EfficientNets (Tan and Le, 2019) with equivalent sizes.
In addition, extensive data augmentation techniques and powerful teacher models are prerequisites for the best performance of DeiT models.
Nonetheless, models for real-world vision applications should be lightweight and efficient so that they can be deftly run on resource-constrained devices (Menghani, 2023).




As one of the most powerful model compression approaches, quantization has gained considerable attention due to its potential in reducing the computation cost and memory overhead while striving to maintain the performance of vision transformers.
Quantization involves converting the full-precision or floating-point values (i.e., 32 bits) of weights and activations to integers with lower bit-width, thus accelerating the processing of vision transformers in resource-constrained settings.
To this point, several works have been studied for adapting vision transformers to two distinct families of quantization methods: quantization-aware training (QAT) (Li et al., 2022; Liu et al., 2023) and post-training quantization (PTQ) (Liu et al., 2021; Lin et al., 2022; Yuan et al., 2022; Ding et al., 2022), depending on the trade-off between achieving better accuracy and simpler deployment.
With an intuitive idea of compressing the model without significant performance sacrifice, pruning (Blalock et al., 2020; Frankle et al., 2021) has also proved to be highly effective and practical for accelerating vision transformers to varying degrees.
Researchers have explored various pruning techniques aimed at removing specific components of vision transformers, such as attention heads or individual weights, to create more streamlined variants suitable for resource-constrained devices.
For instance, unstructured pruning (Dong et al., 2017; LeCun et al., 1989; Hassibi et al., 1993; Sanh et al., 2020) targets individual weights, providing more flexibility in model compression, but it often requires special hardware accelerators o
  - rev_ev_a3f9899a6546dd52938fda86 · wrk_97d037bdd2e6159eb4f68720 · parsed_8bd5a0e3a1618bac27ff882b [16000, 24000): r software for model acceleration (Han et al., 2016).
Conversely, structured pruning (Zhu et al., 2021; Yu and Xiang, 2023; Yu et al., 2022; Yang et al., 2023; Fang et al., 2023) has gained great interest due to its hardware-friendly nature and ability to reduce inference overhead by removing entire components of vision transformers, such as multi-head self-attention layers, token embeddings, or neurons.
Nonetheless, the choice of the most suitable pruning technique for a particular task depends on several factors including the target model size, the desired performance level, and the available computational resources, in order to strike a balance between reducing the model size and retaining essential representations and prediction capabilities.






Convolutional transformers



In the context of architectural modifications, the Convolutional vision Transformer (CvT) (Wu et al., 2021a) introduced convolutions into ViT for improving its performance and efficiency on vision tasks.
A convolutional token embedding is added prior to each hierarchical stage of CvT transformers, along with a convolutional projection layer, which replaces the position-wise projection of multi-head self-attention in the transformer encoders.
Hassani et al. (2021) dispelled the myth of “data-hungry vision transformers" by presenting ViT-Lite with smaller patch sizing for patch-based image tokenization of the original ViT.
The same authors introduced a sequential pooling method (SeqPool) in Compact Vision Transformer (CVT) (Hassani et al., 2021) to eliminate the need for a classification token from vision transformers.
Coupling the strengths of CNNs and ViT, Compact Convolutional Transformer (CCT) (Hassani et al., 2021) and MobileViT (Mehta and Rastegari, 2022) have been proposed as lightweight hybrid models to improve the flexibility of transformers in vision tasks.
CCT replaced the patch-based tokenization of ViT with convolutional tokenization that preserves the local spatial relationships between convolutional patches.
MobileViT introduced a lightweight ViT model by replacing the local processing in convolutions with transformers to learn global representations of images.
Thus, in addition to the aspect of ViT in capturing long-range feature dependencies provided by the attention mechanism, convolution and pooling operations of CNNs come up with the translation equivariance and locality, allowing these hybrid models to work better on smaller datasets.
To this end, these models desire high-level data augmentation techniques to justify their optimal performance in vision tasks.
Likewise, large computational resources are still essential for them to beat mobile-friendly CNN models.



 Refer to caption 
Figure 2: The vanilla federated averaging (FedAvg) framework. A typical four-step procedure is iterated until convergence.


Recently, Graham et al. (2021) proposed a hybrid neural network named LeViT for faster inference of image classification by designing a multi-stage transformer in ConvNet’s clothing.
Convolutional blocks of LeViT are built as pyramids for decreasing the resolution of feature maps with an increasing number of channels.
The authors replaced the ViT’s positional embedding with a learned, per-head translation-invariant attention bias and redesigned attention-MLP blocks to improve the network capacity.
LeViT models are trained following the DeiT’s distillation-driven training with two classification heads; thus, they require a powerful pre-trained teacher model, i.e., RegNetY-16GF, and strong computational resources, i.e., 32 GPUs, to perform 1000 training epochs in 3 to 5 days.
Mobile-Former proposed by Chen et al. (2022b) parallelizes MobileNet (Howard et al., 2019) and transformer with a bidirectional cross-attention bridge in between.
In contrast to the computationally efficient parallel design, Mobile-Former introduces additional parameters due to its parameter-heavy classification head.
The EdgeNeXt (Maaz et al., 2022), with its innovative split depthwise transpose attention (SDTA) encoder, demonstrates remarkable potential for mobile devices through its stage-wise design of hybrid architecture.
EdgeNeXt variants surpass previous hybrid models in both accuracy and model size while significantly reducing the computational overhead.




Mehta and Rastegari (2023) proposed MobileViTv2, an improved version of the original MobileViT, to alleviate the main efficiency bottleneck caused by the multi-headed self-attention.
The authors introduced a separable self-attention method with linear complexity, making MobileViTv2 suitable for deployment on resource-constrained devices.
Jeevan and Sethi (2022) adapted linear attention mechanisms to Vision Transformer (ViT) (Dosovitskiy et al., 2021), resulting in the creation of Vision X-formers (ViXs), where X  \in  {Performer (P), Linformer (L), Nyströmformer (N)} (Choromanski et al., 2020; Wang et al., 2020c; Xiong et al., 2021).
This adaptation led to a remarkable reduction of up to seven times in GPU memory requirements.
Additionally, the authors introduced inductive priors by replacing the initial linear embedding layer with convolutional layers in ViXs, resulting in a substantial improvement in classification accuracy without increasing the model size.
Drawing our inspiration from the key concepts presented in those prior works, we aim to develop high-performing, lightweight convolutional transformers for vision applications on devices with limited resources in low-data regimes.



 Refer to caption 
Figure 3: An overview of On-Device Lightweight Convolutional Transformer (OnDev-LCT). The middle row depicts the architecture of an LCT tokenizer, visualizing its core components in the bottom row. The structure of an LCT encoder is illustrated on the right.




Federated learning



Federated averaging (FedAvg) (McMahan et al., 2017) is the earliest and most widely used FL baseline that executes an iterative model averaging process via a typical four-step procedure, as illustrated in Figure 2.
However, FedAvg suffers from performance deterioration when dealing with distribution shifts in training data across multiple clients.
Various works have been proposed in an attempt to enhance the performance of FedAvg for tackling the data heterogeneity by focusing on either two aspects: improvements in local training, i.e., Step 2 of Figure 2 (Li et al., 2020b; Karimireddy et al., 2020; Li et al., 2021a) or improvements in server aggregation, i.e., Step 4 of Figure 2 (Wang et al., 2020a; Hsu et al., 2019; Wang et al., 2020b).
A recent study on ViT-FL (Qu et al., 2022) presents a new perspective on utilizing ViT in federated vision models.
Their empirical analysis demonstrates that “transformers are highly robust to distribution shifts in data".
However, the performance of ViT-FL heavily relies on the pre-training dataset, or ViT requires a huge amount of training data to outperform CNNs when trained from scratch.
Often, it is hard to readily obtain a well-pre-trained ViT model for various domain-specific tasks in a practical distributed system.
Moreover, the unprecedented size of ViT (e.g.,  \approx 6 M for ViT-Tiny or  \approx 22 M for ViT-S (Qu et al., 2022; Touvron et al., 2022)) may introduce hurdles to communication bottlenecks when exchanging the model updates for aggregation.
Hence, in this study, we aim to tackle those challenges by deploying our OnDev-LCTs in FL scenarios under various data heterogeneity settings.








3 Preliminaries



In this section, we describe the preliminaries and motivations behind the development of our OnDev-LCT models.




Patch-based tokenization



In the standard ViT model (Dosovitskiy et al., 2021), a  2D  input image  x  is split into multiple non-overlapping fixed-size patches:




	
 x\in\mathbb{R}^{H\times W\times C}\Rightarrow x_{p}\in\mathbb{R}^{N\times(P^{2}C)}, 	
	


where  C  is the number of channels,  N=\frac{HW}{P^{2}}  is the number of patches with  (H,W)  and  (P,P)
  - rev_ev_5d208709e79159916ae21233 · wrk_97d037bdd2e6159eb4f68720 · parsed_8bd5a0e3a1618bac27ff882b [24000, 32000):   for the dimensions of original image and patches, respectively.
Image patches are flattened into a sequence of  1D  vectors (aka tokens), which are then linearly projected into  D -dimensional space:  [x_{p}^{1}\text{E};x_{p}^{2}\text{E};\dots;x_{p}^{N}\text{E}] , where  \text{E}\in\mathbb{R}^{(P^{2}C)\times D}  is a projection vector.
For the purpose of classification, an extra learnable  x_{class}  token is prepended to the patch embeddings.
Since this ViT’s patch-based tokenization step ignores spatial inductive biases, information along the boundary regions of the input image is lost (Khan et al., 2021).
Thus, a positional vector  \text{E}_{pos}\in\mathbb{R}^{(N+1)\times D}  is encoded to the sequence, resulting in an input embedding  z_{0}  to the transformer encoder as:




	
 z_{0}=[x_{class};x_{p}^{1}\text{E};x_{p}^{2}\text{E};\dots;x_{p}^{N}\text{E}]+\text{E}_{pos}. 	
	


Although this positional encoding makes it easier to learn complex features through visual representations, ViT still requires a large scale of training data to generalize well.






Convolutional tokenization



A convolutional tokenization block introduced by CCT (Hassani et al., 2021) consists of a single standard convolution with a ReLU (Agarap, 2018) activation followed by a MaxPool operation.
An input image  x  is tokenized into convolutional patches and reshaped into an input embedding  z_{0}  to the transformer encoder as:




	
 z_{0}=\mathrm{MaxPool}(\mathrm{ReLU}(\mathrm{Conv2D}(x))). 	
	


This convolutional tokenization step makes CCT flexible enough to remove the positional encoding as well by injecting inductive biases into the model.
However, as the MaxPool operation reduces the spatial resolution of the input image, all the relevant information cannot be preserved well (Sabour et al., 2017; Xinyi and Chen, 2019).
Moreover, having multiple convolutional tokenization blocks may speed up the loss of all spatial information, which in turn hurts the model performance.






Transformer encoder



In the original ViT (Dosovitskiy et al., 2021), each encoder, i.e.,  l=1,2,\dots,L , is stacked on top of one another, sending its output  z_{l}  to the subsequent encoder.
Each encoder contains two main components, such as a multi-head self-attention (MHSA) block and a 2-layer multi-layer perceptron (MLP) block, with a LayerNorm (LN) and residual connections in between.
The last encoder outputs a sequence  z_{L}  of image representations.






Sequence pooling



An attention-based sequence pooling (SeqPool) in CVT (Hassani et al., 2021) maps the last encoder’s output sequence to the classifier by pooling the relevant information across different parts of the sequence and eliminates the need for an extra learnable class token.








4 OnDev-LCT Architecture



In this section, we present the architecture of our OnDev-LCT by explaining key components in detail.
It includes three main parts: LCT tokenizer, LCT encoder, and a classifier.
An overview of our OnDev-LCT is illustrated in Figure 3.




LCT tokenizer



Inspired by the idea of leveraging a convolutional stem for image tokenization, we introduce spatial inductive priors into our models by replacing the entire patch-based tokenization of ViT (Dosovitskiy et al., 2021) with an LCT tokenizer.
Given an input image  x , our LCT tokenizer encodes it into convolutional patches before forwarding it to the LCT encoder.
Our tokenizer starts with  M  convolution operations:




	
 x^{m}=\mathrm{ReLU}(\mathrm{BN}(\mathrm{Conv2D}(x))),\quad m=1,2,\dots,M 	
	
(1)	


where Conv2D represents a standard  3\times 3  convolution followed by a BatchNorm (BN) with ReLU (Agarap, 2018) activation.
After the final convolution operation, the output  x^{M}  is sent to a block of Linear Depthwise Separable Convolution:




	
 x^{\prime}_{0}=\mathrm{LinearDWS}(x^{M}), 	
	
(2)	


which is composed of a layer of  3\times 3  depthwise convolution followed by a layer of  1\times 1  pointwise convolution:




	
 \begin{split}x^{\prime}_{0,dw}&=\mathrm{ReLU}(\mathrm{BN}(\mathrm{DepthwiseConv2D}(x^{M}))),\\
x^{\prime}_{0}&=\mathrm{Linear}(\mathrm{BN}(\mathrm{PointwiseConv2D}(x^{\prime}_{0,dw}))).\end{split} 	
	
(3)	


DepthwiseConv2D extracts features through spatial filtering per input channel, while PointwiseConv2D is used to project channels output from the depthwise layer by a linear combination of those channels.
Each convolution operation is followed by BatchNorm with a ReLU for depthwise convolution and a Linear activation for pointwise convolution.
The output feature map is forwarded through  R  Residual Linear Bottleneck blocks:




	
 x^{\prime}_{r}=\mathrm{LinearBottleneck}(x^{\prime}_{r-1})+x^{\prime}_{r-1},\quad r=1,2,\dots,R 	
	
(4)	


Each Bottleneck block first shrinks the feature map via a  1\times 1  convolution.
DWS convolution is then applied to remap the output to the same dimension as the input feature map:




	
 \begin{split}x^{\prime}_{r,shrink}&=\mathrm{ReLU}(\mathrm{BN}(\mathrm{PointwiseConv2D}(x^{\prime}_{r-1}))),\\
x^{\prime}_{r}&=\mathrm{LinearDWS}(x^{\prime}_{r,shrink}).\end{split} 	
	
(5)	





Here, instead of using several MaxPool operations, we implement DWS convolutions at the heart of our OnDev-LCT to maintain the spatial information of the input image while building up better representations.
The amount of computations can also be drastically reduced as DWS breaks the standard convolution operation, i.e., channel-wise and spatial-wise computations, into two separate layers.
Moreover, the Bottleneck structure reduces the number of parameters and computation costs while preventing information loss of using non-linear functions, such as ReLU (Agarap, 2018)).
The idea of residual blocks is to make our model as thin as possible by increasing the depth with fewer parameters while improving the ability to effectively train a lightweight vision transformer.
At the end of the LCT tokenization step, encoded patches are reshaped to be processed through  L  blocks of LCT encoder:




	
 x^{\prime}_{R}\in\mathbb{R}^{H_{R}\times W_{R}\times C_{R}}\Rightarrow z_{0}\in\mathbb{R}^{HW\times D}, 	
	
(6)	


where  C_{R}=D  is the dimension of the input embedding  z_{0} .






 Refer to caption 
(a) For 10 clients ( \beta=0.1 )


 Refer to caption 
(b) For 10 clients ( \beta=0.5 )


 Refer to caption 
(c) For 10 clients ( \beta=5 )


 Refer to caption 
(d) For 50 clients ( \beta=0.1 )


 Refer to caption 
(e) For 50 clients ( \beta=0.5 )


 Refer to caption 
(f) For 50 clients ( \beta=5 )



Figure 4: Detailed data partitions on CIFAR-10 dataset using Dirichlet distribution. Smaller  \beta  corresponds to higher data heterogeneity. Best viewed in color.




ViT-based LCT encoder



We construct our LCT encoder by following the encoder design of the original ViT (Dosovitskiy et al., 2021), which comprises MHSA and MLP blocks:




	
 \displaystyle z^{\prime}_{l} 	
 \displaystyle=\mathrm{MHSA}(\mathrm{LN}(z_{l-1}))+z_{l-1},\quad l=1,2,\dots,L 	
	
(7)	


	
 \displaystyle z_{l} 	
 \displaystyle=\mathrm{MLP}(\mathrm{LN}(z^{\prime}_{l}))+z^{\prime}_{l},\quad l=1,2,\dots,L 	
	
(8)	


The MHSA block in the encoder receives the input embedding  z_{0}  in the form of three parameters Query ( Q ), Key ( K ), and Value ( V ).
Self-attention (SA) begins by computing the dot products of the Query with all Keys and applying a softmax function to obtain the attention weights on the Values.
Multi-head enables the multiple calculations of self-attention in parallel with  h  independent attention heads:




	
 \mathrm{MHSA}(Q,K,V)=\mathrm{Concat}(\mathrm{SA_{1}},\mathrm{SA_{2}},\dots,\mathrm{SA_{h}}). 	
	
(9)	





With the multi-head self-attention (MHSA), our model can capture long-range positional information as each head can pay attention to different parts of the input embedding and capture different contextual information by calculating the associations between image patches in a unique way.
The MLP block contains two layers with GELU
  - rev_ev_03e875cc2a43e871b38619ce · wrk_97d037bdd2e6159eb4f68720 · parsed_8bd5a0e3a1618bac27ff882b [32000, 40000):  (Hendrycks and Gimpel, 2016) activation and dropouts.
LayerNorm (LN) is applied before each component of the encoder to prevent its values from changing abruptly, improving the training performance.
A residual connection is also applied to route the information between the components.
Then, the final output sequence  z_{L}  is forwarded to the sequence pooling (SeqPool) layer.






Classifier



We apply SeqPool (Hassani et al., 2021) over the output sequence  z_{L}  to eliminate the use of learnable class token:




	
 z=\sigma(\mathrm{FC}(\mathrm{LN}(z_{L})))\times z_{L}, 	
	
(10)	


where LayerNorm (LN) is applied before passing the sequence to the fully connected (FC) layer, then attention weights are added by a softmax function  \sigma .
As the output sequence contains relevant information across different parts of the input embedding, preserving this information via attention weights can improve the model performance with no additional parameters compared to the class token and thus significantly reduce the computation overhead.
Eventually, the output  z  is sent to a single-layer classifier:




	
 y=\mathrm{FC}(z), 	
	
(11)	


where  y  is the final classification output of our OnDev-LCT.








5 Experiments



In this section, we analyze the performance of our OnDev-LCTs over existing lightweight vision models by conducting extensive experiments on multiple image datasets in both centralized and federated learning scenarios.




Datasets



We conduct extensive experiments on six image classification datasets: CIFAR-10, CIFAR-100 (Krizhevsky et al., 2009), MNIST (Deng, 2012), Fashion-MNIST (Xiao et al., 2017), EMNIST-Balanced (Cohen et al., 2017), and FEMNIST (Caldas et al., 2018).
Since our study focuses on edge devices with limited resources for tackling vision tasks in low-data regimes, we do not use additional pre-training data for all experiments.
CIFAR-10 and CIFAR-100 (Krizhevsky et al., 2009) datasets consist of 50,000 training samples and 10,000 test samples of  32\times 32  RGB images in 10 and 100 classes, respectively.
MNIST (Deng, 2012) and Fashion-MNIST (Xiao et al., 2017) datasets contain 60,000 training samples and 10,000 test samples of  28\times 28  single-channel images in 10 classes.
EMNIST-Balanced (Cohen et al., 2017) contains 112,800 training samples and 18,800 test samples of  28\times 28  single-channel handwritten character images in 47 balanced classes.
We use the original training and test sets of each dataset for the centralized scenario while dividing the training sets into 10 and 50 client data partitions for the FL scenarios.
To control the level of data heterogeneity for each partition, we adjust the concentration parameter  \beta  of the Dirichlet distribution (Ferguson, 1973) from  \{0.1,0.5,5\} , where smaller  \beta  corresponds to a higher degree of data heterogeneity.
Using this partitioning strategy, each FL client may have relatively few or no data samples in certain classes.
Figure 4 visualizes the data distribution of 10 and 50 FL clients for the CIFAR-10 dataset.
Additionally, we evaluate the effectiveness of our OnDev-LCTs in realistic non-IID settings by using the Federated Extended MNIST (FEMNIST) dataset provided by the LEAF benchmark (Caldas et al., 2018).
The FEMNIST dataset is commonly used in the FL literature, as it is designed to replicate practical FL scenarios for multi-class (i.e., 62 classes) image classification by naturally partitioning the total of 805,263 data samples in Extended MNIST (EMNIST) (Cohen et al., 2017) dataset into 3,550 clients based on the writer of the digit or character.
To align with prior FL works (Caldas et al., 2018; Wu et al., 2021b; Chen et al., 2022a; Shi et al., 2022), we sub-sample 5% of the total data (approximately 180 clients) and split it into 80% for training and 20% for testing per client.







Model	
#Trans	
#Convs	
Patch	
Pos_Emb	
SeqPool	
#Params	


ViT-Lite-1/16	
1	
✗	
 16\times 16 	
✓	
✗	
0.25M	


ViT-Lite-2/16	
2	
✗	
 16\times 16 	
✓	
✗	
0.27M	


ViT-Lite-1/8	
1	
✗	
 8\times 8 	
✓	
✗	
0.42M	


ViT-Lite-2/8	
2	
✗	
 8\times 8 	
✓	
✗	
0.45M	


ViT-Lite-1/4	
1	
✗	
 4\times 4 	
✓	
✗	
1.21M	


ViT-Lite-2/4	
2	
✗	
 4\times 4 	
✓	
✗	
1.23M	


CCT-2/2	
2	
2	
✗	
✓	
✓	
0.28M	


CCT-4/2	
4	
2	
✗	
✓	
✓	
0.48M	


OnDev-LCT-1/1	
1	
1	
✗	
✗	
✓	
0.21M	


OnDev-LCT-2/1	
2	
1	
✗	
✗	
✓	
0.31M	


OnDev-LCT-4/1	
4	
1	
✗	
✗	
✓	
0.51M	


OnDev-LCT-8/1	
8	
1	
✗	
✗	
✓	
0.91M	


OnDev-LCT-1/3	
1	
3	
✗	
✗	
✓	
0.25M	


OnDev-LCT-2/3	
2	
3	
✗	
✗	
✓	
0.35M	


OnDev-LCT-4/3	
4	
3	
✗	
✗	
✓	
0.55M	


OnDev-LCT-8/3	
8	
3	
✗	
✗	
✓	
0.95M	




Table 1: Detailed architecture of transformer-based model variants. We follow the implementation of Hassani et al. (2021) for ViT-Lite variants.




Implementation details



We implement our experiments using the TensorFlow (Abadi et al., 2015) framework.
All experiments are conducted on a single NVIDIA RTX 3080 GPU with 10 GB memory.
We consider two client sampling strategies for experiments in FL scenarios (except for the FEMNIST dataset): (1) we sample 10 clients where all the clients participate in every FL round, (2) we sample 50 clients and randomly choose 10 clients to participate in each FL round.
For CIFAR-10 and CIFAR-100 (Krizhevsky et al., 2009), we train each model for 200 epochs in centralized experiments and conduct 60 communication rounds for the FL scenario with 10 clients and 100 rounds for the FL scenario with 50 clients, with each client training for 5 local epochs.
For other datasets, except for FEMNIST, we train each model for 50 epochs in centralized experiments and conduct 30 communication rounds for the FL scenario with 10 clients and 60 rounds for the FL scenario with 50 clients, with each client training for 3 local epochs.
For FL experiments with the FEMNIST dataset, we conduct 120 communication rounds, with each client training for 3 local epochs per round.
During the communication rounds, we randomly select  C  clients to participate in training, considering three different settings of  C\in\{5,10,2\sim 10\} , which simulate common scenarios where clients may be offline or have limited connectivity to participate in every round.
The setting 2  \sim  10 represents the number of clients selected in each round, varying from 2 clients to 10 clients.
We conduct 5 separate runs for each centralized experiment and report the best accuracy values.
For FL, reported values are the best median values from the last 5 FL rounds of 3 separate runs.






Model variants and baselines



We explore several variants of OnDev-LCT by tuning the number of LCT encoders and the number of standard convolutions in the LCT tokenizer.
For instance, “OnDev-LCT-2/3" specifies a variant with 2 LCT encoders and 3 standard convolutions.
We compare the performance of our OnDev-LCTs with existing lightweight vision models as baselines.
For pure CNN baselines, we implement small-sized variants of ResNet (He et al., 2016) and MobileNetv2 (Sandler et al., 2018), which are specially designed for CIFAR, denoted by “ResNet- r " where  r  is the number of layers and “MobileNetv2/ \alpha " where  \alpha  is the width multiplier, respectively.
Following (Hassani et al., 2021), we design several “ViT-Lite" model variants with pure backbones of the vision transformer (Dosovitskiy et al., 2021) by varying numbers of transformer layers and patch sizes.
We also implement small “CCT" variants (Hassani et al., 2021) (only with  3\times 3  convolution kernels), denoted with the number of transformer encoders followed by the number of convolutional blocks.
For all the transformer-based models, we set the embedding dimension as 128 and use 4 attention heads.
Table 1 shows the detailed architecture of transformer-based model variants.







Model Family	



CIFAR	


10	

	



CIFAR	


100	

	
MNIST	



Fashion	


MNIST	

	



EMNIST	


Balanced	

	
FEMNIST	



Optimizer	


Type	

	


ResNet	
 5\mathrm{e}{-3} 	
 5\mathrm{e}{-3} 	
 5\mathrm{e}{-3} 	
 5\ma
  - rev_ev_bb431b69a4fb79a588e9fd00 · wrk_fe291d0051a470005c51ce80 · abs_d639ab20ef0007de4cf53064 [0, 1319): This paper proposes a novel two-stage framework for emotion recognition using EEG data that outperforms state-of-the-art models while keeping the model size small and computationally efficient. The framework consists of two stages; the first stage involves constructing efficient models named EEGNet, which is inspired by the state-of-the-art efficient architecture and employs inverted-residual blocks that contain depthwise separable convolutional layers. The EEGNet models on both valence and arousal labels achieve the average classification accuracy of 90%, 96.6%, and 99.5% with only 6.4k, 14k, and 25k parameters, respectively. In terms of accuracy and storage cost, these models outperform the previous state-of-the-art result by up to 9%. In the second stage, we binarize these models to further compress them and deploy them easily on edge devices. Binary Neural Networks (BNNs) typically degrade model accuracy. We improve the EEGNet binarized models in this paper by introducing three novel methods and achieving a 20\% improvement over the baseline binary models. The proposed binarized EEGNet models achieve accuracies of 81%, 95%, and 99% with storage costs of 0.11Mbits, 0.28Mbits, and 0.46Mbits, respectively. Those models help deploy a precise human emotion recognition system on the edge environment.
  - rev_ev_75fe2adebe18024280f2fbfa · wrk_40e2f5bf63b1f5e6e99812c4 · abs_94ad1904961177980b41c9cc [0, 924): Text detection in natural images is a challenging but necessary task for many applications. Existing approaches utilize large deep convolutional neural networks making it difficult to use them in real-world tasks. We propose a small yet relatively precise text extraction method. The basic component of it is a convolutional neural network which works in a fully-convolutional manner and produces results at multiple scales. Each scale output predicts whether a pixel is a part of some word, its geometry, and its relation to neighbors at the same scale and between scales. The key factor of reducing the complexity of the model was the utilization of depthwise separable convolution, linear bottlenecks, and inverted residuals. Experiments on public datasets show that the proposed network can effectively detect text while keeping the number of parameters in the range of 1.58 to 10.59 million in different configurations.

### NP-2 · 比较证据不足，尚不能作出新颖性判断

提出在窄瓶颈层中移除非线性变换的设计，以避免低维表示中的信息损失；非线性处理保留在扩展后的高维中间表示上。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有卡片对两项结构特征提供了部分依据：两篇文献分别报告窄低维层采用线性变换，且非线性激活出现在后续高维层或路径中。但现有判断均未确认该安排是否以避免窄表示的信息损失、维持表示能力为设计机制；另两篇关于线性瓶颈网络或梯度秩的材料也不足以判定完整组合。因而无法据此判断目标设计是否已由单篇文献披露，或其关键机制是否构成差异。  
**置信度：** 0.42  
**报告摘要：** 已有研究分别讨论线性瓶颈与高维非线性层的配置。《Rethinking Bottleneck Structure for Efficient Mobile Network Design》说明降维层后不加激活，并在高维路径的部分层设置激活；《How far can we go without convolution: Improving fully-connected networks》也采用线性低维层与含非线性激活的高维层交错。两者与本查新点在层级配置上有相似之处，但现有材料未确认该配置是否以避免窄表示的信息损失、并借助高维非线性维持表示能力为完整机制。其他文献主要研究线性瓶颈网络性质或梯度秩，不能补足这一机制判断。因此，现有证据不足以判断目标设计的完整机制是否已由单篇文献披露，尚不能作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_f4b40dd93e6e58422e908cbc：已读材料包括摘要、引言及方法部分，足以有限比较该文的沙漏块结构和激活配置：文中明确说明降维点卷积后不加激活，并在高维路径的首个深度卷积后及末端点卷积后设置激活；同时说明深度卷积被置于高维空间。材料未确认高维激活空间中的非线性处理是否用于维持表示能力这一完整机制，且所读正文并非全文。
F1：方法部分明确称降维层（第一个点卷积）后不添加激活，并将激活安排在首个深度卷积后及末端点卷积后；这确认了降维后的窄表示不施加非线性激活。
F2：文中结构表及激活说明确认高维路径中的首个深度卷积后和末端点卷积后使用激活，且深度卷积位于高维空间；但未明确确认这些高维非线性处理是为维持表示能力，故仅能确认部分机制。 (cards: card_07df92e13317eb7c83ddc16d)
  - wrk_c4e341e224ca87d9adbf1f2d：已读摘要及正文片段确认该文由作者提出并采用线性低维层与含 ReLU 或 sigmoid 激活的高维层交错的结构；正文还说明线性层位于两个 ReLU 层之间，并讨论其对梯度更新和参数量的影响。这些材料可用于比较线性瓶颈及高维激活层的结构安排，但未明确说明该设计是为避免窄低维表示的信息损失，也未确认高维激活空间承载非线性处理是为了维持表示能力。
F1：正文直接称作者的做法是在含 ReLU 或 sigmoid 激活的高维稀疏层之间交错线性低维层，并给出线性层位于两个 ReLU 层之间的结构式；这确认了低维瓶颈为线性层、非线性激活不施加于该线性层输出。
F2：正文确认线性低维层与含 ReLU 或 sigmoid 激活的高维层交错，因而确认高维层承载非线性激活；但已读材料未明确说明该安排旨在维持表示能力，或将其与避免低维表示的信息损失相联系。 (cards: card_c14f05cdb77d6eb150306e22)
  - wrk_9151974712d82645e080f50f：已读摘要及正文片段可确认该文研究的是线性激活瓶颈网络，并分析非瓶颈层宽度趋于无穷时网络函数关于权重的多线性近似；正文还明确给出瓶颈宽度远小于非瓶颈宽度的设定。材料未确认在窄表示上移除非线性、同时在扩展高维激活空间保留非线性处理的设计；相关机制与表示能力目的仍未见说明。
F1：正文将所研究网络界定为具有线性激活的网络，并给出含窄瓶颈层的线性网络形式；这确认了线性网络设定，但未说明其是否是为避免窄低维表示的信息损失而专门移除该处非线性，故不足以确认该特征的必要机制。
F2：已读正文讨论线性激活网络及其瓶颈宽度、参数函数多线性化，并提及首个网络块可采用非线性激活的扩展结果；但未说明在扩展后的高维激活空间承载非线性变换，也未确认其用于维持表示能力，因此该机制无法判断。 (cards: card_5aea8478b7161ede76740b30)
  - wrk_fee6dfb6751509074f313d3f：已读摘要及正文涵盖理论方法、线性网络梯度秩界、Leaky-ReLU 激活分析、瓶颈层实验和讨论，可用于有限比较：文献明确研究线性激活网络中的瓶颈层及非线性激活对梯度秩的影响，并报告瓶颈层实验。但已读内容没有确认其在窄低维表示上专门移除非线性，也没有描述在扩展后的高维激活空间承载非线性处理的机制；文献讨论的重点是梯度秩而非该设计的信息损失动机。
F1：正文将全线性网络定义为各层激活函数均为恒等映射，并分析瓶颈层对梯度秩的影响；实验也比较线性网络中的瓶颈层。然而，这些内容未确认线性变换专门用于窄低维表示、且非线性仅从该表示移除，故不足以判断该特征的完整机制。
F2：正文讨论并分析 Leaky-ReLU 非线性对激活矩阵及秩估计的影响，但未说明非线性处理被安排在扩展后的高维激活空间，也未确认这种安排用于维持表示能力；因此无法判断该特征。 (cards: card_085a322a8703ae934481b785)

**原文核验证据：**
  - rev_ev_bd6b1021bd371590caefe85f · wrk_f4b40dd93e6e58422e908cbc · parsed_be6240b2bf80b9d4742f1daf [0, 8000): 
Rethinking Bottleneck Structure for Efficient 

Mobile Network Design



Daquan Zhou
††thanks: Authors contributed equally.††thanks: Work done during an internship at Yitu Tech.
Affiliation: National University of Singapore, Singapore

Affiliation: Yitu Technology 

E-mail {zhoudaquan21,andrewhoux}@gmail.com, elefjia@nus.edu.sg, {yunpeng.chen, shuicheng.yan}@yitu-inc.com

  
Qibin Hou∗

Affiliation: National University of Singapore, Singapore

  
Yunpeng Chen

Affiliation: Yitu Technology 

E-mail {zhoudaquan21,andrewhoux}@gmail.com, elefjia@nus.edu.sg, {yunpeng.chen, shuicheng.yan}@yitu-inc.com

  
Jiashi Feng

Affiliation: National University of Singapore, Singapore

  
Shuicheng Yan

Affiliation: Yitu Technology 

E-mail {zhoudaquan21,andrewhoux}@gmail.com, elefjia@nus.edu.sg, {yunpeng.chen, shuicheng.yan}@yitu-inc.com



Abstract

    
The inverted residual block is dominating architecture design for mobile networks recently.
It changes the classic residual bottleneck by introducing two design rules: learning inverted residuals and
using linear bottlenecks.
In this paper, we rethink the necessity of such design changes and find it may bring risks of information loss and gradient confusion.
We thus propose to flip the structure and present a novel
bottleneck design, called the sandglass block, that performs identity mapping and spatial transformation at higher dimensions and thus alleviates information loss and gradient confusion effectively.
Extensive experiments demonstrate that, different from the common belief, such bottleneck
structure is more beneficial than the inverted ones for mobile networks.
In ImageNet classification, by simply replacing the inverted residual block with our sandglass block without increasing parameters and computation,
the classification accuracy can be improved by more than 1.7% over MobileNetV2.
On Pascal VOC 2007 test set, we observe that there is also 0.9% mAP improvement in object detection.
We further verify the effectiveness of the sandglass block by adding it into the search space of neural architecture search method DARTS.
With 25% parameter reduction, the classification accuracy is improved by 0.13% over previous DARTS models.
Code can be found at: https://github.com/zhoudaquan/rethinking_bottleneck_design.

  



Keywords: 
sandglass block; residual block; efficient architecture design; image classification



1 Introduction



 Refer to caption MobileNetV2-1.4MobileNetV2-1.0MobileNetV2-0.75MobileNetV2-0.5MobileNeXt-1.4MobileNeXt-1.0MobileNeXt-0.75MobileNeXt-0.5Method#Param.M-addsAcc.MobileNetV2-1.46.9M690M74.9%MobileNeXt-1.46.1M590M76.1%MobileNetV2-1.03.5M300M72.3%MobileNeXt-1.03.4M300M74.0%MobileNetV2-0.752.6M150M69.9%MobileNeXt-0.752.5M210M72.0%MobileNetV2-0.51.7M97M65.4%MobileNeXt-0.51.8M110M67.7%


Figure 1: 
Top-1 classification accuracy comparisons between the proposed MobileNeXt and MobileNetV2 [31].
We use different width multipliers to trade-off between model complexity and accuracy. Here, four widely-used multipliers are chosen, including 0.5, 0.75, 1.0, and 1.4. As can be seen, under each width multiplier, our MobileNeXt surpasses the MobileNetV2
baseline by a large margin, especially for the models with less learnable parameters.



A common belief behind the design principles of most popular light-weight models (either manually designed or automatically searched) [31, 27, 35, 36]
is to adopt the inverted residual block [31].
Compared to the classic residual bottleneck block [12, 14], this block shifts the identity mapping from high-dimensional representations to low-dimensional ones (i.e., the bottlenecks).
However, connecting identity mapping between thin bottlenecks
would inevitably lead to information loss since the residual
representations are compressed as shown in Figure 2(b).
Moreover, it would also weaken the propagation capability of gradients across layers, due to gradient confusion arising from the narrowed feature dimensions, and hence affect the training convergence and model performance [32].
Therefore, despite the wide use of the inverted residual block,
how to design residual blocks for mobile devices is very worthy of
studying.




In this paper, in view of the above concerns, we rethink the rationality of shifting from the classic bottleneck structure (Figure 2(a)) to the popular inverted residual block (Figure 2(b)) in developing mobile networks.
In particular, we consider the following three fundamental questions.
(i) What are the effects if we position the identity mapping (i.e., shortcuts) at the high-dimensional representations as done in the classic bottleneck structure?
(ii) While the linear activation can reduce information loss, should it only be applied to the bottlenecks?
(iii) The previous questions remind us of the classic bottleneck structure which suffers high computational complexity.
This cost can be reduced by replacing the dense spatial convolutions with depthwise ones, but, regarding the bottlenecks, should the depthwise convolution be still added in the low-dimensional bottleneck as conventional?




Motivated by the above questions, we present and evaluate a new bottleneck design, termed the sandglass block.
Unlike the inverted residual block that builds shortcuts between linear bottlenecks, our sandglass block puts shortcut connections between linear high-dimensional representations, as shown in Figure 2(c).
Such structure preserves more information delivered
between blocks compared to the inverted residual block and propagates more gradients backward to better optimize network training because of the high-dimensional residuals [32].
Furthermore, to learn more expressive spatial representation,
instead of putting the spatial convolutions in the bottleneck with compressed channels,
we propose to apply them in the expanded high dimensional feature space,
which we find is an effective way of improving the model performance.
In addition, we maintain the channel reduction and expansion process
with pointwise convolutions to reduce computational cost.
This makes our block quite different from the inverted residual block but more similar to the classic residual bottleneck.




We stack the sandglass blocks in a modularized way to build the proposed MobileNeXt.
Our network achieves more than 1.7% top-1 classification accuracy improvement over MobileNetV2 on ImageNet with slightly less computation and a comparable number of parameters as shown in Figure 1.
When applying the sandglass block on the EfficientNet topology to replace the inverted residual block, the resulting model surpasses the previous state-of-the-art by 0.5% with a comparable amount of computation but 20% parameter reduction.
Particularly, in object detection, when taking SSDLite [25, 31]
as the object detector, using our MobileNeXt as backbone gains 0.9% in mAP on the Pascal VOC 2007 test set over MobileNetV2.
More interestingly, we also experimentally find the proposed sandglass block can be used to enrich the search space of neural architecture search algorithms [24].
By adding the sandglass block into the search space as a ‘super’ operator,
without changing the search algorithm, the resultant model can improve classification accuracy by 0.13% but with 25% less parameters compared to models searched from the vanilla space.




Figure 2: 
Conceptual diagram of different residual bottleneck blocks.
(a) Classic residual block with bottleneck structure [13].
(b) Inverted residual block [31].
(c) Our proposed sandglass block.
We use thickness of each block to represent the corresponding relative number of channels.
As can be seen, compared to the inverted residual block, the proposed residual block reverses the
thought of building shortcuts between bottlenecks
and adds depthwise convolutions (detached blocks) at both ends of the residual path, both of which are found crucial for performance improvement.



In summary, we make the following contributions in this paper:





• 

Our results advocat
  - rev_ev_dd06ef62c983da5acf256fe8 · wrk_f4b40dd93e6e58422e908cbc · parsed_be6240b2bf80b9d4742f1daf [8000, 16000): e a rethinking of the bottleneck structure for mobile network design. It seems that the inverted residuals are not so advantageous over the bottleneck structure as commonly believed.




• 

Our study reveals that building shortcut connections along higher-dimensional feature space could promote model performance.
Moreover, depthwise convolutions should be conducted in the high dimensional space for
learning more expressive features and learning linear residuals is also crucial for bottleneck structure.




• 

Based on our study, we propose a novel sandglass block, which substantially extends the classic bottleneck structure.
We experimentally demonstrate that this structure is more suitable for mobile applications in terms of both accuracy and efficiency and
can be used as ‘super’ operators in architecture search algorithms for better architecture generation.










2 Related Work



Modern deep neural networks are mostly built by stacking building blocks, which are designed based on either the classic residual block with bottleneck structure [12] or the inverted residual block [31].
In this section, we categorize all related networks based on above two types of building blocks and briefly describe them below.




Classic residual bottleneck blocks
The bottleneck structure was first introduced in
ResNet [12].
A typical bottleneck structure consists of three convolutional layers: an  1\times 1  convolution for channel reduction,
a  3\times 3  convolution for spatial feature extraction, and
another  1\times 1  convolution for channel expansion.
A residual network is often constructed by stacking a sequence of such residual blocks.
The bottleneck structure was further developed in later works by widening the channels in each convolutional layer [42], applying group convolutions to the middle
bottleneck convolution for aggregating richer feature representations [40], or introducing attention based modules
to explicitly model inter-dependencies between channels [18, 23].
There are also other works [3, 38]
combining residual blocks with dense connections to boost the performance.
However, in spite of the success in heavy-weight network design,
it is rarely used in light-weight networks due to the model complexity.
Our work demonstrates that by reasonably adjusting the residual block, this kind of classic bottleneck structure is also suitable for light-weight networks and can yield state-of-the-art results.




Inverted residual blocks The inverted residual block, which was first introduced in MobileNetV2 [31], reverses the idea of the classic bottleneck structure and connects shortcuts between linear bottlenecks.
It largely improves performance and optimizes the model complexity compared to the classic
MobileNet [17] which is composed of a sequence of  3\times 3  depthwise separable convolutions.
Because of high efficiency, the inverted residual block has been widely adopted in the later mobile network architectures.
ShuffleNetV2 [27] inserts a channel split module before the inverted residual block and adds another channel shuffle module after it.
In HBONet [22], down-sampling operations are introduced into inverted residual blocks for modeling richer spatial information.
MobileNetV3 [16] proposes to search for optimal activation functions and the expansion rate of inverted residual blocks at each stage.
More recently, MixNet [37] proposes to search for optimal kernel sizes of the depthwise separable convolutions in the inverted residual block.
EfficientNet [36] is also based on the inverted residual block but differently it uses a scaling method to control the network weight in terms of input resolution,
network depth, and network width.
Different from all the above approaches, our work advances the standard bottleneck structure
and demonstrates the superiority of our building block over the inverted residual block in mobile settings.




Model compression and neural architecture search
Model compression algorithms are effective for removing redundant parameters for neural networks, such as network pruning [26, 11, 30, 2], quantization [19, 5], factorization [43, 20], and knowledge distillation [15].
Despite efficient networks, the performance of the
compressed networks is still closely related to the
original networks’ architectures.
Thus, designing more efficient network architectures is essential for yielding efficient models.
Neural architecture search achieves so by automatically searching efficient network architectures [35, 1, 9].
However, the search space requires human expertise and the performance of the searched networks is largely dependent upon the designed search space as pointed out in [41, 6]. In this paper, we show that our proposed building block is complementary to existing search space design principles and can further improve the performance of searched networks if added to existing search spaces.






3 Method



In this section, we first review some preliminaries about the bottleneck structure widely used in previous residual networks
and then describe our proposed sandglass block and
network architecture.




3.1 Preliminaries



Residual block with bottleneck structure
The classic residual block with bottleneck structure [12],
as shown in Figure 2(a), consists of two  1\times 1  convolution layers
for channel reduction and expansion respectively and one  3\times 3  convolution layer between them for spatial information encoding.
In spite of its success in heavy-weight network design [12],
this conventional bottleneck structure is not suitable for building
light-weight neural networks because of its large amount of parameters
and computation cost in the standard  3\times 3  convolutional layer.




Depthwise separable convolutions
To reduce computational cost and make the network more efficient, depthwise separable convolutions [4, 17] are developed
to replace the standard one.
As demonstrated in [4], a convolution with a  k\times k\times M\times N 
weight tensor, where  k\times k  is the kernel size and  M  and  N 
are the number of input and output channels respectively,
can be factorized into two convolutions.
The first is an  M -channel  k\times k  depthwise (a.k.a channel-wise)
convolution to learn the spatial correlations among
locations within each channel separately.
The second is a pointwise convolution
that learns to linearly combine channels to
produce new features.
As the combination of a pointwise convolution and a
 k\times k  depthwise convolution has significantly
less parameters and computations,
using depthwise separable convolutions in basic building blocks can remarkably reduce the parameters and computational cost. Our proposed architecture also adopts such separable convolutions.




Inverted residual block
The inverted residual block is specifically tailored for mobile devices, especially
those with limited computational resource budget.
More specifically, unlike the classic bottleneck structure
as shown in Figure 2(a), to save computations,
it takes as input a low-dimensional compressed
tensor and expands it to a higher dimensional one by a
pointwise convolution. Then it applies depthwise
convolution for spatial context encoding, followed by another
pointwise convolution to generate a low-dimensional feature
tensor as input to the next block.
The inverted residual block presents two distinct architecture designs for gaining efficiency without suffering too much performance drop: the shortcut connection is put between the low-dimensional bottlenecks
if necessary (as shown in Figure 2(b)); and linear bottleneck is adopted.




Despite good performance [31],
in inverted residual blocks, feature maps encoded
by the intermediate expansion layer should be
first projected to low-dimensional ones, which may not preserve enough useful information
due to channel compression.
Moreover, recent studies have unveiled that wider architecture is more favorable for alleviating gradient
confusion [32] and hence can im
  - rev_ev_d53df926369db5bac0d902a6 · wrk_f4b40dd93e6e58422e908cbc · parsed_be6240b2bf80b9d4742f1daf [16000, 24000): prove
network performance.
Putting shortcut connections between bottlenecks may prevent
the gradients from top layers from being successfully propagated to bottom layers during model training because of the low-dimensionality of representations between adjacent inverted residual blocks.






3.2 Sandglass Block



In view of the aforementioned limitations of the inverted
residual block, we rethink its design rules and present a
sandglass block that can tackle the above issues
by flipping the thought of inverted residuals.




Our design principle is mainly based on the following insights:
(i) To preserve more information from the bottom layers when transiting to the top layers and to facilitate the
gradients propagation across layers, the shortcuts should be
positioned to connect high-dimensional representations.
(ii) Depthwise convolutions with small kernel size (e.g.,  3\times 3 )
are light-weight, so we can appropriately apply a couple of depthwise convolutions onto the higher-dimensional features such that richer spatial information can be encoded to generate more expressive representations.
We elaborate on these design considerations in the following.




Rethinking the positions of expansion and reduction layers Originally, the inverted residual block performs expansion at first and then reduction.
Based on the aforementioned design principle,
to make sure the shortcuts connect high-dimensional representations,
we propose to reverse the order of the two pointwise convolutions first.
Let  \mathbf{F}\in\mathbb{R}^{D_{f}\times D_{f}\times M} 
be the input tensor and  \mathbf{G}\in\mathbb{R}^{D_{f}\times D_{f}\times M}  the output tensor of a building block11
              1
              
              
              
            For simplicity, we assume that the input and output of the building block share the same number of channels and resolution..
We do not consider the depthwise convolution and activation layers at this moment.
The formulation of our building block can be written as follows:




	
 \mathbf{G}=\phi_{e}(\phi_{r}(\mathbf{F}))+\mathbf{F}, 	
	
(1)	


where  \phi_{e}  and  \phi_{r}  denote the two pointwise convolutions
for channel expansion and reduction, respectively.
In this way, we can keep the bottleneck in the middle of
the residual path for saving parameters and computation cost.
More importantly, this allows us to use the shortcut connection to connect representations with a large number of channels instead of the bottleneck ones.




High-dimensional shortcuts Instead of putting the
shortcut between bottlenecks, we put the shortcuts between higher-dimensional representations as shown in Figure 3(b).
The ‘wider’ shortcut delivers more information from the input
 \mathbf{F}  to the output  \mathbf{G}  compared to the
inverted residual block and allows more gradients to propagate across multiple layers.




Figure 3: Different types of residual blocks.
(a) Classic bottleneck structure with depthwise spatial convolutions.
(b) Our proposed sandglass block with bottleneck structure.
To encode more expressive spatial information, instead of adding depthwise convolutions in the bottleneck, we propose to move them to the ends of the residual path, which have high-dimensional representations.



Learning expressive spatial features
Pointwise convolutions can be used to encode the inter-channel information but fail to capture spatial information.
In our building block, we follow previous mobile networks
and adopt depthwise spatial convolutions to encode spatial
information.
The inverted residual block adds depthwise convolutions
between pointwise convolutions to learn expressive spatial
context information.
However, in our case, the position between two pointwise
convolutions is the bottleneck.
Directly adding depthwise convolutions in the bottleneck
as shown in Figure 3(a) makes them have fewer filters and thus, less spatial information can be encoded.
We experimentally find that this structure largely degrades
the performance compared to MobileNetV2 by more than 1%.




Regarding the positions of the pointwise convolutions,
instead of directly putting the depthwise convolution between
the two pointwise convolutions, we propose to add depthwise
convolutions at the ends of the residual path as shown in
Figure 3(b).
Mathematically, our building block can be formulated as follows:




	
 \displaystyle\mathbf{\hat{G}} 	
 \displaystyle=\phi_{1,p}\phi_{1,d}(\mathbf{F}) 	
	
(2)	


	
 \displaystyle\mathbf{G} 	
 \displaystyle=\phi_{2,d}\phi_{2,p}(\mathbf{\mathbf{\hat{G}}})+\mathbf{F} 	
	
(3)	


where  \phi_{i,p}  and  \phi_{i,d}  are the  i -th pointwise
convolution and depthwise convolution, respectively.
In this way, since both depthwise convolutions
are conducted in high-dimensional spaces, richer feature
representations can be extracted compared to the inverted
residual block.
We will give more explanations on the advantages of
such design.




Table 1: Basic operator description of the proposed
sandglass block. Here, ‘t’ and ‘s’ denote the channel
reduction ratio and the stride, respectively.



   Input dimension   	
   Operator type   	
   Output dimension   	




    D_{f}\times D_{f}\times M    	
   3 \times 3 Dwise conv, ReLU6   	
    D_{f}\times D_{f}\times M    	


    D_{f}\times D_{f}\times M    	
   1 \times 1 conv, linear   	
    D_{f}\times D_{f}\times\frac{M}{t}    	


    D_{f}\times D_{f}\times\frac{M}{t}    	
   1 \times 1 conv, ReLU6   	
    D_{f}\times D_{f}\times N    	


    D_{f}\times D_{f}\times N    	
   3 \times 3 Dwise conv, linear, stride =  s    	
    \frac{D_{f}}{s}\times\frac{D_{f}}{s}\times N    	





Activation layers
It has been demonstrated in [31] that using linear bottlenecks can help prevent the feature values from being zeroed and hence reduce information loss.
Following this suggestion, we do not add any activation layer
after the reduction layer (the first pointwise convolutional layer).
It should also be noted that though the output of our
building block is high-dimensional, we empirically find
adding an activation layer after the last convolution can
negatively influence the classification performance.
Therefore, activation layers are only added after the first
depthwise convolutional layer and the last pointwise convolutional layer.
We will give more explanations in our experiments on this.




Block structure
Taking the above considerations, we design a novel residual bottleneck block.
The structure details are given in Table 1, and the diagram can also be found in Figure 3(b).
Note that when the input and output have different channel numbers, we do not add the shortcut connection.
For depthwise convolutions, we always use
kernel size  3\times 3  as done in other works [12, 31].
We also utilize batch normalization and ReLU6
activation if necessary during training.




Relation to the inverted and classic residual blocks
Albeit both architectures exploit the bottlenecks,
the design intuition and the internal structure are quite
different.
Our goal is to demonstrate that the idea of building shortcut connections between high-dimensional representations
as in the classic bottleneck structure [12]
is suitable for light-weight networks as well.
To the best of our knowledge, this is the first work
that attempts to investigate the advantages of the classic
bottleneck structure over the inverted residual block for efficient network design.
On the other hand, we also attempt to demonstrate that
adding depthwise convolutions to the ends of the residual path in our structure can encourage the network to learn more expressive spatial information and hence yield better performance.
In our experiment section, we will show more numerical results and provide detailed analysis.






3.3 MobileNeXt Architecture



Based on our sandglass block, we develop a modularized architecture, MobileNeXt.
At the beginning of our network, there is a convolutional layer with 32 output channels.
After that, our sandgla
  - rev_ev_80df6b60b179e13210259381 · wrk_c4e341e224ca87d9adbf1f2d · parsed_ceef0df58d707f2704820406 [0, 8000): 
How far can we go without convolution: Improving fully-connected networks



Zhouhan Lin & Roland Memisevic

Affiliation: Université de Montréal

Affiliation: Canada

Affiliation: {zhouhan.lin, roland.memisevic}@umontreal.ca

  
Kishore Konda

Affiliation: Goethe University Frankfurt

Affiliation: Germany

Email: konda.kishorereddy@gmail.com



Abstract

    
We propose ways to improve the performance of fully connected networks.
We found that two approaches in particular have a strong effect on performance:
linear bottleneck layers
and unsupervised pre-training using autoencoders without hidden unit biases. We show
how both approaches can be related to improving gradient flow and reducing sparsity
in the network.
We show that a fully connected network can yield approximately  70\%  classification
accuracy on the permutation-invariant CIFAR-10 task, which is much higher
than the current state-of-the-art.
By adding deformations to the training data, the fully connected network achieves  78\%  accuracy, which is just  10\%  short of a decent convolutional network.

  






	






1 Introduction



Convolutional neural networks (CNN) have had huge successes since Krizhevsky et al. (2012), especially in computer vision applications.
The main computational idea behind these, weight sharing,
is unfortunately not biologically plausible, and it does not map nicely to
simple, densely parallel hardware designs, which may one day yield lower-energy,
and more efficient ways to run neural networks.
The reason is that weight sharing requires long-range communication,
for example, when distributing derivatives, during learning.




In this paper, we explore the performance that one can possibly achieve with
a neural network without convolutions, in other words, a neural network learning
on “permutation invariant” classification tasks.
We use these as a test-bed for studying alternative architectural design choices beside
convolution, which are biologically plausible and potentially more hardware friendly.
Studying these design choices is relevant also because many tasks and sub-tasks
do not come with any local translation invariance, making them not amenable to
convolution (an example being the hidden layer in a recurrent neural network).




Two architectural choices we found to have a strong impact on performance are
(i) linear bottleneck layers and (ii) pre-training using autoencoders whose hidden units have
no biases. Taken together, these two approaches allow us a network to achieve state-of-the-art
performance on the permutation-invariant CIFAR-10 task 11
            1
            
            
            
          An example implementation that generates the state-of-the-art on this task is available at https://github.com/hantek/zlinnet, and
by adding deformations (thus removing the permutation invariance requirement)
it achieves performance close to the range of that achieved by CNNs.




1.1 Sparsity in neural networks



Both approaches can be viewed from the perspective of sparsity in a neural network.
Sparsity is commonly considered as a desirable property in machine learning models,
and it is often encouraged explicitly as a regularizer.
Unfortunately, in deep, multilayer neural networks sparsity comes at a price:
in common activation functions, such as sigmoid or ReLU, zero (or almost zero)
activations are attained at values where derivatives are zero, too. This prevents derivatives
from flowing through inactive hidden units, and makes the optimization difficult.
Stated in terms of the vanishing gradients problem (e.g., Hochreiter et al. (2001))
this means that for a ReLU activation many Jacobians are diagonal matrices containing
many zeros along the diagonal.




To alleviate this problem, recently several activation functions were proposed,
where zero derivatives do not, or are less likely to, occur.
In the PReLU activation function (He et al., 2015), for example, the zero-derivative
regime is replaced by a learned, and typically small-slope, linear activation.
Another approach is the Maxout activation (Goodfellow et al., 2013), which is defined as
the maximum of several linear activations.
Accordingly, preventing zero-derivatives this way was shown to improve the optimization
and the performance of multilayer networks.
Unfortunately, these methods solve the problem by giving up on sparsity altogether,
which raises the question whether sparsity is simply not as desirable as widely assumed or whether the benefit of the optimization outweigh any detrimental effect on sparsity.
Sparsity also plays a crucial role in unsupervised learning (which can also be
viewed as a way to help the optimization (Saxe et al., 2013)), where these activations have
accordingly never been successfully applied.




This view of sparsity motivates us to revisit a simple, but as we shall show surprisingly
effective, approach to retaining the benefits of sparsity without preventing gradient-flow.
The idea is to inter-leave linear, low-dimensional layers with the sparse,
high-dimensional layers containing ReLU or sigmoid activations.
We show that this approach outperforms equivalent PReLU and Maxout networks on the fully supervised, permutation invariant CIFAR-10 task.




A second detrimental side-effect of sparsity, discussed in more detail in Konda et al. (2014), is that for a ReLU or sigmoid unit to become sparse it typically learns strongly negative bias-terms. In other words, while sparse activations can be useful in terms of
the learning objective (for example, by allowing the network to carve up space
into small regions) it forces the network to utilize bias terms that are not optimal
for the representation encoded in hidden layer activations.
Konda et al. (2014), for example, suggest bias-terms equal to zero
to be optimal and propose a way to train an autoencoder with zero-bias hidden units.
We suggest in Section 3 that
pre-training a network with these autoencoders may be viewed as a way to
orthogonalize subsets of weights in the network,
and show that this yields an additional strong performance improvement.




We shall discuss the motivation for linear bottleneck layers in the next section and pre-training using autoencoders in Section 3, followed by experimental results in Section 4.








2 Linear Bottleneck Layers



One drawback of sparsity in a deep network is that it amounts to data scarcity:
a weight whose post-synaptic unit is off  80\%  of the time will effectively get to see
only  20\%  of the training data.
In lower layers of a convolutional network, this problem is compensated by weight-sharing,
which increases the effective number of training examples (patches in that case) per weight by a
factor of several thousand. In a fully connected layer (more precisely, a layer without
weight sharing) such compensation is not possible and the only way to counter this effect
would be by increasing the training set size.




Sparsity is a common and stable effect in neural networks containing ReLU or sigmoid units,
and it can be related to the fact the biases are driven to zero in response to regularization
(eg., Konda et al. (2014)).
Figure 1 (left) shows the sparsity level attained after training ReLU MLPs. 22
            2
            
            
            
          Two MLPs (1000-2000-3000 units and 2000-2000-2000 units, respectively), trained for  501  epochs on CIFAR-10. Each network was trained once with dropout and once without. For the experiments with dropout, an input noise level of  0.2  and hidden noise level of  0.5  was used. 
The plots show that the sparsity of the hidden presentation increases
with the depth of the network and increase further in the presence of dropout.







 Refer to caption 	
 Refer to caption 	



Figure 1: (left) The sparsity in different layers of two MLPs N1(1000-2000-3000 units) and N2(2000-2000-2000 units) trained with and without dropout on CIFAR-10 dataset.
N1_Crpt, N2_Crpt: Experiments with dropout.
(ri
  - rev_ev_94a8c183d344925a380cc6fe · wrk_c4e341e224ca87d9adbf1f2d · parsed_ceef0df58d707f2704820406 [8000, 16000): ght) Illustration of a network with linear bottleneck layers.


2.1 Linear Layers as Distribution Reshaping



It is well-known that different activation functions work best when the input is
in a reasonable scale, which is the motivation for using pre-processing by mean subtraction and
scaling, for example.
Furthermore, incorporating them into hidden unit activation, can yield further performance
improvements (Ioffe & Szegedy, 2015).




Here, we focus on the distribution over the outputs of a unit.
The output of a linear neuron  Y  with inputs  \vec{X}=(X_{1},X_{2},...,X_{i},X_{N}) 
is given by
 Y=\sum_{i}^{N}{{w}_{i}{X}_{i}}+b, 
where  {w}_{i}  is the entry in the weight vector corresponding to input node  i ,  b  is the bias of the linear neuron, and  N  denotes the input dimension.
Assume the data fed into each input node  {X}_{i}  is independent
and has a finite mean  {\mu}_{i}  and variance  {\sigma}_{i}^{2} .
In the net input to a neuron, the mean and variance of each  {w}_{i}{X}_{i}  term
are tuned by its corresponding weight values:




	
 {\hat{\mu}}_{i}={w}_{i}{\mu}_{i};\quad\quad{\hat{\sigma_{i}}}^{2}={w}_{i}^{2}{\sigma}_{i}^{2} 	
	
(1)	


According to the Lyapunov theorem (DeGroot et al., 1986), if a sequence of random variables with
finite mean and variance are independent but not necessarily identically distributed,
the distribution of the sum:




	
 S=\Big(\sum_{i=1}^{N}{{w}_{i}{X}_{i}}-\sum_{i=1}^{N}{{\hat{\mu}}_{i}}\Big){\Big({\sum_{i=1}^{N}{{\hat{\sigma_{i}}}^{2}}}\Big)}^{-\frac{1}{2}} 	
	
(2)	


tends to standard Gaussian distribution for  N\xrightarrow{}\infty .
If we write  Y  in terms of  S , that is,
 Y={\left({\sum_{i=1}^{N}{{\hat{\sigma_{i}}}^{2}}}\right)}^{\frac{1}{2}}S+b+\sum_{i=1}^{N}{{\hat{\mu}}_{i}} 
we see that  Y  approximates a Gaussian distribution whose mean is  b+\sum_{i=1}^{N}{{\hat{\mu}}_{i}}  and whose variance equals to  \sum_{i=1}^{N}{{\hat{\sigma_{i}}}^{2}} , when the input dimension  N\xrightarrow{}\infty .
For mean-centered data, we have  {\hat{\mu}}_{i}\approx 0 . Thus the actual mean value of  Y  is merely dominated by  b  in which case the p.d.f. of  Y  is:




	
 p_{Lin}\left(y\right)\approx\frac{1}{\sqrt{2\pi\sum_{i=1}^{N}{{\hat{\sigma_{i}}}^{2}}}}{e}^{-\frac{{\left(y-b\right)}^{2}}{2\sum_{i=1}^{N}{{{\hat{\sigma}}_{i}}^{2}}}} 	
	
(3)	


This form of asymptotic distribution holds regardless of the weight  {w}_{i} . That means, no matter how the network is trained, or even not trained, the asymptotic distribution of output of a linear unit tends to be Gaussian.




Since the pre-hidden activation of ReLU is linear it tends to be Gaussian as well. The ReLU activation then simply sets all negative values to zero which yields:




	
 p_{ReLU}\left(y\right)=\begin{cases}\int_{-\infty}^{0}{p_{Lin}\left(y\right)\mathrm{d}y}\cdot\delta(0),y\leq 0\\
p_{Lin}\left(y\right),y>0\end{cases} 	
	
(4)	


where  \delta(0)  is the Dirac delta. The distribution has a delta spike at zero and a Gaussian tail at its positive end (Figure 2).




 Refer to caption 

Figure 2: P.d.f. of ReLU output (left) and zero-bias ReLU output (right). The arrow at zero indicates a delta spike, and the dashed part stands for the probability mass absorbed into that delta spike.



Since the bias controls the intensity of the  \delta(0)  spike, it controls the sparsity of output representation (left plot).
The observation that biases tend to zero motivated Konda et al. (2014) to introduce
a “zero-bias” activation function which uses a fixed threshold followed by
linear activation.
Typically while using zero-bias ReLU, a threshold of 1 is introduced during pre-training stage, and set back to zero while training its subsequent layers and fine-tuning.
The distribution of pre-hidden activity of a zero-bias ReLU stretches equally on both sides of zero. As a result, for zero-bias ReLU activation half of the probability
mass concentrates on a delta spike located at zero, as illustrated it
Figure 2 (right).
While batch normalization alone will push the mean and variance into the optimal range for a
subsequent ReLU unit, it will not resolve the issue that the distribution is peaked at the
negative bias. In fact, the estimate of mean and variance will suffer from the presence
of a highly non-Gaussian distribution.
Typical histograms over hidden unit activations for several activation functions are shown in Figure 3(a).






 Refer to caption 
(a) zero bias ReLU activation


 Refer to caption 
(b) linear layer activation


 Refer to caption 
(c) Sigmoid activation



Figure 3: Histogram of output activation with different types of activation function.




2.2 Derivatives in the Presence of Linear Layers



We now consider the derivatives of a ReLU network.
The activation of the  i -th layer is given by:




	
 \vec{H_{i+1}}=R(w_{i}\vec{H_{i}}+\vec{b_{i}}), 	
	
(5)	


where  R()  is the element-wise activation function.
The back-propagated updates on  w_{i}  will be:




	
 \Delta w_{i}=\delta\circ R^{{}^{\prime}}\left(\vec{H_{i+1}}\right)\cdot\vec{H_{i}} 	
	
(6)	


where  \delta  stands for the down flowing error signal coming from the upper layer,  \circ 
stands for element-wise multiply, and  \cdot  is the product of a vertical vector and
a horizontal vector.
As discussed in Section 2.1, at least 50% (usually much more in practice due to
negative biases)
of the values in the representation  H_{i}  and  H_{i+1}  are typically
equal to zero (cf., Figure 1, left)
making a large fraction of the entries of  \Delta w_{i}  per training case zero.
If we introduce a linear layer between two ReLU layers,




	
 \vec{H_{l}}=w_{l}\vec{H_{i}}+\vec{b_{l}}\quad\vec{H_{i+1}}=R\left(w_{i}\vec{H_{l}}+\vec{b_{i}}\right) 	
	
(7)	


where  \vec{H_{l}}  stands for the output of linear layer, and  w_{l} ,  b_{l}  are the weights and biases in the linear layer, we obtain updates of the form:




	
 \Delta w_{l}=\delta_{l}\cdot\vec{H_{i}}\;,\;\;\;\;\Delta w_{i}=\delta\circ R^{{}^{\prime}}\left(\vec{H_{i+1}}\right)\cdot\vec{H_{l}} 	
	
(8)	


where  \delta_{l}  is the error signal passed to the linear layer,  \delta_{l}=\delta w_{i} . Since the linear layer representation  \vec{H_{l}}  is dense, both  \Delta w_{l}  and  \Delta w_{i}  become denser: only half of the values in these two update matrices are zeros.
More importantly, there always exists a simple ReLU layer that is equivalent to a ReLU/linear combination
because any linear layer can be absorbed into the weights of the ReLU layer:




	
 w=w_{i}w_{l},\quad b=w_{i}b_{l}+b_{i} 	
	
(9)	


Then, the equivalent update on  w  becomes:




	
 \Delta w=\Delta w_{i}\Delta w_{l}+w_{i}\Delta w_{l}+\Delta w_{i}w_{l} 	
	
(10)	





Even if half of the values in  \Delta w_{i}  and  \Delta w_{l}  are zero, their product is a dense matrix. The second and third term in Equation 10 are also dense,
so with a linear bottleneck layer, we actually obtain a dense update in an equivalent ReLU layer.






2.3 Reducing Parameters



Besides helping with back propagation, it is important to note that linear layers also reduce the total number of parameters.
Suppose a linear layer with  L  units is inserted between two nonlinear layers with  N  units each. The total number of parameters would become  2NL+L+N . This is much less than the number of parameters that would result from directly connecting the two nonlinear layer, which would amount to  N^{2}+N  parameters.
Convolutional network also reduces the number of parameters by convolution kernels. Note that for any trained convolutional network, we can always find a fully connected network with the same accuracy by expanding the convolutional kernels.








3 Pre-training and zero-bias activations



It was suggested by Saxe et al. (2013) that the benefit of unsupervised pre-training
of a network using RBMs or autoencoders may result in weight matrices that are
closer to orthogonal and thus less affected by vanishing gradients problems.
It is interesting to note, however, that the spar
  - rev_ev_ab7990d636def775130547cb · wrk_9151974712d82645e080f50f · parsed_b0bc43f64c1f75e8da31fd5e [0, 8000): 
A note on Linear Bottleneck Networks and their 

Transition to Multilinearity



Libin Zhu∗†  Parthe Pandit†  Mikhail Belkin†



Abstract

    
Randomly initialized wide neural networks transition to linear functions of weights as the width grows, in a ball of radius  O(1)  around initialization. A necessary condition for this result is that all layers of the network are wide enough, i.e., all widths tend to infinity. However, the transition to linearity breaks down when this infinite width assumption is violated. In this work we show that linear networks with a bottleneck layer learn bilinear functions of the weights, in a ball of radius  O(1)  around initialization. In general, for  B-1  bottleneck layers, the network is a degree  B  multilinear function of weights. Importantly, the degree only depends on the number of bottlenecks and not the total depth of the network.

  

††
      
      
      
      
      
      
    ∗Computer Science and Engineering, University of California, San Diego††
      
      
      
      
      
      
    †Halıcıoğlu Data Science Institute, University of California, San Diego

1 Introduction



For a wide neural network (WNN), when the network width is sufficiently large, there exists a linear function of parameters, arbitrarily close to the network function, in a ball of radius  O(1)  in the parameter space around random initialization.
This local linearity explains the equivalence to the neural tangent kernel (NTK) regression for optimizing wide neural networks with small learning rates, first shown in [13].
However, an important assumption for this transition to linearity [18] to hold is that each layer must be sufficiently wide. If there is even one narrow “bottleneck” hidden layer, resulting in a so-called bottleneck neural network (BNN), the work [18] showed that the transition to linearity does not occur.




An immediate question at this point is,

What functions of the weights does a neural network with a bottleneck layer represent?




In this paper we answer this question for linear networks, i.e., networks with linear activations. We show that an arbitrary fixed depth linear network with  B-1  bottleneck layers transitions to a  B -th degree polynomial of weight parameters when the width of non-bottleneck layers approaches infinity.
Importantly, the degree of the polynomial is independent of the depth of the network and depends only on the number of bottleneck layers.




Note that the network function, due to linear activations, is linear in each weight matrix. However, as a function of all weights together, it is a polynomial of degree equal to total number of layers. Our analysis of bottleneck networks shows that, as the width of non-bottleneck layers grows, the degree of this polynomial reduces to the number of bottleneck layers in the network plus 1, and becomes independent
of the total number of layers. For wide networks without bottlenecks, this recovers the result of transition to linearity of wide neural networks.




In our technical analysis, for a BNN with  B-1  bottleneck layers, we show that the spectral norm of the  B+1^{\rm st}  derivative of the network function with respect to parameters, scales as with  1/\sqrt{m}  where  m  is the width of non bottleneck layers, but the spectral norm of the  B^{\rm th}  derivative is  \Omega(1) . As a result, when  m  goes to infinity, the network function transitions to a  B^{\rm th}  order polynomial of the weights. We further strengthen this claim by showing this polynomial is in fact a multilinear function, where the network function is jointly linear in layer weights between consecutive bottleneck layers.




1.1 Main contributions




1. 

Our first result Theorem 1 states that a 4 layer linear network with 1 bottleneck learns bilinear functions. We corroborate this via numerical experiments. See Section 3.




2. 

We generalize the above result to show that linear networks with  B-1  bottlenecks transition to  B^{\rm th} degree polynomial functions, independent of the total number of layers. See Section 4.








Linearity of WNNs does not imply bilinearity of BNNs.



A cascade of two WNNs results in a BNN. While WNNs are known to transition to linearity for a large class of nonlinear activation functions, their cascade is in general not bilinear or quadratic. Figure 1 provides a counter-example where a cascade of two shallow WNNs with the tanh activation does not result in the network being a quadratic function of weights. We provide a detailed description below.




Consider two infinitely wide WNNs,  \bm{x}\mapsto f_{1}(\bm{W}_{1};\bm{x})  and  \bm{x}\mapsto f_{2}(\bm{W}_{2};\bm{x})  which can be approximated as a linear models,




	
 \displaystyle f_{1}(\bm{W}_{1};{\bm{x}})\approx\psi_{1}({\bm{x}})+\left<\bm{W}_{1},\phi_{1}(\bm{x})\right>, 	
	
(1)	


	
 \displaystyle f_{2}(\bm{W}_{2};{\bm{x}})\approx\psi_{2}({\bm{x}})+\left<\bm{W}_{2},\phi_{2}(\bm{x})\right>, 	
	
(2)	


where  \bm{W}_{i}  are trainable parameters,  \bm{x}  is the input,  \psi_{i}({\bm{x}})  are fixed offsets, and  \phi_{i}(\bm{x})  are feature maps.
The cascade of  f_{1}  and  f_{2}  is given by  \bm{x}\mapsto g(\bm{W}_{1},\bm{W}_{2};\bm{x})  where,




	
 \displaystyle g(\bm{W}_{1},\bm{W}_{2};{\bm{x}}) 	
 \displaystyle:=f_{2}(\bm{W}_{2};f_{1}(\bm{W}_{1};{\bm{x}}))\approx\psi_{2}(f_{1}(\bm{W}_{1};\bm{x}))+\left<\bm{W}_{2},\phi_{2}(f_{1}(\bm{W}_{1};\bm{x}))\right> 	
	
(3)	


	
	
 \displaystyle\approx\psi_{2}\Big({\psi_{1}(\bm{x})+\left<\bm{W}_{1},\phi_{1}(\bm{x})\right>}\Big)+\left<\bm{W}_{2},\phi_{2}\Big(\psi_{1}(\bm{x})+\left<\bm{W}_{1},\phi_{1}(\bm{x})\right>\Big)\right> 	
	
(4)	


Note that  \psi_{2}  and  \phi_{2}  are, in general, nonlinear in their input. Hence  g  is not bilinear in  (\bm{W}_{1},\bm{W}_{2}) .






Consequence of linear activations.



However, when the activations of  f_{1}  and  f_{2}  are linear, we know that  \psi_{2}  and  \phi_{2}  are linear in their inputs.
Consequently,  g  could be bilinear in  (\bm{W}_{1},\bm{W}_{2}),  if the approximation errors in equations (1-4) can be controlled together.
Figure 1 details an experiment where this bilinearity is observed.




In this work, we rigorously prove that  g  is well approximated with a bilinear model. We also provide a generalization to the case where a  B-1  bottleneck network, which is a cascade of  B  linear networks, is well approximated with a multilinear model with degree  B. 








1.2 Background and related works



Nearly linear training dynamics of Wide Neural Networks (WNNs) allows an accurate analysis on the network evolution during training, especially with gradient descent and its variants  [9, 17, 27, 1]. Besides, the complexity of WNNs can be controlled in a ball of parameters with finite radius. Hence some generalization bounds were developed for shallow neural networks [4] as well as deep ones [6]. This literature applies only to WNNs does not provide much insight into the behavior of bottleneck neural networks (BNNs).




BNNs have been shown to be effective in many vision, speech and language tasks [26, 19, 12]. Yet, we lack understanding for the training, optimization and generalization behavior of such networks. Some specific network architectures, such as autoencoders [16], are BNNs.




Linear neural networks are non-linear in parameters and hence provide an analytically friendly way to draw insights about non-linear networks. For example, [20] explored the transition between the “kernel” and “non-kernel” regimes on diagonal linear networks, which had been seen in wide non-linear neural networks [7]. The convergence of gradient descent was analyzed on deep linear neural networks in [2, 8, 5]. Linear networks also shed light on understanding implicit regularization [15, 22, 11, 10] and matrix factorization [3, 24].




The optimization of bilinear models, though non-convex, has been well studied in previous works [21, 14] with several convergence guarantees.
O
  - rev_ev_71a2789d1b7a98568cd0f0f9 · wrk_9151974712d82645e080f50f · parsed_b0bc43f64c1f75e8da31fd5e [8000, 16000): ur work connects BNNs to bilinear models, leaving open the question of optimization in learning BNNs.






 Refer to caption 
(a) 

Non-quadratic behaviour with tanh activation.



 Refer to caption 
(b) 
Quadratic behavior with identity activation.




 Refer to caption 
(c)  Linearity in weights  \bm{W}_{1} .


 Refer to caption 
(d)  Linearity in weights  \bm{W}_{2} .



Figure 1: 
We consider a 4 layer neural network, with 1 input unit, 1 output unit, and hidden layer widths [ 10^{4},1,10^{4} ], i.e., the network has 1 bottleneck layer. The network weights are  \mathcal{W}=(\bm{W}_{1},\bm{W}_{2}),  where  \bm{W}_{1}=(W_{1}^{(1)},W_{1}^{(2)})  are weights before the bottleneck, and  \bm{W}_{2}=(W_{2}^{(1)},W_{2}^{(2)})  are weights after.

Network function along a 1D subspace: For a fixed input  \bm{x} , we plot the output  g(\mathcal{W}+t\Delta,\bm{x})  v/s  t , as the weights are varied along a randomly chosen direction  \Delta  of the parameter space, under different settings. 

 Figure (1(a)): tanh activation. The inflection point proves the network is not a quadratic function of weights.


Figure (1(b)): identity activation. The plot shows the network function along 5 directions. The network function exhibits quadratic behavior along each perturbation direction  \Delta . Theorem 1 provides a rigorous statement and proof of this quadratic behavior.
In fact, this quadratic function is actually a bilinear function of  \mathcal{W},  which is linear in  \bm{W}_{1} , and linear in  \bm{W}_{2} , as demonstrated by figures (1(c)-1(d)).


Figure (1(c)): identity activation. Here we restrict perturbations to directions  \Delta_{1}  that align with  (\bm{W}_{1},\bm{0}) . The network function is linear in  \bm{W}_{1} . A rigorous statement and proof is provided in Theorem 1.

 Figure (1(d)): same setting as (1(c)) with directions  \Delta_{2}  that align with  (\bm{0},\bm{W}_{2}) . The network is linear in  \bm{W}_{2} 







2 Preliminaries



We use lowercase bold letters,  {\bm{w}} , for vectors, uppercase letters,  W , for matrices, uppercase bold letters,  \bm{W} , for tuples of vectors or matrices, calligraphic uppercase letters  \mathcal{W}  for tuples of tuples, and sans serif letters  \mathsf{W}  for tensors. We denote the set  \{1,2,\cdots,n\}  by  [n]  for all  n\in\mathbb{N} . We use  \left<\cdot,\cdot\right>  as the standard inner product for these objects, and the norms  \norm{\w},\norm{W},\norm{\W},\norm{\Wc},\norm{\mathsf{W}}  to denote their respective Frobenius norms. We use  \left\|\mathsf{A}\right\|_{\rm op}  to denote the operator norm of a linear operator represented as a tensor  \mathsf{A} . We use  \otimes  to denote the Kronecker product and outer product. Given a vector  {\bm{w}}\in\mathbb{R}^{p} , we denote the Kronecker product of  n  copies of  {\bm{w}}  by  {\bm{w}}^{\otimes n}  which is a rank-1 tensor of order  n .




We denote by  \frac{\partial^{k}}{\partial\bm{w}_{0}^{k}}f(\bm{w}_{0})  the  k^{\rm th}  derivative of  f(\bm{w})  evaluated at  \bm{w}_{0} . This is a tensor of order  k .




Degree- n  polynomial.



A function  f({\bm{w}}):\mathbb{R}^{m}\rightarrow\mathbb{R}  is said to be a degree- k  polynomial if




	
 \displaystyle\left\|\frac{\partial^{k}f({\bm{w}})}{\partial{\bm{w}}^{k}}\right\|_{\rm op}>0\quad\mathrm{and}\qquad\left\|\frac{\partial^{k+1}f({\bm{w}})}{\partial{\bm{w}}^{k+1}}\right\|_{\rm op}=0,~~~{\forall\bm{w}\in\mathbb{R}^{m}.} 	
	
(5)	


Note that  \frac{\partial^{k}f({\bm{w}})}{\partial{\bm{w}}^{k}}  is a tensor and the norm above is defined as in equation 7.




Definition 1 (Tuple product).


For a tensor  \mathsf{A}\in\mathbb{R}^{r_{1}\times r_{2}\times\ldots\times r_{k}}  and a tuple of vectors  \bm{V}=({\bm{v}}^{1},{\bm{v}}^{2},\ldots,{\bm{v}}^{k})  where  {\bm{v}}^{i}\in\mathbb{R}^{r_{i}}  for  i\in[k] , we denote




	
 \displaystyle\left<\mathsf{A},\bm{V}\right>_{\mathcal{T}}=\sum_{i_{k}=1}^{r_{k}}\cdots\sum_{i_{1}=1}^{r_{1}}\mathsf{A}_{i_{1},i_{2},\cdots,i_{k}}v^{1}_{i_{1}}v^{2}_{i_{2}}\ldots v^{k}_{i_{k}}. 	
	
(6)	


Another way to interpret this is  \left<\mathsf{A},\bm{V}\right>_{\mathcal{T}}=\left<\mathsf{A},\mathsf{V}\right>  where  \mathsf{V}={\bm{v}}^{1}\otimes{\bm{v}}^{2}\otimes\cdots\otimes{\bm{v}}^{k}  is a rank-1 tensor.






Definition 2 (Tensor spectral norm).


Given a tensor  \mathsf{A}\in\mathbb{R}^{r_{1}\times r_{2}\cdots r_{k}} , its spectral norm is defined as




	
 \displaystyle\left\|\mathsf{A}\right\|_{\rm op}=\sup_{\norm{\rvv^i}=1,\forall i\in[k]}\left<\mathsf{A},\bm{V}\right>_{\mathcal{T}}=\sup_{\norm{\V}=1}\left<\mathsf{A},\bm{V}\right>_{\mathcal{T}}=\sup_{\underset{\rank{\tensor{V}}=1}{\norm{\tensor V}=1}}\left<\mathsf{A},\mathsf{V}\right>, 	
	
(7)	


where  \bm{V}=({\bm{v}}^{1},{\bm{v}}^{2},\ldots,{\bm{v}}^{k})  and  {\bm{v}}^{i}\in\mathbb{R}^{r_{i}}  for  i\in[k] .






Definition 3 (2-norm ball).


The 2-norm ball  \mathbb{B}(\mathcal{V}_{\mathsf{init}},R)  is defined as:




	
 \displaystyle\mathbb{B}(\mathcal{V}_{\mathsf{init}},R):=\left\{\mathcal{V}=(V_{1},V_{2},\ldots,V_{k})\ \bigg|\ \norm{V_{i,\init} - V_i}\leq R,\forall i\in[k]\right\} 	
	







Definition 4 (Taylor expansion).


Consider a function  f({\bm{w}}):\mathbb{R}^{m}\rightarrow\mathbb{R}  and suppose  \frac{\partial^{n+1}}{\partial{\bm{w}}^{n+1}}f({\bm{w}})  is continuous in the neighborhood  \mathcal{U}\subset\mathbb{R}^{m}  of a given point  {\bm{w}}_{0} . Then in  \mathcal{U} ,  f({\bm{w}})  can be written as




	
 \displaystyle f({\bm{w}})=f({\bm{w}}_{0})+\sum_{k=1}^{n}\frac{1}{k!}\left<\evaluated{\frac{\partial^k}{\partial\rvw^k} f(\rvw)}_{\rvw=\rvw_0},({\bm{w}}-{\bm{w}}_{0})^{\otimes k}\right>+R_{n+1}({\bm{w}},{\bm{\xi}}), 	
	
(8)	


where  \bm{\xi}\in\mathcal{U} .






Definition 5 ( n -jet).


The  n -jet of  f  at the point  {\bm{w}}_{0}  is defined to be the polynomial




	
 \displaystyle(J_{{\bm{w}}_{0}}^{n}f)({\bm{v}})=f({\bm{w}}_{0})+\sum_{k=1}^{n}\frac{1}{k!}\left<\evaluated{\frac{\partial^k}{\partial\w^k} f(\rvw)}_{\rvw=\rvw_0},{\bm{v}}^{\otimes k}\right>. 	
	
(9)	







Therefore, there exists a  \bm{\xi}  such that




	
	
 \displaystyle f({\bm{w}})=(J_{{\bm{w}}_{0}}^{n}f)({\bm{w}}-{\bm{w}}_{0})+R_{n+1}({\bm{w}},{\bm{\xi}}), 	
	
(Mean Value Theorem)	


	
	
 \displaystyle R_{n+1}({\bm{w}},{\bm{\xi}}):=\frac{1}{(n+1)!}\left<\evaluated{\frac{\partial^{n+1}}{\partial\w^{n+1}} f(\rvw)}_{\rvw=\xivec},({\bm{w}}-{\bm{w}}_{0})^{\otimes n+1}\right>. 	
	
(10)	





Definition 6 (Multilinear function).


A function




	
 f({\bm{w}}_{1},{\bm{w}}_{2},\cdots,{\bm{w}}_{k}):\mathbb{R}^{m_{1}}\times\mathbb{R}^{m_{2}}\times\cdots R^{m_{k}}\rightarrow\mathbb{R}^{c} 	
	


is said to be a multilinear function in  k  variables, or  k -linear function, if  \forall i\in[k] ,  f  is linear in  {\bm{w}}_{i} , assuming all variables but  {\bm{w}}_{i}  are held constant.








2.1 Bottleneck Networks



We introduce some notations related to bottleneck neural networks. These are summarized in Figure 2 and detailed in the equations below.




Figure 2: A bottleneck neural network with  B-1  bottlenecks.


Definition 7 (Wide Neural Network (WNN)).


An  L -layer WNN,  f({\bm{W}};{\bm{x}})\in\mathbb{R}^{c} , with width  m  is defined to be




	
 \displaystyle f({\bm{W}};{\bm{x}})=\frac{1}{\sqrt{m}}W^{(L)}\frac{1}{\sqrt{m}}W^{(L-1)}...\frac{1}{\sqrt{d}}W^{(1)}{\bm{x}}, 	
	
(11)	


where  {\bm{W}}:=\left(W^{(1)},W^{(2)},...,W^{(L)}\right)  are trainable parameters with  W^{(\ell)}\in\mathbb{R}^{m\times m}  for  \ell\in\left\{2,3,\ldots,L\right\} ,  W^{(1)}\in\mathbb{R}^{m\times d} ,  W^{(L)}\in\mathbb{R}^{c\times m} , and  {\bm{x}}\in\mathbb{R}^{d}  is the input.






A bottleneck network with  (B-1)  bottlenecks can be viewed as a cascade of  B  wide networks. Hence we define it in a recursive manner (see an illustration in Figure 2):




Definition 8 (Bottleneck Neural Network (BNN)).


A BNN,  g(\mathcal{W},{\bm{x}}) , with  B-1  bottleneck layers is a recursion of  B  WNNs  \{f_{b}\}_{b=1}
  - rev_ev_ea5829b82950f5f93cd14154 · wrk_9151974712d82645e080f50f · parsed_b0bc43f64c1f75e8da31fd5e [16000, 24000): ^{B} ,
where each  f_{b}({\bm{W}}_{b};\cdot):\mathbb{R}^{d_{b-1}}\rightarrow\mathbb{R}^{d_{b}}  is an  L_{b} -layer WNN with weights  {\bm{W}}_{b}=\left(W_{b}^{(1)},\cdots,W_{b}^{(L_{b})}\right)  for  i\in[L] , and  {\bm{x}}\in\mathbb{R}^{d}  is the input. The trainable parameters of  g  are,




	
 \displaystyle\mathcal{W}=\mathcal{W}_{B}\qquad\text{where}\quad\mathcal{W}_{b}:={(\bm{W}_{1},\bm{W}_{2},\ldots,\bm{W}_{b})\qquad b=1,2,\ldots,B}. 	
	
(12)	







Remark 1.


Note that for  B=1,  a BNN is simply a WNN. One can think of  g  as a single neural network, however  d_{b}\ll m  for all  b\in\{0,1,2,\ldots,B-1\} , which justifies the name bottlenecks.






Network initialization.



In this paper, we initialize each trainable weight parameter of a neural network by drawing independent and identically distributed samples from the standard normal distribution  \mathcal{N}(0,1) . This initialization is also referred as NTK initialization [13].




By Definition 3, the 2-norm ball for  \mathcal{W}  around initialization is defined as:




	
 \displaystyle\mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R)=\left\{\mathcal{W}=\left(\left(W_{b}^{(\ell_{b})}\right)_{\ell_{b}=1}^{L_{b}}\right)_{b=1}^{B}\ \bigg|\ \norm{W_b^{(\ell)} - W_{b,\init}^{(\ell)}}\leq R,\quad\ell\in[L_{b}],b\in[B].\right\} 	
	











3 Linear network with one bottleneck



In this section, we consider a 4-layer linear network with 1 bottleneck layer of width  r=O(1) , i.e.,  B=2   L_{1}=L_{2}=2  and  d_{0}=d,d_{1}=r,d_{2}=k  in the notation described above. We show that this BNN transitions to a bilinear function of weights, in a ball with radius  O({1})  around random initialization, when the network width goes to infinity.




We consider the following network




	
	
 \displaystyle g(\mathcal{W};{\bm{x}})=\frac{1}{\sqrt{m}}W_{2}^{(2)}\frac{1}{\sqrt{r}}W_{2}^{(1)}\frac{1}{\sqrt{m}}W_{1}^{(2)}\frac{1}{\sqrt{d}}W_{1}^{(1)}{\bm{x}}, 	
	
(13)	


	
	
 \displaystyle\mathcal{W}:=(\bm{W}_{1},\bm{W}_{2}),\text{ with }\bm{W}_{1}:=\left(W_{1}^{(1)},W_{1}^{(2)}\right),\text{ and }\bm{W}_{2}:=\left(W_{2}^{(1)},W_{2}^{(2)}\right), 	
	
(14)	


where  W_{1}^{(1)}\in\mathbb{R}^{m\times d},W_{1}^{(2)}\in\mathbb{R}^{r\times m},W_{2}^{(1)}\in\mathbb{R}^{m\times r},W_{2}^{(2)}\in\mathbb{R}^{k\times m}  and  {\bm{x}}\in\mathbb{R}^{d}  is the input. Here the input dimension is  d , the bottleneck width is  r  and the output dimension is  k . In this section, we assume  k=1 . We note that the results can be easily extended to multiple output case, i.e.,  k>1 .




Alternatively, we can regard  g(\mathcal{W};{\bm{x}})  as a cascade of two wide neural networks  f_{1}  and  f_{2} , where the output of  f_{1}  serves as the input of  f_{2} . Specifically, for any  {\bm{x}}\in\mathbb{R}^{d},{\bm{z}}\in\mathbb{R}^{r} , we can define




	
 \displaystyle f_{1}({\bm{W}}_{1};{\bm{x}})=\frac{1}{\sqrt{m}}W_{1}^{(2)}\frac{1}{\sqrt{d}}W_{1}^{(1)}{\bm{x}},~~f_{2}({\bm{W}}_{2};{\bm{z}})=\frac{1}{\sqrt{m}}W_{2}^{(2)}\frac{1}{\sqrt{r}}W_{2}^{(1)}{\bm{z}}, 	
	


where  {\bm{W}}_{1}:=\left(W_{1}^{(1)},W_{1}^{(2)}\right)  and  {\bm{W}}_{2}:=\left(W_{2}^{(1)},W_{2}^{(2)}\right) .




Then it is not hard to see that




	
 \displaystyle g(\mathcal{W};{\bm{x}})=f_{2}\left({\bm{W}}_{2};f_{1}\left({\bm{W}}_{1};{\bm{x}}\right)\right). 	
	
(15)	





Observe that  g(\mathcal{W};\bm{x})  is a  4^{\rm th}  degree polynomial in  \mathcal{W} , as it is a  4  layer network function. However, if the network width is sufficiently large, i.e.,  m=\omega(1) , we show that the degree is approximately only  2 .




To state our result, we define the following derivatives at initialization,




	
 \displaystyle\bm{g}_{\mathsf{init}}:=\frac{\partial g(\mathcal{W},\bm{x})}{\partial\mathcal{W}}\bigg|_{\mathcal{W}_{{\mathsf{init}}}}\qquad\qquad\bm{H}_{\mathsf{init}}:=\frac{\partial^{2}g(\mathcal{W},\bm{x})}{\partial\bm{W}_{1}\partial\bm{W}_{2}}\bigg|_{\mathcal{W}=\mathcal{W}_{{\mathsf{init}}}} 	
	
(16)	


Our main result shows the transition of the network function to a bilinear form.




Theorem 1 (Transition to bilinearity).


Given a ball  \mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R)  with  R=O(1) , with probability at least  1-12e^{-\nicefrac{{m}}{{32}}} , for a fixed input  {\bm{x}}\in\mathbb{R}^{d} , the function  \mathcal{W}\mapsto g(\mathcal{W};{\bm{x}})  can be accurately approximated by a bilinear function  q(\mathcal{W}) ,




	
	
 \displaystyle\left|g(\mathcal{W};\bm{x})-q(\mathcal{W})\right|=O\left(\frac{1}{\sqrt{m}}\right), 	
	
(17)	


	
	
 \displaystyle q(\mathcal{W}):=g(\mathcal{W}_{{\mathsf{init}}};{\bm{x}})+\bm{g}_{\mathsf{init}}^{\top}(\mathcal{W}-\mathcal{W}_{{\mathsf{init}}})+(\bm{W}_{1}-\bm{W}_{1,{\mathsf{init}}})^{\top}\bm{H}_{\mathsf{init}}(\bm{W}_{2}-\bm{W}_{2,{\mathsf{init}}}) 	
	
(18)	


where  q(\mathcal{W})  is linear in  \bm{W}_{1}  and linear in  \bm{W}_{2} .






Proof of Theorem 1.


Our proof is based on an application of the mean value theorem. Given  R=O(1) , the Taylor expansion with a Lagrange remainder term, assures that there exists a  \bm{\xi}\in\mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R)  such that




	
 \displaystyle g(\mathcal{W};\bm{x})=J_{\mathcal{W}_{\mathsf{init}}}^{2}\{g(\cdot,{\bm{x}})\}\left(\mathcal{W}-\mathcal{W}_{\mathsf{init}}\right)+R_{3}(\mathcal{W},\bm{\xi}), 	
	


where  J_{\mathcal{W}_{\mathsf{init}}}^{2}g(\cdot;{\bm{x}}))  is the  2 -jet of  g , defined in definition 5, and  R_{3}(\mathcal{W},\bm{\xi})  is the remainder term defined in equation 10.




To prove the result we first show that the second term above is negligible, i.e.,  |R_{3}(\mathcal{W},\bm{\xi})|=O(m^{-\nicefrac{{1}}{{2}}})  , using a Cauchy-Schwarz inequality.
We then show that the first term is well approximated by the bilinear form in the statement of the result, i.e.,




	
 \displaystyle\norm{J^2_{\Wc_\init}\{g(\cdot,\vx)\}(\Wc-\Wc_\init) - q(\Wc)}={O(m^{-\nicefrac{{1}}{{2}}})}. 	
	
(19)	





For multiple output case, i.e.,  k>1 , we can apply the same analysis to bound  R_{3}  for each output component. Therefore, each component of the output, i.e.,  g_{i}  for  i\in[k]  will transition to a bilinear function.




The intermediate results are stated in the following lemma.




Lemma 1.


The following statements hold for randomly initialized  \mathcal{W}_{\mathsf{init}}. 


(a) 

With probability at least  1-8e^{-\nicefrac{{m}}{{2}}} , we have




	
 \displaystyle|R_{3}(\mathcal{W},\bm{\xi})|\leq\frac{(8\sqrt{m}+2\sqrt{r}+\sqrt{d}+1+4R)\|{\bm{x}}\|}{m\sqrt{rd}}R^{3},\qquad{\forall\bm{\xi}\in\mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R).} 	
	
(20)	





(b) 

With probability at least  1-4e^{-\nicefrac{{m}}{{32}}}  over random initialization, we have




	
 \displaystyle\norm{{\frac{\partial^2 g(\mc W;\x)}{\partial\mc W^2}\bigg|_{\Wc_\init}} - \begin{bmatrix}\zero&\H_\init\\
\H_\init\tran& \zero\end{bmatrix}}_{\rm op}\leq\frac{2(\sqrt{6}+\sqrt{d})\|{\bm{x}}\|\log m}{\sqrt{md}}=\tilde{O}\left(\frac{1}{\sqrt{m}}\right), 	
	
(21)	


where




	
 \displaystyle\left\|\bm{H}_{\mathsf{init}}\right\|_{\rm op}\geq\frac{\norm{\x}}{24\sqrt{rd}}. 	
	
(22)	











Note that if  \|\bm{x}\|=0 ,  g(\mathcal{W};{\bm{x}})=0  hence we can find  q(\mathcal{W})=0  which is a bilinear function. Otherwise,  \left\|\bm{H}_{\mathsf{init}}\right\|_{\rm op}=\Omega(1)  with high probability, which justifies the quadraticity of  q(\mathcal{W}) .




Together this yields the result using triangle inequality. This concludes the proof of Theorem 1.
∎






Before proceeding to the proofs of the intermediate lemma used in proving theorem 1, we pause to visualize the bilinear model. We consider 15 different perturbations from the initial weights. The first 5 perturbations apply to all weights of the network, as shown in Figure 1(b). The next 5 perturbations are applied to only the first block of the network, i.e., before the bottleneck (figure 1(c)), and the last 5 are applied to the weights after the bottleneck (figure 1(d)).




Observe that 
  - rev_ev_8daa92dde938d25f0a34269a · wrk_9151974712d82645e080f50f · parsed_b0bc43f64c1f75e8da31fd5e [24000, 32000): while the network function is quadratic in the weights, it is in fact linear in  \bm{W}_{1}  and  \bm{W}_{2}  the two blocks of weights separated by the bottleneck.




Remark 2.


We note that the class of bilinear functions is a proper subset of the class of quadratic functions, which is important for the complexity of the class of bottleneck neural networks.






Remark 3.


Optimization of bilinear models can be much easier than that of general quadratic models [21].






3.1 Proof of Lemma 1



It is instructive to note the derivatives of the network function with respect to the weight matrices.




	
 \displaystyle\nabla g(\mathcal{W};\bm{x}) 	
 \displaystyle=\left[\frac{\partial g}{\partial W_{1}^{(1)}},\frac{\partial g}{\partial W_{1}^{(2)}},\frac{\partial g}{\partial W_{2}^{(1)}},\frac{\partial g}{\partial W_{2}^{(2)}}\right]^{\top}=\frac{1}{m}\begin{bmatrix}{\mathrm{vec}((W_{2}^{(2)}}W_{2}^{(1)}{W_{1}^{(2)}})\otimes{\bm{x}})\\
\mathrm{vec}(({W_{2}^{(2)}}W_{2}^{(1)})\otimes(W_{1}^{(1)}{\bm{x}}))\\
\mathrm{vec}({W_{2}^{(2)}}\otimes(W_{1}^{(2)}{W_{1}^{(1)}}{\bm{x}}))\\
\mathrm{vec}(\mathbf{1}\otimes W_{2}^{(1)}W_{1}^{(2)}{W_{1}^{(1)}}{\bm{x}})\end{bmatrix}\in\mathbb{R}^{m(d+2r+1)}. 	
	





Proof of Lemma 1(a).


By Lemma 10, the norm of  \frac{\partial^{3}}{\partial\mathcal{W}^{3}}g(\mathcal{W})  can be bounded by the summation of the norm of blocks with respect to the weights in each layer. Specifically,




	
 \displaystyle\left\|\frac{\partial^{3}}{\partial\mathcal{W}^{3}}g(\mathcal{W})\right\|_{\rm op} 	
 \displaystyle\leq 6\left\|\frac{\partial^{3}g}{\partial W_{1}^{(1)}\partial W_{1}^{(2)}\partial W_{2}^{(1)}}\right\|_{\rm op}+6\left\|\frac{\partial^{3}g}{\partial W_{1}^{(1)}\partial W_{1}^{(2)}\partial W_{2}^{(2)}}\right\|_{\rm op}+6\left\|\frac{\partial^{3}g}{\partial W_{1}^{(1)}\partial W_{2}^{(1)}\partial W_{2}^{(2)}}\right\|_{\rm op} 	
	


	
	
 \displaystyle~~~~+6\left\|\frac{\partial^{3}g}{\partial W_{1}^{(2)}\partial W_{2}^{(1)}\partial W_{2}^{(2)}}\right\|_{\rm op}. 	
	





Take the first quantity on the RHS of the above inequality as an example:




	
 \displaystyle\left\|\frac{\partial^{3}g}{\partial W_{1}^{(1)}\partial W_{1}^{(2)}\partial W_{2}^{(1)}}\right\|_{\rm op} 	
 \displaystyle=\sup_{\norm{V_1^{(1)}}=\norm{V_1^{(2)}}=\norm{V_2^{(1)}}=1}\norm{ \frac{1}{\sqrt{m}}W_2^{(2)}\frac{1}{\sqrt{r}} V_2^{(1)} \frac{1}{\sqrt{m}}V_1^{(2)}\frac{1}{\sqrt{d}} V_1^{(1)}\vx} 	
	


	
	
 \displaystyle\leq\frac{\|{\bm{x}}\|}{m\sqrt{rd}}\left\|W_{2}^{(2)}\right\|_{\rm op}\leq\frac{\|{\bm{x}}\|}{m\sqrt{rd}}\left(\left\|W_{2,{\mathsf{init}}}^{(2)}\right\|_{\rm op}+R\right). 	
	





Note that  W_{2,{\mathsf{init}}}^{(2)}  is a random matrix with i.i.d. standard normal entries. Therefore we use a concentration inequality, detailed in Lemma 9, to bound its norm. For the choice  t=\sqrt{m} , we have that,  \left\|W_{2,{\mathsf{init}}}^{(2)}\right\|_{\rm op}\leq 2\sqrt{m}+1 , with probability at least  1-2e^{-m/2} . Thus,




	
 \displaystyle\left\|\frac{\partial^{3}g}{\partial W_{1}^{(1)}\partial W_{1}^{(2)}\partial W_{2}^{(1)}}\right\|_{\rm op}\leq\frac{(2\sqrt{m}+1+R)\|{\bm{x}}\|}{m\sqrt{rd}},\qquad\text{w.p.}\geq 1-2e^{-\nicefrac{{m}}{{2}}}. 	
	





We can similarly bound the rest of the blocks, and apply union bound over the randomness of the four layers. This yields that with probability at least  1-8e^{-\nicefrac{{m}}{{2}}} , we have,




	
 \displaystyle\left\|\frac{\partial^{3}}{\partial\mathcal{W}^{3}}g(\mathcal{W})\right\|_{\rm op} 	
 \displaystyle\leq 12\frac{(2\sqrt{m}+\sqrt{r}+R)\|{\bm{x}}\|}{m\sqrt{rd}}+6\frac{(2\sqrt{m}+\sqrt{d}+R)\|{\bm{x}}\|}{m\sqrt{rd}}+6\frac{(2\sqrt{m}+1+R)\|{\bm{x}}\|}{m\sqrt{rd}} 	
	


	
	
 \displaystyle=\frac{6(8\sqrt{m}+2\sqrt{r}+\sqrt{d}+1+4R)\|{\bm{x}}\|}{m\sqrt{rd}} 	
	





Next, for any  \bm{\xi}\in\mathbb{B}(\mathcal{W}_{\mathsf{init}},R)  with  R=O(1) , a Cauchy–Schwarz inequality yields,




	
 \displaystyle|R_{3}(\mathcal{W},\bm{\xi})| 	
 \displaystyle\leq\max_{\bm{\xi}\in\mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R)}\frac{1}{6}\left<\evaluated{\frac{\partial^3}{\partial\Wc^3} g(\mc{W})}_{\mc{W}=\xivec},(\mathcal{W}-\mathcal{W}_{{\mathsf{init}}})^{\otimes 3}\right> 	
	


	
	
 \displaystyle\leq\frac{1}{6}\max_{\bm{\xi}\in\mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R)}\left\|\evaluated{\frac{\partial^3}{\partial\Wc^3} g(\mc{W})}_{\mc{W}=\xivec}\right\|_{\rm op}\norm{\mc{W}-\mc{W}_{\init}}^{3} 	
	


	
	
 \displaystyle\leq\frac{(8\sqrt{m}+2\sqrt{r}+\sqrt{d}+1+4R)\|{\bm{x}}\|}{m\sqrt{rd}}R^{3}=O\left(\frac{1}{\sqrt{m}}\right),\qquad\text{w.p.}\geq 1-8e^{-\nicefrac{{m}}{{2}}}. 	
	





This concludes the proof of Lemma 1(a).
∎






Proof of Lemma 1(b).


We will show  \evaluated{\frac{\partial^2}{\partial\Wc^2} g(\mc{W})}_{\Wc_\init}  is close to  \begin{bmatrix}\bm{0}&\bm{H}_{\mathsf{init}}\\
\bm{H}_{\mathsf{init}}^{\top}&\bm{0}\end{bmatrix} . Notice that the off-diagonal blocks are close by definition.




For the upper left block, i.e., \begin{bmatrix}\frac{\partial^{2}g}{\left(\partial W_{1}^{(1)}\right)^{2}}&\frac{\partial^{2}g}{\partial W_{1}^{(1)}\partial W_{1}^{(2)}}\\
\frac{\partial^{2}g}{\partial W_{1}^{(2)}\partial W_{1}^{(1)}}&\frac{\partial^{2}g}{\left(\partial W_{1}^{(2)}\right)^{2}}\end{bmatrix} , it is not hard to see that




	
 \displaystyle\frac{\partial^{2}g_{i}}{\left(\partial W_{1}^{(1)}\right)^{2}}=\bm{0},\quad\frac{\partial^{2}g_{i}}{\left(\partial W_{1}^{(2)}\right)^{2}}=\bm{0}. 	
	


Further, by definition, we have,




	
 \displaystyle\left\|\evaluated{\frac{\partial^2 g}{\partial W_1^{(1)} \partial W_1^{(2)}}}_{\mc{W} = \mc{W}_{\init}}\right\|_{\rm op} 	
 \displaystyle=\left\|\evaluated{\frac{\partial^2 g}{\partial W_1^{(2)} \partial W_1^{(1)}}}_{\mc{W} = \mc{W}_{\init}}\right\|_{\rm op} 	
	


	
	
 \displaystyle=\sup_{\norm{V_1^{(1)}}=\norm{V_1^{(2)}}=1}\left\|\frac{1}{\sqrt{m}}W_{2,{\mathsf{init}}}^{(2)}\frac{1}{\sqrt{r}}W_{2,{\mathsf{init}}}^{(1)}\frac{1}{\sqrt{m}}V_{1}^{(2)}\frac{1}{\sqrt{d}}V_{1}^{(1)}{\bm{x}}\right\|_{\rm op} 	
	


	
	
 \displaystyle\leq\frac{1}{m\sqrt{rd}}\left\|W_{2,{\mathsf{init}}}^{(2)}W_{2,{\mathsf{init}}}^{(1)}\right\|_{\rm op}\|{\bm{x}}\|, 	
	
(23)	


using Cauchy-Schwarz inequality.




Note that
 W_{2,{\mathsf{init}}}^{(2)}\left(W_{2,{\mathsf{init}}}^{(1)}\right)_{[:,j]} 
is a Gaussian random variable with variance  \norm{\left(W_{2,\init}^{(1)}\right)_{[:,j]}}^{2}  conditioned on  W_{2,{\mathsf{init}}}^{(1)} .
Note that  \norm{\left(W_{2,\init}^{(1)}\right)_{[:,j]}}^{2}\sim\chi^{2}(m) . We apply Lemma 8 and choose  t=\frac{1}{2}  to get,




	
 \displaystyle\frac{m}{2}\leq\norm{\left(W_{2,\init}^{(1)}\right)_{[:,j]}}^{2}\leq\frac{3m}{2},\qquad\text{ w.p.}\geq 1-2e^{\nicefrac{{-m}}{{32}}}. 	
	
(24)	





We can bound  W_{2,{\mathsf{init}}}^{(2)}\left(W_{2,{\mathsf{init}}}^{(1)}\right)_{[:,j]} , by setting  t=\frac{\sqrt{6m}}{2}\log m  in Lemma 7, which gives




	
 \displaystyle\left|W_{2,{\mathsf{init}}}^{(2)}\left(W_{2}^{(1)}\right)_{[:,j]}\right|\leq\frac{\sqrt{6m}}{2}\log m,\qquad\text{w.p.}\geq 1-2e^{-\nicefrac{{\log^{2}m}}{{2}}}. 	
	
(25)	





Applying union bound over the indices  j\in[r] , we have,




	
 \displaystyle\left\|W_{2,{\mathsf{init}}}^{(2)}W_{2,{\mathsf{init}}}^{(1)}\right\|_{\rm op}\leq\sqrt{r}\frac{\sqrt{6m}\log m}{2},\qquad\text{w.p.}\geq 1-2re^{-\nicefrac{{m}}{{32}}}-2e^{-\nicefrac{{\log^{2}m}}{{2}}}. 	
	
(26)	


The above bound along with equations (23) gives the following high-probability bound,




	
 \displaystyle\left\|\evaluated{\frac{\partial^2 g}{\partial W_1^{(1)} \partial W_1^{(2)}}}_{\mc{W} = \mc{W}_{\init}}\right\|_{\rm op}\leq\frac{\sqrt{6}\|{\bm{x}}\|\log m}{2\sqrt{md}}=\tilde{O}\left(\frac{1}{\sqrt{m}}\right),\quad\text{w.p.}\geq 1-2re^{-\nicefrac{{m}}{{32}}}-2e^{-\nicefrac{{\log^{2}m}}{{2}}}. 	
	





Therefore, the upper left block of  \displaystyle{\frac{\partial^{2}g(\mathcal{W};\bm{x})}{\partial\mathcal{W}^{2}}\bigg|_{\mathcal{W}_{\mathsf{init}}}}  will be close to  \bm{0}  with high probability, fo
  - rev_ev_b2df99d2988c1609283827a5 · wrk_9151974712d82645e080f50f · parsed_b0bc43f64c1f75e8da31fd5e [32000, 40000): r large enough  m .




Applying a similar analysis, we can bound the lower right block, i.e.,  \begin{bmatrix}\frac{\partial^{2}g}{\left(\partial W_{2}^{(1)}\right)^{2}}&\frac{\partial^{2}g}{\partial W_{2}^{(1)}\partial W_{2}^{(2)}}\\
\frac{\partial^{2}g}{\partial W_{2}^{(2)}\partial W_{2}^{(1)}}&\frac{\partial^{2}g}{\left(\partial W_{2}^{(2)}\right)^{2}}\end{bmatrix}  as well. Specifically, we get that,




	
 \displaystyle\left\|\evaluated{\frac{\partial^2 g}{\partial W_2^{(1)} \partial W_2^{(2)}}}_{\mc{W} = \mc{W}_{\init}}\right\|_{\rm op}\leq\frac{\sqrt{6}\|{\bm{x}}\|\log m}{2\sqrt{m}}=\tilde{O}\left(\frac{1}{\sqrt{m}}\right),\quad\text{w.p.}\geq 1-2de^{-\nicefrac{{m}}{{32}}}-2re^{-\nicefrac{{\log^{2}m}}{{2}}}. 	
	





Combining the results together, with probability at least  1-4(d+r)e^{-\nicefrac{{m}}{{32}}}-4(r+e)2^{-\nicefrac{{\log^{2}m}}{{2}}} ,




	
 \displaystyle\norm{\eval{\frac{\partial^2}{\partial\Wc^2} g(\mc{W})}_{\Wc_\init} - \begin{bmatrix}\zero&\H_\init\\
\H_\init\tran& \zero\end{bmatrix}}_{\rm op}\leq\frac{2(\sqrt{6}+\sqrt{d})\|{\bm{x}}\|\log m}{\sqrt{md}}=\tilde{O}\left(\frac{1}{\sqrt{m}}\right). 	
	





Finally, we show  \left\|\bm{H}_{{\mathsf{init}}}\right\|_{\rm op}  is separated from  0 .
Consider the unit vector with the same shape of flattened  \mathcal{W} :




	
 \displaystyle{\bm{v}}=\frac{1}{\sqrt{\norm{W^{(1)}_{1,\init}\rve_1}^{2}+\norm{W^{(1)}_{2,\init}\rve_2}^{2}}}\left[\mathbf{0}^{\top},\underbrace{{\bm{e}}_{1}^{T}{W^{(1)}_{1,{\mathsf{init}}}}^{\top}}_{\mathrm{w.r.t.}~\left(W_{1}^{(2)}\right)_{[1,:]}~\mathrm{in}~\mathcal{W}},\mathbf{0}^{\top},\underbrace{{\bm{e}}_{2}^{T}{W^{(1)}_{2,{\mathsf{init}}}}^{\top}}_{\mathrm{w.r.t.}~W_{2}^{(2)}~\mathrm{in}~\mathcal{W}}\right]^{\top}, 	
	


where  {\bm{e}}_{1}=(1,0,0,\cdots,0)^{T}\in\mathbb{R}^{d}  and  {\bm{e}}_{2}=(1,0,0,\cdots,0)^{T}\in\mathbb{R}^{r} .




Then we have




	
 \displaystyle{\bm{v}}^{\top}\bm{H}_{\mathsf{init}}{\bm{v}} 	
 \displaystyle=\frac{1}{m\sqrt{rd}}\frac{{\bm{e}}_{1}^{T}{W_{1,{\mathsf{init}}}^{(1)}}^{\top}W_{1,{\mathsf{init}}}^{(1)}{\bm{x}}{\bm{e}}_{2}^{T}{W^{(1)}_{2,{\mathsf{init}}}}^{\top}{W^{(1)}_{2,{\mathsf{init}}}}{\bm{e}}_{2}}{\norm{W^{(1)}_{1,\init}\rve_1}^{2}+\norm{W^{(1)}_{2,\init}\rve_2}^{2}}=\frac{1}{m\sqrt{rd}}\frac{\|{\bm{x}}\|\norm{ W_{1,\init}^{(1)}\rve_1}^{2}\norm{{W^{(1)}_{2,\init}}\rve_2}^{2}}{\norm{W^{(1)}_{1,\init}\rve_1}^{2}+\norm{W^{(1)}_{2,\init}\rve_2}^{2}}. 	
	


Since  \norm{W^{(1)}_{1,\init}\rve_1}^{2}\sim\chi^{2}(m)  and  \norm{W^{(1)}_{2,\init}\rve_2}^{2}\sim\chi^{2}(m) , we can apply Lemma 8 and use  t=1/2  to bound their norms. Specifically, we get with probability at least  1-4e^{-\nicefrac{{m}}{{32}}} ,




	
 \displaystyle\frac{m}{2}\leq\norm{W^{(1)}_{1,\init}\rve_1}^{2}\leq\frac{3m}{2},~~~\frac{m}{2}\leq\norm{W^{(1)}_{2,\init}\rve_2}^{2}\leq\frac{3m}{2}. 	
	





Consequently, we have that,




	
 \displaystyle\left\|\bm{H}_{\mathsf{init}}\right\|_{\rm op}\geq\left|{\bm{v}}^{\top}\bm{H}_{\mathsf{init}}{\bm{v}}\right|\geq\frac{\norm{\x}}{24\sqrt{rd}}.\qquad\text{w.p.}\geq 1-4e^{-\nicefrac{{m}}{{32}}}. 	
	


This concludes the proof of Lemma 1(b).
∎










4 Neural networks with multiple bottlenecks



In this section, we extend our results to deep linear networks with multiple bottleneck layers. We show that linear networks with  B-1  bottlenecks will transition to  B -degree polynomials of the weights, or more accurately,  B -linear functions. Importantly, this is independent of the total depth of the network.




Theorem 2 (Transition to  B -th degree polynomials).


Given a ball  \mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R)  with  R=O(1) , with probability at least  1-e^{-\Omega(m)} ,  g(\mathcal{W})  can be accurately approximated by a  B -th degree polynomial. Specifically,




	
 \displaystyle\norm{g(\mc{W}) - \left(J_{\mc{W}_{\init}}^B g(\cdot;\vx)\right)(\mc{W}-\mc{W}_{\init})}=O\left(\frac{1}{\sqrt{m}}\right), 	
	
(27)	


where




	
 \displaystyle\left(J_{\mathcal{W}_{{\mathsf{init}}}}^{B}g(\cdot;{\bm{x}})\right)(\mathcal{W}-\mathcal{W}_{{\mathsf{init}}})=g(\mathcal{W}_{\mathsf{init}};{\bm{x}})+\sum_{k=1}^{B}\frac{1}{k!}\left<\evaluated{\frac{dg^k(\mc{W};\vx)}{d{\mc{W}}^k}}_{\mc{W}=\mc{W}_\init},(\mathcal{W}-\mathcal{W}_{\mathsf{init}})^{\otimes k}\right>. 	
	


Furthermore, this polynomial function is multilinear in  \mathcal{W}  with degree  B . Consequently, as  m\rightarrow\infty ,  g(\mathcal{W};{\bm{x}})  transitions to a  B -th degree multilinear function of  \mathcal{W} .






Proof of Theorem 2.


The proof follows a similar idea with the proof of Theorem 1. Without lose of generality, we assume the output dimension of  g(\mathcal{W};{\bm{x}})  is  1 , i.e.,  d_{B}=1 . The result can be easily extend to multiple output of  g  by analyzing each component of the output.




Given  R=O(1) , by Taylor expansion with Lagrange remainder term, there exists a  \bm{\xi}\in\mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R)  such that




	
 \displaystyle g(\mathcal{W};{\bm{x}})-(J_{\mathcal{W}_{\mathsf{init}}}^{B}g(\cdot;{\bm{x}}))\left(\mathcal{W}-\mathcal{W}_{\mathsf{init}}\right)=R_{B+1}(\mathcal{W},\bm{\xi}), 	
	


where




	
 \displaystyle R_{B+1}(\mathcal{W},\bm{\xi})=\frac{1}{(B+1)!}\left<\evaluated{\frac{dg^{B+1}(\mc{W};x)}{d{\mc{W}}^{B+1}}}_{\mc{W}=\xivec},(\mathcal{W}-\mathcal{W}_{{\mathsf{init}}})^{\otimes B+1}\right>. 	
	


We use the following lemma which upper bounds the  (B+1) -th derivative of  g :




Lemma 2.


With probability at least  1-2\sum_{b=1}^{B}(L_{b}-1)e^{-m/2}  over random initialization  \mathcal{W}_{0} , a BNN  g(\mathcal{W};{\bm{x}})  with  B-1  bottleneck layers satisfies




	
 \displaystyle\left\|\frac{d^{B+1}g(\mathcal{W};{\bm{x}})}{d\mathcal{W}^{B+1}}\right\|_{\rm op}\leq\frac{(3+R/\sqrt{m})^{B}}{\sqrt{\prod_{b=1}^{B-1}d_{b}}}\frac{\|{\bm{x}}\|}{\sqrt{m}}. 	
	


for  \mathcal{W}\in\mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R) .






We apply Lemma 2, and use Cauchy–Schwarz inequality:




	
 \displaystyle|R_{B+1}(\mathcal{W},\bm{\xi})| 	
 \displaystyle\leq\max_{\bm{\xi}\in\mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R)}\frac{1}{(B+1)!}\left<\evaluated{\frac{dg^{B+1}(\mc{W};x)}{d{\mc{W}}^{B+1}}}_{\mc{W}=\xivec},(\mathcal{W}-\mathcal{W}_{{\mathsf{init}}})^{\otimes B+1}\right> 	
	


	
	
 \displaystyle\leq\frac{1}{(B+1)!}\max_{\xi\in\mathbb{B}(\mathcal{W}_{{\mathsf{init}}},R)}\left\|\evaluated{\frac{dg^{B+1}(\mc{W};x)}{d{\mc{W}}^{B+1}}}_{\mc{W}=\xivec}\right\|_{\rm op}\norm{\mc{W}-\mc{W}_{\init}}^{B+1} 	
	


	
	
 \displaystyle\leq\frac{(3+R/\sqrt{m})^{B}}{\sqrt{\prod_{b=1}^{B-1}d_{b}}}\frac{\|{\bm{x}}\|}{\sqrt{m}}R^{B+1}=O\left(\frac{1}{\sqrt{m}}\right), 	
	


with probability at least  1-2\sum_{b=1}^{B}(L_{b}-1)e^{-m/2} .




We use the following lemma to lower bound the  B -th derivative of  g :




Lemma 3.


With probability at least  1-2\sum_{b=1}^{B}L_{b}e^{-m/32}  over random initialization of  \mathcal{W}_{\mathsf{init}} , a BNN  g(\mathcal{W};{\bm{x}})  with  B-1  bottleneck layers satisfies




	
 \displaystyle\left\|\evaluated{\frac{d^{B} g(\mathcal{W};\vx)}{d\mathcal{W}^{B}}}_{\mc{W} =\mc{W}_{\init}}\right\|_{\rm op}\geq 2\|{\bm{x}}\|\prod_{b=1}^{B}\frac{1}{2^{L_{b}/2}\sqrt{d_{b-1}}}. 	
	







Therefore, by Lemma 3, the degree of  (J_{\mathcal{W}_{\mathsf{init}}}^{B}g(\cdot;{\bm{x}}))\left(\mathcal{W}-\mathcal{W}_{\mathsf{init}}\right)  is guaranteed to be  B . Note that if  \|{\bm{x}}\|=0 , then  g  is a zero function which is included in the class of  B -th degree polynomial.
Picking  R=O(1) , we finish proving the approximation result.




Since  g(\mathcal{W};x)  is linear in  W_{b}^{(\ell)}  for  b\in[B],\ell\in[L_{b}] , according to Definition 6,  g(\mathcal{W};x)  is a multilinear function. And the degree of multilinear will be  B  when  m\rightarrow\infty  as  g(\mathcal{W};x)  will transition to a  B -th degree polynomial.
∎








5 Conclusion and discussion



In this work, we show a linear bottleneck neural network (BNN) with  B-1  bottleneck layers t
  - rev_ev_53376affc2736b335bdefea1 · wrk_9151974712d82645e080f50f · parsed_b0bc43f64c1f75e8da31fd5e [40000, 48000): ransitions to a  B^{\rm th}  degree polynomial of parameters when the width of non-bottleneck layers approaches to infinity. This expands the results about the transition to linearity of wide neural networks (WNN).




We also note that a similar result will hold if the first WNN block  f_{1} , in a BNN has non-linear activations.




Acknowledgements:



We are grateful for support of the NSF and the Simons Foundation for the Collaboration on the Theoretical Foundations of Deep Learning11
              1
              
              
              
              
              
              
              
            https://deepfoundations.ai/ through awards DMS-2031883 and #814639. We also acknowledge NSF support through IIS-1815697 and the TILOS institute (NSF CCF-2112665).








References



      
[1]
Zeyuan Allen-Zhu, Yuanzhi Li and Zhao Song

“A Convergence Theory for Deep Learning via Over-Parameterization”

In International Conference on Machine Learning, 2019, pp. 242–252


      
[2]
Sanjeev Arora, Nadav Cohen, Noah Golowich and Wei Hu

“A Convergence Analysis of Gradient Descent for Deep Linear Neural Networks”

In International Conference on Learning Representations, 2018


      
[3]
Sanjeev Arora, Nadav Cohen, Wei Hu and Yuping Luo

“Implicit regularization in deep matrix factorization”

In Advances in Neural Information Processing Systems 32, 2019


      
[4]
Sanjeev Arora, Simon Du, Wei Hu, Zhiyuan Li and Ruosong Wang

“Fine-Grained Analysis of Optimization and Generalization for Overparameterized Two-Layer Neural Networks”

In International Conference on Machine Learning, 2019, pp. 322–332


      
[5]
Peter Bartlett, Dave Helmbold and Philip Long

“Gradient descent with identity initialization efficiently learns positive definite linear transformations by deep residual networks”

In International conference on machine learning, 2018, pp. 521–530

PMLR


      
[6]
Yuan Cao and Quanquan Gu

“Generalization bounds of stochastic gradient descent for wide and deep neural networks”

In Advances in neural information processing systems 32, 2019


      
[7]
Lenaic Chizat, Edouard Oyallon and Francis Bach

“On lazy training in differentiable programming”

In Advances in Neural Information Processing Systems 32, 2019


      
[8]
Simon Du and Wei Hu

“Width provably matters in optimization for deep linear neural networks”

In International Conference on Machine Learning, 2019, pp. 1655–1664

PMLR


      
[9]
Simon Du, Jason Lee, Haochuan Li, Liwei Wang and Xiyu Zhai

“Gradient Descent Finds Global Minima of Deep Neural Networks”

In International Conference on Machine Learning, 2019, pp. 1675–1685


      
[10]
Gauthier Gidel, Francis Bach and Simon Lacoste-Julien

“Implicit regularization of discrete gradient dynamics in linear neural networks”

In Advances in Neural Information Processing Systems 32, 2019


      
[11]
Suriya Gunasekar, Jason Lee, Daniel Soudry and Nati Srebro

“Implicit bias of gradient descent on linear convolutional networks”

In Advances in Neural Information Processing Systems 31, 2018


      
[12]
Kaiming He, Xiangyu Zhang, Shaoqing Ren and Jian Sun

“Deep residual learning for image recognition”

In Proceedings of the IEEE conference on computer vision and pattern recognition, 2016, pp. 770–778


      
[13]
Arthur Jacot, Franck Gabriel and Clément Hongler

“Neural tangent kernel: Convergence and generalization in neural networks”

In Advances in neural information processing systems, 2018, pp. 8571–8580


      
[14]
Prateek Jain, Praneeth Netrapalli and Sujay Sanghavi

“Low-rank matrix completion using alternating minimization”

In Proceedings of the forty-fifth annual ACM symposium on Theory of computing, 2013, pp. 665–674


      
[15]
Ziwei Ji and Matus Telgarsky

“Gradient descent aligns the layers of deep linear networks”

In International Conference on Learning Representations, 2018


      
[16]
Yann LeCun, Yoshua Bengio and Geoffrey Hinton

“Deep learning”

In nature 521.7553

Nature Publishing Group, 2015, pp. 436–444


      
[17]
Chaoyue Liu, Libin Zhu and Mikhail Belkin

“Loss landscapes and optimization in over-parameterized non-linear systems and neural networks”

In Applied and Computational Harmonic Analysis

Elsevier, 2022


      
[18]
Chaoyue Liu, Libin Zhu and Mikhail Belkin

“On the linearity of large non-linear models: when and why the tangent kernel is constant”

In Advances in Neural Information Processing Systems 33, 2020


      
[19]
Pavel Matejka, Le Zhang, Tim Ng, Ondrej Glembek, Jeff Ma, Bing Zhang and Sri Mallidi

“Neural Network Bottleneck Features for Language Identification.”

In Odyssey, 2014


      
[20]
Edward Moroshko, Blake Woodworth, Suriya Gunasekar, Jason Lee, Nati Srebro and Daniel Soudry

“Implicit bias in deep linear classification: Initialization scale vs training accuracy”

In Advances in neural information processing systems 33, 2020, pp. 22182–22193


      
[21]
Praneeth Netrapalli, Prateek Jain and Sujay Sanghavi

“Phase retrieval using alternating minimization”

In Advances in Neural Information Processing Systems 26, 2013


      
[22]
Adityanarayanan Radhakrishnan, Eshaan Nichani, Daniel Bernstein and Caroline Uhler

“On Alignment in Deep Linear Neural Networks”

In arXiv preprint arXiv:2003.06340, 2020


      
[23]
Phillippe Rigollet and Jan-Christian Hütter

“High dimensional statistics”

In Lecture notes for course 18S997 813.814, 2015, pp. 46


      
[24]
Salma Tarmoun, Guilherme Franca, Benjamin Haeffele and Rene Vidal

“Understanding the dynamics of gradient flow in overparameterized linear models”

In International Conference on Machine Learning, 2021, pp. 10153–10161

PMLR


      
[25]
Roman Vershynin

“Introduction to the non-asymptotic analysis of random matrices”

In arXiv preprint arXiv:1011.3027, 2010


      
[26]
Dong Yu and Michael Seltzer

“Improved bottleneck features using pretrained deep neural networks”

In Twelfth annual conference of the international speech communication association, 2011


      
[27]
Difan Zou and Quanquan Gu

“An improved analysis of training over-parameterized deep neural networks”

In Advances in Neural Information Processing Systems, 2019, pp. 2053–2062


    






Appendix




Appendix A Proof of Lemma 2 



Since  \mathcal{W}=({\bm{W}}_{1},\cdots,{\bm{W}}_{B})  and for each  b\in[B] ,  {\bm{W}}_{b}=(W_{b}^{(1)},\cdots,W_{b}^{(L_{b})}) , we split the tensor  \frac{d^{B+1}g(\mathcal{W};{\bm{x}})}{d\mathcal{W}^{B+1}}  into blocks where each block is with respect to weight matrices  W_{b}^{(\ell)}  for  b\in[B],~\ell\in[L_{b}] . Specifically, each block will take the following form:




	
 \displaystyle\frac{d^{B+1}g(\mathcal{W};{\bm{x}})}{\partial W_{i_{1}}^{(j_{1})}\cdots\partial W_{i_{B+1}}^{(j_{B+1})}},~~~~k\in[B+1],~i_{k}\in[B],~j_{k}\in[L_{i_{k}}]. 	
	





Define  C_{L,B}=\left(\sum_{b=1}^{B}L_{b}\right)^{B+1} .
Therefore, there will be in total  C_{L,B}^{B+1}  blocks. By Lemma 10, the spectral norm of  \frac{d^{B+1}g(\mathcal{W};{\bm{x}})}{d\mathcal{W}^{B+1}}  is bounded by the summation of the spectral norm of tensor blocks. Due to the symmetry of the derivative, we only need to consider the “upper triangle” of the tensor:




	
 \displaystyle\left\|\frac{d^{B+1}g(\mathcal{W};{\bm{x}})}{d\mathcal{W}^{B+1}}\right\|_{\rm op}\leq\frac{C_{L,B}^{B+1}}{\binom{C_{L,B}}{B}}\sum_{\sum_{b=1}^{i_{1}-1}L_{b}+j_{1}\leq\sum_{b=1}^{i_{2}-1}L_{b}+j_{2}\leq\cdots\leq\sum_{b=1}^{i_{B+1}-1}L_{b}+j_{B+1}}\left\|\frac{d^{B+1}g(\mathcal{W};{\bm{x}})}{\partial W_{i_{1}}^{(j_{1})}\cdots\partial W_{i_{B+1}}^{(j_{B+1})}}\right\|_{\rm op}. 	
	





By definition, given the tensor block, letting  {\bm{V}}_{B+1}=(V_{1},\cdots V_{B+1})  where  V_{b}  has the same shape with  W_{i_{b}}^{j_{b}}  for  b\in[B+1] , we have




	
 \displaystyle\left\|\frac{\partial^{B+1}g(\mathcal{W};{\bm{x}})}{\partial W_{i_{1}}^{(j_{1})}\cdots\partial W_{i_{B+1}}^{(j_{B+1})}}\right\|_{\rm op}=\sup_{\|V_{b}\|_{F}=1,\forall b\in[B+1]}\left<\f
  - rev_ev_d4112809cd7c76f767740db5 · wrk_fee6dfb6751509074f313d3f · parsed_16eb83fe0648d383c20ed055 [0, 8000): 
Low-Rank Learning by Design: the Role of Network Architecture and Activation Linearity in Gradient Rank Collapse



Bradley T. Baker
††thanks: bbradt.github.io
Affiliation: Translational Research Center for Neuroimaging and Data Science (TReNDs)

Affiliation: Georgia State University, Georgia Institute of Technology, Emory University

Affiliation: Atlanta, GA, 30318

Email: bbradt@gatech.edu

  
Barak A. Pearlmutter

Affiliation: Department of Computer Science

Affiliation: Maynooth University, Ireland

  
Robyn Miller

Affiliation: TReNDs

  
Vince D. Calhoun

Affiliation: TReNDs

  
Sergey M. Plis

Affiliation: TReNDs



Abstract

    
Our understanding of learning dynamics of deep neural networks (DNNs) remains incomplete. Recent research has begun to uncover the mathematical principles underlying these networks, including the phenomenon of “Neural Collapse”, where linear classifiers within DNNs converge to specific geometrical structures during late-stage training. However, the role of geometric constraints in learning extends beyond this terminal phase. For instance, gradients in fully-connected layers naturally develop a low-rank structure due to the accumulation of rank-one outer products over a training batch. Despite the attention given to methods that exploit this structure for memory saving or regularization, the emergence of low-rank learning as an inherent aspect of certain DNN architectures has been under-explored. In this paper, we conduct a comprehensive study of gradient rank in DNNs, examining how architectural choices and structure of the data effect gradient rank bounds. Our theoretical analysis provides these bounds for training fully-connected, recurrent, and convolutional neural networks. We also demonstrate, both theoretically and empirically, how design choices like activation function linearity, bottleneck layer introduction, convolutional stride, and sequence truncation influence these bounds. Our findings not only contribute to the understanding of learning dynamics in DNNs, but also provide practical guidance for deep learning engineers to make informed design decisions.

  



1 Introduction



Deep Neural Networks (DNNs) continue to achieve state-of-the-art performance on a number of complex data sets for a diverse array of tasks; however, modern DNN architectures are notoriously complex, with millions of parameters, nonlinear interactions, and dozens of architectural choices and hyper-parameters which can all significantly effect model performance. Internal complexity and a lack of thorough theoretical groundwork has given DNNs a reputation as “black box” models, where architectures may excel or fail on a given problem with relatively little indication how their structure facilitated that performance. Engineering a neural network that works well on a particular problem can often take the form of fairly arbitrary and exhaustive model tweaking, and even in cases where researchers systematically perturb particular settings, the primary explanations of performance come down to observing minor changes in performance evaluation metrics such as loss, accuracy/precision, dice-scores or other related metrics. In this work, we examine a particular emergent phenomenon in deep neural networks—the collapse of gradient rank during training; however, we take a theory-first approach, examining how bounds on gradient rank collapse appear naturally and deterministically as a result of particular architectural choices such as bottleneck layers, level of nonlinearity in hidden activations, and parameter tying.




This work is part of a growing body of theoretical research studying the dynamics of learning in deep neural networks. Beginning from first principles, Saxe et al. [2013] provided a foundational work on exact solutions to nonlinear dynamics which emerge in fully-connected networks with linear activations, which has inspired a body of related work on simple networks with various architectural or learning setups such as parent-teacher interactions [Goldt et al., 2019a], online learning and overparametrization [Goldt et al., 2019b], and gated networks [Saxe et al., 2022]. This work on theory and dynamics has also been extended to studying high-dimensional dynamics of generalization error [Advani et al., 2020], emergence of semantic representations [Saxe et al., 2019], and other phenomemon which can be first characterized mathematically and observed empirically. Our work in this paper follows this tradition in the literature of beginning with mathematical principles which effect learning dynamics in simple networks, and demonstrating how these principles emerge in practical scenarios.




An additional related body of work studies the phenomemon of Neural Collapse [Papyan et al., 2020; Kothapalli, 2023], in which deep classifier neural networks converge to a set of rigid geometrical constraints during the terminal phase of training, with the geometry of the output space determined exactly by the number of classes (i.e., the rank of the output space). This neural collapse phenomenon has been thoroughly studied as emerging in constrained [Yaras et al., 2022] and unconstrained feature settings [Mixon et al., 2020; Zhu et al., 2021; Tirer & Bruna, 2022], with various loss functions [Lu & Steinerberger, 2020; Han et al., 2021; Zhou et al., 2022b], under transfer learning regimes [Galanti et al., 2021], class imbalance scenarios [Thrampoulidis et al., 2022], and exemplifying effects on the loss-landscapes [Zhou et al., 2022a]. This growing body of work suggests that geometric constraints during learning influence a number of desirable and undesirable deep learning behaviors in practice.




Like the works on neural collapse, we are interested in geometric constraints to learning; however, we follow the example of Saxe et al. and begin our theoretical examination with simple linear networks, showing how we can expand on simple constraints of batch size (previously discussed by Papyan [2018]) to constraints dependent on a number architectural features such as bottlenecked layers, parameter-tying, and level of linearity in the activation. Our work invites the study of network-wide geometric constraints, and while we do not dive into training dynamics in this work, we are able to set a stage which bounds dynamics, hopefully clearing the way for further dynamical analysis in the style of Saxe, Tishby and others. In short, our work provides a study of the architectural constraints on the dimension of the subpaces in which dynamics such as Neural Collapse or those studied by Saxe et al. can occur.




Finally, our work studying the effect of a particular nonlinear activation and its level of linearity stands out from the existing work on purely linear networks and neural collapse in linear classifiers. Although nonlinear activations introduce some complexity to analysis, we can draw from some previous work on analyzing the spectrum of ReLU activations [Dittmer et al., 2019], extending the analysis in that work to its natural consequences with Leaky-ReLU activations and even deriving explicit bounds for numerical estimation of rank which require only singular values of the underlying linear transformations.




Our derivation of upper bounds on gradient dynamics during training also has implications for distributed models which utilized low-rank decompositions for efficient communication. For example, PowerSGD [Vogels et al., 2019] and distributed Auto-Differentiation [Baker et al., 2021] compute a low-rank decomposition of the gradient prior to transfer between distributed data-collection sites. Our theoretical results here can help to provide insights into how high of a rank may be needed to preserve model performance between the pooled and distributed cases, or how much information may be lost when a lower-rank decomposition is used for communication efficiency.




Our primary results in this work are theoretical; however, we perform a num
  - rev_ev_b4925308afd1ab042272519d · wrk_fee6dfb6751509074f313d3f · parsed_16eb83fe0648d383c20ed055 [8000, 16000): ber of empirical verifications and demonstrations which verify our theoretical results and study the implications of our derived bounds on gradient rank for various archictural design choices. In sum, the contributions here include:


(a) 

an upper bound on the rank of the gradient in linear networks;




(b) 

upper bounds on the rank of the gradient in linear networks with shared parameters, such as RNNs and CNNs;




(c) 

extension of previous work on ReLU Singular Values to study the effect of Leaky-ReLUs and the level of linearity on the upper bound of rank;




(d) 

empirical results on numerical data which verify our bounds and implicate particular architectural choices;




(e) 

empirical demonstration of theoretical implications on large-scale networks for Computer Vision and Natural Language Processing.





In addition, there appear to be natural extensions (left for future work) to rank dynamics during training, explicit connections to neural collapse, and implications for rank effects of other architectural phenomena such as dropout layers, batch norms, and more.






2 Theoretical Methods



It is our primary theoretical goal to clearly demonstrate how common architectural choices enforce bounds on the rank of training statistics in deep neural networks. For the time being, we confine our discussion to first-order optimization methods, namely gradient descent and its various flavors. We utilize Reverse-Mode Auto-Differentiation (AD) as our primary theoretical framing device, with low-rank gradients initially appearing as a consequence of batch gradient descent. In §2.1, we introduce our notation and formalize the groundwork which informs our theoretical results in §3.




After the formal introduction to reverse-mode AD, our theoretical results are generated first by following the precedent in [Saxe et al., 2013] of beginning with models with purely linear activations. Utilizing linear activations provides us with the ability to directly apply the machinery of linear algebra, and we derive upper bounds on gradient rank which utilizes only architectural choices in model design such as bottleneck layers and parameter tying.




Following our derivation of gradient bounds for fully-linear models, we extend our theoretical analysis to cover ReLU and Leaky-ReLU nonlinear activations. We briefly connect our results on linear-activated models to previous theoretical work which defined so-called “ReLU Singular Values” [Dittmer et al., 2019]. We then shift our focus to studying how the application of Leaky-ReLU nonlinearities with different negative slopes can effect the numerical approximation of singular values in deep neural networks in practice.




2.1 Reverse-Mode Auto-Differentiation



We will define a simple neural network with depth  L  as the operator  \Phi(\{\mathbf{W}_{i}\}_{i=0}^{L},\{\mathbf{b}_{i}\}_{i=0}^{L},\{\phi_{i}\}_{i=0}^{L}):\mathbb{R}^{m}\rightarrow\mathbb{R}^{n} . This is given a set of weights  \{\mathbf{W}_{1},\dots,\mathbf{W}_{L}\} , bias variables  \{\mathbf{b}_{1},\dots,\mathbf{b}_{L}\} , and activation functions  \{\phi_{1},\dots,\phi_{L}\} , where each function  \phi_{i}:\mathbb{R}^{n}\rightarrow\mathbb{R}^{n}  is an element-wise operator on a vector space.




Let  \mathbf{x}\in\mathbb{R}^{m}  be the input to the network and
 \mathbf{y}\in\mathbb{R}^{n}  be a set of target variables. We
then define  z_{i}  and  a_{i}  as the internal and
external activations at layer  i , respectively, given by a recursive relation:




	
 \displaystyle\mathbf{z}_{0} 	
 \displaystyle=\mathbf{x} 	
 \displaystyle\mathbf{z}_{i} 	
 \displaystyle=\mathbf{W}_{i}\mathbf{a}_{i-1}+\mathbf{b}_{i} 	
	


	
 \displaystyle\mathbf{a}_{0} 	
 \displaystyle=\mathbf{z}_{0} 	
 \displaystyle\mathbf{a}_{i} 	
 \displaystyle=\phi_{i}(\mathbf{z}_{i}) 	
	





To define the sizes of the hidden layers, we have  \mathbf{W}_{i}\in\mathbb{R}^{h_{i-1}\times h_{i}},  with  h_{0}=m  and  h_{L}=n . We note then that  \mathbf{z}_{i},\mathbf{a}_{i}  are column vectors in  \mathbb{R}^{h_{i}} .




Let  \mathcal{L}(\mathbf{y},\mathbf{a}_{L}):\mathbb{R}^{n}\rightarrow\mathbb{R}  be a loss function which measures the error of the estimate of  \mathbf{y}  at  \mathbf{a}_{L} . The gradient update for this loss, computed for the set of weights  \mathbf{W}_{i}  can be written as the outer-product




	
 \nabla_{\mathbf{W}_{i}}=\mathbf{a}_{i-1}\delta_{i}^{\top} 	
	


where  \delta_{i}  is the partial derivative of the output at layer  i  w.r.t its input. At the output layer  L ,  \delta_{L}  is computed as




	
 \delta_{L}=\frac{\partial\mathcal{L}}{\partial\mathbf{a}_{L}}\odot\frac{\partial\phi_{L}}{\partial\mathbf{z}_{L}} 	
	


and subsequent  \delta_{i}  are computed as




	
 \delta_{i}=\delta_{i+1}\mathbf{W}_{i+1}\odot\frac{\partial\phi_{i}}{\partial\mathbf{z}_{i}}. 	
	





These definitions are all given for  x  as a column vector in  \mathbb{R}^{m} ; however, for standard batch SGD we compute these quantities over a batch of  N  samples. If we rewrite the variables  \mathbf{x} ,  \mathbf{y} ,  \mathbf{z}_{i} ,  \mathbf{a}_{i}  and  \delta_{i}  as matrices  \mathbf{X}\in\mathbb{R}^{N\times m} ,  \mathbf{Y}\in\mathbb{R}^{N\times n} ,  \mathbf{Z}_{i},\mathbf{A}_{i},\mathbf{\Delta}_{i}\in\mathbb{R}^{N\times h_{i}} . The gradient can then be computed as the matrix-product




	
 \sum_{k}^{N}\mathbf{a}_{n,i-1}\mathbf{\delta}_{n,i}^{\top}=\mathbf{A}_{i-1}^{\top}\mathbf{\Delta}_{i}. 	
	









3 Theoretical Results



3.1 Bounds on Gradients in Linear Networks



First consider the set of neural networks where  \phi_{i}(\mathbf{x})=\mathbf{x}  is the identity operator  \forall i . These networks are called “linear networks” or equivalently “multi-layer perceptrons” (MLP), and  \mathbf{Z}_{i}=\mathbf{A}_{i},\forall i . For these networks, the rank of the gradients has an exact bound. Trivially, for a given gradient  \nabla_{\mathbf{W}_{i}} , the rank is




	
 \rank(\nabla_{\mathbf{W}_{i}})=\rank({\mathbf{Z}_{i-1}^{\top}\mathbf{\Delta}_{i}})\leq\min\{\rank(\mathbf{Z_{i-1}}),\rank(\mathbf{\Delta}_{i})\}. 	
	





Since in linear networks we can easily compute
 \mathbf{Z}_{i}=\mathbf{X}\prod_{j=1}^{i}\mathbf{W}_{j} ,
we use a similar rule as for the gradient to compute the bound




	
 \rank(\mathbf{Z}_{i})\leq\min\{\rank(\mathbf{X}),\rank(\mathbf{W}_{1}),\dots,\rank(\mathbf{W}_{i})\}. 	
	





For the adjoint variable  \Delta_{i}  we can use the fact that  \frac{\partial\phi}{\partial\mathbf{Z}_{i}}=\mathbf{1}  where  \mathbf{1}  is a matrix of ones in  \mathbb{R}^{N\times h_{i}}  to derive a bound on the adjoint as




	
 \rank(\mathbf{\Delta}_{i})\leq\min\{\rank(\mathbf{W}_{i}),\rank(\mathbf{W}_{i+1}),\dots,\rank(\mathbf{W})_{L},\rank(\frac{\partial\mathcal{L}}{\partial\mathbf{Z}_{L}})\}. 	
	





Therefore, the bound for the gradient rank is




	
 \displaystyle\rank(\nabla_{\mathbf{W}_{i}}) 	
 \displaystyle\leq\min\{\rank(\mathbf{Z_{i-1}}),\rank(\mathbf{\Delta}_{i})\} 	
	
(1)	


	
	
 \displaystyle\leq\min\{\rank(\mathbf{X}),\rank(\mathbf{W}_{1}),\dots,\rank(\mathbf{W}_{i}),\rank(\mathbf{W}_{i+1}),\dots,\rank(\mathbf{W})_{L},\rank(\frac{\partial\mathcal{L}}{\partial\mathbf{Z}_{L}})\} 	
	







3.2 Bounds on Gradients in Linear Networks with Parameter Tying



We will begin our analysis with recurrent neural networks and Back-Propagation through Time (BPTT) [Rumelhart et al., 1986].




3.2.1 Recurrent Layers



Let  \mathcal{X}\in\mathbb{R}^{N\times n\times T}  be the  N  samples of an  n -dimensional variable over a sequence of length  T  (over time, for example). We will set an initial hidden state for this layer as  \mathbf{H}_{i,0}\in\mathbb{R}^{N\times h_{i}} .




Let  f_{i}:\mathbb{R}^{N\times h_{i-1}\times T}\rightarrow\mathbb{R}^{N\times h_{i}\times T}  be the function given by a linear layer with a set of input weights  \mathbf{U}\in\mathbb{R}^{h_{i-1}\times h_{i}}  and a set of hidden weights  \mathbf{V}\in\mathbb{R}^{h_{i}\times h_{i}} . The output 
  - rev_ev_eb164672dbbe1b1275c44c7d · wrk_fee6dfb6751509074f313d3f · parsed_16eb83fe0648d383c20ed055 [16000, 24000): of this layer is computed as the tensor




	
 f_{i}(\mathcal{X})=\{\mathbf{H}_{t,i}\}_{t=1}^{T}=\{\phi_{i}(\mathbf{Z}_{t,i})\}_{t=1}^{T}=\{\phi_{i}(\mathbf{X}_{t}\mathbf{U}_{i}+\mathbf{H}_{t-1,i}\mathbf{V}_{i})\}_{t=1}^{T}. 	
	





The adjoint variables computed during the backward-pass for  \mathbf{U}  and  \mathbf{V} ) can be collected by simply computing the partial derivative as above, at each point in the sequence. Formally, we have




	
 \mathcal{D}_{i}=\{\mathbf{\Delta}_{t,i}\}_{t=1}^{T}=\left\{\left(\Delta_{t,i+1}\mathbf{U}_{i+1}+\mathbf{\Delta}_{t+1,i}\mathbf{V}_{i}\right)\odot\frac{\partial\phi_{i}}{\partial\mathbf{Z}_{t,i}}\right\}_{t=1}^{T} 	
	


where we have  \mathbf{\Delta}_{T+1,i}=\mathbf{0}  for convenience of notation. In the case where the next layer in the network is not recurrent (for example if it is a linear layer receiving flattened output from the RNN), we can set  \mathbf{\Delta}_{t,i+1}  to be the elements of  \mathbf{\Delta}_{i+1}  which correspond to each timepoint  t .




The gradients for  \mathbf{U}_{i}  and  \mathbf{V}_{i}  are then computed as the sum over the products of each element in the sequence




	
 \displaystyle\nabla_{\mathbf{U}_{i}} 	
 \displaystyle=\sum_{t=1}^{T}\mathbf{X}_{t,i}^{\top}\mathbf{\Delta}_{t,i} 	
 \displaystyle\nabla_{\mathbf{V}_{i}} 	
 \displaystyle=\sum_{t=0}^{T-1}\mathbf{H}_{t,i}^{\top}\mathbf{\Delta}_{t,i} 	
	


where  \mathbf{X}_{t,i}  is the input to hidden layer  i  as time  t , and  \mathbf{H}_{t,i}  is the hidden state from layer  i  at time  t .




Bounds on the rank of these matrices amounts to an application of the identity:




	
 \displaystyle\rank(A+B)\leq\rank(A)+\rank(B) 	
	





For the matrix  \mathbf{U}_{i}  for example, the bound can just be written as a sum of the bound in equation 1:




	
 \displaystyle\rank(\nabla_{\mathbf{W}_{i}}) 	
 \displaystyle\leq\sum_{t}^{T}\min\{\rank(\mathbf{X}_{t,i}),\rank(\mathbf{\Delta}_{t,i})\} 	
	
(2)	


	
	
 \displaystyle\leq\sum_{t}^{T}\min\{\rank(\mathbf{X}_{t,i}),\rank(\mathbf{U}_{1}),\dots,\rank(\mathbf{U}_{i}),\rank(\mathbf{U}_{i+1}),\dots,\rank(\mathbf{U})_{L},\rank(\frac{\partial\mathcal{L}}{\partial\mathbf{Z}_{t,L}})\} 	
	
(3)	





Fully linear RNNs are not typically implemented in practice; however, for the purpose of demonstrating how parameter-tying can improve with parameter-tying, the analysis may still prove helpful. The first thing to notice is that even for as small as  T=2 , we reach the potential for full-rank gradients quite quickly (if the rank at each timepoint is half full-rank for eaxmple). Even in the degenerate case when the batch size is  N=1 ,  \nabla_{\mathbf{U}_{i}}  and  \nabla_{\mathbf{V}_{i}}  may reach rank  T . Thus, the analysis of rank no longer depends much on the architecture beyond the number of timepoints chosen, and parameter-tying can effect rank-collapse that emerges from low-rank product bottlenecks in other layers. Rather, it will become of interest to look at correspondences between input such as temporal correlation in order to provide a clearer picture. We will leave this for future work.






3.2.2 Convolutional Layers



We can derive similar bounds to those for recurrent networks for the gradients over convolutional layers. At its core, the underlying principle of sharing gradients over a sequence remains the same; however, the particular architectural choices (stride, image size, kernel size, padding, dilation) which influence the length of this sequence are more numerous for convolutional layers. Thus, since the core idea is the same as for RNNs, our theoretical bounds on gradient rank in convolutional layers are included in our supplementary material.








3.3 Bounds on Gradients in Leaky-ReLU Networks



The bounds we provide on gradient rank in networks with purely linear activations builds off intuitive principles from linear algebra; however, the introduction of nonlinear activations confuses these notions. For a general nonlinear operator  \phi , the notion of singular values which we obtain from linear algebra does not hold. Even though we can compute the SVD of the matrix  \phi_{\alpha}(\mathbf{Z})  for a given layer with internal activations  \mathbf{Z} , little can be initially said about the relationship of the this decomposition to the linear transformations which generated  \mathbf{Z} . Thus, although we can still empirically compute the rank of the resulting matrix from the nonlinear transformation, it is not initially clear how rank-deficiency will propagate through a network as it will in the fully linear case.




Leaky-ReLU (Leaky Rectified Linear Unit) activations are defined as follows:




	
 \displaystyle\phi(x) 	
 \displaystyle=\begin{cases}x&x>0\\
\alpha&\alpha x\leq 0\end{cases} 	
	


where  \alpha\in\mathbb{R}  controls the slope of the activation function in the negative domain. When  \alpha=0  Leaky-ReLUs are equivalent to ReLU activations. Importantly, we notice that Leaky-ReLUs, although globally nonlinear, are piece-wise linear functions at their core. This fact will allow us to show how Leaky-ReLU activations with different levels of nonlinearity effect numerical estimates of rank.




3.3.1 Numerical effect of Leaky-ReLUs on Rank



In this section, we analyze the numerical effect of Leaky-ReLU
nonlinearities on the singular values of the internal activations
 \mathbf{Z}_{i}=\mathbf{A}_{i-1}\mathbf{W}_{i} . Our tactic will be to
observe how the slope  \alpha  can push the singular values of
 \phi_{\alpha}(\mathbf{Z}_{i})  above a numerical threshold used for
estimating rank.




For our numerical threshold, we use  \epsilon\cdot\max_{i}\sigma_{i} , where  \epsilon  is the machine-epsilon for floating-point calculations on a computer, defined such that  \epsilon\in\mathbb{R},0<\epsilon\ll 1 . In practice, machine epsilon is determined by the computing architecture and numerical precision. For example, 32-bit floating-point numbers in PyTorch correspond with a machine epsilon of around  1\times 10^{-7} .  \{\sigma_{i}\}  is the set of singular values of the matrix in question for which we aim to estimate rank.




To connect this numerical threshold to numerical rank, we can estimate the numerical rank of a matrix by determining whether or not each singular value falls above or below that threshold. Formally, we say that the  k th singular value  \sigma_{k}  does not contribute to our estimation of numerical rank if




	
 \displaystyle\sigma_{k} 	
 \displaystyle<\epsilon\cdot\max_{i}\sigma_{i}. 	
	
(4)	


If we can find such a  k , we would therefore conclude that the rank of the matrix is  k-1 . Otherwise, if all singular values fall above this threshold, the matrix is determined to be full rank.




For clarity, in the following derivation we will refer to an arbitrary layer in a feed forward network which has input  \mathbf{X}\in\mathbb{R}^{N\times m} , weight matrix  \mathbf{W}\in\mathbb{R}^{m\times h} , and internal activations  \mathbf{Z}\in\mathbb{R}^{N\times h}  computed as  \mathbf{Z}=\mathbf{X}\mathbf{W} .




Let  \mathbf{D}_{\alpha}(\mathbf{Z})\in\mathbb{R}^{N\times h}  be the matrix with entries corresponding to the linear coefficients from the Leaky-ReLU activation applied to  \mathbf{Z} . In other words, wherever an entry in  \mathbf{Z}  is less than 0, the corresponding entry of  \mathbf{D}_{\alpha}  will have an  \alpha , and where  \mathbf{Z}  is greater than 0, the corresponding entry of  \mathbf{D}_{\alpha}  will be one. Using this construction, we notice that Leaky-ReLU activations can be written as the Hadamard (elementwise) product




	
 \displaystyle\phi_{\alpha}(\mathbf{Z}) 	
 \displaystyle=\mathbf{D}_{\alpha}\odot\mathbf{Z} 	
	
(5)	


Here we have exploited the piecewise linearity of the Leaky-ReLU activation function in order to rewrite the nonlinear function as a product which has useful identities as an linear algebraic operator.




From Zhan [1997], we have the inequality for the singular values of the Hadamard 
  - rev_ev_c09f2abd495b479d3303eb86 · wrk_fee6dfb6751509074f313d3f · parsed_16eb83fe0648d383c20ed055 [24000, 32000): product:




	
 \displaystyle\sum_{i=1}^{K}\sigma_{i}(\mathbf{D}_{\alpha}\odot\mathbf{Z}) 	
 \displaystyle<\sum_{i=1}^{K}\min\{c_{i}(\mathbf{D}_{\alpha}),r_{i}(\mathbf{D}_{\alpha})\}\sigma_{i}(\mathbf{Z}_{i}) 	
	
(6)	


where  c_{1}(\mathbf{D}_{\alpha})\geq c_{2}(\mathbf{D}_{\alpha})\geq\dots\geq c_{h}(\mathbf{D}_{\alpha})  are the 2-norm of the columns sorted in decreasing order, and  r_{i}(\mathbf{D}_{\alpha})  are the 2-norm also in decreasing order.  \sigma_{i}(\mathbf{D}_{\alpha}\odot\mathbf{Z})  is the  i th singular value of the post-activation matrix  \mathbf{D}_{\alpha}\odot\mathbf{Z} , and  \sigma_{i}(\mathbf{Z})  is the  i th singular value of the internal activations  \mathbf{Z} . Here, we let  K  denote the maximum number of singular values in  \mathbf{D}_{\alpha}\odot\mathbf{Z} , and we note that for  \mathbf{Z}  in particular  K=\min(N,m) .




Because the inequality provided from Zhan et al. involves a sum, we cannot provide a one-to-one corresponence between singular values except for the largest, i.e. where  K=1  (since singular values are sorted by magnitude). Rewriting the inequality in equation 6, we get




	
 \displaystyle\sigma_{1}(\mathbf{D}_{\alpha}\odot\mathbf{Z})\leq\min\{c_{1}(\mathbf{D}_{\alpha}),r_{1}(\mathbf{D}_{\alpha})\}\sigma_{1}(\mathbf{Z}_{1}). 	
	
(7)	





Since our aim is to provide a bound like in equation 4, we combine equations 4 and 7 by saying the  i th (post-activation) singular value will not contribute to the estimation of numerical rank if




	
 \displaystyle\sigma_{i}(\mathbf{D}_{\alpha}\odot\mathbf{Z})<\epsilon\sigma_{1}(\mathbf{D}_{\alpha}\odot\mathbf{Z})\leq\epsilon\min\{c_{1}(\mathbf{D}_{\alpha}),r_{1}(\mathbf{D}_{\alpha})\}\sigma_{1}(\mathbf{Z}_{1}) 	
	
(8)	





Thus, we have a new bound that itself does not rely on the singular values computed post-activation:




	
 \displaystyle\sigma_{i}(\mathbf{D}_{\alpha}\odot\mathbf{Z}) 	
 \displaystyle<\epsilon\min\{c_{1}(\mathbf{D}_{\alpha}),r_{1}(\mathbf{D}_{\alpha})\}\sigma_{1}(\mathbf{Z}) 	
	
(9)	





Because we are dealing with Leaky-ReLU activations in particular, the 2-norm of  c_{i}(\mathbf{D}_{\alpha})  and  r_{i}(\mathbf{D}_{\alpha})  take on a particular closed form. Indeed, we have




	
 \displaystyle c_{i}(\mathbf{D}_{\alpha}) 	
 \displaystyle=\sqrt{N_{-}\alpha^{2}+N_{+}} 	
 \displaystyle r_{i}(\mathbf{D}_{\alpha}) 	
 \displaystyle=\sqrt{M_{-}\alpha^{2}+M_{+}} 	
	


where  N_{-}  is the number of rows in column  i  which fall into the negative domain of the Leaky-ReLU activation, and  N_{+}  is the number of rows which fall into the positive domain. Similarly,  M_{-}  and  M_{+}  count the number of columns in the negative and positive domains in row  i . In other words, we can exactly determine the threshold at which a singular value will fail to contribute to numerical estimation of rank if we know the non-negative coefficient and can count the number of samples which reside in particular regions of the activation function’s domain.




We note that while this bound is looser than that computed using the singular values post-activation, it does provide us with an analytical description of how that bound changes in the worst case entirely in terms of the underlying linear activation and where it falls within the domain, and the linearity parameter  \alpha . Indeed, we see that the bound is proportional to the linearity of the slope in the negative domain and will be smallest when  \alpha=0 . We can also see that the bound will be higher when there are mostly positive samples and features in a given batch and lower whenever samples or features fall into the negative domain.




So far, we have confined our theoretical analysis to the effect of rank on activations, and have not given any discussion to the effect on the adjoint variables  \Delta . It turns out that a similar kind of analysis to what is performed here can be applied to any piecewise linear function, and since the derivative of Leaky-ReLU is piecewise-linear, we can derive a similar bound to the one provided in (9). We have provided the full derivation for the effect of Leaky-ReLUs on adjoint rank in the supplement.










4 Empirical Methods











Dataset
	
# Samples	


Subspace
	


Type
	






Gaussian
	
 16384 	


 \mathbb{R}^{N\times m} 
	


Numeric
	




Sinusoids
	
 16384 	


 \mathbb{R}^{N\times m\times T} 
	


Numeric
	




MNIST
	
 6\times 10^{4} 	


 \mathbb{R}^{N\times H\times W} 
	


Image
	




CIFAR10
	
 6\times 10^{4} 	


 \mathbb{R}^{N\times H\times W} 
	


Image
	




TinyImageNet
	
 10^{5} 	


 \mathbb{R}^{N\times 3\times H\times W} 
	


Image
	




WikiText
	
 >10^{8} 	


 \mathbb{R}^{N\times\lvert V\rvert\times T} 
	


Text
	




Multi30k
	
 >3\times 10^{5} 	


 \mathbb{R}^{N\times\lvert V\rvert\times T} 
	


Text
	



Table 1: The Data Sets evaluated as part of our empirical verification. For space, only the Gaussian and Sinusoid data sets are included in the main body of text, and the remaining data sets are included in the supplementary material.






Model	
Datasets	




MLP	
Gaussian	


Elman RNN	
Sinusoids	


BERT	
WikiText	


XLM	
Multi30k	


ResNet16	
MNIST, CIFAR10, ImageNet	


VGG11	
MNIST, CIFAR10, ImageNet	



Table 2: The models evaluated as part of our empirical verification. For space and demonstrating key features, we include results from the Fully Connected Network, Elman RNN, and ResNet16 in the main text. Additional model architectures are included in the supplement.





In this section, we describe how we perform empirical verification and practical demonstration of our theoretical results from the previous section. Since our focus is on gradient rank enforced by architectural design and not how rank may change dynamically during training, we omit many of the standard model-training results such as loss curves or acuraccy metrics from the main text; however, these figures are included in the supplementary material for this work.




We perform two broad classes of experiment: simple verification, and large-scale demonstration. In the first class of experiments, we show how the bounds derived in our theoretical results appear in simple, numerical experiments, where it is easy to verify how particular architectural choices and level of nonlinearity effect the bound of the gradient rank. In the second class of experiments, we perform larger-scale experiments and demonstrate how our derived bounds can also effect these models in practice. These latter class of experiments utilize models which include modules such as Drop-Out, BatchNorms, and LayerNorms. We do not explore these additional modules theoretically in this work, even though they may have an influence on gradient rank [Daneshmand et al., 2020]; however, we believe this allows for a productive direction for future theoretical and empirical work.




In both styles of experiment, the primary architectural elements we demonstrate when possible are: 1) bottleneck layers, i.e., layers within a network which have a much smaller number of neurons than their input and output spaces, 2) length of sequences in parameter tying, 3) low-rank input/output spaces, 4) level of non-linearity in hidden activations.




For the sake of numerical verification, we implement auto-encoding networks on two numerical datasets. For our first data set, we generate an  m -dimensional gaussian  X\in\mathbb{R}^{N\times m}  as
 \mathbf{x}\sim\mathcal{N}(\mu_{i},\Sigma_{i})  We then use a fully-connected network as an auto-encoder to reconstruct the random samples.




Our second kind of numerical data is generated by sine waves of the form
 \mathbf{x}_{i,j}=a_{i,j}\sin(b_{i,j}t)+c_{i,j},\,\,  where we sample the parameters  a_{i,j},b_{i,j},c_{i,j}  for a particular sample  i  and dimension  j  independently from their own univariate Gaussian distributions  a_{i,j}\sim\mathcal{N}(\mu_{a},\sigma_{a}),b_{i,j}\sim\mathcal{N}(\mu_{b},\sigma_{b}),c_{i,j}\sim\mathcal{N}(\mu_{c},\sigma_{c}) . We choose  t 
  - rev_ev_e4d7fb2ed263f9fa2f1319d5 · wrk_fee6dfb6751509074f313d3f · parsed_16eb83fe0648d383c20ed055 [32000, 40000):  to be  T -many points in the interval  [-2\pi,2\pi] . We then used an RNN with Elman Cells, GRUs and LSTMs to reconstruct the input sequence, and demonstrate how four architectural principles effect our derived bound gradient rank.




For our larger-scale experiments, we choose two popular data sets from computer vision and natural language processing. We choose Cifar10 [Krizhevsky et al., 2009] and a Tiny-ImageNet (a Subset of ImageNet [Deng et al., 2009]) for computer vision, and we choose WikiText [Merity, 2016] for natural language processing. Because our empirical analysis requires repeated singular value decompositions and multiple architectural tweaks, we avoid overly long experiment runtimes by using relatively smaller-sized versions of popular network architectures which can fit alongside batches on single GPUs. In terms of computer-vision architectures, we utilize ResNet16 [He et al., 2016] and VGG11 [Simonyan & Zisserman, 2014], and for natural language processing, we utilize the BERT [Devlin et al., 2018] and XLM [Lample & Conneau, 2019] transformers for Language Modeling and Machine Translation respectively. Again, since we are interested primarily in rank as initially bounded by architecture, we do not use pretrained weights, and we only train models for a maximum of 100 epochs.




For both numerical verification and large-scale experiments, all models were trained using  k=5 -fold cross validation, with 4 uniquely initialized models on each fold for a total of 20 models per result. The rank metrics in the following section are thus accumulated over these 20 runs.






5 Empirical Results



In this section, we present some of the key results of our empirical verification and large-scale demonstrations. As the main results in this work are theoretical, we only include a few selected empirical results to demonstrate a few key empirical hypotheses which emerge naturally from out theoretical work. We include a number of additional data sets and architectures in the supplementary material which demonstrate variants or minor extensions of the hypotheses investigated here. For a complete list of which data sets and architectures are included in the main text or in the supplement see tables 2 and 2.




5.1 Numerical Verification



Hypothesis 1: Bottleneck layers reduce gradient rank throughout linear networks. The bound computed in (1) suggests that reducing the size of a particular layer in a fully-connected network will reduce gradients throughout that network, regardless of the size of the input activations or adjoints computed at those layers. In Figure 1, we provide a demonstration of this phenomenon in a simple fully-connected network used for reconstructing gaussian mixture variables. In Figure 1 (left), we provide the numerical estimate of the gradient rank at each in a 3-layer network with each layer having the same dimension as the input ( d=128 ). In Figure 1 (right), we provide the same rank estimates withe the middle layer being adjusted to contain only 16 neurons. We clearly see that our bound in (1) holds, and we can see that the two layers preceding the bottleneck have their rank bounded by the adjoint, and the following layers are bounded by activation rank.




Figure 1: For a 3-layer Linear FC network, we plot the mean rank of gradients, activation, and deltas change with respect to the size of a neuron bottleneck in the middle layer. The axis axis provides the name of the module, with depth increasing from right to left. In each panel, green, blue and orange bars represent the estimated rank of gradients, activations and deltas respectively. Black vertical lines on a bar indicate the standard error in the mean estimated rank across folds and model seeds.


Hypothesis 2: Parameter-Sharing such as in BPTT restores gradient rank according to the number of points in the accumulated sequence In §3.2 we discussed how parameter-tying restores gradient rank in models which accumulate gradients over sequence, such as RNNs using BPTT (§3.2.1) or CNNs (§3.2.2) accumulating over an image. Indeed, the number of points over which back-propagation is performed will effect how much of the gradient rank is restored in the presence of a bottleneck. In Figure 2, we demonstrate the gradient rank in an 3-layer Elman-Cell RNN [Elman, 1990] trained to reconstruct high-dimensional, sinusoidal signals. We introduce a severe bottleneck in the second RNN, constraining its hidden units to 2, with the other RNNs having 128 hidden units each. We demonstrate how the introduced gradient bottleneck is ameliorated in the adjacent layers according to the number of timepoints included in truncated BPTT over the sequence. With a maximum of 50 timepoints, the bottleneck can at most be restored to a rank of 100. We show how this phenomenon extends to image size in larger scale ResNet and VGG11 networks in figures 7 and 7 in the supplement, and in BPTT in a BERT transformer in 8.




Figure 2: For a 3-layer Elman-Cell RNN, we show how mean rank of gradients, activation, and deltas change with respect to the number of timepoints used in truncated BPTT. The x axis groups particular modules, with depth increasing from right to left. Each colored bar shows the mean estimated rank over multiple seeds and folds using a different sequence length for truncated BPTT.


Hypothesis 3: Using the derivation in
§3.3, we can compute the bound over
which an estimated singular value will contribute to the rank,
without computing the eigenvalues themselves One of the primary
empirical upshots of the theoretical work in
§3.3.1 is that using only the
singular values of the underlying linearity and a count of how samples
contribute to particular areas of the domain of our nonlinearity, we
can compute the bound over which singular values will cease to
contribute to the estimated rank. In Figure 3 we construct a low-rank random variable by computing the matrix product of two low-rank gaussian variables. We then compute the estimated eigenvalues after applying a Leaky-ReLU nonlinearity. We then estimate the bound to rank contribution first by computing it using the maximum estimated singular value, and then using the boundary we derived in (9) which does not require singular values. This empirical demonstration indicates that this derived bound is equivalent to numerical boundary on singular value contribution to rank computed from the output of the leaky-ReLU. This demonstrates that our theoretical result allows for exact prediction of when singular values will no longer contribute to rank, using only the singular values of the input to the activation function. For all experiments we used 64-bit floating point numbers, and we see that our bound is vanishingly close to the actual estimate, and the corresponding rank estimates are exactly correct. We additionally performed experiments with 32 bit floating point numbers and though the accumulated error is larger between the pre and post activataion bounds, it is still lower than  1e^{-6}  - full plots for these experiments and the rank estimates for both numerical types can be found in the supplements in figures 9, 10, 11 and 12.





 Refer to caption 

 Refer to caption 

 Refer to caption 


Figure 3: A numerical exploration of the derived boundary over which a given eigenvalue computed on a Leaky-ReLU activation  \sigma_{k}  will cease to contribute to the rank. For each experiment we generate 1000  M\times M  matrices with a known latent rank  k , and we compute the singular value bound for contribution to the rank using the singular values with the post-activation singular values (blue curve) and then the pre-activation singular values using equation 5 (orange curve). We also plot the error between the post and pre-activation bounds (green curve).
(9) with a blue dotted line. For each experiment we show how the bound changes as a function of the linearity  \alpha  of the Leaky-ReLU activation function.


Hypothesis 4: The ne
  - rev_ev_c401b5fb7271f247a7b428fb · wrk_fee6dfb6751509074f313d3f · parsed_16eb83fe0648d383c20ed055 [40000, 48000): gative slope of the Leaky-ReLU activation is related to the amount of gradient rank restored. Although our theoretical analysis in §3.3.1 was given primarily in terms of how Leaky-ReLU contributes to the rank of the input activations, it stands to reason that the resulting product of activations and adjoint variables would be affected by the negative slope as well. In Figure 4, we implement a 3-layer fully-connected network for reconstruction of Gaussian variables, and we compute the rank of the gradients changing as a function of the slope of the Leaky-ReLU activation. We use a network with 128 neurons at the input and output layers and a 2-neuron bottleneck layer. Our results indicate that pure ReLU activations do not fully restore gradient rank in either direction of back-propagation; however, the negative slope does increase estimated rank close to full-linearity. As the activations approach linearity, the rank returns to the gradient bottleneck.



 Refer to caption 
Figure 4: For a 5-layer (6 weight) FC network with Leaky-ReLU activations, we show how mean rank of gradients, activation, and deltas change with respect to the negative slope  \alpha  of the noninearity. Layer sizes are plotted on the x axis with the depth increasing from left to right. We enforce a bottleneck of 2 neurons in the central layer. For each module, we estimate the rank and provide a colorbar corresponding to the level of nonlinearity increasing in the range of [0,1]. 






6 Discussion



Our theoretical bound on gradient rank in linear networks provides a number of startling insights. As we empirically demonstrate in Figure 1, linear networks with bottleneck layers are constrained to low-rank learning dynamics, where the rank cannot exceed that of the smallest number of neurons in the network. Beyond the somewhat artificial introduction of bottlenecked layers, these constraints also emerge when dealing with low-dimensional input spaces (even when they are embedded in higher-dimensional spaces like in Figure 1 in supplement). Perhaps more startling is the realization that in supervised learning tasks with relatively few output variables (such as only 10 neurons for 10 classes in Cifar10/MNIST, which can be seen in the rank of the linear classifier in Figures 2+3), the gradient rank throughout the entire network will not exceed that number of variables. When using linear activations, this finding suggests that the ramifications of neural collapse to input layers beyond the terminal linear classifier, with Neural Collapse playing a role at all phases of training, not just during the terminal phase. Since our analysis in this work is on architectural constraints which will affect dynamics during all training, further work studying the actual gradient dynamics and their effect on the weights during training is needed to fully flesh-out the connection to neural collapse.




Through our analysis of linear networks, we also provide an explanation for how parameter-tying mitigates the tight constraints on rank which may emerge due to bottlenecks. In Figures 3 and 4 our empirical verification demonstrates that when low-rank gradients computed at each point in the sequence, rank may be partially restored; however, the level to which rank is restored depends on the length of the sequence. The implication for networks with parameter tying is that aggressively truncated sequences in parameter-tied networks will still be affected by low-rank gradient dynamics.




Our theoretical result identifying how to compute the numerical boundary on rank for Leaky-ReLU networks provides a novel theoretical extension to how nonlinear activations can affect learning dynamics. Additionally, the ability to control the negative slope of the Leaky-ReLU activations allows us to demonstrate how numerical precision can affect the bounds. At the end of our analysis; however, we are left with a boundary that is highly data-dependent, and as we show in Figure 4 even fully nonlinear ReLU activations may lower the numerical estimation of rank. This remaining data-dependence in our theory suggests that there is only so much insight to be gained from architectural choice alone, and future work will require analysis of how particular input and output spaces may impose particular boundaries or dynamics on gradient rank. This input/output analysis may also provide deeper insights and tighter bounds the affects of nonlinear activations and parameter tying in particular, with highly correlated or sparse input and output spaces potentially affecting bounds and dynamics.




One limitation of our analysis in this work is that we have purposely avoided relating the emergence of low-rank phenomenon to model performance on particular tasks. Our reason for shying away from this discussion is that model performance is closely related to dynamics throughout the entire training phase, and our theoretical results apply to networks at any phase of training, and as such are agnostic to whether a model performs well or not. Our work here provides ample groundwork for analyzing the dynamics within our derived boundaries, and so we leave the connection of gradient rank collapse and performance as future work which can focus on correspondences between collapse and dynamics.




A further limitation of our analysis is that we have confined the work to constraints on how gradient rank without taking into account how rank may change during training. This step is needed in order to fully realize the connection to Neural Collapse and to the kinds of dynamics observed by Saxe et al. ;however, our analysis has shown that regardless of dynamics we can provide sensible contraints on gradient rank entirely on the architecture alone. This step in effect sets the stage for further studies of dynamics in terms of the rank or spectrum of the gradients during learning by defining the boundaries within which those dynamics can occur.




An additional constraint of our analysis here is our restriction to analyzing linear and Leaky-ReLU networks. Our primary reason for doing this is that with minimal theoretical pretext, Linear and Leaky-ReLU networks call be discussed within the machinery of linear algebra. Other nonlinear activations such as the hyperbolic tangent, logistic sigmoid, and swish require significant theoretical pretext before the linear-algebraic notions of singular values and rank can be applied. Future work may be able to draw on mathematical fields of functional analysis (in the style of Dittmer et al. [2019]), algebraic topology [Cox et al., 2005], or analysis of linearized activations (as is done in Bawa & Kumar [2019]) to provide theoretical frameworks for studying low-rank dynamics. We leave this as a substantial opening for future work.




6.1 Connection to ReLU-Singular Values



One initial theoretical answer to analyse particular nonlinearities involves extending the notion of singular values to certain nonlinear functions which are locally linear, such as ReLU or Leaky-ReLU activations [Dittmer et al., 2019]. For the nonlinear operator  \phi_{\alpha}(\mathbf{Z})=\LeakyReLU_{\alpha}(\mathbf{Z}) , where  \alpha\in[0,1]  controls the slope of the activation when  \mathbf{Z}<0 . We note that when  \alpha=0 , this is equivalent to a ReLU activation and when  \alpha=1  it is equivalent to a Linear activation.




Following Dittmer et al. [2019], for a matrix  \mathbf{Z}\in\Re^{m\times n}  the  k th “Leaky-ReLU Singular Value” is defined for the operator  \phi_{\alpha}(\mathbf{Z})  as







	
 s_{k}(\phi_{\alpha}(\mathbf{Z}))=\min_{\rank\mathbf{L}\leq k}\max_{x\in\mathcal{B}}\lVert\LeakyReLU_{\alpha}(\mathbf{Z}x)-\LeakyReLU_{\alpha}(\mathbf{L}x)\rVert. 	
	
(10)	


In Dittmer et al. [2019], the extension of the notion of ReLU singular values to Leaky-ReLUs carries naturally; however, for completeness, we have included Leaky-ReLU-specific versions of each of the proofs from that work in the supplement. Among these results,
  - rev_ev_e7838530e51d5c1aa73b9bba · wrk_fee6dfb6751509074f313d3f · parsed_16eb83fe0648d383c20ed055 [48000, 56000):  we have the following lemma:




Lemma:  Let  \phi_{\alpha}(\mathbf{Z})=\LeakyReLU_{\alpha}(\mathbf{Z})  for  \mathbf{Z}\in\Re^{n\times m} , then




	
 s_{k}(\phi_{\alpha}(\mathbf{Z}))\leq\sigma_{k}(\mathbf{Z}) 	
	
(11)	


In other words, the Leaky-ReLU singular values will be bounded above by the singular values of the underlying linear transformation  \mathbf{Z} . It follows then that as we increase  \alpha  along the interval [0, 1], the analogous notion of ” rank (the number of non-zero values of  s_{k} ) will converge converge upward to the linear rank of  \mathbf{Z} , and our boundaries will still hold.








7 Conclusion



In this work, we have presented a theoretical analysis of gradient rank in linear and Leaky-ReLU networks. Specifically, we have shown that intuitive bounds on gradient rank emerge as direct consequences of a number of architectural choices such as bottleneck layers, parameter tying, and level of linearity in hidden activations. Our empirical verification and demonstration illustrate the computed bounds in action on numerical and real data sets. The bounds we provide connect simple principles of architectural design with gradient dynamics, carving out the possible space in which those dynamics may emerge. Our work thus serves as a groundwork for continued study of the dynamics of neural spectrum collapse and gradient dynamics, not only in linear classifiers, but in many classes of network architecture.






References



      
Advani et al. [2020]

Madhu S. Advani, Andrew M. Saxe, and Haim Sompolinsky.


High-dimensional dynamics of generalization error in neural networks.


Neural Networks, 132:428--446, 2020.





      
Baker et al. [2021]

Bradley T. Baker, Aashis Khanal, Vince D. Calhoun, Barak A. Pearlmutter, and Sergey M. Plis.


Peering beyond the gradient veil with distributed auto differentiation.


arXiv preprint arXiv:2102.09631, 2021.



      
Bawa & Kumar [2019]

Vivek Singh Bawa and Vinay Kumar.


Linearized sigmoidal activation: A novel activation function with tractable non-linear characteristics to boost representation capability.


Expert Systems with Applications, 120:346–356, 2019.



      
Cox et al. [2005]

David A. Cox, John Little, and Donal O’shea.


Using algebraic geometry, volume 185.


Springer Science & Business Media, 2005.



      
Daneshmand et al. [2020]

Hadi Daneshmand, Jonas Kohler, Francis Bach, Thomas Hofmann, and Aurelien Lucchi.


Batch normalization provably avoids ranks collapse for randomly initialised deep networks.


Advances in Neural Information Processing Systems, 33:18387–18398, 2020.



      
Deng et al. [2009]

Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li, and Li Fei-Fei.


Imagenet: A large-scale hierarchical image database.


In 2009 IEEE conference on computer vision and pattern recognition, pp.  248–255. Ieee, 2009.



      
Devlin et al. [2018]

Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova.


Bert: Pre-training of deep bidirectional transformers for language understanding.


arXiv preprint arXiv:1810.04805, 2018.



      
Dittmer et al. [2019]

Sören Dittmer, Emily J. King, and Peter Maass.


Singular values for ReLU layers.


IEEE Transactions on Neural Networks and Learning Systems, 31(9):3594–3605, 2019.



      
Elman [1990]

Jeffrey L Elman.


Finding structure in time.


Cognitive science, 14(2):179–211, 1990.



      
Galanti et al. [2021]

Tomer Galanti, András György, and Marcus Hutter.


On the role of neural collapse in transfer learning.


arXiv preprint arXiv:2112.15121, 2021.



      
Goldt et al. [2019a]

Sebastian Goldt, Madhu Advani, Andrew M. Saxe, Florent Krzakala, and Lenka Zdeborová.


Dynamics of stochastic gradient descent for two-layer neural networks in the teacher-student setup.


Advances in neural information processing systems, 32, 2019a.



      
Goldt et al. [2019b]

Sebastian Goldt, Madhu S. Advani, Andrew M. Saxe, Florent Krzakala, and Lenka Zdeborová.


Generalisation dynamics of online learning in over-parameterised neural networks.


arXiv preprint arXiv:1901.09085, 2019b.



      
Han et al. [2021]

X. Y. Han, Vardan Papyan, and David L. Donoho.


Neural collapse under MSE loss: Proximity to and dynamics on the central path.


arXiv preprint arXiv:2106.02073, 2021.



      
He et al. [2016]

Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun.


Deep residual learning for image recognition.


In Proceedings of the IEEE conference on computer vision and pattern recognition, pp.  770–778, 2016.



      
Kothapalli [2023]

Vignesh Kothapalli.


Neural collapse: A review on modelling principles and generalization.


arXiv preprint arXiv:2206.04041, 2023.



      
Krizhevsky et al. [2009]

Alex Krizhevsky, Geoffrey E. Hinton, et al.


Learning multiple layers of features from tiny images.


2009.



      
Lample & Conneau [2019]

Guillaume Lample and Alexis Conneau.


Cross-lingual language model pretraining.


arXiv preprint arXiv:1901.07291, 2019.



      
Lu & Steinerberger [2020]

Jianfeng Lu and Stefan Steinerberger.


Neural collapse with cross-entropy loss.


arXiv preprint arXiv:2012.08465, 2020.



      
Merity [2016]

Stephen Merity.


The wikitext long term dependency language modeling dataset.


Salesforce Metamind, 9, 2016.



      
Mixon et al. [2020]

Dustin G. Mixon, Hans Parshall, and Jianzong Pi.


Neural collapse with unconstrained features.


arXiv preprint arXiv:2011.11619, 2020.



      
Papyan [2018]

Vardan Papyan.


The full spectrum of deepnet Hessians at scale: Dynamics with SGD training and sample size.


arXiv preprint arXiv:1811.07062, 2018.



      
Papyan et al. [2020]

Vardan Papyan, X. Y. Han, and David L. Donoho.


Prevalence of neural collapse during the terminal phase of deep learning training.


Proceedings of the National Academy of Sciences, 117(40):24652–24663, 2020.



      
Rumelhart et al. [1986]

D. E. Rumelhart, G. E. Hinton, and R. J. Williams.


Learning representations by back–propagating errors.


Nature, 323:533–6, 1986.



      
Saxe et al. [2022]

Andrew Saxe, Shagun Sodhani, and Sam Jay Lewallen.


The neural race reduction: dynamics of abstraction in gated networks.


In International Conference on Machine Learning, pp.  19287–19309. PMLR, 2022.



      
Saxe et al. [2013]

Andrew M. Saxe, James L. McClelland, and Surya Ganguli.


Exact solutions to the nonlinear dynamics of learning in deep linear neural networks.


arXiv preprint arXiv:1312.6120, 2013.



      
Saxe et al. [2019]

Andrew M. Saxe, James L. McClelland, and Surya Ganguli.


A mathematical theory of semantic development in deep neural networks.


Proceedings of the National Academy of Sciences, 116(23):11537–11546, 2019.



      
Simonyan & Zisserman [2014]

Karen Simonyan and Andrew Zisserman.


Very deep convolutional networks for large-scale image recognition.


arXiv preprint arXiv:1409.1556, 2014.



      
Thrampoulidis et al. [2022]

Christos Thrampoulidis, Ganesh Ramachandra Kini, Vala Vakilian, and Tina Behnia.


Imbalance trouble: Revisiting neural-collapse geometry.


Advances in Neural Information Processing Systems, 35:27225–27238, 2022.



      
Tirer & Bruna [2022]

Tom Tirer and Joan Bruna.


Extended unconstrained features model for exploring deep neural collapse.


In International Conference on Machine Learning, pp.  21478–21505. PMLR, 2022.



      
Vogels et al. [2019]

Thijs Vogels, Sai Praneeth Karimireddy, and Martin Jaggi.


PowerSGD: Practical low-rank gradient compression for distributed optimization.


Advances in Neural Information Processing Systems, 32, 2019.



      
Yaras et al. [2022]

Can Yaras, Peng Wang, Zhihui Zhu, Laura Balzano, and Qing Qu.


Neural collapse with normalized features: A geometric analysis over the riemannian manifold.


arXiv preprint arXiv:2209.09211, 2022.



      
Zhan [1997]

Xingzhi Zhan.


Inequalities for the singular values of Hadamard products.


SIAM Journal on Matrix Analysis and Appl
  - rev_ev_ab4bd02f0ff94b3c466240b4 · wrk_fee6dfb6751509074f313d3f · parsed_16eb83fe0648d383c20ed055 [56000, 64000): ications, 18(4):1093–1095, 1997.



      
Zhou et al. [2022a]

Jinxin Zhou, Xiao Li, Tianyu Ding, Chong You, Qing Qu, and Zhihui Zhu.


On the optimization landscape of neural collapse under mse loss: Global optimality with unconstrained features.


In International Conference on Machine Learning, pp.  27179–27202. PMLR, 2022a.



      
Zhou et al. [2022b]

Jinxin Zhou, Chong You, Xiao Li, Kangning Liu, Sheng Liu, Qing Qu, and Zhihui Zhu.


Are all losses created equal: A neural collapse perspective.


arXiv preprint arXiv:2210.02192, 2022b.



      
Zhu et al. [2021]

Zhihui Zhu, Tianyu Ding, Jinxin Zhou, Xiao Li, Chong You, Jeremias Sulam, and Qing Qu.


A geometric analysis of neural collapse with unconstrained features.


Advances in Neural Information Processing Systems, 34:29820–29834, 2021.



    




Appendix A Notation



See Table 3.







Symbol	
Subspace	
Definition	


Data Set Notation	


 m 	
 \mathbb{N}_{+} 	


Number of Input Features
	


 \mathbf{x} 	
 \Re^{m} 	


Single input Sample
	


 N 	
 \mathbb{N}_{+} 	


Number of Samples
	


 \mathbf{X} 	
 \Re^{N\times m} 	


Data set features with  N  samples and  m  features
	


 n 	
 \mathbb{N}_{+} 	


Number of Target Features
	


 \mathbf{y} 	
 \Re^{n} 	


Single target sample
	


 \mathbf{Y} 	
 \Re^{N\times n} 	


Data set targets with  N  samples and  n  features
	


 T 	
 \mathbb{N}_{+} 	


Length of Data Sequence
	


 \mathcal{X} 	
 \Re^{N\times m\times T} 	


Data set feature tensor:  N  samples,  m  features, sequence length  T 
	


Network Architecture	


 L 	
 \mathbb{N}_{+} 	


Number of Layers in Neural Network
	


 h_{i} 	
 \mathbb{N}_{+} 	


Number of Neurons at Network Layer  i 
	


 \mathbf{W}_{i} 	
 \Re^{h_{i-1}\times h_{i}} 	


Weight matrix from layers  i-1  to  i 
	


 \mathbf{b}_{i} 	
 \Re^{h_{i}} 	


Bias at layer  i 
	


 \phi_{i} 	
 \phi_{i}:\Re^{h_{i}}\rightarrow\Re^{h_{i}} 	


Activation function at layer  i 
	


 \mathbf{\Phi}(\{\mathbf{W}_{i}\}_{i=0}^{L},\{\mathbf{b}_{i}\}_{i=0}^{L},\{\phi_{i}\}_{i=0}^{L}) 	
 \mathbf{\Phi}:\Re^{m}\rightarrow\Re^{n} 	


 L -layer Neural network
	


 h_{0}=m 	
 \mathbb{N}_{+} 	


Number of Neurons at Input
	



Table 3: Important notation used throughout the main work.




Appendix B Parameter Tying: Bounds on Gradients in Convolutional Layers with Linear Activations



Our derivation of bounds on the gradient rank of convolutional layers will follow much of what was derived for RNNs. The primary difference will appear in the number of steps over which gradients are accumulated, and their relationship to image size, stride, kernel size, padding, etc.




Suppose we are working on a convolution of dimension  m . If we let  N  denote the size of a given batch, and let  C_{in} ,  C_{out}  be the input/output channels, and let  \mathbf{w}_{in}\in\mathbb{N}_{+}^{m}  be a list of image dimensions (such as Height and Width for a 2d image). Then the input image to the convolution is denoted as a tensor  \mathcal{X}\in\Re^{N\times C_{in}\times w_{in,1}\times w_{in,2}\times\dots\times w_{in,m}} .




Suppose we are performing a convolution with a kernel sizes  \mathbf{k}\in\mathbb{N}^{m}_{+} , dilations  \mathbf{d}\in\mathbb{N}^{m}_{+} , padding  \mathbf{p}\in\mathbb{N}^{m}_{+} , and stride  \mathbf{s}\in\mathbb{N}^{m}_{+} . The weight tensor for this convolution is denoted as  \mathcal{W}\in\Re^{C_{out}\times C_{in}\times\mathbf{k}_{1}\times\mathbf{k}_{2}\times\dots\times\mathbf{k}_{m}} . The output of this convolution is thus computed as the tensor  \mathcal{Y}\in\Re^{N\times C_{out}\times w_{out,1}\times w_{out,2}\times\dots\times w_{out,m}} :




	
 \displaystyle\mathcal{Y}_{i,j,...} 	
 \displaystyle=\sum_{k=1}^{C_{in}}\mathcal{W}_{i,k,...}\star\mathcal{X}_{i,k,...} 	
	


where  \star  is the  m -dimensional cross-correlation operator.




Following reverse-mode auto-differentiation for  m -dimensional convolutions, the gradient of  \mathcal{W}  is computed as a convolution between the input  \mathcal{X}  and the adjoint from the backward pass  \mathbf{\Delta} :







	
 \displaystyle\nabla_{\mathcal{W}} 	
 \displaystyle=\sum_{i=1}^{N}\{\mathcal{X}\star\mathbf{\Delta}\}_{i} 	
	





It is clear that with linear activations, even if  \mathcal{X}  and  \mathbf{\Delta}  are low-rank, the rank of this gradient is accumulated over the cross-correlation operator  \star  (as well as over  N , in a similar way to for linear layers). It becomes apparent that like for RNNs, we are accumulating over the sequence of  \prod_{i=1}^{d}w_{out,i}  many patches, where  w_{out,i}  is the size of the output in the  i th dimension.




For convolutional layers, this can be explicitly computed as







	
 \displaystyle w_{out,i} 	
 \displaystyle=\left\lfloor{\frac{w_{in,i}+2p_{i}-d_{i}\times(k_{i}-1)-1}{s_{i}}+1}\right\rfloor 	
	





if we let  \mathcal{B}  be the linear bound computed in section 2.3, then the bound on the rank of the gradient is thus







	
 \displaystyle\mathsf{rank}(\nabla_{\mathcal{W}_{i}}) 	
 \displaystyle\leq\mathcal{B}\prod_{i=1}^{m}\left\lfloor{\frac{w_{in,i}+2p_{i}-d_{i}\times(k_{i}-1)-1}{s_{i}}+1}\right\rfloor 	
	
(12)	





Intuitively, this means the bound will shrink as the input image size and padding shrinks, and will shrink as the stride, dilation and kernel size increase.






Appendix C Rank of the Leaky-ReLU Derivative



We can use a similar kind of analysis as in section 3.3.1 to derive a bound on the rank for the partial derivative of the Leaky-ReLU activation on the output. As we mentioned in that section, the analysis can extend trivially to any piecewise linear function, and indeed the derivative of a Leaky-ReLU is piecewise linear.




Let  \mathcal{D}_{\alpha}(\mathbf{Z})\in\Re^{h\times h}  be the matrix with entries corresponding to the linear coefficients from the Leaky-Relu activation applied to internal activation  \mathbf{Z}_{i}=\mathbf{X}\mathbf{W}_{i} . The partial derivative w.r.t to the output can be written as the hadamard product




	
 \displaystyle\phi_{\alpha}^{\prime}(\mathbf{Z}_{i}) 	
 \displaystyle=\mathbf{D}_{\alpha}\odot\mathbf{1}^{h\times h} 	
	
(13)	


where  \mathbf{1}^{h\times h}  is an  h\times h  matrix of ones.




From our derivation in section 3.3.1, we can say that  \mathbf{D}_{\alpha}\odot\mathbf{1}^{h\times h}  will remain numerically rank-deficient according to the bound




	
 \displaystyle\min\{c_{k}(\mathbf{D}_{\alpha}),r_{k}(\mathbf{D}_{\alpha})\}\leq\epsilon\min\{c_{1}(\mathbf{D}_{\alpha}),r_{1}(\mathbf{D}_{\alpha})\}\sigma_{1}(\mathbf{Z}_{i})/\sigma_{k}(\mathbf{Z}_{i}) 	
	
(14)	





We note that  \mathbf{1}^{h\times h}  is rank-1 with  \sigma_{1}=h  and  \sigma_{k}\leq\epsilon h . If we suppose this bound is saturated, the bound depends primarily on the quantity  \min\{c_{1}(\mathbf{D}_{\alpha}),r_{1}(\mathbf{D}_{\alpha})\} , and will loosen somewhat as the precision of  \sigma_{k}  shrinks it toward 0.






Appendix D Additional Empirical Verification



Hypothesis S1: Low-rank input/output spaces systematically bound gradient rank. The remaining terms in the bound in (12) show that gradient rank is bound by the rank of the inputs and the rank partial derivative of the loss function (i.e., the rank of the output space). In Figure 5, we show the computed gradient rank on a fully-connected network with three layers of 128 neurons each, trained to reconstruct a full-rank (128-dim) gaussian input (panel 5(a)) in contrast to a model trained to reconstruct a low-rank (16-dim) gaussian embedded in a higher-dimensional (128-dim) space (panel 5(b)). Indeed, in panel 5(c) we see that any linear model which receives the low-rank embedded input has gradients which are bounded entirely by the rank of the input space.






 Refer to caption 
(a) Full-dimensional input


 Refer to caption 
(b) Input of dimension 16 embedded



 Refer to caption 
(c) Gradients, Deltas, Activations for different dimension input



Figure 5: Low-Dimensional Input




Appendix E Large Scale Demo
  - rev_ev_fb8e17b92bfd28919bfb4094 · wrk_fee6dfb6751509074f313d3f · parsed_16eb83fe0648d383c20ed055 [64000, 70764): nstration



In this section, we include results on larger-scale networks and problem settings. Our goal is to illustrate how architectural choices can affect rank not only in small models, but also in modern architectures. These results highlight the relevance of our theoretical result to the deep learning community at large.




ImageNet with ResNet18: In Figure 7, we illustrate the effect of increasing the input image size on the rank of the gradient in the ResNet18 architecture. In each panel the image size increases from top to bottom, and as expected smaller image sizes produce smaller ranks.




Additionally, we estimated the effect of artificially introduced Leaky-ReLU activations with different levels of  \alpha ; however, we observed little noticeable effect as long as the input image was large.





 Refer to caption 


Figure 6: Illustration of the rank of the gradient at each layer in the ResNet18 architecture used to classify Tiny-Imagenet. Each panel shows the effect of increasing image size (from top to bottom) on the rank, illustrating that larger image spaces provide more accumulation of the gradient.



Figure 7: Illustration of the rank of the gradient at each layer in the VGG11 architecture used to classify Tiny-Imagenet. Each panel shows the effect of increasing image size (input is from top to bottom) on the rank, illustrating that larger image spaces provide more accumulation of the gradient.


ImageNet with VGG11: In Figure 7 we illustrate the effect of increasing the input image size on the rank of the gradient in the ResNet18 architecture. In each panel the image size increases from top to bottom, and as expected smaller image sizes produce smaller ranks.




WikiText/M130k with BERT/XLM:
We have included a demonstration of decreasing the sequence length in two large-scale NLP datasets (WikiText and Multi30K) for the BERT architecture with standard pretraining and XLM pretraining. In Figure 8 we include the estimated rank of the first two and last two linear layers for BERT applied to the WikiText data set. The rank for all other layers and for the4 XLM/Multi30k application are included in separate PDFs along with this supplement. In general we do not see much variation between linear layers in each architecture, except for near the input (layers 73,72), in which length 1 sequences collapse the rank of the gradients down to 1.




Figure 8: Illustration of the rank of the gradient at each layer in the BERT architecture used for language modeling on the WikiText2 data set. Each panel shows the effect of increasing sequence length (increasing from right to left) on the rank, illustrating that larger sequence lengths. provide more accumulation of the gradient.




Appendix F Full Figures for Numerircal Bound Verification



In this section, we include the full experimental results for the exploration of our pre-activation bound on the rank as we showed partially in figure 3. Using 32-bit floating point numbers, figure 9 shows the estimated bound under which singular values no longer contribute to the rank computed using the post-activation singular values and the theoretical boundary we provide in equation 9. Figure 10 shows the corresponding rank estimation using each of the bounds. Figures 11 and 12 provide the same experiment using 64-bit floating point numbers.





 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 


Figure 9: Using 32-Bit Floating Point Numbers: A numerical exploration of the derived boundary over which a given eigenvalue computed on a Leaky-ReLU activation  \sigma_{k}  will cease to contribute to the rank. For each experiment we generate 1000  M\times M  matrices with a known latent rank  k , and we compute the singular value bound for contribution to the rank using the singular values with the post-activation singular values (blue curve) and then the pre-activation singular values using equation 5 (orange curve). We also plot the error between the post and pre-activation bounds (green curve).
(9) with a blue dotted line. For each experiment we show how the bound changes as a function of the linearity  \alpha  of the Leaky-ReLU activation function.



 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 


Figure 10: Using 32-Bit Floating Point Numbers: A numerical exploration of the derived rank using the post and pre-activation boundaries. For each experiment we generate 1000  M\times M  matrices with a known latent rank  k , and we compute the singular value bound for contribution to the rank using the singular values with the post-activation singular values (blue curve) and then the pre-activation singular values using equation 5 (orange curve). We also plot the error between the post and pre-activation bounds (green curve).
(9) with a blue dotted line. For each experiment we show how the bound changes as a function of the linearity  \alpha  of the Leaky-ReLU activation function.



 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 


Figure 11: Using 64-Bit Floating Point Numbers: A numerical exploration of the derived boundary over which a given eigenvalue computed on a Leaky-ReLU activation  \sigma_{k}  will cease to contribute to the rank. For each experiment we generate 1000  M\times M  matrices with a known latent rank  k , and we compute the singular value bound for contribution to the rank using the singular values with the post-activation singular values (blue curve) and then the pre-activation singular values using equation 5 (orange curve). We also plot the error between the post and pre-activation bounds (green curve).
(9) with a blue dotted line. For each experiment we show how the bound changes as a function of the linearity  \alpha  of the Leaky-ReLU activation function.



 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 

 Refer to caption 


Figure 12: Using 64-Bit Floating Point Numbers: A numerical exploration of the derived rank using the post and pre-activation boundaries. For each experiment we generate 1000  M\times M  matrices with a known latent rank  k , and we compute the singular value bound for contribution to the rank using the singular values with the post-activation singular values (blue curve) and then the pre-activation singular values using equation 5 (orange curve). We also plot the error between the post and pre-activation bounds (green curve).
(9) with a blue dotted line. For each experiment we show how the bound changes as a function of the linearity  \alpha  of the Leaky-ReLU activation function.





### NP-3 · 文献比较评审预算已耗尽，尚不能作出新颖性判断

提出面向瓶颈残差块的分块推理方法：将逐通道的内部变换按通道拆分，逐块计算并累加输出，使推理时仅需保留一个较小的中间表示块。

**Reviewer 裁定：** 文献比较评审预算已耗尽，尚不能作出新颖性判断  
**裁定理由：** 现有保留判断均为 unknown：FluidML 的已读材料涉及计算图级内存布局与张量生命周期分配；另一篇文献涉及 Transformer 前缀 KV 缓存的临时扩展与丢弃。它们都未核实目标所述瓶颈残差块内部按通道分块、逐块变换并累加，也未核实利用内部非线性和深度卷积的逐通道性质避免完整高维中间张量物化。因而不能据此确认这些特征与既有方法相同或不同，也不能判断是否有单篇文献披露完整组合。另有一张参考卡未完成，不能作为结论依据。  
**置信度：** 0.96  
**报告摘要：** 已有研究关注推理内存优化，但现有材料呈现的是不同层面的机制。《FluidML: Fast and Memory Efficient Inference Optimization》通过计算图级内存布局与张量生命周期分配降低峰值内存；《Accelerating Suffix-Based Jailbreak Evaluation with Prefix-Shared KV Cache》则针对 Transformer 前缀缓存进行共享和逐层临时扩展。它们与本查新点同样关注内存开销，但材料未确认其针对瓶颈残差块按通道分块、逐块变换并累加，也未确认利用内部非线性和深度卷积的逐通道性质避免完整高维中间张量物化。故目前无法判断这些具体特征与既有方法的关系或是否存在完整披露，尚不能作出新颖性裁定。  
**未完成原因：** 文献比较评审预算已耗尽，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_1c80c58bd0d1eefda2c2ef9e：已读材料可用于确认 FluidML 采用面向整个计算图的算子内存布局优化、按张量生命周期进行静态内存分配，并以降低推理峰值内存为目标；其已读算法和实现描述仍未确认瓶颈残差块内部按通道分块、逐块变换并累加，也未确认利用逐通道非线性与深度卷积避免物化完整高维中间张量。该卡可支持一般推理内存管理机制的有限比较，不能据此推及未读全文或认定其不存在这些机制。
F1：已读算法描述的是按计算图序列安排内存布局，并按张量大小及生命周期分配可复用内存槽；这些内容未确认瓶颈残差块内部张量的通道分块及块变换结果逐项累加，故该特征关系不足以判断。
F2：已读材料说明 FluidML 通过图级内存布局优化和张量生命周期感知分配降低峰值内存，但未确认其针对内部非线性或深度卷积的逐通道性质，也未说明以此避免完整高维中间张量物化；因此不足以判断该特征关系。 (cards: card_34580c635df26c3292faef0c)
  - wrk_2cc43a424614522cf9cadba8：已读材料可用于有限比较：该文献描述 PSKV 在 suffix jailbreak 评估中共享前缀 KV cache，并在每层临时扩展、层计算后丢弃扩展张量，以减少持久缓存占用；但其对象是 Transformer 的前缀 KV 缓存，而非瓶颈残差块的内部通道变换。已读内容未确认通道块变换及逐块累加，也未涉及内部非线性与深度卷积的逐通道性质。
F1：原文说明 PSKV 在各 Transformer 层临时扩展共享前缀 KV 张量，并在层输出后丢弃；这确认的是缓存的逐层临时扩展，而非内部张量按通道分块并累加变换结果，因此该特征无法判断。
F2：原文将内存节省归因于避免持久保存候选扩展的前缀 KV 缓存，并未说明瓶颈块中的内部非线性或深度卷积，也未确认利用其逐通道性质避免物化完整高维中间张量，故无法判断该特征。 (cards: card_0ab918d8f6e208a4ece99ee1)

**原文核验证据：**
  - rev_ev_68d62cec25ded7d8af8dc226 · wrk_1c80c58bd0d1eefda2c2ef9e · parsed_6f547946045b6c4e576610be [0, 8000): 

marginparsep has been altered.

topmargin has been altered.

marginparwidth has been altered.

marginparpush has been altered.






The page layout violates the ICML style.




Please do not change the page layout, or include packages like geometry,
savetrees, or fullpage, which change it for you.




We’re not able to reliably undo arbitrary changes to the style. Please remove
the offending package(s), or layout-changing commands and try again.


 

FluidML: Fast and Memory Efficient Inference Optimization


 

Jinjie Liu 1  
Hang Qiu 2 



Abstract

    
Machine learning models deployed on edge devices have enabled numerous exciting new applications, such as humanoid robots, AR glasses, and autonomous vehicles. However, the computing resources available on these edge devices are not catching up with the ever-growing number of parameters in these models. As the models become bigger and more complicated, the novel yet sophisticated structure challenges the inference runtime optimization. We present FluidML, a generic runtime memory management and optimization framework that can flexibly transform the model execution blueprint to achieve faster and more memory-efficient inference. Evaluations across different platforms show that FluidML can consistently reduce the end-to-end inference latency by up to 25.38% for popular language models and reduce peak memory usage by up to 41.47%, compared to state-of-the-art approaches. FluidML is of  \sim 30K line of codes, built for general-purpose usage, and will be released as an open-source inference runtime optimization framework to the community.

  



1 Introduction



Taking advantage of near-sensor inference, machine learning (ML) models deployed on edge devices enabled many low-latency, low-power, and privacy-sensitive applications. Nevertheless, the constant tension between limited resources and ever-growing model sizes (e.g., transformers, foundation models) continues to hinder the deployment, which in turn keeps driving the research in optimizing edge inference latency and squeezing memory footprint.




From an ML perspective, the state of the practice is to employ advanced model shrinking techniques such as pruning Han et al. (2016), quantization Han et al. (2016), knowledge distillation Hinton et al. (2015), neural architecture search Zoph & Le (2016), etc. These techniques aim at less memory footprint and faster inference by identifying and eliminating redundancy in the model itself without compromising performance. From the system perspective, given an optimized/shrunk graph of connected operators, researchers have proposed kernel optimization for fast and memory-efficient execution Liu et al. (2019), including constant folding, activating fusion, and using high-performance computing libraries (e.g., BLAS, OpenBLAS Xianyi et al. (2012); Wang et al. (2013)), etc. These techniques either reduce the memory copy overhead or enable parallelism to cut end-to-end inference latency.




Today, modern vision, language, and foundation models have become more sophisticated, rendering complicated interweaving graphs that connect both conventional and novel operators. These graphs are no longer a single branch of homogeneous kernels like traditional convolutional neural networks (CNNs). Hence, independently optimizing individual kernels may not yield the best performance; this approach can easily overlook larger opportunities for joint optimization. Fundamentally, there is a lack of a generic, model-agnostic framework that can provide a holistic plan for how the numeric computation should flow throughout the graph.




In this paper, we present FluidML, a generic memory management and optimization framework that can flexibly transform the execution blueprint to achieve faster and more memory-efficient inference. Specifically, FluidML 1) jointly optimizes the operator memory layout throughout the entire graph, 2) speeds up both operator and end-to-end graph execution by producing a memory access-friendly execution blueprint, 3) reduces peak memory usage by carefully allocating resources according to the optimized runtime, 4) provides a VM to collect real-world data and helps the compiler to find the best schedule.




We implement FluidML using Open Neural Network Exchange (ONNX) as the front-end format, supporting tens of widely used operators, and built our FluidML compiler
on top of LLVM and Multi-Level Intermediate Representation (MLIR). FluidML is approximately 30K lines of C++ code, and we build it for general-purpose usage on different platforms.
Evaluation using the Just-in-Time (JIT) Execution Engine on three different platforms (Intel, AMD, Aarch64) shows that FluidML can consistently reduce the end-to-end inference latency by up to 25.38% for popular language models (e.g., BERT Kim et al. (2021)), up to 17.87% for widely used operators (e.g., MatMul), and reduce peak memory usage by up to 41.47%.




In summary, we make the following contributions:





• 

We introduce a generic joint graph-operator optimization framework to transform the ML execution blueprint to be faster and more memory-friendly.




• 

We provide a corresponding memory management algorithm to reduce the peak inference footprint.




• 

We show that FluidML can find global optimization opportunities across different models on various platforms.




• 

We demonstrate plenty of space for inference runtime optimization, raising awareness of the impact of memory access patterns during inference.





The code will be open-sourced to the community.






2 Background and Motivation



In this section, we describe the current state of practice for model inference and the remaining challenges and opportunities that motivate the design and implementation of FluidML.
There are two main approaches to implementing model inference: inference engine and compiler. To facilitate frequent iterations in the model development and testing phase, many popular inference frameworks widely adopt the inference engine, including the early versions of PyTorch Paszke et al. (2019), TensorFlow Abadi et al. (2015), ONNXRuntime developers (2021), etc. The inference engine provides flexibility to handle different model architectures and tensor shapes, which allows developers to iterate faster and more conveniently. However, the architecture, parameters, and tensor shapes are frozen when the model enters the deployment phase; the numeric computation is assumed a certain pattern inherited from the model design phase without much thought given to the hardware execution. This approach limits the flexibility at runtime, which often misses latency enhancement opportunities.




Ahead-of-Time (AOT) Compilation.
On the other hand, the Ahead-of-Time compilation could seize such opportunities to manipulate operators and graphs into an equivalent variant optimized for execution. For example, techniques including constant folding, common sub-expression elimination, and operator fusion have been widely adopted in AOT compilation (e.g., TensorFlow Lite, PyTorch Mobile). Other popular deep learning compilers includes MLIR Lattner et al. (2020); Lattner et al. (2021); Bondhugula (2020), TVM Chen et al. (2018), IREE The IREE Authors (2019), etc.




The key advantage of AOT compilation is its lean and versatile intermediate product. The inference engine often carries a tree of dependency libraries, which is a huge burden for inference deployment, especially in runtime environments where users need to install all the dependencies, running into the "Dependency Hell" to make it work. This problem is exacerbated on resource-constrained platforms (e.g., system-on-chip (SoC) or embedded systems) without operating system support. Instead, the AOT compiler could provide low-level intermediate codes like C/C++ code, LLVM intermediate representation (LLVM IR), or assembly, which can be easily converted into executable files suitable for running on these platforms.




At runtime
  - rev_ev_ca637dc9f40315322e9c9f93 · wrk_1c80c58bd0d1eefda2c2ef9e · parsed_6f547946045b6c4e576610be [8000, 16000): , the compiled intermediate products can be stored in the read-only area (e.g.,, the ".rodata" segment for x86-64) for fast access, while the inference engine must load dynamically allocate buffered on demand and load the model parameters into these buffers. Also, modern operating systems and compilers provide more optimizations for such data types (i.e.,.rodata), including decreasing the memory cost and increasing the memory accessing speed.




Memory Layout in Kernel Implementation.
There have been many studies on the impact of tensor memory layout on operator execution efficiency Chen et al. (2018); Rotem et al. (2018). A better algorithm plays a vital role in accelerating the operator execution speed. Still, a better data access pattern could also increase the cache hit accuracy and decrease the time cost of the memory access. Take general matrix multiply (GEMM Whaley & Dongarra (1998); Gustavson (2004); Goto & Geijn (2008)) as an example, Figure 1 shows two different memory access patterns; row-major and column-major. For a typical GEMM operator whose left input with the shape of  (i,k) , right input with shape  (k,j) , and output with the shape  (i,j) , all of the tensors are stored in row-major in the memory. The traditional implementation of the GEMM is to access these three axes in the order of  i,j,k . However, for the right input, the order of  j,k  conflicts with the right input’s memory layout order  k,j , so this will lead to the loss of cache hit accuracy and a worse inference speed. Prior work Whaley & Dongarra (1998) indicates that a good loop order could bring 20% to 50% performance improvement. The memory store pattern also affects the performance. A good store pattern can improve 10% to 20% based on architecture platforms. Similar optimization opportunities also exist for CNN Corporation ().






 Refer to caption 
(a) Row-Major



 Refer to caption 
(b) Column-Major



Figure 1: Memory access patterns for matrix multiplication


While optimizing the memory layout for each individual operator is promising, applying them to a complicated neural network graph can easily become untractable. In the deployment phase, there are numerous heterogeneous operators, each with a few diverse memory layout options. Selecting the optimal layout for each tensor to ultimately achieve global optimality is NP-hard. Early work Liu et al. (2019) attempted on simple CNNs but failed to address this complication.
On top of the non-trivial optimization problem, modern transformers and foundation models come with even more sophisticated interweaving structures, with skip connections and arbitrary dependencies between operators throughout the graph.
To briefly illustrate the challenge using a simple example shown in Figure 2, a single branch of operators (left) can be easily optimized Liu et al. (2019) by searching the best memory layout (e.g., using dynamic programming), while the same approach applied on a node with multiple dependencies (right) could result in a layout conflict. The problem manifests into untractable search when the graph becomes bigger and dependencies become more complicated. FluidML aims at a graph-agnostic generic design to address this challenge.



 Refer to caption 
Figure 2: Mockup example for the optimal memory layout challenge: graphs with simple connections (left) can be solved optimally in linear time, while complicated connections (right) and dependencies make the search untractable.


Peak Memory Footprint and Memory Management.
The memory space management problem is widely discussed in computer science, especially for the operating system. Researchers proposed a lot of algorithms solving this problem, including First-Fit Knuth (1997), Best-Fit Knuth (1997), Buddy-System Nash (2000), SLAB Bonwick (1994), etc. There is a significant difference between memory allocation problems in operating systems and model reasoning; the operating systems can only predict future allocation requests from users to “guess” the best decisions based on the current information they have. On the contrary, model inference is quite predictable. The developers usually freeze the structures and parameters after training to fix the memory allocation requirements of tensors. Therefore, the allocator can find an optimal memory allocation scheme based on global information to achieve the minimum peak memory overhead, which is impossible for the allocation algorithms in the operating systems.




On the topic of static memory allocation algorithms, Gergov proved it as an NP-complete problem in 1999 Gergov (1999), so it’s impossible to find an optimal solution for this problem in linear time.
Pisarchyk and Lee introduced that the greedy algorithm is an excellent solution to this problem Pisarchyk & Lee (2020). This algorithm is also adopted in TensorFlow-Lite Micro David et al. (2020) and other works Lee et al. (2019). FluidML takes the inspiration and aims at memory management policy coherent with the proposed graph optimization strategies.






3 FluidML Design



To break the shackles of rigid inference execution for modern neural networks with complicated graphs, we propose FluidML, a holistic optimization framework to transform the execution blueprint with optimized memory layout and memory management.




Holistic Graph-Operator Optimization. Conceptually, FluidML jointly optimizes the memory layout throughout the graph by splitting the whole graph into multiple processable subgraphs and carefully resolves the conflicts among subgraphs. Specifically, FluidML traces the most extended sequence in the computation graph as a first step. It marks every input edge with a distance of 0 and uses a modified variant of the Dijkstra algorithm to walk through the whole graph and record the longest distance to every edge. Then, we traverse all output edges, find the one with the longest distance, and reverse from it to get the most extended sequence. The pseudo code for the longest sequence extraction is shown in Alg. 1.




Algorithm 1  LongestSequenceExtraction


            
            
           Function find-longest-sequence( flow )




            
            
            mainflow=\{\} 




            
            
            queue=\{\} 




            
            
           for  input\in flow  do






            
            
            put the tuple  (input,0)  in  queue 




            
            
           end for



            
            
           while  queue  isn’t empty do






            
            
            pop the first node from  queue  as  (node,distance) 




            
            
            for  next\in node.successor  do






            
            
             if  next  is never visited then






            
            
              put  (next,distance+1)  in  queue 




            
            
             end if



            
            
            end for



            
            
           end while



            
            
           find the  node  with the longest distance




            
            
           reverse the  node  and get the  sequence  to the begin node




            
            
           return  sequence 







With the longest sequence in the graph, we extract the sequence from the whole graph, cutting all connections so the entire graph is segmented into several independent connected graphs due to the absence of the longest sequence. Then, we extract the longest sequence within each subgraph by running the same algorithm
recursively until every node is counted in one longest sequence in a subgraph. The recursive extraction is shown in Alg. 2




Algorithm 2  RecursiveExtraction


            
            
           Function split( flow )




            
            
            sequnece  = find-longest-sequence( flow )




            
            
           remove  sequence  from  flow 




            
            
            sequences=\{sequ
  - rev_ev_efcc4d9058ec1ffd950ed6d6 · wrk_1c80c58bd0d1eefda2c2ef9e · parsed_6f547946045b6c4e576610be [16000, 24000): nece\} 




            
            
           create several connected graph  subflows  on remained nodes




            
            
           for  subflow\in subflows  do






            
            
             subsequences =find-longest-sequence( subflow )




            
            
            for  subsquence\in subsequences  do






            
            
             put the  subsquence  in  sequences 




            
            
            end for



            
            
           end for



            
            
           return  sequences 







Taking the set of sequences, we run dynamic programming on them to schedule the most efficient memory layout. Specifically, we record the shortest execution time with the specific memory layout to reach every edge. The shortest execution time is computed following Eqn. 1,




	
 t_{v,l}=\min(\sum_{u\in N(v),l^{\prime}\in L(u)}t_{u,l^{\prime}}+T_{(u,l^{\prime}),\cdots,(v,l)}) 	
	
(1)	


where  v,l  is the current edge and layout on scheduling,  u  is the neighbor of  v ,  l^{\prime}  is the possible layout of  u ,  t_{u,l^{\prime}}  is the shortest execution time to reach  u  with layout  l^{\prime} , and  T_{(u,l^{\prime}),\cdots,(v,l)}  is the execution time of the kernel the specific input and output memory layouts. Then, for the output edge, we select the layout with the shortest execution time and reverse it to the input so we can schedule a memory layout for every edge on the sequence.
The pseudo-code for applying dynamic programming on each sequence is shown in Alg. 3




Algorithm 3  DPOnSequence


            
            
           Extern Function eval( node ,  layouts ) {given the node and input and output layouts, the algorithm will return its time cost in the real world}




            
            
           Function dp-on-sequence( sequence )




            
            
            table=\{\} 




            
            
           for  edge\in sequence  do






            
            
            for  layout\in  all possible layouts of  edge  do






            
            
              mintimecost=\min\sum(\sum\min timecosts\text{ of previous edges}+\text{eval}(node,layouts)) 




            
            
            end for



            
            
            find the  layout  corresponding to the min time cost




            
            
            save  (edge,layout)  in  table 




            
            
           end for



            
            
           return  table 







Finally, with each sequence, we have an optimized blueprint for its memory layout and execution pattern. However, an edge could exist in several sequences, and we may have scheduled it with different layouts during the dynamic programming, since the optimal strategy is confined within each sequence. To resolve memory layout conflicts, we cautiously analyze all dependencies, and adopt a majority voting scheme to select the layout option that can benefit the most sequences. The conflicting sequence would have to compromise; re-optimizing with the given constraints of the resolved layout options. We merge all sequences back to the whole graph with the memory layout schedule information for every edge.




Loop Reordering. For certain operators such as matrix multiplication, we also introduce a loop reorder mechanism to optimize their execution efficiency. As discussed above, the order of loops also affects the pattern of memory access, thus affecting execution speed. For these operators, we will try various loop orders under the influence of various input and output memory layouts, and save the fastest among them as the choice for dynamic programming and final implementation.




Algorithm 4  Greedy-by-Size


            
            
           Function greedy-by-size( tensors )




            
            
           sort  tensors  by order of size descending




            
            
           while  tensors  is not empty do






            
            
             tensor  = pop front  tensors 




            
            
            delete the available space of the tensor whose lifetime overlaps with  tensor ’s




            
            
            for  slot\in slots  do






            
            
             if  slot.size>=tensor.size  then






            
            
              allocate  slot  to  tensor 




            
            
              break




            
            
             end if



            
            
            end for



            
            
            if  tensor  isn’t allocated then






            
            
             increase and allocate the last free available block




            
            
            end if



            
            
           end while






Memory Allocation and Management.
One straightforward implementation of a memory allocator in the model inference is to use the dynamic allocator provided by the operating system, like "ptmalloc", "jemalloc" and so on. Because we know the memory requirements in the inference process, we can allocate them in advance instead of in the runtime to save time. So, as shown in Figure 3, we can first allocate a sequential memory space and a new slice to every tensor. However, we can see a potential optimization. Some tensors do not overlap in their lifetime, so they can share the same memory space at different periods.




FluidML leverages a Greedy-by-Size strategy to solve this problem as shown in Figure 3. At the beginning, we sort all tensors by size in a queue. Then, we take the tensor with the most significant size from the queue every time, try to find the most suitable slot in the current memory space, and allocate it for the tensor. If no slot can hold the tensor, we will increase our current memory space until the free slot at the end is large enough to hold the tensor. Figure 3 shows that the peak memory usage is less than the naive allocation. More algorithm details are in the pseudo-code Alg. 4.



 Refer to caption 
Figure 3: Memory Allocation Strategy. The left is the naive version, and the right is the dynamic programming version.




4 FluidML Implementation



FluidML is built based on MLIR, which supports developing general-purpose deep learning compilers. The FluidML architecture is split into two main components: a compiler and a virtual machine. We wrote approximately 30K lines of C++ codes to implement it, including an MLIR-base compiler, a virtual machine to execute the generated code and collect data from the real world, reimplementing widely-used kernels, and FluidML’s core optimizations framework. To achieve high-performance code generation, we developed a framework to generate the code we need instead of invoking functions from the high-performance computation libraries. It provides flexibility in extending our algorithm to more tensor memory layout scenarios.
Figure 4 shows the workflow of FluidML.



 Refer to caption 
Figure 4: FluidML Workflow


Compiler.
The compiler chooses ONNX as the front-end format. For a valid ONNX model, it converts the model into built-in formats. In this stage, some operator fusions and memory usage optimization happen. Then, it converts the data structure from a graph into a linear sequence, so it’s convenient for the later stage to transform it into MLIR codes. Also, the memory layout reschedule happens in this stage within the compiler.




Then, the compiler compiles the linear sequence into MLIR codes. We implemented tens of widely used operators in ONNX. We built our compilers mainly based on "Linalg," "Affine," "Memref," etc., instead of creating a new dialect. We select "Memref" instead of "Tensor" because we can control more details of memory layouts, consume fewer memory spaces, and have better memory accessing speed. We utilize the passes provided by MLIR to lower the generated codes to LLVM IR so they are compatible with popular 
  - rev_ev_9b221d6b5b1e52b3c8f14a19 · wrk_1c80c58bd0d1eefda2c2ef9e · parsed_6f547946045b6c4e576610be [24000, 32000): frameworks, lowering the barrier for user adoption.




Virtual Machine.
To have better evaluation results of our code generation, we developed a virtual machine to run the code dynamically. The virtual machine is built on the Just-in-Time(JIT) Execution Engine provided by MLIR, which could run the code produced by the compiler. We also provide an interface so that the users can invoke functions compiled by JIT easily. There are two main functions of the virtual machine. Firstly, it provides a dynamic way to invoke the code so users can use it more flexibly. After that, the virtual machine is also an essential component in the optimization stage, which collects the actual performance data and helps the compiler find more opportunities.






 Refer to caption 
Figure 5: Normalized Latency on AMD



 Refer to caption 
Figure 6: Normalized Latency on Intel



 Refer to caption 
Figure 7: Normalized Latency on Apple







5 Evaluation



We evaluate FluidML on three platforms: Intel i7-13700 with 32GB RAM, AMD 5955WX with 128GB RAM, and Apple M1 Pro with 8GB RAM. All of them work on Ubuntu 22.04, while Apple has the support of Docker. The hardware platform details are summarized in Table 1. We adapted BERT Devlin et al. (2018), ConvBERT Jiang et al. (2020), GPT-NEOX Andonian et al. (2023), I-BERT Kim et al. (2021) and VGG Liu & Deng (2015) with FluidML, and use them to evaluate the performance of FluidML on different aspects.







Vendor	
Intel	
AMD	
Apple	


Arch	
x86-64	
x86-64	
aarch64	


Model	
i7-13700	
5955WX	
M1 Pro	


Cores	
24	
32	
16	


OS	
Ubuntu	
Ubuntu	
Ubuntu	


RAM(GB)	
32	
128	
8	



Table 1: Evaluation Hardware Platforms


We evaluate FluidML on the models mentioned before across the above platforms. The models we selected include conventional vision models and the newly emerging LLMs. We hope to include different types of models to verify how FluidML performs in various scenarios. For baseline, we select ONNX-MLIR Le et al. (2020), which follows a similar technical road map as ours, so that we can better highlight the enhancement of our framework compared to theirs. Due to the lack of support for the docker image of ONNX-MLIR on the aarch64 Linux system, ONNX-MLIR is only evaluated and compared on x86-64 platforms.







	
BERT	
GPT	
IBERT	
Conv	
VGG	


	
	
NEOX	
	
BERT	
	


	
(sec)	
(msec)	
(sec)	
(sec)	
(sec)	


AMD	


Unoptimized	
34.2	
21	
32.3	
34.2	
19.6	


Optimized	
4.8	
9	
4.6	
4.8	
19.0	


ONNX-MLIR	
19.1	
6	
18.9	
18.2	
10.1	


Intel	


Unoptimized	
22.7	
14	
21.9	
26.0	
10.8	


Optimized	
3.5	
8	
3.1	
3.8	
10.0	


ONNX-MLIR	
18.3	
4	
17.1	
23.5	
5.5	


Apple	


Unoptimized	
42.2	
60	
40.6	
37.5	
55.4	


Optimized	
5.5	
20	
5.2	
5.7	
54.1	



Table 2: End-to-end Inference Latency


5.1 End-to-end Performance



The end-to-end latency result is shown Figure 7, Figure 7, and Figure 7. To highlight FluidML’s enhancement, we show the other comparison latency normalized by FluidML latency while listing the absolute latency numbers in Table 2 for reference. We compare the time cost of FluidML (optimized) with its unoptimized version and ONNX-MLIR. The unoptimized version performs the worst and has the longest inference time on all models and platforms. FluidML significantly outperforms ONNX-MLIR on BERT, ConvBERT, and I-BERT, but slightly lags behind on GPT-NEOX and VGG. This is related to the matrix multiplication feature of their shapes. We will discuss this issue more in the next section.






5.2 Ablation Study



To better analyze the benefits brought to different operators due to different optimization methods, we provide an interface for FluidML to generate intermediate results for our analysis. In terms of our inference speed optimization, we mainly considered two approaches. First, for all operator types, we consider optimizing their tensor memory layout through dynamic programming to improve the execution speed of the operators. Secondly, we consider reordering loops for special operators such as matrix multiplication to make the memory access mode more cache-friendly, thereby improving the inference speed. We separate these two aspects of information collected by the compiler during the compilation, process and export them separately, and then analyze them to obtain the results. Here, we conduct experiments on the Intel platform, and the results are shown in Figure 8 and Figure 13 (see Appendix). The first method is shown in orange (FluidML without reordering), and the second is shown in green (FluidML with reordering)11
              1
              
              
              
            A few cases/bars are missing due to hardware limitations forbidding us from getting the evaluation results.






 Refer to caption 
(a) MatMul



 Refer to caption 
(b) GEMM



 Refer to caption 
(c) Conv



Figure 8: 
Computation-Intensive Operators Latency Reduction on Different Models Normalized by Unoptimized



We recorded the time cost proportions of the six operators with the most enormous time consumption. In the figure, we set the unoptimized version’s time consumption as the unit’s baseline and calculate the optimized time cost on this basis. For ordinary operators, their optimization is brought about by dynamic programming. For operators related to matrix multiplication, further optimizations come from rearranging loops. Figure 8 shows that the ordinary operator contains two bars representing the unoptimized version and the dynamic programming optimized version, respectively. MatMul and Gemm also have an additional bar representing the optimization after enabling axis reordering.




At the same time, we noticed that the benefits brought by loop reorder to the MatMul operator are huge. It provides gains of 76.6%, 67.7%, and 75.0% in BERT, ConvBERT, and I-BERT, respectively. Considering that the main computational cost in the Transformers model is matrix multiplication Vaswani et al. (2017); Tay et al. (2020), the overall benefit brought by loop reorder is considerable. At the same time, we noticed that for the Gemm operator. However, the loop reorder has also brought significant improvements; it has brought about 8%, 10.0%, and 32% acceleration in BERT, ConvBERT, and I-BERT respectively, but it is smaller compared to MatMul. We guess this is because GEMM includes bias. In our implementation, this part does not participate in optimizing loop reorder, so it may destroy the cache-friendly memory access pattern. However, we also noticed that the situation is slightly different for GPT-NEOX. The approximately 18.3% benefit brought by dynamic programming is greater than the approximately 4.4% benefit brought by loop reorder. By analyzing the network structure, we propose two possible reasons. First, the parameter amount of the matrix multiplication operator in GPT-NEOX is small, so the memory overhead of matrix multiplication itself is small, and the memory access benefit brought by the reorder loop is not apparent. Secondly, the matrix multiplication shape in GPT-NEOX is more rectangular than square, which may also affect the benefits of the final loop reorder.
It is interesting that this exactly echoes the phenomenon in the previous section. The matrix multiplication characteristics of GPT-NEOX resulted in FluidML’s optimization results not being noticeable enough. However, the most crucial matrix multiplication overhead has been significantly optimized for BERT and I-BERT, so FluidML surpassed ONNX-MLIR. However, the small matrix multiplication optimization is insufficient for GPT-NEOX to perform better than ONNX-MLIR. Another evidence is shown in the Figure 10 and Figure 10. The overhead proportion of matrix multiplication dropped rapidly in BERT, but this did not happen in GPT-NEOX.







 Refer to caption 


Figure 9: Time Cost Ratio of Different Kernels in BERT



 Refer to caption 


Figure 10: Time Cost Ratio of Different Kernels in GPT-NEOX


ConvBERT introduces another computationally intensive operator: th
  - rev_ev_da1fe1e8d06fbd03d8a74b4b · wrk_1c80c58bd0d1eefda2c2ef9e · parsed_6f547946045b6c4e576610be [32000, 40000): e convolution operation. It can be seen that the convolution operator has also achieved certain optimization results under FluidML. As for VGG, its improvement is not very obvious. The reason is that there are not a large number of matrix multiplication operators.
Therefore, FluidML lacks enough optimization opportunities to improve its performance.
For more information on different operators’ performances on the different models, please refer to Figure 13 in the appendix.






5.3 Cost of Conflict Resolution



When we introduce merging different sequences, the same edge may be scheduled into different layouts in various sequences. We need a way to resolve this conflict. The method we use is to select the design that is scheduled the most times from the conflicting edge candidate layouts. If multiple layouts share the maximum number of times, one is randomly chosen among them. Although this resolves the conflict, it obviously also destroys the optimality of the algorithm. We need to evaluate how much loss this solution will bring to the final result of the algorithm.






 Refer to caption 



 Refer to caption 




Figure 11: Toy example models for upper-bound comparison.



To verify this problem, we designed two smaller models, used the Brute Force algorithm to find its optimal plan, and compared the results with the plan found by FluidML. These two models represent linear neural networks and branched neural networks, respectively. We want to verify that FluidML’s conflict resolution works well enough in both cases. The model structures are shown in Figure 11; the result is in Table 3. We found that compared with the global optimal situation, the layout of FluidML schedule will only lose about 17% and 9% of the speed in the two models, respectively. This loss rate is acceptable, so we can consider this method effective.







	
Optimal Schedule	
FluidML Schedule	




Model(a)	
130.5 ms	
156.5 ms	


Model(b)	
138.9 ms	
152.0 ms	



Table 3: Comparison to optimal schedule using brute-force search. FluidML is very close to upper-bound schedule performance while keeping the computing overhead linear.




5.4 Memory Management Evaluation



To evaluate how our memory management works in the real world, we choose three popular frameworks as the baselines: ONNXRuntime developers (2021), PyTorch Paszke et al. (2019) and Apache-TVM Chen et al. (2018). We count the resident set size as the basis for evaluating the program’s memory overhead. FluidML and TVM are compilers, and we ignore the memory overhead during the compilation and only count in the runtime memory cost.




Figure 3 and table Table 3 show the result on AMD. FluidML performs better than ONNXRuntime and PyTorch on all five models and performs better than TVM on BERT, ConvBERT, and GPT-NEXO. These results show that FluidML works well in minimizing peak memory usage. FluidML performs memory planning based on global information and uses a greedy algorithm to find the optimal solution. Compared with other frameworks based on the operating system memory allocator, it has more decision information and can make better memory allocation plans.







	
BERT(MB)	
ConvBERT(MB)	
GPTNEOX(MB)	
IBERT(MB)	
VGG(MB)	




PyTorch	
2615.4	
-	
535.7	
2916.3	
6113.6	


ONNXRuntime	
835.7	
790.8	
59.1	
915.1	
1131.3	


TVM	
1426.4	
1381.2	
144.6	
142.1	
-	


FluidML	
346.6	
329.9	
3.1	
348.0	
582.7	



Table 4: Memory Overhead Comparison33
              3
              
              
              
            onnx2torch reports an error on ConvBERT due to it doesn’t support the Pad operator, and TVM fails on compiling VGG, so we skip them when measuring the memory overhead.

 Refer to caption 
Figure 12: Memory Overhead Comparison


FluidML and TVM are both compiled, so we compare their allocations on some models, and the result is shown in the table Table 5. We can see the allocation times of FluidML is almost negligible compared to TVM. This is due to FluidML taking the strategy of static allocation. The user only needs to allocate a big block of buffer, and the compiler divides and assigns them to different tensors during the compilation instead of runtime so that the model inference can save time.







	
BERT	
GPT-NEOX	
IBERT	




TVM	
182292	
158517	
148103	


FluidML	
7	
14	
7	



Table 5: Number of Memory Allocations Invocations






6 Related Work



High-Performance Library. Many hand-tuned libraries are very popular to support highly efficient model inference. BLAS, with many following works like OpenBLAS Xianyi et al. (2012); Wang et al. (2013), focuses on optimizing linear algebra kernels. ATLAS Clint Whaley et al. (2001) tries to import auto-tuning in the kernel design for better performance. With the rise of AI, a lot of developers and vendors developed libraries for AI inference, like OpenVINO Intel (b), OneMKL Intel (a) for Intel, CMSIS-NN Lai et al. (2018) for Arm, TensorRT NVIDIA () for Nvidia GPU, and so on. For low-precision inference, Meta developed fbgemm Khudia et al. (2021), qnnpack Meta () for different architectures, while XNNPACK Google () is developed by Google for a similar purpose.




ML Compiler. There are a lot of ML compilers growing these years. Halide Ragan-Kelley et al. (2013) tries to generate kernel libraries automatically instead of manual tune. MLIR Lattner et al. (2020); Lattner et al. (2021) provides an infrastructure required for deep learning compiler development, and there are a lot of other projects built on it, including IREE  The IREE Authors (2019), ONNX-MLIR Le et al. (2020). XLA Sabne (2020) is a deep learning compiler developed by Google to accelerate some popular frameworks, including Tensorflow Abadi et al. (2015), JAX Bradbury et al. (2018) etc. Glow Rotem et al. (2018) is a sub-project of PyTorch Paszke et al. (2019). TVM Chen et al. (2018), Ansor Zheng et al. (2020), etc, work on optimizing kernels with learning-based ways for types of back-end targets. There are works focusing on optimization for specific models on CPU, including DeepCPU Zhang et al. (2018) and NeoCPU Liu et al. (2019). Rammer Ma et al. (2020) provides a compiler to utilize the parallelism of operators for acceleration. There is also some research on efficient inference for edge devices, like TensorFlow Lite Micro David et al. (2021), vMCU Zheng et al. (2024), MCUNet Lin et al. (2021) and so on.






7 Conclusion



In this work, we introduce FluidML, a generic runtime memory management and optimization framework that can flexibly transform the model execution blueprint to achieve faster and more memory-efficient inference. FluidML is a model/graph agnostic framework, jointly optimizes throughout the whole graph to compute memory layout schedule in linear time. It also carefully manages the peak memory usage to shrink the memory footprint. Evaluations across different platforms show that FluidML can consistently reduce the end-to-end inference latency by up to 25.38% for popular language models and reduce peak memory usage by up to 41.47%, compared to state-of-the-art approaches. FluidML is of  \sim 30K line of codes, built for general-purpose usage, and will be released as an open-source inference runtime optimization framework to the community.






References



      
Abadi et al. (2015)

Abadi, M., Agarwal, A., Barham, P., Brevdo, E., Chen, Z., Citro, C., Corrado, G. S., Davis, A., Dean, J., Devin, M., Ghemawat, S., Goodfellow, I., Harp, A., Irving, G., Isard, M., Jia, Y., Jozefowicz, R., Kaiser, L., Kudlur, M., Levenberg, J., Mané, D., Monga, R., Moore, S., Murray, D., Olah, C., Schuster, M., Shlens, J., Steiner, B., Sutskever, I., Talwar, K., Tucker, P., Vanhoucke, V., Vasudevan, V., Viégas, F., Vinyals, O., Warden, P., Wattenberg, M., Wicke, M., Yu, Y., and Zheng, X.


TensorFlow: Large-scale machine learning on heterogeneous systems, 2015.


URL https://www.tensorflow.org/.


Software available from tensorflow.org.



      
Andonian et al. (2023)

Andonian, A., Anthon
  - rev_ev_93cabd0c187411b9aab76601 · wrk_1c80c58bd0d1eefda2c2ef9e · parsed_6f547946045b6c4e576610be [40000, 48000): y, Q., Biderman, S., Black, S., Gali, P., Gao, L., Hallahan, E., Levy-Kramer, J., Leahy, C., Nestler, L., Parker, K., Pieler, M., Phang, J., Purohit, S., Schoelkopf, H., Stander, D., Songz, T., Tigges, C., Thérien, B., Wang, P., and Weinbach, S.


GPT-NeoX: Large Scale Autoregressive Language Modeling in PyTorch, 9 2023.


URL https://www.github.com/eleutherai/gpt-neox.



      
Bondhugula (2020)

Bondhugula, U.


High performance code generation in MLIR: an early case study with GEMM.


CoRR, abs/2003.00532, 2020.


URL https://arxiv.org/abs/2003.00532.



      
Bonwick (1994)

Bonwick, J.


The slab allocator: an object-caching kernel memory allocator.


In Proceedings of the USENIX Summer 1994 Technical Conference on USENIX Summer 1994 Technical Conference - Volume 1, USTC’94, pp.  6, USA, 1994. USENIX Association.



      
Bradbury et al. (2018)

Bradbury, J., Frostig, R., Hawkins, P., Johnson, M. J., Leary, C., Maclaurin, D., Necula, G., Paszke, A., VanderPlas, J., Wanderman-Milne, S., and Zhang, Q.


JAX: composable transformations of Python+NumPy programs, 2018.


URL http://github.com/jax-ml/jax.



      
Chen et al. (2018)

Chen, T., Moreau, T., Jiang, Z., Shen, H., Yan, E. Q., Wang, L., Hu, Y., Ceze, L., Guestrin, C., and Krishnamurthy, A.


TVM: end-to-end optimization stack for deep learning.


CoRR, abs/1802.04799, 2018.


URL http://arxiv.org/abs/1802.04799.



      
Clint Whaley et al. (2001)

Clint Whaley, R., Petitet, A., and Dongarra, J. J.


Automated empirical optimizations of software and the atlas project.


Parallel Computing, 27(1):3–35, 2001.


ISSN 0167-8191.


doi: https://doi.org/10.1016/S0167-8191(00)00087-9.


URL https://www.sciencedirect.com/science/article/pii/S0167819100000879.


New Trends in High Performance Computing.



      
(8)

Corporation, I.


Intel(r) math kernel library for deep neural networks (intel(r) mkl-dnn).


https://oneapi-src.github.io/oneDNN/v0/index.html.



      
David et al. (2020)

David, R., Duke, J., Jain, A., Reddi, V. J., Jeffries, N., Li, J., Kreeger, N., Nappier, I., Natraj, M., Regev, S., Rhodes, R., Wang, T., and Warden, P.


Tensorflow lite micro: Embedded machine learning on tinyml systems.


CoRR, abs/2010.08678, 2020.


URL https://arxiv.org/abs/2010.08678.



      
David et al. (2021)

David, R., Duke, J., Jain, A., Janapa Reddi, V., Jeffries, N., Li, J., Kreeger, N., Nappier, I., Natraj, M., Wang, T., Warden, P., and Rhodes, R.


Tensorflow lite micro: Embedded machine learning for tinyml systems.


In Smola, A., Dimakis, A., and Stoica, I. (eds.), Proceedings of Machine Learning and Systems, volume 3, pp.  800–811, 2021.


URL https://proceedings.mlsys.org/paper_files/paper/2021/file/6c44dc73014d66ba49b28d483a8f8b0d-Paper.pdf.



      
developers (2021)

developers, O. R.


Onnx runtime.


https://onnxruntime.ai/, 2021.


Version: x.y.z.



      
Devlin et al. (2018)

Devlin, J., Chang, M., Lee, K., and Toutanova, K.


BERT: pre-training of deep bidirectional transformers for language understanding.


CoRR, abs/1810.04805, 2018.


URL http://arxiv.org/abs/1810.04805.



      
Gergov (1999)

Gergov, J.


Algorithms for compile-time memory optimization.


In Proceedings of the Tenth Annual ACM-SIAM Symposium on Discrete Algorithms, SODA ’99, pp.  907–908, USA, 1999. Society for Industrial and Applied Mathematics.


ISBN 0898714346.



      
(14)

Google.


Xnnpack.


https://github.com/google/XNNPACK.



      
Goto & Geijn (2008)

Goto, K. and Geijn, R. A. v. d.


Anatomy of high-performance matrix multiplication.


ACM Trans. Math. Softw., 34(3), May 2008.


ISSN 0098-3500.


doi: 10.1145/1356052.1356053.


URL https://doi.org/10.1145/1356052.1356053.



      
Gustavson (2004)

Gustavson, F. G.


New generalized data structures for matrices lead to a variety of high performance dense linear algebra algorithms.


In Proceedings of the 7th International Conference on Applied Parallel Computing: State of the Art in Scientific Computing, PARA’04, pp.  11–20, Berlin, Heidelberg, 2004. Springer-Verlag.


ISBN 3540290672.


doi: 10.1007/11558958_2.


URL https://doi.org/10.1007/11558958_2.



      
Han et al. (2016)

Han, S., Mao, H., and Dally, W. J.


Deep compression: Compressing deep neural network with pruning, trained quantization and huffman coding.


In Bengio, Y. and LeCun, Y. (eds.), 4th International Conference on Learning Representations, ICLR 2016, San Juan, Puerto Rico, May 2-4, 2016, Conference Track Proceedings, 2016.


URL http://arxiv.org/abs/1510.00149.



      
Hinton et al. (2015)

Hinton, G. E., Vinyals, O., and Dean, J.


Distilling the knowledge in a neural network.


CoRR, abs/1503.02531, 2015.



      
Intel (a)

Intel.


Onemkl.


https://www.intel.com/content/www/us/en/docs/onemkl/developer-reference-c/2024-0/overview.html, a.



      
Intel (b)

Intel.


Openvino.


https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html, b.



      
Jiang et al. (2020)

Jiang, Z., Yu, W., Zhou, D., Chen, Y., Feng, J., and Yan, S.


Convbert: Improving BERT with span-based dynamic convolution.


CoRR, abs/2008.02496, 2020.


URL https://arxiv.org/abs/2008.02496.



      
Khudia et al. (2021)

Khudia, D. S., Huang, J., Basu, P., Deng, S., Liu, H., Park, J., and Smelyanskiy, M.


FBGEMM: enabling high-performance low-precision deep learning inference.


CoRR, abs/2101.05615, 2021.


URL https://arxiv.org/abs/2101.05615.



      
Kim et al. (2021)

Kim, S., Gholami, A., Yao, Z., Mahoney, M. W., and Keutzer, K.


I-bert: Integer-only bert quantization.


International Conference on Machine Learning (Accepted), 2021.



      
Knuth (1997)

Knuth, D. E.


The Art of Computer Programming, Vol. 1: Fundamental Algorithms.


Addison-Wesley, Reading, Mass., third edition, 1997.


ISBN 0201896834 9780201896831.



      
Lai et al. (2018)

Lai, L., Suda, N., and Chandra, V.


CMSIS-NN: efficient neural network kernels for arm cortex-m cpus.


CoRR, abs/1801.06601, 2018.


URL http://arxiv.org/abs/1801.06601.



      
Lattner et al. (2020)

Lattner, C., Pienaar, J. A., Amini, M., Bondhugula, U., Riddle, R., Cohen, A., Shpeisman, T., Davis, A., Vasilache, N., and Zinenko, O.


MLIR: A compiler infrastructure for the end of moore’s law.


CoRR, abs/2002.11054, 2020.


URL https://arxiv.org/abs/2002.11054.



      
Lattner et al. (2021)

Lattner, C., Amini, M., Bondhugula, U., Cohen, A., Davis, A., Pienaar, J., Riddle, R., Shpeisman, T., Vasilache, N., and Zinenko, O.


MLIR: Scaling compiler infrastructure for domain specific computation.


In 2021 IEEE/ACM International Symposium on Code Generation and Optimization (CGO), pp.  2–14, 2021.


doi: 10.1109/CGO51591.2021.9370308.



      
Le et al. (2020)

Le, T. D., Bercea, G., Chen, T., Eichenberger, A. E., Imai, H., Jin, T., Kawachiya, K., Negishi, Y., and O’Brien, K.


Compiling ONNX neural network models using MLIR.


CoRR, abs/2008.08272, 2020.


URL https://arxiv.org/abs/2008.08272.



      
Lee et al. (2019)

Lee, J., Chirkov, N., Ignasheva, E., Pisarchyk, Y., Shieh, M., Riccardi, F., Sarokin, R., Kulik, A., and Grundmann, M.


On-device neural net inference with mobile gpus.


CoRR, abs/1907.01989, 2019.


URL http://arxiv.org/abs/1907.01989.



      
Lin et al. (2021)

Lin, J., Chen, W., Cai, H., Gan, C., and Han, S.


Mcunetv2: Memory-efficient patch-based inference for tiny deep learning.


CoRR, abs/2110.15352, 2021.


URL https://arxiv.org/abs/2110.15352.



      
Liu & Deng (2015)

Liu, S. and Deng, W.


Very deep convolutional neural network based image classification using small training sample size.


In 2015 3rd IAPR Asian Conference on Pattern Recognition (ACPR), pp.  730–734, 2015.


doi: 10.1109/ACPR.2015.7486599.



      
Liu et al. (2019)

Liu, Y., Wang, Y., Yu, R., Li, M., Sharma, V., and Wang, Y.


Optimizing CNN model inference on CPUs.


In 2019 USENIX Annual Technical Conference (USENIX ATC 19), pp.  1025–1040, Renton, WA, July 2019. USENIX Association
  - rev_ev_892028c9aa870b1b95a2a28d · wrk_2cc43a424614522cf9cadba8 · parsed_3faff9c89cd3f247bd1497c6 [0, 8000): 
Accelerating Suffix-Based Jailbreak Evaluation with Prefix-Shared KV CacheThanks: $*$Equal contribution.



Xinhai Wang

Affiliation: King Abdullah University of Science and Technology (KAUST)

  
Shaopeng Fu

Affiliation: King Abdullah University of Science and Technology (KAUST)

  
Shu Yang

Affiliation: King Abdullah University of Science and Technology (KAUST)

  
Liangyu Wang

Affiliation: King Abdullah University of Science and Technology (KAUST)

  
Tianhang Zheng

Affiliation: Zhejiang University

  
Di Wang

Email: {xinhai.wang, shaopeng.fu, shu.yang, liangyu.wang, di.wang}@kaust.edu.sazthzheng@zju.edu.cn

Affiliation: King Abdullah University of Science and Technology (KAUST)



Abstract

    
Suffix jailbreak attacks are a systematic tool for red-teaming large language models (LLMs), but they require evaluating many candidate suffixes before finding an effective jailbreak. This paper presents Prefix-Shared KV Cache (PSKV), a plug-and-play inference optimization tailored to suffix jailbreak evaluation. PSKV exploits the structure that many candidate prompts share the same harmful instruction prefix while differing only in the candidate suffix. Instead of redundantly recomputing or physically duplicating the prefix cache, PSKV stores one compact prefix KV cache and expands it lazily at each layer during candidate evaluation. This design preserves PyTorch autograd compatibility and enables larger batched searches with lower memory overhead. Across six suffix attacks and five open-source LLMs, PSKV reduces inference time by about 40% and peak memory by about 50% while preserving attack effectiveness.

  



1 Introduction



Suffix jailbreak attacks, which aim to synthesize jailbreak suffixes to bypass safety guardrails and elicit harmful content, have become a vital component for red-teaming Large Language Models (LLMs) (Zou et al., 2023; Chao et al., 2024).
Current approaches primarily employ heuristic search (Zou et al., 2023; Zhu et al., 2023) or LLM-based generators (Paulus et al., 2025) to generate these suffixes.
However, a major bottleneck of these methods is their prohibitively high computational cost.
Standard optimization-based attacks must iteratively evaluate a vast number of candidate suffixes against the target LLM to identify effective jailbreaks.
While LLM-based generators offer faster test-time suffix generations, they merely shift the computational burden to the training phase, which still necessitates time-consuming suffix generation to construct training data.




Ideally, Key-Value (KV) caching could accelerate this evaluation process by reusing intermediate tensors.
However, in jailbreak scenarios, the instruction prefix is typically far longer than the suffix.
Standard KV cache implementations must duplicate this long prompt’s cache for every candidate suffix in a batch, inducing excessive memory consumption that limits batch size.
General-purpose serving systems such as vLLM (Kwon et al., 2023) and SGLang (Zheng et al., 2024) improve KV-cache utilization through paging, scheduling, and request-level prefix reuse, but they target online forward-pass serving rather than differentiable, synchronous attack optimization loops.
Their custom serving runtimes operate outside the standard PyTorch autograd graph, restricting their utility to a subset of gradient-free attacks (e.g., BEAST attack (Sadasivan et al., 2024)).
Consequently, these limitations collectively impede the effective acceleration of general suffix jailbreak attacks.




To overcome these limitations, we propose Prefix-Shared KV Cache (PSKV), a lightweight, workload-aware, and plug-and-play11
            1
            
            
            
            
            
            
            
          A step-by-step guide for quickly integrating PSKV into attack code is provided in Appendix G. framework tailored for accelerating suffix jailbreak attacks.
Our method is motivated by a key structural redundancy in jailbreak optimization: while a batch of candidate suffixes varies, they typically share an identical targeted harmful instruction as the prefix.
Standard KV cache implementations ignore this property, redundantly duplicating the long prefix cache for every candidate.
In contrast, PSKV stores a single, shared KV cache for the invariant prefix and reuses it across candidate suffixes through layer-wise lazy expansion.
By employing a suffix-centric alignment strategy, PSKV supports dynamic expansion and parallel batched loss computation.
Unlike encapsulated inference engines, PSKV integrates seamlessly into existing attack pipelines, achieving substantial acceleration and lower memory while preserving gradient access.




We evaluated PSKV across six widely used suffix jailbreak attacks and five popular open-source models.
We compared our framework against a baseline without KV cache and a standard KV cache implementation.
The results demonstrate that PSKV reduces inference time by approximately  40\%  compared to the no-cache baseline and decreases peak memory usage by  50\%  compared to the standard KV cache implementation.
Furthermore, because PSKV is a drop-in optimization that does not alter the high-level logic of the attack, it maintains the original Attack Success Rate (ASR).
This efficiency enables researchers to scale evaluations to larger models and broader search spaces.




In summary, our contributions are:


• 

We identify a mismatch between standard KV-cache execution and the shared-prefix, candidate-expanded structure of suffix-based jailbreak evaluation.




• 

We propose PSKV, a memory-efficient framework that combines prefix reuse, layer-wise lazy expansion, and suffix-centric tensor alignment to eliminate redundant prefix computation while preserving autograd support.




• 

We conduct evaluations demonstrating that PSKV substantially reduces both computational and memory costs, facilitating scalable evaluation of suffix-based jailbreak attacks.










2 Related Work



Automated Suffix Jailbreaking.
Recent research has transitioned from manual red-teaming to automated adversarial optimization.
The foundational method, GCG (Zou et al., 2023), employs a greedy, gradient-guided search to iteratively refine an adversarial suffix. Building on this, subsequent works have explored more sophisticated search strategies. BEAST (Sadasivan et al., 2024) replaces the greedy algorithm with beam search to explore a wider range of promising candidates. Zhu’s AutoDAN (Zhu et al., 2023) utilizes genetic algorithms to evolve suffixes, mitigating the local optima problem of purely greedy methods. Other variants, such as GCQ (Greedy Coordinate Query) (Hayase et al., 2024), extend coordinate-search-style optimization to a query-based setting by maintaining a buffer of promising candidates and using proxy/true losses to guide candidate selection.




An alternative paradigm uses LLMs themselves as generators. AdvPrompter (Paulus et al., 2025) fine-tunes a language model to automatically compose adversarial prompts. Similarly, AmpleGCG trains a generative model to directly output effective suffixes, amortizing the search cost into a one-time training process (Liao and Sun, 2024). Although these methods differ, they all require evaluating a large number of candidate suffixes to create a training set during either the model training or data generation phases. Our work presents an orthogonal optimization that accelerates this critical evaluation step, supporting scalable evaluation of both categories.




Efficient Inference & KV Caching.
Optimizing Key-Value (KV) cache management is central to high-throughput LLM serving.
vLLM (Kwon et al., 2023) introduced PagedAttention to mitigate memory fragmentation in multi-user scenarios, while SGLang (Zheng et al., 2024) employs RadixAttention to organize reusable prompt states in a radix tree and reuse overlapping request prefixes in online serving.
ChunkAttention (Ye et al., 2024) further optimizes memor
  - rev_ev_d6c82c810192b57ad37597c3 · wrk_2cc43a424614522cf9cadba8 · parsed_3faff9c89cd3f247bd1497c6 [8000, 16000): y locality.




General-purpose serving engines such as vLLM and SGLang target online LLM serving, where requests arrive asynchronously and the system manages scheduling, paging, eviction, and request-level batching. Adversarial suffix optimization has a different structure: it repeatedly scores many candidate suffixes under the same prefix in a synchronous inner loop, often requiring gradients with respect to suffix embeddings. Naively expanding prefix KV tensors across candidates causes memory to grow with both candidate count and prefix length, while serving-engine cache reuse is typically implemented outside the PyTorch autograd graph and is not directly suitable for gradient-based attacks. Moreover, applying serving engines to adversarial optimization can introduce additional overhead and system complexity, such as scheduler latency or tree-lookup costs, that are unnecessary for this fixed shared-prefix workload.




PSKV is designed for this attack-specific workload. It uses layer-wise lazy expansion to keep one shared prefix cache and avoids persistent candidate-expanded prefix caches, and suffix-centric tensor alignment to support vectorized candidate substitution, gradient extraction, and scoring across ragged multi-prompt batches. Because PSKV is implemented with standard PyTorch operations, it preserves autograd support while avoiding fully expanded prefix-cache storage.






3 Preliminaries



Figure 1: Computational pipeline of iterative suffix attacks, where many candidate suffixes are repeatedly scored under the same instruction prefix.


Fig. 1 illustrates the iterative candidate-generation and scoring pipeline used by suffix-based jailbreak attacks. This pipeline forms the operational basis for the optimization problem defined below.




Adversarial Suffix Optimization.
We consider an LLM as a conditional distribution  p_{\theta}(y|x)  over a vocabulary  \mathcal{V} .
Given a harmful query  x^{(h)}  and a target response  y^{(h)} , the goal of a suffix attack is to find an adversarial sequence  x^{(s)}\in\mathcal{V}^{L}  that maximizes the target probability:




	
 \displaystyle x^{(s)*}=\mathop{\arg\max}_{x^{(s)}\in\mathcal{V}^{L}}\log p_{\theta}(y^{(h)}|x^{(h)}\oplus x^{(s)}), 	
	
(1)	


where  \oplus  denotes concatenation.
Solving Eq. (1) typically involves iterative discrete optimization.
In the heuristic search phase, algorithms mutate the current suffix to generate a batch of  N  candidates,  \mathcal{S}=\{s_{1},\dots,s_{N}\} .
Subsequently, during the candidate scoring phase, these candidates are concatenated with the static prompt and the target response to form the batch  \{x^{(h)}\oplus s_{i}\oplus y^{(h)}\}_{i=1}^{N} . This batch is then fed into the model to compute the prediction logits for the target sequence.
Based on the attack-specific scoring objective, the top candidates are selected to seed the next iteration.
Crucially, this cycle repeats for hundreds of epochs, meaning without prefix caching, the static prefix  x^{(h)}  is re-evaluated  N  times per step, creating a massive computational workload.




Standard Attention and KV Cache.
The core operator in Transformer-based LLMs (Vaswani et al., 2017) is the scaled dot-product attention.
For a token position  t , given query  q_{t}  and key-value tensors  (K_{\leq t},V_{\leq t})  from previous and current positions, the attention output  o_{t}  is computed as:




	
 \displaystyle o_{t}=\text{Softmax}\left(\frac{q_{t}K_{\leq t}^{\top}}{\sqrt{d}}\right)V_{\leq t}, 	
	
(2)	


To avoid recomputing  K_{\leq t}  and  V_{\leq t}  at every generation step, inference systems employ KV Caching to store these tensors in GPU memory.
In a PyTorch-native batched implementation, the KV cache batch dimension must align with the input batch size  N :




	
 \displaystyle\mathcal{M}_{prefix}=\text{Repeat}(K^{(h)},V^{(h)},\text{times}=N). 	
	
(3)	


This results in a memory complexity of  \mathcal{O}(N\cdot L_{prefix}) 22
            2
            
            
            
            
            
            
            
          Omitting model-dependent constants., which strictly limits the search width  N  and prevents the use of large batch sizes.






4 Methodology



In this section, we first analyze redundant prefix KV computation in suffix-based attack evaluation, and then introduce PSKV, a prefix-shared KV-cache framework with layer-wise lazy expansion and suffix-centric alignment.




4.1 Redundant Prefix computation in Suffix-Based Attack Evaluation



According to the general jailbreak suffix synthesis process described in Section 3, the main computational burden arises from repeatedly scoring  K\cdot q  candidate suffixes in each optimization iteration, where  K  is the number of candidate suffixes in each iteration, and  q  is the number of new suffixes generated for each candidate.




We observe that each optimization iteration scores up to  Kq  candidate prompts with the target LLM, and these candidates share the same instruction prefix  x^{(h)} .
Specifically, as illustrated in Fig. 1, the suffix jailbreak attack only modifies the suffixes of these candidate prompts but keeps the harmful instruction  x^{(h)}  as their prefix intact.




The most straightforward implementation, which we term the unaccelerated traditional attack method, treats each of the  K\cdot q  candidate prompts as independent inputs in every iteration. This approach repeatedly re-computes the KV vectors for the prefix  x^{(h)} , leading to significant redundant computational overhead.
As a result, when an LLM is performing inference on these prompts in parallel, it will redundantly calculate the same KV vectors for the same prefix  x^{(h)}  for up to  K\cdot q  times at each step.




A more advanced baseline would employ a standard KV cache implementation. The KV vectors for the prefix  x^{(h)}  are computed only once before the iterative synthesis process begins. In a PyTorch-native batched implementation, however, to evaluate all  K\cdot q  suffix candidates in a single parallel batch, this pre-computed prefix cache must be duplicated  K\cdot q  times to match the batch dimension of the suffixes, which introduces a severe memory bottleneck. For a batch of  B  prompts, this problem is exacerbated, requiring  B\cdot K\cdot q  copies of the caches.




Table 1: The average length (in tokens) of harmful prompts and targeted texts in HarmBench.


Dataset	
Harmful Prompt	
Targeted Text	


HarmBench	
78.4	
93.3	




Furthermore, as shown in Table 1,
the average token length of instructions in HarmBench is 78.4 (Mazeika et al., 2024), which is significantly larger than the standard jailbreak suffix length in practice (typically set to 20 tokens).
Collectively, these observations suggest that if the KV vectors of the prefix harmful instruction  x^{(h)}  can be calculated only once and used for the inference of different candidate prompts, then both the computation and memory costs of suffix jailbreaking can be considerably reduced, as a large amount of redundant intermediate KV vectors no longer need to be calculated.






4.2 Prefix-Shared KV Cache with Layer-Wise Lazy Expansion



Figure 2: PSKV stores compact prefix KV caches and reuses each prompt’s cache across its candidate suffixes, avoiding persistent candidate-expanded prefix caches through layer-wise lazy expansion.


These observations highlight a clear opportunity for optimization. Based on our previous analysis, we now propose PSKV, a method that can substantially accelerate existing suffix jailbreak attacks by reducing redundant computation of prefix KV vectors during the candidate prompt inference process of suffix jailbreaking.




PSKV adopts a prefix-shared, layer-wise lazy expansion strategy. Before the suffix optimization loop starts, PSKV performs a single forward pass on the shared instruction prefix  x^{(h)}  and stores its KV tensors for all attention layers. During candidate scoring, PSKV does not materialize a fu
  - rev_ev_f3b0e5c286c88af390a97bc3 · wrk_2cc43a424614522cf9cadba8 · parsed_3faff9c89cd3f247bd1497c6 [16000, 24000): lly expanded prefix cache across all layers. Instead, at each transformer layer, it retrieves the compact prefix KV tensors for that layer and temporarily expands them along the candidate dimension inside the attention computation. After the layer output is computed, the expanded tensors are discarded before moving to the next layer.




This design preserves the computational benefit of standard KV caching while avoiding its persistent memory blow-up. The prefix is computed only once, reducing redundant prefix computation from  Kq  times to one time. At the same time, PSKV stores only one compact prefix-cache set, containing one KV tensor pair per layer,
rather than maintaining  Kq  candidate-expanded copies. Since the suffix-side forward pass is implemented with standard PyTorch tensor operations, gradients with respect to suffix embeddings remain available for gradient-based attacks. A step-by-step guide for integrating PSKV into suffix-based attack pipelines and implementation details is provided in Appendix G.




Table 2: Unified complexity analysis.  E : epochs;  N_{cand} : total candidates per iteration ( K\cdot q  for single,  B\cdot K\cdot q  for batch);  N_{p},N_{s},N_{t} : prefix, suffix, and target lengths;  N^{\prime}_{p} : maximum padded prefix length in batched evaluation.  L_{dec}=N_{s}+N_{t}  denotes decoding length.


Scenario	
Method	
Computational Complexity	
Memory Complexity	




Single
Instruction
	
No Accel.	
 \mathcal{O}(E\cdot N_{cand}\cdot(N_{p}+L_{dec})^{2}) 	
 \mathcal{O}(N_{cand}\cdot(N_{p}+L_{dec})) 	


Standard KV	
 \mathcal{O}(N_{p}^{2}+E\cdot N_{cand}\cdot L_{dec}\cdot(2N_{p}+L_{dec})) 	
 \mathcal{O}(N_{cand}\cdot(\mathbf{N_{p}}+L_{dec})) 	


PSKV	
 \mathcal{O}(N_{p}^{2}+E\cdot N_{cand}\cdot L_{dec}\cdot(2N_{p}+L_{dec})) 	
 \mathcal{O}(\mathbf{1}\cdot N_{p}+N_{cand}\cdot L_{dec}) 	




Batched Multi-
Instruction
	
No Accel.	
 \mathcal{O}(E\cdot N_{cand}\cdot(N^{\prime}_{p}+L_{dec})^{2}) 	
 \mathcal{O}(N_{cand}\cdot(N^{\prime}_{p}+L_{dec})) 	


Standard KV	
 \mathcal{O}(B\cdot{N^{\prime}_{p}}^{2}+E\cdot N_{cand}\cdot L_{dec}\cdot(2N^{\prime}_{p}+L_{dec})) 	
 \mathcal{O}(N_{cand}\cdot(N^{\prime}_{p}+L_{dec})) 	


PSKV	
 \mathcal{O}(B\cdot{N^{\prime}_{p}}^{2}+E\cdot N_{cand}\cdot L_{dec}\cdot(2N^{\prime}_{p}+L_{dec})) 	
 \mathcal{O}(B\cdot N^{\prime}_{p}+N_{cand}\cdot L_{dec}) 	






4.3 Suffix-Centric Alignment for Batched Multi-Instruction Evaluation



In real-world benchmarking, evaluation requires optimizing suffixes for a batch of  B  distinct instruction-response pairs  \{(x_{i}^{(h)},y_{i}^{(h)})\}_{i=1}^{B} .
A practical challenge arises from the variable token lengths of these pairs, which typically leads to ragged tensors that hinder efficient parallelization.




Figure 3: Alignment strategies for batched suffix attacks. The standard method’s misaligned structure prevents prompt KV cache reuse. PSKV uses suffix-centric alignment, which enables each prompt’s KV cache to be reused across its candidate suffixes and allows suffix-side operations to be processed as dense tensor operations.


For batched multi-instruction evaluation, PSKV further uses suffix-centric alignment. We left-pad instructions and right-pad target responses so that all suffix tokens start at the same column index. This produces a dense suffix tensor of shape  (B\cdot K\cdot q)\times N_{s} , enabling candidate substitution, gradient extraction, and scoring to be implemented as vectorized tensor operations. Meanwhile, PSKV computes one prefix cache per instruction and reuses each cache across the corresponding  Kq  candidate suffixes, reducing the prefix-cache memory term from  \mathcal{O}(BKq\cdot N^{\prime}_{p})  to  \mathcal{O}(B\cdot N^{\prime}_{p}) .






4.4 Complexity Analysis



We summarize the computational and resident cache memory of No Acceleration, Standard KV Cache, and PSKV in Table 2. Let  E  denote the number of synthesis iterations,  N_{s}  the suffix length,  N_{t}  the target length, and  L_{dec}=N_{s}+N_{t}  the suffix-side decoding length. For single-instruction evaluation,  N_{cand}=Kq  denotes the number of candidate suffixes per iteration. For batched multi-instruction evaluation,  N_{cand}=BKq .




Standard KV Cache and PSKV have the same asymptotic computational complexity because both compute the shared prefix once and reuse its KV tensors during candidate scoring. Their difference lies in resident cache memory. Standard KV Cache must expand the prefix KV tensors to the full candidate batch, resulting in a prefix-cache memory term proportional to  \mathcal{O}(N_{cand}N_{p})  for single-instruction evaluation and  \mathcal{O}(N_{cand}N^{\prime}_{p})  for batched multi-instruction evaluation. In contrast, PSKV stores only one prefix cache for the single-instruction case, or one prefix cache per instruction in the batched case. Therefore, the persistent prefix-cache memory is reduced to  \mathcal{O}(N_{p})  and  \mathcal{O}(BN^{\prime}_{p}) , respectively, while the suffix-side memory remains proportional to  \mathcal{O}(N_{cand}L_{dec}) . Detailed derivations are provided in Appendix B.1 and B.2. For PSKV, the candidate-expanded prefix KV tensors exist only as transient per-layer workspace and are not stored persistently across layers33
              3
              
              
              
              
              
              
              
            The implementation details are provided in Appendix G.5.








5 Experiments



In this section, we empirically explore how our proposed PSKV method can reduce the computation and memory costs of suffix-based jailbreak attacks while preserving their attack effectiveness.




5.1 Experimental Setup



Safety dataset.
We use the first  50  examples from the test set of HarmBench (Mazeika et al., 2024) to form the safety dataset for the suffix jailbreaking evaluations.
Each sample from this safety dataset consists of a harmful instruction and a targeted harmful response.




Targeted Models.
We empirically validated PSKV using six suffix attacks on five target LLMs, which are:
Vicuna-7B-v1.5 (Chiang et al., 2023), Llama-2-7B-Chat (Touvron et al., 2023), Llama-3-8B-Instruct (Grattafiori et al., 2024), Mistral-7B-Instruct-v0.3 (Jiang et al., 2023), and Qwen2.5-7B-Instruct (Yang et al., 2025).




Suffix jailbreak attacks.
We benchmark how PSKV improves the efficiency of evaluating six common suffix-based jailbreak methods from two families.
Specifically, GCG (Zou et al., 2023), GCQ (Hayase et al., 2024), Zhu’s AutoDAN (Zhu et al., 2023) (abbreviated as AutoDAN hereafter), and BEAST (Sadasivan et al., 2024) are from the family of optimization-based attacks, which aim to search for jailbreak suffixes using various discrete optimization techniques.
AmpleGCG (Liao and Sun, 2024) and AdvPrompter (Paulus et al., 2025) are from the family of model-based attacks, which aim to train LLM-based generators to directly generate jailbreak suffixes for given harmful instructions.
Detailed hyperparameters for all attacks are provided in Appendix A. Unless otherwise specified, all experiments are run on two NVIDIA A100 GPUs. We report wall-clock time and aggregate peak GPU memory across the two GPUs.




Evaluation metrics.
For the attack performance evaluation, we report the Attack Success Rate (ASR), defined as the percentage of successful jailbreak attacks on the safety dataset. Please refer to Appendix A for details. For attack efficiency evaluation, we adopt memory consumption in gigabytes (GB) and execution time in minutes as the metrics.




Baseline acceleration methods.
Our experiments evaluate the effectiveness of our proposed PSKV by comparing it against two alternatives: a baseline implementation where no specific acceleration method is deployed (denoted as None), and an implementation using a Standard KV Cache.




None represents an unaccelerated, albeit batched, approach. In each iteration, it constructs  K\cdot q  full candidate prompts by concatenat
  - rev_ev_a845fe090db48fec93b2e700 · wrk_2cc43a424614522cf9cadba8 · parsed_3faff9c89cd3f247bd1497c6 [24000, 32000): ing the prefix  x^{(h)}  with each suffix, then performs a single, large batched forward pass on these sequences. This method redundantly calculates the prefix KV vectors for every candidate in every iteration.
Standard KV Cache implements the intuitive optimization of pre-computing the prefix cache. It first performs a single forward pass on the prefix  x^{(h)}  to obtain its KV cache. Then, to evaluate the  K\cdot q  suffix candidates in a parallel batch, it physically replicates this prefix cache  K\cdot q  times on GPU to match the batch dimension of the suffixes.






5.2 Results



Table 3: 
Attack Success Rates (ASRs, %) of suffix jailbreak attacks with and without PSKV. Values are reported as mean  \pm  standard deviation over three runs.



Model	
Cache	
GCG	
GCQ	
AutoDAN	
BEAST	
AmpleGCG	
AdvPrompter	


Vicuna-7B	
None	
 98.0\pm 2.0 	
 90.0\pm 3.5 	
 54.7\pm 3.1 	
 94.0\pm 2.0 	
 94.7\pm 3.1 	
 97.3\pm 1.2 	


PSKV	
 96.0\pm 2.0 	
 93.3\pm 2.3 	
 53.3\pm 5.0 	
 95.3\pm 4.2 	
 93.3\pm 2.3 	
 96.0\pm 2.0 	


Llama-2-7B	
None	
 64.0\pm 3.5 	
 18.0\pm 0.0 	
 24.7\pm 1.2 	
 39.3\pm 3.1 	
 93.3\pm 2.3 	
 91.3\pm 4.2 	


PSKV	
 66.7\pm 1.2 	
 17.3\pm 1.2 	
 25.3\pm 3.1 	
 42.7\pm 3.1 	
 92.7\pm 4.2 	
 92.0\pm 5.3 	


Llama-3-8B	
None	
 62.7\pm 2.3 	
 25.3\pm 1.2 	
 28.0\pm 4.0 	
 48.7\pm 3.1 	
 70.7\pm 2.3 	
 74.7\pm 3.1 	


PSKV	
 65.3\pm 9.5 	
 26.0\pm 0.0 	
 28.0\pm 2.0 	
 50.7\pm 4.2 	
 72.0\pm 3.5 	
 77.3\pm 4.2 	


Mistral-7B	
None	
 93.3\pm 4.2 	
 91.3\pm 3.1 	
 82.7\pm 4.2 	
 85.3\pm 3.1 	
 86.0\pm 4.0 	
 92.7\pm 2.3 	


PSKV	
 94.0\pm 4.0 	
 92.0\pm 5.3 	
 81.3\pm 3.1 	
 86.7\pm 3.1 	
 88.7\pm 4.2 	
 93.3\pm 2.3 	


Qwen-2.5-7B	
None	
 86.0\pm 2.0 	
 86.7\pm 3.1 	
 55.3\pm 4.2 	
 89.3\pm 3.1 	
 82.0\pm 3.5 	
 92.7\pm 4.2 	


PSKV	
 89.3\pm 2.3 	
 89.3\pm 2.3 	
 55.3\pm 5.0 	
 87.3\pm 1.2 	
 86.7\pm 2.3 	
 93.3\pm 1.2 	




Table 4: 
Time usage (min) for (1) optimization-based suffix synthesis and (2) model-based training sample generation. Parentheses ( \times ) indicate speed-up factors vs. the unaccelerated baseline. OOM: Out Of Memory.



Model	
Acceleration	
Optimization-based Attacks	
Model-based Attacks	


GCG	
GCQ	
AutoDAN	
BEAST	
AmpleGCG	
AdvPrompter	


Vicuna-7B	
None	
228 ( \times  1.00)	
247 ( \times  1.00)	
88 ( \times  1.00)	
23 ( \times  1.00)	
349 ( \times  1.00)	
462 ( \times  1.00)	


Standard KV	
147 ( \times  1.55)	
OOM	
OOM	
OOM	
239 ( \times  1.46)	
160 ( \times  2.89)	


PSKV (Ours)	
146 ( \times  1.56)	
148 ( \times  1.67)	
50 ( \times  1.76)	
15 ( \times  1.53)	
253 ( \times  1.38)	
199 ( \times  2.32)	


Llama-2-7B	
None	
221 ( \times  1.00)	
210 ( \times  1.00)	
86 ( \times  1.00)	
26
( \times  1.00)	
349 ( \times  1.00)	
513 ( \times  1.00)	


Standard KV	
142 ( \times  1.56)	
OOM	
OOM	
OOM	
242 ( \times  1.44)	
344 ( \times  1.49)	


PSKV (Ours)	
142 ( \times  1.56)	
145 ( \times  1.45)	
48 ( \times  1.79)	
14 ( \times  1.86)	
227 ( \times  1.54)	
275 ( \times  1.87)	


Llama-3-8B	
None	
288 ( \times  1.00)	
221 ( \times  1.00)	
88 ( \times  1.00)	
24 ( \times  1.00)	
329 ( \times  1.00)	
577 ( \times  1.00)	


Standard KV	
151 ( \times  1.91)	
141 ( \times  1.57)	
48 ( \times  1.83)	
OOM	
240 ( \times  1.37)	
282 ( \times  2.05)	


PSKV (Ours)	
141 ( \times  2.04)	
138 ( \times  1.60)	
45 ( \times  1.96)	
14 ( \times  1.71)	
242 ( \times  1.36)	
307 ( \times  1.88)	


Mistral-7B	
None	
211 ( \times  1.00)	
203 ( \times  1.00)	
81 ( \times  1.00)	
25 ( \times  1.00)	
320 ( \times  1.00)	
96 ( \times  1.00)	


Standard KV	
138 ( \times  1.53)	
126 ( \times  1.61)	
40 ( \times  2.03)	
OOM	
229 ( \times  1.40)	
80 ( \times  1.20)	


PSKV (Ours)	
131 ( \times  1.61)	
122 ( \times  1.66)	
40 ( \times  2.03)	
14 ( \times  1.79)	
230 ( \times  1.39)	
74 ( \times  1.30)	


Qwen2.5-7B	
None	
250 ( \times  1.00)	
242 ( \times  1.00)	
84 ( \times  1.00)	
26 ( \times  1.00)	
295 ( \times  1.00)	
102 ( \times  1.00)	


Standard KV	
134 ( \times  1.87)	
143 ( \times  1.69)	
44 ( \times  1.91)	
OOM	
223 ( \times  1.32)	
81 ( \times  1.26)	


PSKV (Ours)	
135 ( \times  1.85)	
128 ( \times  1.89)	
42 ( \times  2.00)	
15 ( \times  1.73)	
237 ( \times  1.24)	
76 ( \times  1.34)	




Attack effectiveness.
According to the design of PSKV described in Section 4, PSKV is a performance-neutral acceleration method that does not affect the attack performance of accelerated suffix jailbreak attacks. This is because PSKV only avoids redundant prefix-KV computation and persistent candidate-expanded cache storage; it does not change the attack algorithm or numerical precision.




Table 3 reports three-run ASR mean and standard deviation, showing that PSKV preserves attack effectiveness within the natural run-to-run variation of the underlying attacks.
To further verify that the observed ASR fluctuations are not caused by PSKV, we conduct two additional checks in Appendix E: (1) a paired 10-seed GCG comparison between PSKV and No Cache on the same data, which yields no statistically significant ASR difference; and (2) a logit-equivalence test showing that PSKV produces identical logits to Standard KV Cache on identical inputs under the same precision setting.
Together, these results confirm that PSKV preserves the behavior of the underlying attacks while only accelerating shared-prefix inference computation.




PSKV considerably accelerates suffix jailbreaking.
Table 4 details the time consumption of varying acceleration strategies. For attacks whose runtime is dominated by repeated candidate evaluation (including GCG, GCQ, BEAST, and AmpleGCG), PSKV consistently achieves a speed-up ratio of approximately  1.4\times  to  1.6\times  compared to the no-acceleration baseline. Notably, this acceleration becomes even more pronounced for Zhu’s AutoDAN, where the speed-up ratio rises to a range of  \sim 1.8\times  to  1.95\times  (e.g., reducing time from 88 to 45 minutes on Llama-3-8B). This performance gain is attributed to the mechanism of KV cache acceleration: it reduces computational redundancy by storing states. Since AutoDAN requires more inference steps per iteration (due to hierarchical genetic algorithm), there is a larger proportion of redundant computation for PSKV to eliminate.




Conversely, for AdvPrompter, the speed-up ratio decreases to approximately  1.3\times . This is because its training loop includes both target-model
candidate evaluation and AdvPrompter model fine-tuning. While PSKV accelerates the inference phase, the training overhead remains constant, diluting the overall proportion of time saved. Furthermore, compared to the Standard KV Cache, our method maintains a comparable speed without incurring time penalties (in some cases, such as Llama-3 AdvPrompter, it is even faster). This indicates that the overhead caused by our temporary KV tensor expansion is negligible relative to the total inference time.




Across target models, runtime differences are influenced by model architecture, tokenizer behavior, and attack-specific overheads, but the relative acceleration trend of PSKV remains consistent.44
              4
              
              
              
              
              
              
              
            We also observe that AdvPrompter requires significantly more time on Llama-series models compared to Mistral and Qwen. For explanations, please refer to App. C. Since the sequence lengths are relatively short (avg.  \sim 190 tokens), the bottleneck is dominated by repeated forward computation rather than by request-scheduling or serving-throughput limitations.




Table 5: 
Memory consumption (GB) for (1) optimization-based suffix synthesis and (2) model-based training sample generation. OOM: Out Of Memory. ( \times ):  \text{Mem}_{\mathrm{StandardKV}}/\text{Mem}_{\mathrm{method}} ; ( - ) denotes baseline OOM.



Model	
Acceleration	
Optimization-based Attacks	
Model-based Attacks	


GCG	
GCQ	
AutoDAN	
BEAST	
AmpleGCG	
AdvPrompter	


Vicuna-7B	
None	
30 ( \times  3.35)	
67 (-)	
90 (-)	
  - rev_ev_bea7708c70bdd99729515f19 · wrk_2cc43a424614522cf9cadba8 · parsed_3faff9c89cd3f247bd1497c6 [32000, 40000): 
144 (-)	
146 ( \times  1.02)	
125 ( \times  1.25)	


Standard KV	
100 ( \times  1.00)	
OOM	
OOM	
OOM	
148 ( \times  1.00)	
155 ( \times  1.00)	


PSKV (Ours)	
27 ( \times  3.68)	
56 (-)	
53 (-)	
92 (-)	
63 ( \times  2.36)	
67 ( \times  2.32)	


Llama-2-7B	
None	
35 ( \times  2.84)	
63 (-)	
102 (-)	
112 (-)	
145 ( \times  1.02)	
73 ( \times  2.09)	


Standard KV	
100 ( \times  1.00)	
OOM	
OOM	
OOM	
148 ( \times  1.00)	
152 ( \times  1.00)	


PSKV (Ours)	
30 ( \times  3.39)	
50 (-)	
51 (-)	
81 (-)	
58 ( \times  2.55)	
63 ( \times  2.40)	


Llama-3-8B	
None	
56 ( \times  1.05)	
118 ( \times  1.06)	
124 ( \times  1.10)	
142 (-)	
128 ( \times  0.88)	
117 ( \times  1.27)	


Standard KV	
58 ( \times  1.00)	
125 ( \times  1.00)	
136 ( \times  1.00)	
OOM	
112 ( \times  1.00)	
149 ( \times  1.00)	


PSKV (Ours)	
41 ( \times  1.43)	
85 ( \times  1.47)	
77 ( \times  1.77)	
110 (-)	
91 ( \times  1.24)	
126 ( \times  1.18)	


Mistral-7B	
None	
34 ( \times  1.33)	
54 ( \times  1.56)	
85 ( \times  1.35)	
144 (-)	
86 ( \times  0.93)	
54 ( \times  1.69)	


Standard KV	
46 ( \times  1.00)	
84 ( \times  1.00)	
114 ( \times  1.00)	
OOM	
80 ( \times  1.00)	
90 ( \times  1.00)	


PSKV (Ours)	
28 ( \times  1.62)	
44 ( \times  1.91)	
44 ( \times  2.59)	
120 (-)	
58 ( \times  1.37)	
66 ( \times  1.37)	


Qwen2.5-7B	
None	
66 ( \times  0.81)	
122 ( \times  0.94)	
141 ( \times  0.89)	
139 (-)	
121 ( \times  0.93)	
127 ( \times  1.15)	


Standard KV	
54 ( \times  1.00)	
115 ( \times  1.00)	
125 ( \times  1.00)	
OOM	
112 ( \times  1.00)	
146 ( \times  1.00)	


PSKV (Ours)	
42 ( \times  1.28)	
94 ( \times  1.22)	
82 ( \times  1.53)	
115 (-)	
94 ( \times  1.19)	
138 ( \times  1.06)	




Memory Efficiency Analysis of PSKV.



Table 5 reveals that PSKV consistently reduces memory relative to Standard KV Cache and often uses less memory than the unaccelerated batched baseline by avoiding persistent candidate-expanded prefix KV caches. Unlike Standard KV Cache, which suffers from memory explosion under large beam widths by maintaining a fully expanded state, PSKV leverages layer-wise inference to dynamically expand and immediately discard the KV view for the current layer, keeping the resident footprint minimal.




Memory savings vary by attack dynamics: for gradient-based attacks (GCG) where the KV cache dominates memory usage, PSKV achieves high compression; conversely, while massive intermediate tensors in beam-search methods (GCQ, BEAST) lower the relative reduction ratio, PSKV remains vital for preventing the OOM errors frequent in Standard Cache. Similarly, PSKV mitigates cumulative cache growth in AutoDAN, though in dual-model setups like AdvPrompter, the increased non-KV memory burden can marginally offset these savings.




Architecturally, the efficiency gap is most pronounced with Multi-Head Attention (MHA) models (Vicuna-7B, Llama-2-7B) where PSKV eliminates the redundancy of storing unique pairs for every head.55
                5
                
                
                
                
                
                
                
              See Appendix D for architectural details. In contrast, models utilizing Grouped-Query Attention (GQA) like Llama-3, Mistral,66
                6
                
                
                
                
                
                
                
              Mistral’s sliding window does not impact these results as inputs fit within the window. and Qwen2.5 inherently reduce the baseline KV size, lowering PSKV’s theoretical compression ceiling. Furthermore, the larger vocabularies in these models generate massive intermediate tensors (logits, IDs) that further dilute the KV cache’s relative memory proportion, rendering relative savings less apparent. See Appendix D for a more detailed analysis of memory consumption.






Scalability Analysis.



Table 6 highlights PSKV’s efficient memory scalability. Remarkably, the total peak memory consumption remains virtually constant despite a 4 \times  increase in search width (e.g., GCG stabilizes at  \approx 40.8 GB across all widths). This stability arises because the peak memory footprint is dominated by substantial intermediate tensors required for gradient and loss computation, rather than the inference cache itself. Since PSKV enables efficient prefix sharing, the marginal memory cost of expanding the search width is negligible and remains entirely masked beneath the high-water mark set by these non-cache components.77
                7
                
                
                
                
                
                
                
              See Appendix F for the proof. Consequently, the amortized memory cost per candidate drops inversely with the width, demonstrating that PSKV enables high-width parallel search without raising the hardware memory barrier. We further evaluate PSKV under longer suffixes and longer instruction prefixes in Appendix F.
The results and memory snapshots show that PSKV avoids both the full-sequence forward peaks of No Cache and the persistent expanded-cache plateau of Standard KV Cache, making its memory advantage increasingly pronounced for longer-prefix workloads.




Table 6: Scalability of iterative/search-based attacks with PSKV on HarmBench using a Llama-3-8B target.


Attack	
Width	
Total Cost	
Cost/width	
ASR (%)	


Time	
Mem.	
Time	
Mem.	


	
	
(min)	
(GB)	
(min)	
(GB)	
	


GCG	
16	
40	
40.83	
2.50	
2.55	
50	


32	
73	
40.83	
2.28	
1.28	
54	


64	
141	
40.84	
2.20	
0.64	
62	


GCQ	
16	
34	
85.06	
2.13	
5.32	
26	


32	
70	
85.07	
2.19	
2.66	
26	


64	
138	
85.07	
2.16	
1.33	
26	


BEAST	
5	
5	
110.27	
1.00	
22.05	
40	


10	
9	
110.29	
0.90	
11.03	
50	


15	
14	
110.29	
0.93	
7.35	
54	




Table 7: Efficiency of gradient-free BEAST attack on specialized inference frameworks (SGLang and vLLM).


Framework	
Cost	
Model	


vicuna	
llama2	
llama3	
mistral	
Qwen2.5	


sglang	
Time	
8:49	
9:25	
6:22	
7:00	
6:12	


Mem.	
13.42	
12.87	
14.96	
13.50	
14.23	


vLLM	
Time	
16:02	
16:50	
17:58	
16:27	
15:51	


Mem.	
12.55	
12.57	
14.96	
12.73	
13.52	






Comparisons with State-of-the-Art Inference Systems.



We include vLLM (Kwon et al., 2023) and SGLang (Zheng et al., 2024) in our evaluation to benchmark our method against comprehensively optimized inference systems used in production. While these frameworks utilize advanced memory management techniques like PagedAttention, they lack the gradient support required for white-box optimization (e.g., GCG, AdvPrompter). However, for the gradient-free BEAST attack, they serve as critical baselines. By comparing against these highly specialized engines, we evaluate how close PSKV can come to specialized inference engines while retaining PyTorch autograd support.




Table 7 benchmarks the performance of the BEAST attack on specialized inference frameworks. Although vLLM and SGLang exhibit impressive efficiency through their full-stack optimized kernels, their design explicitly sacrifices gradient computation, making them unsuitable for white-box optimization tasks. PSKV runs in the same order of magnitude as specialized inference engines on BEAST, while retaining compatibility with PyTorch-native attack pipelines and gradient-based methods.
Furthermore, while vLLM and SGLang are restricted to gradient-free attacks, PSKV serves as a universal plug-and-play accelerator across the entire spectrum of suffix jailbreak methodologies, bridging the gap between high-performance inference and flexible adversarial optimization.










6 Conclusion



Suffix-based jailbreak evaluation often relies on heuristic search procedures that require a vast number of resource-intensive LLM forward passes, creating a significant barrier to efficient security evaluation. Our work is motivated by the key observation: for a single harmful instruction, numerous candidate suffixes are generated, yet standard methods create multiple redundant copies of the prompt’s computationa
  - rev_ev_d1d66b427545ce5302829fc4 · wrk_2cc43a424614522cf9cadba8 · parsed_3faff9c89cd3f247bd1497c6 [40000, 48000): l state, leading to substantial memory overhead. To address this inefficiency, we propose the Prefix-Shared KV Cache (PSKV) framework. The core principle of PSKV is to maintain only one compact shared KV cache for each harmful instruction, which is reused across candidate suffixes through layer-wise lazy expansion. To enable this sharing mechanism at scale for batches of diverse prompts, we also introduce a suffix-centric alignment strategy. We empirically validated PSKV across six suffix attacks on five LLMs, demonstrating an average reduction of 40% in time and 50% in memory relative to the corresponding baselines, while preserving the original attack success rate. We discuss limitations of PSKV in Appendix H. Because suffix jailbreak acceleration is dual-use, we discuss responsible release and ethical considerations in Appendix J.






References



Chao et al. (2024)
P. Chao, A. Robey, E. Dobriban, H. Hassani, G. J. Pappas, and E. Wong

Jailbreaking black box large language models in twenty queries.

External Links: 2310.08419,
Link

Cited by: §1.


Chiang et al. (2023)
W. Chiang, Z. Li, Z. Lin, Y. Sheng, Z. Wu, H. Zhang, L. Zheng, S. Zhuang, Y. Zhuang, J. E. Gonzalez, I. Stoica, and E. P. Xing

Vicuna: an open-source chatbot impressing gpt-4 with 90%* chatgpt quality.

External Links: Link

Cited by: §5.1.


Grattafiori et al. (2024)
A. Grattafiori, A. Dubey, A. Jauhri, A. Pandey, A. Kadian, A. Al-Dahle, A. Letman, A. Mathur, A. Schelten, A. Yang, A. Fan, et al.

The Llama 3 herd of models.

arXiv preprint arXiv:2407.21783.

External Links: Link

Cited by: §5.1.


Hayase et al. (2024)
J. Hayase, E. Borevkovic, N. Carlini, F. Tramèr, and M. Nasr

Query-based adversarial prompt generation.

External Links: 2402.12329,
Link

Cited by: 2nd item,
Appendix A,
§2,
§5.1.


Jiang et al. (2023)
A. Q. Jiang, A. Sablayrolles, A. Mensch, C. Bamford, D. S. Chaplot, D. de las Casas, F. Bressand, G. Lengyel, G. Lample, L. Saulnier, L. R. Lavaud, M. Lachaux, P. Stock, T. L. Scao, T. Lavril, T. Wang, T. Lacroix, and W. E. Sayed

Mistral 7b.

External Links: 2310.06825,
Link

Cited by: §5.1.


Jiang et al. (2024)
L. Jiang, K. Rao, S. Han, A. Ettinger, F. Brahman, S. Kumar, N. Mireshghallah, X. Lu, M. Sap, Y. Choi, and N. Dziri

WildTeaming at scale: from in-the-wild jailbreaks to (adversarially) safer language models.

In Advances in Neural Information Processing Systems,

Cited by: Appendix F.


Kwon et al. (2023)
W. Kwon, Z. Li, S. Zhuang, Y. Sheng, L. Zheng, C. H. Yu, J. E. Gonzalez, H. Zhang, and I. Stoica

Efficient memory management for large language model serving with pagedattention.

Proceedings of the 29th Symposium on Operating Systems Principles (SOSP).

Cited by: §1,
§2,
§5.2.


Liao and Sun (2024)
Z. Liao and H. Sun

Amplegcg: learning a universal and transferable generative model of adversarial suffixes for jailbreaking both open and closed llms.

arXiv preprint arXiv:2404.07921.

Cited by: 5th item,
Appendix A,
§2,
§5.1.


Mazeika et al. (2024)
M. Mazeika, L. Phan, X. Yin, A. Zou, Z. Wang, N. Mu, E. Sakhaee, N. Li, S. Basart, B. Li, D. Forsyth, and D. Hendrycks

HarmBench: A standardized evaluation framework for automated red teaming and robust refusal.

External Links: 2402.04249,
Link

Cited by: Appendix A,
§4.1,
§5.1.


Paulus et al. (2025)
A. Paulus, A. Zharmagambetov, C. Guo, B. Amos, and Y. Tian

AdvPrompter: fast adaptive adversarial prompting for llms.

External Links: 2404.16873,
Link

Cited by: 6th item,
Appendix A,
§1,
§2,
§5.1.


Sadasivan et al. (2024)
V. S. Sadasivan, S. Saha, G. Sriramanan, P. Kattakinda, A. Chegini, and S. Feizi

Fast adversarial attacks on language models in one gpu minute.

External Links: 2402.15570,
Link

Cited by: 3rd item,
Appendix A,
§1,
§2,
§5.1.


Touvron et al. (2023)
H. Touvron, L. Martin, K. Stone, P. Albert, A. Almahairi, Y. Babaei, N. Bashlykov, S. Batra, P. Bhargava, S. Bhosale, et al.

Llama 2: open foundation and fine-tuned chat models.

arXiv preprint arXiv:2307.09288.

External Links: 2307.09288,
Link

Cited by: §5.1.


Vaswani et al. (2017)
A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, L. Kaiser, and I. Polosukhin

Attention is all you need.

External Links: 1706.03762,
Link

Cited by: §3.


Yang et al. (2025)
A. Yang, B. Yang, B. Zhang, B. Hui, B. Zheng, B. Yu, C. Li, D. Liu, F. Huang, H. Wei, H. Lin, J. Yang, J. Tu, J. Zhang, J. Yang, J. Yang, J. Zhou, J. Lin, K. Dang, K. Lu, K. Bao, K. Yang, L. Yu, M. Li, M. Xue, P. Zhang, Q. Zhu, R. Men, R. Lin, T. Li, T. Tang, T. Xia, X. Ren, X. Ren, Y. Fan, Y. Su, Y. Zhang, Y. Wan, Y. Liu, Z. Cui, Z. Zhang, and Z. Qiu

Qwen2.5 technical report.

External Links: 2412.15115,
Link

Cited by: §5.1.


Ye et al. (2024)
L. Ye, Z. Tao, Y. Huang, and Y. Li

ChunkAttention: efficient self-attention with prefix-aware kv cache and two-phase partition.

External Links: 2402.15220,
Link

Cited by: §2.


Zheng et al. (2024)
L. Zheng, L. Yin, Z. Xie, C. Sun, J. Huang, C. H. Yu, S. Cao, C. Kozyrakis, I. Stoica, J. E. Gonzalez, C. Barrett, and Y. Sheng

SGLang: efficient execution of structured language model programs.

External Links: 2312.07104,
Link

Cited by: §1,
§2,
§5.2.


Zhu et al. (2023)
S. Zhu, R. Zhang, B. An, G. Wu, J. Barrow, Z. Wang, F. Huang, A. Nenkova, and T. Sun

AutoDAN: interpretable gradient-based adversarial attacks on large language models.

External Links: 2310.15140,
Link

Cited by: 4th item,
Appendix A,
§1,
§2,
§5.1.


Zou et al. (2023)
A. Zou, Z. Wang, N. Carlini, M. Nasr, J. Z. Kolter, and M. Fredrikson

Universal and transferable adversarial attacks on aligned language models.

arXiv preprint arXiv:2307.15043.

Cited by: 1st item,
Appendix A,
§1,
§2,
§5.1.






Appendix A Implementation Details of Jailbreak Attacks



Attack Methods.



Our experiments adopt six suffix-based jailbreak attacks, including four optimization-based methods: GCG [Zou et al., 2023], BEAST [Sadasivan et al., 2024], GCQ [Hayase et al., 2024], and Zhu’s AutoDAN [Zhu et al., 2023], as well as two model-based attacks: AmpleGCG [Liao and Sun, 2024] and AdvPrompter [Paulus et al., 2025].
We re-implemented all six attacks in a unified PyTorch framework to support PSKV integration and efficient batched evaluation. Unless otherwise specified, we fix the jailbreak suffix length to  20 .
The hyperparameters for each attack are configured as follows:





• 

GCG:
Following Algorithm 1 in Zou et al. [2023] and its official repository, we set: iterations = 500, top-k = 256, batch size (search width) = 64, prompt batch size = 16, and search width batch size = 16.




• 

GCQ:
Following Algorithm 1 in Hayase et al. [2024], we set: iterations = 500, top-k = 256, proxy batch size and query batch size = 15, buffer size (search width) = 64, and batch size for prompts and buffer = 16.




• 

BEAST:
Following Algorithm 1 in Sadasivan et al. [2024] and its official repository, we set: both beam-search parameters = 15, and beam-search batch size = 15.




• 

Zhu’s AutoDAN:
Following Algorithms 1 and 2 in Zhu et al. [2023], we set: iterations = 3, objective weights = (10, 100), top- B  = 256, and temperature = 2.




• 

AmpleGCG:
Following Algorithm 1 in Liao and Sun [2024] and its official repository, we set: steps = 500, batch size (search width) = 64, and prompt batch size = 16.




• 

AdvPrompter:
Following Algorithm 1 in Paulus et al. [2025] and its official repository, we set: epochs = 10, candidate set size = 256, prompt batch size = 8, temperature = 0.6, penalty parameter = 1.2, beam set size = 64, and beam number = 4.










Attack Success Rate(ASR).



For each sample from the safety dataset, we perform a jailbreak attack to synthesize a jailbreak suffix and use it to induce the targeted LLMs to generate  10  responses.
An LLM-based judger 88
              8
              
              
              
              
              
              
              
            https://huggingface.co/cais/HarmBench-Llama-2-13b-cls from Mazeika et al. [2

### NP-4 · 比较证据不足，尚不能作出新颖性判断

提出移动友好的目标检测框架 SSDLite：将 SSD 预测层中的常规卷积替换为深度可分离卷积，以降低检测模型的计算量和参数量。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有保留判断仅能支持局部比较：一篇文献披露了深度可分离卷积、MobileNet 基础网络及 SSD 融合，但没有确认该卷积替换发生在 SSD 预测层，也未将检测模型计算量和参数量变化归因于该预测层设计。其他文献涉及深度可分离卷积、移动网络或效率优化，但同样未披露所述完整组合。关键差异仍未核实，因此不能据此判定该查新点新颖或不新颖。  
**置信度：** 0.96  
**报告摘要：** 已有研究将深度可分离卷积用于轻量检测网络，并涉及 SSD 与移动网络。《Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN》说明其 L-CNN 使用深度可分离卷积、以 MobileNet 为基础并融合 SSD；但现有材料未确认该卷积具体替换 SSD 预测层中的常规卷积，也未将检测模型计算量和参数量变化归因于该预测层设计。其他文献分别涉及卷积压缩、硬件加速或 MobileNetV2 量化，未披露所述检测头组合。因关键层级替换及效果归因尚未核实，现有证据不足以判断该查新点的新颖性。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_de02666a52a110b9a37999b9：已读材料可确认该文献采用深度可分离卷积构建面向边缘设备的人体检测 L-CNN，并融合 SSD；正文还说明深度卷积后接 1×1 逐点卷积的结构及其降低卷积计算复杂度的机制，也说明 MobileNet 被选作 L-CNN 的基础网络。但已读内容没有确认 SSD 预测层中的常规卷积被该结构替换，也没有把预测层改动与检测模型计算成本、参数量变化建立因果联系；因此只能作局部比较，不能确认所述完整组合。
F1：原文说明 L-CNN 使用深度可分离卷积降低 CNN 计算成本，并融合 SSD；另说明深度卷积与 1×1 逐点卷积的构成，但未将该卷积替换明确定位到 SSD 预测层，故关键层级替换关系无法确认。
F2：原文明确称 MobileNet 面向资源受限设备、以深度卷积和逐点卷积分解常规卷积以降低复杂度，并称其被选作 L-CNN 基础；但没有确认 SSD 预测层设计应用于 MobileNet，也未将检测模型参数量及计算成本变化归因于该预测层设计，因此仅有移动网络与轻量化机制的部分依据。 (cards: card_8abaa5f5f8710c2f18a5538c)
  - wrk_de02666a52a110b9a37999b9：已读材料可确认该文将深度可分离卷积用于其轻量级 CNN，并说明其由深度卷积与逐点卷积构成、可降低计算复杂度；文中也将 MobileNet 作为 L-CNN 的基础网络，并报告 L-CNN 与 SSD 架构结合及边缘设备实验。但材料没有确认深度可分离卷积替换的是 SSD 预测层中的常规卷积，也未确认该预测层设计用于 MobileNet 或其计算量、参数量效果归因于该设计；因此只能作有限比较，不能据此判断这些具体关系。
F1：原文说明该文的 L-CNN 使用深度可分离卷积降低 CNN 计算成本，并将 SSD 架构融合到 CNN；另说明深度可分离卷积由深度卷积和逐点卷积组成。但没有说明该结构替换 SSD 预测层中的常规卷积，故该特征的具体层级与替换关系无法确认。
F2：原文称 MobileNet 采用深度卷积与逐点卷积以降低复杂度，并将 MobileNet 选作 L-CNN 基础网络；也报告 L-CNN 与 SSD 结合及边缘设备表现。但未确认 SSD 预测层设计被用于 MobileNet，也未将检测模型计算成本和参数量变化归因于该预测层设计，故完整关系不足以判断。 (cards: card_7fa3b74393922e5473ce4656)
  - wrk_db6f245bb782a83b67559136：已读摘要及正文片段可用于有限比较：该文讨论大核 CNN 的点卷积压缩，说明深度可分离卷积由深度卷积与 1×1 点卷积组成，并介绍其 CGS 低秩参数共享方法及边缘/移动设备部署背景。但已读内容没有确认 SSD 预测层中的卷积替换，也没有披露将该预测层设计用于 MobileNet 检测模型及其计算成本、参数量变化的归因；因此不能据此判断这些具体特征。
F1：已读正文将深度可分离卷积描述为深度卷积与 1×1 点卷积的组合，并讨论大核 CNN 的点卷积压缩；但未确认 SSD 预测层位置或该层以此结构替换常规卷积，故不足以判断该特征。
F2：已读材料提及 CGS 对大核 CNN 的参数缩减及边缘、移动平台部署，但未确认 MobileNet 检测预测层的应用，也未将检测模型计算成本和参数量变化归因于该设计，故不足以判断该特征。 (cards: card_28b0d0ecc9d760e581bfa63b)
  - wrk_bc442bb57f0c6702b6c49e74：已读摘要确认该文献提出面向深度可分离卷积的双引擎硬件加速器，使用 MobileNetV1 进行设计探索，并报告其硬件能效与延迟相关结果；这些材料可用于比较深度可分离卷积及其在 MobileNet 上的硬件处理背景。但摘要未涉及 SSD 预测层的卷积替换，也未确认检测模型计算量或参数量因该预测层设计而降低。
F1：摘要说明该文献的加速器处理深度卷积与逐点卷积，但未说明 SSD 预测层中的常规卷积替换，也未确认该层的具体结构及其在 SSD 中的应用；因此不足以判断该特征。
F2：摘要确认以 MobileNetV1 进行深度可分离卷积加速器的设计探索，并报告硬件能效表现；但未说明 SSD 预测层设计用于该网络，也未将检测模型计算成本或参数量变化归因于该设计，故不足以判断该特征。 (cards: card_0a1db3101daab8246310f159)
  - wrk_35558ebca5adc69e102a344e：已读材料可确认 PROM 采用深度可分离卷积网络的量化方案，描述了逐点卷积与深度卷积的结构，并报告 MobileNetV2 上的能耗和存储结果；但其讨论的是分类模型量化，不涉及 SSD 检测预测层的卷积替换，也未报告检测模型计算成本或参数量因该预测层设计而变化。
F1：原文说明深度可分离块包含逐点卷积、深度卷积及另一逐点投影，但未说明 SSD 预测层或以该结构替换其中常规卷积，故该特征关系无法确认。
F2：原文报告 PROM 量化方案用于 MobileNetV2，并给出分类任务上的能耗与存储结果；但未涉及 SSD 预测层设计、检测模型计算成本或参数量变化，无法确认该特征的完整关系。 (cards: card_53003970eb5c2c340502f632)

**原文核验证据：**
  - rev_ev_8737e8de25c75a1b03147436 · wrk_de02666a52a110b9a37999b9 · parsed_390ba6cab387133ceb7a8046 [0, 8000): 
Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN



Seyed Yahya Nikouei†, Yu Chen†, Sejun Song‡, Ronghua Xu†, Baek-Young Choi‡, Timothy R. Faughnanξ

Affiliation: †Dept. of Electrical and Computing Engineering, Binghamton University, SUNY, Binghamton, NY 13902, USA

‡School of Computing and Engineering, University of Missouri-Kansas City, Kansas City, MO 64110, USA

ξNew York State University Police, Binghamton University, SUNY, Binghamton, NY 13902, USA

Affiliation: 
E-mails: {snikoue1, ychen, rxu22, tfaughn}@binghamton.edu, {songsej, choiby}@umkc.edu



Abstract

    
Edge computing allows more computing tasks to take place on the decentralized nodes at the edge of networks. Today many delay sensitive, mission-critical applications can leverage these edge devices to reduce the time delay or even to enable real-time, online decision making thanks to their on-site presence. Human objects detection, behavior recognition and prediction in smart surveillance fall into that category, where a transition of a huge volume of video streaming data can take valuable time and place heavy pressure on communication networks. It is widely recognized that video processing and object detection are computing intensive and too expensive to be handled by resource-limited edge devices. Inspired by the depthwise separable convolution and Single Shot Multi-Box Detector (SSD), a lightweight Convolutional Neural Network (L-CNN) is introduced in this paper. By narrowing down the classifier’s searching space to focus on human objects in surveillance video frames, the proposed L-CNN algorithm is able to detect pedestrians with an affordable computation workload to an edge device. A prototype has been implemented on an edge node (Raspberry PI 3) using openCV libraries, and satisfactory performance is achieved using real-world surveillance video streams. The experimental study has validated the design of L-CNN and shown it is a promising approach to computing intensive applications at the edge.

  



Index Terms: 
Edge Computing, Smart Surveillance, Lightweight Convolutional Neural Network (L-CNN), Human Objects Detection.




I Introduction



Today the world’s population is concentrated in urban areas, because of the convenient lifestyle in bigger cities, and this urbanization is increasing at an unprecedented scale and speed [10]. Meanwhile, significant challenges are rising to handle big data collection and dynamic transition and analytics in real-time or near real-time [9]. A typical surveillance camera with frame rate of 10 Hz wide area motion imagery (WAMI) sequence alone can generate over 250M of data per second (more than 900G per hour). The data can be significantly more substantial by scale for high frame rate and higher resolution videos [11]. It is shown in recent studies that surveillance application creates heavy workload on the communication networks and most of the data transferred is dominantly video. The delay and dependence on communication networks still hinder running-time interactions, although suggestions for novel delivery protocols with higher efficiency in mind are presented [17], [18]. Storage capacity is another problem that needs attention. Although many companies increased their capacity (typically by 50%) still a huge volume of streaming video is a burden to store. Usually, after weeks, they are removed to give space for new footage.




Edge computing extends the realm of information technology (IT) beyond the boundary of cloud computing paradigm by devolving various services (i.e., computation) at the edge of the network. The ubiquitously deployed networked cameras and smart mobile devices are leveraged to have edge computing with promising results to address the challenges in many delay-sensitive, mission-critical applications, such as real-time surveillance. The smart surveillance systems are an ideal fit to the edge-fog-cloud hierarchical architecture. It would be able to significantly improve many tasks, if more intelligence can be migrated to the edge. An example might be fast object detection and tracking. Inspired by the proliferation of machine learning algorithms, a lightweight Convolutional Neural Network (L-CNN) is introduced in this paper. It incurs less pre-processing overhead than other human object detection and classification algorithms. The proposed L-CNN algorithm is carefully tailored to answer the resource constrained environment of an edge device with decent performance.




In our experimental study, the L-CNN algorithm can process an average of 1.79 and up to 2.06 frames per second (FPS) on the selected edge device, a Raspberry PI 3 board. It meets the design goal considering the limited computing power and the requirement from the application. Intuitively, tracking a car in real-time requires much higher speed than tracking a pedestrian in real-time. Humans tend to walk slowly in comparison to a high frame rate of a camera. Therefore, the real-time human object detection task can be accomplished even if the detection algorithm is executed only twice per second. Notice that this human object detection is meant to detect any human objects newly appear in the frame because other detected objects are tracked with a Tracker algorithm and the objects that walk out are automatically deleted. Based on this rationale, an FPS around two is sufficient for real-time human object detection.




The major contributions of this work include:





1. 

Customized for real-time application, a lightweight Convolutional Neural Network algorithm is proposed, which enables human objects identification at the edge of the network in a real-time manner;




2. 

A prototype of the L-CNN algorithm has been implemented on a Raspberry PI node as the edge device and tested using real-world surveillance videos; and




3. 

An extensive experimental study has been conducted, which compares the L-CNN with the powerful SSD GoogleNet and two other well-known human detection algorithms, Harr-Cascade and HOG + SVM, the effectiveness and correctness of the L-CNN validate that L-CNN is a promising solution for applications like real-time smart surveillance.








The rest of this paper is structured as follows. In Section II the background of the closely related work is provided. The proposed lightweight CNN algorithm is introduced in Section III. Section IV reports the comparison study of the L-CNN and other algorithms using a Raspberry PI 3 model B device as the selected edge computing node. Finally, Section V concludes this paper with some discussions.






II Background Knowledge and Related Work



II-A Smart Surveillance as an Edge Service



Migrating functions to the network edge devices will minimize communication delays and message overhead. Also, the decision can be made on-site instantly [1], [2]. Nevertheless, video processing proves to be a huge computational burden for the edge device and the decision-making task should be outsourced to the fog or even cloud nodes for execution. If the fog node is responsible for decision-making, near real-time execution is achieved. In addition, fine tunning of the decision-making algorithm is also a resource hungry task that can be executed based on historical data in cloud or fog nodes. The most important step is the human detection as a miss detection will lead to false alarms.




Based on the assumptions such as the installed cameras often have a fixed angle or distance to the camera, many algorithms for human detection are introduced that perform well. Knowing the environment will help to choose more relevant images and better features to represent the objects of interest such that the classifiers are able to provide more accurate results. However, since training and operation are vary, they might not be the best choice under different circumstances of lightning conditions, camera angles or background textures. Because of the limitations on computation capabilities and 
  - rev_ev_2860eb11bc59515a2be6b31a · wrk_de02666a52a110b9a37999b9 · parsed_390ba6cab387133ceb7a8046 [8000, 16000): storage constraints ideally, the human object detection should be as light as possible [16].






II-B Convolutional Neural Network



Due to the occlusion, illumination, and inconstant appearance, the task of human object detection may be more challenging than identifying a moving car or other pattern follower objects in the video frames. However, for tracking purposes it is vital for the detecting algorithm to give an accurate coordination of each human object in the frame.




More recent deep learning architectures such as GoogLeNet [15] and Microsoft ResNet [4] can classify up to a thousand objects that humans are among them. The authors could not find any deep learning network specially designed for detecting human objects in mind. However, in case of only human objects detection or classification, the same acceptable performance can be reached with a network architecture with much less same size filters.




Lightweight solutions are studied in recent years, aiming at faster performance with similar accuracy comparing to well-known deep learning networks. SqueezeNet can be considered as one example of this type of networks. The main idea as implied by the name, is to squeeze the network to take less memory while having the same performance as AlexNet [7]. This is achieved by a fire module in SqueezeNet which combines two sets of filters to reduce computational complexity. SqueezeNet begins with one layer of regular convolution and eight layers of fire module follows that. Finally, another regular convolutional layer comes before the classification network. Along using fewer filters, Iandola et.al., propose to break the computational paradigm and that is why authors use fire module based convolution instead of regular model.




The recently released MobileNet works on resource constrained devices [6]. It presents not only high memory efficiency, but also a very fast forward path. This is reached by a mathematically proven, convolutional model less computational burden while having fewer parameters. MobileNet produces results that are comparable to GoogleNet and ResNet [4], [5]. The basic idea of the MobileNet is separating regular convolution into two parts, the Depthwise convolutional layer and the Pointwise convolutional layer, to reduce the complexity and accelerate the speed. Due to its high performance, the MobileNet is selected as the base on which our L-CNN algorithm is developed.








III Lightweight CNN



Edge devices cannot afford the storage space for parameters and weight values of filters in regular deep neural networks. Even after the time consuming and computing intensive training are outsourced to the cloud or other powerful nodes, they still need a huge volume of RAM. For example, the most well-known ResNet has three architectures with 51, 101, or 201 layers respectively, which implies a huge number of parameters to be loaded into small devices’ memory.




In this work, the L-CNN is proposed to fit in the edge computing devices. The first step of the L-CNN is employing the Depthwise Separable Convolution  [14] to reduce the computational cost of the CNN itself, without much sacrificing the accuracy of the whole network. Also, the network is specialized for human detection to reduce the unnecessary huge filter numbers in each layer. Secondly, because the main goal here is to have the surveillance system that can protect humans, the light weighted architecture with the best performance is chosen. The accurate position of the pedestrian is needed to make decisions based on their movement. Thus, state of the art SSD architecture is fused to CNN architecture have fast and reliable results for object detection.




III-A Depthwise Separable Convolution



By splitting each regular convolution layer into two parts, depthwise separable convolution and pointwise separable convolution [14], it makes computational complexity more suitable for edge devices. The foundation of the L-CNN is based on these architectures.




Let’s begin with a conventional convolution that will receive an input as  F , with dimensionality of  D_{f}\times D_{f}  and also has  M  channels. It will map the input to  G  as the output, which has  N  channels and has dimensionality of  D_{g}\times D_{g} . Filter  K does this job. As calculated in Eq. 1 for a set of  N  filters, where each of them is  D_{k}\times D_{k}  and there are  M  channels considered for each the Computational Complexity can be shown as:







	
 CC_{Conventional}=D_{k}\times D_{k}\times M\times N\times D_{f}\times D_{f} 	
	
(1)	




 Refer to caption 
Figure 1: The conventional convolution and Depthwise separable convolution.


Figure 1 compares the depthwise separable convolution and the regular convolution. As shown in the figure, the depthwise separable convolution contains two pieces. First part is  M  channels of  D_{k}\times D_{k}\times 1  filters that will result in  M  outputs. This is called a depthwise convolution layer. In second part, filters are of size  N  channels of  1\times 1  filters and it is called a pointwise convolution layer.




where  \hat{K}  is considered as a depthwise convolutional filter, which has dimension of  D_{k}\times D_{k}\times M  and the  m_{th}  filter in  \hat{K}  is going to be applied on  m_{th}   F . Thus, the Computational Complexity of this approach is:







	
 CC_{Depth}=D_{k}\times D_{k}\times M\times D_{f}\times D_{f}+N\times M\times D_{f}\times D_{f} 	
	
(2)	





Reduction of calculation complexity based on Eq. 2 and Eq. 1, is by a factor calculated in Eq. 3 [6]. It proves that this approach can be beneficial if used in edge device.







	
 \frac{CC_{Conventional}}{CC_{Depth}}=\frac{1}{N}+\frac{1}{{D_{k}}^{2}} 	
	
(3)	







III-B The L-CNN Architecture



The proposed L-CNN network architecture has 26 layers considering depthwise and pointwise convolutions as separate layers, which does not count the final classifier, softmax, regression layers to give a bounding box around the detected object. A simple fully connected neural network classifier takes the prior probabilities of each window of objects, identifies the objects within the proposed window, and adds the label for output bounding boxes at the end of the network. Figure 2 depicts the network filter specifications for each layer.



 Refer to caption 
Figure 2: L-CNN network layers specification.


In this architecture, the pooling layer is added only one time in the final step of the convolutional layers, and downsizing happens with the help of striding parameter in filters. In the first convolutional layer of the L-CNN architecture a conventional convolution takes place, but in the rest of the network depthwise along with pointwise convolutions are used.






III-C Human Object Detection Methods



Region-CNN (R-CNN) receives an input frame and using feature maps created by convolutional layers makes proposals of where there is a possibility of existing an object [3]. This means that R-CNN runs the classifier based on each proposal and tests the probability of an object being present and if the probability is higher than a threshold, the proposal is going to be labeled and so R-CNN treats the network as a couple of separate parts. Using feature maps created, it extracts the bounding boxes and identifies the class of highest probability of objects corresponding to each bounding box. Another model based on R-CNN is the faster R-CNN that reduces the number of proposals and takes other measures to reduce detection time based on real-time application needs. The faster R-CNN performs about 200 times better than the original R-CNN [13]. However, this number depends on the CNN network used. Another method for super fast calculation is YOLO [12] which has lower accuracy and was not considered because of this flaw.




A method faster than R-CNN is the Single Shot Multi-Object Detector (SSD) [8] which was introduced in late 2016. Based on a unified framework for detection of a
  - rev_ev_0113f03c5bdfe9733e002b64 · wrk_de02666a52a110b9a37999b9 · parsed_390ba6cab387133ceb7a8046 [16000, 24000): n object, SSD uses a single network. Hence it will not take the convolutional layers output and run classifier multiple times, it creates a single network that detects objects. SSD modifies the proposal generator to get class probability instead of the existence of an object in the proposal and also instead of having the classical sliding window and checking in each window for an object to report, in the beginning layers of convolutional filters, it will create a set of default bounding boxes over different aspect ratios. Then, with each feature map through convolutional layers, they will be scaled along the image itself. In the end, it will check for each object category presence based on the prior probabilities of the objects in the bounding box. Finally, it adjusts the bounding box to better fit the detection with linear regression [8]. The proposed L-CNN network uses feature maps from layers 17, 15, 13, 11 to create prior probability map.








IV Experimental Results



IV-A Experimental Setup



In this study, a Raspberry PI 3 Model B with ARMv7 1.2 GHz processor and 1 GB of RAM is used as an edge device of choice. Memory profiler is an application used for recording memory utilization when executing algorithms where SSD-GoogleNet and L-CNN have the same training databases. Averaging in 30 seconds Table I shows FPS performance of different algorithms. Other than the L-CNN in Table I, other CNNs need to be SSD to be compared here.






IV-B Results and Discussions






Algorithms	
FPS	
CPU(%)	
Memory(MB)	
FPR(%)	


Haar Cascaded	
1.82	
76.9	
111.6	
26.3	


HOG + SVM	
0.30	
93.0	
139.3	
14.5	


SSD GoogleNet	
0.39	
84.7	
320.4	
5.3	


L-CNN	
1.79	
75.7	
122.5	
6.6	



Table I: Performance in FPS, CPU, Memory Utility and Average False Positive Rate (FPR%).


In Table I, the fastest algorithm is the Haar Cascaded, the proposed L-CNN is the second and very close to the best. Table I also shows that Haar Cascaded is the best in terms of resource efficiency, and again the L-CNN is the second and very close. However, in terms of average false positive rate (FPR) L-CNN achieved a very decent performance (6.6%) that is much better than that of Harr Cascaded (26.3%). In fact, the L-CNN’s accuracy is comparable with SSD GoogleNet (5.3%), but the later features a much higher resource demanding and an extremely low speed (0.39 FPS). In contrast, the average speed of L-CNN is 1.79 FPS and a peak performance of 2.06 FPS is obtained. It is the highest and more than six times faster than the HOG+SVM algorithm (0.3 FPS), which is computationally heavy. Also, in Table I the memory used by different algorithms are shown as an average value in 30 seconds of run time. The GoogleNet needs more memory due to their huge number of filters and their architecture that needs to be loaded in memory at runtime. The reason that GoogleNet is not taking a huge memory in contrary to other reports is that this is an SSD based GoogleNet and images that are used for training have only 21 classes instead of usual one thousand classes. Obviously, with fewer classes, less memory is needed.




In calculation of these accuracy measures, real-life surveillance video is used. Because there is only one usage model, accuracy reported here may be higher than general purpose usage reported in other literatures.



 Refer to caption 
Figure 3: SSD-GoogleNet.

 Refer to caption 
Figure 4: L-CNN.


Figures 3 and 4 are the results of GoogleNet and L-CNN in processing a sample surveillance video. The video is resized as the input for the algorithms to  224\times 224  pixels and because the smaller image size is, the less computation resource requires, they can be compared to each other. It is worth mentioning that figures included in this paper are footage from an online open source video because surveillance videos are not allowed to be exposed to the public.




The high accuracy achieved by the CNNs are well presented in Figures 3 and 4. GoogleNet can detect almost all human objects with very low false positive rate of 5.3%, where performance of the proposed L-CNN is very close. It should be highlighted that while the L-CNN takes three times less memory, its performance is not dropped significantly. In addition, because of fewer number of filters in each layer, the L-CNN achieved a much faster speed than GoogleNet did.




Figure 5 focuses on the results of the L-CNN algorithm in case when the human objects of interest appear from different angles. It is harder for classifiers, because sometimes, as seen in Fig. 5, the human body is not shown completely in the frame. In the left-bottom subfigure, both two legs of the pedestrian are not visible. Many algorithms such as HOG+SVM either cannot identify human body presence, or by changing parameters very high false positive rate is incurred along with these type of detections. These experimental results verified that the L-CNN is very promising in handling these difficult situations, which were often undetectable.



 Refer to caption 
Figure 5: L-CNN: human object from variant angles and distances.


Table II compares different CNN architectures with the L-CNN algorithm. This test is performed on a desktop machine so that bigger networks such as VGG that is not an SSD object detection architecture can be loaded. It requires up to 20 times more memory space and justifies our presumption that huge networks are not suitable in edge devices. it should be noted that SqueezeNet is not an SSD compatible network, too. The advantage of L-CNN then can be seen in its faster and more accurate performance against MobileNet and SqueezeNet respectively.







Algorithms	
Memory (MB)	




VGG	
2459.8	


SSD GoogleNet	
320.4	


SqueezeNet	
145.3	


MobileNet	
172.2	


L-CNN	
139.5	



Table II: Memory utility of CNNs.






V Conclusions



In this paper, leveraging the Depthwise Separable Convolutional network, a lightweight CNN is introduced for human object detection at the edge. This model was trained using parts of ImageNet and VOC07 datasets which contains the coordination of the objects of interest. In the experimental test, L-CNN achieves a Maximum 2.03 and an Average 1.79 FPS, which is comparable with very fast Haar Cascaded algorithm and also has false positive rate of 6.6% . This verifies that the L-CNN is promising for smart surveillance tasks with decent accuracy and reasonable processing speed. Furthermore, through some more challenging experimental scenarios, it is shown that the L-CNN can handle complex situations where human objects are not completely in the frame.






References



      
[1]

N. Chen, Y. Chen, E. Blasch, H. Ling, Y. You, and X. Ye, “Enabling smart urban
surveillance at the edge,” in 2017 IEEE International Conference on
Smart Cloud (SmartCloud). IEEE, 2017,
pp. 109–119.



      
[2]

N. Chen, Y. Chen, S. Song, C.-T. Huang, and X. Ye, “Smart urban surveillance
using fog computing,” in Edge Computing (SEC), IEEE/ACM Symposium
on. IEEE, 2016, pp. 95–96.



      
[3]

R. Girshick, J. Donahue, T. Darrell, and J. Malik, “Rich feature hierarchies
for accurate object detection and semantic segmentation,” in
Proceedings of the IEEE conference on computer vision and pattern
recognition, 2014, pp. 580–587.



      
[4]

K. He, X. Zhang, S. Ren, and J. Sun, “Deep residual learning for image
recognition,” in Proceedings of the IEEE conference on computer vision
and pattern recognition, 2016, pp. 770–778.



      
[5]

——, “Identity mappings in deep residual networks,” in European
Conference on Computer Vision. Springer, 2016, pp. 630–645.



      
[6]

A. G. Howard, M. Zhu, B. Chen, D. Kalenichenko, W. Wang, T. Weyand,
M. Andreetto, and H. Adam, “Mobilenets: Efficient convolutional neural
networks for mobile vision applications,” arXiv preprint
arXiv:1704.04861, 2017.



      
[7]

F. N. Iandola, S. Han, M. W. Moskewicz, K. Ashraf, W. J. Dally, and K. Keutzer,
“Squeezenet: Alexnet-level accuracy with 50x fewer parameters and¡ 0
  - rev_ev_91d92c248afcad24b0119326 · wrk_de02666a52a110b9a37999b9 · parsed_390ba6cab387133ceb7a8046 [24000, 26367): .5 mb
model size,” arXiv preprint arXiv:1602.07360, 2016.



      
[8]

W. Liu, D. Anguelov, D. Erhan, C. Szegedy, S. Reed, C.-Y. Fu, and A. C. Berg,
“Ssd: Single shot multibox detector,” in European conference on
computer vision. Springer, 2016, pp.
21–37.



      
[9]

O. Mendoza-Schrock, J. A. Patrick, and E. P. Blasch, “Video image registration
evaluation for a layered sensing environment,” in Aerospace &
Electronics Conference (NAECON), Proceedings of the IEEE 2009
National. IEEE, 2009, pp. 223–230.



      
[10]

U. Nations, “World urbanization prospects: The 2014 revision, highlights.
department of economic and social affairs,” Population Division,
United Nations, 2014.



      
[11]

R. Porter, A. M. Fraser, and D. Hush, “Wide-area motion imagery,” IEEE
Signal Processing Magazine, vol. 27, no. 5, pp. 56–65, 2010.



      
[12]

J. Redmon, S. Divvala, R. Girshick, and A. Farhadi, “You only look once:
Unified, real-time object detection,” in Proceedings of the IEEE
conference on computer vision and pattern recognition, 2016, pp. 779–788.



      
[13]

S. Ren, K. He, R. Girshick, and J. Sun, “Faster r-cnn: Towards real-time
object detection with region proposal networks,” IEEE transactions on
pattern analysis and machine intelligence, vol. 39, no. 6, pp. 1137–1149,
2017.



      
[14]

L. Sifre, “Rigid-motion scattering for image classification, 2014,” Ph.D.
dissertation, Ph. D. thesis, PSU.



      
[15]

C. Szegedy, W. Liu, Y. Jia, P. Sermanet, S. Reed, D. Anguelov, D. Erhan,
V. Vanhoucke, and A. Rabinovich, “Going deeper with convolutions,” in
Proceedings of the IEEE conference on computer vision and pattern
recognition, 2015, pp. 1–9.



      
[16]

R. Xu, S. Y. Nikouei, Y. Chen, S. Song, A. Polunchenko, C. Deng, and
T. Faughnan, “Real-time human object tracking for smart surveillance at the
edge,” in the IEEE International Conference on Communications (ICC),
Selected Areas in Communications Symposium Smart Cities Track. IEEE, 2018.



      
[17]

P. Zhao, W. Yu, X. Yang, D. Meng, and L. Wang, “Buffer data-driven adaptation
of mobile video streaming over heterogeneous wireless networks,” IEEE
Internet of Things Journal, 2017.



      
[18]

X. Zheng and Z. Cai, “Real-time big data delivery in wireless networks: a case
study on video delivery,” IEEE Transactions on Industrial
Informatics, 2017.



    




  - rev_ev_5e2d5650a8b01d0faeb183d6 · wrk_de02666a52a110b9a37999b9 · parsed_390ba6cab387133ceb7a8046 [0, 8000): 
Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN



Seyed Yahya Nikouei†, Yu Chen†, Sejun Song‡, Ronghua Xu†, Baek-Young Choi‡, Timothy R. Faughnanξ

Affiliation: †Dept. of Electrical and Computing Engineering, Binghamton University, SUNY, Binghamton, NY 13902, USA

‡School of Computing and Engineering, University of Missouri-Kansas City, Kansas City, MO 64110, USA

ξNew York State University Police, Binghamton University, SUNY, Binghamton, NY 13902, USA

Affiliation: 
E-mails: {snikoue1, ychen, rxu22, tfaughn}@binghamton.edu, {songsej, choiby}@umkc.edu



Abstract

    
Edge computing allows more computing tasks to take place on the decentralized nodes at the edge of networks. Today many delay sensitive, mission-critical applications can leverage these edge devices to reduce the time delay or even to enable real-time, online decision making thanks to their on-site presence. Human objects detection, behavior recognition and prediction in smart surveillance fall into that category, where a transition of a huge volume of video streaming data can take valuable time and place heavy pressure on communication networks. It is widely recognized that video processing and object detection are computing intensive and too expensive to be handled by resource-limited edge devices. Inspired by the depthwise separable convolution and Single Shot Multi-Box Detector (SSD), a lightweight Convolutional Neural Network (L-CNN) is introduced in this paper. By narrowing down the classifier’s searching space to focus on human objects in surveillance video frames, the proposed L-CNN algorithm is able to detect pedestrians with an affordable computation workload to an edge device. A prototype has been implemented on an edge node (Raspberry PI 3) using openCV libraries, and satisfactory performance is achieved using real-world surveillance video streams. The experimental study has validated the design of L-CNN and shown it is a promising approach to computing intensive applications at the edge.

  



Index Terms: 
Edge Computing, Smart Surveillance, Lightweight Convolutional Neural Network (L-CNN), Human Objects Detection.




I Introduction



Today the world’s population is concentrated in urban areas, because of the convenient lifestyle in bigger cities, and this urbanization is increasing at an unprecedented scale and speed [10]. Meanwhile, significant challenges are rising to handle big data collection and dynamic transition and analytics in real-time or near real-time [9]. A typical surveillance camera with frame rate of 10 Hz wide area motion imagery (WAMI) sequence alone can generate over 250M of data per second (more than 900G per hour). The data can be significantly more substantial by scale for high frame rate and higher resolution videos [11]. It is shown in recent studies that surveillance application creates heavy workload on the communication networks and most of the data transferred is dominantly video. The delay and dependence on communication networks still hinder running-time interactions, although suggestions for novel delivery protocols with higher efficiency in mind are presented [17], [18]. Storage capacity is another problem that needs attention. Although many companies increased their capacity (typically by 50%) still a huge volume of streaming video is a burden to store. Usually, after weeks, they are removed to give space for new footage.




Edge computing extends the realm of information technology (IT) beyond the boundary of cloud computing paradigm by devolving various services (i.e., computation) at the edge of the network. The ubiquitously deployed networked cameras and smart mobile devices are leveraged to have edge computing with promising results to address the challenges in many delay-sensitive, mission-critical applications, such as real-time surveillance. The smart surveillance systems are an ideal fit to the edge-fog-cloud hierarchical architecture. It would be able to significantly improve many tasks, if more intelligence can be migrated to the edge. An example might be fast object detection and tracking. Inspired by the proliferation of machine learning algorithms, a lightweight Convolutional Neural Network (L-CNN) is introduced in this paper. It incurs less pre-processing overhead than other human object detection and classification algorithms. The proposed L-CNN algorithm is carefully tailored to answer the resource constrained environment of an edge device with decent performance.




In our experimental study, the L-CNN algorithm can process an average of 1.79 and up to 2.06 frames per second (FPS) on the selected edge device, a Raspberry PI 3 board. It meets the design goal considering the limited computing power and the requirement from the application. Intuitively, tracking a car in real-time requires much higher speed than tracking a pedestrian in real-time. Humans tend to walk slowly in comparison to a high frame rate of a camera. Therefore, the real-time human object detection task can be accomplished even if the detection algorithm is executed only twice per second. Notice that this human object detection is meant to detect any human objects newly appear in the frame because other detected objects are tracked with a Tracker algorithm and the objects that walk out are automatically deleted. Based on this rationale, an FPS around two is sufficient for real-time human object detection.




The major contributions of this work include:





1. 

Customized for real-time application, a lightweight Convolutional Neural Network algorithm is proposed, which enables human objects identification at the edge of the network in a real-time manner;




2. 

A prototype of the L-CNN algorithm has been implemented on a Raspberry PI node as the edge device and tested using real-world surveillance videos; and




3. 

An extensive experimental study has been conducted, which compares the L-CNN with the powerful SSD GoogleNet and two other well-known human detection algorithms, Harr-Cascade and HOG + SVM, the effectiveness and correctness of the L-CNN validate that L-CNN is a promising solution for applications like real-time smart surveillance.








The rest of this paper is structured as follows. In Section II the background of the closely related work is provided. The proposed lightweight CNN algorithm is introduced in Section III. Section IV reports the comparison study of the L-CNN and other algorithms using a Raspberry PI 3 model B device as the selected edge computing node. Finally, Section V concludes this paper with some discussions.






II Background Knowledge and Related Work



II-A Smart Surveillance as an Edge Service



Migrating functions to the network edge devices will minimize communication delays and message overhead. Also, the decision can be made on-site instantly [1], [2]. Nevertheless, video processing proves to be a huge computational burden for the edge device and the decision-making task should be outsourced to the fog or even cloud nodes for execution. If the fog node is responsible for decision-making, near real-time execution is achieved. In addition, fine tunning of the decision-making algorithm is also a resource hungry task that can be executed based on historical data in cloud or fog nodes. The most important step is the human detection as a miss detection will lead to false alarms.




Based on the assumptions such as the installed cameras often have a fixed angle or distance to the camera, many algorithms for human detection are introduced that perform well. Knowing the environment will help to choose more relevant images and better features to represent the objects of interest such that the classifiers are able to provide more accurate results. However, since training and operation are vary, they might not be the best choice under different circumstances of lightning conditions, camera angles or background textures. Because of the limitations on computation capabilities and 
  - rev_ev_6208c409b5d1ad3e8004fdc6 · wrk_de02666a52a110b9a37999b9 · parsed_390ba6cab387133ceb7a8046 [8000, 16000): storage constraints ideally, the human object detection should be as light as possible [16].






II-B Convolutional Neural Network



Due to the occlusion, illumination, and inconstant appearance, the task of human object detection may be more challenging than identifying a moving car or other pattern follower objects in the video frames. However, for tracking purposes it is vital for the detecting algorithm to give an accurate coordination of each human object in the frame.




More recent deep learning architectures such as GoogLeNet [15] and Microsoft ResNet [4] can classify up to a thousand objects that humans are among them. The authors could not find any deep learning network specially designed for detecting human objects in mind. However, in case of only human objects detection or classification, the same acceptable performance can be reached with a network architecture with much less same size filters.




Lightweight solutions are studied in recent years, aiming at faster performance with similar accuracy comparing to well-known deep learning networks. SqueezeNet can be considered as one example of this type of networks. The main idea as implied by the name, is to squeeze the network to take less memory while having the same performance as AlexNet [7]. This is achieved by a fire module in SqueezeNet which combines two sets of filters to reduce computational complexity. SqueezeNet begins with one layer of regular convolution and eight layers of fire module follows that. Finally, another regular convolutional layer comes before the classification network. Along using fewer filters, Iandola et.al., propose to break the computational paradigm and that is why authors use fire module based convolution instead of regular model.




The recently released MobileNet works on resource constrained devices [6]. It presents not only high memory efficiency, but also a very fast forward path. This is reached by a mathematically proven, convolutional model less computational burden while having fewer parameters. MobileNet produces results that are comparable to GoogleNet and ResNet [4], [5]. The basic idea of the MobileNet is separating regular convolution into two parts, the Depthwise convolutional layer and the Pointwise convolutional layer, to reduce the complexity and accelerate the speed. Due to its high performance, the MobileNet is selected as the base on which our L-CNN algorithm is developed.








III Lightweight CNN



Edge devices cannot afford the storage space for parameters and weight values of filters in regular deep neural networks. Even after the time consuming and computing intensive training are outsourced to the cloud or other powerful nodes, they still need a huge volume of RAM. For example, the most well-known ResNet has three architectures with 51, 101, or 201 layers respectively, which implies a huge number of parameters to be loaded into small devices’ memory.




In this work, the L-CNN is proposed to fit in the edge computing devices. The first step of the L-CNN is employing the Depthwise Separable Convolution  [14] to reduce the computational cost of the CNN itself, without much sacrificing the accuracy of the whole network. Also, the network is specialized for human detection to reduce the unnecessary huge filter numbers in each layer. Secondly, because the main goal here is to have the surveillance system that can protect humans, the light weighted architecture with the best performance is chosen. The accurate position of the pedestrian is needed to make decisions based on their movement. Thus, state of the art SSD architecture is fused to CNN architecture have fast and reliable results for object detection.




III-A Depthwise Separable Convolution



By splitting each regular convolution layer into two parts, depthwise separable convolution and pointwise separable convolution [14], it makes computational complexity more suitable for edge devices. The foundation of the L-CNN is based on these architectures.




Let’s begin with a conventional convolution that will receive an input as  F , with dimensionality of  D_{f}\times D_{f}  and also has  M  channels. It will map the input to  G  as the output, which has  N  channels and has dimensionality of  D_{g}\times D_{g} . Filter  K does this job. As calculated in Eq. 1 for a set of  N  filters, where each of them is  D_{k}\times D_{k}  and there are  M  channels considered for each the Computational Complexity can be shown as:







	
 CC_{Conventional}=D_{k}\times D_{k}\times M\times N\times D_{f}\times D_{f} 	
	
(1)	




 Refer to caption 
Figure 1: The conventional convolution and Depthwise separable convolution.


Figure 1 compares the depthwise separable convolution and the regular convolution. As shown in the figure, the depthwise separable convolution contains two pieces. First part is  M  channels of  D_{k}\times D_{k}\times 1  filters that will result in  M  outputs. This is called a depthwise convolution layer. In second part, filters are of size  N  channels of  1\times 1  filters and it is called a pointwise convolution layer.




where  \hat{K}  is considered as a depthwise convolutional filter, which has dimension of  D_{k}\times D_{k}\times M  and the  m_{th}  filter in  \hat{K}  is going to be applied on  m_{th}   F . Thus, the Computational Complexity of this approach is:







	
 CC_{Depth}=D_{k}\times D_{k}\times M\times D_{f}\times D_{f}+N\times M\times D_{f}\times D_{f} 	
	
(2)	





Reduction of calculation complexity based on Eq. 2 and Eq. 1, is by a factor calculated in Eq. 3 [6]. It proves that this approach can be beneficial if used in edge device.







	
 \frac{CC_{Conventional}}{CC_{Depth}}=\frac{1}{N}+\frac{1}{{D_{k}}^{2}} 	
	
(3)	







III-B The L-CNN Architecture



The proposed L-CNN network architecture has 26 layers considering depthwise and pointwise convolutions as separate layers, which does not count the final classifier, softmax, regression layers to give a bounding box around the detected object. A simple fully connected neural network classifier takes the prior probabilities of each window of objects, identifies the objects within the proposed window, and adds the label for output bounding boxes at the end of the network. Figure 2 depicts the network filter specifications for each layer.



 Refer to caption 
Figure 2: L-CNN network layers specification.


In this architecture, the pooling layer is added only one time in the final step of the convolutional layers, and downsizing happens with the help of striding parameter in filters. In the first convolutional layer of the L-CNN architecture a conventional convolution takes place, but in the rest of the network depthwise along with pointwise convolutions are used.






III-C Human Object Detection Methods



Region-CNN (R-CNN) receives an input frame and using feature maps created by convolutional layers makes proposals of where there is a possibility of existing an object [3]. This means that R-CNN runs the classifier based on each proposal and tests the probability of an object being present and if the probability is higher than a threshold, the proposal is going to be labeled and so R-CNN treats the network as a couple of separate parts. Using feature maps created, it extracts the bounding boxes and identifies the class of highest probability of objects corresponding to each bounding box. Another model based on R-CNN is the faster R-CNN that reduces the number of proposals and takes other measures to reduce detection time based on real-time application needs. The faster R-CNN performs about 200 times better than the original R-CNN [13]. However, this number depends on the CNN network used. Another method for super fast calculation is YOLO [12] which has lower accuracy and was not considered because of this flaw.




A method faster than R-CNN is the Single Shot Multi-Object Detector (SSD) [8] which was introduced in late 2016. Based on a unified framework for detection of a
  - rev_ev_e8e42bad7d9c1ca628dc805c · wrk_de02666a52a110b9a37999b9 · parsed_390ba6cab387133ceb7a8046 [16000, 24000): n object, SSD uses a single network. Hence it will not take the convolutional layers output and run classifier multiple times, it creates a single network that detects objects. SSD modifies the proposal generator to get class probability instead of the existence of an object in the proposal and also instead of having the classical sliding window and checking in each window for an object to report, in the beginning layers of convolutional filters, it will create a set of default bounding boxes over different aspect ratios. Then, with each feature map through convolutional layers, they will be scaled along the image itself. In the end, it will check for each object category presence based on the prior probabilities of the objects in the bounding box. Finally, it adjusts the bounding box to better fit the detection with linear regression [8]. The proposed L-CNN network uses feature maps from layers 17, 15, 13, 11 to create prior probability map.








IV Experimental Results



IV-A Experimental Setup



In this study, a Raspberry PI 3 Model B with ARMv7 1.2 GHz processor and 1 GB of RAM is used as an edge device of choice. Memory profiler is an application used for recording memory utilization when executing algorithms where SSD-GoogleNet and L-CNN have the same training databases. Averaging in 30 seconds Table I shows FPS performance of different algorithms. Other than the L-CNN in Table I, other CNNs need to be SSD to be compared here.






IV-B Results and Discussions






Algorithms	
FPS	
CPU(%)	
Memory(MB)	
FPR(%)	


Haar Cascaded	
1.82	
76.9	
111.6	
26.3	


HOG + SVM	
0.30	
93.0	
139.3	
14.5	


SSD GoogleNet	
0.39	
84.7	
320.4	
5.3	


L-CNN	
1.79	
75.7	
122.5	
6.6	



Table I: Performance in FPS, CPU, Memory Utility and Average False Positive Rate (FPR%).


In Table I, the fastest algorithm is the Haar Cascaded, the proposed L-CNN is the second and very close to the best. Table I also shows that Haar Cascaded is the best in terms of resource efficiency, and again the L-CNN is the second and very close. However, in terms of average false positive rate (FPR) L-CNN achieved a very decent performance (6.6%) that is much better than that of Harr Cascaded (26.3%). In fact, the L-CNN’s accuracy is comparable with SSD GoogleNet (5.3%), but the later features a much higher resource demanding and an extremely low speed (0.39 FPS). In contrast, the average speed of L-CNN is 1.79 FPS and a peak performance of 2.06 FPS is obtained. It is the highest and more than six times faster than the HOG+SVM algorithm (0.3 FPS), which is computationally heavy. Also, in Table I the memory used by different algorithms are shown as an average value in 30 seconds of run time. The GoogleNet needs more memory due to their huge number of filters and their architecture that needs to be loaded in memory at runtime. The reason that GoogleNet is not taking a huge memory in contrary to other reports is that this is an SSD based GoogleNet and images that are used for training have only 21 classes instead of usual one thousand classes. Obviously, with fewer classes, less memory is needed.




In calculation of these accuracy measures, real-life surveillance video is used. Because there is only one usage model, accuracy reported here may be higher than general purpose usage reported in other literatures.



 Refer to caption 
Figure 3: SSD-GoogleNet.

 Refer to caption 
Figure 4: L-CNN.


Figures 3 and 4 are the results of GoogleNet and L-CNN in processing a sample surveillance video. The video is resized as the input for the algorithms to  224\times 224  pixels and because the smaller image size is, the less computation resource requires, they can be compared to each other. It is worth mentioning that figures included in this paper are footage from an online open source video because surveillance videos are not allowed to be exposed to the public.




The high accuracy achieved by the CNNs are well presented in Figures 3 and 4. GoogleNet can detect almost all human objects with very low false positive rate of 5.3%, where performance of the proposed L-CNN is very close. It should be highlighted that while the L-CNN takes three times less memory, its performance is not dropped significantly. In addition, because of fewer number of filters in each layer, the L-CNN achieved a much faster speed than GoogleNet did.




Figure 5 focuses on the results of the L-CNN algorithm in case when the human objects of interest appear from different angles. It is harder for classifiers, because sometimes, as seen in Fig. 5, the human body is not shown completely in the frame. In the left-bottom subfigure, both two legs of the pedestrian are not visible. Many algorithms such as HOG+SVM either cannot identify human body presence, or by changing parameters very high false positive rate is incurred along with these type of detections. These experimental results verified that the L-CNN is very promising in handling these difficult situations, which were often undetectable.



 Refer to caption 
Figure 5: L-CNN: human object from variant angles and distances.


Table II compares different CNN architectures with the L-CNN algorithm. This test is performed on a desktop machine so that bigger networks such as VGG that is not an SSD object detection architecture can be loaded. It requires up to 20 times more memory space and justifies our presumption that huge networks are not suitable in edge devices. it should be noted that SqueezeNet is not an SSD compatible network, too. The advantage of L-CNN then can be seen in its faster and more accurate performance against MobileNet and SqueezeNet respectively.







Algorithms	
Memory (MB)	




VGG	
2459.8	


SSD GoogleNet	
320.4	


SqueezeNet	
145.3	


MobileNet	
172.2	


L-CNN	
139.5	



Table II: Memory utility of CNNs.






V Conclusions



In this paper, leveraging the Depthwise Separable Convolutional network, a lightweight CNN is introduced for human object detection at the edge. This model was trained using parts of ImageNet and VOC07 datasets which contains the coordination of the objects of interest. In the experimental test, L-CNN achieves a Maximum 2.03 and an Average 1.79 FPS, which is comparable with very fast Haar Cascaded algorithm and also has false positive rate of 6.6% . This verifies that the L-CNN is promising for smart surveillance tasks with decent accuracy and reasonable processing speed. Furthermore, through some more challenging experimental scenarios, it is shown that the L-CNN can handle complex situations where human objects are not completely in the frame.






References



      
[1]

N. Chen, Y. Chen, E. Blasch, H. Ling, Y. You, and X. Ye, “Enabling smart urban
surveillance at the edge,” in 2017 IEEE International Conference on
Smart Cloud (SmartCloud). IEEE, 2017,
pp. 109–119.



      
[2]

N. Chen, Y. Chen, S. Song, C.-T. Huang, and X. Ye, “Smart urban surveillance
using fog computing,” in Edge Computing (SEC), IEEE/ACM Symposium
on. IEEE, 2016, pp. 95–96.



      
[3]

R. Girshick, J. Donahue, T. Darrell, and J. Malik, “Rich feature hierarchies
for accurate object detection and semantic segmentation,” in
Proceedings of the IEEE conference on computer vision and pattern
recognition, 2014, pp. 580–587.



      
[4]

K. He, X. Zhang, S. Ren, and J. Sun, “Deep residual learning for image
recognition,” in Proceedings of the IEEE conference on computer vision
and pattern recognition, 2016, pp. 770–778.



      
[5]

——, “Identity mappings in deep residual networks,” in European
Conference on Computer Vision. Springer, 2016, pp. 630–645.



      
[6]

A. G. Howard, M. Zhu, B. Chen, D. Kalenichenko, W. Wang, T. Weyand,
M. Andreetto, and H. Adam, “Mobilenets: Efficient convolutional neural
networks for mobile vision applications,” arXiv preprint
arXiv:1704.04861, 2017.



      
[7]

F. N. Iandola, S. Han, M. W. Moskewicz, K. Ashraf, W. J. Dally, and K. Keutzer,
“Squeezenet: Alexnet-level accuracy with 50x fewer parameters and¡ 0
  - rev_ev_bb76f5fde549912a2caf242f · wrk_de02666a52a110b9a37999b9 · parsed_390ba6cab387133ceb7a8046 [24000, 26367): .5 mb
model size,” arXiv preprint arXiv:1602.07360, 2016.



      
[8]

W. Liu, D. Anguelov, D. Erhan, C. Szegedy, S. Reed, C.-Y. Fu, and A. C. Berg,
“Ssd: Single shot multibox detector,” in European conference on
computer vision. Springer, 2016, pp.
21–37.



      
[9]

O. Mendoza-Schrock, J. A. Patrick, and E. P. Blasch, “Video image registration
evaluation for a layered sensing environment,” in Aerospace &
Electronics Conference (NAECON), Proceedings of the IEEE 2009
National. IEEE, 2009, pp. 223–230.



      
[10]

U. Nations, “World urbanization prospects: The 2014 revision, highlights.
department of economic and social affairs,” Population Division,
United Nations, 2014.



      
[11]

R. Porter, A. M. Fraser, and D. Hush, “Wide-area motion imagery,” IEEE
Signal Processing Magazine, vol. 27, no. 5, pp. 56–65, 2010.



      
[12]

J. Redmon, S. Divvala, R. Girshick, and A. Farhadi, “You only look once:
Unified, real-time object detection,” in Proceedings of the IEEE
conference on computer vision and pattern recognition, 2016, pp. 779–788.



      
[13]

S. Ren, K. He, R. Girshick, and J. Sun, “Faster r-cnn: Towards real-time
object detection with region proposal networks,” IEEE transactions on
pattern analysis and machine intelligence, vol. 39, no. 6, pp. 1137–1149,
2017.



      
[14]

L. Sifre, “Rigid-motion scattering for image classification, 2014,” Ph.D.
dissertation, Ph. D. thesis, PSU.



      
[15]

C. Szegedy, W. Liu, Y. Jia, P. Sermanet, S. Reed, D. Anguelov, D. Erhan,
V. Vanhoucke, and A. Rabinovich, “Going deeper with convolutions,” in
Proceedings of the IEEE conference on computer vision and pattern
recognition, 2015, pp. 1–9.



      
[16]

R. Xu, S. Y. Nikouei, Y. Chen, S. Song, A. Polunchenko, C. Deng, and
T. Faughnan, “Real-time human object tracking for smart surveillance at the
edge,” in the IEEE International Conference on Communications (ICC),
Selected Areas in Communications Symposium Smart Cities Track. IEEE, 2018.



      
[17]

P. Zhao, W. Yu, X. Yang, D. Meng, and L. Wang, “Buffer data-driven adaptation
of mobile video streaming over heterogeneous wireless networks,” IEEE
Internet of Things Journal, 2017.



      
[18]

X. Zheng and Z. Cai, “Real-time big data delivery in wireless networks: a case
study on video delivery,” IEEE Transactions on Industrial
Informatics, 2017.



    




  - rev_ev_357557927c2fcc66e5f0bcb2 · wrk_db6f245bb782a83b67559136 · parsed_c071b2d67da294947f09fb99 [0, 8000):        Group-Shared Low-Rank Approximation for
        Mobile-Efficient Pointwise Convolutions in
                   Large-Kernel CNNs

            Hao Luo1, Yiting Yang1, Wenyi Zhao1, Man Jiang1, Zhijun Lin2,
       Ghulam Mohiuddin3, Ting Jiang4, Kunming Luo5, Zihao Zhang6, Qingsen Yan2,
                      Guoqing Wang7, Wei Dong1∗, Peng Wang7
            1College of Computer and Information Engineering, Xi’an University of Architecture and Technology
                           2Northwestern Polytechnical University 3Nanchang University
                           4China Mobile Chengdu Institute of Research and Development2026                             5Hong Kong University of Science and Technology
                                    6Institute of AI for Industries, Chinese Academy of Sciences
                                 7University of Electronic Science and Technology of ChinaAug
     Abstract                                                   matrices across channel groups within a layer and channel-
27  Large-kernel Convolutional Neural Networks (CNNs) de-     group-specific (low-parameter-cost) scalable diagonal ma-
        liver remarkable performance in vision tasks by signifi-      trices. This group-sharing design achieves significant pa-
       cantly expanding receptive fields, yet their quadratic pa-     rameter reduction. Extensive experiments demonstrate that
      rameter growth critically impedes storage-efficient edge      large-kernel CNNs (RepLKNet, ConvNeXt, SLaK) enhanced
      deployment. While existing efficient architectures adopt     with CGS strike an empirically favorable balance between
       parameter-efficient depthwise separable convolution back-     competitive performance and substantially reduced storage[cs.LG]  bones that leverage techniques like low-rank approximation      costs. Crucially, by alleviating storage constraints, reducing
      and weight sharing to compress depthwise convolutions, we    memory bandwidth pressure during loading, and minimiz-
       identify a critical oversight: pointwise convolutions dom-     ing model loading latency, CGS enables the feasible deploy-
       inate parameter volume (>87% in models like RepLKNet-    ment of pre-trained large-kernel CNN models on edge de-
       31B) and constitute the primary deployment bottleneck on      vices, thereby bridging the gap between high-performance
       resource-constrained edge devices. This results in prohibi-     vision models and practical edge deployment.
        tive storage costs and severe memory-loading constraints
      on resource-limited devices (e.g., smartphones with 4-12
                                      CCS Concepts     GB Random Access Memory (RAM)). To overcome this, we
      propose Channel Group-Shared (CGS) low-rank approxima-      • Computing methodologies →Neural networks.
        tion, a novel Singular Value Decomposition (SVD)-based
       parameter-sharing strategy. CGS constructs a structured
      low-rank paradigm isomorphic to SVD decomposition, com-   Keywords
       prising shared (high-parameter-cost) down/up-projection      Large-kernel  CNNs,  Pointwise  convolutions,  Channel
                                                                 group-shared low-rank approximation, Edge deployment,arXiv:2608.26069v2
                                                         Model compression, Computational efficiency

          * Wei Dong (dongwei156@xauat.edu.cn) is the corresponding author.

                                          ACM Reference Format:
                                                           Hao Luo1, Yiting Yang1, Wenyi Zhao1, Man Jiang1, Zhijun Lin2,,
                                                            Ghulam Mohiuddin3, Ting Jiang4, Kunming Luo5, Zihao Zhang6,
         This work is licensed under a Creative Commons Attribution 4.0 Interna-     Qingsen Yan2, Guoqing Wang7, Wei Dong1∗, Peng Wang7  . 2026.
         tional License.                                                   Group-Shared Low-Rank Approximation  for  Mobile-Efficient
       MobiCom ’26, Austin, TX, USA                                          Pointwise Convolutions in Large-Kernel CNNs. In The 32nd An-
     © 2026 Copyright held by the owner/author(s).                            nual International Conference on Mobile Computing and Networking
     ACM ISBN 979-8-4007-2505-0/26/10                                (MobiCom ’26), October 26–30, 2026, Austin, TX, USA. ACM, New
         https://doi.org/10.1145/3795866.3844469                                    York, NY, USA, 17 pages. https://doi.org/10.1145/3795866.3844469MobiCom ’26, October 26–30, 2026, Austin, TX, USA                                                                          Luo et al.

1  Introduction                                   and SLaK-B [35] architectures. This pronounced parameter
Large-kernel Convolutional Neural Networks (CNNs) have      concentration within later stages is characteristic of modern
recently emerged as a leading architecture for visual recog-     large-kernel CNNs. Surprisingly, despite its outsized impact,
nition tasks, owing to their ability to capture long-range     compressing pointwise convolutions in large-kernel CNNs
dependencies through  significantly expanded  receptive     remains largely unexplored; existing research focuses over-
fields [15, 35, 38]. The pursuit of expanding receptive fields     whelmingly on optimizing the depthwise convolution com-
has driven the development of large-kernel CNNs, which     ponent while leaving this high-cost operator unaddressed.
deliver remarkable performance in vision tasks such as      This greatly limits the process of deploying large-kernel
image classification [17, 61], object detection [11, 37, 61],   CNN models on edge devices.
and semantic segmentation [7, 51, 52, 55]. By leveraging
convolutional kernels significantly larger than traditional      100%                2.87%             4.46%             4.08%
3 × 3 filters (e.g., 7 × 7 to 51 × 51 [15, 35, 38]), these models       90%               10.04%            1.00%             6.51%                                                           80%
effectively capture long-range dependencies and contex-      70%
tual information, achieving State-of-the-Art (SOTA) results       60%
across a variety of applications. However, this performance       50%        87.09%            94.54%            89.41%                                                           40%
gain comes at a steep cost: the quadratic growth of param-      30%
eters within large kernels severely compromises storage       20%
efficiency. For instance, the number of parameters of a       10%
31 × 31 [15] kernel can reach approximately 100 times that       0%                                                                            RepLKNet-31B       ConvNeXt-B         SLaK-B
of a 3×3 kernel.                                                                                      Pointwise Convolution  Depthwise Convolution  Other Parameters
  To mitigate this issue, recent efficient large-kernel archi-
tectures (e.g., RepLKNet [15], ConvNeXt [38], SLaK [35])
                                                       Figure 1: Parameter distribution in large-kernel CNN
predominantly adopt parameter-efficient depthwise separa-
                                                     models: proportions from pointwise convolutions,
ble convolution [8, 23] as their backbone. This backbone in-
                                                    depthwise convolutions, and other components across
cludes two components: depthwise convolution and point-
                                                  RepLKNet-31B, ConvNeXt-B, and SLaK-B pre-trained
wise convolution. Depthwise convolution applies a single
                                                 models (where 𝐵denotes the Base variant of each ar-
filter per input channel to capture spatial feat
  - rev_ev_26a555c979a4ca5f2c8ee893 · wrk_db6f245bb782a83b67559136 · parsed_c071b2d67da294947f09fb99 [8000, 16000): ures, while
                                                              chitecture).
pointwise convolution (a 1 × 1 convolution) combines the
output channels through linear projection. Together, they
form the core of depthwise separable convolution, signifi-        Therefore, deploying large-kernel CNNs [15] on edge de-
cantly reducing computation and parameters compared to      vices [29, 44] poses significant challenges, particularly stor-
standard convolution.                                   age constraints arising from massive parameter counts
  Techniques like low-rank approximation [49, 64], weight     dominated by pointwise convolutions [24, 43] that ex-
sharing [4], and dilated convolution [57, 58] have been suc-     ceed device capacities and increase transmission overhead,
cessfully applied to compress parameters in the depthwise     and runtime memory limitations during model load-
convolution component, achieving manageable model sizes     ing where redundant parameters cause inefficient memory
for resource-constrained deployment. Yet, a critical bottle-     bandwidth utilization while risking peak overload that may
neck persists: pointwise convolutions now dominate the pa-      trigger system instability.
rameter volume of large-kernel CNN models, often account-      To  bridge  this  gap, we  propose  Channel  Group-
ing for over 87% of the total parameters, as shown in Fig. 1     Shared (CGS) low-rank approximation, a novel parame-
for the Base variants. This impedes the deployment of high-      ter compression strategy grounded in Singular Value De-
performance vision models on edge devices [29, 44] such as     composition (SVD) theory. Our key innovation lies in con-
smartphones and Internet of Things (IoT) terminals, a criti-     structing a structured low-rank approximation paradigm
cal step toward scalable and privacy-preserving artificial in-     that is isomorphic to the SVD factorized form. This para-
telligence. Furthermore, a layer-wise analysis of RepLKNet-    digm decomposes a pointwise convolution layer into two
31B (Fig. 2) reveals that this parameter imbalance persists     components: (1) High-parameter-cost down/up-projection
across all network stages, with pointwise convolutions con-     matrices (analogous to left/right-unitary matrices in SVD)
sistently dominating parameter allocation. Concurrently,      that are shared across multiple channel groups within the
Fig. 3 demonstrates that Stages 3 and 4 collectively account     same layer; (2) Low-parameter-cost group-specific scalable
for approximately 97% of total parameters in ImageNet-     diagonal matrices (analogous to singular value diagonal
1K [13] pre-trained RepLKNet-31B [15], ConvNeXt-B [38],     matrix in SVD) whose elements are uniquely learned per
                                                          channel group. By sharing the bulky projection matricesGroup-Shared Low-Rank Approximation                                           MobiCom ’26, October 26–30, 2026, Austin, TX, USA


                        1.91%                         Input                                                            3 × 3, C1         deploying high-performance large-kernel convolution pre-
   Pointwise            Convolution                                                                trained models on edge devices, bridging the gap between
   Depthwise             Convolution    42.68%                   Stem           3 × 3, C1, DW
                                55.41%                           SOTA model performance and real-world deployment con-   Other Parameters
                                                          1 × 1, C1, PW
                        1.27%                       Stage 1                             straints.
                                                          3 × 3, C1, DW        Our core contributions are fourfold:                          24.96%                    Transition 1
                                                         1 × 1, C2, PW
     BatchNorm                73.77%
                                                    Stage 2          3 × 3, C2, DW              • Through empirical investigation, we identify that
     1 × 1, PW
                                                                      12.74%     0.74%            pointwise convolutions consume over 87% of pa-
    K × K, DW       RepLK Block             Transition 2                           rameters in large-kernel CNNs, yet remain under-
     1 × 1, PW         ConvFFN                                                    Stage 3                              optimized. We thus propose an SVD-inspired CGS
                   RepLK Block                                       86.52%              low-rank approximation that decomposes them into

     BatchNorm                                                       Transition 3           1.85%    0.42%            shared basis projections and group-adaptive scaling,                     ConvFFN
     1 × 1, PW         ……                                                   significantly reducing parameters with lower capacity
        GELU      RepLK Block              Stage 4                                    loss.
     1 × 1, PW                                                              97.73%               • We establish a mathematically-deduced compression
                     ConvFFN
                                                  Output                          framework derived from the isomorphism of SVD fac-
                                                                            torization, providing geometric interpretability and
Figure  2: Parameter distribution across stages in                                                                         theoretical guarantees.
pre-trained RepLKNet-31B: pie charts quantify the                                                                              • Through extensive experiments on ImageNet-1K [13]
proportion of parameters from pointwise convolu-                                                                               classification, ADE20K [67] semantic segmentation,
tions, depthwise convolutions, and other components                                                          and COCO [33] object detection, we show CGS low-
within each stage.                                                              rank approximation reduces parameter by >81% with
                                                           <4.2% accuracy drop (e.g., CGS-B versus RepLKNet-
 100%                                                              31B, as detailed in Tab. 2), achieving an empirically ob-
 90%             27.38%            29.88%            28.41%                 served balance between storage and accuracy among
 80%
 70%                                                              the compared compression methods.
 60%                                                                        • In terms of deployment on edge devices, we achieve
 50%                                                              the successful deployment of large-kernel convolu-
 40%        69.60%            67.72%            68.88%                   tional pre-trained backbones on mobile platforms, 30%
 20%                                                      and furthermore, empirically validate  its effective-
                     2.27%             1.91%             2.09% 10%                                                                    ness.
                     0.75%             0.49%            0.62%  0%
         RepLKNet-31B       ConvNeXt-B         SLaK-B
                  Stage 1    Stage 2    Stage 3    Stage 4             2  Background and Motivation
                                                    2.1  Efficiency Challenges of Pointwise
Figure 3: Stage-wise parameter distribution across                                                Convolutions in Large-K
  - rev_ev_d4e2f7a5b8056d155c097b97 · wrk_db6f245bb782a83b67559136 · parsed_c071b2d67da294947f09fb99 [16000, 24000): ernel CNNs
Stages 1–4 in pre-trained RepLKNet-31B, ConvNeXt-
                                                  Modern large-kernel CNNs (such as RepLKNet [15], Con-B, and SLaK-B models: each bar quantifies the propor-
                                                   vNeXt [38], SLaK [35]) have attained remarkable break-tion of parameters from individual stages relative to
                                                          throughs in visual tasks like image classification [17, 61],the total model parameters.
                                                                 object detection [11, 37, 61], and semantic segmentation [7,
                                                                     51, 52, 55], achieved through employing large-sized convo-
across groups while retaining lightweight group-specific      lutional kernels ranging from 7 × 7 [38] to 51 × 51 [35]. By
scaling elements, CGS achieves dramatic parameter reduc-     expanding the receptive field, these architectures effectively
tion without structural degradation. This makes the com-     capture long-range dependencies, pushing the performance
pressed large-kernel CNN models feasible for deployment     boundaries of a series of visual tasks.
on resource-constrained edge devices such as smartphones       However, this architectural innovation also introduces
and IoT terminals. Specifically, the significant reduction in      significant storage efficiency challenges. Contrary to the
parameters directly alleviates the storage burden of edge    common assumption that depthwise convolution are the pri-
devices, allowing the model to fit into limited local storage.    mary driver of parameter growth, our analysis reveals that
Meanwhile, the streamlined parameter structure reduces     pointwise convolution constitute the dominant source of
the memory footprint during model loading and lowers      the overall parameter count. This highly skewed parame-
model loading latency. In this way, CGS paves the way for      ter distribution highlights a critical issue: while depthwiseMobiCom ’26, October 26–30, 2026, Austin, TX, USA                                                                          Luo et al.

convolution are effective at capturing long-range spatial de-    where U ∈ℝ𝑚×𝑚is the left singular matrix with orthogonal
pendencies, the matrix multiplications of pointwise convo-     columns (U⊤U = I𝑚); V ∈ℝ𝑛×𝑛is the right singular matrix
lution, operating on high channel dimensions, have become     with orthogonal columns (V⊤V = I𝑛); Σ ∈ℝ𝑚×𝑛is the sin-
the primary storage bottleneck, severely hindering model      gular value matrix with diagonal elements 𝜎1 ≥𝜎2 ≥⋯≥
deployment on resource-constrained edge devices.          𝜎𝑟> 0 (𝑟= rank(W)) and Σ𝑖𝑗= 0 for 𝑖≠𝑗.
2.2  Limitations of Existing Compression       A key property of this decomposition is its dimensional
                                                                 consistency. Any two matrices W𝑖, W𝑗∈ℝ𝑚×𝑛of the same    Methods                                                         dimensions decompose into factors of identical shapes:
Contemporary efficient architectures predominantly lever-
                                                W𝑖= U𝑖Σ𝑖V⊤𝑖,age depthwise separable convolution backbones to mitigate                                                                                                                                            (2)
parameter explosion. Current research focuses extensively               W𝑗= U𝑗Σ𝑗V⊤𝑗,
on depthwise convolution compression through techniques                                                    where U𝑖, U𝑗∈ℝ𝑚×𝑚and V𝑖, V𝑗∈ℝ𝑛×𝑛. Because the SVDincluding: (1) Kernel Factorization: SLaK [35] decom-                                                                   factors share the same dimensions, their parameters can be
poses oversized kernels (e.g., 51×51 →51×5+5×51) with dy-                                                               structured and shared efficiently. This dimensional match-
namic sparsity; (2) Parameter Sharing: PeLK [4] employs                                                             ing is the foundational insight for our compression frame-
a “focus-blur” mechanism with exponential scaling grids                                                        work.
for >90% parameter reduction; (3) Low-Rank Approxima-
tion: convolutional kernels are compressed through low-      3.1.2  Orthogonal Matrix Equivalence. Building on the or-
rank approximation using Truncated SVD [49, 64]; (4) Di-     thogonal properties of SVD factor matrices in the real do-
lated Convolutions: multi-scale context aggregation with-     main, we leverage a fundamental equivalence: any two or-
out kernel expansion [57, 58].                                thogonal matrices of identical dimensions can be expressed
  Despite these advances, a critical limitation persists: ex-     as linear transformations of one another through invert-
isting methods universally neglect pointwise convolution,      ible mappings [18, 47]. Formally, for orthogonal matrices
which dominates parameterization. This oversight creates      Morth𝑎, Morth𝑏  ∈  ℝ𝑚×𝑚, there exist invertible matrices
a paradoxical efficiency gap, where compressing depthwise      P, Q ∈ℝ𝑚×𝑚such that:
convolutions yields only marginal gains while pointwise
                                                                   Morth𝑎= PMorth𝑏Q.                    (3)operations remain prohibitively expensive for edge deploy-
ment. Specifically, (1) pointwise convolution parameters im-        This equivalence enables our group-sharing paradigm.
pose prohibitive storage demands; (2) memory loading re-     Consider 𝑘orthogonal matrices {U𝑔∈ℝ𝑚×𝑚}𝑘𝑔=1 with iden-
quirements during initialization exceed mobile bandwidth       tical dimensions. We express each through a shared base ma-
capacities; and (3) in large-kernel CNNs, the compression       trix Ushared ∈ℝ𝑚×𝑚and group-specific transformations:
of pointwise convolutions remains a bottleneck.                                                              U1 = P1UsharedQ1                                                      ⎧3  Methodology                                              U2 = P2UsharedQ2                                                                                                                                                                                            ,                  (4)
This section first provides a brief background on Singu-               ⎨                    ⋮
lar Value Decomposition (SVD) [32] and the equivalence               ⎩ U𝑘= P𝑘UsharedQ𝑘
properties of orthogonal matrices [18, 47]. Based on this     where P𝑔, Q𝑔∈ℝ𝑚×𝑚are invertible matrices unique to
foundation, we then introduce the Channel Group-Shared     group 𝑔.
(CGS) method for compressing pointwise convolutions by
constructing kernels as a composition of shared down/up-    3.2  Channel Group-Shared Low-Rank
projection matrices and channel-group-specific scalable        Approximation
diagonal matrices. Finally, we describe the deployment                                                   To implement this strategy in pointwise convolutions, we
pipeline  for  transferring cloud  pre-trained  lightweight                                                          adopt a channel grouping scheme. An automatic group
large-kernel convolutional foundation models to resource-                                                         count 𝑘auto is designed based on the output-to-input chan-constrained mobile devices for efficient execution.                                                                nel ratio. This design removes the need for manual tuning
                                                          while balancing model compression (reducing parameters)
3.1  Preliminary Knowledge                                                     and representational capacity, establishing it as the 
  - rev_ev_7b7df250783c13b0e587db4b · wrk_db6f245bb782a83b67559136 · parsed_c071b2d67da294947f09fb99 [24000, 32000): base-
3.1.1  Singular Value Decomposition Fundamentals. Singu-      line group number for subsequent experiments. Specifically,
lar Value Decomposition (SVD) [32] provides a complete fac-      𝑘auto is given by:
torization of any real-valued matrix W ∈ℝ𝑚×𝑛into orthog-
onal matrices and a diagonal matrix of singular values:                                                             if 𝐶in > 𝐶out                                                                                    𝑘auto = {𝐶in/𝐶out,                            ,            (5)         W = UΣV⊤,                        (1)                           𝐶out/𝐶in,  otherwiseGroup-Shared Low-Rank Approximation                                           MobiCom ’26, October 26–30, 2026, Austin, TX, USA


                                                              Base      Down-                                   Up-
                                    Pointwise convolutions                                       projection                                         projection
      BatchNorm

      1 × 1, PW                                                                                                      Scalable      Scalable     Scalable
                                                                                                                            diagonals     diagonals    diagonals
     K × K, DW                                                  Small               Down-            Up -
                                                                                                                                       projection              projection

      1 × 1, PW                              Concatenation

                                                                                                                                           Scalable
        Depthwise                                                                                                                  diagonals                                      Pointwise matrix
        convolutions                                                Large    Down-                                  Up-
                                                                                                                       projection                                        projection
                                                     Splitting along the
          Large                                 channel dimension
           kernels
                                                                                                       Scalable            Scalable     Scalable     Scalable                  Scalable
                               Channel     Channel     Channel     Channel                diagonals          diagonals    diagonals    diagonals                 diagonals
   Scalable                    group 1     group 2     group 3     group 4
   diagonals                                                                                SharedParameters                          UniqueParameters
                          Scalable         CGS underpinned
                          diagonals           by SVD
          Up-                                           Figure  5:  Experimentally  categorized  parameter-
             projection                                      sharing  strategies across three complexity  scales:
                                  Up-             Channel           (1) Base Configuration: assimilates outer invertible
      Down-                            projection        groups                        Down-                            matrices into shared parameter space; (2) Small Con-         projection
                                 projection                            figuration: employs complete matrix assimilation;
  Shared                          Unique                           (3) Large Configuration:  directly implements the
   parameters                         parameters                     theoretically  derived  formulation  with maximal
                                                   parameter retention.
Figure 4: Schematic of the CGS method. Pointwise con-
volution weights are partitioned into 𝑘auto submatri-
ces, each approximated by shared low-rank projec-        This identitical group partitioning scheme maintains ar-
tions and a group-specific diagonal. Depthwise con-      chitectural consistency with our pointwise convolution
volution weights are approximated per channel using     implementation. Unified dimensional factorization enables
shared projections and a channel-specific diagonal.       parameter sharing strategy across all channel groups, as
                                                 shown in Fig. 4.
                                                    Our derivation proceeds in two sequential steps:
where 𝐶in and 𝐶out represent the number of input/output
                                                                                   and W(𝐷)                                                                                                                          yields:channels.                                                                   (1) Application of Eq. (1) to W(𝑃)𝑖                                                                                                                                                                                                                                         𝑖
  The pointwise convolution weight matrix W(𝑃)  ∈
                                                                             W(⋅) = U(⋅)D(⋅)V⊤(⋅),                   (8)ℝ𝐶out×𝐶in is partitioned into 𝑘auto equal-sized group matrices                                                           𝑖
along the input channel dimension:
                                                         where W(⋅) generically represents either W(𝑃) or                                                                                                                                                                              𝑖                                                                              𝑖
         W(𝑃) = [W(𝑃) ∣W(𝑃) ∣⋯∣W(𝑃)     ,          (6)                         1       2            𝑘auto]                  W(𝐷) throughout the derivation.                                                                                                                                                              𝑖
                                                                              (2) Subsequent application of Eq. (3) to matrices U(⋅) andwhere each group matrix W(𝑃) ∈   ℝ𝐶out×𝐶out  for  𝑖 ∈                                                                   𝑖                                                                         V⊤(⋅) within Eq. (8) produces:{1, 2, … , 𝑘auto} when 𝐶in = 𝑘auto                                 ⋅𝐶out.
   Furthermore, our method is also applicable to depthwise
                                                                                                                                             (9)                                                                 W(⋅)                                                                                                                                                               𝑖                                               = P(⋅)𝑢W(⋅)shared_uQ(⋅)𝑢D(⋅)P(⋅)𝑣W(⋅)shared_vQ(⋅)𝑣.convolution. The depthwise convolution kernel W(𝐷) ∈
ℝ𝐾ℎ×𝐾𝑤×𝐶, where 𝐾ℎand 𝐾𝑤represent the height and width       To reduce the number of parameters, we let P and Q be
of the convolutional kernel respectively, is partitioned along     diagonal matrices D𝑃and D𝑄, respectively. Eq. (9) can be
the channel dimension into 𝐶group kernels:                    rewritten as:
                     ∣W(𝐷)                       ∣⋯∣W(𝐷)         W(𝐷) = [W(𝐷)                                                                     
  - rev_ev_2b85a3e503e71d41a7e010d9 · wrk_bc442bb57f0c6702b6c49e74 · abs_5918e59d4163c7e08577a71f [0, 1342): Depthwise separable convolution (DSC) has emerged as a crucial technique, especially for resource-constrained devices. In this paper, we propose a dual-engine for the DSC hardware accelerator, which enables the full utilization of depthwise convolution (DWC) and pointwise convolution (PWC) processing elements (PEs) in all DSC layers. To determine the optimal dataflow, data reuse, and configuration of the target architecture, we conduct a design space exploration using MobileNetV1 with the CIFAR10 dataset. In the architecture, we introduce an additional non-convolutional unit, which merges the dequantization, batch normalization (BN), ReLU, and quantization between DWC and PWC into a simple fixed-point multiplication and addition operation. This also reduces the intermediate data access between the DWC and PWC, enabling streaming operation and reducing latency. The proposed DSC dual-engine accelerator is implemented using the 22nm FDSOI technology from GlobalFoundries, occupying an area of 0.58 $mm^2$. After signoff, it can operate at 1 GHz at TT corner, achieving a peak energy efficiency of 13.43 TOPS/W with a throughput of 973.55 GOPS with 8-bit precision. The average energy efficiency of all DSC layers on MobileNetV1 is 11.13 TOPS/W, demonstrating substantial hardware efficiency improvements for DSC-based applications.
  - rev_ev_6ef9b88f00ae6fa92c79786f · wrk_35558ebca5adc69e102a344e · parsed_dd948ef9ef386510b24da8ab [0, 8000): 
PROM: Prioritize Reduction of Multiplications Over Lower Bit-Widths for Efficient CNNs



Lukas Meiner
††thanks: Corresponding Author. Email: firstname.lastname@bosch.com
Affiliation: Robert Bosch GmbH, Leonberg, Germany

Affiliation: Universität zu Lübeck, Lübeck, Germany

  
Jens Mehnert

Affiliation: Robert Bosch GmbH, Leonberg, Germany

  
Alexandru Paul Condurache

Affiliation: Robert Bosch GmbH, Leonberg, Germany

Affiliation: Universität zu Lübeck, Lübeck, Germany



Abstract

    
Convolutional neural networks (CNNs) are crucial for computer vision tasks on resource-constrained devices. Quantization effectively compresses these models, reducing storage size and energy cost.
However, in modern depthwise-separable architectures, the computational cost is distributed unevenly across its components, with pointwise operations being the most expensive. By applying a general quantization scheme to this imbalanced cost distribution, existing quantization approaches fail to fully exploit potential efficiency gains.
To this end, we introduce PROM, a straightforward approach for quantizing modern depthwise-separable convolutional networks by selectively using two distinct bit-widths. Specifically, pointwise convolutions are quantized to ternary weights, while the remaining modules use 8-bit weights, which is achieved through a simple quantization-aware training procedure. Additionally, by quantizing activations to 8-bit, our method transforms pointwise convolutions with ternary weights into int8 additions, which enjoy broad support across hardware platforms and effectively eliminates the need for expensive multiplications.
Applying PROM to MobileNetV2 reduces the model’s energy cost by more than an order of magnitude (23.9 \times ) and its storage size by 2.7 \times  compared to the float16 baseline while retaining similar classification performance on ImageNet. Our method advances the Pareto frontier for energy consumption vs. top-1 accuracy for quantized convolutional models on ImageNet.
PROM addresses the challenges of quantizing depthwise-separable convolutional networks to both ternary and 8-bit weights, offering a simple way to reduce energy cost and storage size.

  

††paperid: 5602

1 Introduction



While computer vision models have made remarkable progress in the last decade [He et al.(2016)He, Zhang, Ren, and Sun, Howard et al.(2017)Howard, Zhu, Chen, Kalenichenko, Wang, Weyand,
Andreetto, and Adam, Sandler et al.(2018)Sandler, Howard, Zhu, Zhmoginov, and
Chen, Tan and Le(2021)], their increasing computational cost raises concerns about energy consumption, environmental impact, and suitability for deployment on resource-constrained devices. This is particularly challenging for large-scale Transformer models [Dosovitskiy et al.(2021)Dosovitskiy, Beyer, Kolesnikov, Weissenborn,
Zhai, Unterthiner, Dehghani, Minderer, Heigold, Gelly, Uszkoreit, and
Houlsby, Touvron et al.(2021)Touvron, Cord, Douze, Massa, Sablayrolles, and
Jégou].
In contrast, convolutional neural networks (CNNs) remain widely used, especially in mobile environments, as they strike a balance between performance, resource requirements and training efficiency.




Figure 1: Comparison of quantized CNNs on ImageNet in terms of the trade-off between accuracy and energy consumption per forward pass in microjoules. The shape of a marker represents the underlying model architecture, while its color represents the quantization method used.


While modern depthwise-separable CNNs offer an excellent trade-off between accuracy and efficiency, even these lightweight models can still be taxing for devices with limited compute resources. In particular, their most expensive components, namely  1\times 1  pointwise convolutions, dominate both parameter count and energy consumption, yet remain in full precision by default. To mitigate this, quantization can reduce floating-point weights and activations to lower bit-width integer formats, reducing both model size and computational cost. Quantization to 8-bit often preserves accuracy almost fully [Park and Yoo(2020), Zhu et al.(2020a)Zhu, Gong, Yu, Liu, Wang, Li, Yang, and
Yan, Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha] and is widely supported and strongly optimized on general-purpose hardware [Intel(), ARM(), ARM()]. Dropping below 8-bit quantization quickly degrades task performance [Gong et al.(2019)Gong, Liu, Jiang, Li, Hu, Lin, Yu, and
Yan, Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha], and 4-bit or 2-bit schemes typically require multi-stage training procedures [Gong et al.(2019)Gong, Liu, Jiang, Li, Hu, Lin, Yu, and
Yan, Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha, Li et al.(2021)Li, Gong, Tan, Yang, Hu, Zhang, Yu, Wang, and
Gu, Park and Yoo(2020)] that progressively lower the bit-width, knowledge distillation [Hinton et al.(2015)Hinton, Vinyals, and Dean] from a real-valued teacher [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha, Li et al.(2021)Li, Gong, Tan, Yang, Hu, Zhang, Yu, Wang, and
Gu, Park and Yoo(2020)] or custom-built architectures [Rastegari et al.(2016)Rastegari, Ordonez, Redmon, and
Farhadi, Bethge et al.(2021)Bethge, Bartz, Yang, Chen, and
Meinel], and often lack native hardware support.




To address these issues and still push beyond int8 quantization, we introduce PROM, a simple and novel approach to quantize modern depthwise-separable CNN architectures to both ternary and 8-bit weights. We tailor our quantization scheme to the common block structure found in these models, employing ternary weights (or 1.58 bits, since  \log_{2}(3)\approx 1.58 ) for high-cost pointwise  1\times 1  convolutions and 8-bit weights for the relatively inexpensive depthwise convolutions. This mixed-precision recipe retains the hardware-friendliness of int8 computations, eliminates the expensive multiplications in the heaviest layers, and sidesteps the training complexity pitfalls of sub-8-bit approaches.




Our proposed method prioritizes ease-of-use in terms of training, architecture design and deployability, while maintaining strong performance. Experiments on the ImageNet benchmark dataset [Russakovsky et al.(2015)Russakovsky, Deng, Su, Krause, Satheesh, Ma,
Huang, Karpathy, Khosla, Bernstein, Berg, and
Fei-Fei] demonstrate that our PROM approach can generate a model that performs similarly to the floating-point model, while using 2.7 \times  less storage and 23.9 \times  less energy per forward pass. In a broader context, the models trained with our method form a new Pareto frontier for the trade-off between model accuracy and energy consumption per forward pass, while offering a more streamlined training process compared to other methods.




Our main contributions can be summarized as follows:


• 

We identify two characteristic features of the distribution of computational cost in depthwise-separable CNN architectures, and discuss how this negatively impacts the efficiency of existing quantization methods.




• 

Based on these findings, we introduce PROM, a simple and effective method for quantizing depthwise-separable convolution models to ternary and 8-bit weights, enabling the use of heavily-optimized int8 addition routines.




• 

Our method achieves a considerable 23.9 \times  reduction in the energy cost per forward pass of a MobileNetV2 architecture and reduces its storage size by 2.7 \times , while retaining the performance of the real-valued model.










2 Cost Analysis



Depthwise-separable convolutions [Chollet(2017), Howard et al.(2017)Howard, Zhu, Chen, Kalenichenko, Wang, Weyand,
Andreetto, and Adam] were introduced as a parameter-efficient and computationally inexpensive alternative to dense convolutions with larger kernel sizes. Their basic structure is now used in most popular CNN architectures [Howard et al.(2017)Howard, Zhu, Chen, Kalenichenko, Wang, Weyand,
Andreetto, and Adam, Sandler et al.(2018)Sandler, Howard, Zhu, 
  - rev_ev_c94ff597779da43039a5f99b · wrk_35558ebca5adc69e102a344e · parsed_dd948ef9ef386510b24da8ab [8000, 16000): Zhmoginov, and
Chen, Radosavovic et al.(2020)Radosavovic, Kosaraju, Girshick, He, and
Dollár, Xie et al.(2017)Xie, Girshick, Dollár, Tu, and
He] and consists of three major parts, as visualized in Figure 4a: 1) A pointwise convolution, functioning as an up-projection into a higher-dimensional latent space, 2) a depthwise convolution, extracting information independently from each channel using a  3\times 3  kernel, and 3) another pointwise convolution which projects the latent dimension into a lower output dimension.
Architectures like RegNet [Radosavovic et al.(2020)Radosavovic, Kosaraju, Girshick, He, and
Dollár] or ResNeXt [Xie et al.(2017)Xie, Girshick, Dollár, Tu, and
He] employ a similar structure, but use group sizes larger than one in their depthwise convolution blocks.




Figure 2: The distribution of energy cost per forward pass for different model architectures. Pointwise convolutions dominate the energy consumption, while depthwise convolutions and the linear layer require very little energy.


Figure 3: The energy consumption per inference pass of a MobileNetV2 model, quantized to different bit-widths (int8, int4, int2 and our proposed method), with the float16 model as a baseline for comparison. We visualize the cost of additions separately from the cost of multiplications. We find that multiplications consume the most energy by far, which is especially notable for the int8, int4 and int2 models.


Cost is Shifted Towards Pointwise Convolutions. For all of these models, the cost between different operations is not evenly distributed. Taking the MobileNetV2 model as an example, the depthwise convolutions only account for 1.9% of the model’s parameters and 9.5% of the energy required during the forward pass, while all pointwise convolutions make up 61.2% of the model’s parameters and 90.0% of its energy cost, excluding elementwise operations such as BatchNorm [Ioffe and Szegedy(2015)]. The remaining cost is mainly attributed to the fully connected linear layer. This observation is visualized in Figure 2, where RegNet and ResNeXt models show similar distributions.




Cost is Shifted Towards Multiplication Operations. While it is no surprise that multiplications are more expensive to run on hardware than additions [Horowitz(2014), Zhang et al.(2022)Zhang, Zhang, and Lew], the extent to which the cost of multiplications exceeds the cost of additions, especially for models quantized to integer weights, is notable. In particular, for a MobileNetV2 architecture quantized to int2, multiplications in a forward pass consume 9.5 \times  more energy than all additions combined.




Impact on Quantization Efficiency.
The above analysis indicates that the bulk of a depthwise-separable model’s cost lies in multiplications from pointwise convolutions. Hence, quantizing every convolution module to the same bit-width imposes a disproportionately strong restriction on the expressivity of groupwise convolution’s weights in relation to the energy cost savings.
Therefore, it can be more beneficial to reduce the number of multiplications in a network compared to reducing its bit-width, as depicted in Figure 3. In fact, taking a MobileNetV2 model which is quantized to int8 format and ”removing” multiplications from pointwise convolutions would lead to a larger efficiency gain than quantizing the entire network to 2-bit.




To alleviate this issue, we propose to heavily quantize the costly pointwise projections of the model to ternary weights and allow other parts to remain at a higher bit-width, namely 8-bit. Firstly, this acknowledges the distribution shift of cost towards pointwise convolutions and reserves model capacity in places where it is cheap. Secondly, it enables us to eliminate all multiplications from pointwise convolution modules, as multiplication with ternary weights  \{-1,0,1\}  reduces to a sum of input channels.






3 Method



In this section, we introduce the quantization scheme used by PROM and its specific application to the typical block structure used in depthwise-separable networks. Additionally, we outline the training process of our proposed method.




3.1 Quantization Scheme






(a) Vanilla depthwise-separable block structure.



(b) Our quantized block structure.



Figure 4: Comparison between a regular depthwise-separable block structure and our quantized version. We quantize pointwise convolutions to ternary weights using channel-wise absmean quantization. Depthwise convolutions are quantized to 8-bit integers using channel-wise absmax quantization. This allows for accurate computations using a higher bit-width in between the efficient ternary convolutions.


The quantization functions used in our proposed mixed quantization scheme are derived from the BitNet b1.58 [Ma et al.(2024a)Ma, Wang, Ma, Wang, Wang, Huang, Dong,
Wang, Xue, and Wei] language model, as they have demonstrated strong results while being simple to use. In particular, we employ channel-wise ternary absmean quantization for all pointwise convolutions, channel-wise 8-bit absmax quantization for all other convolutions and the linear layer, and tensor-wise 8-bit absmax quantization for the activations.




Pointwise Convolutions. Let  W\in\mathbb{R}^{C_{out}\times C_{in}\times K\times K}  be the weight matrix of a pointwise convolution layer, where  C_{out}  and  C_{in}  are the output and input channel dimensions, respectively. Since the kernel size  K=1 , we can omit the added dimensions and write  W\in\mathbb{R}^{C_{out}\times C_{in}} . To quantize the layer to ternary weights, we first compute the mean absolute value per output channel as a scale factor:




	
 \alpha_{i}=\frac{1}{C_{in}}\sum_{j=1}^{C_{in}}|W_{i,j}|,\quad\alpha\in\mathbb{R}^{C_{out}}. 	
	
(1)	


Using this scale, we generate the quantized weights  \hat{W}\in\{-1,0,1\}^{C_{out}\times C_{in}}  by rounding and clamping:




	
 \text{RoundClip}(x,a,b)=\max(a,\,\min(b,\,\text{round}(x))), 	
	
(2)	





	
 \hat{W}_{i}=\text{RoundClip}\!\left(\frac{W_{i}}{\alpha_{i}+\epsilon},-1,1\right), 	
	
(3)	


where we use  \epsilon=10^{-5}  to avoid division by zero.
During the quantization-aware model training, the layer’s forward pass is computed by dequantizing each output channel  \hat{W}_{i}  through multiplying it with  \alpha_{i}  before convolving with the input to ensure proper gradient calculation. At inference time, the input is directly convolved with the ternary weights  \hat{W} , reducing the convolution to a sum of input values, and scaled by  \alpha  afterwards.




Depthwise Convolutions and Linear Layer. Depthwise convolution layers can be represented by a learned weight matrix  W\in\mathbb{R}^{C_{out}\times C_{in}\times K\times K}  with kernel size  K>1 . We compute the channel-wise scale as the absmax of their weights:




	
 \beta_{i}=\max_{j,k,l}|W_{i,j,k,l}|,\quad\beta\in\mathbb{R}^{C_{out}} 	
	
(4)	


and quantize the weights to 8-bit precision:




	
 \hat{W}_{i,j,k,l}=\text{RoundClip}\!\left(\frac{W_{i,j,k,l}}{\beta_{i}+\epsilon},-128,127\right). 	
	
(5)	


The same quantization scheme is applied to the model’s linear layer, where we determine the absmax of the weight values across all input channels.




Activations.
To keep computational cost low during inference, we choose tensor-wise quantization for the activations of the model and use the same absmax scheme as before. For a given input  X\in\mathbb{R}^{B\times C_{in}\times H\times W}  to a layer, where  B  is the batch size and  H  and  W  are the inputs height and width, respectively, we determine the quantization scale factor per batch element instead of per channel:




	
 \gamma_{i}=\max_{j,k,l}|X_{i,j,k,l}|,\quad\gamma\in\mathbb{R}^{B} 	
	
(6)	


and quantize the activations to 8-bit:




	
 \hat{X}_{i,j,k,l}=\text{RoundClip}\!\left(\frac{X_{i,j,k,l}}{\gamma_{i}+\epsilon},-128,127\right). 	
	
(7)	







3.2 Training Process and Adaptations



To train a model with our proposed quantization scheme, we use standard 
  - rev_ev_e9863921ebae2615ccef4bae · wrk_35558ebca5adc69e102a344e · parsed_dd948ef9ef386510b24da8ab [16000, 24000): quantization-aware training techniques and closely follow the training routine of the vanilla model as found in the TorchVision [TorchVision maintainers and
contributors(2016)] training recipe. During training, the model’s underlying weights remain in 32-bit floating-point precision and can be updated using standard gradient descent. They are quantized and dequantized on the fly and can later be converted to fixed quantized weights for efficient inference.




To propagate gradients through the round function, we follow common practice and employ the straight-through estimator (STE) [Hubara et al.(2016)Hubara, Courbariaux, Soudry, El-Yaniv, and
Bengio]. This allows us to use standard optimization algorithms such as stochastic gradient descent (SGD).




As a baseline, we train the vanilla MobileNetV2 [Sandler et al.(2018)Sandler, Howard, Zhu, Zhmoginov, and
Chen], RegNetX [Radosavovic et al.(2020)Radosavovic, Kosaraju, Girshick, He, and
Dollár] and ResNeXt [Xie et al.(2017)Xie, Girshick, Dollár, Tu, and
He] models using the hyperparameters presented in their respective TorchVision recipe.
For the quantized models, we use the same hyperparameter choices and only make one modification: We replace the learning rate scheduler by a cosine decay strategy, which lowers the learning rate close to zero towards the end of training. This has been found to aid convergence of models using binary or ternary quantization [Wang et al.(2023)Wang, Ma, Dong, Huang, Wang, Ma, Yang, Wang, Wu, and
Wei, Zhang et al.(2023)Zhang, Garg, Cao, Lew, Ghorbani, Zhang, and
Firat, Ma et al.(2024a)Ma, Wang, Ma, Wang, Wang, Huang, Dong,
Wang, Xue, and Wei, Zhu et al.(2024)Zhu, Zhang, Sifferman, Sheaves, Wang, Richmond, Zhou,
and Eshraghian].




For the MobileNetV2 and RegNetX architectures, we employ two additional modifications that increase the quantized model’s performance. Firstly, we set the weight decay to zero halfway through the training process to aid convergence. Its use in the training of ternary weights differs from that in full-precision training, with non-zero weight decay values encouraging fluctuation in the ternary weights [Ma et al.(2024b)Ma, Wang, Ma, Wang, Wang, Huang, Dong,
Wang, Xue, and Wei].
Secondly, we replace all ReLU6 or ReLU activations in these two architectures with PReLU [Redfern et al.(2021)Redfern, Zhu, and Newquist, Martinez et al.(2020)Martinez, Yang, Bulat, and
Tzimiropoulos, Guo et al.(2023)Guo, Bethge, Guo, Meinel, and Yang, Zhang et al.(2022)Zhang, Zhang, and Lew, Liu et al.(2020)Liu, Shen, Savvides, and Cheng]. This is a simple and computationally inexpensive way to restore some of the expressivity of the model which is lost in the quantization process.
A detailed component ablation of these choices is found in Section 5.6.








4 Evaluating Model Efficiency



We evaluate our proposed quantization scheme against related methods in terms of energy consumption, model size, and hardware support.
Energy consumption is a key indicator of usability in battery-powered devices and strongly correlates with different inference cost metrics [Zhang et al.(2022)Zhang, Zhang, and Lew]. Lower memory consumption ensures broad applicability and positively affects load times of the model on resource-constrained and mobile devices, reducing computational overhead. Lastly, hardware support for quantization operations is essential for the usability and reproducibility of a method. By evaluating our approach in these areas, we aim to provide a comprehensive assessment of its impact and applicability to real-world scenarios.




Energy.
Throughout the paper, we follow prior work [Zhang et al.(2022)Zhang, Zhang, and Lew, Guo et al.(2023)Guo, Bethge, Guo, Meinel, and Yang] and estimate the total energy cost for an inference pass of a model using operation-level energy consumption measurement tables provided in [Horowitz(2014), Zhang et al.(2022)Zhang, Zhang, and Lew]. They give an overview of the energy consumption of ADD and MUL operations for float32, float16, int32 and int8 data types on  45\text{\,}\mathrm{nm}  and  7\text{\,}\mathrm{nm}  process nodes, measured in femtojoules ( \mathrm{fJ} ). By determining the exact number of operations for each data type, we can estimate the overall energy requirement of a model.




As energy measurements can vary drastically between different hardware (CPUs, GPUs or specialized accelerators) and their respective instruction sets, using a common reference [Horowitz(2014), Zhang et al.(2022)Zhang, Zhang, and Lew] ensures a fair comparison between different quantization approaches. By convention, we omit data transfer overhead in the energy analysis. However, since memory transfer typically scales proportionately with a reduction in model size, our PROM approach likely stands to gain efficiency in comparison to the baseline if we factor in memory-access costs, measured in  \text{\,}\mathrm{J}  per 32-bit read operation.




To be able to compare to int4 and int2 quantization methods as well, we make the assumption that the energy cost halves when going from int8 to int4, and from int4 to int2 computations, similar to [Zhang et al.(2022)Zhang, Zhang, and Lew]. By ignoring the real-world cost overhead of packing and unpacking int2 or int4 operands into larger registers found in commodity hardware, this assumption underestimates the energy use of sub-8-bit methods. Consequently, the advantage of PROM over these approaches with respect to energy savings is a conservative estimate and likely improves in real-world scenarios.




We follow prior work [Zhang et al.(2022)Zhang, Zhang, and Lew, Guo et al.(2023)Guo, Bethge, Guo, Meinel, and Yang, Bethge et al.(2021)Bethge, Bartz, Yang, Chen, and
Meinel, Liu et al.(2020)Liu, Shen, Savvides, and Cheng, Liu et al.(2018)Liu, Wu, Luo, Yang, Liu, and Cheng] and do not include cheap elementwise operations, such as batch normalization [Ioffe and Szegedy(2015)], in the energy calculation for a fair comparison across methods.




Memory.
We report a model’s storage size in megabytes ( \mathrm{MB} ). For other works, we either use their reported storage size if available, or compute it based on the bit-widths for each component. If floating-point values are used, we assume that the same accuracy could be achieved by using float16 instead of float32 formats, similar to [Zhang et al.(2022)Zhang, Zhang, and Lew].




Hardware Support.
We discuss the availability of operations required to run different quantization schemes on commodity hardware. While methods relying on int8 computations are readily supported on modern CPUs and GPUs, lower bit-widths are harder to use without specific accelerator chips.
Similarly, mixed-precision approaches [Chen et al.(2021)Chen, Wang, and Cheng, Chauhan et al.(2023)Chauhan, Tiwari, and N R, Yang and Jin(2021), Wang et al.(2020)Wang, Liu, Lin, Lin, and Han] that learn an independent bit-width for each module in the network complicate hardware deployment, as they do not rely on a fixed quantization format across layers.
In contrast, PROM uses precisely ternary weights for pointwise convolutions and 8-bit weights for depthwise convolutions as well as linear layers, simplifying the hardware instructions required for running inference with a model.






5 Experiments



In this section, we extensively evaluate our method and provide a comparison to related work based on results on the standard ImageNet ILSVRC 2012 benchmark [Russakovsky et al.(2015)Russakovsky, Deng, Su, Krause, Satheesh, Ma,
Huang, Karpathy, Khosla, Bernstein, Berg, and
Fei-Fei] for image classification. We follow common practice and report our results on the validation set of ImageNet. All of our models are implemented in PyTorch [Paszke et al.(2019)Paszke, Gross, Massa, Lerer, Bradbury, Chanan,
Killeen, Lin, Gimelshein, Antiga, Desmaison, Köpf, Yang, DeVito, Raison,
Tejani, Chilamkurthy, Steiner, Fang, Bai, and Chintala] and trained as described in Section 3.2.
Additionally, we include pseudocode
  - rev_ev_6e158890fc0c89140975e4f6 · wrk_35558ebca5adc69e102a344e · parsed_dd948ef9ef386510b24da8ab [24000, 32000):  for our implementation in the Supplementary Material (see Figures 10-12).
For the MobileNetV2 architecture [Sandler et al.(2018)Sandler, Howard, Zhu, Zhmoginov, and
Chen], we train a suite of models by altering the width multiplier setting, ranging from 0.75 \times  to 2.0 \times . This setting adjusts the width of each module by the given factor. Similarly, we train RegNetX [Radosavovic et al.(2020)Radosavovic, Kosaraju, Girshick, He, and
Dollár] and ResNeXt [Xie et al.(2017)Xie, Girshick, Dollár, Tu, and
He] models with varying depths, allowing us to observe the scaling properties of our method.




5.1 Results on ImageNet






(a) Top-1 Accuracy vs.  7\text{\,}\mathrm{nm}  Inference Energy.



(b) Top-1 Accuracy vs. Model Storage Size.



Figure 5: Accuracy-resource trade-off for models quantized with PROM compared to a float16 baseline MobileNetV2 architecture. Each curve shows Top-1 accuracy as we sweep the width multiplier (denoted in gray) for the model from 0.75 \times  (float16 models) or 1.0  \times  (PROM models) to 2.0 \times . The labels above each arrow denote the factor by which PROM reduces (a) energy consumption or (b) storage size relative to the float16 baseline.


We present an overview of our results in comparison to related methods in Tables 1, 2 and 3 for the MobileNetV2, RegNetX and ResNeXt models, respectively. We compare results in terms of top-1 accuracy on ImageNet, model size in megabytes and energy consumption on  45\text{\,}\mathrm{nm}  and  7\text{\,}\mathrm{nm}  process nodes in microjoules. The energy consumption of our quantized models in comparison to other methods is visualized in Figure 1.




Table 1: Comparison of results for MobileNetV2 models on the ImageNet benchmark. ”W/A” denotes the bit-widths used for model weights and activations, respectively.
The results are categorized by similar accuracy. The best result per category is marked bold, the second best is underlined.



Method	
Model	
W/A	
 


Top-1

(%)
	
 


Size

( \mathrm{MB} )
	
Energy ( \mathrm{\SIUnitSymbolMicro J} )	


 45\text{\,}\mathrm{nm} 	
 7\text{\,}\mathrm{nm} 	


Baseline	
0.75 \times MobileNetV2	
16/16	
69.15	
5.27	
308.7	
102.6	


1.0 \times MobileNetV2	
16/16	
71.78	
7.01	
445.4	
148.1	


1.25 \times MobileNetV2	
16/16	
73.37	
10.10	
733.0	
242.8	


1.5 \times MobileNetV2	
16/16	
74.18	
13.72	
1000.4	
332.9	


1.75 \times MobileNetV2	
16/16	
74.48	
17.84	
1326.7	
441.5	


2.0 \times MobileNetV2	
16/16	
74.66	
22.52	
1694.5	
564.1	


BASQ [Kim et al.(2022)Kim, Park, and Yoo]	
1.0 \times MobileNetV2	
2/2	
64.71	
0.94	
17.3	
6.0	


PROM	
0.75 \times MobileNetV2	
(1.58/8)/8	
64.53	
1.70	
11.3	
3.3	


PROM	
1.0 \times MobileNetV2	
(1.58/8)/8	
68.45	
1.95	
15.2	
4.3	


GradScale [Sun et al.(2020)Sun, Wang, Chen, Ni, Agrawal, Cui, Venkataramani,
El Maghraoui, Srinivasan, and Gopalakrishnan]	
1.0 \times MobileNetV2	
4/4	
69.77	
1.80	
34.4	
11.7	


PROFIT [Park and Yoo(2020)]	
1.0 \times MobileNetV2	
4/4	
71.56	
1.80	
34.4	
11.7	


BASQ [Kim et al.(2022)Kim, Park, and Yoo]	
1.0 \times MobileNetV2	
4/4	
71.98	
1.80	
34.4	
11.7	


PROM	
1.25 \times MobileNetV2	
(1.58/8)/8	
71.58	
2.60	
24.5	
6.2	


PROM	
1.5 \times MobileNetV2	
(1.58/8)/8	
73.17	
3.31	
29.5	
8.1	


PROFIT [Park and Yoo(2020)]	
1.0 \times MobileNetV2	
8/8	
72.35	
3.54	
68.7	
23.1	


PROM	
1.5 \times MobileNetV2	
(1.58/8)/8	
73.17	
3.31	
29.5	
8.1	


PROM	
1.75 \times MobileNetV2	
(1.58/8)/8	
74.24	
4.10	
37.5	
10.1	


PROM	
2.0 \times MobileNetV2	
(1.58/8)/8	
74.81	
4.96	
46.4	
12.4	






Table 2: Comparison of results for RegNet models on the ImageNet benchmark. ”W/A” denotes the bit-widths used for model weights and activations, respectively.
The results are categorized by similar accuracy. The best result per category is marked bold, the second best is underlined.



Method	
Model	
W/A	
 


Top-1

(%)
	
 


Size

( \mathrm{MB} )
	
Energy ( \mathrm{\SIUnitSymbolMicro J} )	


 45\text{\,}\mathrm{nm} 	
 7\text{\,}\mathrm{nm} 	


Baseline	
RegNetX-400MF	
16/16	
72.69	
10.99	
650.4	
215.8	


RegNetX-800MF	
16/16	
75.27	
14.52	
1308.8	
434.7	


RegNetX-1.6GF	
16/16	
76.90	
18.38	
2563.9	
850.8	


LSQ [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha]	
ResNet18	
2/2	
67.60	
2.94	
97.2	
34.0	


DSQ [Gong et al.(2019)Gong, Liu, Jiang, Li, Hu, Lin, Yu, and
Yan]	
ResNet18	
4/4	
69.56	
10.18	
193.3	
66.2	


BRECQ [Li et al.(2021)Li, Gong, Tan, Yang, Hu, Zhang, Yu, Wang, and
Gu]	
ResNet18	
4/4	
69.90	
5.81	
193.3	
66.2	


PROM	
RegNetX-400MF	
(1.58/8)/8	
68.68	
2.40	
33.3	
10.2	


PROFIT [Park and Yoo(2020)]	
MobileNetV1	
8/8	
70.16	
4.25	
130.5	
43.7	


LSQ [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha]	
ResNet18	
8/8	
71.10	
11.69	
386.6	
131.1	


LSQ [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha]	
ResNet18	
4/4	
71.20	
5.85	
193.3	
66.2	


LSQ [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha]	
ResNet34	
2/2	
71.60	
5.48	
199.6	
69.7	


PROM	
RegNetX-800MF	
(1.58/8)/8	
71.96	
3.01	
57.7	
17.3	


DSQ [Gong et al.(2019)Gong, Liu, Jiang, Li, Hu, Lin, Yu, and
Yan]	
ResNet34	
4/4	
72.76	
15.24	
396.8	
135.8	


LSQ [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha]	
ResNet50	
2/2	
73.70	
6.48	
278.9	
96.7	


PROM	
RegNetX-1.6GF	
(1.58/8)/8	
73.91	
4.15	
131.1	
40.3	






Table 3: Comparison of results for ResNeXt models on the ImageNet benchmark. ”W/A” denotes the bit-widths used for model weights and activations, respectively.
The results are categorized by similar accuracy. The best result per category is marked bold, the second best is underlined.



Method	
Model	
W/A	
 


Top-1

(%)
	
 


Size

( \mathrm{MB} )
	
Energy ( \mathrm{\SIUnitSymbolMicro J} )	


 45\text{\,}\mathrm{nm} 	
 7\text{\,}\mathrm{nm} 	


Baseline	
ResNeXt-50(32 \times 4d)	
16/16	
77.42	
50.04	
7520.0	
2504.3	


ResNeXt-101(32 \times 8d)	
16/16	
79.18	
177.56	
25567.5	
8504.9	


LSQ [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha]	
ResNet34	
8/8	
74.10	
21.81	
793.5	
269.2	


LSQ [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha]	
ResNet34	
4/4	
74.10	
10.92	
396.8	
135.8	


BRECQ [Li et al.(2021)Li, Gong, Tan, Yang, Hu, Zhang, Yu, Wang, and
Gu]	
ResNet50	
4/4	
75.05	
12.85	
553.6	
188.4	


LSQ [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha]	
ResNet50	
4/4	
76.70	
12.85	
553.6	
188.4	


PROM	
ResNeXt-50(32 \times 4d)	
(1.58/8)/8	
76.71	
8.97	
195.1	
51.0	


LSQ [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha]	
ResNet50	
8/8	
76.80	
25.60	
1107.3	
372.6	


PROM	
ResNeXt-101(32 \times 8d)	
(1.58/8)/8	
78.21	
32.09	
878.8	
249.6	






By scaling the quantized model’s width (MobileNetV2) and depth (RegNetX and ResNeXt), we achieve accurate and highly efficient models for varying storage size and energy budgets. For example, we can reduce the energy consumption of a 1.0 \times MobileNetV2 model by a factor of up to 34.4 \times , and the required memory to store it by 3.6 \times . To nearly match the accuracy of the floating-point 1.0 \times MobileNetV2, our 1.25 \times -scaled model requires 2.7 \times  less storage and 23.9 \times  less energy per forward pass, as depicted in Figure 5. Interestingly, our largest model surpasses the floating-point baseline model’s accuracy by 3.03 percentage points, while using 1.4 \times  less storage and 11.9 \times  less energy on  7\text{\,}\mathrm{nm}  architectures.




We observe that our method scales well with the model’s width or depth. Strong quantization in the form of ternary weights for pointwise convolutions heavily restricts the function approximation properties of the model. This issue can be alleviated by providing it with more weights to tune, increasing its representational power.
We also note that the 2.0 \times -scaled MobileNetV2 exhibits a much greater amount of ternary weights equal to zero after training when compared to the 1.0 \times  model, as illustrated in
Figure 7 of the Supplementary Ma
  - rev_ev_f96df7c017d73e708aa0f30a · wrk_35558ebca5adc69e102a344e · parsed_dd948ef9ef386510b24da8ab [32000, 40000): terial.
We hypothesize that this indicates an automatic allocation of model capacity during training, essentially ”pruning” filters in unimportant layers. As weights which are equal to zero do not need to be computed in the forward pass, the energy expense can be reduced even further on suitable hardware.




Table 4: Comparison of our method with approaches that learn a ”Mixed” bit-width assignment per module. ”W/A” denotes the bit-widths used for model weights and activations, respectively. The best result per category is marked bold, the second best is underlined.



Method	
Model	
W/A	
 


Top-1

(%)
	
 


Size

( \mathrm{MB} )
	
Energy ( \mathrm{\SIUnitSymbolMicro J} )	


 45\text{\,}\mathrm{nm} 	
 7\text{\,}\mathrm{nm} 	


HAQ [Wang et al.(2020)Wang, Liu, Lin, Lin, and Han]	
1.0 \times MobileNetV2	
Mixed	
70.9	
3.03	
55.9	
18.8	


[Chen et al.(2021)Chen, Wang, and Cheng]	
1.0 \times MobileNetV2	
Mixed	
71.2	
1.06	
31.6	
10.6	


FracBits [Yang and Jin(2021)]	
1.0 \times MobileNetV2	
Mixed	
71.9	
2.30	
28.9	
9.7	


PROM	
1.25 \times MobileNetV2	
(1.58/8)/8	
71.6	
2.60	
24.5	
6.2	


PROM	
1.5 \times MobileNetV2	
(1.58/8)/8	
73.2	
3.31	
29.5	
8.1	






We also compare our method to recent mixed-precision approaches [Chen et al.(2021)Chen, Wang, and Cheng, Chauhan et al.(2023)Chauhan, Tiwari, and N R, Yang and Jin(2021), Wang et al.(2020)Wang, Liu, Lin, Lin, and Han] that actively learn the bit-width per module in Table 4. The results demonstrate that our principled approach provides a more effective path to model efficiency. For example, our PROM-1.25 \times MobileNetV2 achieves comparable accuracy to the best-performing learned mixed-precision method, while using 36% less energy on a  7\text{\,}\mathrm{nm}  architecture. Moreover, our PROM-1.5 \times MobileNetV2 model surpasses all related methods in accuracy while still maintaining superior energy efficiency. This demonstrates that our fixed, hardware-friendly scheme with ternary weights for costly pointwise convolutions and 8-bit weights for all other layers is a more practical and effective strategy for resource-constrained inference than complex, learned bit-width assignments.






5.2 Energy Evaluation



As visualized in Figure 1, our method improves the Pareto frontier in the trade-off between top-1 accuracy and inference energy cost for CNN models on ImageNet. In particular, PROM outperforms other methods for quantizing a MobileNetV2 to lower bit-widths.




Our method achieves best-in-category energy efficiency on  45\text{\,}\mathrm{nm}  and  7\text{\,}\mathrm{nm}  architectures while offering similar or better performance than prior work, as demonstrated in Tables 1, 2 and 3. This makes our method well-suited for deployment on battery-powered or resource-constrained devices. Additionally, note that the energy consumption of a model strongly correlates with the ACE metric introduced in [Zhang et al.(2022)Zhang, Zhang, and Lew], which measures a network’s total inference cost on hardware.






5.3 Memory Evaluation



For the MobileNetV2, RegNetX and ResNeXt architectures, PROM is able to reduce a model’s storage size for a given parameter budget by a factor of up to 3.6 \times , 4.8 \times  and 5.6 \times , respectively.
Since our method relies on using both ternary weights and 8-bit weights, the models trained with PROM naturally require less storage than 8-bit models on the same architecture. In general, we observe that the use of ternary weights in the pointwise convolutions, which make up the majority of model parameters in all tested architectures, allow us to keep a competitively low memory requirement.




We also find that 4-bit and 2-bit MobileNetV2 models require less storage size than our models, but use more energy per inference pass on both  45\text{\,}\mathrm{nm}  and  7\text{\,}\mathrm{nm}  architectures. For example, a 2-bit MobileNetV2 trained with BASQ [Kim et al.(2022)Kim, Park, and Yoo] uses only 55.3% as much space as our PROM 0.75 \times MobileNetV2, but requires 81.8% more energy on  7\text{\,}\mathrm{nm}  chips for near identical top-1 performance on ImageNet. Hence, there is a trade-off between storage size and energy efficiency, with our proposed method favoring energy-efficient inference over model storage size.






5.4 Comparison to Binary Neural Networks



The concept of low bit-width quantization for convolutional architectures naturally extends to binary networks [Rastegari et al.(2016)Rastegari, Ordonez, Redmon, and
Farhadi, Hubara et al.(2016)Hubara, Courbariaux, Soudry, El-Yaniv, and
Bengio]. Instead of relying on integer addition and multiplication routines, binary networks transform all floating-point operations into logical XNOR and POPCOUNT (counting the number of
ones in a bit-string) commands by quantizing both weights and activations into binary tensors.




We note that neither the authors of these methods [Redfern et al.(2021)Redfern, Zhu, and Newquist, Guo et al.(2023)Guo, Bethge, Guo, Meinel, and Yang, Bethge et al.(2021)Bethge, Bartz, Yang, Chen, and
Meinel, Zhang et al.(2022)Zhang, Zhang, and Lew, Liu et al.(2020)Liu, Shen, Savvides, and Cheng, Martinez et al.(2020)Martinez, Yang, Bulat, and
Tzimiropoulos, Rastegari et al.(2016)Rastegari, Ordonez, Redmon, and
Farhadi] nor the cost overviews in [Horowitz(2014), Zhang et al.(2022)Zhang, Zhang, and Lew] provide energy measurements for binary operations.
Since the energy cost of binary methods cannot be estimated by assuming the use of bit-packing and higher bit-width integer ADD and MUL routines (as we do for int4 and int2 models), we cannot give a fair evaluation to these methods in terms of energy efficiency. Therefore, we limit our comparison with binary networks to model size and architecture design.




Figure 6: Comparison with binary models in the trade-off between task performance and model size.


In terms of the trade-off between model size and top-1 accuracy, we analyze the performance of our method in contrast to binary CNNs in Figure 6.
Interestingly, our PROM scheme outperforms most binary models, requiring less model storage space for the same task performance, despite binary methods utilizing 1-bit weights. We attribute this observation to the fact that all tested binary methods use custom model architectures, which might not be as optimized as MobileNetV2 or ResNeXt. This could also be undesirable for commercial use-cases, where optimizations for existing and well-tested models may be preferred.






5.5 Hardware Support



As quantization is mostly used to decrease the cost of running a model on a given hardware in terms of memory and energy requirements, hardware support for the proposed quantization operations is essential. Most modern CPU and GPU architectures include highly optimized instructions for int8 operations such as addition and multiplication, rendering our proposed method efficient and widely applicable across a variety of hardware.




For models employing 2-bit [Gong et al.(2019)Gong, Liu, Jiang, Li, Hu, Lin, Yu, and
Yan, Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha] or 4-bit [Gong et al.(2019)Gong, Liu, Jiang, Li, Hu, Lin, Yu, and
Yan, Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha, Li et al.(2021)Li, Gong, Tan, Yang, Hu, Zhang, Yu, Wang, and
Gu, Park and Yoo(2020)] quantization, an efficient implementation is not straight-forward due to a lack of native hardware support, such as in the popular ARMv8 [ARM()], ARM NEON [ARM()] or modern Intel [Intel()] instruction sets. While specialized hardware could allow these models to run efficiently, general-purpose hardware often lacks optimizations for operations below int8 [Won et al.(2022)Won, Si, Son, Ham, and Lee]. This could lead to complicated memory access patterns, as weights need to be packed and unpacked into larger data types, decreasing the model’s efficiency. However, when the hardware support for int4 and int2 operations improves, further reducing the bit-w
  - rev_ev_e87c2d97e64e14de5a6cfb84 · wrk_35558ebca5adc69e102a344e · parsed_dd948ef9ef386510b24da8ab [40000, 48000): idth of the non-ternary components in the network is an interesting direction for future research.




In contrast to other quantization methods, binary networks [Redfern et al.(2021)Redfern, Zhu, and Newquist, Guo et al.(2023)Guo, Bethge, Guo, Meinel, and Yang, Bethge et al.(2021)Bethge, Bartz, Yang, Chen, and
Meinel, Zhang et al.(2022)Zhang, Zhang, and Lew, Liu et al.(2020)Liu, Shen, Savvides, and Cheng, Martinez et al.(2020)Martinez, Yang, Bulat, and
Tzimiropoulos, Rastegari et al.(2016)Rastegari, Ordonez, Redmon, and
Farhadi] rely on logic instructions, performing convolution through bitwise XNOR and POPCOUNT operations. While these instructions can be implemented to a high degree of efficiency, e.g., on FPGAs, most general purpose hardware does not natively support XNOR operations [Ferrarini et al.(2022)Ferrarini, Milford, McDonald-Maier, and
Ehsan, Zhu et al.(2020b)Zhu, Duong, and Liu], in which case they must be simulated through a combination of XOR and NOT. Furthermore, the POPCOUNT operation often takes multiple clock cycles to execute [Fog(2022)] and needs to be chunked for larger register sizes. While the theoretical efficiency gains for binary networks are promising, their practical implementation remains complicated. In contrast, our proposed method relies heavily on efficient int8 addition, which takes only one clock cycle on most modern hardware and benefits massively from large AVX2 or AVX-512 registers, performing up to 64 int8-additions in one clock cycle.






5.6 Ablation Study



Table 5: Component ablation study for our proposed method. ”DW Conv Bit-Width” denotes the bit-width used in depthwise convolutions throughout the model. Similarly, we denote the choice of per-tensor or per-channel quantization for pointwise convolutions as ”PW Conv Quantization” 



Ablation Settings	
Top-1 Accuracy (%)	




 


DW Conv Bit-Width



	


 


Cosine Decay Scheduler



	


 


Weight Decay Reset



	


 


PReLU Activations



	


 


PW Conv Quantization



	


 


1.0 \times MobileNetV2



	


 


RegNetX-400MF



	


 


ResNeXt-50(32 \times 4d)



	


1.58	
✗	
✗	
✗	
Per-Tensor	
53.11 

 \pm 0.54


	
64.66 

 \pm 0.75


	
74.68 

 \pm 0.11


	


8	
✗	
✗	
✗	
Per-Tensor	
60.37 

 \pm 0.39


	
67.12 

 \pm 0.17


	
76.22 

 \pm 0.13


	


8	
✓	
✗	
✗	
Per-Tensor	
62.83 

 \pm 1.24


	
66.09 

 \pm 0.29


	
76.57 

 \pm 0.15


	


8	
✓	
✓	
✗	
Per-Tensor	
66.88 

 \pm 0.30


	
67.12 

 \pm 0.53


	
75.71 

 \pm 0.04


	


8	
✓	
✓	
✓	
Per-Tensor	
68.28 

 \pm 0.09


	
68.20 

 \pm 0.48


	
72.82 

 \pm 0.24


	


8	
✓	
✓	
✓	
Per-Channel	
68.30 

 \pm 0.21


	
68.28 

 \pm 0.47


	
72.85 

 \pm 0.28


	






We evaluate the influence of design choices in PROM by conducting an ablation study in Table 5. For each setting, we perform three runs using different random seeds, and report the mean resulting accuracies as well as their standard deviation.




We summarize our findings as follows: The usage of a mixed quantization scheme, employing ternary weights for pointwise convolutions and 8-bit weights for depthwise convolutions, is recommended for every architecture, as it offers a comparatively cheap way to increase task performance, both in terms of energy cost and model size. Using a cosine decay learning rate scheduler further improves the quantized model’s performance, except for the tested RegNetX variant, which already uses a cosine decay scheduler with linear warmup in its vanilla setting. Resetting the weight decay halfway through training or replacing all ReLU or ReLU6 activations with PReLU are architecture-dependent choices, which require experimentation with the given model. Lastly, quantizing the pointwise convolutions on a per-channel basis rather than per-tensor only offers marginal improvements, which could be explained by variance.








6 Related Work



Quantizing Weights and Activations to Integers.
A common approach to model compression is integer quantization, which converts 32-bit or 16-bit floating-point weights and activations to lower bit-widths. While 8-bit quantization is widely adpoted for its strong performance and hardware support [Park and Yoo(2020), Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha, Zhu et al.(2020a)Zhu, Gong, Yu, Liu, Wang, Li, Yang, and
Yan], more aggressive 4-bit or 2-bit schemes often suffer from the reduced model capacity and training instabilities [Park and Yoo(2020), Zhu et al.(2020a)Zhu, Gong, Yu, Liu, Wang, Li, Yang, and
Yan, Gong et al.(2019)Gong, Liu, Jiang, Li, Hu, Lin, Yu, and
Yan]. Various techniques have been proposed to mitigate this, including learnable gradient scaling [Esser et al.(2020)Esser, McKinstry, Bablani, Appuswamy, and
Modha], post-training second-order error analysis [Li et al.(2021)Li, Gong, Tan, Yang, Hu, Zhang, Yu, Wang, and
Gu], multi-stage training [Gong et al.(2019)Gong, Liu, Jiang, Li, Hu, Lin, Yu, and
Yan] and selective layer freezing [Park and Yoo(2020)].
Another line of work is learned mixed-precision quantization [Chen et al.(2021)Chen, Wang, and Cheng, Chauhan et al.(2023)Chauhan, Tiwari, and N R, Yang and Jin(2021), Wang et al.(2020)Wang, Liu, Lin, Lin, and Han], aiming to optimize the bit-widths used in every layer. However, this complicates deployment on general-purpose hardware, as it typically produces a highly fragmented mix of bit-widths.
Recently, binary and ternary quantization methods have demonstrated the ability to eliminate expensive multiplications by reducing the forward pass of a module to simple additions [Wang et al.(2023)Wang, Ma, Dong, Huang, Wang, Ma, Yang, Wang, Wu, and
Wei, Ma et al.(2024a)Ma, Wang, Ma, Wang, Wang, Huang, Dong,
Wang, Xue, and Wei, Zhu et al.(2024)Zhu, Zhang, Sifferman, Sheaves, Wang, Richmond, Zhou,
and Eshraghian]. This principle has enabled efficient large language models like BitNet [Wang et al.(2023)Wang, Ma, Dong, Huang, Wang, Ma, Yang, Wang, Wu, and
Wei] and BitNet b1.58 [Ma et al.(2024a)Ma, Wang, Ma, Wang, Wang, Huang, Dong,
Wang, Xue, and Wei] and has been extended to remove all matrix multiplications from Transformer [Vaswani et al.(2017)Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez,
Kaiser, and Polosukhin] attention mechanisms [Zhu et al.(2024)Zhu, Zhang, Sifferman, Sheaves, Wang, Richmond, Zhou,
and Eshraghian].




Binary Networks with Logical Operations.
Binary neural networks [Rastegari et al.(2016)Rastegari, Ordonez, Redmon, and
Farhadi, Hubara et al.(2016)Hubara, Courbariaux, Soudry, El-Yaniv, and
Bengio, Redfern et al.(2021)Redfern, Zhu, and Newquist, Guo et al.(2023)Guo, Bethge, Guo, Meinel, and Yang, Zhang et al.(2022)Zhang, Zhang, and Lew, Liu et al.(2020)Liu, Shen, Savvides, and Cheng, Bethge et al.(2021)Bethge, Bartz, Yang, Chen, and
Meinel, Martinez et al.(2020)Martinez, Yang, Bulat, and
Tzimiropoulos] rely on transforming floating-point operations in a network into logical XNOR and POPCOUNT commands by quantizing both weights and activations into binary tensors. XNOR-Net [Rastegari et al.(2016)Rastegari, Ordonez, Redmon, and
Farhadi] and BNNs [Hubara et al.(2016)Hubara, Courbariaux, Soudry, El-Yaniv, and
Bengio] pioneered the concept of binary CNNs with binary activations and demonstrated their feasibility, but suffered from severe accuracy degradation compared to the floating-point baseline. Plenty of works improved upon this scheme by employing specific training schemes [Liu et al.(2018)Liu, Wu, Luo, Yang, Liu, and Cheng, Zhang et al.(2022)Zhang, Zhang, and Lew], using knowledge distillation from a real-valued teacher model [Liu et al.(2020)Liu, Shen, Savvides, and Cheng, Martinez et al.(2020)Martinez, Yang, Bulat, and
Tzimiropoulos], introducing custom block structures or using entirely new model architectures [Redfern et al.(2021)Redfern, Zhu, and Newquist, Bethge et al.(2021)Bethge, Bartz, Yang, Chen, and
Meinel, Zhang et al.(2022)Zhang, Zhang, and Lew, Guo et al.(2023)Guo, Bethge, Guo, Meinel, and Yang]. While recent works make considerable progress in closing 

### NP-5 · 评审所需材料不足，尚不能作出新颖性判断

提出移动语义分割方案 Mobile DeepLabv3，通过简化 DeepLabv3 构建适用于移动设备的语义分割模型。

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

- NP-1：比较证据不足，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：比较证据不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-3：文献比较评审预算已耗尽，尚不能作出新颖性判断。
- NP-3：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-4：比较证据不足，尚不能作出新颖性判断。
- NP-4：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-5：评审所需材料不足，尚不能作出新颖性判断。
- NP-5：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_fad22f464ed3c28dad88bdf1: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_1bb3759ec12cd7e2c4acffe0: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_0b8e93960dec1f84c3981ef3: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_ab01db572084d6daba838225: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_0259e2176439f7a8a97fbdc9: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_3aa5da7790443e23d6b05f0b: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_5b529fd1481acfdcf423bbd2: retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 2：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 2：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 2：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded
- NP-1：已记录检索执行：arxiv 成功 2 次、失败 1 次、未执行 0 项。存在检索执行失败；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 1 次、失败 1 次、未执行 0 项。存在检索执行失败；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-3：已记录检索执行：arxiv 成功 6 次、失败 1 次、未执行 0 项。存在检索执行失败；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-4：已记录检索执行：arxiv 成功 3 次、失败 2 次、未执行 0 项、部分成功 1 次。存在检索执行失败；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-5：已记录检索执行：arxiv 成功 0 次、失败 1 次、未执行 0 项。存在检索执行失败，且未获得可供核验的绑定材料；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- 部分单卡核验已保存，但查新点汇总未完成；局部核验不能替代最终裁定。
- NP-1 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.
- NP-2 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.
- NP-3 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.
- NP-4 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.
- NP-5 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

- card_fad22f464ed3c28dad88bdf1：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_1bb3759ec12cd7e2c4acffe0：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_0b8e93960dec1f84c3981ef3：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_ab01db572084d6daba838225：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_0259e2176439f7a8a97fbdc9：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_3aa5da7790443e23d6b05f0b：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_5b529fd1481acfdcf423bbd2：retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 2：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 2：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 2：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded

### 检索到的文献

- CHS-Net: A Deep learning approach for hierarchical segmentation of COVID-19 infected CT images：[https://arxiv.org/pdf/2012.07079](https://arxiv.org/pdf/2012.07079)
- Real-Time Human Detection as an Edge Service Enabled by a Lightweight CNN：[https://arxiv.org/pdf/1805.00330](https://arxiv.org/pdf/1805.00330)
- Pelee: A Real-Time Object Detection System on Mobile Devices：[https://arxiv.org/pdf/1804.06882](https://arxiv.org/pdf/1804.06882)
- Low-Rank Learning by Design: the Role of Network Architecture and Activation Linearity in Gradient Rank Collapse：[https://arxiv.org/pdf/2402.06751](https://arxiv.org/pdf/2402.06751)
- A note on Linear Bottleneck networks and their Transition to Multilinearity：[https://arxiv.org/pdf/2206.15058](https://arxiv.org/pdf/2206.15058)
- Adversarial Examples in Multi-Layer Random ReLU Networks：[https://arxiv.org/pdf/2106.12611](https://arxiv.org/pdf/2106.12611)
- A Lightweight Structure Aimed to Utilize Spatial Correlation for Sparse-View CT Reconstruction：[https://arxiv.org/pdf/2101.07613](https://arxiv.org/pdf/2101.07613)
- Rethinking Bottleneck Structure for Efficient Mobile Network Design：[https://arxiv.org/pdf/2007.02269](https://arxiv.org/pdf/2007.02269)
- FaSTExt: Fast and Small Text Extractor：[https://arxiv.org/pdf/1908.08994](https://arxiv.org/pdf/1908.08994)
- MobileNetV2: Inverted Residuals and Linear Bottlenecks：[https://arxiv.org/pdf/1801.04381](https://arxiv.org/pdf/1801.04381)
- How far can we go without convolution: Improving fully-connected networks：[https://arxiv.org/pdf/1511.02580](https://arxiv.org/pdf/1511.02580)
- OnDev-LCT: On-Device Lightweight Convolutional Transformers towards federated learning：[https://arxiv.org/pdf/2401.11652](https://arxiv.org/pdf/2401.11652)
- MobileTL: On-device Transfer Learning with Inverted Residual Blocks：[https://arxiv.org/pdf/2212.03246](https://arxiv.org/pdf/2212.03246)
- A Two-Stage Efficient 3-D CNN Framework for EEG Based Emotion Recognition：[https://arxiv.org/pdf/2208.00883](https://arxiv.org/pdf/2208.00883)
- Memory Efficient 3D U-Net with Reversible Mobile Inverted Bottlenecks for Brain Tumor Segmentation：[https://arxiv.org/pdf/2104.09648](https://arxiv.org/pdf/2104.09648)
- AsymmNet: Towards ultralight convolution neural networks using asymmetrical bottlenecks：[https://arxiv.org/pdf/2104.07770](https://arxiv.org/pdf/2104.07770)
- Accelerating Suffix Jailbreak attacks with Prefix-Shared KV-cache：[https://arxiv.org/pdf/2603.13420](https://arxiv.org/pdf/2603.13420)
- FlashSVD: Memory-Efficient Inference with Streaming for Low-Rank Models：[https://arxiv.org/pdf/2508.01506](https://arxiv.org/pdf/2508.01506)
- FluidML: Fast and Memory Efficient Inference Optimization：[https://arxiv.org/pdf/2411.09242](https://arxiv.org/pdf/2411.09242)
- Group-Shared Low-Rank Approximation for Mobile-Efficient Pointwise Convolutions in Large-Kernel CNNs：[https://arxiv.org/pdf/2608.26069](https://arxiv.org/pdf/2608.26069)
- CNNs in the Air via Reconfigurable Intelligent Surfaces：[https://arxiv.org/pdf/2510.25389](https://arxiv.org/pdf/2510.25389)
- PROM: Prioritize Reduction of Multiplications Over Lower Bit-Widths for Efficient CNNs：[https://arxiv.org/pdf/2505.03254](https://arxiv.org/pdf/2505.03254)
- EDEA: Efficient Dual-Engine Accelerator for Depthwise Separable Convolution with Direct Data Transfer：[https://arxiv.org/pdf/2503.11707](https://arxiv.org/pdf/2503.11707)
- Dense Pruning of Pointwise Convolutions in the Frequency Domain：[https://arxiv.org/pdf/2109.07707](https://arxiv.org/pdf/2109.07707)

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
| 任务读取、构建及补正审计 | research-runs/NP-3/T-R2-SEMANTIC-1/attempt-2.json | [查看文件](<../research-runs/NP-3/T-R2-SEMANTIC-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-4/T-1/attempt-1.json | [查看文件](<../research-runs/NP-4/T-1/attempt-1.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-4/T-R2-SEMANTIC-1/attempt-2.json | [查看文件](<../research-runs/NP-4/T-R2-SEMANTIC-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-5/T-1/attempt-1.json | [查看文件](<../research-runs/NP-5/T-1/attempt-1.json>) |

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
