# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Attention U-Net: Learning Where to Look for the Pancreas |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T07:15:43+00:00 |
| 材料所属时间 | 2026-11-30T06:53:58+00:00 至 2026-11-30T07:15:43+00:00 |
| 查新范围 | 论文相关技术领域 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# Attention U-Net: Learning Where to Look for the Pancreas
Ozan Oktay<sup>1,5</sup>, Jo Schlemper<sup>1</sup>, Loic Le Folgoc<sup>1</sup>, Matthew Lee<sup>4</sup>, Mattias Heinrich<sup>3</sup>, Kazunari Misawa<sup>2</sup>, Kensaku Mori<sup>2</sup>, Steven McDonagh<sup>1</sup>, Nils Y Hammerla<sup>5</sup>, Bernhard Kainz<sup>1</sup>, Ben Glocker<sup>1</sup>, and Daniel Rueckert<sup>1</sup>
<sup>1</sup>Biomedical Image Analysis Group, Imperial College London, London, UK <sup>2</sup>Dept. of Media Science, Nagoya University & Aichi Cancer Center, JP <sup>3</sup>Medical Informatics, University of Luebeck, DE, <sup>4</sup>HeartFlow, California, USA <sup>5</sup>Babylon Health, London, UK
## Abstract
We propose a novel attention gate (AG) model for medical imaging that automatically learns to focus on target structures of varying shapes and sizes. Models trained with AGs implicitly learn to suppress irrelevant regions in an input image while highlighting salient features useful for a specific task. This enables us to eliminate the necessity of using explicit external tissue/organ localisation modules of cascaded convolutional neural networks (CNNs). AGs can be easily integrated into stand

---

## 二、项目科学技术要点

- 提出面向稠密预测的网格化注意力门控机制，使注意力系数针对局部图像区域生成，而非依据全局特征向量进行自适应池化。
- 提出以粗尺度上下文门控信号引导注意力门，结合输入特征与上下文信息生成注意力系数，并对输入特征图逐元素加权，以抑制无关背景响应、突出任务相关区域。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s07-r1-budget420 |
| 输入来源 | mineru |
| 页数 | 10 |
| 参考文献数量 | 39 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出面向稠密预测的网格化注意力门控机制，使注意力系数针对局部图像区域生成，而非依据全局特征向量进行自适应池化。 | We propose grid-based gating for dense prediction, generating attention coefficients specific to local image regions rather than using adaptive pooling based on a global feature vector. |
| NP-2 | 提出以粗尺度上下文门控信号引导注意力门，结合输入特征与上下文信息生成注意力系数，并对输入特征图逐元素加权，以抑制无关背景响应、突出任务相关区域。 | We propose attention gates guided by coarse-scale contextual gating signals, combining input features and contextual information to generate attention coefficients that element-wise weight input feature maps, suppressing irrelevant background responses and highlighting task-relevant regions. |

最终落盘查新点：2 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

---

## 四、查新范围要求

检索范围围绕各查新点的中英文表述及技术特征展开。

---

## 五、文献检索范围及检索策略

### 5.1 文献检索来源

- 未记录实际检索来源

### 5.2 检索词

- 未提供关键词

### 5.3 检索式

- **NP-1**
  - `(all:"spatial attention" OR all:"grid attention" OR all:"spatial gating") AND (all:"dense prediction" OR all:"semantic segmentation")`（arxiv；部分成功）
  - `(all:"convolutional attention" OR all:"attention map") AND (all:"feature map" OR all:"spatial attention")`（arxiv；部分成功）
  - `(all:"spatially adaptive" OR all:"region-specific attention") AND (all:"pixel-wise prediction" OR all:"semantic segmentation")`（arxiv；部分成功）
- **NP-2**
  - `(all:"attention gates" OR all:"gated attention") AND (all:"convolutional neural network" OR all:"medical image segmentation")`（arxiv；部分成功）
  - `(all:"additive attention" OR all:"attention mechanism") AND (all:"feature map weighting" OR all:"attention coefficients")`（arxiv；部分成功）
  - `(all:"soft attention" OR all:"spatial attention") AND (all:"region proposals" OR all:"foreground localization")`（arxiv；部分成功）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |

### 5.5 元数据核验来源

arxiv

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 1 轮检索计划，生成 14 张原始证据卡；Validator 通过 14 张，报告采用 14 张，拒绝 0 张。

### 6.2 相关文献

### card_1a33f5466e5a78ae00a73377 · FG-DSA: Frequency-Guided Depthwise Separable Attention for Efficient Dense Prediction

- 查新点：NP-1
- 主要贡献：提出 FG-DSA，将二维 FFT 高通频率先验与轻量级深度可分离注意力结合，用于增强稠密视觉任务中的高频细节和物体边界；并考察其在单步图像修复中的应用。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - FG-DSA: Frequency-Guided Depthwise Separable Attention for Efficient Dense Prediction：https://arxiv.org/pdf/2611.10653
    - 引文：The innovation in FG-DSA (Figure 1) is introducing a frequency-guided attention mechanism that explicitly<br>couples high-frequency spatial information with lightweight feature interaction, rather than treating<br>frequency enhancement and attention as separate components. FG-DSA uses a parameter-free 2D-FFT high-<br>pass filter to extract high-frequency priors associated with object boundaries and fine structure, then uses<br>these priors to guide depthwise separable attention toward spatial regions where semantic information is<br>most at risk of being lost in fine detail. It provides a way to selectively enhance high-frequency information<br>while maintaining relatively lightweight feature interactions. Beyond discriminative tasks, we also<br>investigate the applicability of FG-DSA in a generative U-Net
    - 位置：artifact parsed_b8708d6d8277780c26131951 chars:9194-9990
  - FG-DSA: Frequency-Guided Depthwise Separable Attention for Efficient Dense Prediction：https://arxiv.org/pdf/2611.10653
    - 引文：Qattn = SoftmaxW′￼(Q),   Kattn = SoftmaxH′￼(K ) .<br>Spatial dimensions are then contracted to aggregate a global channel descriptor Cc ∈ℝ for each channel<br>c ∈{1,…, C}, which modulates Qattn to produce the global attention map Oattn:<br>                         H′￼ W′￼<br>             Cc = ∑ ∑ Kattn(c, h, w) ⋅V(c, h, w),   Oattn(c, h, w) = Cc ⋅Qattn(c, h, w) .<br>                    h=1 w=1<br>Finally, a 3 × 3 depthwise convolution (DWConv3×3) followed by a 1 × 1 point-wise projection injects<br>localized neighborhood context, yielding the refined bottleneck output via a residual connection:
    - 位置：artifact parsed_b8708d6d8277780c26131951 chars:15151-15731

### card_1429befaddb2259a9a8af191 · Hierarchical Prompt Injector for Domain Generalization Segmentation

- 查新点：NP-1
- 主要贡献：提出面向域泛化语义分割的空间层级提示与层级提示注入器：将类别提示拆分为区域级几何描述，并通过跨注意力、语义对齐置信度和空间连贯置信度，将提示残差按空间位置自适应注入视觉特征；另以辅助损失监督提示与目标区域的对应关系。
- 相关性：0.88
- 置信度：0.97
- 来源：
  - Hierarchical Prompt Injector for Domain Generalization Segmentation：https://arxiv.org/pdf/2609.05864
    - 引文：Within this two-branch injection framework, HPI controls not only whether a prompt is active at a given position, but also how strongly it modulates the features there. This is achieved through two complementary confidence maps. Semantic Alignment Confidence (SAC) measures the content-level relevance between each prompt and patch, determining whether a prompt should be active at a given position. Spatial Coherence Confidence (SCC) captures structural consistency across neighboring patches via a learned spatial confidence map, determining how much an active prompt modulates features while enforcing spatial coherence. We further introduce a Spatial Localization Loss to localize each region-level prompt to its corresponding object region, and a Semantic Consistency Loss to suppress responses
    - 位置：artifact parsed_95578a69a9fa58bf6ce3c9bd chars:6089-6888
  - Hierarchical Prompt Injector for Domain Generalization Segmentation：https://arxiv.org/pdf/2609.05864
    - 引文：We develop the Hierarchical Prompt Injector, which adaptively controls whether and how much region-level prompts take effect via SAC and SCC. Our auxiliary losses, Spatial Localization and Semantic Consistency, directly supervise prompt-to-region alignment.
    - 位置：artifact parsed_95578a69a9fa58bf6ce3c9bd chars:7244-7501
  - Hierarchical Prompt Injector for Domain Generalization Segmentation：https://arxiv.org/pdf/2609.05864
    - 引文：Although cross-attention assigns data-dependent weights, the softmax normalization allocates non-zero mass to all keys, so the prompt-guided residual  \Delta\mathbf{P}^{x}  can still leak into patches where the described region is absent or heavily occluded, introducing spurious feature updates. Moreover, cross-attention lacks an explicit 2D continuity prior, providing no guarantee that highly activated patches form spatially coherent regions. We therefore compute two complementary patch-wise confidence weights, namely Semantic Alignment Confidence (SAC)  \mathbf{w}_{\text{SAC}}\in[0,1]^{B\times N\times 1}  and Spatial Coherence Confidence (SCC)  \mathbf{w}_{\text{SCC}}\in[0,1]^{B\times N\times 1} . These weights selectively re-weight  \Delta\mathbf{P}^{x} , suppressing misaligned patches
    - 位置：artifact parsed_95578a69a9fa58bf6ce3c9bd chars:18658-19457

### card_256bedb28061eee35660b31b · Enhanced Deformable Convolution with Center-invariant Offset and Edge-aware Mask

- 查新点：NP-1
- 主要贡献：提出用于语义分割的增强可变形卷积（EDC），由中心不变偏移模块和边缘感知掩码模块组成，以改进特征变形并依据图像内容显著性选择性应用变形。
- 相关性：0.78
- 置信度：0.94
- 来源：
  - Enhanced Deformable Convolution with Center-invariant Offset and Edge-aware Mask：https://arxiv.org/pdf/2609.10387
    - 引文：Deformable convolution networks have recently become popular for many computer vision tasks, especially for semantic segmentation, because of their exceptional capabilities in dynamic spatial modeling. However, due to the dense deformable offsets and the lack of longer-range dependencies, they can not fully adopt proper and precise deformations for feature representations. To tackle the issues, in this paper, we propose Enhanced Deformable ConvNets (EDCN) for semantic segmentation. Specifically, a novel Enhanced Deformable Convolution (EDC) is exploited in the decoder, which integrates the Center-invariant Offset Module (COM) and Edge-aware Mask Module (EMM). The COM employs larger kernels and eliminates deformations at the kernel center, obtaining offsets that are more in line with the
    - 位置：artifact abs_2aa0c51e00ba2f15ebcc169c chars:0-797
  - Enhanced Deformable Convolution with Center-invariant Offset and Edge-aware Mask：https://arxiv.org/pdf/2609.10387
    - 引文：target from richer spatial information. Concurrently, the EMM obtains the significance of image content via Sobel edge detection, then selectively applies deformations based on the content significance, minimizing unnecessary deformations associated with relatively less important information, thereby avoiding impact from less informative regions. Experiments show that EDC outperforms state-of-the-art deformable convolution variants, including Deformable ConvNets V1-V4 and Entire Deformable ConvNets, across mainstream segmentation datasets with various decoder settings. Moreover, ablation studies confirm the effectiveness of each component. In addition, visualizations illustrate that EDC enhances spatial adaptation and target focus. We further analyze the extendibility of EDC to larger
    - 位置：artifact abs_2aa0c51e00ba2f15ebcc169c chars:798-1593

### card_c49d0bad1ae7ede3d80e3242 · loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning

- 查新点：NP-1
- 主要贡献：提出 loopxDINO，以迭代潜在推理替代深层前馈解码器堆叠，并通过权重共享的循环交叉注意力解码器迭代更新查询，用于稠密视觉预测。
- 相关性：0.72
- 置信度：0.97
- 来源：
  - loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning：https://arxiv.org/pdf/2611.29180
    - 引文：Standard dense visual prediction architectures scale representation capacity by stacking deep feedforward decoders (6-16 transformer layers with 50M-200M parameters). This explicit layer stacking brings substantial activation memory overhead during backpropagation, requires high off-chip memory bandwidth for non-tied weights, and uses static computational allocation that cannot adapt to spatial image complexity. We propose loopxDINO, which replaces physical decoder depth with iterative latent reasoning. It has two decoupled components: (1) a frozen DINOv2-Base backbone extracting spatial features in one forward pass and caching static Key-Value representations in GPU memory; (2) a compact weight-tied Looped Cross-Attention Decoder (7.96M core, 14.85M total trainable parameters) that
    - 位置：artifact abs_71f66071b50287b37f16dce4 chars:0-793
  - loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning：https://arxiv.org/pdf/2611.29180
    - 引文：recurrently updates queries across T iterations. Recurrence is stabilized by step-conditioned adaLN, LayerNorm-based hyper-ellipsoid manifold regularization, and learnable residual contraction damping. Intermediate mask predictions are fed back as spatial attention biases to guide queries toward ambiguous contours with no extra parameters. On Pascal VOC 2012 semantic segmentation with a single RTX 5060 Ti 16GB GPU, loopxDINO (T=2) achieves 85.66% mIoU and 65.01% Boundary IoU. It outperforms 6-layer DINO-Trans6L (54.06M params) by +1.09% mIoU and +7.41% Boundary IoU with 72.5% fewer parameters. Compared to 4-layer DINO-FCN4L probe (2.43M params, 83.82% mIoU), loopxDINO improves boundary delineation by +6.43% bIoU and occlusion resilience by +6.76% mIoU (60% patch masking). With Adaptive
    - 位置：artifact abs_71f66071b50287b37f16dce4 chars:794-1590

### card_fb39aa9613785a2117591ac4 · Beyond Attention Maps: Understanding and Improving Medical MLLMs via Visual Values

- 查新点：NP-1
- 主要贡献：提出 VIVID（Visual Value Intervention Distillation），利用增强的视觉值识别并改进与有用视觉证据相一致的教师纠正，以提升从 CE 图像到 NC 图像的 on-policy 蒸馏效果。
- 相关性：0.18
- 置信度：0.99
- 来源：
  - Beyond Attention Maps: Understanding and Improving Medical MLLMs via Visual Values：https://arxiv.org/pdf/2611.29361
    - 引文：attention alone. Guided by this finding, we propose VIVID (VIsual Value Intervention Distillation), which uses enhanced visual values to identify and refine teacher corrections aligned with useful visual evidence to improve on-policy distillation from CE to NC images. Across six internal and external test sets, VIVID consistently outperforms existing on-policy distillation methods across different model scales and architectures, requires only NC images at inference, and maintains strong zero-shot performance on general-domain VQA benchmarks. The project page is available at https://qiuzyc.github.io/VIVID.
    - 位置：artifact abs_c9c79006d38fd917d34f7205 chars:798-1410

### card_1e57e99d072c35e69ec93467 · Training Vision Transformers to Focus: Emergence of Spatial Attention Head Specialization

- 查新点：NP-1
- 主要贡献：提出两种视觉聚焦损失函数，利用多头注意力引导模型关注图像中的特定区域，以无标注方式促成具有空间聚焦能力且彼此多样的注意力头专门化。
- 相关性：0.62
- 置信度：0.96
- 来源：
  - Training Vision Transformers to Focus: Emergence of Spatial Attention Head Specialization：https://arxiv.org/pdf/2611.11890
    - 引文：Self-supervised learning in Vision Transformer models, such as DINO, enables robust visual perception without requiring labeled data by leveraging large-scale image datasets. However, these models lack a focusing mechanism during training, resulting in perceptual representations that are often ambiguous or overly similar. In this work, we introduce two visual focusing loss functions designed to establish correspondence between the model's attention and specific regions within images. Specifically, we leverage the multi-head attention mechanism within the model to selectively steer the model's focus, leading to the emergence of spatial attention head specialization, characterized by diverse and spatially focused perceptual capabilities without requiring annotations. Through both
    - 位置：artifact abs_7c7eda7feee6ff9e0b45f3a5 chars:0-788
  - Training Vision Transformers to Focus: Emergence of Spatial Attention Head Specialization：https://arxiv.org/pdf/2611.11890
    - 引文：qualitative and quantitative evaluations, we demonstrate that our method substantially increases the spatial selectivity and diversity of attention heads, improving both interpretability and performance on dense prediction tasks such as zero-shot image segmentation.
    - 位置：artifact abs_7c7eda7feee6ff9e0b45f3a5 chars:789-1055

### card_7d5e273c8914ab8323ffaf78 · G^2RA-NET: Graph-based Cross-Slice Relation Modeling with Attention Gating for Medical Image Segmentation

- 查新点：NP-2
- 主要贡献：提出 G2RA-Net，将图结构跨切片关系建模与跨切片注意力门结合到 2D U-Net 中：GSRM 通过图消息传递传播相邻切片语义上下文并调制瓶颈特征；CSAG 选择相关跨切片信息，并以通道调制和空间注意力细化多尺度特征。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - G^2RA-NET: Graph-based Cross-Slice Relation Modeling with Attention Gating for Medical Image Segmentation：https://arxiv.org/pdf/2609.20088
    - 引文：To address these challenges, we propose G2RA-Net, which combines cross-slice relation modeling and attention gating within a 2D U-Net backbone [5]. G2RA-Net introduces two complementary modules: Graph-Based Slice Relationship Modeling (GSRM) and the Cross-Slice Attention Gate (CSAG). At the bottleneck, GSRM represents consecutive slices as graph nodes and uses an adjacency structure to encode their anatomical relationships. Lightweight graph message passing then propagates slice-level semantic context, which modulates the bottleneck features to incorporate cross-slice anatomical information. CSAG selectively integrates relevant neighboring context and emphasizes target anatomical regions by combining cross-slice self-attention, a slice-adjacency prior, and spatial attention at the
    - 位置：artifact parsed_72e4c1898f547e44a3f475a9 chars:4448-5239
  - G^2RA-NET: Graph-based Cross-Slice Relation Modeling with Attention Gating for Medical Image Segmentation：https://arxiv.org/pdf/2609.20088
    - 引文：Here,  d  is the attention dimension.  Q  and  K  estimate pairwise relevance between slices, whereas  V  carries the information to be aggregated across slices. The attention weights aggregate  V  to obtain  Z=\alpha V\in\mathbb{R}^{B\times S\times d} . After projection back to the channel dimension,  Z  yields  g_{\mathrm{att}}\in\mathbb{R}^{B\times S\times C} , a content-dependent slice-wise channel gating vector that strengthens channels supported by semantically related slices and suppresses inconsistent responses. In parallel, flattening  A\in\mathbb{R}^{B\times S\times S}  and mapping it through a multilayer perceptron (MLP) produces the adjacency gating vector  g_{\mathrm{adj}}\in\mathbb{R}^{B\times S\times C} . This vector explicitly encodes the structural prior that adjacent
    - 位置：artifact parsed_72e4c1898f547e44a3f475a9 chars:10002-10797
  - G^2RA-NET: Graph-based Cross-Slice Relation Modeling with Attention Gating for Medical Image Segmentation：https://arxiv.org/pdf/2609.20088
    - 引文：On this basis, the module reshapes  X^{\mathrm{mod}}  by merging  B  and  S  into the batch dimension and then uses two convolutional layers to generate a spatial attention map  A_{\mathrm{sp}}\in\mathbb{R}^{(B\cdot S)\times 1\times H\times W} . The spatial attention map weights each spatial location to emphasize task-relevant responses and suppress irrelevant within-slice activations:
    - 位置：artifact parsed_72e4c1898f547e44a3f475a9 chars:11169-11557

### card_cc68245f619f1c8cd5d1a3bd · Adaptive Dual Residual U-Net with Attention Gate and Multiscale Spatial Attention Mechanisms (ADRUwAMS)

- 查新点：NP-2
- 主要贡献：提出用于脑肿瘤分割的 ADRUwAMS，将自适应双残差网络、注意力门和多尺度空间注意力结合；文中说明注意力门利用门控信号与输入信号计算输入特征的注意力系数。
- 相关性：0.88
- 置信度：0.94
- 来源：
  - Adaptive Dual Residual U-Net with Attention Gate and Multiscale Spatial Attention Mechanisms (ADRUwAMS)：https://arxiv.org/pdf/2604.08893
    - 引文：high-level semantic and intricate low-level details from brain images, ensuring precise segmentation of different tumor parts, types, and hard regions. The attention gates use gating and input signals to compute attention coefficients for the input features, and multiscale spatial attention generates scaled attention maps and combines these features to hold the most significant information about the brain tumor. We trained the model for 200 epochs using the ReLU activation function on BraTS 2020 and BraTS 2019 datasets. These improvements resulted in high accuracy for tumor detection and segmentation on BraTS 2020, achieving dice scores of 0.9229 for the whole tumor, 0.8432 for the tumor core, and 0.8004 for the enhancing tumor.
    - 位置：artifact parsed_314e179392ee99359f13fd86 chars:1114-1852
  - Adaptive Dual Residual U-Net with Attention Gate and Multiscale Spatial Attention Mechanisms (ADRUwAMS)：https://arxiv.org/pdf/2604.08893
    - 引文：In this research, an adaptive dual residual block is introduced for nuanced feature extraction from brain MRI scans. This sequential residual block helps to distinguish high-level semantics and intricate details crucial for precise segmentation.
    - 位置：artifact parsed_314e179392ee99359f13fd86 chars:4914-5159
  - Adaptive Dual Residual U-Net with Attention Gate and Multiscale Spatial Attention Mechanisms (ADRUwAMS)：https://arxiv.org/pdf/2604.08893
    - 引文：Our model employs a multi-scale spatial attention mechanism with varied convolutional kernel sizes (3x3, 5x5, 7x7) to create scaled attention maps. This method enhances tumor segmentation accuracy by focusing on critical spatial features across scales.
    - 位置：artifact parsed_314e179392ee99359f13fd86 chars:5168-5420
  - Adaptive Dual Residual U-Net with Attention Gate and Multiscale Spatial Attention Mechanisms (ADRUwAMS)：https://arxiv.org/pdf/2604.08893
    - 引文：The refined attention gate mechanism also utilizes sequential processing and group normalization, offering sophisticated feature modulation.
    - 位置：artifact parsed_314e179392ee99359f13fd86 chars:5429-5569

### card_e126f8f201984710d9b0d402 · Towards Text-Mask Consistency in Medical Image Segmentation

- 查新点：NP-2
- 主要贡献：提出一致性增强的两阶段分割方法 C2Seg：预训练阶段通过簇感知对比学习缓解文本相似性导致的假负例并改善视觉表征；融合阶段采用双向互补注意力促进视觉与文本表征交互和结构一致性，并进一步使用基于 KAN 的注意力门增强多模态特征表达。
- 相关性：0.48
- 置信度：0.98
- 来源：
  - Towards Text-Mask Consistency in Medical Image Segmentation：https://arxiv.org/pdf/2611.27050
    - 引文：Vision-language models for medical image segmentation often produce masks that conflict with the accompanying text, especially under multi-site/multi-lesion descriptions. We trace this failure to two factors: (i) highly templated and repetitive clinical language causes one-to-one hard contrastive learning to yield numerous false negatives, weakening cross-modal alignment; and (ii) predominantly vision-driven, one-way cross-attention lacks a language-dominant, spatially aware pathway, hindering effective injection of textual semantics into the spatial visual domain. To this end, we propose Consistency-enhanced Two-stage Segmentation (C2Seg). In the pretraining stage, Cluster-aware Contrastive Learning uses a frozen strong baseline to construct an intra-batch text similarity matrix as soft
    - 位置：artifact abs_18b7da6a13707cd253deefae chars:0-798
  - Towards Text-Mask Consistency in Medical Image Segmentation：https://arxiv.org/pdf/2611.27050
    - 引文：labels, thereby alleviating false negative conflicts and producing more discriminative visual representations. In the fusion stage, we introduce a Bidirectional Complementary Attention Module, where each modality dominates attention along its own path, fostering deep interaction and structural consistency between visual and textual representations. In order to enhance the expressive power of multimodal features, we further adopt KAN-based Attention Gating. Without updating the language encoder, our approach significantly improves text-mask consistency and segmentation accuracy on four public medical imaging datasets. The source code is available at https://github.com/JGuiidev/C2Seg.
    - 位置：artifact abs_18b7da6a13707cd253deefae chars:799-1490

### card_0977c7ac4efd05704089a48d · Gating and Learnable Temperature for Graph Attention Mechanisms

- 查新点：NP-2
- 主要贡献：提出用于图注意力机制的门控与可学习温度：门控过滤特征或消息响应，以减轻不可靠特征维度的影响；可学习温度动态调节注意力系数分布的尖锐程度。论文还通过基准实验、受控噪声实验和理论分析研究这些机制的效果。
- 相关性：0.58
- 置信度：0.96
- 来源：
  - Gating and Learnable Temperature for Graph Attention Mechanisms：https://arxiv.org/pdf/2605.29803
    - 引文：Graph attention networks learn neighbor importance through data-dependent coefficients, but standard layers lack explicit control over unreliable feature dimensions and use fixed sharpness of attention coefficient distributions. This paper proposes gated graph attention and learnable temperature for common graph attention mechanisms. Gated graph attention filters feature or message responses to reduce the influence of unreliable dimensions, while learnable temperature dynamically adjusts the sharpness of the attention coefficient distribution. We conduct experiments on five standard node classification benchmarks and five heterophilic benchmarks. On most of these benchmarks, our two modifications improve upon the corresponding graph attention backbones, and combining them can yield
    - 位置：artifact abs_9782667e1889904d23396355 chars:0-792
  - Gating and Learnable Temperature for Graph Attention Mechanisms：https://arxiv.org/pdf/2605.29803
    - 引文：further gains. Controlled noise experiments further verify the behavior of the proposed mechanisms under feature perturbations. Theoretical analysis explains these results by showing that gating improves robustness when only part of the feature coordinates are reliable, while temperature is beneficial when global noise weakens the discriminability of node features.
    - 位置：artifact abs_9782667e1889904d23396355 chars:793-1160

### card_5cf79f6fccd0d3baa2f81405 · M-Net: Integrating Spectral Features and Physical Field Operators into Deep Learning for Medical Image Segmentation

- 查新点：NP-2
- 主要贡献：提出 M-Net，将矩阵谱分析得到的连续谱特征、由图像梯度场计算的物理场算子，以及 Math-Attention Gate 融入 U-Net，以利用数学先验辅助医学图像分割。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - M-Net: Integrating Spectral Features and Physical Field Operators into Deep Learning for Medical Image Segmentation：https://arxiv.org/pdf/2608.12196
    - 引文：image gradient fields, capturing focal intensity extrema and edge non-smoothness; and (3) a Math-Attention Gate (MAG) that adaptively fuses mathematical features with CNN-extracted deep features at skip connections. Results: Experiments on three benchmarks (LiTS, KiTS, and BraTS) show that M-Net achieves Dice scores of 78.42%, 76.15%, and 83.67%, outperforming baseline U-Net by 12.37%, 3.52%, and 5.55% on liver, kidney, and brain tumor segmentation, respectively. Ablations reveal that the condition-number feature contributes a 2.14% gain over binary invertibility features, while MAG adds 1.45% over simple concatenation. Conclusion: M-Net establishes that mathematical inductive biases provide effective complementary information for medical image segmentation. The continuous
    - 位置：artifact abs_490bf406cc6c9da4ee5fef76 chars:795-1578
  - M-Net: Integrating Spectral Features and Physical Field Operators into Deep Learning for Medical Image Segmentation：https://arxiv.org/pdf/2608.12196
    - 引文：Purpose: Deep learning-based medical image segmentation has achieved remarkable success, yet purely data-driven approaches often fail to exploit the rich mathematical structure inherent in medical images. We investigate whether explicit mathematical inductive biases, specifically matrix spectral analysis and vector calculus operators, can enhance segmentation beyond data-driven learning alone. Methods: We propose M-Net (Math-Augmented Network), which integrates three complementary mathematical priors into U-Net: (1) continuous spectral features derived from the condition number of centered local pixel matrices, providing a differentiable measure of texture ill-conditioning; (2) physical field operators (divergence and a discrete curl-like boundary irregularity operator) computed from
    - 位置：artifact abs_490bf406cc6c9da4ee5fef76 chars:0-794

### card_aa8ba361cfe1743903f384d6 · Minuscule Cell Detection in AS-OCT Images with Progressive Field-of-View Focusing

- 查新点：NP-2
- 主要贡献：提出渐进式视野聚焦的 AS-OCT 微小细胞检测框架：先由视觉基础模型分割目标区域，再通过微小区域提议和空间注意力网络，在该区域内区分细胞与噪声。
- 相关性：0.91
- 置信度：0.97
- 来源：
  - Minuscule Cell Detection in AS-OCT Images with Progressive Field-of-View Focusing：https://arxiv.org/pdf/2503.12249
    - 引文：leading to false positive detections. To overcome these challenges, we propose a minuscule cell detection framework through a progressive field-of-view focusing strategy. This strategy systematically refines the detection scope from the whole image to a target region where cells are likely to be present, and further to minuscule regions potentially containing individual cells. Our framework consists of two modules. First, a Field-of-Focus module uses a vision foundation model to segment the target region. Subsequently, a Fine-grained Object Detection module introduces a specialized Minuscule Region Proposal followed by a Spatial Attention Network to distinguish individual cells from noise within the segmented region. Experimental results demonstrate that our framework outperforms
    - 位置：artifact abs_5eec6b874c70f870cb0b6fe6 chars:796-1586

### card_345af059763121c9924e4080 · IA-MOT: Instance-Aware Multi-Object Tracking with Motion Consistency

- 查新点：NP-2
- 主要贡献：提出 IA-MOT 多目标跟踪框架，联合利用实例级特征与目标运动，在静态或运动摄像机下跟踪多个目标；方法从 Mask R-CNN 检测器提取外观特征，并结合实例掩码、特征相似度和运动一致性进行关联，同时利用 ReID 应对遮挡或漏检导致的身份切换。
- 相关性：0.42
- 置信度：0.98
- 来源：
  - IA-MOT: Instance-Aware Multi-Object Tracking with Motion Consistency：https://arxiv.org/pdf/2006.13458
    - 引文：Multiple object tracking (MOT) is a crucial task in computer vision society. However, most tracking-by-detection MOT methods, with available detected bounding boxes, cannot effectively handle static, slow-moving and fast-moving camera scenarios simultaneously due to ego-motion and frequent occlusion. In this work, we propose a novel tracking framework, called "instance-aware MOT" (IA-MOT), that can track multiple objects in either static or moving cameras by jointly considering the instance-level features and object motions. First, robust appearance features are extracted from a variant of Mask R-CNN detector with an additional embedding head, by sending the given detections as the region proposals. Meanwhile, the spatial attention, which focuses on the foreground within the bounding
    - 位置：artifact abs_00ac6fca7bce875b729b0f5d chars:0-794
  - IA-MOT: Instance-Aware Multi-Object Tracking with Motion Consistency：https://arxiv.org/pdf/2006.13458
    - 引文：boxes, is generated from the given instance masks and applied to the extracted embedding features. In the tracking stage, object instance masks are aligned by feature similarity and motion consistency using the Hungarian association algorithm. Moreover, object re-identification (ReID) is incorporated to recover ID switches caused by long-term occlusion or missing detection. Overall, when evaluated on the MOTS20 and KITTI-MOTS dataset, our proposed method won the first place in Track 3 of the BMTT Challenge in CVPR2020 workshops.
    - 位置：artifact abs_00ac6fca7bce875b729b0f5d chars:795-1329

### card_215ba6ffeda70ff0e90c2afe · Quantum Graph Attention Network: A Novel Quantum Multi-Head Attention Mechanism for Graph Learning

- 查新点：NP-2
- 主要贡献：提出量子图注意力网络 QGAT，将变分量子电路融入图注意力机制；利用振幅编码的节点特征和强纠缠量子电路生成多个注意力系数，并通过跨注意力头共享电路参数降低计算开销与模型复杂度。
- 相关性：0.48
- 置信度：0.97
- 来源：
  - Quantum Graph Attention Network: A Novel Quantum Multi-Head Attention Mechanism for Graph Learning：https://arxiv.org/pdf/2508.17630
    - 引文：We propose the Quantum Graph Attention Network (QGAT), a hybrid graph neural network that integrates variational quantum circuits into the attention mechanism. At its core, QGAT employs strongly entangling quantum circuits with amplitude-encoded node features to enable expressive nonlinear interactions. Distinct from classical multi-head attention that separately computes each head, QGAT leverages a single quantum circuit to simultaneously generate multiple attention coefficients. This quantum parallelism facilitates parameter sharing across heads, substantially reducing computational overhead and model complexity. Classical projection weights and quantum circuit parameters are optimized jointly in an end-to-end manner, ensuring flexible adaptation to learning tasks. Empirical results
    - 位置：artifact abs_29636dcbf0b348efeb875632 chars:0-795
  - Quantum Graph Attention Network: A Novel Quantum Multi-Head Attention Mechanism for Graph Learning：https://arxiv.org/pdf/2508.17630
    - 引文：demonstrate QGAT's effectiveness in capturing complex structural dependencies and improved generalization in inductive scenarios, highlighting its potential for scalable quantum-enhanced learning across domains such as chemistry, biology, and network analysis. Furthermore, experiments confirm that quantum embedding enhances robustness against feature and structural noise, suggesting advantages in handling real-world noisy data. The modularity of QGAT also ensures straightforward integration into existing architectures, allowing it to easily augment classical attention-based models.
    - 位置：artifact abs_29636dcbf0b348efeb875632 chars:796-1384

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 6 | 有证据 |
| NP-2 | 8 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | partial | 8 |
| NP-2 | T-1 | completed | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 16 | 16 | 26 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 14 |
| Validator 通过卡 | 14 |
| 最终 accepted 卡 | 14 |
| 拒绝记录 | 0 |

未记录；不能据此认定已执行或已通过。

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | reviewed | partially_novel | 现有卡片对特征一提供了有限的相关先例：一篇文献披露了按空间位置选择性调制，但未确认注意力系数是否直接在图像网格上局部计算；另一篇披露了全局通道描述符调制注意力，和目标所述局部网格注意力机制不同。其余材料未能确认该特征的完整实现。特征二在所有相关卡片中均未得到明确判断：稠密预测用途或空间维度收缩本身不能证明未使用自适应池化。没有一篇已评审文献被确认披露了两项特征的完整组合；但由于关键的池化条件及局部系数计算方式仍有未知，现有证据不足以将该组合认定为已证实的新颖差异，故作部分新颖判断并保留此限制。 | — | 0 | 22 |
| NP-2 | insufficient_evidence | — | 现有保留卡片未形成足以裁定该查新点的明确差异或完整披露证据。ADRUwAMS 的已读方法片段支持其采用变换后信号相加、经卷积与 sigmoid 生成系数，并逐元素调制解码特征，因而与 F2 有部分机制重合；但材料未确认其是否满足该特征的完整定义。其余卡片对粗尺度门控及软区域提议相关条件主要为 unknown，且多为摘要或有限片段，不能将未提及视为不存在。现有材料也未证明任何单篇文献披露 F1–F3 的完整组合；但由于关键机制尚未核实，不能据此判定新颖或不新颖。 | semantic_evidence | 0 | 13 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_1a33f5466e5a78ae00a73377 | completed | partially_usable | 已读材料包含 FG-DSA 的方法描述、公式及其在稠密分割和图像修复中的应用，可用于比较其频率先验、注意力聚合和空间特征处理机制。材料明确说明注意力通过空间维度收缩形成每通道全局描述符，并另以深度卷积注入局部邻域信息；但未说明是否采用自适应池化。 |
| card_1429befaddb2259a9a8af191 | completed | usable | 已读摘要、引言及方法部分，足以有限比较该文的空间提示注入机制：其以提示与 patch token 的交叉注意力形成 patch 级关联，并用 SAC、SCC 对残差进行位置相关的选择性重加权；SCC 还将特征重塑为二维网格并使用多尺度卷积。已读材料未说明自适应池化是否用于该机制，故该点不能判断；当前材料也不能据局部内容推及全文。 |
| card_256bedb28061eee35660b31b | completed | partially_usable | 已读摘要可用于有限比较：确认该文献提出面向语义分割的 EDCN，其解码器中的 EDC 结合中心不变偏移模块与边缘感知掩码模块，后者依据 Sobel 边缘检测得到的图像内容显著性选择性应用变形。摘要未确认在图像网格上生成局部注意力系数，也未说明是否执行自适应池化；这些机制仍未知。 |
| card_c49d0bad1ae7ede3d80e3242 | completed | partially_usable | 已读摘要确认该文提出循环交叉注意力解码器，迭代更新查询，并将中间掩码预测作为空间注意力偏置；也确认其用于语义分割等稠密预测任务。摘要未说明注意力系数是否在图像网格上按局部区域生成，也未说明是否执行自适应池化，因此这两项机制仍无法由已读材料确定。 |
| card_fb39aa9613785a2117591ac4 | completed | partially_usable | 已读摘要及正文片段可用于有限比较：文献讨论视觉注意权重与视觉值，并说明其 VIVID 方法在解码器中按注意权重选择图像 token、混合配对图像的视觉值以构造蒸馏信号。已读材料未确认其在图像网格上生成局部注意力系数，也未涉及自适应池化或稠密预测适用性；因此这些特征仍无法据此判断。 |
| card_1e57e99d072c35e69ec93467 | completed | usable | 已读摘要及正文片段确认，该文通过视觉聚焦损失和多头注意力引导模型关注图像中的特定区域，并报告了空间注意力头专门化及零样本分割表现；正文还说明以 ROI 选择注意力头，并通过裁剪、遮挡区域与整图输入构造训练损失。现有材料足以比较其区域聚焦训练机制，但未确认其在图像网格上计算局部注意力系数，也未说明是否执行自适应池化；稠密预测结果仅为评估表现，不能据此确认后一机制。 |
| card_7d5e273c8914ab8323ffaf78 | completed | usable | 已读摘要、方法概述及 CSAG 的方法正文，足以比较该文献的跨切片上下文门控、通道调制和空间注意力机制。正文明确说明 CSAG 以切片自注意力和邻接先验生成通道门控向量，并以卷积生成空间注意力图逐位置加权；但已读材料未确认从较粗尺度向较低层传递门控信号、加性注意力系数机制，或软区域提议及其监督和定位条件。当前材料可支持有限机制比较，不能据此推断未读部分或整篇文献不存在这些机制。 |
| card_cc68245f619f1c8cd5d1a3bd | completed | usable | 已读摘要、注意力门背景说明及方法章节片段可用于有限比较：该文明确说明门控信号与输入信号共同计算注意力系数，并在方法公式中给出两路变换后相加、经卷积与 sigmoid 得到系数，再将系数与解码特征逐元素相乘。已读材料未确认门控信号是否来自较粗尺度并为较低层特征提供上下文，也未说明注意力门是否隐式生成软区域提议、是否无需额外监督或外部定位模块；这些机制仍不能据此判断。 |
| card_e126f8f201984710d9b0d402 | completed | partially_usable | 已读摘要确认该文提出 C2Seg，并在融合阶段采用双向互补注意力及 KAN-based Attention Gating，用于增强视觉与文本表征交互。摘要未说明该门控的尺度来源、注意力系数计算与特征加权方式，也未说明其是否在前馈 CNN 中生成软区域提议或是否无需额外监督及外部定位模块；因此材料仅支持对注意力门控这一概括性内容作有限比较。 |
| card_0977c7ac4efd05704089a48d | completed | partially_usable | 已读材料为该文摘要，足以确认其提出图注意力门控以过滤不可靠的特征或消息响应，并以可学习温度调节注意力系数分布的尖锐程度；但摘要未说明粗尺度上下文门控、加性注意力及特征图逐元素加权，也未涉及前馈 CNN 中软区域提议及其监督或器官定位条件。因此可用于比较门控机制的概述，不能据此确认这些具体机制。 |
| card_5cf79f6fccd0d3baa2f81405 | completed | partially_usable | 已读材料包括 M-Net 的摘要全文，确认其作者提出 Math-Attention Gate，并在跳跃连接处自适应融合数学特征与 CNN 深层特征；这可用于有限比较其注意力门的用途。摘要未说明门控信号的尺度来源、注意力系数的计算及逐元素加权机制，也未交代软区域提议、额外监督或外部定位模块等条件，因此这些机制仍需正文材料核实。 |
| card_aa8ba361cfe1743903f384d6 | completed | partially_usable | 已读摘要可用于有限比较：确认该文提出渐进式视野聚焦框架，先用视觉基础模型分割目标区域，再以微小区域提议和空间注意力网络区分细胞与噪声。摘要未说明注意力网络的门控信号来源、注意力系数计算及加权方式，也未说明软区域提议是否由前馈 CNN 隐式生成、是否无需额外监督或外部定位模块；这些机制仍需正文材料确认。 |
| card_345af059763121c9924e4080 | completed | usable | 已读摘要可用于有限比较：IA-MOT 的空间注意力由给定实例掩码生成，并作用于提取的嵌入特征；材料未说明粗尺度上下文门控、加性注意力系数的计算与逐元素加权，也未说明软区域提议及其监督或外部定位条件。以下判断仅限摘要已读内容，不推及全文。 |
| card_215ba6ffeda70ff0e90c2afe | completed | usable | 已读摘要可确认该文提出将变分量子电路用于图注意力，并以量子电路生成多个注意力系数；这些内容可用于有限比较其注意力机制的总体设计。摘要未说明粗尺度上下文门控、加性注意力与特征图逐元素加权，也未涉及前馈 CNN 中软区域提议及其监督或定位条件，因此这些特征的具体关系仍无法判断。 |

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | complete | passed | — |
| NP-2 | complete | passed | — |

### Gate 检查

| Gate | 落盘检查结果 |
| --- | --- |
| Gate A | 通过 |
| Gate B | 通过（仅审计，不阻断） |

---

## 八、现场问题与局部恢复

| 节点 | 查新点／任务 | 错误码 | 原因 | 执行状态 | 建议动作 |
| --- | --- | --- | --- | --- | --- |
| harness.finalize | NP-1；T-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | NP-2；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-2 | review.missing_features | stop | not_requested | — | An explicit execution budget denial prevents automatic continuation. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 部分新颖

提出面向稠密预测的网格化注意力门控机制，使注意力系数针对局部图像区域生成，而非依据全局特征向量进行自适应池化。

**Reviewer 裁定：** 部分新颖  
**裁定理由：** 现有卡片对特征一提供了有限的相关先例：一篇文献披露了按空间位置选择性调制，但未确认注意力系数是否直接在图像网格上局部计算；另一篇披露了全局通道描述符调制注意力，和目标所述局部网格注意力机制不同。其余材料未能确认该特征的完整实现。特征二在所有相关卡片中均未得到明确判断：稠密预测用途或空间维度收缩本身不能证明未使用自适应池化。没有一篇已评审文献被确认披露了两项特征的完整组合；但由于关键的池化条件及局部系数计算方式仍有未知，现有证据不足以将该组合认定为已证实的新颖差异，故作部分新颖判断并保留此限制。  
**置信度：** 0.55  
**报告摘要：** 本查新点关注面向稠密预测的网格化注意力：在图像网格上生成局部系数，并避免自适应池化。已有文献 Hierarchical Prompt Injector for Domain Generalization Segmentation 通过 patch 级交叉注意力及空间置信图按位置调制特征，与空间选择性处理有部分重合，但未确认其注意力系数是否直接在网格局部计算，也未说明池化方式。FG-DSA: Frequency-Guided Depthwise Separable Attention for Efficient Dense Prediction 则以空间维度收缩形成全局通道描述符来调制注意力，与局部网格系数机制不同；其是否使用自适应池化亦不明确。其他材料涉及空间聚焦、可变形卷积或稠密预测注意力，但未能确认所述完整机制。综合而言，现有证据支持部分新颖判断；局部系数的具体计算方式及无自适应池化条件仍未得到充分核实。  
**未完成原因：** —  
**高度相关 Work：**
  - wrk_6cb02993ae44484834742dc7：已读材料包含 FG-DSA 的方法描述、公式及其在稠密分割和图像修复中的应用，可用于比较其频率先验、注意力聚合和空间特征处理机制。材料明确说明注意力通过空间维度收缩形成每通道全局描述符，并另以深度卷积注入局部邻域信息；但未说明是否采用自适应池化。
F1：原文将 Q、K 分别沿宽、高方向归一化，随后收缩空间维度形成每通道全局描述符，再由该描述符调制注意力图；局部邻域信息则由后续深度卷积注入。因此，所述注意力系数并非针对各网格区域独立生成，而是受全局通道描述符调制；局部卷积的存在不改变这一注意力聚合机制。
F2：原文说明空间维度收缩以形成全局通道描述符，但没有确认该操作是否为自适应池化，也未明确说明是否避免自适应池化；因此不能据此判断该特征。 (cards: card_1a33f5466e5a78ae00a73377)
  - wrk_4cc6f219b230012627509be2：已读摘要、引言及方法部分，足以有限比较该文的空间提示注入机制：其以提示与 patch token 的交叉注意力形成 patch 级关联，并用 SAC、SCC 对残差进行位置相关的选择性重加权；SCC 还将特征重塑为二维网格并使用多尺度卷积。已读材料未说明自适应池化是否用于该机制，故该点不能判断；当前材料也不能据局部内容推及全文。
F1：原文以提示嵌入和 patch token 计算交叉注意力，得到 patch–prompt 关联，并以 patch 级 SAC 及基于二维网格多尺度卷积的 SCC 调节残差，确认了按空间位置选择性调制的机制；但未确认其注意力系数是否就是在图像网格上直接计算的局部注意力系数，故仅属部分披露。
F2：已读材料说明该方法用于像素级分割，并描述 patch 级交叉注意力及二维网格卷积，但没有说明是否执行自适应池化；因此无法判断这一条件，不能由稠密预测用途推断其未使用自适应池化。 (cards: card_1429befaddb2259a9a8af191)
  - wrk_6468ac695ba814b60c7e84bd：已读摘要可用于有限比较：确认该文献提出面向语义分割的 EDCN，其解码器中的 EDC 结合中心不变偏移模块与边缘感知掩码模块，后者依据 Sobel 边缘检测得到的图像内容显著性选择性应用变形。摘要未确认在图像网格上生成局部注意力系数，也未说明是否执行自适应池化；这些机制仍未知。
F1：摘要确认该文献作者提出的 EDCN 使用中心不变偏移与基于内容显著性的边缘感知掩码来调整变形，但未说明其在图像网格上计算局部注意力系数；因此无法确认该特征。
F2：摘要确认该文献面向语义分割并在解码器中采用 EDC，但没有说明是否执行自适应池化，也未将不使用自适应池化与稠密预测联系起来；该条件仍无法判断。 (cards: card_256bedb28061eee35660b31b)
  - wrk_4f1e6af7ffc71c7396920c87：已读摘要确认该文提出循环交叉注意力解码器，迭代更新查询，并将中间掩码预测作为空间注意力偏置；也确认其用于语义分割等稠密预测任务。摘要未说明注意力系数是否在图像网格上按局部区域生成，也未说明是否执行自适应池化，因此这两项机制仍无法由已读材料确定。
F1：摘要说明该文的循环解码器迭代更新查询，并将中间掩码预测反馈为引导模糊轮廓的空间注意力偏置；但未确认注意力系数是否在图像网格上针对不同局部区域生成，故不足以判断该特征。
F2：摘要确认该方法用于语义分割等稠密预测任务，但没有说明是否执行自适应池化；任务适用性本身不能确认其未使用自适应池化，故不足以判断该特征。 (cards: card_c49d0bad1ae7ede3d80e3242)
  - wrk_4cc50ba8863dc5b38dda27b2：已读摘要及正文片段可用于有限比较：文献讨论视觉注意权重与视觉值，并说明其 VIVID 方法在解码器中按注意权重选择图像 token、混合配对图像的视觉值以构造蒸馏信号。已读材料未确认其在图像网格上生成局部注意力系数，也未涉及自适应池化或稠密预测适用性；因此这些特征仍无法据此判断。
F1：正文说明该方法按注意权重选择图像 token，并在注意力读出中混合视觉值；这确认了注意力权重参与图像 token 选择，但未说明在图像网格上计算针对不同空间区域的局部注意力系数，故关键机制仍无法确认。
F2：已读方法片段描述视觉值混合及蒸馏目标构造，没有说明是否执行自适应池化，也未说明其与稠密预测任务的关系；因此无法确认该特征。 (cards: card_fb39aa9613785a2117591ac4)
  - wrk_4e5acccc15168c8a4d440b88：已读摘要及正文片段确认，该文通过视觉聚焦损失和多头注意力引导模型关注图像中的特定区域，并报告了空间注意力头专门化及零样本分割表现；正文还说明以 ROI 选择注意力头，并通过裁剪、遮挡区域与整图输入构造训练损失。现有材料足以比较其区域聚焦训练机制，但未确认其在图像网格上计算局部注意力系数，也未说明是否执行自适应池化；稠密预测结果仅为评估表现，不能据此确认后一机制。
F1：正文确认该文以 ROI 选择注意力头，并用裁剪区域与整图、遮挡区域与整图之间的损失引导注意力关注不同空间区域；但未确认其在图像网格上计算局部注意力系数这一必要机制，故仅属部分披露。
F2：正文报告零样本图像分割评估，并描述训练损失与注意力图的使用，但没有说明是否执行自适应池化或其与稠密预测适用性的机制关系；仅凭分割评估结果无法判断该特征。 (cards: card_1e57e99d072c35e69ec93467)

**原文核验证据：**
  - rev_ev_d452964e567641d4c95f09c0 · wrk_6cb02993ae44484834742dc7 · parsed_b8708d6d8277780c26131951 [0, 8000):                                            Preprint: https://doi.org/10.48550/arXiv.2611.10653
 FG-DSA: Frequency-Guided Depthwise Separable Attention for Efficient Dense Prediction

                                  Author: YIYAO YANG
                               Email: YYANG058@e.ntu.edu.sg
                         Affiliation: Nanyang Technological University, Singapore
                         ORCID: 0009-0001-8693-4888

                                           Abstract

Dense prediction and generative modeling remain challenging in resource-constrained environments,
particularly because repeated downsampling can lead to the loss of spatial details and less accurate object
boundaries. Although attention mechanisms have been widely adopted to address semantic ambiguity,
preserving high-frequency information while maintaining computational efficiency remains an important
challenge. To address this issue, we propose Frequency-Guided Depthwise Separable Attention for Efficient
Dense Prediction (FG-DSA), a framework that integrates frequency-domain information into lightweight
vision architectures for dense visual understanding and generation. Specifically, FG-DSA uses a 2D Fast
Fourier Transform (FFT)-based high-pass filtering module to guide spatial attention, aiming to retain fine-
grained features and improve object-boundary representation. Experimental results show that FG-DSA can
improve boundary-related performance in semantic segmentation under the evaluated setting. Beyond
discriminative tasks, we also examine its application in a generative U-Net for single-step image restoration.
The results suggest that incorporating FG-DSA can enhance reconstruction quality and help preserve high-
frequency details.

I.  Introduction

(I.1) Traditional Frequency & Dynamic Approaches and Limitations

While recent advances have explored frequency-domain processing and dynamic weights to capture broader
context or adaptive responses, existing approaches exhibit critical constraints when applied to resource-
constrained vision tasks (Chen et al., 2020; Yang et al., 2021). On one hand, frequency-guided methods like
the Fourier-Guided Attention Network for Crowd Count Estimation (FGA) (Chaudhuri et al., 2024) use the
Fast Fourier Transform (FFT) primarily to capture full-scale global crowd patterns via dual-path
architectures. However, such designs rely heavily on conventional convolutions and target single-scalar
density estimation rather than fine-grained, dense spatial recovery.

In contrast, the more fundamental dense prediction architectures have their own issues. The Fully
Convolutional Network (FCN) (Long et al., 2015), for instance, suffers from coarse prediction resolution due
to spatial downsampling. The U-Net (Ronneberger et al., 2015) has problems with boundary resolution due
to the lack of padding in its convolutions and also requires custom loss weighting to handle touching objects.
Our proposed Frequency-Guided Depthwise Separable Attention (FG-DSA) recovers high-frequency details
via frequency-guided lightweight attention to get around the spatial degradation of the FCN, and it recovers
the fine spatial boundaries and sharpens the object transitions via 2D-FFT frequency-guided attention, all
without the need for any custom loss weighting to deal with the touching objects problem of the U-Net.

On the flip side, dynamic weight mechanisms such as Frequency Dynamic Convolution for Dense Image
Prediction (FDConv) (Chen et al., 2025) build frequency-diverse kernels in the Fourier domain through
spatial and frequency band modulation. FDConv improves representation for heavy backbones such as
ResNet (He et al., 2015) but adds non-trivial parameter overhead and relies on dense kernel modulation,
making it computationally expensive for lightweight, real-time architectures. Furthermore, Dynamic Sparse
Attention (Levy, 2026; Yuan et al., 2025) is hardware-centric, focusing on language model KV cache
indexing during autoregressive decoding, leaving a significant gap in lightweight spatial feature retention for
visual understanding and generation.

(I.2) The Proposed FG-DSA and Key Differentiators

To address these limitations, we propose FG-DSA (Table 1), a single unified, ultra-lightweight framework
designed specifically for dense prediction and generative modeling in resource-constrained settings. FG-DSA
tackles the degradation problem of the FCN (Long et al., 2015) by using frequency-guided lightweight
attention to recover the high-frequency details, and overcomes the limitations of the U-Net (Ronneberger et


/121                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
al., 2015) by using 2D-FFT frequency-guided attention to restore the fine spatial boundaries and sharpen the
object transitions, all without any need for bespoke loss weighting.

FGA (Chaudhuri et al., 2024) uses an FFT for global pattern pooling, whereas FG-DSA applies a 2D-FFT
high-pass filtering mask to explicitly isolate spatial boundary and texture information, directly countering the
spatial degradation caused by downsampling. Unlike parameter-intensive dynamic convolution methods such
as FDConv (Chen et al., 2025), FG-DSA combines frequency-domain information with depthwise separable
operations to better capture high-frequency features. Although the FFT-based filtering operation itself does
not introduce additional learnable parameters, the complete FG-DSA module contains other learnable
components that may increase the overall parameter count and computational cost. The resulting efficiency
therefore depends on the network architecture and implementation. While system-level DSA (Levy, 2026)
focuses on addressing token sparsity during LLM inference, FG-DSA takes a different approach by
introducing frequency-guided attention for visual tasks. It extends the mechanism from visual understanding
tasks, such as semantic segmentation, to generative image restoration, aiming to balance feature
representation quality and computational efficiency in lightweight vision models.

Table 1
Architectural and Functional Comparisons between Prior Works and Proposed FG-DSA

          Previous Model                        Limitation             How FG-DSA Solves It

                                                                        Recovers high-frequency details
 FCN for Semantic Segmentation      Coarse prediction resolution due to
                                                                                  via frequency-guided lightweight
 (Long et al., 2015)                      spatial downsampling
                                                                                      attention

                                                                              Restores fine spatial boundaries
                                  Loss of border resolution from unpadded  and sharpens object transitions via
 U-Net (Ronneberger et al., 2015)      convolutions and reliance on custom     2D-FFT frequency-guided
                                          loss weighting for touching object         attention without relying on
                                                                      custom loss weighting

                                                                                     Explicitly extracts high-frequency
                                 Uses FFT only for global counting, not    edges and textures to restore
 FGA (Chaudhuri et al., 2024)
                                        fine-grained edge recovery               sharp boundary details lost during
                                                                    downsampling

                                                                  Combines frequency-domain
                                                                                      priors with lightweight depthwise
                                 Uses heavy Fourier dynamic
                
  - rev_ev_6980a3a65c579fef61a3f436 · wrk_6cb02993ae44484834742dc7 · parsed_b8708d6d8277780c26131951 [8000, 16000):                                                                 separable operations to enhance
 FDConv (Chen et al., 2025)           convolutions, making it too slow for
                                                                       edge representations, with
                                       lightweight networks
                                                                                    additional parameter and
                                                                            computational costs

                                                                            Brings sparse attention to vision,
                                  Designed to save GPU memory for text
                                                                              boosting both visual
 DSA (Levy, 2026)                     generation, but ignores 2D image
                                                                             understanding (segmentation) and
                                     boundaries and spatial details
                                                                                generation (diffusion)

(I.3) Novelty of FG-DSA

The innovation in FG-DSA (Figure 1) is introducing a frequency-guided attention mechanism that explicitly
couples high-frequency spatial information with lightweight feature interaction, rather than treating
frequency enhancement and attention as separate components. FG-DSA uses a parameter-free 2D-FFT high-
pass filter to extract high-frequency priors associated with object boundaries and fine structure, then uses
these priors to guide depthwise separable attention toward spatial regions where semantic information is
most at risk of being lost in fine detail. It provides a way to selectively enhance high-frequency information
while maintaining relatively lightweight feature interactions. Beyond discriminative tasks, we also
investigate the applicability of FG-DSA in a generative U-Net for single-step image restoration. This study
provides an initial assessment of whether frequency-guided attention can improve reconstruction quality and
preserve high-frequency details in a generative setting.



/221                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
Figure 1
Novelty of FG-DSA





II. Research Questions

Research Question 1: How effectively does the frequency-guided prior in FG-DSA improve dense visual
representations and prevent boundary degradation in lightweight segmentation models?

Research Question 2: Can FG-DSA be integrated into a generative U-Net for single-step image restoration
to improve reconstruction quality and preserve high-frequency image details while maintaining reasonable
computational efficiency?

III. Methodology

To address how frequency-guided priors prevent boundary degradation and refine spatial representations in
lightweight dense prediction models, we propose a dual-branch mechanism combining a 2D-FFT High-Pass
Filter with a Linear Depthwise Separable Attention module.

(III.1) 2D-FFT High-Pass Prior Extraction

Repeated spatial downsampling in lightweight backbones causes severe loss of high-frequency details, such
as edges, contours, and fine textures. Let X ∈ℝC×H′￼×W′ denote an intermediate spatial feature map.
Exploiting the conjugate symmetry of real-valued signals, we apply a 2D Real Fast Fourier Transform (FFT)
(𝔉rfft2) across the spatial dimensions to project X into the frequency domain:


                                                                            2       .                                   ˜F(u, v) = 𝔉rfft2(X ) ∈ℂC×H′￼×(⌊W′￼⌋+1)

• X: Input spatial feature map tensor of shape C × H′￼× W′.



/321                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
• C: Number of feature channels.

• H′￼, W′: Spatial height and width of the intermediate feature map, respectively.

•  𝔉rfft2( ⋅) : 2D Real FFT operator that maps real spatial features into the conjugate-symmetric frequency
  domain.

•  ˜F(u, v) : Complex-valued Fourier spectrum at normalized frequency coordinates (u, v) , lying in the
  complex space ℂ with width ⌊W′￼⌋+ 1, where ⌊⋅⌋ denotes the floor function.                          2
• u ∈[−1,1], v ∈[0,1]: Normalized vertical and horizontal spatial frequency coordinates, respectively.


To isolate sharp structural contours from low-frequency background semantics, we define a radial binary
high-pass filter mask ℋHP(u, v) parameterized by normalized cutoff radius rcutoff:

                                                   1,   if  u2 + v2 > rcutoff,                        ℋHP(u, v) =                 {0,  otherwise.
Filtering the spectrum via element-wise multiplication ( ⊙) and applying the Inverse 2D Real FFT (𝔉irfft2)
recovers the spatial high-frequency prior Xhigh_ freq:

                                                                                                                                    .                           Xhigh_ freq = 𝔉irfft2( ˜F(u, v) ⊙ℋHP(u, v)) ∈ℝC×H′￼×W′

To adaptively control how much spectral edge information is injected into each feature channel, a Sigmoid-
activated 1 × 1 convolution, a learnable channel-wise and spatially adaptive gating map G , producing the
frequency-enhanced feature representation Xfreq via residual fusion:

                                                                                                                                        .             G = σ(Conv1×1(Xhigh_ freq)),   Xfreq = X + G ⊙Xhigh_ freq
• ℋHP(u, v): Binary radial high-pass mask that preserves frequency components outside the normalized
  cutoff radius rcutoff and suppresses low-frequency components inside it (set to 0).

• ⊙: Element-wise multiplication.

•  𝔉irfft2( ⋅) : Inverse 2D Real FFT that reconstructs the real-valued spatial tensor Xhigh_ freq from the filtered
  spectrum.

• Conv1×1( ⋅) : Point-wise 1 × 1 convolutional learning cross-channel gating weights.

                                                    1• σ( ⋅): Sigmoid activation function, σ(z) =            , bounding channel gating weights G ∈(0,1)C×H′￼×W′.                                                  1 + e−z
• Xfreq: Frequency-enhanced feature map obtained via gated residual addition.

(III.2) Linear Depthwise Separable Attention (DSA)

Standard self-attention incurs a quadratic 𝒪((H′￼W′￼)2) computational complexity with respect to spatial
resolution, making it prohibitive for lightweight networks. Instead, FG-DSA projects the frequency-enhanced
feature Xfreq into Query (Q), Key (K ) , and Value ( V) tensors using a unified 1 × 1 point-wise convolution:

                                                                                                                                       .                     [Q, K, V ] = Split(Conv1×1(Xfreq)),  Q, K, V ∈ℝC×H′￼×W′



/421                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
To achieve linear complexity 𝒪(C ⋅H′￼W′￼) , Q , and K are normalized independently along orthogonal spatial
axes:

                             Qattn = SoftmaxW′￼(Q),   Kattn = SoftmaxH′￼(K ) .
Spatial dimensions are then contracted to aggregate a global channel descriptor Cc ∈ℝ for each channel
c ∈{1,…, C}, which modulates Qattn to produce the global attention map Oattn:
                         H′￼ W′￼
             Cc = ∑ ∑ Kattn(c, h, w) ⋅V(c, h, w),   Oattn(c, h, w) = Cc ⋅Qattn(c, h, w) .
                    h=1 w=1
Finally, a 3 × 3 depthwise convolution (DWConv3×3) followed by a 1 × 1 point-wise projection injects
localized neighborhood context, yielding the refined bottleneck output via a residual connection:

                                                                                                                                    .                  Y = FG-DSA(X ) = X + Conv1×1(DWConv3×3(Oattn))
• Split( ⋅): Channel-wise partitioning operator dividing the 3C -chan
  - rev_ev_626c53f301e3b9efab434e7d · wrk_6cb02993ae44484834742dc7 · parsed_b8708d6d8277780c26131951 [16000, 24000): nel projected tensor equally into Query
  (Q), Key (K ), and Value (V ) tensors.
• SoftmaxW′￼( ⋅), SoftmaxH′￼( ⋅) : Softmax normalization applied independently along the spatial width (W′￼)
  and spatial height (H′￼) dimensions, yielding normalized attention weights Qattn and Kattn .
• c ∈{1,…, C}: Channel index.
• h ∈{1,…, H′￼}, w ∈{1,…, W′￼} : Spatial row (height) and column (width) indices, respectively.
• Cc: Scalar global context descriptor aggregated for channel c.
• Oattn: Intermediate global attention feature map of shape C × H′￼× W′.
• DWConv3×3( ⋅): 3 × 3 Depthwise Convolution applying spatial filtering independently per channel to
  capture local neighborhood structure.

• Y: Final refined output tensor of the FG-DSA module, preserving the input dimensions C × H′￼× W′.

(III.3) Architectural Versatility Across Discriminative and Generative Backbones
Because FG-DSA preserves tensor dimensions (Y ∈ℝC×H′￼×W′￼) and requires no task-specific loss
modifications, it can be seamlessly inserted into the bottleneck or decoder stages of U-shaped encoder-
decoder architectures:

• Discriminative & Single-Step Generative U-Nets: FG-DSA is integrated directly at the encoder
  bottleneck to counteract deep-downsampling blur before decoder upsampling.

• Extension to Multi-Step Diffusion U-Nets: In iterative denoising diffusion frameworks, FG-DSA can be
  placed after skip-connection fusion and generalized with a time-conditioned frequency threshold:

                                                                                                                                                 .                   hl+1 = FG-DSA(UpSample(hl) + hskip),   rcutoff(t) = σ(Wt ⋅e(t) + bt)
•  hl: Input feature map coming from the preceding lower-resolution decoder stage l .
• hl+1: Refined output feature map of decoder stage l + 1 .
• UpSample( ⋅) : Spatial upsampling operator matching the spatial resolution of stage l + 1.
•  hskip: Skip-connection feature map routed directly from the corresponding encoder stage.

/521                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653

•  t ∈{0,…, T}: Current diffusion denoising time-step (ranging from maximum noise step T down to 0).
• e(t): Temporal embedding vector encoding diffusion step t .
• Wt, bt: Learnable projection weight matrix and bias parameter mapping e(t) to scalar logit.
•  rcutoff(t) ∈(0,1): Dynamic normalized cutoff radius conditioned on time-step t , enabling the model to
  suppress high-frequency noise early in denoising (t →T ) while sharpening structural edges near t →0.

IV. Models

(IV.1) Baseline U-Net Model Formulation

The baseline U-Net architecture is a symmetric lightweight encoder-decoder with skip connections to
preserve multi-scale spatial information.

(IV.1.1) Encoder Stage

Let X ∈ℝ3×H×W denote the input Red, Green, and Blue (RGB) image: H denotes the spatial height of the
input image in pixels, and W denotes the spatial width of the input image in pixels. The encoder consists of
three hierarchical convolutional stages that progressively downsample spatial resolution by a factor of 2 at
each stage:

                                                           H × W                                                                                     2   2 ,                                            ∈ℝ32×                   X1 = ReLU(BN(Conv3×3(X ))),  X1

                                                           H × W                                                                                     4   4 ,                                             ∈ℝ64×                  X2 = ReLU(BN(Conv3×3(X1))),  X2

                                                           H × W                                                                                      8   8 ,                                                ∈ℝ128×                  X3 = ReLU(BN(Conv3×3(X2))),  X3

where Conv3×3 denotes a standard 3 × 3 convolution with stride s = 2 and padding p = 1 , and BN
represents Batch Normalization.

(IV.1.2) Baseline Bottleneck and Decoder Stage

In the baseline U-Net, the bottleneck feature map X3 is directly routed to the decoder without frequency-
domain enhancement. The decoder progressively restores spatial resolution via transposed convolutions
while aggregating shallow feature maps through additive skip connections:

                                                                 H × W                                                                                              4   4 ,                                    + X2,  D2 ∈ℝ64×             D2 = ReLU(BN(ConvTranspose4×4(X3)))

                                                                 H × W                                                                                              2   2 ,                                    + X1,  D1 ∈ℝ32×             D1 = ReLU(BN(ConvTranspose4×4(D2)))

where ConvTranspose4×4 denotes a transposed convolution with kernel size 4, stride 2, and padding 1.

(IV.1.3) Segmentation Head

                                              for K semantic categories are generated by:The final prediction logits Ybase ∈ℝK×H×W

                                                                                                                           .                              Ybase = Conv1×1(ConvTranspose4×4(D1))

/621                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
(IV.2) U-Net with Proposed Frequency-Guided Depthwise Separable Attention (FG-DSA)

To prevent boundary degradation caused by repeated downsampling, we integrate the proposed FG-DSA
                                              H      Wmodule (formulated in Section III) directly into the encoder bottleneck ( C = 128, H′￼=     , and W′￼=     ):                                                                   8          8

                                                                                                             .                              XFG−DSA3    = ℱFG−DSA(X3)

(IV.2.1) 2D Real FFT High-Pass Prior

                                                                                                                                                                            ,For the 2D real fast Fourier Transform (2D real FFT), the spatial bottleneck representation X3 ∈ℝC×H′￼×W′
                       H      Wwhere channel dimensions C = 128, H′￼=     , and W′￼=    are transformed into the conjugate-symmetric                                 8          8
complex frequency domain. We can represent the 2D real fast Fourier Transform operator as:


                                                                                  2        ,                               ˜F(u, v) = ℱrfft2(X3),   ˜F(u, v) ∈ℂC×H′￼×(⌊W′￼⌋+1)
where ℱrfft2( ⋅) denotes the 2D Real FFT operator, ℂ represents the complex number space, and ⌊⋅⌋ is the
floor function.

Let u ∈[−1,1] and v ∈[0,1] represent normalized spatial frequency coordinates. The spectral radius from
the frequency center is given by

                                    R(u, v) =   u2 + v2 .

Given a predefined cutoff threshold rcutoff, the binary high-pass (HP) mask ℳHP(u, v) is defined as:

                        ℳHP(u, v) =                 {1,0,   ifotherwiseu2 + v2 > rcutoff,

where a mask value of 1 retains the high-frequency structural edge components beyond the cutoff radius, and
a mask value of 0 suppresses the low-frequency background harmonics.

Applying the high-pass mask suppresses low-frequency background information and retains sharp edge
components. The spatial high-frequency representation is recovered via Inverse 2D Real FFT ( ℱirfft2):

                                                                                                                  ,                                     ˜FHP(u, v) = ˜F(u, v) ⊙ℳHP(u, v)

                                                                          
  - rev_ev_92599df6d91554e99146ed00 · wrk_6cb02993ae44484834742dc7 · parsed_b8708d6d8277780c26131951 [24000, 32000):                                                 ,                                  Xhigh_freq = ℱirfft2( ˜FHP(u, v)) ∈ℝC×H′￼×W′
where ℱirfft2 is an inverse 2D Real FFT, and Xhigh_freq is the reconstructed spatial high-frequency
representation.

Let Conv1×1( ⋅) be a 1 × 1 convolution operation that learns channel-wise modulation weights from the
high-frequency representation to dynamically modulate high-frequency contributions. A Sigmoid gating
mechanism computes channel-wise modulation weights for residual fusion G:

                                                                                                               ,                    G = σ(Conv1×1(Xhigh_freq))
                                        Xfreq = X3 + G ⊙Xhigh_freq ,

where σ( ⋅) denotes the Sigmoid activation function, and ⊙ represents the element-wise product.


/721                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
(IV.2.2) Depthwise Separable Linear Attention

Queries Q, Keys K, and Values V are generated using a 1 × 1 point-wise convolution:

                    [Q, K, V] =                     Q, K, V ∈ℝC×H′￼×W′.                                 Split(Conv1×1(Xfreq)),

To avoid the quadratic 𝒪((H′￼W′￼)2) complexity of standard self-attention, Q and K are normalized along
orthogonal spatial dimensions:

                              Qattn = SoftmaxW′￼(Q),   Kattn = SoftmaxH′￼(K) .

                                                                                      for each channel c ,Spatial dimensions are contracted to construct a global channel descriptor Cc ∈ℝ1
reducing the attention complexity to a linear scale 𝒪(C ⋅H′￼W′￼) of the proposed attention mechanism with
respect to the spatial area (H′￼W′￼) , by passing the quadratic complexity 𝒪((H′￼W′￼)2) of standard self-
attention:

                                             H′￼ W′￼
                         Cc = ∑ ∑ Kattn(c, h, w) ⋅V(c, h, w),
                                     h=1 w=1
                                      Oattn(c, h, w) = Cc ⋅Qattn(c, h, w).

A 3 × 3 depthwise convolution followed by a 1 × 1 point-wise projection injects localized spatial context
into the attention map:


                                                                                                                                .                      XFG−DSA3    = X3 + Conv1×1(DWConv3×3(Oattn))

                  : The final output feature map tensor of the bottleneck layer after being enhanced by the• XFG−DSA3
                                                                                       .  proposed FG-DSA module (XFG−DSA3      ∈ℝC×H′￼×W′￼)
• X3 : The original input bottleneck feature map tensor fed into the FG-DSA module from the encoder stage
                                 .  (X3 ∈ℝC×H′￼×W′￼)
• Oattn : The intermediate output feature tensor generated by the Depthwise Separable Linear Attention layer
                                                                    .  in the previous step (Oattn ∈ℝC×H′￼×W′￼)
• DWConv3×3: A 3 × 3 Depthwise Convolution operator that applies spatial filtering independently to each
  feature channel, injecting localized spatial context with low parameter overhead.

• Conv1×1: A 1 × 1 Point-wise Convolution operator used to perform cross-channel linear projection and
  feature mixing.

(IV.2.3) Proposed Decoder and Loss Formulation

                                                        is passed to the proposed decoder stage:The enhanced feature representation XFG−DSA3

                     Dprop                =                                            + X2,                           2                        ReLU(BN(ConvTranspose4×4(XFG−DSA3     )))

                                                                                                                                                                  .                                                                                                     ))) +        Yproposed = Conv1×1(ConvTranspose4×4(ReLU(BN(ConvTranspose4×4(Dprop2                                                                  X1))

•                 : Enhanced bottleneck feature representation produced by the proposed FG-DSA module.  XFG−DSA3
/821                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
•           : Intermediate decoder feature representation obtained by upsampling the enhanced bottleneck  Dprop2
  features and fusing them with the encoder features X2.

•  Yproposed: Final predicted output generated by the proposed decoder.

• X2 : Encoder feature representation from the second stage, used for skip-connection fusion with the
  decoder features at the corresponding spatial resolution.

• X1: Encoder feature representation from the first stage, used for skip-connection fusion to recover fine-
  grained spatial details.

• ConvTranspose4×4( ⋅): A 4 × 4 transposed convolution operation, typically used to upsample feature
  maps and increase their spatial resolution.

• BN( ⋅): Batch Normalization, which normalizes feature activations to improve training stability and
  convergence.

• ReLU( ⋅): Rectified Linear Unit activation function, defined as ReLU(x) = max(0,x) , which introduces
  nonlinearity by setting negative values to zero.

• Conv1×1( ⋅): A 1 × 1 convolution operation used to map the decoder features to the desired number of
  output channels, such as the number of segmentation classes.

The network is optimized end-to-end using the standard multi-class cross-entropy loss ℒCE(Y, T) that
measures the discrepancy between the predicted class probability and the ground-truth labels, computed over
all spatial pixels N = H × W:

                                      N K−1             exp(Yi,k)                  ℒCE(Y, T) = −1         Ti,k log              ∑ ∑                                              ,                         N                                                  i=1 k=0       ∑K−1j=0 exp(Yi, j)

where Ti,k ∈{0,1} represents the ground-truth one-hot target indicator for class k at pixel index i , and Yi,k
is the predicted logit for class k at pixel i , representing the raw score before Softmax normalization.

V. Datasets

(V.1) Dataset 1 - CamVid Semantic Segmentation Benchmark

To assess discriminative dense prediction in Research Question 1, we use the Cambridge-Driving Labeled
Video Database (CamVid) (stonewst, 2026) as our first benchmark dataset. The data was captured from the
driver's point of view in a variety of complex urban street scenes and comprises high-resolution RGB
images, resized to 480 × 360, and dense pixel-level semantic annotation maps. As per the standard 11-class
split, with large homogeneous background classes such as sky, building, and road, and a number of thin,
high-frequency foreground classes such as pole, fence, pedestrian, bicyclist, and sign symbol, the dataset is
split into 367 training images, 101 validation images, and 233 test images, with model training and
quantitative evaluation conducted on the standard training and validation splits, respectively. The labeled
benchmark provides an unbiased evaluation of FG-DSA's ability to prevent boundary feature degradation
along the contours of slender objects.

(V.2) Dataset 2- Self-Constructed High-Frequency Image Restoration Dataset

To properly assess cross-task generalization to generative architectures in Research Question 2 without
introducing any domain shift, we create a second, task-specific dataset for high-frequency image restoration
and super-resolution reconstruction. It is built on the unlabeled urban street imagery, including 367 training

/921                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
pairs and 101 validation pairs, all resized to 480 × 360 pixels, and we apply a scripted degradation pipeline
to create the paired low-quality inputs and clean high-resolution targets. Each clean target is first
do
  - rev_ev_d9111f07b23555c17177add0 · wrk_6cb02993ae44484834742dc7 · parsed_b8708d6d8277780c26131951 [32000, 40000): wnsampled by a factor of 2 via area interpolation, then passed through a 5 × 5 Gaussian blur and upscaled
back to the original resolution via linear interpolation to simulate severe degradation of high-frequency
spatial content. The resulting self-constructed paired dataset is used to directly test FG-DSA's modular
capability to recover sharp structural textures and fine perceptual details of the original image during
generative upsampling.

VI. Result (Experiments and Analysis)

(VI.1) Analysis of the Hyper-Parameter Settings

To ensure reproducibility and computational efficiency, all experiments are run with fixed random seeds
(seed = 75 for model initialization and seed = 42 for data shuffling) under deterministic cuDNN execution.
The input images are resized to 480 × 360 and downsampled 8 × across 3 encoder stages to produce a
60x45 bottleneck feature map, which balances global context with low memory cost. Within FG-DSA, the
2D-FFT high-pass filter uses a normalized cutoff radius of rcutoff = 0.15 to suppress low-frequency
background illumination while retaining fine object contours, followed by a 3 × 3 depthwise convolution for
local refinement. Both the baseline and proposed models are trained for 15 epochs using the AdamW
optimizer (learning rate = 1 × 10−3 , weight decay = 1 × 10−4) with Automatic Mixed Precision (FFT
operations cast to FP32 for stability) to avoid overfitting on the 367-sample training set. Task-specific
configurations use a batch size of 32 for Research Question 1 segmentation, evaluated in the 3-pixel and 5-
pixel morphological edge bands, and a batch size of 16 for Research Question 2 generative restoration, using
a composite objective to balance pixel fidelity with high-frequency edge sharpness.

(VI.2) Baseline U-Net & U-Net with FG-DSA

Baseline U-Net and Segmentation U-Net with FG-DSA: For the semantic segmentation task in answer to
Research Question 1, we use the classic U-Net as our baseline (Baseline U-Net) and incorporate our FG-
DSA module into the U-Net bottleneck to create the Segmentation U-Net with FG-DSA.

Baseline U-Net and Generative U-Net with FG-DSA: For the generative reconstruction task in answer to
Research Question 2, we use the classic U-Net as our baseline (Baseline U-Net) and incorporate our FG-
DSA module into its bottleneck to create the Generative U-Net with FG-DSA.

(VI.3) Result of Research Question 1

We assess the ability of the frequency-guided prior within the FG-DSA module to improve the density of the
feature representations and to combat edge degradation in the model architecture. The epoch-by-epoch
training loss comparison (Table 2) & (Figure 2) is shown over 15 epochs. The empirical dynamics
demonstrate a clear two-phase optimization progression that validates the design of FG-DSA:

(1) Gating Parameter Warm-Up Phase (Epochs 0-4): Over the first four epochs, the baseline U-Net actually
has a slightly lower training loss than the proposed U-Net with FG-DSA (1.8152 vs 1.9108 at epoch 1,
0.9233 vs 0.9383 at Epoch 04), giving positive loss differences of +0.0956 and +0.0150, respectively. This is,
of course, the expected parameter warm-up period, during which the Sigmoid frequency gating learns to
filter out low-frequency noise and pick out high-frequency boundary components.

(2) Crossover and Superior Dense Representation (Epochs 5-15): At Epoch 05, we have a major crossover
with the proposed U-Net with FG-DSA model dropping to a loss of 0.8322, which is below the baseline U-
Net’s 0.8741 (negative loss difference of −0.0419). After that point, the baseline U-Net enters an
optimization plateau, with its loss dropping by only 0.2649 over the next ten epochs due to the model's
capacity and the spatial smoothing of the convolutions. The proposed U-Net with FG-DSA, on the other
hand, continues to optimize at a steady rate, its loss dropping by 0.3735 over the same period.

By Epoch 15, the proposed U-Net with FG-DSA achieves an overall loss floor of 0.4587, outperforming the
baseline U-Net (0.6092) with a substantial net loss reduction of 0.1505. This clearly demonstrates that
explicitly incorporating Fourier high-pass priors effectively resolves fine-scale spatial semantics and reduces

10/21                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
boundary blur, thereby overcoming the representation bottlenecks inherent in lightweight segmentation
networks.

Table 2
Epoch-by-Epoch Training Loss Comparison

         Epoch            Baseline U-Net           U-Net with FG-DSA             Loss Difference

            1                  1.8152                       1.9108                      Increase 0.0956

            2                  1.2129                       1.3234                      Increase 0.1105

            3                  1.0208                       1.0945                      Increase 0.0737

            4                  0.9233                       0.9383                      Increase 0.0150

            5                  0.8741                       0.8322                    Decrease 0.0419

            6                  0.8451                       0.7672                    Decrease 0.0779

            7                   0.8112                       0.7132                    Decrease 0.0980

            8                  0.7829                       0.6834                    Decrease 0.0995

            9                  0.7514                       0.6464                    Decrease 0.1050

           10                  0.7235                       0.6056                    Decrease 0.1179

            11                  0.7164                       0.5843                    Decrease 0.1321

           12                  0.6746                       0.5502                    Decrease 0.1244

           13                  0.6450                       0.5210                    Decrease 0.1240

           14                  0.6385                       0.4894                    Decrease 0.1491

           15                  0.6092                       0.4587                    Decrease 0.1505

Note. Ablation Study.

Figure 2
Epoch-by-Epoch Training Loss Dynamics





Note. Ablation Study.



11/21                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
Moreover, the visual predictions (Figure 3) strongly reinforce these quantitative findings and provide
intuitive evidence of enhanced spatial coherence. As shown in the second column, the baseline U-Net is
marred by severe spatial fragmentation and noisy misclassifications within the homogeneous areas, such as
misclassifying road pixels as building pixels. The U-Net with FG-DSA, on the other hand, produces clean,
continuous semantic regions that closely match the ground truth. Crucially, the high-pass Fourier prior
preserves thin linear edge features, such as continuous curb lines and lane markings along the road, which
are severed or blurred in the baseline U-Net output. The visual comparisons clearly demonstrate that the
frequency-guided attention mechanism effectively suppresses low-frequency noise and boundary
degradation, allowing lightweight backbones to maintain sharp structural contours.

Figure 3
Visual comparison between the baseline U-Net and U-Net with FG-DSA against Ground Truth





Note. Ablation Study.

To properly assess the impact of our FG-DSA, we look at both global semantic accuracy and fine-grained
spatial boundary integrity. Standard evaluation metrics computed across all semantic classes are prone to
denominator inflation due to large, easily segmented background classes, such as sky and flat road. These
large homogeneous regions have very little structural ambiguity, so gains in accuracy along complex object
boundaries are effectively diluted.

To reduce this background interference and isolate the high-frequency spatial improvements, we establish a
targeted boundary evaluation protocol that focuses on f
  - rev_ev_68f17c1d7e4848ffc84aee1a · wrk_6cb02993ae44484834742dc7 · parsed_b8708d6d8277780c26131951 [40000, 48000): ine-grained, high-frequency structural classes. We
also increase the morphological edge band width to ±5px to capture the full spatial transition zone, which is
susceptible to feature attenuation due to multi-scale downsampling.

As per the pixel-level and boundary-level performance comparison (Table 3) & (Figure 4), the inclusion of
FG-DSA results in consistent improvements in global pixel accuracy across all the samples. Sample 1 goes
from 76.6204% to 77.5961% (1,686 pixels fixed), Sample 2 from 77.0828% to 78.8397% (3,036 pixels
fixed), and Sample 3 from 77.00% to 79.0648% (3,568 pixels fixed). The overall boundary error reduction
across all classes is very modest (0.9985% to 2.4635%) because the denominator is inflated by the
smoothness of the background borders. The Hard-Class Boundary Error Reduction Rate (±5px), however,
improves substantially, achieving 11.6422% for Sample 1, 11.8777% for Sample 2, and 12.0574% for
Sample 3. It shows that the high-frequency spectral prior of FG-DSA is particularly effective at correcting
severe degradation along thin, fine object boundaries.





12/21                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
Table 3
Pixel-Level and Boundary-Level Performance Comparison

                                                               All-Class Boundary   Hard-Class Boundary
 Sample     Pixel Accuracy (%)       Total Error Pixels
                                                          Error (±5px)          Error (±5px)

            Baseline    U-Net with   Baseline  U-Net with   Baseline  U-Net with   Baseline   U-Net with
            U-Net     FG-DSA    U-Net    FG-DSA    U-Net   FG-DSA    U-Net    FG-DSA

    1       76.6204      77.5961     40,400     38,714      8,212      8,130       5,858       5,176

    2       77.0828      78.8397     39,601     36,565      8,244      8,074       5,986       5,275

    3       77.0000      79.0648     39,744     36,176      8,362      8,156       6,129       5,390

Note. Ablation Study.

Figure 4
Comparative Evaluation of FG-DSA on Individual Samples & Hard Boundaries





Note. Ablation Study.

The pixel-level error map analysis further supports these quantitative results. As shown in the visual
comparison (Figure 5). The baseline predictions (column 2, red error regions) exhibit substantial error
clustering along dense building silhouettes, tree contours, distant road margins, and fine-grained street
features. The error reduction maps (column 4) have the corrected pixels highlighted in green. The spatial
distribution of the green pixels shows that FG-DSA can correct large clusters of misclassified pixels along
structural boundaries, such as building boundaries, sidewalk edges, and the contours of slender foreground
objects.





13/21                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
Figure 5
Error Map Analysis and Spatial Error Reduction





Note. Ablation Study.

To investigate the inner mechanism by which FG-DSA mitigates boundary degradation, we examine the
bottleneck feature representations before and after integrating the module. Lightweight encoders generally
suffer from significant feature attenuation at deeper stages; as a result, activation maps become overly
smoothed along the thin, fine-grained contours of objects.

As detailed in the quantitative activation metrics (Table 4), evaluating mean feature intensities exclusively
along hard-class boundary zones (±5px band) reveals a substantial increase in feature response. The baseline
bottleneck has very low mean boundary responses, from 0.3082 to 0.3717. With FG-DSA, the mean hard
class boundary activation increases to 0.4099 (an increase of 10.2794%) in Sample 1, 0.3734 (an increase of
21.1611%) in Sample 2, and 0.4331 (an increase of 22.9595%) in Sample 3. This is a massive gain and
clearly demonstrates that FG-DSA dynamically injects high-frequency spectral priors into the deep layers
where local detail has been lost.

Table 4
Feature Heatmap & High-Frequency Activation Analysis

  Sample              Baseline U-Net                U-Net with FG-DSA           Improvement

     1                    0.3717                            0.4099                   Increases 10.2794%

     2                    0.3082                            0.3734                   Increases 21.1611%

     3                    0.3523                            0.4331                   Increases 22.9595%

Note. Ablation Study.

The feature maps (Figure 6) align with the quantitative improvements. The baseline model (column 2) is
extremely over-smoothed, with a very diffuse activation pattern dominated by low-frequency background
semantics and high-frequency boundaries (building edges, street lamps, fences, etc.) completely blurred out.
The FG-DSA-integrated model (column 3), on the other hand, produces sharp boundary localization with
high-contrast activation along fine-grained features before decoder upsampling. By selectively boosting
high-frequency spectral components at the bottleneck, we increase hard class boundary feature response by
up to 22.96%, effectively combating boundary degradation in lightweight segmentation networks.





14/21                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
Figure 6
Visualization of High-Frequency Feature Enhancement by FG-DSA





Note. Ablation Study.

Our evaluation (Table 5) shows that the frequency-guided prior in FG-DSA effectively boosts dense visual
representations and prevents boundary degradation in lightweight segmentation architectures. Including FG-
DSA yields a fairly good overall gain of +2.4200 percentage points in Global mIoU (from 37.3673% to
39.7873%). However, across the morphological ±5px boundary band, the gain is modest at +1.1964
percentage points (from 19.5847% to 20.7811%), as the denominator is heavily inflated by large background
regions that are very easy to segment. The module’s real impact is clear when you remove the background
and evaluate only the fine-grained, high-frequency structural classes. In that case, the Hard-Class Boundary
mIoU increases by 10.1422 percentage points, from 18.4731% to 28.6153%. This remarkable performance
leap shows that FG-DSA counters feature attenuation in lightweight encoders by injecting targeted high-
frequency spectral cues into deep bottleneck representations, directly preventing boundary over-smoothing
and preserving sharp contours along complex object perimeters.

Table 5
Impact of FG-DSA on Global and Boundary Segmentation Accuracy

               Metric                   Baseline U-Net     U-Net with FG-DSA       Improvement

                                                                                              Increases 2.4200
           Global mIoU (%)                 37.3673              39.7873
                                                                                          percentage points

                                                                                               Increases 1.1964
  All-Class Boundary mIoU (±5px) (%)        19.5847               20.7811
                                                                                          percentage points

                                                                                              Increases 10.1422
 Hard-Class Boundary mIoU (±5px) (%)        18.4731              28.6153
                                                                                          percentage points

Note. Ablation Study.





15/21                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
The segmentation predictions directly validate the quantitative metrics (Figure 7). As clearly demonstrated in
the baseline predictions (column 2), the U-Net without FG-DSA suffers from severe fragmented
misclassifications and structural over-smoothing along building silhouettes, tree-sk
  - rev_ev_b90fcd7d522fdf71c4825ca4 · wrk_6cb02993ae44484834742dc7 · parsed_b8708d6d8277780c26131951 [48000, 56000): y boundaries, and distant
street regions. In contrast, the inclusion of FG-DSA (column 3) successfully suppresses the noisy
background to produce well-contiguous semantic regions, whilst maintaining the sharp, well-defined
contours along the fine-grained structures, such as street lamps, pedestrians, and road boundaries, which are
in very close agreement with the ground truth (column 4). It demonstrates the effectiveness of the frequency-
guided prior in correcting boundary degradation in the lightweight network.

Figure 7
Visual Comparison of Segmentation Maps





Note. Ablation Study.


(VI.4) Result of Research Question 2

We investigate whether the proposed FG-DSA can generalize to generative architectures to improve the level
of spatial detail synthesized while still achieving an optimal accuracy vs. efficiency trade-off. The dataset
was pre-loaded into system memory, and we had a Generative U-Net as our baseline architecture. We
constructed the proposed variant by inserting FG-DSA into the U-Net bottleneck. Both networks were
trained end-to-end for 15 epochs using exactly the same hyperparameters and optimization schedules. In the
controlled benchmark, we evaluate the core bottleneck instantiation of FG-DSA with a fixed cutoff radius
(rcutoff = 0.15) on a single-step generative image restoration task, isolating the spatial-frequency
reconstruction gain without the complications of multi-step diffusion sampling schedules. Extending this to
time-conditioned rcutoff(t) within full iterative diffusion models is of course a very natural next step for
future deployment.

During training, both the U-Net baseline and the U-Net with FG-DSA showed smooth and stable
convergence over the 15-epoch period. The epoch-by-epoch training curve and performance comparison
(Table 6) & (Figure 8) show that the baseline U-Net starts at Epoch 1 with a training loss of 0.2457, a
validation PSNR of 17.9127 dB, and a high-frequency MSE of 0.1668. It finishes at Epoch 15 with a training
loss of 0.1156, a PSNR of 24.1974 dB, and a high-frequency MSE of 0.0811. The proposed U-Net with FG-
DSA starts at Epoch 1 with a training loss of 0.2595, a PSNR of 17.4538 dB, and a high-frequency MSE of
0.1686. It then rapidly improves in performance, reaching a training loss of 0.1175, a high-frequency MSE of
0.0737 at Epoch 14, and a PSNR of 24.5342dB with a high-frequency MSE of 0.0793 at Epoch 15.





16/21                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
Table 6
Epoch-by-Epoch Convergence Trajectory and Reconstruction Performance Comparison

                                Baseline                                U-Net with     U-Net with
                                             Baseline U-Net   U-Net with
                             U-Net                            FG-DSA    FG-DSA High-
 Epoch  Baseline Train Loss              High-Frequency   FG-DSA
                                Validation                                     Validation      Frequency
                               MSE       Train Loss
                     PSNR (dB)                        PSNR (dB)     MSE

   1           0.2457          17.9127         0.1668         0.2595        17.4538          0.1686

   2           0.1571          21.8036         0.1375         0.1514        21.4999          0.1383

   3           0.1426          22.8552         0.1107         0.1416        22.5334          0.1075

   4           0.1374          22.8948         0.1046         0.1374        23.0937          0.0927

   5           0.1294          23.4292         0.0874         0.1304        23.4719          0.0899

   6           0.1261          23.6784         0.0859         0.1274        23.7816          0.0945

   7           0.1222          23.6329         0.0882         0.1264        23.6755          0.0844

   8           0.1238          24.0451         0.0844         0.1217        23.9293          0.0803

   9           0.1192          23.7569         0.0790         0.1186        23.9288          0.0781

   10          0.1197          23.6757         0.0808         0.1194        23.3383          0.0897

   11          0.1239          23.5051         0.0755         0.1203        24.0476          0.0803

   12          0.1227          23.9581         0.0809         0.1208        23.9078          0.0853

   13          0.1186          24.2616         0.0770         0.1189        23.9740          0.0799

   14          0.1184          24.1779         0.0758         0.1178        24.2081          0.0737

   15          0.1156          24.1974         0.0811         0.1175        24.5342          0.0793

Note. Ablation Study.

Figure 8
Training Dynamics, PSNR Progression, and High-Frequency Loss Trajectories





Note. Ablation Study.

The generative performance benchmark and metric improvement analysis (Table 7) shows that FG-DSA
improves reconstruction quality and high-frequency detail preservation in the evaluated single-step image
restoration task, delivering a 0.3368dB improvement in peak signal-to-noise ratio (PSNR) from 24.1974 to
24.5342 and a 2.2125% reduction in high-frequency error, with MSE from 0.0811 to 0.0793, over the
baseline Generative U-Net. These results suggest that incorporating FG-DSA into the generative bottleneck
can improve reconstruction of fine spatial details and image fidelity, although these gains come with a
measurable increase in inference latency. The proposed model introduces a 6.08% increase in latency
compared with the baseline (Table 8).


17/21                                           Preprint: https://doi.org/10.48550/arXiv.2611.10653
Table 7
Generative Performance Benchmark and Metric Improvement Analysis

                                        PSNR               High-Frequency MSE

     Baseline Generative UNet (No FG-DSA)              24.1974 dB                      0.0811

   Proposed Generative UNet (With FG-DSA)             24.5342 dB                      0.0793

Note. Ablation Study.

Furthermore, in order to quantify the computational cost of the improvements in high-frequency detail, we
assess the model in terms of parameter count and single-image inference latency (Table 8). The baseline
Generative U-Net has 0.3075M parameters and an average inference latency of 11.9858 ± 0.0431ms per
image. FG-DSA increases the parameter count to 0.3913M, an absolute increase of 0.0838M (27.2687%).
The average inference latency is now 12.7142 ± 0.0457ms per image, an additional 0.7284ms (6.0773%).
Thus, FG-DSA incurs a non-trivial parameter overhead, though the absolute increase in inference latency is
relatively small in this case.

Table 8
Computational Efficiency and Structural Overhead Assessment

   Model Architecture    Params (M)   Parameter Overhead   Latency (ms/img)    Latency Overhead

  Baseline Generative UNet     0.3075       —            11.9858 ± 0.0431     —

 Proposed Generative UNet                    Increases in 0.0838                          Increases in 0.7284 ms
                              0.3913                             12.7142 ± 0.0457
      (With FG-DSA)                       (Increases by 27.2687%)                       (Increases by 6.0773%)


VII. Conclusion

(VII.1) Conclusion of Research Question 1

In Research Question 1, we investigated whether explicitly integrating a frequency-guided prior via the
proposed FG-DSA module can counteract edge degradation, overcome the deep representation bottleneck,
and enhance dense semantic feature representations in lightweight segmentation networks. Quantitative
dynamics and qualitative evidence from multi-stage optimization trajectories, targeted spatial boundary
protocols, bottleneck activation analyses, and full-resolution semantic segmentation benchmarks confirm the
design and effectiveness of the FG-DSA module.

Empirical optimization trajectories confirm that FG-DSA restructures deep feature learning via selective
filtering of spatial frequencies rather 
  - rev_ev_14a372651588971af6f46eb1 · wrk_4cc6f219b230012627509be2 · parsed_95578a69a9fa58bf6ce3c9bd [0, 8000): 
Hierarchical Prompt Injector for Domain Generalization Segmentation



Xin Kun Lin
††thanks: Equal contribution.
  
Ruoyu Guo††footnotemark: 
          
          
          
          
          
          
        

  
Jiaqi Guo

  
Maurice Pagnucco

  
Yang Song

E-mail {ruoyu.guo,jiaqi.guo}@student.unsw.edu.au


Affiliation: School of Computer Science and Engineering, University of New South Wales, Sydney, Australia

E-mail {xin_kun.lin,morri,yang.song1}@unsw.edu.au



Abstract

    
Domain Generalized Semantic Segmentation (DGSS) is a challenging task, as vision models often rely on low-level appearance cues that change across domains. In contrast, structural attributes exhibit cross-domain stability, motivating the use of structural priors for DGSS.
Existing methods use prompt learning to transfer such priors into DGSS models, but typically encode each class as a single holistic prompt. Moreover, these methods apply prompts uniformly to all pixels, offering no mechanism to adapt when only a subset of object regions is visible due to viewpoint changes, occlusion, and environmental variation. We address this with Spatial Hierarchical Prompts (SHP) that enrich each class with region-level geometric anchors capturing structural appearance from distinct viewing angles, ensuring complementary coverage under arbitrary viewpoints. Additionally, we propose the Hierarchical Prompt Injector (HPI), which enables spatially adaptive prompt injection in foundation models. HPI spatially grounds prompts by modeling their semantic relevance and spatial influence with visual features. Considering the difficulty of learning spatially and semantically aware prompt injection, we further introduce auxiliary supervision to align hierarchical prompts with their corresponding object regions. We achieve 70.62% and 72.74% mIoU on synthetic-to-real and real-to-real benchmarks, respectively. Code and checkpoints are released at https://github.com/MosukFate/HPI.

  



Keywords: 
Domain Generalization Semantic Segmentation Vision-Language Models Prompt Learning



1 Introduction



Domain generalized semantic segmentation (DGSS) aims to learn segmentation models from labeled source domains that can generalize to unseen target domains, where no target data are available during training [39]. Classical DGSS strategies, such as style augmentation [61, 64] and frequency-domain perturbation [47, 31, 6], seek to reduce the model’s reliance on appearance cues, but operate solely on low-level statistics without exploiting the underlying geometric structure of objects. Yet recent studies [12, 37, 20] have shown that structural attributes exhibit strong cross-domain stability, offering more reliable anchors for pixel-wise recognition. Accordingly, prompt learning in Vision-Language Models (VLMs) such as CLIP [38] has become a mainstream strategy for learning such structural attributes [66, 65, 26, 24].



 Refer to caption 
Figure 1: Class-level prompts (left) versus our Spatial Hierarchical Prompts (right). Class-level prompts encode each category as a single holistic sentence, producing diffuse attention that spreads across background regions. SHP decomposes each class into region-level prompts built from four complementary components: Region Cue, Part, Geometry, and Boundary Relation.


Recent prompt-learning methods construct textual prompts, such as class names [40, 35], short domain descriptors [23, 19], or learnable context tokens [66, 65], to guide VLM features toward domain-robust representations. However, these methods encode each category as a single holistic sentence, compressing the geometric diversity of a class into one embedding and discarding region-specific structural cues that remain stable across domains. As illustrated in Fig. 1, such class-level prompts produce diffuse attention that fails to distinguish object parts from the background, and the problem is amplified under occlusion where a single description cannot match the limited visible content. Moreover, existing methods either feed prompts only into the decoder without modifying backbone features [35, 19], or inject them into the encoder uniformly across all positions [40, 4], with no mechanism to control where prompt information influences dense visual features. Most also lack explicit supervision over prompt-to-region correspondences [5, 12, 48], leaving the spatial grounding of prompts uncontrolled. This spatial imprecision is further amplified by VLMs pretrained with image-level contrastive objectives [38], which inherently lack the ability to ground language onto individual patches [5, 35, 23]. These limitations raise a core question: how can we encode stable geometric cues at the region level and inject them adaptively when only parts of an object are visible?




We propose a VLM-based framework for DGSS that integrates region-level geometric prompts into visual representations in a spatially adaptive and content-aware manner. We realize this framework with Spatial Hierarchical Prompts (SHP) and the Hierarchical Prompt Injector (HPI). Specifically, SHP decomposes each class into a small set of region-level prompts from distinct viewing angles (e.g., front, side, and rear of a vehicle), each encoding complementary geometric cues, including discriminative parts, shape attributes, and boundary relations.
SHP provides stable geometric anchors that remain discriminative under distribution shift, because each regional description is tied to a semantically meaningful object part and emphasizes geometric structure and boundary relations, which are typically more stable across domains than low-level appearance.
To make these textual anchors effective for dense prediction, HPI converts SHP embeddings into patch-wise feature residuals and injects them into visual features in a spatially adaptive manner. Since VLMs lack the spatial precision to ground prompts onto individual patches [5, 35], we complement the VLM stream with a DINOv2 [34] spatial grounding branch, allowing HPI to inject semantic prompts with finer spatial support.




Within this two-branch injection framework, HPI controls not only whether a prompt is active at a given position, but also how strongly it modulates the features there. This is achieved through two complementary confidence maps. Semantic Alignment Confidence (SAC) measures the content-level relevance between each prompt and patch, determining whether a prompt should be active at a given position. Spatial Coherence Confidence (SCC) captures structural consistency across neighboring patches via a learned spatial confidence map, determining how much an active prompt modulates features while enforcing spatial coherence. We further introduce a Spatial Localization Loss to localize each region-level prompt to its corresponding object region, and a Semantic Consistency Loss to suppress responses from classes absent in the image. Our contributions are summarized as follows:





• 

We propose Spatial Hierarchical Prompts that decompose each class into region-level geometric anchors from distinct viewing angles. These prompts convert domain-invariant geometric structure into textual priors for pixel-level prediction under domain shifts.




• 

We develop the Hierarchical Prompt Injector, which adaptively controls whether and how much region-level prompts take effect via SAC and SCC. Our auxiliary losses, Spatial Localization and Semantic Consistency, directly supervise prompt-to-region alignment.




• 

HPI achieves state-of-the-art performance on synthetic-to-real (70.62 mIoU) and real-to-real (72.74 mIoU) DGSS benchmarks, outperforming strong single-foundation and multi-model baselines on average.










2 Related Work



Domain generalized semantic segmentation (DGSS) 
DGSS seeks to train on source domains and generalize to unseen targets without accessing target data [39]. Early work reduces the domain gap at the surface level through style randomization [64, 63, 22, 1, 36], fr
  - rev_ev_6560624dbeaf4a2c8b2c978c · wrk_4cc6f219b230012627509be2 · parsed_95578a69a9fa58bf6ce3c9bd [8000, 16000): equency perturbation [47, 31, 6, 10, 55], and texture diversification [28, 29, 25]. A complementary direction explores semantic invariance against style shifts directly in the feature space through domain-invariant feature learning [51, 37], hierarchical structural grouping [27, 18], and uncertainty-aware feature modeling [30, 11]. However, these methods typically rely on conventional backbones with limited pre-training scope, constraining the breadth of visual knowledge available for generalization.




The availability of pretrained large models [34, 38] has shifted the paradigm toward transferring their knowledge into DGSS, such as through parameter-efficient adapters [48, 7, 62, 58, 45, 21, 24] or multi-model fusion [5, 60, 12]. Among these, methods that inject rich semantics into visual features through VLMs [40, 35, 23, 5, 60] have demonstrated a clear advantage, as the semantic priors encoded in VLMs are inherently less sensitive to low-level appearance variation and thus provide more domain-invariant guidance for dense prediction. This motivates us to further exploit VLM semantics by designing spatially structured prompts and an adaptive injection mechanism that together push the boundary of semantic-guided DGSS.




Prompt learning for domain generalization 
Building on VLMs, prompt learning has become a widely adopted strategy for injecting domain-invariant semantic priors into visual representations [66, 65]. To enhance cross-domain robustness, some methods utilize prompts to diversify prompt content to simulate unseen domain shifts [15, 46, 2, 52, 49], disentangle prompt representations based on domain properties [14, 50, 3, 59, 23, 8, 26], or detect open-set categories [43, 9].
However, all these methods encode semantics at the class level and ignore spatially aligned and adaptive injection.




When extending prompt learning to semantic segmentation, a standard practice is to integrate textual semantics into the decoder stage, such as semantic prompt queries [33] or text-to-pixel attention [35]. However, these methods leave the most important visual encoder completely unguided by semantic priors. Therefore, recent approaches leverage prompt learning for the encoder, actively modulating intermediate visual features through pixel-text score maps [40], non-linear text-to-vision projections [4], or multi-scale feature alignments [57, 53]. Despite this progression, current frameworks exhibit two structural limitations: they rely on holistic class-level prompts that overlook intra-class spatial diversity, and they apply uniform semantic injection that risks negative transfer in background or occluded regions. Our work addresses both gaps through region-level geometric prompts and adaptive confidence-gated injection.



 Refer to caption 
Figure 2: (a) Hierarchical Prompt Injector. Region-level prompts serve as queries in cross-attention, and the resulting residuals are modulated by SAC and SCC before injection.
(b) Overall architecture. HPI augments the VLM backbone with SHP-guided residuals, while DINOv2 provides spatial features that are fused into the VLM stream for dense prediction.
(c) Supervision losses.  \mathcal{L}_{\text{spatial}}  aligns each prompt’s cross-attention map  \bar{\mathbf{A}}^{x}  with ground-truth segmentation masks, supervising prompt-to-region correspondences.  \mathcal{L}_{\text{semantic}}  supervises class-level logits  \hat{\mathbf{s}}  against binary class-presence labels.





3 Method



As illustrated in Fig. 2, we first generate SHP using an LLM and encode them with the VLM text encoder  E_{T}  to obtain structural prompt features  f_{SHP} .
Given an input image, the frozen VLM image encoder  E_{I}^{\text{vlm}}  extracts visual features  \mathbf{P}^{\text{vlm}}\in\mathbb{R}^{B\times N\times C}  as the primary backbone, where  B ,  N ,  C  denote the batch size, number of patches, and channel dimension. In parallel, we feed the same image  I  into a frozen DINOv2 encoder  E_{I}^{\text{dino}}  [34], producing features  \mathbf{P}^{\text{dino}}\in\mathbb{R}^{B\times N\times C}  that provide geometrically precise cues for spatial grounding in  E_{I}^{\text{vlm}} .
 \mathbf{P}^{\text{dino}}  is fused into the VLM stream through linear adapters [21], allowing fine-grained spatial structure to continuously refine VLM representations.
At deep layers of  E_{I}^{\text{vlm}}  and  E_{I}^{\text{dino}} , HPI applies cross-attention between  f_{SHP}  and  \mathbf{P}^{x} , where  x\in\{\text{vlm},\text{dino}\} , to produce prompt-guided residuals  \Delta\mathbf{P}^{x}  that carry region-level geometric cues grounded onto each spatial position.
Two patch-wise confidence maps, SAC and SCC, selectively reweight the prompt-guided residual, ensuring that the updates are semantically relevant and spatially coherent. Finally, we introduce a Spatial Localization Loss  \mathcal{L}_{\text{spatial}}  to encourage each region-level prompt to attend to its ground-truth object region, and a Semantic Consistency Loss  \mathcal{L}_{\text{semantic}}  to suppress activations of classes absent from the image.
Multi-scale features from both  E_{I}^{\text{vlm}}  and  E_{I}^{\text{dino}}  are concatenated and decoded by a Mask2Former head [13] to predict segmentation results.




3.1 Spatial Hierarchical Prompts



Class-level holistic prompts provide a single textual anchor per category. However, in real driving scenes, viewpoint changes and inter-object occlusion routinely hide large portions of an object. A single global description therefore cannot reliably match the visible content. Our key idea is to decompose each class into a small set of region-level prompts that capture complementary geometric facets, so that at least one prompt remains aligned with the visible content under arbitrary viewing conditions. We design textual prompts that (1) cover complementary spatial regions of the object and (2) encode appearance-invariant geometric cues within each region. To achieve this, we define  R  regional prompts per class  c_{i} :  \mathcal{D}_{i}=\{d_{i}^{(r)}\}_{r=1}^{R} , where each  d_{i}^{(r)}  describes a spatial region chosen to form a minimal partition of the object (e.g. front/side/rear for a vehicle). As illustrated in Fig. 1, we further design each prompt  d_{i}^{(r)}  using four complementary elements that define both the geometrical location and structural information of an object region: [Region Cue] + [Part] + [Geometry] + [Boundary Relation].




The region cue anchors the viewing angle so that HPI can select the appropriate prompt in each  \mathcal{D}_{i}  at inference time. Part and geometry together identify a discriminative, appearance-invariant local structure. The boundary relation grounds the region relative to its neighbors, providing contextual cues that aid segmentation at object borders. For example, a rider prompt—“Head forms round helmet above handlebar boundary”—captures region-specific geometric cues that persist across domains. Each class is partitioned into  R  such complementary descriptions, ensuring that at least one remains aligned with the visible content under arbitrary viewpoint changes. We set  R{=}3  by default and validate this choice in Tab. 3. Each prompt is wrapped in a unified template:




	
 \text{prompt}(c_{i},d_{i}^{(r)})=\text{``a photo of a }c_{i}\text{ which }d_{i}^{(r)}\text{''}. 	
	
(1)	





We generate all  K{=}C_{\text{cls}}{\times}R  prompts offline using an LLM with structured instructions specifying the four components for each class–region combination (see Supplementary for the full generation protocol and prompt list). The resulting structural prompt features  f_{SHP}\in\mathbb{R}^{K\times D}  are obtained by encoding each prompt once with the frozen VLM text encoder  E_{T} , where  D  is the text embedding dimension.






3.2 Hierarchical Prompt Injector Framework



Given  f_{SHP}  from Sec. 3.1, a key challenge is to turn these region-level descriptions into hierarchical, sp
  - rev_ev_817f18bd6b13bf69383aee49 · wrk_4cc6f219b230012627509be2 · parsed_95578a69a9fa58bf6ce3c9bd [16000, 24000): atially localized guidance for dense features. With only  f_{SHP} , directly reusing prior prompt-injection paradigms makes it difficult to exploit the region hierarchy. These previous methods typically treat text as a single global condition or as decoder-only queries, where the prompt signal is either absent from the feature extractor or applied without patch-specific selectivity. To address this, HPI employs cross-attention between prompt embeddings and patch tokens to generate prompt-conditioned residual updates  \Delta\mathbf{P}^{x} . As shown in Fig. 2(b), this spatially selective routing enables different region-level prompts to guide their corresponding visual patches effectively.




Hierarchical Prompt Injection 

We first prepare specific prompt embeddings for  E_{I}^{\text{vlm}}  and  E_{I}^{\text{dino}}  before injecting them into both encoders. Specifically, we zero-pad  f_{SHP}\in\mathbb{R}^{K\times D}  along the channel dimension to obtain  f_{SHP}^{\text{vlm}}\in\mathbb{R}^{K\times C} , since  E_{I}^{\text{vlm}}  and  E_{T}  are jointly trained with aligned representations. However, no such text-visual alignment exists in DINOv2, as it is trained with purely visual self-supervision. We thus project  f_{SHP}  into the DINOv2 feature space via Talk2DINO [4], a pretrained text-to-vision projection, yielding  f_{SHP}^{\text{dino}}\in\mathbb{R}^{K\times C} . We generate  f_{SHP}^{\text{vlm}}  and  f_{SHP}^{\text{dino}}  once before training and keep them fixed, incurring minimal cost.




For branch  x\in\{\text{vlm},\text{dino}\} , let  \mathbf{P}^{x}  denote the patch-token output at the designated injection layer. We compute cross-attention between  f_{SHP}^{x}  and  \mathbf{P}^{x} :




	
 \mathbf{A}^{x}=\mathrm{CrossAttn}(f_{SHP}^{x},\;\mathbf{P}^{x})\in\mathbb{R}^{B\times K\times N}, 	
	
(2)	





Finally, to generate the prompt-guided residual  \Delta\mathbf{P}^{x} , we compute the dot product between  \mathbf{A}^{x}  and its transpose, which is multiplied by the value  \mathbf{V}^{x}  in HPI cross attention:




	
 \Delta\mathbf{P}^{x}=(\mathbf{A}^{x})^{\!\top}\,\mathbf{A}^{x}\,\mathbf{V}^{x}\;\in\;\mathbb{R}^{B\times N\times C}. 	
	
(3)	


In Eq. 3,  (\mathbf{A}^{x})^{\top}\mathbf{A}^{x}  forms a prompt-induced patch routing matrix, where patches are strongly connected when they are co-activated by the same region-level prompts; multiplying this matrix with  \mathbf{V}^{x}  then aggregates visual values among prompt-related patches. This differs from standard cross-attention by routing visual-space information rather than directly injecting prompt-valued residuals.




Adaptive Injection 

Although cross-attention assigns data-dependent weights, the softmax normalization allocates non-zero mass to all keys, so the prompt-guided residual  \Delta\mathbf{P}^{x}  can still leak into patches where the described region is absent or heavily occluded, introducing spurious feature updates. Moreover, cross-attention lacks an explicit 2D continuity prior, providing no guarantee that highly activated patches form spatially coherent regions. We therefore compute two complementary patch-wise confidence weights, namely Semantic Alignment Confidence (SAC)  \mathbf{w}_{\text{SAC}}\in[0,1]^{B\times N\times 1}  and Spatial Coherence Confidence (SCC)  \mathbf{w}_{\text{SCC}}\in[0,1]^{B\times N\times 1} . These weights selectively re-weight  \Delta\mathbf{P}^{x} , suppressing misaligned patches while promoting spatially coherent refinement. Specifically, from the cross-attention in Eq. 2, we extract the head-averaged attention weights  \bar{\mathbf{A}}^{x}\in\mathbb{R}^{B\times N\times K} , which capture patch–prompt affinities.




	
 \mathbf{w}_{\text{SAC},b,n}=\max_{k\in[K]}\,\bar{\mathbf{A}}^{x}_{b,n,k}. 	
	
(4)	


Therefore, patches where no prompt is semantically relevant receive low  \mathbf{w}_{\text{SAC}} , suppressing erroneous injection.




However, SAC evaluates each patch independently, so a noisy patch may receive a high attention score when two objects share similar parts (e.g. wheels on trucks and cars), leading to undesirably high  \mathbf{w}_{\text{SAC}}  for misaligned patches. SCC addresses this by incorporating multi-scale 2D spatial context, allowing it to verify whether a high-SAC patch is supported by its local neighborhood rather than being an isolated spurious activation. Specifically, we concatenate  [\mathbf{P}^{x},\,\Delta\mathbf{P}^{x}]  and project it to a lower-dimensional bottleneck, then reshape the result to a 2D spatial grid and apply parallel convolutions at kernel sizes  1{\times}1 ,  3{\times}3 , and  5{\times}5  followed by a  1{\times}1  fusion convolution and sigmoid function, producing  \mathbf{w}_{\text{SCC}}\in[0,1]^{B\times N\times 1} . The three kernel sizes capture spatial context at different receptive fields, accommodating the large variation in object scale across driving-scene categories.




Since  \mathbf{w}_{\text{SAC}}  derives from attention statistics and  \mathbf{w}_{\text{SCC}}  derives from spatial convolutions, the two weights carry complementary information but may differ in magnitude. We introduce a learnable scalar  \beta=\sigma(\beta_{0})\in(0,1) , where  \sigma  is the sigmoid function and  \beta_{0}  is initialized to  0  so that  \beta  starts at  0.5 , to balance their contributions. The final prompt-enhanced features are




	
 \mathbf{P}^{\prime\,x}=\mathbf{P}^{x}+\bigl[(1{-}\beta)\,\mathbf{w}_{\text{SAC}}+\beta\,\mathbf{w}_{\text{SCC}}]\odot\Delta\mathbf{P}^{x}. 	
	
(5)	







3.3 Supervision for Prompt Alignment



The cross-attention in Eq. 2 produces prompt-to-patch correspondences, yet these correspondences may not accurately localize each region-level description without additional guidance, because VLMs trained with image-level contrastive objectives lack explicit patch-level alignment [5, 35]. We therefore introduce two auxiliary losses that supervise these correspondences at complementary granularities:  \mathcal{L}_{\text{spatial}}  aligns each prompt’s attention map with the ground-truth segmentation mask at the pixel level, while  \mathcal{L}_{\text{semantic}}  provides complementary image-level supervision that suppresses activations of classes absent from the image.




Spatial Localization Loss 
To ensure that HPI injects region-level cues only where the corresponding object actually appears, we use the ground truth label  y_{\text{seg}}  as target to constrain the attention weight  \bar{\mathbf{A}}^{x}\in\mathbb{R}^{B\times N\times K}  in HPI. This is because  y_{\text{seg}}  encodes exact object boundaries at each spatial position, while  \bar{\mathbf{A}}^{x}  determines how each prompt routes the residual  \Delta\mathbf{P}^{x}  to patches. Aligning the two forces the HPI to concentrate updates on the correct object regions.
Since  \bar{\mathbf{A}}^{x}  has  K  prompt-level entries per patch whereas  y_{\text{seg}}  is defined over  C_{\text{cls}}  classes, we first aggregate prompt-level affinities into a patch-wise class distribution  \boldsymbol{\pi}^{x}\in\mathbb{R}^{B\times C_{\text{cls}}\times H\times W}  that can be directly supervised by  y_{\text{seg}} .
Let  \mathcal{K}(c)  denote the  R  prompt indices for class  c . We compute  \boldsymbol{\pi}^{x}  by aggregating the regional attentions per class via log-sum-exp and normalizing across classes with a softmax:




	
 \boldsymbol{\pi}^{x}_{c}(n)=\frac{\exp(\mathrm{LSE}_{r\in\mathcal{K}(c)}(\log\bar{\mathbf{A}}^{x}_{n,r}))}{\sum_{c^{\prime}}\exp(\mathrm{LSE}_{r\in\mathcal{K}(c^{\prime})}(\log\bar{\mathbf{A}}^{x}_{n,r}))} 	
	
(6)	


where  \mathrm{LSE}  denotes  \log\!\sum\!\exp .
Finally, we upsample  \boldsymbol{\pi}^{x}  to the same shape as the segmentation label  y_{\text{seg}}  and compute the negative log likelihood loss between them







	
 \mathcal{L}_{\text{spatial}}=\sum_{x\in\{\text{vlm},\,\text{dino}\}}\mathrm{NLL}((\boldsymbol{\pi}^{x})_{\uparrow},\;y_{\text{seg}}). 	
	
(7)	





Seman
  - rev_ev_f38358a43b0168117005ab39 · wrk_6468ac695ba814b60c7e84bd · abs_2aa0c51e00ba2f15ebcc169c [0, 1672): Deformable convolution networks have recently become popular for many computer vision tasks, especially for semantic segmentation, because of their exceptional capabilities in dynamic spatial modeling. However, due to the dense deformable offsets and the lack of longer-range dependencies, they can not fully adopt proper and precise deformations for feature representations. To tackle the issues, in this paper, we propose Enhanced Deformable ConvNets (EDCN) for semantic segmentation. Specifically, a novel Enhanced Deformable Convolution (EDC) is exploited in the decoder, which integrates the Center-invariant Offset Module (COM) and Edge-aware Mask Module (EMM). The COM employs larger kernels and eliminates deformations at the kernel center, obtaining offsets that are more in line with the target from richer spatial information. Concurrently, the EMM obtains the significance of image content via Sobel edge detection, then selectively applies deformations based on the content significance, minimizing unnecessary deformations associated with relatively less important information, thereby avoiding impact from less informative regions. Experiments show that EDC outperforms state-of-the-art deformable convolution variants, including Deformable ConvNets V1-V4 and Entire Deformable ConvNets, across mainstream segmentation datasets with various decoder settings. Moreover, ablation studies confirm the effectiveness of each component. In addition, visualizations illustrate that EDC enhances spatial adaptation and target focus. We further analyze the extendibility of EDC to larger kernels on the image classification benchmark. Code will be publicly released.
  - rev_ev_64b859d53cc4fc24999f8aee · wrk_4f1e6af7ffc71c7396920c87 · abs_71f66071b50287b37f16dce4 [0, 1837): Standard dense visual prediction architectures scale representation capacity by stacking deep feedforward decoders (6-16 transformer layers with 50M-200M parameters). This explicit layer stacking brings substantial activation memory overhead during backpropagation, requires high off-chip memory bandwidth for non-tied weights, and uses static computational allocation that cannot adapt to spatial image complexity. We propose loopxDINO, which replaces physical decoder depth with iterative latent reasoning. It has two decoupled components: (1) a frozen DINOv2-Base backbone extracting spatial features in one forward pass and caching static Key-Value representations in GPU memory; (2) a compact weight-tied Looped Cross-Attention Decoder (7.96M core, 14.85M total trainable parameters) that recurrently updates queries across T iterations. Recurrence is stabilized by step-conditioned adaLN, LayerNorm-based hyper-ellipsoid manifold regularization, and learnable residual contraction damping. Intermediate mask predictions are fed back as spatial attention biases to guide queries toward ambiguous contours with no extra parameters. On Pascal VOC 2012 semantic segmentation with a single RTX 5060 Ti 16GB GPU, loopxDINO (T=2) achieves 85.66% mIoU and 65.01% Boundary IoU. It outperforms 6-layer DINO-Trans6L (54.06M params) by +1.09% mIoU and +7.41% Boundary IoU with 72.5% fewer parameters. Compared to 4-layer DINO-FCN4L probe (2.43M params, 83.82% mIoU), loopxDINO improves boundary delineation by +6.43% bIoU and occlusion resilience by +6.76% mIoU (60% patch masking). With Adaptive Computation Time (ACT), it reaches 87.3 FPS and retains 29.64% mIoU under 60% occlusion (+5.83% over DINO-Trans6L). Source code, pre-trained weights and evaluation suites are open-sourced under Apache 2.0 at https://github.com/loopxDINO/loopxDINO
  - rev_ev_ee89634c49a56de5547419f1 · wrk_4cc50ba8863dc5b38dda27b2 · parsed_28c2b4c65482d11d7320a83c [0, 8000): 
Beyond Attention Maps: Understanding and Improving Medical MLLMs via Visual Values



Yichen Zhao
††thanks: Equal contribution.
Affiliation:  School of Biomedical Engineering, Division of Life Sciences and Medicine, USTC

Affiliation:  MIRACLE Lab, Suzhou Institute for Advance Research, USTC

Affiliation:  Jiangsu Key Laboratory of Multimodal Digital Twin Technology, Suzhou, Jiangsu, China 215123

  
Fenghe Tang11footnotemark: 
          1
          
          
          
          
          
          
          
        

Affiliation:  School of Biomedical Engineering, Division of Life Sciences and Medicine, USTC

Affiliation:  MIRACLE Lab, Suzhou Institute for Advance Research, USTC

Affiliation:  Jiangsu Key Laboratory of Multimodal Digital Twin Technology, Suzhou, Jiangsu, China 215123

  
Wenxin Ma

Affiliation:  The University of Texas at Austinqiuzyc@mail.ustc.edu.cn fhtan9@mail.ustc.edu.cn skevinzhou@ustc.edu.cn

  
Rongsheng Wang

Affiliation:  School of Biomedical Engineering, Division of Life Sciences and Medicine, USTC

Affiliation:  MIRACLE Lab, Suzhou Institute for Advance Research, USTC

Affiliation:  Jiangsu Key Laboratory of Multimodal Digital Twin Technology, Suzhou, Jiangsu, China 215123

  
Zihao Wan

Affiliation:  School of Biomedical Engineering, Division of Life Sciences and Medicine, USTC

Affiliation:  MIRACLE Lab, Suzhou Institute for Advance Research, USTC

Affiliation:  Jiangsu Key Laboratory of Multimodal Digital Twin Technology, Suzhou, Jiangsu, China 215123

  
Shaohua Kevin Zhou
††thanks: Corresponding author.
Affiliation:  School of Biomedical Engineering, Division of Life Sciences and Medicine, USTC

Affiliation:  MIRACLE Lab, Suzhou Institute for Advance Research, USTC

Affiliation:  Jiangsu Key Laboratory of Multimodal Digital Twin Technology, Suzhou, Jiangsu, China 215123



Abstract

    
Current MLLM methods largely focus on whether models attend to the right visual regions, implicitly treating spatial attention map as the primary key of effective visual perception. To examine this assumption, we introduce a medical VQA dataset with paired non-contrast (NC) and contrast-enhanced (CE) images that share corresponding anatomy while providing different cues. We show that this view is incomplete: across paired NC and CE medical images, MLLMs often exhibit similar attention patterns despite producing contrasting answers, while controlled bidirectional interventions induce substantially larger prediction changes on visual values than attention weights. These results identify the visual content retrieved through values as a critical factor in improving perception beyond spatial attention alone. Guided by this finding, we propose VIVID (VIsual Value Intervention Distillation), which uses enhanced visual values to identify and refine teacher corrections aligned with useful visual evidence to improve on-policy distillation from CE to NC images. Across six internal and external test sets, VIVID consistently outperforms existing on-policy distillation methods across different model scales and architectures, requires only NC images at inference, and maintains strong zero-shot performance on general-domain VQA benchmarks. The project page is available at https://qiuzyc.github.io/VIVID.

  










1 Introduction


 Refer to caption 
Figure 1: Visual values improve predictions more than attention maps. (a) [M] determines where to read, while [V] provides what is read. (b) Paired NC and CE images yield similar attention maps but different answers. (c) CE-to-NC interventions compare transferring [M] versus [V], with larger gains from [V] under both single-layer and all-layer replacement.


Multimodal large language models (MLLMs) can produce inaccurate responses when they under-attend to visual inputs or focus on irrelevant image regions [30, 14]. To improve visual understanding, prior work has strengthened attention to relevant image tokens, suppressed distracting visual tokens, or aligned attention with relevant regions [30, 14, 7]. These methods share a common focus: they shape the attention weights, denoted as [M], over visual tokens which can be visualized as a spatial attention map.
However, attention weights are only one half of the mechanism. As shown in Figure 1, panel A, while [M] determines where to attend, the visual value representations, denoted as [V], determine what information is retrieved: the attention readout is the [M]-weighted aggregation of [V] [20]. Existing guidance approaches regulate [M] while leaving [V] unexamined. Given that refining [M] yields only limited gains in grounding accuracy, this raises a question: Is visual grounding limited by where the model looks, or by what it retrieves?




Answering this question requires disentangling spatial attention patterns from the visual information available at the attended locations. Paired non-contrast and contrast-enhanced medical images provide a natural testbed for this purpose: they offer anatomically corresponding views while differing in the visual cues revealed by contrast enhancement [47, 13]. Leveraging this property, we construct a paired medical VQA diagnostic dataset spanning three anatomical sites and two imaging modalities, where registered image pairs allow the same patient and question to be examined under different visual evidence conditions. Across these paired views, we find that the same model can answer incorrectly from a non-contrast image yet correctly from its enhanced counterpart, despite exhibiting similar spatial attention distributions, as shown in Figure 1, panel B. This discrepancy suggests that where the model attends alone cannot fully explain its grounding behavior, motivating us to examine what visual information is retrieved at the attended locations and to leverage the enhanced view as a source of privileged visual supervision.




Leveraging the spatial correspondence between paired scans, we disentangle [M] and [V] through bidirectional substitution between NC and CE views, with the
CE-to-NC direction shown in Figure 1, panel C.




Across multiple benchmarks, replacing [V] produces larger changes in model predictions than [M], with directionally consistent effects: enhanced values increase support for the correct answer in the non-contrast branch, while non-contrast values reduce it in the enhanced branch. These controlled interventions indicate that the performance gap between the two views is driven primarily by differences in the visual information carried by [V], rather than by differences in spatical allocation encoded by [M].
In other words, what the model retrieves can matter more than where it attends.




Motivated by these findings, we investigate how enhanced visual values can guide knowledge transfer from a contrast-enhanced teacher to a non-contrast student. While an enhanced-image teacher can provide richer supervision, privileged information does not necessarily translate into effective student supervision, as shown in prior work on thinking models [17]. In our setting, this motivates examining whether the teacher’s corrections align with the student’s response to answer-relevant visual evidence.
To allow reasonable [V]-enhanced distillation, we build on on-policy self-distillation (OPSD) [57] and propose VIVID (VIsual Value Intervention Distillation). We introduce an auxiliary branch that shares the student’s non-contrast input and generated answer prefix, while incorporating paired enhanced visual values [V] into the visual readout at attended image locations. The resulting prediction shift captures the student’s response to enhanced visual evidence and serves as a reference direction for the teacher’s correction. We project the enhanced-image teacher’s correction onto this direction and retain the positively aligned component as the principal distillation target. At inference, only the non-contrast student is required. Experiments on diverse VQA datasets show that VIVID consistently outperform
  - rev_ev_772e6c3ce1956c6b0e9b447e · wrk_4cc50ba8863dc5b38dda27b2 · parsed_28c2b4c65482d11d7320a83c [8000, 16000): s off-the-shelf MLLMs and on-policy distillation baselines.




Our contributions are summarized as follows:





1. 

Revealing what models retrieve beyond where they attend.
We establish the first paired medical VQA setting with registered NC and CE scans across three anatomical sites and two imaging modalities. Controlled interventions show that visual values [V] have a substantially greater influence on predictions than attention weights [M]., revealing retrieved visual content as a critical factor beyond spatial attention patterns.




2. 

Visual value-guided distillation for non-contrast inference.
We propose VIVID, which uses enhanced visual values to better identify relevant teacher corrections and guide knowledge transfer from contrast-enhanced to non-contrast images, while requiring only non-contrast images at inference.




3. 

Effective and generalizable medical VQA.
Extensive experiments across anatomical sites, imaging modalities, and MLLMs architectures demonstrate consistent improvements over existing off-the-shelf MLLMs and on-policy distillation approaches, together with strong zero-shot performance on general-domain VQA benchmarks.










2 Related Work



2.1 Attention and Visual Information in MLLMs



A major line of work improves visual understanding in MLLMs by directing attention toward relevant image regions. PAI amplifies image-token attention with contrastive logit correction [30], while DAMRO suppresses high-attention background outliers [14]. In medical VQA, Localize-before-Answer localizes pathological regions to guide answer generation [36]. These approaches emphasize where models attend, leaving the answer-relevant content retrieved at those locations less directly examined. Earlier Transformer analyses also demonstrate that attention weights alone do not characterize token contributions, highlighting the role of transformed value-vector norms [20]. We examine this distinction through paired NC–CE medical images with corresponding anatomy but different diagnostic cues. Despite similar spatial attention patterns, models can produce different answers across views; controlled interventions further reveal that visual values transfer the CE answer advantage more effectively than attention weights. This finding motivates using enhanced visual values to guide learning from non-contrast images.






2.2 Distillation with Privileged Visual Information



Contrast administration adds cost and risks adverse reactions [21], motivating knowledge transfer from enhanced to non-contrast images. Prior work focuses on segmentation: HAD-Net distills full-sequence MRI knowledge into a student without post-contrast inputs [49], while EGTA-KD transfers enhanced-image knowledge to non-contrast tumor segmentation [56]. Such transfer remains less explored in generative medical VQA. On-policy distillation aligns teacher and student predictions along student-generated sequences [2]. Vision-OPD transfers crop-conditioned perception to a full-image student [54]. VA-OPD uses original/degraded-image comparisons to reweight rollouts and balance token groups [29], while Med-OPD uses answer-aware hints to emphasize medically relevant tokens and trajectories [41]. While these approaches improve distillation by adjusting the importance of supervision based on visual dependence or task-relevant evidence, they do not explicitly assess whether teacher corrections align with the student’s response to privileged visual information. In contrast, VIVID intervenes on visual values using paired CE images to obtain an evidence-induced prediction direction, then retains the positively aligned component of the teacher’s correction to construct refined distillation targets.








3 Diagnostic Analysis of Visual Understanding



To examine whether visual understanding is limited by where the model looks or by what information it extracts, we first introduce a paired non-contrast and contrast-enhanced medical VQA dataset (Sec. 3.1). We then analyze attention patterns and perform controlled attention map and value interventions to assess their respective roles in answer prediction (Secs. 3.2 and 3.3).




3.1 Paired Diagnostic Dataset Construction



We construct a paired medical VQA dataset covering liver CT, brain MRI, and breast MRI.




Data Sources. For liver CT, we use MCT-LTDiag [51] for training and internal evaluation and TriALS [10] for external evaluation. For brain MRI, we train and internally evaluate on cohorts including UPENN-GBM [5] and UCSF-PDGM [6] and other four datasets, with TCGA-GBM [45] and TCGA-LGG [39] held out for external evaluation. For breast MRI, we use Duke [44], I-SPY1 [34], and I-SPY2 [25] for training and internal evaluation and NACT [35] for external evaluation. All splits are patient-disjoint.
Detailed data sources, statistics, construction procedures, and ethics considerations are provided in Appendices A.1, A.2.




Task design.
We define three clinically motivated tasks: lesion identification, lesion characterization, and multi-region localization, covering both global and local visual discrimination. We construct QA and supporting evidence at the NC–CE pair level: questions and reference answers are derived from segmentation annotations, with the same question, options, and answer assigned to both views of each pair. Concise supporting evidence is generated jointly from the paired views, yielding responses in the Evidence: ... Answer: ... format. Samples undergo clinical quality review (see below). Detailed construction process is provided in Appendices A.3 and A.4.




Clinial quality assurance. We conduct radiologist-led review before and after full-scale data generation. During the pilot stage, a radiologist evaluates generated evidence for spatial consistency and factual accuracy with answer support using two five-point Likert scales. The findings guide revisions to the generation instructions to reduce unsupported inferences and preserve region-specific descriptions. After full-scale generation, the same radiologist reviews a 20% sample using the same criteria, obtaining mean scores of 4.6/5.0 and 4.5/5.0, respectively. Detailed procedures and dataset cases are provided in Appendices A.5 and A.6.



 Refer to caption 
Figure 2: Similar attention map, different answers. Paired NC and CE scans from liver, brain, and breast cases. In each example, the model exhibits similar attention patterns but answers incorrectly from the NC scan and correctly from the CE scan.




3.2 What Matters to Answering Quality



Given frozen models, our analysis focuses on attention to image tokens within the MLLM’s decoder during answer generation. At each prediction position, a textual query [Q] attends to image-token keys [K], producing spatial attention weights [M]. These weights aggregate the corresponding visual values [V] to form the visual contribution to the attention readout before the output projection.




Figure 3: Layer-wise attention patterns on liver CT. Blue and purple curves show the fraction of attention weight allocated to image tokens for NC and CE inputs (left axis). The orange curve shows cosine similarity between their visual attention maps (right axis). Shaded bands indicate 95% confidence intervals.



Finding 1: Spatial attention alone does not explain contrasting predictions.




We analyze attention maps in MLLMs on paired samples where the NC branch answers incorrectly while the CE branch answers correctly, with each branch generating independently. Despite the difference in prediction correctness, their spatial attention patterns remain remarkably similar. Qualitatively, Fig. 2 shows closely matched attention maps across liver CT, brain MRI, and breast MRI examples. Quantitatively, on liver CT, the fraction of attention assigned to image tokens follows nearly identical layer-wise trends between NC and CE inputs in both Qwen3-VL and MedGemma. Foreground attention maps also exhibit high cosine similarity after
  - rev_ev_f3a0dcbacf240191a9dcc463 · wrk_4cc50ba8863dc5b38dda27b2 · parsed_28c2b4c65482d11d7320a83c [16000, 24000):  excluding the black image background (Fig. 3). We observe consistent patterns on the brain and breast MRI benchmarks. These results suggest that differences in where the model attends alone do not explain the contrasting predictions between paired NC and CE views. Detailed protocols and results for brain and breast MRI are provided in Appendix B.1.




The similarity of NC and CE attention maps raises a natural question: if [M] does not explain their contrasting predictions, does the difference lie in the visual information carried by [V]? 






3.3 Visual Values Shape Answer Predictions



We answer above question through controlled, bidirectional exchanges of [M] and [V] between paired views.




Experimental setting.
To investigate the answer gap between paired NC and CE views, we focus on questions that frozen SFT models answer incorrectly from NC images but correctly from CE images. This subset allows us to test which component transfers the CE branch’s answer advantage. We exchange either [M] or [V] between paired branches while keeping the other component unchanged, and measure changes in correct-answer probability  P_{\mathrm{GT}}  and answer accuracy Acc. We report all-layer results on liver CT here. Analyses of other subsets defined by answer correctness, single-layer interventions, and results for brain and breast MRI are provided in Appendix B.2.





Finding 2: Predictions are substantially more sensitive to [V] than to [M].




Table 1 shows a clear asymmetry between [M] and [V]. Transferring CE values to the NC branch produces substantially larger gains than transferring CE attention weights, while transferring NC values to the CE branch causes substantially larger degradation. This pattern holds for both Qwen3-VL and MedGemma and across both evaluation protocols. The bidirectional effects indicate that [V] carries much of the answer-relevant difference between paired views that is not captured by their spatial attention patterns.




We further conduct a stress test to prove that the advantage of CE values does not merely depend on being combined with a well-formed NC attention map. After transferring CE values to the NC branch, we progressively perturb its image-attention weights with Gaussian noise while preserving nonnegativity and total image-attention mass. Even under attention weight perturbations, CE values retain gains over the original NC prediction and remain competitive with, or stronger than, transferring CE attention weight alone (Table 2). Although performance decreases as attention becomes noisier, this stress test shows that informative values remain beneficial even when spatial attention becomes less reliable. Thus, attention facilitates the use of visual values, but does not by itself account for their predictive advantage.




Table 1: Paired [M] and [V] exchanges on liver CT. [M] and [V] denote spatial attention weights and visual values. Results are reported in percentage points. Arrows indicate donor-to-recipient transfer. Red  \Delta  entries report [V] minus [M].



Model	
Swap	
 \Delta P_{\mathrm{GT}} 	
 \Delta Acc.	


CE \to NC	
NC \to CE	
CE \to NC	
NC \to CE	


Qwen3-VL	
[M]	
+1.39	
-1.61	
+22.36	
-8.02	


[V]	
+5.46	
-4.72	
+37.55	
-24.89	


 \Delta 	
+4.07	
-3.11	
+15.19	
-16.87	


MedGemma	
[M]	
+1.82	
-0.76	
+34.76	
-12.30	


[V]	
+3.69	
-4.67	
+57.75	
-32.09	


 \Delta 	
+1.87	
-3.91	
+22.99	
-19.79	






Table 2: Value transfer under attention perturbations on liver CT.
All interventions are applied to the NC branch.
The first two columns specify the sources of attention weights [M] and visual values [V]; noise is applied only to [M].
Changes relative to the original NC predictions are reported in percentage points.


[M]	
[V]	


Noise on
[M]
	
Qwen3-VL	
MedGemma	




 \Delta P_{\mathrm{GT}} 
	


 \Delta Acc.
	


 \Delta P_{\mathrm{GT}} 
	


 \Delta Acc.
	


CE	
NC	
0%	


+1.39
	


+22.36
	


+1.82
	


+34.76
	


NC	
CE	
0%	


+5.46
	


+37.55
	


+3.69
	


+57.75
	


NC	
CE	
25%	


+4.66
	


+34.60
	


+3.64
	


+54.55
	


NC	
CE	
50%	


+3.81
	


+32.07
	


+3.44
	


+49.20
	




Finally, we test the robustness of our findings across different basem models. We separately fine-tune NC and CE Qwen3-VL-4B models from the same initialization under identical training configurations. Despite this independent training, their foreground attention maps remain similar (mean cosine similarity: 0.651), and the same intervention pattern persists: exchanging [V] produces consistently larger bidirectional changes in correct-option probability and accuracy than exchanging [M]. Detailed results are provided in the Appendix B.3.




Together, these analyses show that spatial attention maps provide only a partial account of visual grounding and understanding: [M] determines where visual information is aggregated, but the answer-relevant differences between paired views are expressed more strongly in [V], which determines what information is retrieved.








4 Method


 Refer to caption 
Figure 4: Overview of VIVID.
All branches share prefixes from the non-contrast student’s rollouts. An auxiliary branch mixes paired enhanced-image values into attention-weight-selected visual positions. The induced prediction shift guides a positive projection of the teacher’s correction in centered log-probability space to construct the distillation target.


Building on our finding that visual values capture answer-relevant differences beyond spatial attention, we revisit how knowledge is distilled from a contrast-enhanced teacher to a non-contrast student. Existing distillation methods transfer the teacher’s prediction-level corrections without explicitly accounting for whether these corrections align with the enhanced visual evidence that benefits the student [57]. We therefore extend on-policy self-distillation (OPSD) with Visual Value Intervention Distillation (VIVID), using enhanced visual values to refine targets construction.




As illustrated in Figure 4, an auxiliary branch injects paired CE visual values into the NC student along its on-policy trajectories, as described in Sec. 4.1. The resulting prediction shift captures the student’s response to enhanced visual evidence and serves as a reference direction for refining the target. We retain the positively aligned component of the teacher’s correction as the distillation signal, thereby using visual values to guide what is distilled rather than distilling them directly, as described in Sec. 4.2. The objective is in Sec. 4.3. At inference, only the NC student is required.




4.1 Paired Visual Value Mixing



At each decoder layer  \ell , the auxiliary branch computes attention weights from its current hidden states before the intervention. At prediction position  t , we average the weights assigned to each non-background image token across heads, rank these tokens by decreasing averaged weight, and select the smallest set whose cumulative weight reaches at least a fraction  \tau  of the total over non-background image tokens. The selected set  \mathcal{S}_{\ell,t}  is shared across heads. For each head  h , we modify the attention output at position  t  as




	
 \widetilde{o}^{\mathrm{aux}}_{\ell,t,h}=o^{\mathrm{aux}}_{\ell,t,h}+\alpha\sum_{j\in\mathcal{S}_{\ell,t}}M^{\mathrm{aux}}_{\ell,t,h,j}\left(V^{T}_{\ell,h,j}-V^{S}_{\ell,h,j}\right), 	
	
(1)	


where  M^{\mathrm{aux}}_{\ell,t,h,j}  is the attention weight assigned by prediction position  t  to image token  j ,  V^{S}  and  V^{T}  are the paired NC student and CE teacher visual values, and  \alpha\in[0,1]  controls the mixing strength. The outputs  o^{\mathrm{aux}}  and  \widetilde{o}^{\mathrm{aux}}  correspond to the head outputs before and after intervention, respectively. This replaces each selected value in the weighted aggregation at position  t  with  (1-\alpha)V^{S}+\alpha V^{T} , keeping the current attention weights unchanged. Applying this operation across all decoder layers yields  p_{\mathrm{aux},
  - rev_ev_d6c9a78bcf70947f7d415b1c · wrk_4cc50ba8863dc5b38dda27b2 · parsed_28c2b4c65482d11d7320a83c [24000, 32000): t}  under the same student-generated prefix. Its deviation from the original student prediction  p_{S,t}  guides target construction in the next subsection.






4.2 Response-guided Target Construction



We use the prediction shift induced by visual value mixing at the prediction position to guide teacher supervision. At each student-generated prefix, let  p_{S,t} ,  p_{T,t} , and  p_{\mathrm{aux},t}  denote the NC student, CE teacher, and auxiliary predictions. Each distribution is represented over the same  K+1  bins: the student’s top- K  tokens and a residual bin aggregating each distribution’s probability mass over remaining tokens.




In centered log-probability space, we define the teacher correction  r_{t}  and auxiliary response  u_{t}  as




	
 \displaystyle r_{t} 	
 \displaystyle=C\!\left(\log p_{T,t}-\log p_{S,t}\right), 	
	
(2)	


	
 \displaystyle u_{t} 	
 \displaystyle=C\!\left(\log p_{\mathrm{aux},t}-\log p_{S,t}\right), 	
	


where  C(v)=v-\operatorname{mean}(v) . We compute a numerically stabilized projection of  r_{t}  onto  u_{t} , retaining only positive alignment:




	
 d_{t}=\begin{cases}\displaystyle\frac{\max(0,r_{t}^{\top}u_{t})}{\|u_{t}\|_{2}^{2}+\varepsilon}\,u_{t},&\|u_{t}\|_{2}^{2}>\delta,\\[6.0pt]
0,&\text{otherwise},\end{cases} 	
	
(3)	


where  \varepsilon  stabilizes the denominator and  \delta  excludes negligible auxiliary responses. The distillation target is then




	
 q_{t}=\operatorname{softmax}\!\left(\log p_{S,t}+d_{t}\right). 	
	
(4)	


The target adjusts the student distribution along the auxiliary response direction when  \|u_{t}\|_{2}^{2}>\delta  and  r_{t}^{\top}u_{t}>0 ; otherwise,  q_{t}=p_{S,t} .






4.3 Distillation Objective



We train the NC student without value intervention to match the response-guided target  q_{t} . We additionally retain a weak CE teacher supervision term, whose weight increases as the relative magnitude of the retained correction decreases:




	
 w_{t}=\operatorname{clip}\!\left(1-\frac{\|d_{t}\|_{2}}{\|r_{t}\|_{2}+\varepsilon},\,0,\,1\right). 	
	
(5)	


The overall objective is




	
 \mathcal{L}=\frac{1}{|\mathcal{I}|}\sum_{t\in\mathcal{I}}\left[\operatorname{JSD}(p_{S,t},q_{t})+\lambda w_{t}\operatorname{JSD}(p_{S,t},p_{T,t})\right], 	
	
(6)	


where  \mathcal{I}  denotes valid response-token positions in the student-generated trajectories,  \operatorname{JSD}  is the Jensen–Shannon divergence [26], and  \lambda  controls the strength of CE teacher supervision. Both terms use the shared top- K -plus-tail representation. The targets  q_{t} , teacher distributions  p_{T,t} , and weights  w_{t}  are detached from gradient computation; only the NC student is updated.








5 Experiments and Results



Table 3: Comparison with general and medical MLLMs and on-policy distillation baselines on internal and external test sets. “+” denotes further training from SFT. Gray-shaded Average columns report separate unweighted means across the three internal and external test sets. Best and second-best available results within each Qwen3-VL block are bold and underlined, respectively. Double underlines identify the best available off-the-shelf result in each column across general and medical MLLMs.  \Delta  reports Ours minus the best-performing off-the-shelf MLLM in each column, considering both general and medical models, with red indicating improvement and blue indicating decline.


Model / Method	
Param.	
Liver Cancer	
Brain Cancer	
Breast Cancer	
Average	




Internal
	


External
	


Internal
	


External
	


Internal
	


External
	


Internal
	


External
	


General Off-the-Shelf MLLMs	


GPT-5.6 Luna [38]	
–	


50.72
	


44.90
	


46.98
	


47.06
	


47.52
	


47.04
	


48.41
	


46.33
	


Gemini 3.5 Flash [16]	
–	


54.26
	


51.82
	


68.24
	


67.14
	


64.01
	


57.65
	


62.17
	


58.87
	


DeepSeek-V4.1-Flash [9]	
552B	


44.54
	


53.58
	


55.25
	


55.41
	


53.05
	


49.63
	


50.95
	


52.87
	


Qwen3.8-Flash [42]	
–	


49.43
	


51.23
	


53.38
	


53.64
	


48.27
	


47.38
	


50.36
	


50.75
	


Qwen3.8-Max [43]	
2.4T	


52.60
	


56.98
	


57.06
	


54.91
	


54.70
	


52.07
	


54.79
	


54.65
	


Kimi K3 [18]	
2.8T	


49.66
	


55.57
	


53.26
	


53.99
	


52.26
	


52.01
	


51.73
	


53.86
	


Medical Off-the-Shelf MLLMs	


Lingshu-7B [52]	
7B	


42.20
	


43.14
	


47.41
	


47.64
	


50.92
	


47.86
	


46.84
	


46.21
	


HealthGPT-Pro-4B [27]	
4B	


44.08
	


37.51
	


42.63
	


42.98
	


38.86
	


38.48
	


41.86
	


39.66
	


HuatuoGPT-Vision [8]	
7B	


46.50
	


41.74
	


45.15
	


45.99
	


40.61
	


40.72
	


44.09
	


42.82
	


HealthGPT-Pro-8B [27]	
8B	


46.65
	


43.96
	


46.89
	


47.04
	


41.80
	


40.79
	


45.11
	


43.93
	


Lingshu-32B [52]	
32B	


37.00
	


38.69
	


46.86
	


48.52
	


46.17
	


47.59
	


43.34
	


44.93
	


Qwen3-VL-2B [3]	


Base	
2B	


43.41
	


37.51
	


42.91
	


41.00
	


40.33
	


41.54
	


42.22
	


40.02
	


SFT	
2B	


65.34
	


48.89
	


86.09
	


82.27
	


79.01
	


73.90
	


76.81
	


68.35
	


+ OPSD [57]	
2B	


63.98
	


47.60
	


86.13
	


82.13
	


79.29
	


73.62
	


76.47
	


67.78
	


+ Med-OPD [41]	
2B	


64.36
	


46.54
	


85.82
	


82.29
	


79.29
	


73.69
	


76.49
	


67.51
	


+ VA-OPD [29]	
2B	


62.85
	


46.66
	


86.03
	


82.05
	


79.32
	


73.49
	


76.07
	


67.40
	


+ VIVID (Ours)	
2B	


66.47
	


52.64
	


86.37
	


82.53
	


79.44
	


75.25
	


77.43
	


70.14
	


 \Delta  (vs. Best Off-the-Shelf)	
–	


 +12.21 
	


 -4.34 
	


 +18.13 
	


 +15.39 
	


 +15.43 
	


 +17.60 
	


 +15.26 
	


 +11.27 
	


Qwen3-VL-4B [3]	


Base	
4B	


43.48
	


39.39
	


44.44
	


44.81
	


44.39
	


42.90
	


44.10
	


42.37
	


SFT	
4B	


68.50
	


54.75
	


85.94
	


82.90
	


79.44
	


74.71
	


77.96
	


70.79
	


+ OPSD [57]	
4B	


70.01
	


55.33
	


86.09
	


82.35
	


80.35
	


74.58
	


78.82
	


70.75
	


+ Med-OPD [41]	
4B	


70.69
	


55.45
	


86.34
	


83.00
	


80.29
	


74.58
	


79.11
	


71.01
	


+ VA-OPD [29]	
4B	


70.99
	


55.80
	


86.34
	


82.43
	


80.19
	


74.92
	


79.17
	


71.05
	


+ VIVID (Ours)	
4B	


71.29
	


57.91
	


86.46
	


83.06
	


80.72
	


75.19
	


79.49
	


72.05
	


 \Delta  (vs. Best Off-the-Shelf)	
–	


 +17.03 
	


 +0.93 
	


 +18.22 
	


 +15.92 
	


 +16.71 
	


 +17.54 
	


 +17.32 
	


 +13.18 
	




5.1 Experiment Setup



Datasets. We evaluate models on our proposed paired diagnostic dataset covering liver CT, brain MRI, and breast MRI, using both internal and external test sets. All methods receive only NC images at inference. We further evaluate zero-shot generalization on VQA-RAD [24], SLAKE [28], PMC-VQA [55], and ChartQA [31].




Evaluation metrics. We report per-test-set answer accuracy and unweighted averages across the three anatomical sites, separately for internal and external tests. Cross-benchmark evaluation uses only closed-ended questions under each benchmark’s protocol, with an unweighted average of benchmark accuracies.




Implementation details. We fine-tune each backbone for two epochs, then train all on-policy distillation methods for one additional epoch from the same backbone-specific SFT checkpoint. Main comparisons use Qwen3-VL-2B/4B [3], with InternVL3-2B [58] and MedGemma-4B [46] used to assess applicability across architectures. For VIVID, we set  \alpha=0.5 ,  \tau=0.5 ,  K=100 , and  \lambda=0.1 . Further training details are provided in the Appendix C.1.






5.2 Main Results and Ablations



Performance on the paired diagnostic dataset. Table 3 compares general-purpose and medical MLLMs with post-training baselines. Among off-the-shelf models, Gemini 3.5 Flash achieves the highest internal and external average accuracies, outperforming all evaluated medical MLLMs in both averages. Our 4B model surpasses all evaluated off-the-shelf models on every test set, reaching 79.49% internally and 72.05% externally, while our 2B model exceeds the best off-the-shelf accuracy on five of six test sets. Among 
  - rev_ev_05ed9bb4d09c70f954159521 · wrk_4cc50ba8863dc5b38dda27b2 · parsed_28c2b4c65482d11d7320a83c [32000, 40000): on-policy distillation methods, VIVID ranks first on all six test sets at both scales. At 2B, it improves the internal and external averages over SFT, whereas OPSD, Med-OPD, and VA-OPD underperform SFT in both averages. At 4B, it exceeds the strongest competing on-policy distillation baseline by 0.32 and 1.00, respectively. Multi-seed stability results and a breakdown of accuracy by question type within the paired diagnostic dataset are provided in Appendix C.2.




Generalization across model architectures. We further evaluate our method on InternVL3-2B and MedGemma-4B using the liver CT benchmark (Table 4). Our method improves both internal and external accuracy over SFT and OPSD for both architectures. Together with the Qwen3-VL results, these gains support paired visual-value responses as a broadly applicable source of distillation guidance across distinct MLLM families.




Table 4: Evaluation across MLLM architectures on liver CT dataset. OPSD and our method further train the SFT model. Best and second-best results are bold and underlined, respectively.


Method	
InternVL3-2B [58]	
MedGemma-4B [46]	




Internal
	


External
	


Internal
	


External
	


Zero-shot	


42.65
	


34.82
	


43.86
	


37.16
	


SFT	


65.26
	


52.17
	


70.61
	


54.51
	


+ OPSD	


64.81
	


53.22
	


66.84
	


52.40
	


+ VIVID	


66.54
	


54.04
	


70.76
	


59.91
	




Table 5: Cross-benchmark generalization on medical and general VQAs. OPSD and our method further train the SFT model. Avg. denotes the unweighted mean accuracy across four benchmarks. Best and second-best results are bold and underlined, respectively.


Method	
VQA-RAD	
SLAKE	
PMC-VQA	
ChartQA	
Average	


Qwen3-VL-2B	


SFT	
62.50	
68.75	
47.10	
76.88	
63.81	


+ OPSD	
62.87	
68.27	
46.75	
76.96	
63.71	


+ VIVID	
63.24	
68.99	
47.50	
78.56	
64.57	


Qwen3-VL-4B	


SFT	
63.97	
74.04	
51.25	
81.92	
67.80	


+ OPSD	
64.34	
74.76	
50.85	
81.96	
67.98	


+ VIVID	
65.07	
73.80	
51.80	
84.20	
68.72	




Cross-task and cross-modality generalization. We evaluate the trained models on four additional VQA benchmarks spanning tasks and image modalities outside our post-training data, without further adaptation (Table 5). Our method achieves the highest average score at both model scales, outperforming SFT and OPSD on all four benchmarks at 2B and three of four at 4B. These gains suggest that paired medical supervision strengthens transferable visual question-answering capabilities beyond the specific tasks and acquisition conditions from which it is derived.




Ablation Studies. We evaluate three variants on the liver CT dataset at both 2B and 4B scales (Table 6): (1) Random Reg., which replaces foreground attention-guided selection with an equal number of randomly sampled image positions; (2) Alt. Attn., which constructs the auxiliary branch by mixing paired spatial attention weights instead of visual values; and (3) w/o Proj., which directly distills the auxiliary prediction. The full method performs best across all internal and external settings. Additional ablation studies, including efficiency analysis and sensitivity to other hyperparameters, are provided in Appendix C.3.




Table 6: Ablation study across Qwen3-VL on the liver CT dataset. Best and second-best results are bold and underlined, respectively.


Variant	
Qwen3-VL-2B	
Qwen3-VL-4B	




Internal
	


External
	


Internal
	


External
	


Random Reg.	


65.71
	


49.82
	


71.14
	


56.51
	


Alt. Attn.	


64.73
	


51.47
	


71.06
	


54.28
	


w/o Proj.	


66.24
	


51.70
	


70.99
	


57.33
	


VIVID	


66.47
	


52.64
	


71.29
	


57.91
	






5.3 Analysis of Distributions and Visual Values



We compare SFT, OPSD, and our method on the liver CT dataset using Qwen3-VL-2B and 4B, examining both predictive distributions and internal visual representations.




Task-critical probability allocation. We define margin selectivity (MS) as the difference in average token margin between medical-judgment spans and the remaining evidence tokens, where token margin is the top-1–top-2 probability gap. We additionally measure correct-option NLL over the full evaluation set. On questions answered incorrectly by all three models, we report the mean probability assigned to the correct option ( P_{\mathrm{GT}}^{\mathrm{err}} ). Our method achieves the best results on all three metrics at both scales (Table 7). These results reveal more selective confidence at task-critical positions alongside stronger support for correct answers, including those that remain unselected.




Visual representation changes. We assess alignment with the frozen SFT model’s enhanced-image visual values using cosine similarity and relative  \ell_{2}  distance over foreground visual values  V  and task-critical readouts  MV . For the attention readout  MV  comparison, we apply identical SFT-NC attention weights to all branches. Relative to OPSD, our method improves both alignment measures across all three depth groups, with larger changes generally beyond the early layers (Fig. 5a–d). Visual values also exhibit greater top-ten explained variance and lower effective rank, indicating a more concentrated spectrum (Fig. 5e,f). Thus, distribution-level distillation is accompanied by closer alignment with enhanced visual representations and a more compact spectral structure, without explicit feature-alignment or spectral regularization. Additional analyzes, case studies, and evaluation of generated evidence are provided in Appendices C.4 and C.5.




Table 7: Predictive-distribution analysis on liver CT dataset. Best and second-best values within each model scale are bold and underlined, respectively.


Metric	
Qwen3-VL-2B	
Qwen3-VL-4B	




SFT
	


OPSD
	


VIVID
	


SFT
	


OPSD
	


VIVID
	


MS(pp) \uparrow 	


4.92
	


4.99
	


6.64
	


1.21
	


1.22
	


2.45
	


NLL \downarrow 	


1.53
	


1.64
	


1.34
	


0.87
	


0.91
	


0.85
	


 P_{\mathrm{GT}}^{\mathrm{err}}(\%)\uparrow 	


6.45
	


6.23
	


8.21
	


13.89
	


12.09
	


14.75
	




Figure 5: Visual representation improvement relative to OPSD on liver CT dataset. Blue and purple denote Qwen3-VL-2B and 4B. Percentage changes relative to OPSD are grouped by decoder depth: (a–d) increased cosine similarity and reduced  \ell_{2}  distance to the enhanced-image reference for visual values and fixed-attention readouts; (e) increased top-ten explained variance; (f) reduced effective rank. Reductions are plotted as positive values.






6 Conclusion



We revisit visual understanding in MLLMs beyond spatial attention maps. Using paired NC and CE images, we show that similar attention patterns can lead to different predictions, while controlled interventions reveal that visual values exert greater influence on answer correctness than attention weights. Accordingly, VIVID uses the student’s response to enhanced visual values to refine teacher supervision for on-policy distillation. Experiments show consistent gains across anatomical sites, modalities, and model architectures. Our findings stress not only where MLLMs attend, but also what information they retrieve, offering a perspective on visual understanding and knowledge transfer.






7 Acknowledgment



Supported by National Natural Science Foundation of China under Grant 62271465, National Key R&D Program of China under Grant 2025YFC3408300, Basic Research Program of Jiangsu (No. BK20255001), Suzhou Basic Research Program under Grant SYG202338, and the Sanming Project of Medicine in Shenzhen under Grant SZSM202411033.













Supplementary Material 








Supplementary Contents




Table 8: Patient counts by source cohort and split. Int. and Ext. denote internal and external, respectively.



Source cohort	
Train	
Int. Test	
Ext. Test	
Total	


Liver CT	


MCT-LTDiag	
450	
50	
0	
500	


TriALS	
0	
0	
44	
44	


Brain MRI	


UPENN-GBM	
361	
42	
0	
403	


UCSF-PDGM	
242	
21	
0	
263	


CPTAC-GBM	
26	
7	
0	
33	


IvyGAP	
28	
2	
0	
30	


ACRIN-FMISO	
4	
0	
0	
4	


Addition
  - rev_ev_6b48f4bc087932c434b3fcbe · wrk_4e5acccc15168c8a4d440b88 · parsed_c1270594067dee9c9882c02f [0, 8000): 
Training Vision Transformers to Focus: Emergence of Spatial Attention Head Specialization



Yuji Nozawa

Affiliation: Kioxia Corporation

Email: yuji1.nozawa@kioxia.com

  
Yu-Chieh Lin

Affiliation: Kioxia Corporation

Email: yuchieh.lin@kioxia.com

  
Youyang Ng

Affiliation: Kioxia Corporation

Email: youyang.ng@kioxia.com



Abstract

    
Self-supervised learning in Vision Transformer models, such as DINO, enables robust visual perception without requiring labeled data by leveraging large-scale image datasets.
However, these models lack a focusing mechanism during training, resulting in perceptual representations that are often ambiguous or overly similar.
In this work, we introduce two visual focusing loss functions designed to establish correspondence between the model’s attention and specific regions within images.
Specifically, we leverage the multi-head attention mechanism within the model to selectively steer the model’s focus, leading to the emergence of spatial attention head specialization, characterized by diverse and spatially focused perceptual capabilities without requiring annotations.
Through both qualitative and quantitative evaluations, we demonstrate that our method substantially increases the spatial selectivity and diversity of attention heads, improving both interpretability and performance on dense prediction tasks such as zero-shot image segmentation.

  


 Refer to caption 
Figure 1: 
Comparison of attention maps produced by the DINOv2 trained model and our trained model. For each model, we show the attention maps averaged over the validation set of the ImageNet-1k (Russakovsky et al., 2015) and the attention maps obtained from a single example image.
Existing learned perceptual representations (left) in individual attention heads often tend to be ambiguous or overly similar within the example image and across images in the dataset, which limits their interpretability.
In contrast, our method (right) selectively steers the focus, leading to the emergence of diverse and spatially focused perceptual capabilities.
(Images: Visualization of 16 attention heads in the last layer of trained ViT-L/16-Reg model)


1 Introduction



Self-supervised learning has become a powerful paradigm in computer vision, enabling models to acquire rich and meaningful visual representations without the need for costly and time-consuming labeled data.
Among various architectures, ViT (Dosovitskiy et al., 2021) have attracted considerable attention for their remarkable ability to capture long-range dependencies and complex visual patterns within images.
Methods such as  DINO (DINO) (Caron et al., 2021) have demonstrated that large-scale unlabeled image datasets can effectively train ViT to produce robust and transferable visual features.
Despite these advances, a fundamental challenge remains: unlike supervised approaches that rely on explicit guidance via labels or self-supervised approaches that incorporate prior knowledge to guide attention, self-supervised ViT models without such explicit guidance or prior knowledge typically lack a focusing mechanism during training.
Consequently, the learned perceptual representations often tend to be ambiguous or overly similar across attention heads, which limits their discriminative capacity and interpretability.




Addressing this limitation is crucial for extending the applicability of self-supervised ViT,
particularly in tasks that require dense representations such as object segmentation and interpretability analysis.
To this end, we propose two visual focusing loss functions that establish correspondence between the model’s attention
and specific regions within images during training.
We refer to this correspondence as region-to-focus correspondence (ReFoCo).
The first loss, the inside-focus loss, is designed to align the model’s focus on local regions within images with the cropped images of these corresponding regions.
The second loss is inspired by weakly-supervised learning with masked images as proposed in Kumar Singh and Jae Lee (2017),
where masking forces the model to focus not only on the most discriminative object parts, but also on other regions.
Our proposed second loss, the outside-focus loss, is designed to achieve a similar effect in a self-supervised manner by associating partially masked images with the model’s focus on regions outside the masked parts.




Our approach leverages the multi-head attention mechanism in ViT to selectively steer the model’s focus,
and we find that diverse and spatially focused perceptual capabilities emerge in our trained model, as shown in Fig. 1.
Our method also substantially improves the model’s interpretability.




We conduct extensive qualitative and quantitative evaluations to validate the effectiveness of our approach.
The results demonstrate that incorporating our visual focusing losses substantially improves the model’s ability to localize
and differentiate between various image regions.
These improvements lead to higher zero-shot image segmentation performance, unsupervised object discovery performance, and multi-object image retrieval performance,
along with clearer and more interpretable attention maps, highlighting the practical advantages of our method.




We note that while the proposed losses encourage the emergence of diverse and spatially focused perceptual capabilities,
we observe a slight reduction in classification performance.
Accordingly, our results should not be interpreted as demonstrating universally stronger global or dense representations.
Rather, our method aims to introduce focusing mechanisms into self-supervised ViT learning without requiring annotations,
encouraging attention heads to capture diverse and spatially focused visual information.




Overall, our contributions are as follows:


• 

We identify the ambiguity and similarity of perceptual representations present in current self-supervised ViT models, which limits their interpretability.




• 

We present a new direction for introducing focusing mechanisms into self-supervised ViT learning without requiring annotations, using visual focusing loss functions that link representation learning more directly to visual understanding.




• 

We evaluate the performance of models trained using our visual focusing loss functions and demonstrate that they achieve higher zero-shot image segmentation performance, unsupervised object discovery performance, and multi-object image retrieval performance, while also producing more interpretable and meaningful attention maps.










2 Related work



Vision Transformers and self-supervised learning.



The advent of ViT (Dosovitskiy et al., 2021) has ushered in a paradigm shift in self-supervised learning.
Leveraging their global receptive fields and adaptive attention mechanisms,
ViT effectively capture long-range dependencies that conventional convolutional neural networks (Simonyan and Zisserman, 2015; He et al., 2016) typically struggle to model.
Techniques such as DINO (Caron et al., 2021) and iBOT (Zhou et al., 2022) have demonstrated that ViTs are effective at learning structured, semantically rich representations without the need for labeled data.
Remarkably, both DINO and its successor, DINOv2 (Oquab et al., 2024), shows that ViTs can generate attention maps closely aligned with object boundaries, suggesting an emergent capacity for dense visual recognition.






Visual focusing mechanisms.



However, existing self-supervised ViT methods often lack effective focusing mechanisms during training.
Consequently, multiple attention heads tend to converge toward similar activation patterns, producing ambiguous or redundant representations (Bhojanapalli et al., 2021).
Some approaches have attempted to mitigate this issue by promoting attention map diversification (Ren et al., 2025), employing block dropping (Bhojanapalli et al., 2021), or knowledge distillation (Wu et al., 2022) techniques to reduce redundancy.
How
  - rev_ev_67980b5c56f24ca4f54c80e4 · wrk_4e5acccc15168c8a4d440b88 · parsed_c1270594067dee9c9882c02f [8000, 16000): ever, these strategies are typically indirect, relying on architectural heuristics rather than explicitly designed loss functions that encourage interpretability or spatial differentiation.
Post-hoc explanation methods, such as attention rollout (Abnar and Zuidema, 2020; Jo et al., 2025) and gradient-based techniques (Selvaraju et al., 2017),
can reveal where the model focuses after training but do not influence the training dynamics.
Other efforts have introduced architectural modifications (Chen et al., 2023), add-on modules (Lee et al., 2021), or prior knowledge-guidance (Miao et al., 2022) to foster diversity across attention heads or enhance spatial localization.
Yet these methods often require supervision or additional annotations, limiting their applicability in fully self-supervised settings.




In summary, although current methods successfully capture global structure and high-level semantics, they often lack mechanisms that promote diverse, meaningful, and discriminative attention across different image regions.
The proposed visual focusing losses offer a principled approach to encourage spatial specialization, enhancing interpretability within self-supervised ViT frameworks.
Integrating such focusing mechanisms that shape attention during training is a relatively unexplored direction with the potential to link self-supervised representation learning to transparent and spatially grounded visual reasoning.






Visual prompt techniques.



Inspired by prompt engineering in natural language processing (Brown et al., 2020), a variety of visual prompts have been studied in computer vision
to intuitively modify the behavior of models in a visual manner (Kirillov et al., 2023; Yang et al., 2023; Shtedritski et al., 2023; Zhuang et al., 2024; Jia et al., 2022; Park and Byun, 2024; Yoo et al., 2023; Bahng et al., 2022; Nozawa et al., 2025).
In this work, to selectively steer the model’s focus, we leverage a visual prompting technique called  PHS (PHS) (Nozawa et al., 2025).
In PHS, the visual prompt is given as a set of binary values  R  assigned to each pixel in the image, where each value indicates whether it is included in the  ROI (ROI) or not.
This has the advantage that the shape of the ROI is not restricted.








3 Proposed method



We consider self-supervised learning settings, such as DINO (Caron et al., 2021), where teacher and student models are used and training is performed by minimizing a loss function between the two models.
To enable the model to acquire the ability to focus on the ROI, we propose to introduce two visual focusing loss functions as shown in Fig. 2.



 Refer to caption 
Figure 2: Overview of our proposed visual focusing loss functions  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}} .


First, we briefly introduce the PHS method (Nozawa et al., 2025) for modifying the model’s output using the ROI.
Once the ROI  R  is specified, the attention heads that produce the largest outputs of attention maps within the ROI are selected.
By applying the head selection method (Gong et al., 2021; Meng et al., 2022; Ni et al., 2024; Wu et al., 2022; Nicolicioiu et al., 2023; Basile et al., 2025) that emphasizes the outputs of the selected heads,
the model’s overall output is modified to align with the ROI.
Formally, let  H=\{1,2,\dots,h\}  denote the set of the heads, and let  i_{\mathrm{on}}\subseteq H  be the set of the selected heads.
The Multi-Head Attention in the last attention layer,  \mathrm{Linear}\left(\left[\mathrm{head}_{1},\mathrm{head}_{2},\dots,\mathrm{head}_{h}\right]\right) 
is then modified by replacing  \mathrm{head}_{i}  with  \mathrm{head}^{\mathrm{HS}}_{i} , defined by




	
 \displaystyle\mathrm{head}_{i}^{\mathrm{HS}} 	
 \displaystyle=\begin{cases}\mathrm{head}_{i}\times h/h_{\mathrm{on}}&\text{if $i\in i_{\mathrm{on}}$,}\\
0&\text{if $i\notin i_{\mathrm{on}}$,}\end{cases} 	
	
(1)	


where  h_{\mathrm{on}}=|i_{\mathrm{on}}|  is the number of the selected heads. As a result, for each input image  x , the model’s output  P(x)  changes to  P^{\mathrm{PHS}}(x,R) .




Inside-focus loss.



The first loss function aims to align the model’s focus on local areas within images with the cropped images of these corresponding areas.
For each training image  x , we designate a box  b_{x}  within the image as the ROI.
Then, the cropped image corresponding to the box, denoted as  x_{\mathrm{crop}} , is input to the teacher model.
Meanwhile, the entire image is input to the student model.
However, instead of simply providing the input to the student model, we apply the PHS (Nozawa et al., 2025) method, which enhances the intermediate outputs related to the ROI within the model as described above.
The inside-focus loss function  \mathcal{L}_{\mathrm{in}}  is defined as the cross-entropy loss between the outputs of the teacher and student networks:




	
 \displaystyle\mathcal{L}_{\mathrm{in}}=-\frac{1}{B}\sum_{x}P_{\mathrm{t}}(x_{\mathrm{crop}})\log P^{\mathrm{PHS}}_{\mathrm{s}}(x,R=b_{x}), 	
	
(2)	


where  B  is the batch size, the summation runs over the batch,  P_{\mathrm{t}}  denotes the softmax output of the teacher network, and  P^{\mathrm{PHS}}_{\mathrm{s}}  represents the softmax output of the student network with PHS visually prompting the box  b_{x}  applied.






Outside-focus loss.



To enable the model to focus not only on the most discriminative object or part but also on other regions, we introduce another loss function.
Similar to the inside-focus loss function  \mathcal{L}_{\mathrm{in}} , we designate a box  b_{x}  as the ROI for each image  x .
However, for the teacher model in this case, we input the image in which the region within the box is masked, denoted as  x_{\mathrm{mask}} .
For the student model, the entire image is input, similar to the case of  \mathcal{L}_{\mathrm{in}} . The difference is the use of PHS, which utilizes the external region of the box,  \bar{b}_{x} , as a visual prompt.
The outside-focus loss function  \mathcal{L}_{\mathrm{out}}  is then given by the following cross-entropy loss:







	
 \displaystyle\mathcal{L}_{\mathrm{out}}=-\frac{1}{B}\sum_{x}P_{\mathrm{t}}(x_{\mathrm{mask}})\log P^{\mathrm{PHS}}_{\mathrm{s}}(x,R=\bar{b}_{x}). 	
	
(3)	





We propose that by combining these visual focusing loss functions with conventional loss functions used in self-supervised learning, the model effectively acquire the ability to focus on various objects or regions within the images.








4 Experiments



4.1 Interpretability comparison of attention maps for conventional training methods



Since our training method utilizes attention maps via PHS, interpretability of the maps is crucial.
To determine the training method adopted in our method, we compare the attention maps of four different training methods:
DeiT III (Touvron et al., 2022), CLIP (Radford et al., 2021), DINOv2 (Oquab et al., 2024) and DINOv2 with registers (Darcet et al., 2024), utilizing publicly available pretrained models.
DeiT III is a label-supervised training method for ViT.
CLIP is a text-supervised training method using contrastive learning on image-text pairs.
DINOv2 with and without registers are self-supervised training methods to learn robust visual representations.
DINOv2 with registers extends DINOv2 by introducing additional register tokens to get rid of high-norm tokens in attention maps, which is called artifacts (Darcet et al., 2024).
More details about the pretrained models are described in Sec. C.1.
Figure 3 shows the average of the attention maps and the head mean of them on the validation set of ImageNet-1k (Russakovsky et al., 2015).
Artifacts are observed in the maps produced by DeiT III, CLIP, and DINOv2, which is consistent with Darcet et al. (2024), whereas the maps generated by DINOv2 with registers are clearer.
Based on this result and extended analysis presented in Sec. D.1, we adopt DINOv2 with registers as the baseline training method.



 Refer to caption 
Figure 3
  - rev_ev_50e5187aad5fa8649ff52a82 · wrk_4e5acccc15168c8a4d440b88 · parsed_c1270594067dee9c9882c02f [16000, 24000): : Comparison of the average of attention maps on ImageNet-1k across four training methods using pretrained models (a)-(d).




4.2 Training



We train ViT models with registers (Darcet et al., 2024) using DINOv2 (Oquab et al., 2024) as the baseline training method to study the effects of incorporating our proposed loss functions on the model’s performance.
We mainly follow the learning process of DINOv2, but we replace the original DINOv2 loss  \mathcal{L}_{\mathrm{DINOv2}}=\mathcal{L}_{\mathrm{DINO}}+\mathcal{L}_{\mathrm{iBOT}}+0.1\cdot\mathcal{L}_{\mathrm{koleo}}  with the following loss function:




	
 \displaystyle\mathcal{L}_{\mathrm{focus}}= 	
 \displaystyle(1-w_{\mathrm{in}}-w_{\mathrm{out}})\cdot\mathcal{L}_{\mathrm{DINO}}+w_{\mathrm{in}}\cdot\mathcal{L}_{\mathrm{in}}+w_{\mathrm{out}}\cdot\mathcal{L}_{\mathrm{out}} 	
	
(4)	


	
	
 \displaystyle+\mathcal{L}_{\mathrm{iBOT}}+0.1\cdot\mathcal{L}_{\mathrm{koleo}}, 	
	


where  w_{\mathrm{in}}  and  w_{\mathrm{out}}  are the weights of the visual focusing loss functions  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}}  in Eqs. 2 and 3, respectively.
We note that the DINO loss  \mathcal{L}_{\mathrm{DINO}}  is a cross-entropy loss of the same type as  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}} ; therefore, its magnitude is comparable to that of  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}} .
 \mathcal{L}_{\mathrm{iBOT}}  is the iBOT loss (Zhou et al., 2022),  \mathcal{L}_{\mathrm{koleo}}  is the KoLeo loss (Sablayrolles et al., 2019),
and for  w_{\mathrm{in}}=0  and  w_{\mathrm{out}}=0 , Eq. 4 reduces to the DINOv2 loss.
For each training image  x , we designate one box  b_{x} , which is specified as a random local region within the image, analogous to the local crops used in DINO (Caron et al., 2021).
We share the box  b_{x}  for the computation of both  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}} .
Notably, because the boxes can be designated randomly during training, our approach requires only the images as training data and does not necessitate any ground truth data, such as the positional information of objects within the images.
We train the ViT models on the train split of ImageNet-1k dataset (Russakovsky et al., 2015) without labels and use the teacher model in all evaluation experiments.
Except for the continual learning discussed in Sec. D.2, the models are trained from scratch.
Unless otherwise stated, we use ViT-L/16 with registers (ViT-L/16-Reg) (Darcet et al., 2024) and compare models trained under four different loss weight settings:
(1) DINOv2 ( w_{\mathrm{in}}=0,w_{\mathrm{out}}=0 ), (2) DINOv2 with  \mathcal{L}_{\mathrm{in}}  ( w_{\mathrm{in}}=0.1,w_{\mathrm{out}}=0 ), (3) DINOv2 with  \mathcal{L}_{\mathrm{out}}  ( w_{\mathrm{in}}=0,w_{\mathrm{out}}=0.1 ), and (4) DINOv2 with  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}}  ( w_{\mathrm{in}}=0.05,w_{\mathrm{out}}=0.05 ).
More details about the training conditions are described in Sec. C.1.






4.3 Zero-shot image segmentation



To validate the ability of ViT models to focus on various regions within images, we evaluate their zero-shot image segmentation performance.
We follow a standard protocol (Chefer et al., 2021) for evaluating the effectiveness of their heat maps.
For each heat map, we compute the head mean of the attention maps, where we use the [CLS] tokens from each head in the last attention layer as the attention maps.
We then binarize the heat map into a foreground/background segmentation map, where the patch mean of the heat map is used for the threshold value.
We utilize two datasets, ImageNet-Segmentation (Guillaumin et al., 2014) and PASCAL VOC (Everingham et al., 2010), for the evaluation following Chefer et al. (2021) and Helbling et al. (2025).
ImageNet-Segmentation consists of 4,276 single-label images from the validation set of ImageNet-1k (Russakovsky et al., 2015) with annotated segmentations from 445 categories.
For the evaluation on PASCAL VOC, we utilize PASCAL VOC 2012 benchmark (Everingham et al., 2015) and evaluate on a multi-class split (1,449 images).
In our multi-class split experiment, all annotated objects are considered as a single foreground.




Quantitative evaluation results.



To investigate the impact of changes to the loss function, we quantitatively evaluate zero-shot image segmentation performance using three standard evaluation metrics:  mIoU (mIoU),  Acc (Acc), and  mAP (mAP).
Table 1 provides a comparison of zero-shot image segmentation performance for models trained using four different loss functions.
The results indicate that the performance of the DINOv2 models with either  \mathcal{L}_{\mathrm{in}}  alone or  \mathcal{L}_{\mathrm{out}}  alone is comparable to that of the original DINOv2 model.
In contrast, the model with both  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}}  outperforms all the other models across all the evaluation metrics.




Table 1: Zero-shot image segmentation performance. The DINOv2 model that integrates both  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}}  outperforms the original DINOv2 model on both ImageNet-Segmentation and PASCAL VOC. (Model: ViT-L/16-Reg)


	
ImageNet-Seg.	
PASCAL VOC	


Loss	
mIoU (%) \uparrow 	
Acc (%) \uparrow 	
mAP (%) \uparrow 	
mIoU (%) \uparrow 	
Acc (%) \uparrow 	
mAP (%) \uparrow 	


DINOv2	
63.67	
80.69	
85.39	
58.10	
75.28	
84.79	


w/  \mathcal{L}_{\mathrm{in}} 	
63.93	
80.61	
86.03	
57.82	
74.76	
85.00	


w/  \mathcal{L}_{\mathrm{out}} 	
63.65	
80.94	
84.69	
58.23	
75.73	
84.97	


w/  \mathcal{L}_{\mathrm{in}}  &  \mathcal{L}_{\mathrm{out}} 	
67.29	
83.20	
86.43	
60.68	
77.36	
85.27	








4.4 Qualitative analysis and emergent abilities



Dataset-scale attention heads visualization.



To investigate which regions of the images the models focus on, we visualize the average of the attention maps across the entire set of evaluation dataset images.
Figure 4 shows the average of the attention maps and the head mean of them used as the heat map on the validation set of ImageNet-1k.
As a result, we find that the visual loss functions qualitatively change the characteristics of attention maps.






Emergent focusing ability: Spatial Attention Head Specialization.



As shown in Fig. 4(a), the attention maps of each head in the original DINOv2 model mainly concentrate their outputs around the center.
In contrast, as illustrated in Fig. 4(b), the model with  \mathcal{L}_{\mathrm{in}}  shows substantial variety in the output locations across different heads.
This visualizes the emergence of the ability for each head to focus on distinct spatial positions, and their information is integrated to produce the comprehensive heat map.
Notably, the focus area of the heat map in this model is broader compared to that of the original model.
In the model with  \mathcal{L}_{\mathrm{out}} , in addition to heads that primarily focus on the central region as seen in the original model,
there also emerge heads that tend to avoid the center and focus on other regions.
This behavior is considered to reflect the design of  \mathcal{L}_{\mathrm{out}} , which encourages attention to objects other than the most discriminative objects.
Additionally, a large activation is observed in a single patch at the top-left corner, which is considered to be a type of artifact, as discussed in Darcet et al. (2024).
As described above, by using  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}} , various attention behaviors emerge across different heads.
In the model with both  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}} , we observe the coexistence of the attention maps observed in the model with  \mathcal{L}_{\mathrm{in}}  alone or  \mathcal{L}_{\mathrm{out}}  alone, in addition to attention maps that focus on broader regions.
We note that the artifacts seen in the model with  \mathcal{L}_{\mathrm{out}}  alone are absent.
While standard DINO
  - rev_ev_38d935c07bd0a189742d3fa4 · wrk_4e5acccc15168c8a4d440b88 · parsed_c1270594067dee9c9882c02f [24000, 32000): v2 already exhibits content-based head specialization, with individual heads capturing different semantic features within an image,
our method retains such content-based specialization while introducing an additional, complementary form of specialization across spatial regions.
We refer to this phenomenon as the emergence of spatial attention head specialization.



 Refer to caption 
Figure 4: Comparison of the average of attention maps on ImageNet-1k from head 1  to head 16  and their head mean.
Each model is trained using one of four loss functions (a)-(d).






4.5 Empirical analysis of segmentation capability



To understand how segmentation works on individual images, we analyze examples of attention maps for a specific input image, as shown in Fig. 5.
In the case of the original DINOv2 model, we observe that all heads focus at least partially on the box behind the donuts, which leads to ambiguous segmentation.
We speculate that the original model pays close attention to the box because part of the box is visible in the center of the input image.
When  \mathcal{L}_{\mathrm{in}}  is introduced, we observe that the model focus on object regions corresponding to the parts discussed in the attention map averages in Fig. 4.
For instance, head1, 7, 11, and 15 in Fig. 5(d) are able to focus primarily on each donut region in the image.
Furthermore, when  \mathcal{L}_{\mathrm{out}}  is introduced, as seen in head8 of Fig. 5(d), there emerge attention heads that focus on the box regions while avoiding the donuts area.
This corresponds to the heads focusing on non-central regions on average, as discussed in Sec. 4.4.



 Refer to caption 
Figure 5: An example of attention maps for each model (a)-(d). The image in the top left is the “input”.
The images labeled “mean” represent the head means of the attention maps used as heat maps, and the images labeled “mask” represent the segmentation masks.




4.6 Segmentation performance by position



As shown in Tab. 1, we find that the model with  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}}  exhibits higher segmentation performance compared to the other models evaluated.
To investigate the positional dependence of performance among the models, we calculate the accuracy at each position for each model and examine the changes in accuracy from the original model, referred to as  \Delta\mathrm{Acc}_{\mathrm{pos}}  as shown in Fig. 6.
The figure shows that  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}}  play complementary roles in improving segmentation accuracy.
First, as shown in Fig. 6(a), the model with  \mathcal{L}_{\mathrm{in}}  alone decreases accuracy in the central region while improving accuracy in the peripheral regions.
This result suggests that whereas the original DINOv2 model tends to focus on objects near the center,  \mathcal{L}_{\mathrm{in}}  encourages attention to various regions, which enhances segmentation performance in less salient peripheral areas while somewhat reducing focus on the center.
In contrast, Fig. 6(b) shows that the model with  \mathcal{L}_{\mathrm{out}}  alone exhibits improved accuracy in a ring-shaped region surrounding the center.
This result can be interpreted as indicating that  \mathcal{L}_{\mathrm{out}}  primarily enhances segmentation performance in regions surrounding central objects, which are typically located in the center.
Although each of these two models shows improved segmentation performance in certain regions, the decline in accuracy around the central area results in overall performance comparable to the original DINOv2 model.
Finally, Fig. 6(c) shows that the model with both  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}}  successfully integrates the advantages of both loss functions.
Furthermore, the accuracy drop observed in the central region in the models (a) and (b) is substantially mitigated in the model (c), resulting in an improvement in Acc.



 Refer to caption 
Figure 6: Changes in segmentation accuracy at each position compared to the accuracy of the original DINOv2 model.




4.7 Unsupervised object discovery



The ability to focus on a wide range of areas within images is also considered effective for object discovery. Therefore, we evaluate the unsupervised object discovery performance of our trained models.
For the evaluation, we use LOST (Siméoni et al., 2021), which infers bounding boxes for objects from the patch tokens of features in the attention layers.
Following Darcet et al. (2024) and Jiang et al. (2025), we present the best results of  CorLoc (CorLoc) across the key, query, or value features over the last four attention layers, and details of the evaluation setup are described in Sec. C.2.
We utilize three datasets, VOC07 trainval, VOC12 trainval (Everingham et al., 2010), and COCO 20k (Lin et al., 2014; Vo et al., 2020).
Table 3 presents the performance of four trained models on the unsupervised object discovery task.
We observe that using  \mathcal{L}_{\mathrm{in}}  or  \mathcal{L}_{\mathrm{out}}  alone results in lower performance than the original DINOv2 model, except in the case of  \mathcal{L}_{\mathrm{in}}  on COCO.
However, combining  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}}  outperforms the original model in all the three datasets.
This improvement through combination is consistent with the results in the zero-shot image segmentation task.







Table 2: Unsupervised object discovery performance. (Model: ViT-L/16-Reg)


Loss	
VOC07	
VOC12	
COCO	


DINOv2	
58.6	
63.3	
45.4	


w/  \mathcal{L}_{\mathrm{in}} 	
56.0	
59.5	
45.7	


w/  \mathcal{L}_{\mathrm{out}} 	
42.0	
47.3	
35.1	


w/  \mathcal{L}_{\mathrm{in}}  &  \mathcal{L}_{\mathrm{out}} 	
61.6	
64.6	
45.5	





Table 3: ImageNet-1k classification performance. (Model: ViT-L/16-Reg)


Loss	
k-NN (%)	
Linear (%)	


DINOv2	
81.7	
82.6	


w/  \mathcal{L}_{\mathrm{in}} 	
79.1	
81.4	


w/  \mathcal{L}_{\mathrm{out}} 	
79.7	
81.7	


w/  \mathcal{L}_{\mathrm{in}}  &  \mathcal{L}_{\mathrm{out}} 	
80.3	
81.8	









4.8 Performance on other tasks



In addition to zero-shot image segmentation and unsupervised object discovery, we conduct additional experiments on two complementary tasks: a classification task and an image retrieval task.




Classification performance.



We evaluate our models on the ImageNet-1k classification task with k-NN ( k=20 ) and linear probing.
Table 3 presents the top-1 accuracy on the validation set of ImageNet-1k.
For k-NN classification, we observe that the accuracy drops by approximately  1-3\%  when visual focusing loss functions are introduced compared to the original DINOv2 model.
Our possible explanation for the performance drop is as follows.
The classification task is formulated as a single-label problem, where images typically contain a dominant object near the center.
This task setting aligns with local-to-global correspondence for single objects in DINO (Caron et al., 2021).
In contrast, our proposed loss functions are designed to capture a wide range of regions and focus on various locations, and may therefore be less specialized for this setting.
For linear probing classification, the accuracy difference between our visual focusing models and the original DINOv2 model is smaller than that observed with k-NN classification.
This result suggests that training a linear classifier for classification purposes enables effective utilization of the frozen features that have been pretrained to focus.






Image retrieval performance.



We also evaluate our models using an image retrieval task called  FOIR (FOIR) (Nozawa et al., 2025).
FOIR task is a multi-object image retrieval task that evaluates whether models can retrieve appropriate images for each specified object in query images, where the query images may contain multiple objects.
We utilize COCO (Lin et al., 2014) and PASCAL VOC (Everingham et al., 2010) datasets for evaluation.
We use Mean Precision at  k  ( \mathrm{MP@}k ) as
  - rev_ev_cd997b1083729a6a0ac5f6b6 · wrk_4e5acccc15168c8a4d440b88 · parsed_c1270594067dee9c9882c02f [32000, 40000):  an evaluation metric to measure the relevance of the top- k  retrieved results.
Table 4 presents  \mathrm{MP@}100  for each model and dataset.
We evaluate models using two retrieval schemes.
The first scheme, referred to as “Fixed per image”, utilizes a single retrieval result obtained by extracting one feature vector from each query image for image retrieval.
The second scheme, “Visual prompt per object”, applies PHS during inference and specifies a bounding box for each object as a visual prompt, thereby obtaining retrieval results that focus on individual objects.
First, the consistent performance gain of the visual prompt per object scheme over the fixed per image one across the models indicates that PHS is effective during inference.
In a comparison between the models, under the fixed per image scheme, the original DINOv2 model outperforms the model with  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}} ;
however, under the visual prompt per object scheme, the trend reverses, with the model with  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}}  outperforming the original DINOv2 model.
This result suggests that the feature representations of DINOv2 effectively capture global image characteristics, resulting in averaged retrieval performance over objects,
while the model with  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}} , consistent with its training objective, exhibits its strengths when focusing on individual objects.




Table 4: Focus-Oriented Image Retrieval performance. (Model: ViT-L/16-Reg)


	
	
COCO	
PASCAL VOC	


Loss	
Retrieval scheme	
 \mathrm{MP@}100~(\mathrm{\%})\uparrow 	
 \mathrm{MP@}100~(\mathrm{\%})\uparrow 	


DINOv2	
Fixed per image	
54.2	
72.8	


DINOv2	
Visual prompt per object	
55.2	
74.2	


w/  \mathcal{L}_{\mathrm{in}}  &  \mathcal{L}_{\mathrm{out}} 	
Fixed per image	
52.7	
72.4	


w/  \mathcal{L}_{\mathrm{in}}  &  \mathcal{L}_{\mathrm{out}} 	
Visual prompt per object	
55.9	
75.8	








4.9 Additional results on model size variations



To evaluate the robustness of our method, we further examine its effectiveness across different model sizes.
Table 5 presents the zero-shot image segmentation performance of the original DINOv2 model and the model with  \mathcal{L}_{\mathrm{in}}  and  \mathcal{L}_{\mathrm{out}}  for ViT-B/16-Reg and ViT-g/16-Reg,
evaluated in the same manner as for ViT-L/16-Reg.
These results demonstrate that our method consistently improves performance across all evaluated model sizes, confirming its robustness.




Table 5: Zero-shot image segmentation performance. (Model: ViT-{Size}/16-Reg)


	
ImageNet-Seg.	
PASCAL VOC	


Size	
Loss	
mIoU (%) \uparrow 	
Acc (%) \uparrow 	
mAP (%) \uparrow 	
mIoU (%) \uparrow 	
Acc (%) \uparrow 	
mAP (%) \uparrow 	


B	
DINOv2	
68.32	
83.81	
87.63	
62.20	
78.14	
86.46	


w/  \mathcal{L}_{\mathrm{in}}  &  \mathcal{L}_{\mathrm{out}} 	
69.33	
84.40	
87.84	
62.98	
78.65	
86.77	


g	
DINOv2	
63.37	
80.53	
85.20	
58.34	
75.55	
84.85	


w/  \mathcal{L}_{\mathrm{in}}  &  \mathcal{L}_{\mathrm{out}} 	
67.61	
83.31	
86.86	
61.31	
77.65	
86.09	








5 Discussion



Local-to-global and region-to-focus correspondence.



Our results highlight a distinction between conventional local-to-global correspondence (Caron et al., 2021) and
region-to-focus correspondence introduced by our visual focusing losses.
The main DINOv2 objective is based on local-to-global correspondence and is well suited to images containing a large dominant object,
as it encourages correspondence between the global representation of the object and local representations of its parts.
In contrast, our method is designed for images containing multiple objects or semantic regions, a common setting in natural images.
To address this setting, in addition to establishing local-to-global correspondence,
our proposed loss functions encourage correspondence between regional representations obtained through masking or cropping and selective attention toward the corresponding regions.
As observed in our experiments, this encourages the emergence of spatial attention head specialization,
with performance gains in zero-shot image segmentation, unsupervised object discovery, and multi-object image retrieval.






Practical implications.



These properties may also have practical implications for interpretability and customizability.
Distinct and spatially specialized attention heads can provide a more structured view of the visual information
captured by the model, potentially facilitating the analysis of its behavior and failure cases.
Moreover, such specialization may offer a straightforward mechanism for feature manipulation during inference.
For example, the output features could be modified by dynamically disabling the signals from individual attention heads during inference,
thereby potentially providing a mechanism for on-the-fly model customization.
These possibilities could be useful in applications that require selective or dynamically varying visual focus,
such as robotic vision and autonomous driving.
However, we do not evaluate such applications in this work,
and their effectiveness remains an important direction for future investigation.








6 Conclusion



Our work addresses a key limitation of self-supervised ViT models
by introducing visual focusing loss functions that establish correspondence between
the model’s attention and specific regions within images.
We find that diverse and spatially focused perceptual capabilities emerge in our trained model,
enabling the model to leverage different attention heads to focus on distinct and meaningful image regions.
This targeted focusing mechanism effectively mitigates the ambiguity and redundancy often observed in learned representations, thereby improving the interpretability of the model’s attention.
Through comprehensive experiments, we demonstrate that our approach improves performance in zero-shot image segmentation, unsupervised object discovery, and multi-object image retrieval, while also producing clearer and more informative attention maps that support better visual understanding.
Overall, these results highlight the potential of introducing focusing mechanisms into self-supervised representation learning without requiring annotations, providing a new direction for learning diverse and spatially focused visual information.






References



Abnar and Zuidema (2020)
S. Abnar and W. Zuidema

Quantifying Attention Flow in Transformers.

In Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics,

pp. 4190–4197.

Cited by: §2.


Bahng et al. (2022)
H. Bahng, A. Jahanian, S. Sankaranarayanan, and P. Isola

Exploring Visual Prompts for Adapting Large-Scale Models.

arXiv preprint arXiv:2203.17274.

Cited by: §2.


Basile et al. (2025)
L. Basile, V. Maiorca, D. Doimo, F. Locatello, and A. Cazzaniga

Head Pursuit: Probing Attention Specialization in Multimodal Transformers.

In NeurIPS,

Cited by: §3.


Bhojanapalli et al. (2021)
S. Bhojanapalli, A. Chakrabarti, D. Glasner, D. Li, T. Unterthiner, and A. Veit

Understanding Robustness of Transformers for Image Classification.

In ICCV,

pp. 10231–10241.

Cited by: §2.


Brown et al. (2020)
T. Brown, B. Mann, N. Ryder, M. Subbiah, J. D. Kaplan, P. Dhariwal, A. Neelakantan, P. Shyam, G. Sastry, A. Askell, S. Agarwal, A. Herbert-Voss, G. Krueger, T. Henighan, R. Child, A. Ramesh, D. Ziegler, J. Wu, C. Winter, C. Hesse, M. Chen, E. Sigler, M. Litwin, S. Gray, B. Chess, J. Clark, C. Berner, S. McCandlish, A. Radford, I. Sutskever, and D. Amodei

Language Models are Few-Shot Learners.

In NeurIPS,

Vol. 33, pp. 1877–1901.

Cited by: §2.


Caron et al. (2021)
M. Caron, H. Touvron, I. Misra, H. Jegou, J. Mairal, P. Bojanowski, and A. Joulin

Emerging Properties in Self-Supervised Vision Transformers.

In ICCV,

Vol. .

Cited by: §1,
§2,
§3,
§4.2,
§4.8,
§5.


Chefer et al. (2021)
H. Chefer, S. Gur, and L. Wolf

Transformer Interpretability Beyo

### NP-2 · 比较证据不足，尚不能作出新颖性判断

提出以粗尺度上下文门控信号引导注意力门，结合输入特征与上下文信息生成注意力系数，并对输入特征图逐元素加权，以抑制无关背景响应、突出任务相关区域。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有保留卡片未形成足以裁定该查新点的明确差异或完整披露证据。ADRUwAMS 的已读方法片段支持其采用变换后信号相加、经卷积与 sigmoid 生成系数，并逐元素调制解码特征，因而与 F2 有部分机制重合；但材料未确认其是否满足该特征的完整定义。其余卡片对粗尺度门控及软区域提议相关条件主要为 unknown，且多为摘要或有限片段，不能将未提及视为不存在。现有材料也未证明任何单篇文献披露 F1–F3 的完整组合；但由于关键机制尚未核实，不能据此判定新颖或不新颖。  
**置信度：** 0.34  
**报告摘要：** 本查新点描述由粗尺度上下文信号引导注意力门，结合输入特征生成系数并逐元素加权，以突出相关区域、抑制背景，且在前馈 CNN 中隐式形成软区域提议而无需额外监督或外部定位。已有文献 ADRUwAMS 明确采用门控信号与输入信号计算注意力系数，并逐元素调制特征，因而与其中的系数生成和加权环节部分重合；但现有材料未确认其门控信号的粗尺度来源，也未确认软区域提议及相关监督、定位条件。G2RA-Net: Graph-based Cross-Slice Relation Modeling with Attention Gating for Medical Image Segmentation 采用跨切片上下文、通道调制和空间注意力，但其已披露机制与目标所述加性注意力门并不相同。其余文献虽涉及注意力门或空间注意力，现有材料不足以确认上述关键条件及其组合。因此目前尚不能作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_f8f5488ea498ad8447e207f5：已读摘要、方法概述及 CSAG 的方法正文，足以比较该文献的跨切片上下文门控、通道调制和空间注意力机制。正文明确说明 CSAG 以切片自注意力和邻接先验生成通道门控向量，并以卷积生成空间注意力图逐位置加权；但已读材料未确认从较粗尺度向较低层传递门控信号、加性注意力系数机制，或软区域提议及其监督和定位条件。当前材料可支持有限机制比较，不能据此推断未读部分或整篇文献不存在这些机制。
F2：正文确认 CSAG 将切片自注意力与邻接门控形成的通道调制向量作用于特征，并以空间注意力图逐位置加权；但所述系数生成机制不是已确认的加性注意力，故无法判断其是否披露该特征要求的加性注意力系数机制。 (cards: card_7d5e273c8914ab8323ffaf78)
  - wrk_a6147a32976924f4a6af2eda：已读摘要、注意力门背景说明及方法章节片段可用于有限比较：该文明确说明门控信号与输入信号共同计算注意力系数，并在方法公式中给出两路变换后相加、经卷积与 sigmoid 得到系数，再将系数与解码特征逐元素相乘。已读材料未确认门控信号是否来自较粗尺度并为较低层特征提供上下文，也未说明注意力门是否隐式生成软区域提议、是否无需额外监督或外部定位模块；这些机制仍不能据此判断。
F1：方法公式将门控信号 G 与解码特征 X_dec 分别变换后合并并计算系数，但已读片段未确认 G 来自较粗尺度、为较低层特征提供上下文或据此确定关注区域，故该特征关系不足以判断。
F2：该文明确以变换后的门控信号与输入特征相加，经卷积和 sigmoid 计算注意力系数，并以系数逐元素调制解码特征；这确认了加性合并及逐元素加权，但未确认其属于目标特征所要求的加性注意力计算机制的全部必要细节。
F3：已读方法片段描述注意力系数计算和特征加权，但没有说明注意力门是否隐式生成软区域提议，也未确认无需额外监督或外部器官定位模块，因此不足以判断该特征。 (cards: card_cc68245f619f1c8cd5d1a3bd)
  - wrk_6309c0bfa6aaefb26c532dda：已读摘要确认该文提出 C2Seg，并在融合阶段采用双向互补注意力及 KAN-based Attention Gating，用于增强视觉与文本表征交互。摘要未说明该门控的尺度来源、注意力系数计算与特征加权方式，也未说明其是否在前馈 CNN 中生成软区域提议或是否无需额外监督及外部定位模块；因此材料仅支持对注意力门控这一概括性内容作有限比较。
F1：摘要提到双向互补注意力和 KAN-based Attention Gating，但未说明门控信号是否来自较粗尺度，也未确认其为较低层特征提供上下文并确定关注区域；尺度与跨层机制无法判断。
F2：摘要仅概述双向互补注意力及 KAN-based Attention Gating，未交代是否通过加性注意力计算系数，也未说明系数是否与输入特征图逐元素相乘，故具体计算和加权机制无法判断。
F3：摘要未说明该注意力门是否在前馈 CNN 中隐式生成软区域提议，也未说明是否无需额外监督或外部器官定位模块；这些必要条件无法判断。 (cards: card_e126f8f201984710d9b0d402)
  - wrk_ec7b1972076b914c076bf3f6：已读材料为该文摘要，足以确认其提出图注意力门控以过滤不可靠的特征或消息响应，并以可学习温度调节注意力系数分布的尖锐程度；但摘要未说明粗尺度上下文门控、加性注意力及特征图逐元素加权，也未涉及前馈 CNN 中软区域提议及其监督或器官定位条件。因此可用于比较门控机制的概述，不能据此确认这些具体机制。
F1：摘要确认该文提出图注意力门控，用于过滤特征或消息响应，但未说明门控信号来自较粗尺度，也未确认其为较低层特征提供上下文并确定关注区域；这些条件无法判断。
F2：摘要提及图注意力系数及门控过滤特征或消息响应，但未说明以加性注意力计算系数，或将系数与输入特征图逐元素相乘；具体计算和加权机制无法判断。
F3：摘要将方法置于图注意力网络，并说明门控过滤特征或消息响应；未涉及前馈 CNN 中生成软区域提议，也未说明额外监督或外部器官定位模块的使用情况，故无法判断该特征。 (cards: card_0977c7ac4efd05704089a48d)
  - wrk_6220bde9c9efc5573c2fda3a：已读材料包括 M-Net 的摘要全文，确认其作者提出 Math-Attention Gate，并在跳跃连接处自适应融合数学特征与 CNN 深层特征；这可用于有限比较其注意力门的用途。摘要未说明门控信号的尺度来源、注意力系数的计算及逐元素加权机制，也未交代软区域提议、额外监督或外部定位模块等条件，因此这些机制仍需正文材料核实。
F1：摘要确认 M-Net 作者提出 MAG，并称其在跳跃连接处融合数学特征与 CNN 深层特征；但未说明门控信号是否来自较粗尺度，也未确认其为较低层特征提供上下文并确定关注区域，故不足以判断该特征。
F2：摘要仅说明 MAG 自适应融合数学特征与 CNN 深层特征，没有披露加性注意力如何计算系数，也没有说明系数与输入特征图逐元素相乘；关键机制未确认，故不足以判断。
F3：摘要说明 MAG 用于跳跃连接处的特征融合，但未说明其是否隐式生成软区域提议，也未交代是否无需额外监督或外部器官定位模块；这些必要条件无法由摘要确认，故不足以判断。 (cards: card_5cf79f6fccd0d3baa2f81405)
  - wrk_77bfd83c35e6a8f67cb4884b：已读摘要可用于有限比较：确认该文提出渐进式视野聚焦框架，先用视觉基础模型分割目标区域，再以微小区域提议和空间注意力网络区分细胞与噪声。摘要未说明注意力网络的门控信号来源、注意力系数计算及加权方式，也未说明软区域提议是否由前馈 CNN 隐式生成、是否无需额外监督或外部定位模块；这些机制仍需正文材料确认。
F1：摘要确认该文采用目标区域分割及后续空间注意力网络，但未说明其是否从较粗尺度提取门控信号并向较低层特征提供上下文，因此该特征的关键机制无法确认。
F2：摘要仅提及空间注意力网络用于区分细胞与噪声，未说明注意力系数是否通过加性注意力计算，也未说明系数是否与输入特征图逐元素相乘，故无法判断该机制。
F3：摘要说明框架使用视觉基础模型分割目标区域，并采用微小区域提议和空间注意力网络；但未说明注意力门是否在前馈 CNN 中隐式生成软区域提议，也未说明是否无需额外监督或外部定位模块，故无法判断。 (cards: card_aa8ba361cfe1743903f384d6)
  - wrk_e3ff91d78c236870dc02d4c5：已读摘要可用于有限比较：IA-MOT 的空间注意力由给定实例掩码生成，并作用于提取的嵌入特征；材料未说明粗尺度上下文门控、加性注意力系数的计算与逐元素加权，也未说明软区域提议及其监督或外部定位条件。以下判断仅限摘要已读内容，不推及全文。
F1：摘要确认空间注意力聚焦前景，且由给定实例掩码生成；但未说明门控信号来自较粗尺度，也未确认其为较低层特征提供上下文，因此不足以判断该特征。
F2：摘要说明注意力由实例掩码生成并作用于嵌入特征，但未交代注意力系数是否通过加性机制计算，或是否与输入特征图逐元素相乘，故不足以判断。
F3：摘要仅描述实例掩码生成的前景空间注意力及其在跟踪中的用途；未说明前馈 CNN 中的软区域提议机制，也未说明是否需要额外监督或外部定位模块，故不足以判断。 (cards: card_345af059763121c9924e4080)
  - wrk_e972506af3909984e9bffa50：已读摘要可确认该文提出将变分量子电路用于图注意力，并以量子电路生成多个注意力系数；这些内容可用于有限比较其注意力机制的总体设计。摘要未说明粗尺度上下文门控、加性注意力与特征图逐元素加权，也未涉及前馈 CNN 中软区域提议及其监督或定位条件，因此这些特征的具体关系仍无法判断。
F1：摘要说明 QGAT 使用振幅编码节点特征的量子电路生成注意力系数，但未说明从较粗尺度提取门控信号或为较低层特征提供上下文；该特征的机制无法确认。
F2：摘要确认量子电路生成多个注意力系数，但未说明采用加性注意力，也未说明系数与输入特征图逐元素相乘；因此无法确认该特征。
F3：摘要讨论图注意力及量子电路生成系数，没有说明前馈 CNN 中的软区域提议，也未说明额外监督或外部器官定位模块；相关机制无法判断。 (cards: card_215ba6ffeda70ff0e90c2afe)

**原文核验证据：**
  - rev_ev_cba41b51b21528ddb80938cf · wrk_f8f5488ea498ad8447e207f5 · parsed_72e4c1898f547e44a3f475a9 [0, 8000): 
G2RA-NET: GRAPH-BASED CROSS-SLICE RELATION MODELING WITH ATTENTION GATING FOR MEDICAL IMAGE SEGMENTATION



Shengye Wang

  
Zonglin Wu\sthanksCorresponding author: Zonglin Wu. This work has been submitted to the IEEE for possible publication. Copyright may be transferred without notice, after which this version may no longer be accessible

  
Liang Fan

  
Yule Xue

  
Haozhe Zhao



Abstract

    
Medical image segmentation supports quantitative clinical analysis and computer-aided diagnosis. Recent methods for medical image segmentation have improved both local feature representation and volumetric context modeling. However, existing methods still struggle to efficiently model cross-slice relations in anisotropic volumetric images, limiting segmentation consistency and accuracy. This paper proposes G2RA-Net, a medical image segmentation framework that combines graph-based cross-slice relation modeling with attention gating. Graph-Based Slice Relationship Modeling (GSRM) captures anatomical dependencies across consecutive slices by representing each slice as a graph node and propagating semantic context through graph message passing. The Cross-Slice Attention Gate (CSAG) then selects relevant neighboring context and emphasizes target anatomical regions through attention-guided feature modulation. Experiments on brain MRI and abdominal CT datasets demonstrate that G2RA-Net outperforms representative methods in segmentation accuracy and boundary quality. Ablation studies further validate the proposed design.

  



Index Terms: 
Medical image segmentation, cross-slice relation modeling, graph neural networks, attention mechanisms


††address: 1College of Computer and Information Science, Southwest University, Chongqing, China

2ai.io, London, UK  3Chengyi College, Jimei University, Xiamen, China

1 Introduction



Medical image segmentation supports quantitative clinical analysis and computer-aided diagnosis by providing anatomical and pathological information for measurement, disease assessment, and treatment planning [1, 2]. Accurate and efficient delineation of organs and lesions is essential for reliable analysis and timely clinical decisions. However, manual delineation is time-consuming and labor-intensive [3]. Complex anatomical structures, ambiguous boundaries, and the need to maintain consistency across neighboring slices further complicate accurate segmentation. Clinical experience and subjective judgment can also affect results [4]. Advances in deep learning offer a new way to overcome these bottlenecks [5, 6].




Recent deep-learning methods have advanced medical image segmentation in areas including local feature representation and volumetric context modeling [5, 6, 7, 8, 9]. Local feature representation preserves fine anatomical details and accurate boundaries, while volumetric context modeling maintains anatomical continuity and consistent predictions across slices. Encoder–decoder-based segmentation methods have been effective in both aspects. For local feature representation, the encoder extracts multi-level representations at decreasing spatial resolutions and increasing receptive fields, while the decoder restores spatial resolution for dense pixel-level prediction. Skip connections fuse encoder and decoder features at corresponding scales, recovering high-resolution information lost during downsampling [5]. For volumetric medical image data, these methods differ in how they use spatial information: some process individual slices independently, whereas others jointly model multiple consecutive slices. The former preserve fine in-plane details at relatively low computational cost, while the latter capture richer volumetric context [6, 3]. These advantages have made encoder–decoder frameworks widely adopted in medical image segmentation [10].




Efficient use of cross-slice context remains challenging. Slice-wise 2D methods are efficient but omit inter-slice dependencies, whereas 3D models capture volumetric context at greater computational and memory cost [3] and can struggle with in-plane/through-plane anisotropy [7]. Cross-slice attention provides a 2.5D alternative [7, 8, 9]. However, slice features vary in their relevance to the segmentation target, making selective weighting important for suppressing false-positive responses [7]. These challenges motivate explicit slice-relation modeling with selective context use within a 2D backbone.




To address these challenges, we propose G2RA-Net, which combines cross-slice relation modeling and attention gating within a 2D U-Net backbone [5]. G2RA-Net introduces two complementary modules: Graph-Based Slice Relationship Modeling (GSRM) and the Cross-Slice Attention Gate (CSAG). At the bottleneck, GSRM represents consecutive slices as graph nodes and uses an adjacency structure to encode their anatomical relationships. Lightweight graph message passing then propagates slice-level semantic context, which modulates the bottleneck features to incorporate cross-slice anatomical information. CSAG selectively integrates relevant neighboring context and emphasizes target anatomical regions by combining cross-slice self-attention, a slice-adjacency prior, and spatial attention at the bottleneck and each decoder stage. Experiments on the L2R-OASIS brain MRI and L2R-Abdomen CT datasets show that G2RA-Net outperforms representative methods in segmentation accuracy and boundary quality. Ablation studies further validate the proposed design.






2 Methods



2.1 Overview



Fig. 1 shows the overall architecture of G2RA-Net, a 2D U-Net encoder-decoder [5] that takes as input an ordered group of consecutive slices from the same volume. The encoder independently processes each slice through successive 2D convolution and downsampling stages to extract multi-scale spatial features. At the bottleneck, these features are reshaped according to slice order and fed into Graph-Based Slice Relationship Modeling (GSRM). GSRM treats each slice as a graph node and obtains its node feature through global average pooling. It then performs lightweight message propagation between adjacent nodes, and the updated node features modulate the bottleneck maps. The Cross-Slice Attention Gate (CSAG) then selects relevant cross-slice information and suppresses inconsistent bottleneck responses. At each decoder stage, CSAG modulates the concatenated upsampled and corresponding encoder skip features before convolutional fusion. Finally, a  1\times 1  convolution produces slice-wise segmentation logits.



 Refer to caption 
Figure 1: Overall architecture of G2RA-Net. GSRM models cross-slice relations at the bottleneck, while CSAG gates bottleneck and decoder features during reconstruction.




2.2 Graph-Based Slice Relationship Modeling (GSRM)



GSRM enables each slice to acquire semantic context from adjacent slices at the bottleneck without changing the 2D convolutional backbone. GSRM constructs slice nodes, propagates information over the slice graph, and modulates the bottleneck features through residual channel scaling, as illustrated in Fig. 2. Given the reshaped bottleneck feature  X_{5}^{\mathrm{resh}}\in\mathbb{R}^{B\times S\times C\times H\times W} , where  B  and  S  denote the number of volumes and consecutive slices, respectively, each slice is treated as a graph node, and global average pooling produces the node feature tensor  H\in\mathbb{R}^{B\times S\times C} , with each node feature computed as:




	
 h_{b,s}=\frac{1}{HW}\sum_{i=1}^{H}\sum_{j=1}^{W}X_{5,b,s,:,i,j}. 	
	
(1)	


After constructing the node features, an adjacency matrix  A  describes the connections between slice nodes and is symmetrically normalized as




	
 \widetilde{A}=D^{-1/2}AD^{-1/2}, 	
	
(2)	


where  D  is the degree matrix. Two graph-propagation layers with learnable linear transformations and nonlinear activations perform message propagation over the normalized adjacency matrix, yielding the updated node features  H^{\prime}\in\
  - rev_ev_20617beb04b07fc78671784e · wrk_f8f5488ea498ad8447e207f5 · parsed_72e4c1898f547e44a3f475a9 [8000, 16000): mathbb{R}^{B\times S\times C} . Rather than replacing the spatial feature maps, GSRM expands  H^{\prime}  back to the spatial dimensions and applies residual channel modulation:




	
 X_{5}^{\mathrm{gnn}}=X_{5}^{\mathrm{resh}}\odot\left(1+\operatorname{expand}(H^{\prime})\right). 	
	
(3)	


Here,  \operatorname{expand}(\cdot)  extends the node features from  B\times S\times C  to  B\times S\times C\times H\times W . Each slice thus obtains a graph-propagated channel scaling factor that incorporates cross-slice semantic context into the bottleneck features while preserving their spatial layout. Because the slice graph contains only  S  nodes, graph propagation incurs little overhead while explicitly encoding the prior that adjacent slices are more closely related, thereby enabling more stable identification of axially continuous structures.



 Refer to caption 
Figure 2: Graph-Based Slice Relationship Modeling, including slice-level node embedding, graph construction, message propagation, and feature recalibration.




2.3 Cross-Slice Attention Gate (CSAG)



Graph propagation at the bottleneck alone may not fully constrain multiscale detail recovery. G2RA-Net therefore applies the Cross-Slice Attention Gate (CSAG) at the bottleneck and every decoder stage to select relevant cross-slice information and suppress irrelevant feature responses during multiscale reconstruction. CSAG performs cross-slice channel modulation followed by within-slice spatial refinement, as illustrated in Fig. 3. Given  X\in\mathbb{R}^{(B\cdot S)\times C\times H\times W} , CSAG restores the slice dimension to obtain  X^{\mathrm{resh}}\in\mathbb{R}^{B\times S\times C\times H\times W} . Global average pooling produces slice descriptors  P\in\mathbb{R}^{B\times S\times C} . Linear projections generate  Q ,  K , and  V , and slice-wise self-attention weights [11] are computed as




	
 \alpha=\operatorname{softmax}\!\left(\frac{QK^{T}}{\sqrt{d}}\right)\in\mathbb{R}^{B\times S\times S}. 	
	
(4)	


Here,  d  is the attention dimension.  Q  and  K  estimate pairwise relevance between slices, whereas  V  carries the information to be aggregated across slices. The attention weights aggregate  V  to obtain  Z=\alpha V\in\mathbb{R}^{B\times S\times d} . After projection back to the channel dimension,  Z  yields  g_{\mathrm{att}}\in\mathbb{R}^{B\times S\times C} , a content-dependent slice-wise channel gating vector that strengthens channels supported by semantically related slices and suppresses inconsistent responses. In parallel, flattening  A\in\mathbb{R}^{B\times S\times S}  and mapping it through a multilayer perceptron (MLP) produces the adjacency gating vector  g_{\mathrm{adj}}\in\mathbb{R}^{B\times S\times C} . This vector explicitly encodes the structural prior that adjacent slices are more closely related and controls how adjacent slices influence semantic channels. The two gating vectors jointly perform residual channel modulation:




	
 \displaystyle X^{\mathrm{mod}}=X^{\mathrm{resh}}\odot\bigl( 	
 \displaystyle 1+\operatorname{expand}(g_{\mathrm{att}}) 	
	
(5)	


	
	
 \displaystyle+\operatorname{expand}(g_{\mathrm{adj}})\bigr). 	
	


On this basis, the module reshapes  X^{\mathrm{mod}}  by merging  B  and  S  into the batch dimension and then uses two convolutional layers to generate a spatial attention map  A_{\mathrm{sp}}\in\mathbb{R}^{(B\cdot S)\times 1\times H\times W} . The spatial attention map weights each spatial location to emphasize task-relevant responses and suppress irrelevant within-slice activations:




	
 X^{\mathrm{out}}=X^{\mathrm{mod}}\odot A_{\mathrm{sp}}. 	
	
(6)	


At the bottleneck, CSAG further aligns cross-slice semantic responses. At each decoder stage, CSAG acts on the concatenated upsampled and skip features before convolutional fusion. The gate therefore controls both the details carried by skip connections and their combination with upsampled features throughout multiscale reconstruction.



 Refer to caption 
Figure 3: Cross-Slice Attention Gate, comprising slice descriptor extraction, self-attention and adjacency-prior gating, channel modulation, and spatial refinement.




2.4 Loss Function and Evaluation Metrics



Training jointly optimizes pixel-wise classification, region overlap, and boundary accuracy using cross-entropy loss  L_{\mathrm{CE}} , Dice loss  L_{\mathrm{Dice}}  [12], and differentiable Hausdorff distance-transform loss  L_{\mathrm{HDT}}  [13]:




	
 L=\lambda_{1}L_{\mathrm{CE}}+\lambda_{2}L_{\mathrm{Dice}}+\lambda_{3}L_{\mathrm{HDT}}, 	
	
(7)	


where  \lambda_{1} ,  \lambda_{2} , and  \lambda_{3}  are weighting coefficients for  L_{\mathrm{CE}} ,  L_{\mathrm{Dice}} , and  L_{\mathrm{HDT}} , respectively.




We use Macro Dice and Macro IoU to assess region overlap and Macro HD95 and Macro ASD to assess boundary error, combining complementary metric families as our primary measures [14, 15]. Macro Precision and Macro Recall assess foreground classification, while Micro Dice and frequency-weighted Dice (FW Dice) summarize overall pixel-level agreement. Pooled pixel-level scores can mask errors in small structures [16]. We therefore calculate macro scores by averaging over ground-truth-present foreground classes within each case and then across cases, giving equal weight to eligible classes within each case and to individual cases. Higher overlap scores and lower distance values indicate better segmentation.








3 Experiments



3.1 Dataset



We evaluate G2RA-Net on L2R-OASIS 1.1 [17, 18] (414 brain MRI volumes, 35 foreground structures) and L2R-Abdomen CT-CT 1.1 [18] (30 abdominal CT volumes, 13 foreground organs). Their training/validation/test splits are 290/62/62 and 21/5/4, respectively.






3.2 Implementation Details



Training uses PyTorch on an NVIDIA GeForce RTX 4080 (16 GB), with three consecutive axial slices (stride 1) per input. Images and masks are resized to  224\times 224  using bilinear and nearest-neighbor interpolation, respectively. MRI is min–max normalized per volume; CT intensities are clipped to  [-175,250]  HU and normalized to  [0,1] . We train for up to 100 epochs with batch size 2 using AdamW [19] (initial learning rate  10^{-4} , weight decay  10^{-4} ). Testing uses the checkpoint with the highest validation Macro Dice. Unless specified otherwise, experiments share splits, preprocessing, and evaluation.






3.3 Results on the Two Datasets



Figs. 4 and 5 compare G2RA-Net with eight representative methods [20, 21, 22, 23, 24, 25, 26, 5] on L2R-OASIS and L2R-Abdomen CT. G2RA-Net achieves the highest mean Macro Dice and Macro IoU and the lowest mean Macro HD95 and Macro ASD on both datasets. The figures show case-level distributions with medians, while the comparisons below use case-averaged scores. Each test volume contributes equally to the reported means. HD95 and ASD are plotted on logarithmic scales.




On L2R-OASIS, G2RA-Net achieves Macro Dice of 0.8328 and Macro IoU of 0.7603, improving over Swin-UNet, the strongest baseline on both metrics, by 0.84 and 1.70 percentage points, respectively. Against the same baseline, Macro HD95 decreases from 13.08 to 12.43 and Macro ASD from 11.83 to 10.25. Micro Dice and FW Dice also exceed those of all compared baselines. These gains cover class-averaged overlap, pixel-level agreement, and boundary accuracy.




On L2R-Abdomen CT, G2RA-Net outperforms U-Net, the strongest external baseline on both overlap and boundary metrics. Macro Dice increases from 0.6999 to 0.7174 and Macro IoU from 0.5709 to 0.5939, corresponding to gains of 1.75 and 2.30 percentage points. Macro HD95 decreases from 9.49 to 9.16 and Macro ASD from 1.96 to 1.93. Macro Precision and Macro Recall also improve over U-Net, indicating that the overlap gains are accompanied by improved foreground classification.



 Refer to caption 
Figure 4: L2R-OASIS comparison (62 volumes): violins show distributions, dots show cases, and white boxes show interquartile ranges with medi
  - rev_ev_1f2a988fe4323b36e9956b05 · wrk_f8f5488ea498ad8447e207f5 · parsed_72e4c1898f547e44a3f475a9 [16000, 24000): an lines.


Figure 5: L2R-Abdomen CT comparison (four volumes): dots show cases, diamonds show medians, and lines show observed ranges.

 Refer to caption 
Figure 6: Qualitative comparison of segmentation results on the
L2R-OASIS and L2R-Abdomen CT datasets.


Tables 1–4 assess the incremental effects of adding GSRM and then CSAG to U-Net. On OASIS, GSRM yields the larger Macro Dice gain (3.10 percentage points), followed by a further 1.34-point gain from CSAG. Macro HD95 decreases from 30.00 to 13.48 and then to 12.43, while Macro ASD decreases from 28.93 to 12.33 and then to 10.25. Macro IoU increases from 0.7125 to 0.7428 and then to 0.7603, corresponding to gains of 3.03 and 1.75 percentage points. Both overlap measures therefore show a larger incremental gain from GSRM on OASIS.




On Abdomen CT, CSAG yields the larger incremental Macro Dice gain (1.75 versus 0.77 percentage points for GSRM). CSAG also yields the larger Macro IoU gain (2.30 versus 0.36 percentage points), so both overlap measures favor the second addition. Together, the two additions raise Macro Dice from 0.6922 to 0.7174, a total gain of 2.52 percentage points. Each addition also improves foreground classification and pixel-level agreement and reduces boundary error.




Table 1: L2R-OASIS ablation: macro-averaged segmentation metrics.



method	


Macro
Dice_
mean  \uparrow 
	


Macro
IoU_
mean  \uparrow 
	


Macro
Precision_
mean  \uparrow 
	


Macro
Recall_
mean  \uparrow 
	




U-Net	
0.7884	
0.7125	
0.7994	
0.7922	


U-Net + GSRM	
0.8194	
0.7428	
0.8227	
0.8319	


G2RA-Net	
0.8328	
0.7603	
0.8343	
0.8449	





Table 2: L2R-OASIS ablation: pixel-level agreement and boundary error.



method	


Micro
Dice  \uparrow 
	


FW
Dice  \uparrow 
	


Macro
HD95  \downarrow 
	


Macro
ASD  \downarrow 
	




U-Net	
0.9346	
0.9343	
30.00	
28.93	


U-Net + GSRM	
0.9445	
0.9444	
13.48	
12.33	


G2RA-Net	
0.9473	
0.9473	
12.43	
10.25	





Table 3: L2R-Abdomen CT ablation: macro-averaged segmentation metrics.



method	


Macro
Dice_
mean  \uparrow 
	


Macro
IoU_
mean  \uparrow 
	


Macro
Precision_
mean  \uparrow 
	


Macro
Recall_
mean  \uparrow 
	




U-Net	
0.6922	
0.5673	
0.7322	
0.6746	


U-Net + GSRM	
0.6999	
0.5709	
0.7496	
0.6900	


G2RA-Net	
0.7174	
0.5939	
0.7629	
0.7164	





Table 4: L2R-Abdomen CT ablation: pixel-level agreement and boundary error.



method	


Micro
Dice  \uparrow 
	


FW
Dice  \uparrow 
	


Macro
HD95  \downarrow 
	


Macro
ASD  \downarrow 
	




U-Net	
0.8770	
0.8721	
9.49	
1.96	


U-Net + GSRM	
0.8839	
0.8833	
9.41	
1.95	


G2RA-Net	
0.8890	
0.8909	
9.16	
1.93	





Fig. 6 compares the predicted segmentations with the ground truth in selected MRI and CT cases. G2RA-Net preserves more complete fine structures in brain MRI and follows abdominal organ contours more closely, with fewer fragmented or missing regions. These observations complement the quantitative overlap and boundary results.








4 Conclusion



Across L2R-OASIS and L2R-Abdomen CT, G2RA-Net achieves the highest mean Macro Dice and Macro IoU and the lowest mean Macro HD95 and Macro ASD among the evaluated methods. Ablation results show complementary gains from GSRM and CSAG across the two datasets: GSRM yields the larger incremental Macro Dice gain on L2R-OASIS, whereas the subsequent addition of CSAG yields the larger gain on L2R-Abdomen CT. Qualitative comparisons further show more complete structures, fewer fragmented or missing regions, and clearer anatomical boundaries for the complete model in the selected cases. Together, these findings support the effectiveness of the two-module design for cross-slice medical image segmentation.






References



      
[1]

E. Gibbons, M. Hoffmann, J. Westhuyzen, A. Hodgson, B. Chick, and A. Last, “Clinical evaluation of deep learning and atlas-based auto-segmentation for critical organs at risk in radiation therapy,” J. Med. Radiat. Sci., vol. 70, suppl. 2, pp. 15–25, 2023, doi: 10.1002/jmrs.618.



      
[2]

G. Litjens et al., “A survey on deep learning in medical image analysis,” Med. Image Anal., vol. 42, pp. 60–88, 2017, doi: 10.1016/j.media.2017.07.005.



      
[3]

X. Li, H. Chen, X. Qi, Q. Dou, C.-W. Fu, and P.-A. Heng, “H-DenseUNet: Hybrid densely connected UNet for liver and tumor segmentation from CT volumes,” IEEE Trans. Med. Imaging, vol. 37, no. 12, pp. 2663–2674, 2018, doi: 10.1109/TMI.2018.2845918.



      
[4]

G. Chlebus et al., “Reducing inter-observer variability and interaction time of MR liver volumetry by combining automatic CNN-based liver segmentation and manual corrections,” PLoS ONE, vol. 14, no. 5, Art. no. e0217228, 2019, doi: 10.1371/journal.pone.0217228.



      
[5]

O. Ronneberger, P. Fischer, and T. Brox, “U-Net: Convolutional networks for biomedical image segmentation,” in Proc. Med. Image Comput. Comput.-Assist. Intervent. (MICCAI), 2015, pp. 234–241, doi: 10.1007/978-3-319-24574-4_28.



      
[6]

Ö. Çiçek, A. Abdulkadir, S. S. Lienkamp, T. Brox, and O. Ronneberger, “3D U-Net: Learning dense volumetric segmentation from sparse annotation,” in Proc. Med. Image Comput. Comput.-Assist. Intervent. (MICCAI), 2016, pp. 424–432, doi: 10.1007/978-3-319-46723-8_49.



      
[7]

A. L. Y. Hung et al., “CSAM: A 2.5D cross-slice attention module for anisotropic volumetric medical image segmentation,” in Proc. IEEE/CVF Winter Conf. Appl. Comput. Vis. (WACV), 2024, pp. 5911–5920, doi: 10.1109/WACV57701.2024.00582.



      
[8]

A. Kumar et al., “A flexible 2.5D medical image segmentation approach with in-slice and cross-slice attention,” Comput. Biol. Med., vol. 182, Art. no. 109173, 2024, doi: 10.1016/j.compbiomed.2024.109173.



      
[9]

A. L. Y. Hung, H. Zheng, Q. Miao, S. S. Raman, D. Terzopoulos, and K. Sung, “CAT-Net: A cross-slice attention transformer model for prostate zonal segmentation in MRI,” IEEE Trans. Med. Imaging, vol. 42, no. 1, pp. 291–303, 2023, doi: 10.1109/TMI.2022.3211764.



      
[10]

F. Isensee, P. F. Jaeger, S. A. A. Kohl, J. Petersen, and K. H. Maier-Hein, “nnU-Net: A self-configuring method for deep learning-based biomedical image segmentation,” Nat. Methods, vol. 18, no. 2, pp. 203–211, 2021, doi: 10.1038/s41592-020-01008-z.



      
[11]

A. Vaswani et al., “Attention is all you need,” in Adv. Neural Inf. Process. Syst., 2017, vol. 30, pp. 5998–6008. [Online]. Available: https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html



      
[12]

F. Milletari, N. Navab, and S.-A. Ahmadi, “V-Net: Fully convolutional neural networks for volumetric medical image segmentation,” in Proc. 4th Int. Conf. 3D Vis. (3DV), 2016, pp. 565–571, doi: 10.1109/3DV.2016.79.



      
[13]

D. Karimi and S. E. Salcudean, “Reducing the Hausdorff distance in medical image segmentation with convolutional neural networks,” IEEE Trans. Med. Imaging, vol. 39, no. 2, pp. 499–513, 2020, doi: 10.1109/TMI.2019.2930068.



      
[14]

A. A. Taha and A. Hanbury, “Metrics for evaluating 3D medical image segmentation: Analysis, selection, and tool,” BMC Med. Imaging, vol. 15, Art. no. 29, 2015, doi: 10.1186/s12880-015-0068-x.



      
[15]

L. Maier-Hein et al., “Metrics reloaded: Recommendations for image analysis validation,” Nat. Methods, vol. 21, no. 2, pp. 195–212, 2024, doi: 10.1038/s41592-023-02151-z.



      
[16]

A. Reinke et al., “Understanding metric-related pitfalls in image analysis validation,” Nat. Methods, vol. 21, no. 2, pp. 182–194, 2024, doi: 10.1038/s41592-023-02150-0.



      
[17]

D. S. Marcus, T. H. Wang, J. Parker, J. G. Csernansky, J. C. Morris, and R. L. Buckner, “Open Access Series of Imaging Studies (OASIS): Cross-sectional MRI data in young, middle aged, nondemented, and demented older adults,” J. Cogn. Neurosci., vol. 19, no. 9, pp. 1498–1507, 2007, doi: 10.1162/jocn.2007.19.9.1498.



      
[18]

A. Hering et al., “Learn2Reg: Comprehensive multi-task medical image registration challenge, dataset and evaluation in the era of deep learni
  - rev_ev_d309de947b5e859710558bce · wrk_a6147a32976924f4a6af2eda · parsed_314e179392ee99359f13fd86 [0, 8000): 
Automatic Brain Tumor Segmentation Using Deep Learning Methods



Mohsen Yaghoubi Suraki


2024



Note: This is an unpublished research report prepared by the author in 2024. It is made publicly available here as a record of the author’s independent research work.


© 2024 Mohsen Yaghoubi Suraki









Abstract



Glioma is a harmful brain tumor that requires early detection to ensure better health results. Early detection of this tumor is key for effective treatment and requires an automated segmentation process. However, it is a challenging task to find tumors due to tumor characteristics like location and size. A reliable method to accurately separate tumor zones from healthy tissues is deep learning models, which have shown promising results over the last few years. In this research, an Adaptive Dual Residual U-Net with Attention Gate and Multiscale Spatial Attention Mechanisms (ADRUwAMS) is introduced. This model is an innovative combination of adaptive dual residual networks, attention mechanisms, and multiscale spatial attention. The dual adaptive residual network architecture captures high-level semantic and intricate low-level details from brain images, ensuring precise segmentation of different tumor parts, types, and hard regions. The attention gates use gating and input signals to compute attention coefficients for the input features, and multiscale spatial attention generates scaled attention maps and combines these features to hold the most significant information about the brain tumor. We trained the model for 200 epochs using the ReLU activation function on BraTS 2020 and BraTS 2019 datasets. These improvements resulted in high accuracy for tumor detection and segmentation on BraTS 2020, achieving dice scores of 0.9229 for the whole tumor, 0.8432 for the tumor core, and 0.8004 for the enhancing tumor.






Acknowledgements



Thanks to everyone who supported me along the way.






Chapter 1 Introduction



In the interdisciplinary fields of computer science and medical imaging, the application of artificial intelligence has become a pivotal element for breakthroughs in the diagnosis of brain tumors. This tumor, which is an abnormal growth of cells, poses a significant threat to the patient’s health and survival. Given the complexity and variability of brain tumors like size, location, and malignancy, precise and early detection is not just a medical necessity but a technological challenge.
Brain tumors can be detected through medical imaging, and among the medical imaging technologies, magnetic resonance imaging (MRI) has created new opportunities in healthcare diagnostics  [1]. There are four modalities in MRI images for tumor: fluid-attenuated inversion recovery (FLAIR), T1 weighted (T1), T2 weighted (T2), and contrast-enhanced T1 weighted (T1ce). Fig 1.1 shows different modalities along with their ground truth.



 Refer to caption 
Figure 1.1: Display of four brain MRI modalities (FLAIR, T1, T1ce, T2) on the left alongside the corresponding Ground Truth segmentation on the right


The landscape of tumor detection and segmentation has traditionally depended on manual interpretation of medical images. However, these methods are often time-consuming and possibly subject to human error. This highlights the need for automated, accurate, and efficient techniques. Alongside this, the field of computer science has witnessed a significant increase in the capabilities of machine learning, especially with the advent of deep learning techniques. Among various deep learning architectures, convolutional neural networks (CNNs) have emerged as particularly effective in image recognition and segmentation tasks  [2]. However, these methods typically employ additional convolutional layers and pooling layers, which can lead to a network degradation problem. This often results in reducing segmentation accuracy and the overall performance of the model.
To address this challenge, various techniques have been explored, such as skip connections  [3], residual connections  [4], and attention mechanisms  [5]. These methods aim to alleviate the negative effects of network degradation and maintain or even enhance segmentation precision. Residual networks, for instance, were introduced as a solution to increase the performance of deep neural networks  [4]. Alongside these developments, the U-Net Architecture has become a widely adopted framework in this field  [3]. This research proposes a novel 3D-Net model to segment a brain tumor. This enhanced model integrates a new architecture of advanced attention gates, multiscale spatial attention, and two ResNet blocks with adaptive skip connection into the traditional U-Net framework. Our experiments aim to demonstrate that this model offers improved performance over existing architectures in brain tumor segmentation. The contributions of this study are summarized as follows:


• 

In this research, an adaptive dual residual block is introduced for nuanced feature extraction from brain MRI scans. This sequential residual block helps to distinguish high-level semantics and intricate details crucial for precise segmentation.




• 

Our model employs a multi-scale spatial attention mechanism with varied convolutional kernel sizes (3x3, 5x5, 7x7) to create scaled attention maps. This method enhances tumor segmentation accuracy by focusing on critical spatial features across scales.




• 

The refined attention gate mechanism also utilizes sequential processing and group normalization, offering sophisticated feature modulation.




• 

Evaluated on 2019, and 2020 Brain Tumor Segmentation (BraTS) datasets  [6], our model showcases remarkable segmentation improvements, validated by enhanced Dice scores.










Chapter 2 Literature Review



The field of brain tumor segmentation has experienced substantial advancements and deep learning methods have revolutionized the field of medical imaging, particularly CNNs. These algorithms excel at automatically learning hierarchical feature representations from medical images for tasks such as image classification, and image segmentation. In this section, we delve into the literature reviews of Semantic Brain Tumor Segmentation, exploring the various aspects of deep learning modules employed in our study.




2.1 Semantic Brain Tumor Segmentation



Semantic segmentation plays a pivotal role in medical imaging by delineating specific structures and regions within medical scans. It refers to the process of partitioning an image into several segments with the aim of simplifying its representation into something more meaningful and easier to analyze. In the context of medical imaging, semantic segmentation helps in identifying and classifying pathology, anatomical structures, or regions of interest  [2].
Glioma is a brain tumor that originates in glial cells, and it represents the majority of primary brain tumors  [7]. Tumors are classified on a scale from I to IV, with grade I tumors growing slowly and grade IV tumors growing quickly. A grade I tumor is deemed benign, while a grade IV tumor is considered malignant. This classification system for tumors was created by the World Health Organization in 2007 and updated in 2016  [8]. In a medical context, a simpler grading system is often applied to gliomas, where grades I to II are categorized as Low-Grade Glioma (LGG) and grades III to IV as High-Grade Glioma (HGG). However, this tumor is divided into three distinct groups in the BraTS dataset  [6], which is used in this research. Key types of tumor tissues that are commonly segmented include necrosis, edema, and enhancing tumors. Fig 1.2 shows these annotations.



 Refer to caption 
Figure 2.1: Illustration of Brain Tumor Segmentation and Annotations. The left side displays MRI scans highlighting the whole tumor, tumor core, and enhancing tumor regions. The rightmost image presents a detailed annotation of tumor components, including edema/invasion, non-enhancing, enhancin
  - rev_ev_3f37043bbb9617593dc07e8d · wrk_a6147a32976924f4a6af2eda · parsed_314e179392ee99359f13fd86 [8000, 16000): g, and necrosis regions as per the BraTS standards.  [6]


On the right side, the different glioma sub-regions as identified on MRI scans; Edema denotes areas experiencing fluid accumulation, generally surrounding necrotic or rapidly growing tumor zones, manifesting as swelling or fluid retention, Non-enhancing refers to a portion of the tumor that does not show an increased signal intensity after the administration of a contrast agent (gadolinium), Enhancing Tumor shows active cellular proliferation and it factors critical for malignancy determination, Necrosis: it is identified in tumor segments where cell death has occurred, typically central within the tumor, reflecting areas of uncontrolled cellular demise. On the left side, there are three specific sub-regions for evaluation: the enhancing tumor (ET), the tumor core (TC), and the whole tumor (WT). Enhancing Tumor (ET) is the region that shows hyper-intensity on T1-weighted post-contrast images (T1Gd) compared to both the T1 images and normal white matter on T1Gd images. It is the active tumor area that takes up contrast agent.
Tumor Core (TC) is the central area of the tumor, typically targeted for surgical resection. The TC includes the ET, as well as the necrotic (NCR, fluid-filled) and non-enhancing (NET, solid) parts of the tumor. Whole Tumor (WT) is the region that encompasses the full extent of the disease, combining the TC and the peritumoral edema (ED). The ED is usually characterized by a hyper-intense signal on Fluid-attenuated inversion recovery (FLAIR) MRI scans.
Traditional methods, such as registration-based approaches  [9] and atlas-based techniques  [10], have laid the groundwork for medical image segmentation by utilizing statistical shape models and multi-atlas label fusion. In  [11], a comparative study presents an overview of deep learning approaches against traditional methods. The development and application of U-Net for medical image segmentation is an example of how deep learning methodologies have transformed the field, especially in terms of efficiency and accuracy  [3].






2.2 Convolutional Neural Networks (CNNs)



Convolutional Neural Networks (CNNs) form the backbone of most deep learning approaches to medical image analysis. Introduced in the 1980s by Fukushima  [12] and popularized by LeCun et al  [13]. CNNs could extract intricate patterns from medical images, such as MRIs or CT scans, learning features and patterns relevant to diseases, anomalies, and physiological structures  [14]. Research by Havaei et al.  [2] highlighted the adaptability of CNNs in accurately segmenting brain tumors and Akkus et al. further highlighted the pivotal role of CNNs in advancing brain MRI segmentation  [15]. The brain tumor segmentation (BraTS) benchmark, discussed by Menze et al.  [6], serves as a vital tool for evaluating CNN segmentation models. Additionally, Kamnitsas et al presented an advanced multi-scale 3D CNN that significantly improves brain lesion segmentation  [16]. The application of CNNs in brain tumor segmentation has been marked by continuous innovation, with architectures like U-Net  [3] and its variants being specifically tailored for medical imaging challenges. These models adapt the foundational principles of CNNs to address the unique complexities of tumor segmentation.






2.3 U-Net Architecture



A significant leap in medical image segmentation was the introduction of the U-Net architecture. U-Net is a type of CNNs that has been optimized for biomedical image segmentation tasks and provide fast and precise image segmentation  [3]. The novelty of U-Net lies in its symmetrical expanding path, which complements the traditional contracting path of its CNN layers. The contracting path, akin to a standard CNN, decreases the spatial size of the input while increasing the depth. This characteristic helps in capturing the context from the input images. Conversely, the expanding path allows for upsampling of feature maps and the recovery of spatial information, facilitating precise pixel-level predictions.
Another unique feature of the U-Net architecture is its skip connections. These connections enable information transfer between layers of the same size in the reducing path to their corresponding layers in the enlarging path. This element facilitates the network in leveraging both local and global contexts to achieve improved segmentation results.






2.4 Residual Networks



Residual Networks, or ResNets  [4], address the problem of training deep neural networks by using skip connections or shortcuts, known as ”residual blocks”. These links enable the model to establish a function that guarantees each subsequent layer will operate at least as effective as the preceding one, helping to reduce the issue of diminishing gradients. The main idea is to redefine the underlying mapping to be learned by the network, making optimizing and enabling the training of deeper networks easier. Adding these residual connections to U-Net can help learn more complex mappings and make optimization easier, thus potentially improving the model’s performance on complex segmentation tasks.
Despite the significant achievements of ResNets, they are not flawless. In particular, their performance on segmentation tasks, including brain tumor segmentation, can be improved further. In  [17], a system utilizing an 18-layer ResNet architecture is proposed for identifying brain tumor types. Another study  [18], introduces a multipathway architecture built upon the U-Net with residual connections, which efficiently predicts multiple tumor types in a single pass. Furthermore, a paper  [19] presents a model that combines a modified LinkNet structure with the ResNet152 for advanced tumor segmentation. While ResNets provides a powerful tool for deep learning tasks, their potential can be further unleashed through the right combination of its methods and architectures. Fig 2.2 describes two distinct neural network block diagrams  [20]. The left one is the Regular Block. It starts with an input labeled ”x,” which is passed through a ”Weight layer.” After this layer, the result is processed by an ”Activation function.” The final outcome from this sequence is denoted as ”f(x).” The second diagram represents the Residual Block. Like the regular block, it initiates with an input labeled ”x” which traverses through a ”Weight layer” and then an ”Activation function.” A distinctive feature of the residual block is the addition of the original input ”x” directly to the output of the second activation function. This addition of the original input to the final output differentiates the residual block from the regular one, enabling the network to learn residual or difference functions more efficiently.



 Refer to caption 
Figure 2.2: Comparison of neural network blocks: Standard vs. Residual. The standard block directly learns the desired mapping  f(x) , while the residual block learns the residual  g(x)=f(x)-x , facilitating easier learning of the identity function  f(x)=x .  [20]




2.5 Attention Mechanisms



Attention mechanisms initially presented in Natural Language Processing (NLP)  [21] and have gained popularity in many other areas, including computer vision  [5]. In the landscape of attention mechanisms, several innovative approaches such as Transformer models  [5], Convolutional Block Attention Module (CBAM)  [22], and Squeeze-and-Excitation (SE) networks  [23] have emerged, and among these attention mechanisms, we select Attention Gate (AG)  [24] and Spatial Attention  [22] for their unique attributes suited to the challenges of brain tumor segmentation. These methods demonstrated effectiveness in medical imaging tasks and their computational efficiency, which is crucial for processing the large volumes of data typical in this domain  [25].




2.5.1 Attention Gates


\justify
Attention Gate (AG) is a type of attention mechanism that allows the network to concentrate on distinct areas of the
  - rev_ev_836d0529691d1ffc21e191e8 · wrk_a6147a32976924f4a6af2eda · parsed_314e179392ee99359f13fd86 [16000, 24000):  input image  [26]. Fig 2.3 depicts an attention gate (AG) module designed to enhance feature representation selectively by focusing on relevant information within an input. This process involves element-wise multiplication of the input features with attention coefficients, followed by a resampler to align the attended features back onto the original shape  [27]. The gating path can improve the model’s performance by emphasizing relevant features and diminishing the irrelevant ones.



 Refer to caption 
Figure 2.3: Diagram of the Attention Gate Module, showing the selective focus mechanism on important input features through attention coefficients and subsequent feature refinement for enhanced model performance  [27]


In recent years, the integration of the Attention Gate mechanism into the U-Net architecture has become a prevalent approach for brain tumor segmentation. One study  [28] introduced the GCAUNet model, which accentuates tumor details through a detail recovering path, enriches key features using a group cross-channel attention module, and captures a multiscale context with a multiscale input path. Another study  [29] presented the Attention Res-UNet with Guided Decoder (ARU-GD). This innovative deep learning architecture combines a guided decoder with attention gates, generating advanced feature maps that selectively activate relevant information. A separate study  [30] unveiled the Multimodal Attention-gated Cascaded U-Net (MAC U-Net). Specifically tailored for the detection and segmentation of early-stage low-grade brain tumors, this model integrates group normalization, attention gates, and skip connections to enhance precision. Further exploring the potential of attention mechanisms, another study  [31] introduced the AGResU-Net. This model seamlessly merges residual modules and attention gates within the foundational U-Net framework, making it especially effective for segmenting smaller tumors.






2.5.2 Spatial Attention



Spatial attention allows the network to focus on pertinent sections of the image. However, this attention mechanism works by assigning varying importance levels to different spatial locations  [22]. This capability can assist the model in concentrating on the image regions that hold the most details about the target. Figure 2.4 illustrates the spatial attention module, which processes a feature map through pooling operations before passing it through a convolutional layer  [22]. The resulting spatial attention map emphasizes specific areas of the input feature map, thereby enhancing feature extraction for subsequent layers of the neural network. Using multiscale spatial attention offers a nuanced approach to analyzing images across various scales. This mechanism enables models to dynamically adjust their focus, emphasizing different spatial regions and scales within an image to capture both granular details and broader contextual information. For instance, the MDA-Unet introduces a sophisticated multi-scale spatial attention module that leverages spatial attention maps from a hybrid hierarchical structure  [32]. Similarly, MSCSA-Net employs a blend of local channel spatial attention and multi-scale strategies to improve semantic segmentation of complex remote sensing images [33]. These advancements highlight the growing role of attention mechanisms in refining image segmentation models.



 Refer to caption 
Figure 2.4: The Spatial Attention Module diagram, illustrating the process where the network assigns variable importance to different areas of the input, enhancing the focus on regions with critical information by refining features through pooling and convolutional layers.  [22]


A variety of novel architectures have been proposed with the integration of Spatial attention mechanism. One such development is presented in a study [34] where the authors introduced the Efficient Spatial Attention Network (ESA-Net). This model, an optimized variant of the renowned U-Net, incorporates the innovative Efficient Spatial Attention (ESA) blocks. These blocks, made up of depthwise separable convolution layers coupled with a spatial attention module, are designed to bolster both efficiency and accuracy. Furthering the exploration of attention mechanisms, another study  [35] showcased the SCAR U-Net, a 3D residual U-Net architecture. Distinguished by its integration of channel and spatial attention processes, this model also employs residual blocks and leverages a complex loss function. With attention gates strategically positioned between its sampling blocks and a range of data preprocessing techniques, the SCAR U-Net is tailored for effective brain tumor segmentation. Another contribution to this field is outlined in a study  [36], where the SA2FNet was unveiled. This 3D spatial attention-centric network targets the challenge of inadequate feature fusion. By harnessing spatial attention mechanisms, the SA2FNet meticulously refines and amalgamates low-level and high-level features, resulting in enriched segmentation details. Additionally, the inclusion of deep supervision ensures accelerated training convergence, thereby enhancing the model’s ability to discern features in its early stages.








2.6 Dataset Description



In this research, we utilize the BraTS 2020 dataset. This data was compiled for the Multimodal Brain Tumor Segmentation Challenge (BraTS)  [37]. This dataset comprises four 3D MRI modalities of brain scans for 369 patients with Glioma. Each modality responds differently to the water content of the brain, and each 3D scan features a dimension of 240 x 240 x 155 slices, offering a comprehensive view of the brain’s structure.
The BraTS 2020 dataset includes four labels: Label 0 (Background), Label 1 (Necrosis and non-enhancing tumor), Label 2 (Edema), and Label 4 (Enhancing tumor). Each of these labels corresponds to unique characteristics of the brain scans, which are individually marked by one to four neuroradiologists. For the purpose of this study, labels 1, 2, and 4 were transformed into separate binary segmentation masks. Building on our primary training, we further experimented with BraTS 2019 datasets  [6] [38] [39]. The BraTS 2019 dataset introduced a training set of 335 glial tumor cases. Its validation data, comprising 125 cases.








Chapter 3 Problem Statement



Brain tumor segmentation in medical imaging is a critical yet challenging task in the realm of computer-aided diagnosis and treatment planning. One of the primary challenges in brain tumor segmentation is the inherent variability of tumors. Tumors vary greatly in size, shape, location, and even within the same type of tumor, like gliomas  [8]. This variability makes it difficult to design a one-size-fits-all algorithm for tumor segmentation. As a result, segmentation models often suffer from a lack of generalizability when applied to diverse datasets.
While deep learning models, especially convolutional neural networks (CNNs), have shown great promise in this domain, they are not without their limitations. A common issue is the requirement of large amounts of labeled data. Annotating medical images for training these models is time-consuming and requires expert knowledge, making it a costly and labor-intensive process  [14].
The quality and availability of medical imaging data pose another significant challenge. High-quality, annotated datasets like those from the BraTS challenge are limited, and there’s a lack of standardized protocols across different institutions and regions, leading to variations in imaging data quality. This inconsistency can severely affect the performance of deep learning models trained on specific datasets  [38].




3.1 Research Objectives



Given these challenges, the primary objective of this research is to develop an advanced deep learning-based framework for brain tumor segmentation that addresses the issues of variability in tumor presentation and limitations in current models. To satisfy thi
  - rev_ev_c0c88562fa370ad1cddbb5ee · wrk_a6147a32976924f4a6af2eda · parsed_314e179392ee99359f13fd86 [24000, 32000): s objective, it is important to answer this question ”To what extent can a deep learning-based framework, enhanced with attention mechanisms and ResNet improve the generalizability, efficiency with limited annotations, accuracy, and adaptability in brain tumor segmentation?” The research aims to:


• 

Develop a 3D U-Net architecture enhanced with multiscale spatial attention and attention gates. This architecture aims to focus the model’s learning on relevant features across different scales, improving segmentation accuracy. The multiscale spatial attention mechanism allows the model to prioritize areas of interest within the images, addressing the challenge of tumor variability. Attention gates are integrated to refine the model’s focus further, improving the precision of segmentation across varying tumor presentations.




• 

Apply a stratified division of the dataset to ensure a fair and representative distribution of tumor types (NET, ED, ET) and sizes across training, validation, and testing sets. This strategy is intended to mitigate sampling bias and improve the model’s generalization capability across varied tumor presentations. The methodology involves Computing tumor size, and voxel counts for each subtype within patient data and categorizing tumor sizes and subtypes to facilitate stratified sampling. We used 5 Fold for cross-validation while preserving the proportion of each category across the splits.




• 

Utilize segmentation performance metrics such as Dice coefficient, Hausdorff distance, Sensitivity, and Specificity to evaluate the accuracy and reliability of the segmentation. The statistical significance of improvements observed in these metrics will be evaluated using paired t-tests, verifying if the proposed model’s improvements are statistically significant and not due to chance. Additionally, calculating Cohen’s d will quantify these improvements’ effect sizes, providing context on their real-world impact.




• 

Benchmark the developed model against existing state-of-the-art models on the same datasets to highlight advancements in segmentation accuracy, generalizability, and efficiency with limited annotations.








The successful development of a robust and reliable brain tumor segmentation tool has the potential to significantly impact clinical practices. It can aid in accurate diagnosis, facilitate personalized treatment planning, and potentially improve patient outcomes in brain tumor cases. Moreover, this research could pave the way for further advancements in applying deep learning in medical imaging, beyond brain tumors, to other areas of diagnostic imaging.








Chapter 4 Proposed Method



Despite of many advantages of using U-Net in segmentation, it exhibits certain limitations for more complex tasks such as brain tumor segmentation, particularly when the regions of interest in an image are small or subtle  [6]. To overcome these challenges, several enhancements have been proposed to address U-Net’s limitations. One of the significant adaptations is the development of a 3D U-Net, which extends U-Net’s 2D operations into 3D, thereby enabling more effective handling of volumetric images  [40]. This variation has proved particularly useful in tasks such as brain tumor segmentation, which utilizes three-dimensional MRI scans. Furthermore, the integration of residual connections and attention mechanisms has shown promising results. Residual U-Net, for instance, merges the benefits of U-Net and Residual Network (ResNet), enabling deeper networks without the issue of vanishing gradients  [4].
On the other hand, Attention U-Net uses attention gates to selectively focus on relevant features and suppress irrelevant ones, potentially improving segmentation performance in complex tasks  [26]. While U-Net has established a significant foundation for biomedical image segmentation, there still exists potential for further improvements. By embracing approaches such as residual learning, attention mechanisms, and complex connection structures, the proficiency and versatility of biomedical image segmentation can steadily progress.
The first significant innovation in the Adaptive Dual Residual U-Net with Attention Gate and Multiscale Spatial Attention Mechanisms (ADRUwAMS) is the integration of adaptive dual residual connections in the form of Residual Blocks (ResBlocks). These ResBlocks form the backbone of the encoder part of the model, replacing the traditional convolutional layers used in U-Net models. Each ResBlock incorporates two 3D convolutional layers, utilizing ReLU activations and Group Normalization for effective feature extraction. The residual connection within each block allows the model to bypass the main layers if necessary, alleviating potential issues of vanishing or exploding gradients and enabling the model to learn identity functions. Consequently, the ResBlocks helps capture both simple and complex patterns in the data across different levels of abstraction.
The ADRUwAMS’s main strength comes from its advanced attention mechanisms, which include both spatial attention and attention gates. The spatial attention blocks apply a multiscale 3D convolution to the input and use a sigmoid activation function to generate a spatial attention map. These different scaled attention maps are added together and then multiplied with the original input to direct the model’s attention toward the regions of extracted features that hold the most significant information. Meanwhile, the attention gates use gating and input signals to compute attention coefficients for the input features. This gate guides the network to give more emphasis to certain channels and suppress others, facilitating the model’s ability to identify intricate and varied dependencies in the 3D input data. The proposed architecture is illustrated in Figure 4.1.



 Refer to caption 
Figure 4.1: Depiction of the Adaptive Dual Residual U-Net with Attention Gate and Multiscale Spatial Attention Mechanisms (ADRUwAMS), showcasing the integration of advanced attention features for enhancing salient features across multiple scales in 3D input data.


The model’s structure is designed to extract and enhance relevant features from images through a sophisticated downsampling and upsampling process. Initially, the downsampling path employs encoder blocks that sequentially double the feature maps, beginning with eight. Each encoder block comprises two residual blocks and a max-pooling layer, crucial for capturing the contextual details of the input image. This is followed by a bottleneck stage that processes the features without further downsampling. Then, in the decoding phase, a transposed 3D convolution expands the feature maps, which are then filtered through an attention gate to highlight salient features and suppress the less relevant ones. Additionally, a spatial attention mechanism applies varying weights across the feature map to spotlight areas of interest. This allows the model to focus on the most informative regions. After this attention-focused processing, two residual blocks refine the features at each decoding stage, which restores the spatial resolution step by step until the output is fully reconstructed. In the final step, a convolution layer of 1×1×1 dimensions is utilized to transform the multi-channel feature maps to the requisite number of classes, producing the ultimate segmentation map. In this case, the output size is (1, 3, 128, 128, 128), where 3 represents the number of segmentation classes. The proposed model employs an encoder-decoder architecture with residual connections, attention gates, and spatial attention mechanisms. It shows the potential for accurate volumetric segmentation by combining the context information from the encoder pathway and the localization cues from the decoder pathway, which are further enhanced by the attention mechanisms.




In the dual ResNet block, the output of one block serves as the input to the subs
  - rev_ev_a3978be5e22bc933c6b0c59a · wrk_a6147a32976924f4a6af2eda · parsed_314e179392ee99359f13fd86 [32000, 40000): equent block and the shortcut connection in a ResNet block is used to add the input X to the output of the ResNet block’s layers, which can either be an identity mapping or a convolutional transformation to match the dimensions. For a given input tensor X to the ResNet block, the shortcut connection Y is defined as follows:







	
 Y=\begin{cases}X,&\parbox{284.52756pt}{if the number of input channels $C_{in}$ equals the number of output channels $C_{out}$}\\
GN(Conv_{1\times 1\times 1}(X)),&\text{otherwise}\end{cases} 	
	
(4.1)	





Where GN stands for Group Normalization and  Conv_{3\times 3\times 3}  is a convolution operation with a filter size of  3\times 3\times 3  which is used to match the number of channels of the input  X  to the dimensions required for element-wise addition with the output of the ResNet block’s layers. The condition checks if the number of input channels  C_{in}  is the same as the number of output channels  C_{out} . If the condition is met, the shortcut is an identity mapping; if not, a convolutional layer followed by normalization is applied to adjust the dimensions accordingly. This shortcut connection  Y  is then element-wise added to the output of the sequential convolutional layers within the ResNet block to form the final output of the ResNet block,  F_{\text{ResNet}} . The ResNet Convolutional Layers and the ResNet Block Output are as follows:







	
 F_{1}=GN\left(Conv_{3\times 3\times 3}\left(ReLU\left(GN\left(Conv_{3\times 3\times 3}(X)\right)\right)\right)\right) 	
	
(4.2)	








	
 F_{\text{ResNet}}=ReLU(F_{1}+Y) 	
	
(4.3)	





 F_{\text{ResNet}}  will be the input tensor to the Attention Gate, which can be  G  as gating signal if comes from encoder and  X_{dec}  if it comes from decoder layer. The transformation operations for both two inputs are as follows:







	
 G_{\text{trans}}=ReLU\left(GN\left(Conv_{1\times 1\times 1}(G)\right)\right) 	
	
(4.4)	








	
 X_{\text{trans}}=ReLU\left(GN\left(Conv_{1\times 1\times 1}(X_{dec})\right)\right) 	
	
(4.5)	





Then the transformed gating signal and features are then combined, and Attention coefficients  \psi  are computed by applying a sigmoid activation to a convolved output.







	
 \psi=\sigma(\text{Conv}_{1\times 1\times 1}(G_{\text{trans}}+X_{\text{trans}})) 	
	
(4.6)	





Then the attention-modulated feature map  F_{\text{Attn}}  is then obtained by:







	
 F_{\text{Attn}}=X_{\text{dec}}\otimes\psi 	
	
(4.7)	





The attention-modulated feature map then passes through a multiscale spatial attention mechanism that aggregates information across various scales to capture both fine and coarse details:







	
 A_{k}=\sigma(\text{Conv}_{k\times k\times k}(F_{\text{Attn}}))\text{ for }k\in\{3,5,7\} 	
	
(4.8)	





For each kernel size  k  in the set  \{3,5,7\} , the feature map  F_{\text{Attn}}  is convolved to produce an attention map,  A_{k} , followed by a sigmoid activation. These attention maps from different scales are combined to form a single multiscale attention map  S , which is the sum of all  A_{k} .







	
 S=\sum_{k\in\{3,5,7\}}A_{k} 	
	
(4.9)	





The final output,  F_{\text{MSA}} , is the element-wise product of  F_{\text{Attn}}  and the combined attention map  S , thus refining the feature map with contextually relevant information across multiple spatial hierarchies.







	
 F_{\text{MSA}}=F_{\text{Attn}}\odot S 	
	
(4.10)	





A schematic diagram of the proposed architecture is shown in figure 4.2. The proposed architecture employs ResNet blocks as foundational components for feature extraction. Each block processes the input through a series of convolutions, where the kernel size is adjusted to the specific layer’s requirements. To maintain the integrity of the input’s spatial dimensions, a skip connection is employed. To enhance the skip connection, an advanced attention gate is introduced, which uses sequential processing of performing convolution operation for both gating and input signals, with intermediate group normalization and following activation function. Group normalization offers benefits in situations where batch size is small or inconsistent. In addition to the attention mechanism, multiscale spatial attention is integrated into the model to increase the model’s performance. It involves processing 3D Convolution block outputs into attention maps using a Sigmoid Activation block. These maps are then element-wise multiplied with the input tensor, resulting in a weighted tensor with spatially focused features. Finally, the weighted tensor as the output contains the spatially attended features for the next decoder layer.



 Refer to caption 
Figure 4.2: Depiction of a Residual Neural Network (ResNet) with Integrated Attention Mechanisms. The schematic outlines ResNet blocks as the foundation for feature extraction, supplemented by skip connections for spatial integrity, and group normalization for consistent learning. Attention modules further refine the output by transforming the input with 3D convolutional maps and a sigmoid function to direct the model’s learning towards significant areas, resulting in a carefully weighted output prepared for the subsequent decoding phase




Chapter 5 Experimental Results



We implemented a range of preprocessing measures to overcome constraints related to computational resources and harmonize our data. The MRI images in the dataset have the size of 240x240x155, which were cropped to a size of 128x128x128. The reduced dimensionality makes the computational process more feasible and minimizes the risk of overfitting by reducing the complexity of our model. Further preprocessing involved the normalization of image intensities via min-max normalization. This process standardized the intensity range between -1 and 1 across all images, allowing the model to focus on the significant features and reduce potential bias due to different intensity levels.
Moreover, we concatenated all four modalities for each patient to utilize the maximum available information from the scans, creating a 4-channel input. This approach ensures that the model exploits the comprehensive information available in these sequential datasets, allowing us to leverage each MRI modality’s unique features and variations. As a result, the model was trained on data with a dimension of 128x128x128x4, with the fourth dimension representing the four modalities. The model has approximately 3 million parameters and 86.58 GFlops. Also, we used the flipping augmentation technique to increase the dataset.
The choice of the BraTS 2020 dataset for this study was motivated by the quality and diversity of the data it provides. Its public availability and widespread use in the research community further ensure the reproducibility and comparability of our findings. In addition to BraTS2020, we tested our model on BraTS 2019 to evaluate its performance and adaptability to different data. Although this dataset provides less data in compared to BraTS2020, the results highlight our model’s ability to effectively segment whole tumors in compared with the current methods.
Our methodology, built using Python programming language, leverages the capabilities of the PyTorch library  [41]. The optimization process utilized the ADAM optimizer, beginning with a learning rate of 5e-4. To further enhance the training, a learning rate scheduler based on the ReduceLROnPlateau function with patience of 4 was employed. This effectively adjusted the learning rate downwards whenever the model’s performance reached a plateau. In terms of architectural composition, we utilized the ReLU activation function in conjunction with group normalization. This combination has been proven to enhance our model’s stability and performance by normalizing the network. In spite of the constraints related to computational resources, we succeeded in training the model over a cumulative of 200 epochs, using a batch size of 4. Additionally, the input image was
  - rev_ev_7391ae81511b4c5944d7c68e · wrk_a6147a32976924f4a6af2eda · parsed_314e179392ee99359f13fd86 [40000, 48000):  constructed using four modalities stacked together, each with a size of 128*128*128. The data was divided so that 80% was allocated for training, 10% for testing, and 10% for validation.
In the realm of brain tumor analysis, it’s vital to acknowledge the intrinsic challenge posed by imbalanced classes within the datasets. These imbalances can occur when certain types of tumor subregions, such as Necrosis and non-enhancing tumor (NET), peritumoral edema (ED), or enhancing tumor (ET), are underrepresented or overrepresented relative to others. Such disparities can significantly skew the model’s learning process, leading to biased predictions and potentially undermining the model’s clinical utility. To counteract this, dividing the datasets to address imbalanced classes is an essential step that ensures a more effective and equitable distribution of data. By stratifying the dataset based on the prevalence of each tumor subregion, researchers can create more balanced datasets that accurately reflect the variety of tumor characteristics encountered in clinical practice. Therefore, the correlations between these subregions and the overall tumor size are evaluated for each patient. The correlation coefficient between NET and tumor size is approximately 0.58, suggesting a moderate positive correlation. This means that as the tumor size increases, the volume of the necrosis and non-enhancing tumor tends to increase as well, but not as strongly as the other components. The correlation between ED and tumor size is approximately 0.81, which indicates a strong positive correlation. This is visible in the scatter plot showing that patients with larger tumors tend to have more extensive peritumoral edema. This could suggest that as the tumor grows, it causes more inflammation and disruption to the surrounding brain tissue, resulting in more edema. The correlation coefficient between ET and tumor size is approximately 0.49, indicating a moderate positive correlation, although it is weaker than the correlation between ED and tumor size. This plot shows that while there is a trend for enhancing tumors to be larger when the overall tumor size is bigger, the relationship is not as consistent or strong as with ED. This could imply that other factors besides overall tumor size might influence the volume of the enhancing tumor.



 Refer to caption 
Figure 5.1: Scatter plots illustrating the correlation between the size of various tumor sub-regions (NET, ED, and ET) and the overall tumor volume. The graphs indicate varying degrees of association


Given the varying correlation strengths between tumor size and the subregions of NET, ED, and ET, it is clear that these metrics reflect different aspects of the tumor’s biology. Stratification based on these features ensures that each set contains a representative distribution of these characteristics, which is crucial for the generalization of the model and its consistency in evaluation. Without this careful distribution, the model might perform well on the test set simply because the test set has an unrepresentative distribution of easy or hard cases based on tumor composition.




To verify the efficiency and enhancement in the segmentation performance of our developed model, we employed five-fold cross-validation. Cross-validation is a robust statistical technique used to evaluate the performance and stability of predictive models. Fig 5.2 illustrates a comprehensive stratified five-fold cross-validation scheme. The delineation into training, validation, and test sets for each fold ensures that each subset not only receives diverse instances from the dataset but also maintains a proportional distribution of key tumor features (NET, ED, and ET).



 Refer to caption 
Figure 5.2: Bar charts representing the distribution of key tumor features (NET, ED, and ET) across training, validation, and test datasets for each of the five folds in a cross-validation framework.


Evaluation measures



A. Dice Coefficient Score



The Dice Coefficient Score (DSC) is a metric employed to assess the likeness between two sets. Within the scope of image segmentation, for example, in brain tumor segmentation, these ”sets” indicate the anticipated segmentation and the actual or ’ground truth’ segmentation.




DSC is particularly beneficial in medical imaging because it provides a measure of overlap that is easy to interpret. It evaluates how close the predicted segmentation is to the actual segmentation by quantifying the spatial overlap accuracy. Therefore, a higher DSC suggests a higher match between the predicted and actual values, leading to better segmentation results.




The DSC Equation is calculated as follows:




	
 DSC=\frac{2\times|X\cap Y|}{|X|+|Y|} 	
	
(5.1)	


In this context,  X  represents the anticipated segmentation, while  Y  stands for the actual truth. The symbol  \cap  implies intersection, and  |\cdot|  signifies the magnitude of the set. Each voxel of the tumor is tagged as 1, and those not part of the tumor are tagged as 0.






B. Hausdorff Distance



The Hausdorff Distance (HD) is a well-liked metric for assessing the similarity between two sets of points  [42]. It essentially measures the maximum distance between any point in one set and its closest corresponding point in the other set. Lower Hausdorff distance indicates a closer match between the automated segmentation and the ground truth, signifying better segmentation accuracy and higher Hausdorff distance implies a larger discrepancy between the boundaries, suggesting potential errors in the segmentation. The Hausdorff distance  d_{H}(X,Y)  is a metric used to measure the extent to which two sets  X  and  Y  differ. It is defined as:







	
 d_{H}(X,Y)=\max\left\{\sup_{x\in X}\inf_{y\in Y}d(x,y),\sup_{y\in Y}\inf_{x\in X}d(y,x)\right\} 	
	
(5.2)	





Where  d(x,y)  is the distance between points  x  and  y ,  \sup  represents the supremum, capturing the largest of the minimal distances from points in one set to points in the other, and  \inf  denotes the infimum, the smallest distance from a point to any point in the other set. This measure is especially useful in applications such as image segmentation, where it helps in evaluating the similarity of shapes.






C. Sensitivity



Sensitivity measures the proportion of actual positives that are correctly identified by the model. In the context of brain tumor segmentation, it quantifies how effectively the model identifies tumor voxels. High sensitivity minimizes the risk of overlooking potential tumors. The equation for sensitivity is:







	
 \text{Sensitivity}=\frac{TP}{TP+FN} 	
	
(5.3)	


Where TP (True Positives) is the number of tumor voxels correctly identified as tumor and FN (False Negatives) is the number of tumor voxels incorrectly identified as non-tumor.






C. Specificity



Specificity measures the proportion of actual negatives that are correctly identified by the model. In brain tumor segmentation, it evaluates how well the model identifies non-tumor voxels. Specificity is important to ensure that the model is not overly sensitive and marking too many areas as tumors. The equation for specificity is:




	
 \text{Specificity}=\frac{TN}{TN+FP} 	
	
(5.4)	


Where TN (True Negatives) is the number of non-tumor voxels correctly identified as non-tumor and FP (False Positives) is the number of non-tumor voxels incorrectly identified as tumor.






D. Statistical Significance (Paired t-test)



The paired t-test is utilized to ascertain whether the mean difference between two sets of paired observations significantly deviates from zero. The formula for computing the t-statistic in a paired t-test is expressed as:







	
 t=\frac{\bar{d}}{s_{\bar{d}}} 	
	





where:  \bar{d}  denotes the mean of the differences between the paired observations. This represents the average change between the two sets of paired data (the differences in Dice scores between the ADRUwAMS model and the base 3
  - rev_ev_e237a8b63edf9b58726cb3f6 · wrk_6309c0bfa6aaefb26c532dda · abs_18b7da6a13707cd253deefae [0, 1490): Vision-language models for medical image segmentation often produce masks that conflict with the accompanying text, especially under multi-site/multi-lesion descriptions. We trace this failure to two factors: (i) highly templated and repetitive clinical language causes one-to-one hard contrastive learning to yield numerous false negatives, weakening cross-modal alignment; and (ii) predominantly vision-driven, one-way cross-attention lacks a language-dominant, spatially aware pathway, hindering effective injection of textual semantics into the spatial visual domain. To this end, we propose Consistency-enhanced Two-stage Segmentation (C2Seg). In the pretraining stage, Cluster-aware Contrastive Learning uses a frozen strong baseline to construct an intra-batch text similarity matrix as soft labels, thereby alleviating false negative conflicts and producing more discriminative visual representations. In the fusion stage, we introduce a Bidirectional Complementary Attention Module, where each modality dominates attention along its own path, fostering deep interaction and structural consistency between visual and textual representations. In order to enhance the expressive power of multimodal features, we further adopt KAN-based Attention Gating. Without updating the language encoder, our approach significantly improves text-mask consistency and segmentation accuracy on four public medical imaging datasets. The source code is available at https://github.com/JGuiidev/C2Seg.
  - rev_ev_3fd0f1048af602b5d054b960 · wrk_ec7b1972076b914c076bf3f6 · abs_9782667e1889904d23396355 [0, 1160): Graph attention networks learn neighbor importance through data-dependent coefficients, but standard layers lack explicit control over unreliable feature dimensions and use fixed sharpness of attention coefficient distributions. This paper proposes gated graph attention and learnable temperature for common graph attention mechanisms. Gated graph attention filters feature or message responses to reduce the influence of unreliable dimensions, while learnable temperature dynamically adjusts the sharpness of the attention coefficient distribution. We conduct experiments on five standard node classification benchmarks and five heterophilic benchmarks. On most of these benchmarks, our two modifications improve upon the corresponding graph attention backbones, and combining them can yield further gains. Controlled noise experiments further verify the behavior of the proposed mechanisms under feature perturbations. Theoretical analysis explains these results by showing that gating improves robustness when only part of the feature coordinates are reliable, while temperature is beneficial when global noise weakens the discriminability of node features.
  - rev_ev_52c926bf6a1dae6ae6d3c762 · wrk_6220bde9c9efc5573c2fda3a · abs_490bf406cc6c9da4ee5fef76 [0, 1843): Purpose: Deep learning-based medical image segmentation has achieved remarkable success, yet purely data-driven approaches often fail to exploit the rich mathematical structure inherent in medical images. We investigate whether explicit mathematical inductive biases, specifically matrix spectral analysis and vector calculus operators, can enhance segmentation beyond data-driven learning alone. Methods: We propose M-Net (Math-Augmented Network), which integrates three complementary mathematical priors into U-Net: (1) continuous spectral features derived from the condition number of centered local pixel matrices, providing a differentiable measure of texture ill-conditioning; (2) physical field operators (divergence and a discrete curl-like boundary irregularity operator) computed from image gradient fields, capturing focal intensity extrema and edge non-smoothness; and (3) a Math-Attention Gate (MAG) that adaptively fuses mathematical features with CNN-extracted deep features at skip connections. Results: Experiments on three benchmarks (LiTS, KiTS, and BraTS) show that M-Net achieves Dice scores of 78.42%, 76.15%, and 83.67%, outperforming baseline U-Net by 12.37%, 3.52%, and 5.55% on liver, kidney, and brain tumor segmentation, respectively. Ablations reveal that the condition-number feature contributes a 2.14% gain over binary invertibility features, while MAG adds 1.45% over simple concatenation. Conclusion: M-Net establishes that mathematical inductive biases provide effective complementary information for medical image segmentation. The continuous condition-number feature offers superior gradient information over discrete alternatives, and MAG preserves these priors throughout the network. This work opens avenues for integrating linear algebra and vector calculus into deep architectures for medical imaging.
  - rev_ev_b3e55a583a07e572d3e252dd · wrk_77bfd83c35e6a8f67cb4884b · abs_5eec6b874c70f870cb0b6fe6 [0, 1753): Anterior Segment Optical Coherence Tomography (AS-OCT) is an emerging imaging technique with great potential for diagnosing anterior uveitis, a vision-threatening ocular inflammatory condition. A hallmark of this condition is the presence of inflammatory cells in the eye's anterior chamber, and detecting these cells using AS-OCT images has attracted research interest. While recent efforts aim to replace manual cell detection with automated computer vision approaches, detecting extremely small (minuscule) objects in high-resolution images, such as AS-OCT, poses substantial challenges: (1) each cell appears as a minuscule particle, representing less than 0.005\% of the image, making the detection difficult, and (2) OCT imaging introduces pixel-level noise that can be mistaken for cells, leading to false positive detections. To overcome these challenges, we propose a minuscule cell detection framework through a progressive field-of-view focusing strategy. This strategy systematically refines the detection scope from the whole image to a target region where cells are likely to be present, and further to minuscule regions potentially containing individual cells. Our framework consists of two modules. First, a Field-of-Focus module uses a vision foundation model to segment the target region. Subsequently, a Fine-grained Object Detection module introduces a specialized Minuscule Region Proposal followed by a Spatial Attention Network to distinguish individual cells from noise within the segmented region. Experimental results demonstrate that our framework outperforms state-of-the-art methods for cell detection, providing enhanced efficacy for clinical applications. Our code is publicly available at: https://github.com/joeybyc/MCD.

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：比较证据不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-1：已记录检索执行：arxiv 成功 0 次、失败 0 次、未执行 0 项、部分成功 3 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 0 次、失败 0 次、未执行 0 项、部分成功 3 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- NP-2 恢复停止：An explicit execution budget denial prevents automatic continuation.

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

- Towards Text-Mask Consistency in Medical Image Segmentation：[https://arxiv.org/pdf/2611.27050](https://arxiv.org/pdf/2611.27050)
- Gating and Learnable Temperature for Graph Attention Mechanisms：[https://arxiv.org/pdf/2605.29803](https://arxiv.org/pdf/2605.29803)
- Minuscule Cell Detection in AS-OCT Images with Progressive Field-of-View Focusing：[https://arxiv.org/pdf/2503.12249](https://arxiv.org/pdf/2503.12249)
- G^2RA-NET: Graph-based Cross-Slice Relation Modeling with Attention Gating for Medical Image Segmentation：[https://arxiv.org/pdf/2609.20088](https://arxiv.org/pdf/2609.20088)
- Adaptive Dual Residual U-Net with Attention Gate and Multiscale Spatial Attention Mechanisms (ADRUwAMS)：[https://arxiv.org/pdf/2604.08893](https://arxiv.org/pdf/2604.08893)
- IA-MOT: Instance-Aware Multi-Object Tracking with Motion Consistency：[https://arxiv.org/pdf/2006.13458](https://arxiv.org/pdf/2006.13458)
- M-Net: Integrating Spectral Features and Physical Field Operators into Deep Learning for Medical Image Segmentation：[https://arxiv.org/pdf/2608.12196](https://arxiv.org/pdf/2608.12196)
- Quantum Graph Attention Network: A Novel Quantum Multi-Head Attention Mechanism for Graph Learning：[https://arxiv.org/pdf/2508.17630](https://arxiv.org/pdf/2508.17630)
- loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning：[https://arxiv.org/pdf/2611.29180](https://arxiv.org/pdf/2611.29180)
- Beyond Attention Maps: Understanding and Improving Medical MLLMs via Visual Values：[https://arxiv.org/pdf/2611.29361](https://arxiv.org/pdf/2611.29361)
- Enhanced Deformable Convolution with Center-invariant Offset and Edge-aware Mask：[https://arxiv.org/pdf/2609.10387](https://arxiv.org/pdf/2609.10387)
- Training Vision Transformers to Focus: Emergence of Spatial Attention Head Specialization：[https://arxiv.org/pdf/2611.11890](https://arxiv.org/pdf/2611.11890)
- Saliency-Guided Replay for Continual Learning in Deep Spiking Neural Networks：[https://arxiv.org/pdf/2610.17998](https://arxiv.org/pdf/2610.17998)
- Hierarchical Prompt Injector for Domain Generalization Segmentation：[https://arxiv.org/pdf/2609.05864](https://arxiv.org/pdf/2609.05864)
- FG-DSA: Frequency-Guided Depthwise Separable Attention for Efficient Dense Prediction：[https://arxiv.org/pdf/2611.10653](https://arxiv.org/pdf/2611.10653)
- WiFi based Multi user Activity Recognition via User Conditioned Spatial Attention：[https://arxiv.org/pdf/2609.21530](https://arxiv.org/pdf/2609.21530)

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

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
