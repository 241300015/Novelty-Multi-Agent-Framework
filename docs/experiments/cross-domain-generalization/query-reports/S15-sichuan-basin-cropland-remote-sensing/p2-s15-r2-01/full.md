# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | 基于深度学习的四川盆地丘陵区县域耕地遥感识别研究0 引 言基于深度学习的四川盆地丘陵区县域耕地遥感识别研究 |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T08:31:48+00:00 |
| 材料所属时间 | 2026-11-30T08:07:24+00:00 至 2026-11-30T08:31:48+00:00 |
| 查新范围 | 深度学习、遥感影像、耕地识别、精度评价、丘陵地区
中图分类号：P237
文献标志码：A
文章编号：SA202308002
引用格式：李豪、杜雨秋、肖星竹、陈彦羲. 基于深度学习的四川盆地丘陵区县域耕地遥感识别研究[J]. 智慧农业(中英文)、2024、6(3): 34-45. DOI：10.12133/j.smartag.SA202308002
LI Hao、DU Yuqiu、XIAO Xingzhu、CHEN Yanxi. Remote Sensing Identification Method of Cultivated Land at Hill County of Sichuan Basin Based on Deep Learning[J]. Smart Agriculture、6(3): 34-45. DOI： 10.12133/j. smartag. SA202308002 (in Chinese with English abstract)
## 0 引 言
耕地资源是社会、经济发展的重要基础。虽然中国幅员辽阔、土地资源丰富、但是由于中国地形多为山地丘陵、不利于耕种、耕地资源仅占国土总面积的14.05％<sup>［1］</sup>。现阶段中国耕地资源形势严峻、耕地面积呈下降之势、耕地质量堪忧、集约利用水平低下、耕地后备资源匮乏等问题日益严重<sup>［2］</sup>。因此、为了充分利用和保护耕地、确保国家的粮食安全、实现对生态环境的有效改善、为土地的永续利用打下坚实的基础、实时、精确地获取耕地面积、分布等信息显得尤为重要<sup>［3］</sup>。
现阶段获取耕地信息的方法主要有2种：一是传统的实地调查法。该类方法技术成熟、具有精度高、稳定可靠等优点、但仍存在成本较高、受调查方案设计合理性影响较大、数据精度存在显著差异等较多问题、并且通过该方法获得的可用耕地信息十分有限、无法满足时效性和精度的要求<sup>［4］</sup>。二是遥感监测方法。遥感技术具有信息获取时效性强且信息量大、探测范围大、受地面条件限制少、途径多样等优点、能有效弥补实地调查法的不足之处<sup>［5］</sup>、目前在耕地信息调查方面已得到广泛应用。 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# 基于深度学习的四川盆地丘陵区县域耕地遥感识别研究
<sub>李 豪</sub>1*<sub>，杜雨秋</sub>2，3<sub>，肖星竹</sub>1<sub>，陈彦羲</sub>1
（1. 四川农业大学 资源学院，四川成都 611130，中国；2. 中国科学院地理科学与资源研究所，北京 100101，中国；3. 中国科学院大学，北京 101408，中国）
摘 要：［目的/意义］耕地识别是农业遥感的重要应用领域之一，但现阶段深度学习等人工智能方法在中国西南丘陵区遥感识别的研究应用深度仍然不够，识别精度有待提升。［方法］为了快速、精确地获取耕地面积、分布等信息，基于高分辨率的高分六号（GF-6）遥感影像，运用UNet++、DeeplabV3+、UNet与PSPNet等新型深度学习模型对四川省绵阳市三台县耕地信息进行识别，并对各深度学习模型、传统机器学习方法——随机森林法及新型土地覆盖产品 的识别精度进行对比分析，以期深入探索深度学习方法在地物遥感识别领域的应用前景。［结果和讨论］深度学习模型在F 分数、整体精度（Overall Accuracy, OA）、Kappa系数等精度评价指标的表现上，相比于传统机器学习方法和新型土地覆盖产品均有显著提升，精度提升幅度分别可达 和 ；其中添加了密集跳跃连接技术的 UNet++模型的识别效果最好，其 F 分数、交并比 （Intersection over Union, IoU）、平均交并比（Mean Intersection over Union, MIoU）、OA 值和 Kappa 系数值分别为 0.92、85.93%、81.93%、90.60% 和 0.80。应用模型对 种由仅光谱特征以及光谱 地形特征两种不同特征构建的影像进行耕地提取，光谱 地形特征模型的IoU、OA和Kappa 3个指标比仅光谱特征模型分别提高了0.98%、1.10%和0.01。［结论］深度学习技术在应用于高分辨率遥感影像中的耕地识别方面展现出显著的实用价值，融合光谱和地形特征可以实现信息互补，能进一步改善耕地的识别效果。本研究可为相关部门更好地管理和利用耕地资源、推动农业可持续发展提供技术支撑。
关键词：深度学习；遥感影像；耕地识别；精度评价；丘陵地区
中图分类号：P237
文献标志码：A
文章编号：SA202308002
引用格式：李豪, 杜雨秋, 肖星竹, 陈彦羲. 基于深度学习的四川盆地丘陵区县域耕地遥感识别研究[J]. 智慧农业(中英文), 2024, 6(3): 34-45. DOI：10.12133/j.smartag.SA202308002
LI Hao, DU Yuqiu, XIAO Xingzhu, CHEN Yanxi. Remote Sensing Identification Method of Cultivated

---

## 二、项目科学技术要点

- 提出采用UNet++密集跳跃连接聚合不同层次特征的耕地遥感识别机制，以增强解码器对多层信息的利用。
- 提出将光谱特征与地形特征融合用于耕地提取，通过两类特征的信息互补改善识别效果。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p2-s15-r2-01 |
| 输入来源 | mineru |
| 页数 | 12 |
| 参考文献数量 | 0 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出采用UNet++密集跳跃连接聚合不同层次特征的耕地遥感识别机制，以增强解码器对多层信息的利用。 | A cropland remote-sensing identification mechanism using UNet++ dense skip connections to aggregate features at different levels and enhance the decoder's use of multi-level information. |
| NP-2 | 提出将光谱特征与地形特征融合用于耕地提取，通过两类特征的信息互补改善识别效果。 | A cropland extraction approach that fuses spectral and terrain features, using complementary information from the two feature types to improve identification. |

最终落盘查新点：2 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

---

## 四、查新范围要求

检索范围围绕各查新点的中英文表述及技术特征展开。

---

## 五、文献检索范围及检索策略

### 5.1 文献检索来源

- arXiv

### 5.2 检索词

- 深度学习
- 遥感影像
- 耕地识别
- 精度评价
- 丘陵地区
中图分类号：P237
文献标志码：A
文章编号：SA202308002
引用格式：李豪
- 杜雨秋
- 肖星竹
- 陈彦羲. 基于深度学习的四川盆地丘陵区县域耕地遥感识别研究[J]. 智慧农业(中英文)
- 2024
- 6(3): 34-45. DOI：10.12133/j.smartag.SA202308002
LI Hao
- DU Yuqiu
- XIAO Xingzhu
- CHEN Yanxi. Remote Sensing Identification Method of Cultivated Land at Hill County of Sichuan Basin Based on Deep Learning[J]. Smart Agriculture
- 6(3): 34-45. DOI： 10.12133/j. smartag. SA202308002 (in Chinese with English abstract)
## 0 引 言
耕地资源是社会、经济发展的重要基础。虽然中国幅员辽阔
- 土地资源丰富
- 但是由于中国地形多为山地丘陵
- 不利于耕种
- 耕地资源仅占国土总面积的14.05％<sup>［1］</sup>。现阶段中国耕地资源形势严峻
- 耕地面积呈下降之势
- 耕地质量堪忧、集约利用水平低下、耕地后备资源匮乏等问题日益严重<sup>［2］</sup>。因此
- 为了充分利用和保护耕地
- 确保国家的粮食安全
- 实现对生态环境的有效改善
- 为土地的永续利用打下坚实的基础
- 实时、精确地获取耕地面积、分布等信息显得尤为重要<sup>［3］</sup>。
现阶段获取耕地信息的方法主要有2种：一是传统的实地调查法。该类方法技术成熟
- 具有精度高、稳定可靠等优点
- 但仍存在成本较高
- 受调查方案设计合理性影响较大
- 数据精度存在显著差异等较多问题
- 并且通过该方法获得的可用耕地信息十分有限
- 无法满足时效性和精度的要求<sup>［4］</sup>。二是遥感监测方法。遥感技术具有信息获取时效性强且信息量大、探测范围大、受地面条件限制少、途径多样等优点
- 能有效弥补实地调查法的不足之处<sup>［5］</sup>
- 目前在耕地信息调查方面已得到广泛应用。

### 5.3 检索式

- **NP-1**
  - `all:"UNet++" AND (all:"cropland mapping" OR all:"cropland classification")`（arxiv；零命中）
  - `all:"UNet++" AND (all:"dense skip connections" OR all:"nested skip connections")`（arxiv；部分成功）
  - `all:"UNet++" AND (all:"dense skip connections" OR all:"nested skip connections") AND (all:"multi-level feature fusion" OR all:"multi-scale feature fusion")`（arxiv；零命中）
  - `all:"semantic segmentation" AND (all:"feature pyramid network" OR all:"multi-scale feature fusion")`（arxiv；部分成功）
  - `all:"semantic segmentation" AND (all:"feature pyramid network" OR all:"multi-scale feature fusion") AND (all:"decoder feature fusion" OR all:"multi-level features")`（arxiv；零命中）
- **NP-2**
  - `(all:"cropland mapping" OR all:"cropland extraction") AND (all:"spectral features" OR all:"spectral and terrain")`（arxiv；零命中）
  - `(all:"spectral features" OR all:"spectral data") AND (all:"terrain features" OR all:"topographic variables")`（arxiv；零命中）
  - `(all:"cropland mapping" OR all:"crop classification") AND (all:"terrain information" OR all:"topographic context")`（arxiv；零命中）
  - `(all:"cropland mapping" OR all:"cropland classification" OR all:"agricultural land mapping") AND (all:"spectral" OR all:"topographic variables" OR all:"terrain attributes")`（arxiv；有命中）
  - `(all:"land cover classification" OR all:"land cover mapping") AND (all:"spectral features" OR all:"topographic features" OR all:"terrain attributes")`（arxiv；部分成功）
  - `(all:"crop classification" OR all:"crop mapping" OR all:"agricultural land mapping") AND (all:"terrain correction" OR all:"topographic normalization" OR all:"terrain-aware classification")`（arxiv；零命中）
  - `(all:"land cover classification" OR all:"agricultural parcel classification") AND (all:"feature fusion" OR all:"data fusion")`（arxiv；部分成功）
  - `(all:"land cover classification" OR all:"agricultural parcel classification") AND (all:"feature fusion" OR all:"data fusion") AND (all:"terrain features" OR all:"topographic variables")`（arxiv；零命中）
  - `(all:"remote sensing classification" OR all:"image classification") AND (all:"topographic variables" OR all:"terrain attributes")`（arxiv；零命中）
  - `(all:"land cover classification" OR all:"crop classification") AND (all:"multisource data" OR all:"complementary information")`（arxiv；部分成功）
  - `(all:"land cover classification" OR all:"crop classification") AND (all:"multisource data" OR all:"complementary information") AND (all:"classification accuracy" OR all:"mapping accuracy")`（arxiv；零命中）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-R2-COUNT-1 | research_gap | 2 | 因该查新点最终有效证据数量不足（当前0张，目标至少补足1张），调查将光谱信息与地形信息结合用于耕地提取或识别的相关研究。收集能够支持比较的研究证据，重点关注特征融合方式、遥感数据与研究区域、识别效果及其与仅使用光谱信息方案的比较。此前英文任务已检索耕地制图/提取与光谱、地形特征组合等方向但未形成候选；本任务应拓展相关研究的应用场景或方法覆盖，而非重复原有范围。 |
| NP-2 | T-R2-QUERY-1 | replan_query | 2 | 因此前英文检索在 arXiv 上针对耕地制图/提取与光谱、地形特征组合的直接先例、相似机制及相似效果查询均成功但零候选，本任务改变概念层次和研究范围，不重复原有的窄化耕地术语及光谱—地形成对检索方向；转向更广义的遥感土地覆盖或农业地块分类中的多源特征融合、地形辅助分类方法。需要发现并核实相关研究是否比较仅光谱输入与加入地形信息的融合输入，并提供分类/提取效果及融合影响的可比证据。现有上下文仅记录了原查询及零候选结果，未提供其他来源或候选材料，故本任务不预设相关工作不存在，也不作新颖性裁定。 |

### 5.5 元数据核验来源

arxiv、Crossref、DataCite、DOI.org

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 2 轮检索计划，生成 24 张原始证据卡；Validator 通过 19 张，报告采用 19 张，拒绝 5 张。

### 6.2 相关文献

### card_ed504fe2470b6222ef327b10 · DualSwinFusionSeg: Multimodal Martian Landslide Segmentation via Dual Swin Transformer with Multi-Scale Fusion and UNet++

- 查新点：NP-1
- 主要贡献：提出 DualSwinFusionSeg，用两个并行的 Swin Transformer V2 编码器分别处理 RGB 与辅助地球物理输入，在多个尺度融合两路特征，并通过带有密集嵌套跳跃连接的 UNet++ 解码器进行火星滑坡分割。
- 相关性：0.91
- 置信度：0.98
- 来源：
  - DualSwinFusionSeg: Multimodal Martian Landslide Segmentation via Dual Swin Transformer with Multi-Scale Fusion and UNet++：https://arxiv.org/pdf/2603.14132
    - 引文：fusion. The model employs two parallel Swin Transformer V2 encoders to independently process RGB and auxiliary geophysical inputs, producing hierarchical feature representations. Corresponding features from the two streams are fused at multiple scales and decoded using a UNet++ decoder with dense nested skip connections to preserve fine boundary details. Extensive ablation studies evaluate modality contributions, loss functions, decoder architectures, and fusion strategies. Experiments on the MMLSv2 dataset from the PBVS 2026 Mars-LS Challenge show that modality-specific encoders and simple concatenation-based fusion improve segmentation accuracy under limited training data. The final model achieves 0.867 mIoU and 0.905 F1 on the development benchmark and 0.783 mIoU on the held-out test
    - 位置：artifact abs_eed4f40b40ea5c8f4a06fe60 chars:798-1595

### card_e3028c0be2e55c84bf96077e · R2U++: A Multiscale Recurrent Residual U-Net with Dense Skip Connections for Medical Image Segmentation

- 查新点：NP-1
- 主要贡献：提出用于医学图像分割的R2U++架构，将循环残差卷积单元与密集跳跃路径结合，并利用多深度模型及其输出集成处理不同尺度的目标。
- 相关性：0.94
- 置信度：0.99
- 来源：
  - R2U++: A Multiscale Recurrent Residual U-Net with Dense Skip Connections for Medical Image Segmentation：10.1007/s00521-022-07419-7
    - 引文：before concatenation. Besides, these dense connections are forwarding the different scale information<br>to the decoder. The decoder can then perform the aggregation on various scale features to enhance the segmentation accuracy.<br>These architectural modifications have introduced multi-depth embedded models partially sharing a common encoder. In addition,<br>training the network under deep supervision performs shared learning on all the embedded depths which is highly beneficial for<br>segmenting multiscale foreground objects. Our main contributions are:<br>     1.  We introduce a new deeper segmentation model namely R2U++ for medical image segmentation. The model uses<br>         recurrent residual blocks over vanilla convolutional blocks which provide a large field of view even in the lower layers
    - 位置：artifact parsed_03a4eaa2220fac4cc54c7000 chars:8888-9682
  - R2U++: A Multiscale Recurrent Residual U-Net with Dense Skip Connections for Medical Image Segmentation：10.1007/s00521-022-07419-7
    - 引文：to extract features enriched with lower-level information. As we replace the plain convolution blocks of U-Net with<br>         recurrent residual convolution units, these recurrent units unfold to a predefined time step t making the network deeper at<br>        each layer.<br>     2.  We use dense skip pathways. The dense skip pathways reduce the semantic gap of the concatenating encoder and decoder<br>       and propagate different scale information to the decoder. The dense skip connections also improve the gradient flow.<br>     3.  The concept of dense skip pathways also enables us to define an architecture where multiple architectures of different<br>        depths are merged into a single architecture. The ensemble of multi-depth can capture the information of varying size<br>         objects.<br>     4.
    - 位置：artifact parsed_03a4eaa2220fac4cc54c7000 chars:9692-10490

### card_624d178a4e63bb30da5a0b9b · DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction

- 查新点：NP-1
- 主要贡献：提出DPNeXt，一种面向视觉基础模型的轻量级多尺度特征融合解码器，用于多任务稠密预测；并提出多任务边界引导策略，以促进任务间几何一致性。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction：https://arxiv.org/pdf/2607.16012
    - 引文：Multi-Task Learning (MTL) in robotics perception systems supports comprehensive 3D spatial scene understanding by integrating semantic segmentation and depth estimation. While Vision Foundation Models (VFMs) are increasingly adopted as robust feature encoders, existing decoding strategies present a critical bottleneck. To address this, we propose DPNeXt, a streamlined multi-scale feature fusion decoder and efficient alternative to the standard Dense Prediction Transformer (DPT). DPNeXt uses dual depthwise separable inverted bottlenecks to improve frozen VFM utilization through fusion-centric decoding and independent task modularization. To further mitigate negative inductive transfer between tasks, we introduce the Multi-Task Boundary Guidance (MTBG) strategy. Unlike prior boundary-aware
    - 位置：artifact abs_f898c34cc4a70a7bffed35b1 chars:0-798
  - DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction：https://arxiv.org/pdf/2607.16012
    - 引文：methods that add fusion modules or gating, MTBG applies symmetric boundary-focused supervision to encourage geometric consistency without extra annotation or inference cost. Experiments on Cityscapes show that DPNeXt-S outperforms prior state-of-the-art (SOTA) MTL models, while DPNeXt-B further improves the overall performance and achieves the best results among the compared methods. On NYUv2, DPNeXt-B also achieves the best semantic segmentation and depth estimation results among the compared methods while requiring substantially fewer trainable parameters than prior large-scale MTL models. Compared with the standard DPT, DPNeXt-S reduces trainable parameters by 78.6% and achieves the fastest inference speed among the compared models on resource-constrained laptop hardware. The source
    - 位置：artifact abs_f898c34cc4a70a7bffed35b1 chars:799-1595

### card_e211f49bdbcddb4249ef6328 · Real-Time Semantic Segmentation with Optimized RetinaNet Architectures for Embedded Automotive Systems

- 查新点：NP-1
- 主要贡献：提出面向资源受限嵌入式汽车平台的实时语义分割架构 Opt-RetinaSeg：基于 RetinaNet 检测框架改造为像素级预测，采用轻量特征提取器、调整后的特征金字塔网络和紧凑分割头，并结合剪枝、INT8 量化与知识蒸馏进行优化。
- 相关性：0.58
- 置信度：0.96
- 来源：
  - Real-Time Semantic Segmentation with Optimized RetinaNet Architectures for Embedded Automotive Systems：https://arxiv.org/pdf/2607.22714
    - 引文：Real-time perception is a foundational requirement for advanced driver assistance systems (ADAS) and autonomous vehicles, yet embedded automotive platforms impose severe constraints on compute, memory, and power. This paper presents an optimized semantic segmentation architecture derived from the RetinaNet detection framework, adapted for dense pixel-wise prediction and tailored for deployment on resource-constrained embedded hardware. The proposed architecture, termed Opt-RetinaSeg, replaces the standard ResNet-50 backbone with a hybrid lightweight feature extractor, restructures the Feature Pyramid Network (FPN) to reduce redundant multi-scale computation, and introduces a compact segmentation head guided by focal-loss-inspired class balancing to address the severe foreground-background
    - 位置：artifact abs_8a009ad785fba1604cbb31d0 chars:0-799
  - Real-Time Semantic Segmentation with Optimized RetinaNet Architectures for Embedded Automotive Systems：https://arxiv.org/pdf/2607.22714
    - 引文：imbalance common in road scenes. We further apply a three-stage optimization pipeline consisting of structured channel pruning, post-training INT8 quantization, and knowledge distillation from a high-capacity teacher network. Evaluated on the Cityscapes and BDD100K datasets and deployed on an NVIDIA Jetson Xavier NX and a Qualcomm QCS610 automotive SoC, the proposed model achieves 73.9% mIoU at 70.4 FPS, representing a 7.4x inference speedup and a 4x reduction in model size relative to the ResNet-50 baseline, with less than 3% accuracy degradation. These results indicate that RetinaNet-derived architectures, when systematically optimized, are viable candidates for real-time semantic segmentation in embedded automotive perception pipelines
    - 位置：artifact abs_8a009ad785fba1604cbb31d0 chars:800-1548

### card_720187e96b86512cbfbca895 · Attention-Enhanced Prototypical Learning for Few-Shot Infrastructure Defect Segmentation

- 查新点：NP-1
- 主要贡献：提出用于涵洞和下水道缺陷少样本语义分割的增强特征金字塔网络框架，结合多尺度特征提取、原型学习及注意力特征表示，并报告了少样本分割性能。
- 相关性：0.55
- 置信度：0.97
- 来源：
  - Attention-Enhanced Prototypical Learning for Few-Shot Infrastructure Defect Segmentation：https://arxiv.org/pdf/2510.05266
    - 引文：Few-shot semantic segmentation is vital for deep learning-based infrastructure inspection applications, where labeled training examples are scarce and expensive. Although existing deep learning frameworks perform well, the need for extensive labeled datasets and the inability to learn new defect categories with little data are problematic. We present our Enhanced Feature Pyramid Network (E-FPN) framework for few-shot semantic segmentation of culvert and sewer defect categories using a prototypical learning framework. Our approach has three main contributions: (1) adaptive E-FPN encoder using InceptionSepConv blocks and depth-wise separable convolutions for efficient multi-scale feature extraction; (2) prototypical learning with masked average pooling for powerful prototype generation from
    - 位置：artifact abs_fa1683a97f1c0008c8f95bf4 chars:0-799
  - Attention-Enhanced Prototypical Learning for Few-Shot Infrastructure Defect Segmentation：https://arxiv.org/pdf/2510.05266
    - 引文：small support examples; and (3) attention-based feature representation through global self-attention, local self-attention and cross-attention. Comprehensive experimentation on challenging infrastructure inspection datasets illustrates that the method achieves excellent few-shot performance, with the best configuration being 8-way 5-shot training configuration at 82.55% F1-score and 72.26% mIoU in 2-way classification testing. The self-attention method had the most significant performance improvements, providing 2.57% F1-score and 2.9% mIoU gain over baselines. Our framework addresses the critical need to rapidly respond to new defect types in infrastructure inspection systems with limited new training data that lead to more efficient and economical maintenance plans for critical
    - 位置：artifact abs_fa1683a97f1c0008c8f95bf4 chars:800-1590

### card_95418a9655eaad8bdc640493 · A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet

- 查新点：NP-1
- 主要贡献：提出用于胸腔积液CT语义分割的DBIF-AUNet，将密集嵌套跳跃连接与双域特征解耦、分支交互注意力融合及嵌套深监督结合，以改善复杂形态和模糊边界的分割。
- 相关性：0.94
- 置信度：0.97
- 来源：
  - A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet：https://arxiv.org/pdf/2508.06191
    - 引文：As shown in Figure 1, cross-level skips first aggregate deep features and shallow features with current layer features. Note that this figure only displays the outermost skip connection structure, while the internal skip connection method follows the same pattern as the outermost. Subsequently, the input multi-level features are processed through the DDFD module with functionally decoupled three independent sub-modules to obtain deep semantics, current layer refined features, and shallow details. To avoid information loss caused by feature transfer in the decoder in traditional connection methods, the DDFD module directly transfers nested features to the three input branches of the BIAF module, which then processes feature information from different layers for interactive dynamic fusion.
    - 位置：artifact parsed_22f13b975fd42773f06fd1cc chars:12405-13203
  - A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet：https://arxiv.org/pdf/2508.06191
    - 引文：The DBIF-AUNet proposed in this paper effectively addresses the challenges of diverse effusion types and blurred edges in pleural effusion segmentation through dual-domain decoupling and multi-level interactive attention fusion in a densely nested skip connection network. The model demonstrates excellent performance in edge discrimination and morphological adaptability, particularly showing robust segmentation capability for small amounts of effusion with blurred costophrenic angle features and large-volume circular-like lesions. The nested deep supervision mechanism further improves training stability, accelerates model convergence, and enhances accuracy. When compared with current excellent models in medical image segmentation, our model achieves improvements of at least 2.2
    - 位置：artifact parsed_22f13b975fd42773f06fd1cc chars:34715-35502

### card_a47da49194f98221654f27b3 · From Boundaries to Semantics: Prompt-Guided Multi-Task Learning for Petrographic Thin-section Segmentation

- 查新点：NP-1
- 主要贡献：提出 Petro-SAM 两阶段多任务框架，用于岩相图像中的晶粒边界分割与岩性语义分割；通过 Merge Block 整合七个偏振视图，并引入多尺度特征融合和颜色熵先验来改进检测。
- 相关性：0.62
- 置信度：0.96
- 来源：
  - From Boundaries to Semantics: Prompt-Guided Multi-Task Learning for Petrographic Thin-section Segmentation：https://arxiv.org/pdf/2604.14805
    - 引文：Grain-edge segmentation (GES) and lithology semantic segmentation (LSS) are two pivotal tasks for quantifying rock fabric and composition. However, these two tasks are often treated separately, and the segmentation quality is implausible albeit expensive, time-consuming, and expert-annotated datasets have been used. Recently, foundation models, especially the Segment Anything Model (SAM), have demonstrated impressive robustness for boundary alignment. However, directly adapting SAM to joint GES and LSS is nontrivial due to 1) severe domain gap induced by extinction-dependent color variations and ultra-fine grain boundaries, and 2) lacking novel modules for joint learning on multi-angle petrographic image stacks. In this paper, we propose Petro-SAM, a novel two-stage, multi-task framework
    - 位置：artifact abs_d1d971187a7ed3c63fb60357 chars:0-798
  - From Boundaries to Semantics: Prompt-Guided Multi-Task Learning for Petrographic Thin-section Segmentation：https://arxiv.org/pdf/2604.14805
    - 引文：that can achieve high-quality joint GES and LSS on petrographic images. Specifically, based on SAM, we introduce a Merge Block to integrate seven polarized views, effectively solving the extinction issue. Moreover, we introduce multi-scale feature fusion and color-entropy priors to refine the detection.
    - 位置：artifact abs_d1d971187a7ed3c63fb60357 chars:799-1103

### card_781765c77e21d23647183801 · Calibrated Weak Supervision for Post-Harvest Burned-Cropland Mapping Under Label Scarcity

- 查新点：NP-2
- 主要贡献：提出用于标签稀缺条件下印度旁遮普邦收获后烧毁耕地制图的校准弱监督框架，并评估伪标签方案、特征表示及多类分类器。
- 相关性：0.38
- 置信度：0.98
- 来源：
  - Calibrated Weak Supervision for Post-Harvest Burned-Cropland Mapping Under Label Scarcity：https://arxiv.org/pdf/2610.05040
    - 引文：Mapping post-harvest burned cropland is difficult when fires are small and fragmented and reliable labels are scarce. We developed a calibrated weak-supervision framework for Punjab, India, using Sentinel-2 spectral change, VIIRS active-fire context, and MODIS MCD64A1 as a coarse external calibration and agreement reference. Three pseudo-label recipes, five feature representations, and linear, tree-based, boosted, and neural classifiers were evaluated using nested district-held-out cross-validation over three seeds and five folds. NBR and dNBR were excluded from classifier inputs. The best configuration used the very-strict recipe, a multilayer perceptron, and the full optical feature set (mean Cohen's kappa 0.395, AUROC 0.753, F1 0.747, balanced accuracy 0.703); Random Forest, XGBoost,
    - 位置：artifact abs_4e65a5b9ce3233e9b88b927b chars:0-797
  - Calibrated Weak Supervision for Post-Harvest Burned-Cropland Mapping Under Label Scarcity：https://arxiv.org/pdf/2610.05040
    - 引文：and LightGBM were practically tied. Higher agreement with held-out pseudo-labels did not establish improved label correctness or independent burned-area accuracy. For deployment, a Random Forest with the very-strict recipe and full optical features was retained. An externally calibrated threshold of 0.60 yielded district-level MODIS agreement of R-squared 0.636, a mapped-to-MODIS burned-area ratio of 1.005, and Spearman correlation of 0.779 with district fire counts. Pixel-level MODIS agreement remained modest (F1 0.205, kappa 0.093). Zero-shot transfer to Haryana was promising (mean kappa 0.641), but Punjab cross-year stability was weak, and Sentinel-1/Sentinel-2 feature concatenation did not improve the optical baseline. Optical observations ended before the seasonal fire context,
    - 位置：artifact abs_4e65a5b9ce3233e9b88b927b chars:798-1591
  - Calibrated Weak Supervision for Post-Harvest Burned-Cropland Mapping Under Label Scarcity：https://arxiv.org/pdf/2610.05040
    - 引文：limiting coverage of late burns. The framework supports district-scale burden assessment and hotspot screening, with limited support for exact scar boundaries or temporally stable annual mapping.
    - 位置：artifact abs_4e65a5b9ce3233e9b88b927b chars:1592-1787

### card_4ea946abe36ff691835ff922 · Improvement in Land Cover and Crop Classification based on Temporal Features Learning from Sentinel-2 Data Using Recurrent-Convolutional Neural Network (R-CNN)

- 查新点：NP-2
- 主要贡献：提出用于像素级土地覆盖与作物分类的 Pixel R-CNN，将 LSTM 对多时相、多光谱 Sentinel-2 数据的时间相关性建模与 CNN 的层级特征提取结合，以自动学习时序特征并进行多类别分类；摘要报告总体准确率为 96.5%。
- 相关性：0.38
- 置信度：0.96
- 来源：
  - Improvement in Land Cover and Crop Classification based on Temporal Features Learning from Sentinel-2 Data Using Recurrent-Convolutional Neural Network (R-CNN)：10.3390/app10010238
    - 引文：In this work, we proposed a unique deep neural network architecture for LC&CC, which comprises of Recurrent Neural Network (RNN) that extracts temporal correlations from time series of sentinel-2 data in combination with Convolutional Neural Network (CNN) that analyzes and encapsulate the crops pattern through its filters. The remainder of this paper is organized as follows. Section II briefs about related work done for the LC&CC along with an overview of RNN and CNN. Section III provides an overview of the raw data collected and exploited during the research. Section IV provides detailed information on the proposed model and the training strategies. Section V contains a complete description of the experiments, results, and discussion along with the comparison with previous
    - 位置：artifact parsed_eda141fc83279a32728835c7 chars:8087-8871
  - Improvement in Land Cover and Crop Classification based on Temporal Features Learning from Sentinel-2 Data Using Recurrent-Convolutional Neural Network (R-CNN)：10.3390/app10010238
    - 引文：combination with Convolutional Neural Networks (CNN) using multi-temporal sentinel-2 imagery of central north part of Italy, which has diverse agricultural system dominated by economic crop types. The proposed methodology is capable of automated feature extraction by learning time correlation of multiple images, which reduces manual feature engineering and modeling crop phenological stages. Fifteen classes, including major agricultural crops, were considered in this study. We also tested other widely used traditional machine learning algorithms for comparison such as support vector machine SVM, random forest (RF), Kernal SVM, and gradient boosting machine, also called XGBoost. The overall accuracy achieved by our proposed Pixel R-CNN was 96.5%, which showed considerable improvements in
    - 位置：artifact abs_11baa83a08a17db741b46d3a chars:795-1591

### card_9f8c21fd59a01620a1590bfb · Early- and in-season crop type mapping without current-year ground truth: generating labels from historical information via a topology-based approach

- 查新点：NP-2
- 主要贡献：提出一种基于拓扑信息的方法，将历史年份不同作物在光谱特征空间中的相对位置关系迁移到目标年份以生成作物标签，从而在缺少当年地面真值时支持早季作物类型制图。
- 相关性：0.35
- 置信度：0.97
- 来源：
  - Early- and in-season crop type mapping without current-year ground truth: generating labels from historical information via a topology-based approach：https://arxiv.org/pdf/2110.10275
    - 引文：Land cover classification in remote sensing is often faced with the challenge of limited ground truth. Incorporating historical information has the potential to significantly lower the expensive cost associated with collecting ground truth and, more importantly, enable early- and in-season mapping that is helpful to many pre-harvest decisions. In this study, we propose a new approach that can effectively transfer knowledge about the topology (i.e. relative position) of different crop types in the spectral feature space (e.g. the histogram of SWIR1 vs RDEG1 bands) to generate labels, thereby support crop classification in a different year. Importantly, our approach does not attempt to transfer classification decision boundaries that are susceptible to inter-annual variations of weather and
    - 位置：artifact abs_fb0206adb08c723c70269ffd chars:0-799
  - Early- and in-season crop type mapping without current-year ground truth: generating labels from historical information via a topology-based approach：https://arxiv.org/pdf/2110.10275
    - 引文：management, but relies on the more robust and shift-invariant topology information. We tested this approach for mapping corn/soybeans in the US Midwest and paddy rice/corn/soybeans in Northeast China using Landsat-8 and Sentinel-2 data. Results show that our approach automatically generates high-quality labels for crops in the target year immediately after each image becomes available. Based on these generated labels from our approach, the subsequent crop type mapping using a random forest classifier reach the F1 score as high as 0.887 for corn as early as the silking stage and 0.851 for soybean as early as the flowering stage and the overall accuracy of 0.873 in Iowa. In Northeast China, F1 scores of paddy rice, corn and soybeans and the overall accuracy can exceed 0.85 two and half
    - 位置：artifact abs_fb0206adb08c723c70269ffd chars:800-1594
  - Early- and in-season crop type mapping without current-year ground truth: generating labels from historical information via a topology-based approach：https://arxiv.org/pdf/2110.10275
    - 引文：months ahead of harvest. Overall, these results highlight unique advantages of our approach in transferring historical knowledge and maximizing the timeliness of crop maps. Our approach supports a general paradigm shift towards learning transferrable and generalizable knowledge to facilitate land cover classification.
    - 位置：artifact abs_fb0206adb08c723c70269ffd chars:1595-1914

### card_3213059203bd2a93cee4d64f · An Enhanced Geometric-Spectral Feature Learning Framework for Airborne Multispectral Point Cloud Classification

- 查新点：NP-2
- 主要贡献：提出面向机载多光谱点云分类的增强几何—光谱特征学习框架，采用双流特征融合与注意力机制整合几何和光谱信息，并通过联合损失改善对样本不平衡及类间相似样本的学习。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - An Enhanced Geometric-Spectral Feature Learning Framework for Airborne Multispectral Point Cloud Classification：10.1109/TGRS.2026.3739775
    - 引文：Multispectral point cloud (MPC) is composed of 3D spatial-spectral information, which holds tremendous potential for accurate land-cover classification. However, the representation power of classification models is limited by inherent high-dimensional and heterogeneous spatial-spectral information, unbalanced sample distribution, and inter-class spectral similarity of airborne MPCs. We build two MPC datasets and propose an enhanced geometric-spectral feature learning framework based on attentions for airborne MPC classification. A key component in our model is a two-stream feature fusion method with attention mechanisms, which enhances the representation capability of spatial-spectral features from high-dimensional heterogeneous MPCs. The first stream aims to extract position-encoded
    - 位置：artifact abs_2f2107e588766f085b6bf29b chars:0-794
  - An Enhanced Geometric-Spectral Feature Learning Framework for Airborne Multispectral Point Cloud Classification：10.1109/TGRS.2026.3739775
    - 引文：global spectral features with fusion self-attention, and the second stream comprises a multikernel point convolution and feature aggregation attention to extract spectral-guided geometric features. We then develop a residual attention fusion block to integrate the most informative geometric-spectral features from the two parallel streams. Another important contribution of this work is a joint loss function to improve the learning ability on unbalanced and interclass similar samples. Experimental results on two airborne MPC datasets demonstrate the effectiveness of the proposed method compared with the state-of-the-art methods. Furthermore, the codes and datasets used in this paper will be made available freely at https://github.com/HITlixian/TGRS_GSFF.
    - 位置：artifact abs_2f2107e588766f085b6bf29b chars:795-1557

### card_5aec9fc3826be8a69d64c3c0 · Riverine Land Cover Mapping through Semantic Segmentation of Multispectral Point Clouds

- 查新点：NP-2
- 主要贡献：将 Point Transformer v2 用于多光谱 LiDAR 点云语义分割，以几何与光谱信息绘制河流环境中的多类土地覆盖图；并考察多数据集训练对新环境泛化的作用。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - Riverine Land Cover Mapping through Semantic Segmentation of Multispectral Point Clouds：https://arxiv.org/pdf/2603.22230
    - 引文：Accurate land cover mapping in riverine environments is essential for effective river management, ecological understanding, and geomorphic change monitoring. This study explores the use of Point Transformer v2 (PTv2), an advanced deep neural network architecture designed for point cloud data, for land cover mapping through semantic segmentation of multispectral LiDAR data in real-world riverine environments. We utilize the geometric and spectral information from the 3-channel LiDAR point cloud to map land cover classes, including sand, gravel, low vegetation, high vegetation, forest floor, and water. The PTv2 model was trained and evaluated on point cloud data from the Oulanka river in northern Finland using both geometry and spectral features. To improve the model's generalization in new
    - 位置：artifact abs_3e4e7c6401734350a2240e57 chars:0-799
  - Riverine Land Cover Mapping through Semantic Segmentation of Multispectral Point Clouds：https://arxiv.org/pdf/2603.22230
    - 引文：riverine environments, we additionally investigate multi-dataset training that adds sparsely annotated data from an additional river dataset. Results demonstrated that using the full-feature configuration resulted in performance with a mean Intersection over Union (mIoU) of 0.950, significantly outperforming the geometry baseline. Other ablation studies revealed that intensity and reflectance features were the key for accurate land cover mapping. The multi-dataset training experiment showed improved generalization performance, suggesting potential for developing more robust models despite limited high-quality annotated data. Our work demonstrates the potential of applying transformer-based architectures to multispectral point clouds in riverine environments. The approach offers new
    - 位置：artifact abs_3e4e7c6401734350a2240e57 chars:800-1592

### card_de0e8935ea39e2c1d3fd0175 · HyperPointFormer: Multimodal Fusion in 3D Space with Dual-Branch Cross-Attention Transformers

- 查新点：NP-2
- 主要贡献：提出一种完全基于三维点云的多模态融合方法，采用双分支 Transformer 同时学习几何与光谱特征，并通过作用于三维点的跨注意力机制融合多模态、多尺度特征；在多个数据集上评估该方法。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - HyperPointFormer: Multimodal Fusion in 3D Space with Dual-Branch Cross-Attention Transformers：10.1109/JSTARS.2025.3595648
    - 引文：Multimodal remote sensing data, including spectral and lidar or photogrammetry, is crucial for achieving satisfactory land-use / land-cover classification results in urban scenes. So far, most studies have been conducted in a 2D context. When 3D information is available in the dataset, it is typically integrated with the 2D data by rasterizing the 3D data into 2D formats. Although this method yields satisfactory classification results, it falls short in fully exploiting the potential of 3D data by restricting the model's ability to learn 3D spatial features directly from raw point clouds. Additionally, it limits the generation of 3D predictions, as the dimensionality of the input data has been reduced. In this study, we propose a fully 3D-based method that fuses all modalities within the
    - 位置：artifact abs_7e44f073641acfe96b054fa8 chars:0-798
  - HyperPointFormer: Multimodal Fusion in 3D Space with Dual-Branch Cross-Attention Transformers：10.1109/JSTARS.2025.3595648
    - 引文：3D point cloud and employs a dedicated dual-branch Transformer model to simultaneously learn geometric and spectral features. To enhance the fusion process, we introduce a cross-attention-based mechanism that fully operates on 3D points, effectively integrating features from various modalities across multiple scales. The purpose of cross-attention is to allow one modality to assess the importance of another by weighing the relevant features. We evaluated our method by comparing it against both 3D and 2D methods using the 2018 IEEE GRSS Data Fusion Contest (DFC2018) dataset. Our findings indicate that 3D fusion delivers competitive results compared to 2D methods and offers more flexibility by providing 3D predictions. These predictions can be projected onto 2D maps, a capability that is
    - 位置：artifact abs_7e44f073641acfe96b054fa8 chars:799-1595
  - HyperPointFormer: Multimodal Fusion in 3D Space with Dual-Branch Cross-Attention Transformers：10.1109/JSTARS.2025.3595648
    - 引文：not feasible in reverse. Additionally, we evaluated our method on different datasets, specifically the ISPRS Vaihingen 3D and the IEEE 2019 Data Fusion Contest. Our code will be published here: https://github.com/aldinorizaldy/hyperpointformer.
    - 位置：artifact abs_7e44f073641acfe96b054fa8 chars:1596-1840

### card_63a533b91e378eb59fb0a266 · Multi-modal land cover mapping of remote sensing images using pyramid attention and gated fusion networks

- 查新点：NP-2
- 主要贡献：提出用于遥感多模态地物覆盖制图的 MultiModNet，结合金字塔注意力融合模块（PAF）与门控融合单元（GFU），以融合不同模态的特征、抑制噪声和冗余，并在两个遥感数据集上验证其分类表现。
- 相关性：0.84
- 置信度：0.97
- 来源：
  - Multi-modal land cover mapping of remote sensing images using pyramid attention and gated fusion networks：10.1080/01431161.2022.2098078
    - 引文：We present a novel pyramid attention and gated fusion mechanism for multi-modality data that builds on our proposed gated fusion unit (GFU) and our pyramid attention fusion (PAF) module. It facilitates interactions between the encoders of each modality to effectively combine the extracted features from multiple modalities and weaken the influence of noise and redundancies among the multi-modal data.
    - 位置：artifact parsed_54c8b31bedc637f8207162d5 chars:8159-8561
  - Multi-modal land cover mapping of remote sensing images using pyramid attention and gated fusion networks：10.1080/01431161.2022.2098078
    - 引文：The GFU module plays a very important role for the effectiveness and efficiency of our multi-modal PAGNet. We, therefore, evaluate GFU by comparing it with the other two commonly used fusion methods (i.e., element-wise summing, and concatenation).<br>Table 5.2 displays the performance of these three methods. It is clearly shown that simply concatenating or summing multi-modality features will cause a degradation in performance to unimodal models. Our GFU approach, instead, shows notable performance gains (mF1:  +1.1\sim 1.4\% ) in general and significantly boosts the results on small objects (mF1:  +2.2\sim 3.3\% ) and improves the training converges speed (+ 2\text{x}  faster). We visualized the GFU module learned attention gate map as shown in Figure 11. It illustrates that GFU module is
    - 位置：artifact parsed_54c8b31bedc637f8207162d5 chars:50797-51594
  - Multi-modal land cover mapping of remote sensing images using pyramid attention and gated fusion networks：10.1080/01431161.2022.2098078
    - 引文：Images are accompanied by a digital surface model (DSM) that is derived from dense image matching techniques and represents the absolute height of pixels. Normalized DSM (nDSM) data are also included, which represent the pixels heights relative to the elevation of the nearest ground surface. We use both IRRG and nDSM data for training and test. Fig. 7 shows some examples of the dataset.
    - 位置：artifact parsed_54c8b31bedc637f8207162d5 chars:35986-36375

### card_8c6baf70f120cda6cf741cb6 · Toward Interpretable Multimodal Fusion: Heat Conduction Modeling for Hyperspectral and LiDAR Joint Classification

- 查新点：NP-2
- 主要贡献：提出 M2Heat 框架，以热传导建模融合高光谱与 LiDAR 数据，用于遥感地物分类，并通过各向异性信息流和跨频率融合学习判别性特征。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - Toward Interpretable Multimodal Fusion: Heat Conduction Modeling for Hyperspectral and LiDAR Joint Classification：https://arxiv.org/pdf/2609.11040
    - 引文：The fusion of hyperspectral (HS) and Light Detection and Ranging (LiDAR) data plays a crucial role in enhancing land-cover classification by jointly exploiting spectral, spatial, and structural cues. However, existing multimodal fusion methods still struggle to model long-range dependencies and complex anisotropic interactions while maintaining computational efficiency. This paper introduces M2Heat, a physics-inspired framework that investigates multimodal fusion through the lens of heat conduction. At its core, a physics-driven visual heat conduction module (vHeat) and enhanced Frequency Value Embeddings (FVEs) simulate anisotropic information flow, enabling the capture of global dependencies with sub-quadratic complexity and physical interpretability. This mechanism, combined with a
    - 位置：artifact abs_6913b321200ca66ebb495615 chars:0-795
  - Toward Interpretable Multimodal Fusion: Heat Conduction Modeling for Hyperspectral and LiDAR Joint Classification：https://arxiv.org/pdf/2609.11040
    - 引文：hybrid spatial-frequency fusion strategy named Cross-Frequency Fusion (CFF) module, produces highly discriminative and robust feature representations. M2Heat achieves competitive overall performance on three benchmarks, i.e., Trento, Houston2013, and Augsburg, while providing an interpretable heat-conduction-guided perspective for multimodal feature fusion. These results indicate the potential of heat-conduction-guided neural operators for efficient and interpretable RS multimodal fusion. The source code is publicly available at https: /github.com/Weikan0425/M2Heat_HSI_LiDAR.
    - 位置：artifact abs_6913b321200ca66ebb495615 chars:796-1378

### card_5b760a2640d617f6a1a88816 · Prototype-Based Information Compensation Network for Multi-Source Remote Sensing Data Classification

- 查新点：NP-2
- 主要贡献：提出用于高光谱与 SAR/LiDAR 多源遥感数据地物分类的原型式信息补偿网络 PICNet，通过频率交互模块增强多源特征耦合，并以模态原型和跨模态注意力建模、整合与对齐多源互补信息。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - Prototype-Based Information Compensation Network for Multi-Source Remote Sensing Data Classification：https://arxiv.org/pdf/2505.04003
    - 引文：Multi-source remote sensing data joint classification aims to provide accuracy and reliability of land cover classification by leveraging the complementary information from multiple data sources. Existing methods confront two challenges: inter-frequency multi-source feature coupling and inconsistency of complementary information exploration. To solve these issues, we present a Prototype-based Information Compensation Network (PICNet) for land cover classification based on HSI and SAR/LiDAR data. Specifically, we first design a frequency interaction module to enhance the inter-frequency coupling in multi-source feature extraction. The multi-source features are first decoupled into high- and low-frequency components. Then, these features are recoupled to achieve efficient inter-frequency
    - 位置：artifact abs_401f9a86bda4e262f55692c5 chars:0-796
  - Prototype-Based Information Compensation Network for Multi-Source Remote Sensing Data Classification：https://arxiv.org/pdf/2505.04003
    - 引文：communication. Afterward, we design a prototype-based information compensation module to model the global multi-source complementary information. Two sets of learnable modality prototypes are introduced to represent the global modality information of multi-source data. Subsequently, cross-modal feature integration and alignment are achieved through cross-attention computation between the modality-specific prototype vectors and the raw feature representations. Extensive experiments on three public datasets demonstrate the significant superiority of our PICNet over state-of-the-art methods. The codes are available at https://github.com/oucailab/PICNet.
    - 位置：artifact abs_401f9a86bda4e262f55692c5 chars:797-1455

### card_da7819e7ae1abb5369bc842d · An Enhanced Geometric-Spectral Feature Learning Framework for Airborne Multispectral Point Cloud Classification

- 查新点：NP-2
- 主要贡献：提出面向机载多光谱点云分类的增强几何—光谱特征学习框架，采用注意力机制融合空间—光谱特征，并通过联合损失提升对样本不平衡及类间光谱相似样本的学习能力。
- 相关性：0.48
- 置信度：0.97
- 来源：
  - An Enhanced Geometric-Spectral Feature Learning Framework for Airborne Multispectral Point Cloud Classification：10.1109/TGRS.2026.3739775
    - 引文：Multispectral point cloud (MPC) is composed of 3D spatial-spectral information, which holds tremendous potential for accurate land-cover classification. However, the representation power of classification models is limited by inherent high-dimensional and heterogeneous spatial-spectral information, unbalanced sample distribution, and inter-class spectral similarity of airborne MPCs. We build two MPC datasets and propose an enhanced geometric-spectral feature learning framework based on attentions for airborne MPC classification. A key component in our model is a two-stream feature fusion method with attention mechanisms, which enhances the representation capability of spatial-spectral features from high-dimensional heterogeneous MPCs. The first stream aims to extract position-encoded
    - 位置：artifact abs_2f2107e588766f085b6bf29b chars:0-794
  - An Enhanced Geometric-Spectral Feature Learning Framework for Airborne Multispectral Point Cloud Classification：10.1109/TGRS.2026.3739775
    - 引文：global spectral features with fusion self-attention, and the second stream comprises a multikernel point convolution and feature aggregation attention to extract spectral-guided geometric features. We then develop a residual attention fusion block to integrate the most informative geometric-spectral features from the two parallel streams. Another important contribution of this work is a joint loss function to improve the learning ability on unbalanced and interclass similar samples. Experimental results on two airborne MPC datasets demonstrate the effectiveness of the proposed method compared with the state-of-the-art methods. Furthermore, the codes and datasets used in this paper will be made available freely at https://github.com/HITlixian/TGRS_GSFF.
    - 位置：artifact abs_2f2107e588766f085b6bf29b chars:795-1557

### card_989cb680479ee6fbd838df83 · Multimodal Informative ViT: Information Aggregation and Distribution for Hyperspectral and LiDAR Classification

- 查新点：NP-2
- 主要贡献：提出用于多模态土地覆盖分类的 MIVit，通过信息聚合与分配机制融合不同模态，并利用互信息约束去除冗余、保留互补信息。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - Multimodal Informative ViT: Information Aggregation and Distribution for Hyperspectral and LiDAR Classification：https://arxiv.org/pdf/2401.03179
    - 引文：In multimodal land cover classification (MLCC), a common challenge is the redundancy in data distribution, where irrelevant information from multiple modalities can hinder the effective integration of their unique features. To tackle this, we introduce the Multimodal Informative Vit (MIVit), a system with an innovative information aggregate-distributing mechanism. This approach redefines redundancy levels and integrates performance-aware elements into the fused representation, facilitating the learning of semantics in both forward and backward directions. MIVit stands out by significantly reducing redundancy in the empirical distribution of each modality's separate and fused features. It employs oriented attention fusion (OAF) for extracting shallow local features across modalities in
    - 位置：artifact abs_6acb5ca6c4edd821d0d5baff chars:0-795
  - Multimodal Informative ViT: Information Aggregation and Distribution for Hyperspectral and LiDAR Classification：https://arxiv.org/pdf/2401.03179
    - 引文：horizontal and vertical dimensions, and a Transformer feature extractor for extracting deep global features through long-range attention. We also propose an information aggregation constraint (IAC) based on mutual information, designed to remove redundant information and preserve complementary information within embedded features. Additionally, the information distribution flow (IDF) in MIVit enhances performance-awareness by distributing global classification information across different modalities' feature maps. This architecture also addresses missing modality challenges with lightweight independent modality classifiers, reducing the computational load typically associated with Transformers. Our results show that MIVit's bidirectional aggregate-distributing mechanism between modalities
    - 位置：artifact abs_6acb5ca6c4edd821d0d5baff chars:796-1595
  - Multimodal Informative ViT: Information Aggregation and Distribution for Hyperspectral and LiDAR Classification：https://arxiv.org/pdf/2401.03179
    - 引文：is highly effective, achieving an average overall accuracy of 95.56% across three multimodal datasets. This performance surpasses current state-of-the-art methods in MLCC. The code for MIVit is accessible at https://github.com/icey-zhang/MIViT.
    - 位置：artifact abs_6acb5ca6c4edd821d0d5baff chars:1596-1840

### card_1af87b3a12cc243cc56c2003 · HyperPointFormer: Multimodal Fusion in 3D Space with Dual-Branch Cross-Attention Transformers

- 查新点：NP-2
- 主要贡献：提出一种完全基于三维点云的多模态融合方法，采用双分支 Transformer 同时学习几何与光谱特征，并通过三维点上的跨注意力机制融合多模态、多尺度特征。
- 相关性：0.66
- 置信度：0.94
- 来源：
  - HyperPointFormer: Multimodal Fusion in 3D Space with Dual-Branch Cross-Attention Transformers：10.1109/JSTARS.2025.3595648
    - 引文：3D point cloud and employs a dedicated dual-branch Transformer model to simultaneously learn geometric and spectral features. To enhance the fusion process, we introduce a cross-attention-based mechanism that fully operates on 3D points, effectively integrating features from various modalities across multiple scales. The purpose of cross-attention is to allow one modality to assess the importance of another by weighing the relevant features. We evaluated our method by comparing it against both 3D and 2D methods using the 2018 IEEE GRSS Data Fusion Contest (DFC2018) dataset. Our findings indicate that 3D fusion delivers competitive results compared to 2D methods and offers more flexibility by providing 3D predictions. These predictions can be projected onto 2D maps, a capability that is
    - 位置：artifact abs_7e44f073641acfe96b054fa8 chars:799-1595
  - HyperPointFormer: Multimodal Fusion in 3D Space with Dual-Branch Cross-Attention Transformers：10.1109/JSTARS.2025.3595648
    - 引文：Multimodal remote sensing data, including spectral and lidar or photogrammetry, is crucial for achieving satisfactory land-use / land-cover classification results in urban scenes. So far, most studies have been conducted in a 2D context. When 3D information is available in the dataset, it is typically integrated with the 2D data by rasterizing the 3D data into 2D formats. Although this method yields satisfactory classification results, it falls short in fully exploiting the potential of 3D data by restricting the model's ability to learn 3D spatial features directly from raw point clouds. Additionally, it limits the generation of 3D predictions, as the dimensionality of the input data has been reduced. In this study, we propose a fully 3D-based method that fuses all modalities within the
    - 位置：artifact abs_7e44f073641acfe96b054fa8 chars:0-798

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 7 | 有证据 |
| NP-2 | 12 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-2 | T-1 | completed | 0 |
| NP-2 | T-R2-COUNT-1 | completed | 8 |
| NP-2 | T-R2-QUERY-1 | completed | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 22 | 22 | 32 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 24 |
| Validator 通过卡 | 19 |
| 最终 accepted 卡 | 19 |
| 拒绝记录 | 5 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_da8ec9c3b4455dc894001da6 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_25311393306a60fb3951054d | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_7cf9eb57b42b983dbb6e12f5 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_0165ba82ac56c7ce54b28259 | retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；doi_org: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；doi_org: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded |
| card_655bb8453aaa57fd6c5a5505 | retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有判断显示，参考文献中已有工作分别披露了相关组成机制：一篇采用带密集嵌套跳跃连接的UNet++解码器，但摘要不足以确认其解码器内部是否抓取并聚合不同层次信息；另一篇R2U++工作明确披露了改编自U-Net++的密集跳跃路径及解码器多尺度特征聚合，但其整体架构并非UNet++。另有一篇工作披露密集嵌套跳跃连接及跨层特征聚合，但现有判断未确认该聚合是否发生于解码器子网络。其余卡片多为摘要或局部材料，相关特征为未知，不能据此认定差异。因而现有证据既未确认单篇参考文献披露目标所述完整组合，也不足以确认该组合构成新颖差异；需要核实关键结构与位置后才能裁定。 | semantic_evidence | 0 | 11 |
| NP-2 | insufficient_evidence | — | 现有保留卡片中，部分文献披露了多模态特征融合或一般性的互补信息利用，但没有确认其具体融合光谱与地形特征并用于耕地提取；也未充分证明相对于仅光谱方案的识别改善。其余材料多为摘要或局部片段，未提及相关特征不能视为已证实差异。另有一篇文献的 F1、F2 判断存在待解冲突，且尚未完成定向复核。因此，现有证据不足以判断该组合是否已由单篇文献完整披露，也不足以据此作出新颖性裁定。 | semantic_evidence | 0 | 19 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_ed504fe2470b6222ef327b10 | completed | usable | 已读摘要确认该文作者提出并采用双路编码器生成层级特征、进行多尺度跨模态融合，并使用带密集嵌套跳跃连接的 UNet++ 解码器。可据此有限比较其 UNet++ 密集跳跃连接；摘要未说明解码器内部如何抓取、聚合不同层次的信息，因此该机制仍无法确认。 |
| card_e3028c0be2e55c84bf96077e | completed | usable | 已读摘要、引言及相关正文明确说明该文采用密集跳跃路径，并将不同尺度信息传递至解码器，由解码器聚合多尺度特征；正文还说明该路径改编自U-Net++。这些材料可用于比较密集跳跃连接及解码器多尺度聚合机制，但该文提出的是R2U++，并非其自身提出UNet++；已读内容对UNet++原始结构的细节说明有限。 |
| card_624d178a4e63bb30da5a0b9b | completed | partially_usable | 已读材料包括该文摘要，确认DPNeXt被作者描述为面向视觉基础模型的多尺度特征融合解码器，并采用双深度可分离倒置瓶颈进行融合式解码；但摘要未说明其是否使用UNet++密集跳跃连接，也未交代解码器聚合不同网络层级信息的具体机制，因此只能用于有限的多尺度融合背景比较。 |
| card_e211f49bdbcddb4249ef6328 | completed | partially_usable | 已读摘要确认该文提出基于 RetinaNet 的 Opt-RetinaSeg，调整特征金字塔网络以减少多尺度计算，并采用紧凑分割头；这些内容可用于有限比较其分割架构与多尺度特征处理。摘要未说明 UNet++ 密集跳跃连接，也未交代解码器是否抓取并聚合不同层次信息，因此这两项机制均不能据此确认；判断仅限于已读摘要。 |
| card_720187e96b86512cbfbca895 | completed | partially_usable | 已读材料为该文摘要，能够确认其提出用于涵洞和下水道缺陷少样本分割的 E-FPN，包含多尺度特征提取、原型学习及注意力特征表示；但摘要未说明 UNet++ 密集跳跃连接，也未说明解码器如何抓取并聚合不同层次信息，因此只能用于有限的框架与方法比较，相关结构机制仍需正文核实。 |
| card_95418a9655eaad8bdc640493 | completed | usable | 已读摘要及方法部分可用于有限比较：原文明确说明该文采用密集嵌套跳跃连接，并描述跨层跳跃连接聚合深层、浅层与当前层特征，随后将嵌套特征送入模块进行多层交互融合。材料支持其网络结构及跨层聚合机制的比较；但该文是胸腔积液分割研究，且现有文字未明确将聚合操作限定为解码器子网络中的抓取与聚合，因此该具体位置和机制对应仍有局限。 |
| card_a47da49194f98221654f27b3 | completed | partially_usable | 已读摘要可确认该文提出基于 SAM 的岩相图像分割框架，并提及多尺度特征融合；这些内容仅支持对其分割任务及多尺度处理作有限比较。摘要未说明 UNet++ 密集跳跃连接，也未交代解码器是否抓取并聚合不同层次的信息，因此相关结构机制仍无法确认。 |
| card_781765c77e21d23647183801 | completed | partially_usable | 已读摘要可用于有限比较：该研究说明其烧毁耕地制图采用 Sentinel-2 光谱变化等信息，并评估多种特征表示；摘要还报告 Sentinel-1/Sentinel-2 特征拼接未改善光学基线。摘要未确认其构建仅光谱与光谱加地形两种输入，也未说明光谱与地形信息互补及其效果；不能将雷达与光学拼接结果等同于地形融合。 |
| card_4ea946abe36ff691835ff922 | completed | partially_usable | 已读摘要及正文片段可确认该文以 Sentinel-2 多时相、多光谱数据进行土地覆盖与作物分类，采用 RNN/LSTM 提取时间相关性并结合 CNN 处理模式，报告总体准确率等结果。正文还提及可用高程等辅助数据增加特征，但未显示本文实际采用地形特征，也未显示仅光谱与光谱—地形融合输入的对照或互补增益分析；因此材料可用于比较遥感作物分类及其时序建模，不能确认目标特征的关键融合机制。 |
| card_9f8c21fd59a01620a1590bfb | completed | partially_usable | 已读摘要说明该研究将历史年份作物在光谱特征空间中的拓扑关系迁移以生成标签，并报告了使用 Landsat-8、Sentinel-2 的作物分类实验及效果，可用于比较其光谱空间知识迁移和作物制图机制。摘要未说明构建仅光谱与光谱加地形两种输入影像，也未说明地形特征参与或光谱—地形互补带来的效果变化；这些特征关系无法由当前已读材料确认。 |
| card_3213059203bd2a93cee4d64f | completed | partially_usable | 已读摘要确认该文提出并实验评估了用于机载多光谱点云土地覆盖分类的几何—光谱双流注意力融合框架，能够支持对多源空间—光谱特征融合机制作有限比较。摘要未说明仅光谱输入与光谱—地形融合输入的耕地提取对照，也未确认地形特征及其互补作用；因此不能据此判断这些具体特征。 |
| card_5aec9fc3826be8a69d64c3c0 | completed | partially_usable | 已读摘要确认该研究以多光谱 LiDAR 点云的几何与光谱信息进行河流环境多类土地覆盖分割，并报告全特征配置优于几何基线、强度和反射率对制图准确性重要。材料未确认仅光谱输入与光谱—地形输入的对照，也未说明地形特征或光谱与地形互补机制；研究对象亦非耕地。 |
| card_de0e8935ea39e2c1d3fd0175 | completed | partially_usable | 已读摘要可用于有限比较：该研究在三维点云中以双分支 Transformer 学习几何与光谱特征，并通过跨注意力融合多模态特征，也报告了数据集评估。摘要未确认构建仅光谱与光谱—地形两种影像用于耕地提取，也未说明地形特征或光谱与地形互补带来的识别效果；这些机制仍无法由已读材料判断。 |
| card_63a533b91e378eb59fb0a266 | completed | usable | 已读材料可用于有限比较：该文说明其在 Vaihingen 地物覆盖分类中使用 IRRG 与 DSM/nDSM 两种输入，并比较单模态与多模态模型；还描述门控融合如何提取互补信息、抑制噪声，并报告融合设置的分类表现差异。材料未显示其执行耕地提取，也未将 DSM 明确界定为目标特征所称的地形特征；农业数据集部分使用 RGB 与 NIR，不能据此确认光谱—地形融合。 |
| card_8c6baf70f120cda6cf741cb6 | completed | partially_usable | 已读摘要确认该文提出以高光谱与 LiDAR 数据进行多模态融合，用于土地覆盖分类，并说明其融合机制及基准数据上的总体表现；因此可用于有限比较多模态遥感融合分类。摘要未说明仅光谱输入与融合输入的对照，也未涉及地形特征或耕地提取，不能据此确认这些具体机制或其效果。 |
| card_5b760a2640d617f6a1a88816 | completed | partially_usable | 已读摘要可用于有限比较：该文提出基于高光谱与 SAR/LiDAR 数据的多源地物分类方法，说明其通过频率交互及原型式跨模态信息补偿建模、整合互补信息，并报告三个公开数据集上的实验表现。但摘要未说明仅光谱输入与光谱加地形输入的对照，也未涉及耕地提取或光谱—地形互补机制；因此不能据此确认这些具体特征。 |
| card_da7819e7ae1abb5369bc842d | completed | partially_usable | 已读摘要确认该文提出用于机载多光谱点云分类的双流注意力融合框架，融合全局光谱特征与光谱引导的几何特征，并报告其在两个数据集上相较现有方法的有效性。材料可用于有限比较多类遥感特征融合机制；但研究对象不是耕地提取，未确认仅光谱与光谱—地形输入的对照，也未说明地形特征或光谱—地形互补改善识别的机制。 |
| card_989cb680479ee6fbd838df83 | completed | partially_usable | 已读摘要说明该文提出 MIVit，用于多模态土地覆盖分类，并以互信息约束去除冗余、保留嵌入特征中的互补信息；还报告了多模态数据集上的总体分类效果。材料未说明其输入是否为光谱与地形特征、是否进行仅光谱与融合输入的耕地提取对照，也未确认互补信息是否具体来自光谱与地形两类特征。 |
| card_1af87b3a12cc243cc56c2003 | completed | partially_usable | 已读摘要确认该文提出在三维点云中融合几何与光谱特征，使用双分支 Transformer 和跨注意力整合多模态特征，并在多个数据集上评估；但摘要未说明光谱单独输入与融合输入的对照，也未涉及地形特征或耕地提取，因此只能用于多模态融合机制的有限比较，不能确认目标特征中的具体输入组合及互补增益。 |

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
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | NP-2；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-2；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 0：检索请求预算耗尽；doi_org: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 1：检索请求预算耗尽；doi_org: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | retrieval.budget.requests_exhausted | 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded | incomplete | stop |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | partial | none |
| validate_evidence | NP-2；T-R2-QUERY-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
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
| 1 | NP-1 | review.missing_features | stop | not_requested | — | An explicit execution budget denial prevents automatic continuation. |
| 1 | NP-2 | evidence.missing | research_gap | planned | T-R2-COUNT-1 | 该查新点当前有效证据卡为0，低于要求的1张，需补足至少1张可用于比较判断的有效证据。既有英文任务已围绕耕地提取及光谱、地形特征组合开展检索，但未产生候选；本次应继续调查光谱与地形信息融合用于耕地识别的相关研究及其方法、数据和效果证据，拓展研究对象或应用场景的覆盖，以弥补证据数量不足。候选为零仅说明既有检索未返回候选，不据此认定相关研究不存在。 |
| 1 | NP-2 | coverage.no_match | replan_query | planned | T-R2-QUERY-1 | 此前英文检索在 arXiv 上围绕耕地制图/提取与光谱、地形特征组合开展了直接先例、相似机制和相似效果三类查询，均成功执行但返回零候选，说明当前检索方向未覆盖到可评估材料；这属于零候选而非技术失败或已证明不存在相关研究。下一轮应改变概念层次与研究范围，从具体的耕地提取术语及光谱—地形成对表述，扩展到遥感土地覆盖/农业地块分类中多源或地形辅助特征融合的更广泛方法研究，以寻找可比较的先例，重点核实是否同时比较仅光谱与融合地形信息的输入，以及是否报告融合带来的识别效果变化。 |
| 2 | NP-1 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-2 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 比较证据不足，尚不能作出新颖性判断

提出采用UNet++密集跳跃连接聚合不同层次特征的耕地遥感识别机制，以增强解码器对多层信息的利用。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有判断显示，参考文献中已有工作分别披露了相关组成机制：一篇采用带密集嵌套跳跃连接的UNet++解码器，但摘要不足以确认其解码器内部是否抓取并聚合不同层次信息；另一篇R2U++工作明确披露了改编自U-Net++的密集跳跃路径及解码器多尺度特征聚合，但其整体架构并非UNet++。另有一篇工作披露密集嵌套跳跃连接及跨层特征聚合，但现有判断未确认该聚合是否发生于解码器子网络。其余卡片多为摘要或局部材料，相关特征为未知，不能据此认定差异。因而现有证据既未确认单篇参考文献披露目标所述完整组合，也不足以确认该组合构成新颖差异；需要核实关键结构与位置后才能裁定。  
**置信度：** 0.94  
**报告摘要：** 已有分割研究涉及相近结构：DualSwinFusionSeg采用带密集嵌套跳跃连接的UNet++解码器，但现有摘要未说明解码器内部如何聚合不同层次信息；R2U++则明确以改编自U-Net++的密集跳跃路径向解码器传递多尺度信息并进行聚合，但其整体架构并非UNet++。DBIF-AUNet也披露密集嵌套跳跃连接及跨层特征聚合，现有材料却未明确该聚合是否位于解码器子网络。上述工作与本查新点在密集连接或跨层聚合方面存在关联，但尚不能确认单篇文献完整披露所述结构组合，因此目前证据不足以作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_4b9837bafa7e4c51e277ff47：已读摘要确认该文作者提出并采用双路编码器生成层级特征、进行多尺度跨模态融合，并使用带密集嵌套跳跃连接的 UNet++ 解码器。可据此有限比较其 UNet++ 密集跳跃连接；摘要未说明解码器内部如何抓取、聚合不同层次的信息，因此该机制仍无法确认。
F1：摘要直接说明该文采用带有密集嵌套跳跃连接的 UNet++ 解码器，确认了 UNet++ 中使用密集跳跃连接；连接的具体拓扑细节未在已读摘要中展开。
F2：摘要提到编码器产生层级特征、跨模态特征在多个尺度融合，并由 UNet++ 解码，但没有说明解码器子网络自身如何抓取并聚合不同层次的信息；这些摘要描述不足以确认该解码机制。 (cards: card_ed504fe2470b6222ef327b10)
  - wrk_db060a9b7d53b4b31f9bfe49：已读摘要、引言及相关正文明确说明该文采用密集跳跃路径，并将不同尺度信息传递至解码器，由解码器聚合多尺度特征；正文还说明该路径改编自U-Net++。这些材料可用于比较密集跳跃连接及解码器多尺度聚合机制，但该文提出的是R2U++，并非其自身提出UNet++；已读内容对UNet++原始结构的细节说明有限。
F1：正文明确称R2U++以改编自U-Net++的密集跳跃连接替换普通U-Net跳跃连接，并说明其在编码器与解码器间传递不同尺度信息；因此该文自身采用了密集跳跃连接机制。其网络整体是R2U++，并非UNet++原始架构，故此处确认的是密集跳跃连接机制，而非两种网络架构完全相同。
F2：正文直接说明密集连接将不同尺度信息传递给解码器，且解码器对多尺度特征进行聚合，明确披露了所述解码器聚合机制。已读材料未进一步限定其对所有层次信息的具体抓取范围或实现细节。 (cards: card_e3028c0be2e55c84bf96077e)
  - wrk_5b6048467a1cdcedf3b0dbb9：已读材料包括该文摘要，确认DPNeXt被作者描述为面向视觉基础模型的多尺度特征融合解码器，并采用双深度可分离倒置瓶颈进行融合式解码；但摘要未说明其是否使用UNet++密集跳跃连接，也未交代解码器聚合不同网络层级信息的具体机制，因此只能用于有限的多尺度融合背景比较。
F1：摘要将DPNeXt描述为多尺度特征融合解码器，但没有说明其网络结构包含UNet++密集跳跃连接；现有材料不足以确认该连接机制或其必要条件。
F2：摘要确认作者提出融合式多尺度解码器，并提及双深度可分离倒置瓶颈，但未说明这些模块是否抓取并聚合解码器中的不同网络层级信息；该关键机制仍无法由已读材料判断。 (cards: card_624d178a4e63bb30da5a0b9b)
  - wrk_6685de55899ae28eded0cc63：已读摘要确认该文提出基于 RetinaNet 的 Opt-RetinaSeg，调整特征金字塔网络以减少多尺度计算，并采用紧凑分割头；这些内容可用于有限比较其分割架构与多尺度特征处理。摘要未说明 UNet++ 密集跳跃连接，也未交代解码器是否抓取并聚合不同层次信息，因此这两项机制均不能据此确认；判断仅限于已读摘要。
F1：摘要将该文架构描述为基于 RetinaNet，并提及重构 FPN，但未说明 UNet++ 或密集跳跃连接的机制，故无法确认该特征；此判断仅针对已读摘要。
F2：摘要提到重构 FPN 以减少多尺度计算，但未说明解码器如何抓取并聚合不同层次信息，故不足以确认该机制；摘要未提供相关结构细节。 (cards: card_e211f49bdbcddb4249ef6328)
  - wrk_1dd576fb95ddf884e6f63877：已读材料为该文摘要，能够确认其提出用于涵洞和下水道缺陷少样本分割的 E-FPN，包含多尺度特征提取、原型学习及注意力特征表示；但摘要未说明 UNet++ 密集跳跃连接，也未说明解码器如何抓取并聚合不同层次信息，因此只能用于有限的框架与方法比较，相关结构机制仍需正文核实。
F1：摘要将该文方法描述为 E-FPN，并提及 InceptionSepConv、多尺度特征提取及注意力表示；没有说明 UNet++ 或密集跳跃连接的机制，故无法确认该特征是否披露。
F2：摘要提及多尺度特征提取和注意力表示，但未说明解码器子网络是否抓取并聚合不同层次信息；这些概述不足以确认所需机制。 (cards: card_720187e96b86512cbfbca895)
  - wrk_04b62ec014785d42cc78ee55：已读摘要及方法部分可用于有限比较：原文明确说明该文采用密集嵌套跳跃连接，并描述跨层跳跃连接聚合深层、浅层与当前层特征，随后将嵌套特征送入模块进行多层交互融合。材料支持其网络结构及跨层聚合机制的比较；但该文是胸腔积液分割研究，且现有文字未明确将聚合操作限定为解码器子网络中的抓取与聚合，因此该具体位置和机制对应仍有局限。
F1：方法部分明确称DBIF-AUNet采用类似UNet++的嵌套跳跃连接架构，并说明其具有密集嵌套跳跃连接结构，确认了该文采用密集嵌套跳跃连接这一机制；但其具体任务与目标特征所述应用场景不同。
F2：原文直接说明跨层跳跃连接聚合深层、浅层及当前层特征，并将聚合后的多层特征送入后续模块处理，确认了跨层信息聚合；但已读内容未明确说明该抓取与聚合机制具体位于解码器子网络，故该必要位置条件尚未确认。 (cards: card_95418a9655eaad8bdc640493)
  - wrk_8f355fd9b7edcfd171501955：已读摘要可确认该文提出基于 SAM 的岩相图像分割框架，并提及多尺度特征融合；这些内容仅支持对其分割任务及多尺度处理作有限比较。摘要未说明 UNet++ 密集跳跃连接，也未交代解码器是否抓取并聚合不同层次的信息，因此相关结构机制仍无法确认。
F1：摘要提及基于 SAM 的框架及多尺度特征融合，但未说明 UNet++ 结构或密集跳跃连接机制，故无法确认该特征；摘要也不足以进一步确认相关方法归属。
F2：摘要确认采用多尺度特征融合，但未说明该融合发生于解码器子网络，也未交代其是否抓取并聚合不同网络层次的信息，因此不足以确认该特征；方法归属亦无法由摘要确定。 (cards: card_a47da49194f98221654f27b3)

**原文核验证据：**
  - rev_ev_5287b36abc28db99c79aeaee · wrk_4b9837bafa7e4c51e277ff47 · abs_eed4f40b40ea5c8f4a06fe60 [0, 1680): Automated segmentation of Martian landslides, particularly in tectonically active regions such as Valles Marineris,is important for planetary geology, hazard assessment, and future robotic exploration. However, detecting landslides from planetary imagery is challenging due to the heterogeneous nature of available sensing modalities and the limited number of labeled samples. Each observation combines RGB imagery with geophysical measurements such as digital elevation models, slope maps, thermal inertia, and contextual grayscale imagery, which differ significantly in resolution and statistical properties. To address these challenges, we propose DualSwinFusionSeg, a multimodal segmentation architecture that separates modality-specific feature extraction and performs multi-scale cross-modal fusion. The model employs two parallel Swin Transformer V2 encoders to independently process RGB and auxiliary geophysical inputs, producing hierarchical feature representations. Corresponding features from the two streams are fused at multiple scales and decoded using a UNet++ decoder with dense nested skip connections to preserve fine boundary details. Extensive ablation studies evaluate modality contributions, loss functions, decoder architectures, and fusion strategies. Experiments on the MMLSv2 dataset from the PBVS 2026 Mars-LS Challenge show that modality-specific encoders and simple concatenation-based fusion improve segmentation accuracy under limited training data. The final model achieves 0.867 mIoU and 0.905 F1 on the development benchmark and 0.783 mIoU on the held-out test set, demonstrating strong performance for multimodal planetary surface segmentation.
  - rev_ev_7a50e582d5584c2ac9b9589a · wrk_db060a9b7d53b4b31f9bfe49 · parsed_03a4eaa2220fac4cc54c7000 [0, 8000):                                                                                                       1

 R2U++: A Multiscale Recurrent Residual U-Net
     with Dense Skip Connections for Medical
             Image Segmentation



        Mehreen Mubashar1, Hazrat Ali1,2*, Senior Member IEEE, Christer Grönlund2, and Shoaib Azmat1


1 Department of Electrical and Computer Engineering, COMSATS University Islamabad, Abbottabad Campus, Abbottabad,
Pakistan (Email: mehreenmubashar01@gmail.com, hazratali@cuiatd.edu.pk, shoaibazmat@cuiatd.edu.pk)
2 Department of Radiation Sciences, Umeå University, Umeå, Sweden. (Email: christer.gronlund@umu.se)


  Abstract— U-Net is a widely adopted neural network in the domain of medical image segmentation. Despite its quick embracement
by the medical imaging community, its performance suffers on complicated datasets. The problem can be ascribed to its simple feature
extracting blocks: encoder/decoder, and the semantic gap between encoder and decoder. Variants of U-Net (such as R2U-Net) have been
proposed to address the problem of simple feature extracting blocks by making the network deeper, but it does not deal with the semantic
gap problem. On the other hand, another variant UNET++ deals with the semantic gap problem by introducing dense skip connections
but has simple feature extraction blocks. To overcome these issues, we propose a new U-Net based medical image segmentation
architecture R2U++. In the proposed architecture, the adapted changes from vanilla U-Net are: (1) the plain convolutional backbone is
replaced by a deeper recurrent residual convolution block. The increased field of view with these blocks aids in extracting crucial features
for segmentation which is proven by improvement in the overall performance of the network. (2) The semantic gap between encoder and
decoder is reduced by dense skip pathways. These pathways accumulate features coming from multiple scales and apply concatenation
accordingly. The modified architecture has embedded multi-depth models, and an ensemble of outputs taken from varying depths
improves the performance on foreground objects appearing at various scales in the images. The performance of R2U++ is evaluated on
four distinct medical imaging modalities: electron microscopy (EM), X-rays, fundus, and computed tomography (CT). The average gain
achieved in IoU score is 1.5±0.37% and in dice score is 0.9 ± 0.33% over UNET++, whereas, 4.21±2.72 in IoU and 3.47±1.89 in dice score
over R2U-Net across different medical imaging segmentation datasets.

  Index Terms—Medical imaging, semantic segmentation, convolutional neural networks, U-Net, U-Net++, R2U-Net


                                                                            I. INTRODUCTION
  Image processing techniques have been applied to examine biomedical images for decades, and even to this day, designing
computer-aided diagnostic systems (CAD) is one of the hot research areas [1]. The purpose of CADs is to design systems that can
perform an accurate diagnosis of the underlying disease quickly, which can eventually aid in the treatment of a large number of
patients. Quick diagnosis of diseases has shown a considerable decline in death rate, for example, in certain kinds of cancer tumors
like brain tumors, kidney stones, stomach cancer, lung cancer, and breast cancer [2]. In this regard, a substantial amount of research
effort has been put in this area with the target to improve and aid the processes of disease diagnosis from medical imagery.

  The laborious nature of manual segmentation has increased the demand for automatic segmentation. Example images with
segmentation masks are shown in Fig. 1. The traditional methods for CAD mostly based on hand-crafted features [3], [4] are now
being replaced by variants of convolutional neural networks (CNN) models, such as AlexNet [5], VGGNet [6], and GoogleNet
[7]. The proven success of CNNs over traditional methods has led to new variants of these techniques such as encoder-decoder
architectures and deep generative models for different medical imaging applications [8], [9].                                                                                                      2





                             Fig. 1: Images from the datasets used for the evaluation of R2U++. (Left to right) Electron microscopy image of
                               skin patch, CT image of COVID-19 affected lungs, retinal vessels image from DRIVE dataset, chest X-ray
                                   image from JSRT dataset. Top row: original images. Bottom row: Segmented images.



  From the architectural standpoint, the models used for classification have a slightly different architecture than the ones used for
segmentation. The classification models use an encoder and generate class probabilities as an output. On the contrary, as the
segmentation demands capturing the context of an image alongside its location, it is crucial to have both encoding and decoding
units in a network. The segmentation tasks in medical imaging, in general, are more sensitive and require extra refinement
compared to natural images due to the associated healthcare decision-making. For example, the slight speculation around a lung
nodule in a CT image is an indication of it being malignant; and its elimination from generated segmentation label would result in
wrong clinical diagnosis. Therefore, there is always a need for improvement in segmentation models, so that they can correctly
segment all the fine details of the object of interest.

  The most adopted encoder-decoder structures in this regard are fully convolutional networks (FCN) [10] and the U-Net [11] .
These two commonly used architectures differ in the way the skip connections help to retrieve the lost fine details. In FCN, the
skip connections are used to sum up features of encoders with up-sampled decoder feature maps, while U-Net applies concatenation
operation on these features. U-Net was the first medical imaging segmentation model shown in Fig. 2 (a) that outperformed all the
models on small size medical imaging datasets. Due to U-Net simple architecture with plain convolutions in encoder/decoder, it
becomes less efficient for some complicated medical imaging tasks [12], [13], [14], [15] .





               (a) U-Net                       (b) R2U-Net                         (c) U-Net++

Fig. 2: Overview of the architectures (a) U-Net architecture with encoder and decoder blocks with simple skip connections (b) R2U-Net with
   recurrent residual convolution block and simple skip connections (c) U-Net++ with simple convolution blocks and dense skip connections.

  In U-Net, the skip connections used between encoder and decoder require the concatenation to be at the same level. However,
this concatenation, despite being at the same level, is not semantically similar [13], [15]. Therefore, several variants of U-Net have
been proposed, with some attempting to change the backbone [16], [17] while others tweaking the skip connections between
encoder and decoder [13], [15], [18]. The success of these variants to correctly classify the target objects in complex datasets can
be attributed to two things: encoder/decoder blocks and skip connections [11], [13], [15]. The efficiency of the blocks being used
as encoder/decoder enables the network to extract the features crucial for segmentation tasks. On the other hand, the skip/shortcut
connections residing in between encoder and decoder help to recover the lost fine details of foreground objects. Considering the
importance of these two factors, we have proposed an architecture that can enjoy the best of both worlds i.e., an efficient backbone
and improved skip pathways. First, to focus on better feature accumulation, we have replaced plain convolution blocks of U-Net
with recurrent residual convolution units adopted from [16] shown in Fig. 2(b). These recurrent units unfold to a predefined time               
  - rev_ev_188a4a4f54c3cb808d3e3c34 · wrk_db060a9b7d53b4b31f9bfe49 · parsed_03a4eaa2220fac4cc54c7000 [8000, 16000):                                                                                        3



step t making the network deeper at each layer. This increases the field of view in the lower layers of the neural network enabling
them to extract precise low-level features. As the low-level features: the boundary of certain tumors, lungs, size of infection, are
of utmost importance for the prognosis of the underlying disease; hence an accurate extraction helps to boost the network’s
performance. Second, the skip connections of vanilla U-Net have been replaced by dense skip connections adopted from U-Net++
[13], [15] shown in Fig 2(c). In vanilla U-Net feature maps coming from the encoder are at a lower level than the feature maps of
the decoder, this semantic difference is called semantic gap. These dense skip connections reduce the semantic gap between
encoder and decoder features before concatenation. Besides, these dense connections are forwarding the different scale information
to the decoder. The decoder can then perform the aggregation on various scale features to enhance the segmentation accuracy.
These architectural modifications have introduced multi-depth embedded models partially sharing a common encoder. In addition,
training the network under deep supervision performs shared learning on all the embedded depths which is highly beneficial for
segmenting multiscale foreground objects. Our main contributions are:
     1.  We introduce a new deeper segmentation model namely R2U++ for medical image segmentation. The model uses
         recurrent residual blocks over vanilla convolutional blocks which provide a large field of view even in the lower layers
         to extract features enriched with lower-level information. As we replace the plain convolution blocks of U-Net with
         recurrent residual convolution units, these recurrent units unfold to a predefined time step t making the network deeper at
        each layer.
     2.  We use dense skip pathways. The dense skip pathways reduce the semantic gap of the concatenating encoder and decoder
       and propagate different scale information to the decoder. The dense skip connections also improve the gradient flow.
     3.  The concept of dense skip pathways also enables us to define an architecture where multiple architectures of different
        depths are merged into a single architecture. The ensemble of multi-depth can capture the information of varying size
         objects.
     4.  Equipped with the above characteristics, our resultant residual recurrent architecture with dense skip connections has
         consistently outperformed the existing models on medical images of different modalities including electron microscopy
       (EM) images of skin lesions, computed tomography (CT) images of COVID-19 affected lungs, Chest X-Ray images, and
          retinal fundoscopic images of retinal vessels.
  The remainder of this paper is organized as follows. In Section II, we discuss the related work. The proposed architecture is
explained in Section III. The datasets used in the study and the experimental details are presented in Section IV. Results are
presented in Section V. The paper is concluded in Section VI.

                                                                        II. RELATED WORK
Semantic segmentation refers to the kind of labeling where we have to assign a label to each pixel of an image. In the domain of
segmentation, the work on fully convolutional neural networks (FCN) introduced the concept of combining what and where
information to properly label the pixels of an image [10] . It was achieved by adding a link between the coarse and the fine layers.
In [19], Chen et al., proposed deeplab for semantic image segmentation using atrous convolution, which not only increased the
field of view but atrous spatial pyramid pooling (ASPP) enabled them to segment objects at multiple scales. SegNet [20] is a
corresponding encoder-decoder segmentation network, in which the encoder is similar to the VGG network [6] with no fully
connected layers at the end. However, its major contribution was the use of max pooling indices in decoder layers from its
corresponding encoder part. Most of these architectures use large data and are designed specifically for computer vision
applications. The major problem that initially hampered the success of convolutional neural networks in the domain of medical
image segmentation was the unavailability of sufficient medical images for training deep models. However, this problem was first
of all tackled by the segmentation network U-Net [11], specifically designed for medical image segmentation tasks and worked
relatively well even for smaller datasets. Since then, U-Net has become a popular choice for medical image segmentation tasks.
The U-Net is built upon FCN [10], which comprises two paths: the contracting path and the expanding path. The contracting path
has a  traditional  convolutional encoding  unit  that performs convolution  operations followed by  rectified  linear  units
(ReLU) activation. It is then down-sampled via 2×2 max pooling. The main modification of this architecture was to have a
symmetric expanding path with a large number of feature channels obtained through up-convolution. In the expanding path, up-
sampling is followed by up-convolution, which reduces the number of feature maps to half. These features are then concatenated
with the feature maps from the corresponding encoding unit. The architecture was adopted quickly due to its several advantages.
Firstly, it captures context and location information simultaneously. Secondly, it meets the demand for a network that can provide
better results on small medical imaging datasets. Finally, it is trained in an end-to-end fashion and provides a segmentation mask
in the forward pass. Nonetheless, U-Net is not restricted to medical imaging only but has also proven its efficiency in many
computer vision applications [21]. Several variants of U-Net have been proposed to adopt the simple U-Net architecture to complex
datasets. These alterations can be broadly classified into two categories: changing the backbone and reforming the skip connections
– as discussed below.                                                                                                      4



A. Modified Backbone

    The U-Net model uses two convolution layers in each encoder-decoder block which makes it very simple for complex datasets.
One of the ways adopted by researchers to deal with the problem is to increase the depth of the network. However, increasing the
depth is not as easy as stacking layers. The networks with a depth of tens of layers initially faced the issue of vanishing gradients
[22]. The issue has been addressed by using different activation functions like ReLU, Exponential Linear Units (ELU) [6], [7], and
by applying normalization in between the layers [23]. In [24], He et al. pointed out the degradation problem: increasing the
network’s depth saturates the performance and then promptly drops it. To overcome this problem, they proposed the solution of
using identity mapping or skip connections in their proposed Residual Network (ResNet). The ResNet learns via residual function
and makes the optimization task easier. This approach helped with overcoming the degradation problem and improved the
network’s performance. Ever since, deep models and skip connections go hand in hand. These residual connections are quite
popular in deep U-Net variants; like in [16], the authors have devised Recurrent Residual U-Net (R2U-Net). The model is a
modification of U-Net [11] with replacing simple convolutional units with Recurrent Residual Convolutional Layers (RRCL) [25],
[24]. Each encoder-decoder unit has two sub RRCNN blocks where each unfolds to a time step t. The final output is an element-
wise summation of output from the second recurrent convolution block and the original input. The increased
  - rev_ev_208178eab0e63d057b200b7a · wrk_db060a9b7d53b4b31f9bfe49 · parsed_03a4eaa2220fac4cc54c7000 [16000, 24000):  field of view even in
the lower layers and the efficiency of feature summation aids in extracting very low-level features, which are crucial for medical
image segmentation. This architecture with fewer parameters outperformed the ones with a large number of parameters. In [26],
however, this element-wise feature summation did not benefit in improving the testing performance due to the summation being
performed outside the network. Similarly, in M-UNet [27], the authors have made the network sufficiently deep by embedding
DenseNet [28] in the architecture. The convolution blocks of the encoder are replaced by DenseNet, while the plain convolutions
are kept in the decoder block. The arrangement has made the network deeper that improved performance while keeping a
reasonable number of network parameters. DIU-Net [29] is an attempt to make the U-Net model wider and deeper by fusing
Inception-Res and dense inception block. Unlike traditional Inception-Res block, each convolution layer is followed by a batch
normalization layer to avoid vanishing gradient. The dense inception block comprises densely connected inception blocks. The
network uses 3 dense inception blocks, with one in the encoder, one in the decoder, and one in the middle. The dense inception
block of synthesis and analysis path has 12 inception blocks, whereas the middle one uses 24 blocks. Experimentation results
showed improvement over state-of-the-art models. However, the downside of the network is that increasing the growth rate will
lead to too many network parameters, which makes the training process slower and difficult. Likewise, in MultiResUNet [12], the
encoder-decoder blocks are replaced by a MultiRes block which makes use of residual connections. The motivation behind
MultiRes blocks is to make the network capable of segmenting the foreground objects appearing at various scales in medical
images. These blocks implement Inception-like blocks [7] of 3x3, 5x5, and 7x7 with successive 3x3 filters and a 1x1 convolution
added with residual connection to preserve the dimensionality of the image. The architecture has shown significant improvement
in performance over U-Net across five medical image modalities. With the focus on extracting advanced segmentation features,
probabilistic programming is used in [30] with U-Net to enhance performance on ultrasound nerve segmentation. Similarly, in the
residual attention U-Net model [31], the authors have used aggregated residual transformation and soft attention in the decoder.
The aggregated residual block made the network efficiently deep, which was highly crucial for extracting efficient features for a
complex multi-class problem. The network outperformed the U-Net on segmentation of the COVID-19 dataset. Another encoder-
decoder network presented in [32] proposes the residual block and feature variation (FV) unit. These two blocks are used in the
first three layers of the encoder. In the fourth layer, progressive atrous spatial pyramid pooling is added to increase the receptive
field. However, the decoder of the network comprises simple deconvolution blocks. The architecture demonstrates the importance
of the increased receptive field in the performance of a model.

B. Modified Skip Connections
 Most of the variants of U-Net, including those designed for targeting 3D medical images [34], [35], have been using the plain
skip connection. The effectiveness of skip connections in recovering the lost fine-grained details has also been demonstrated in
many other segmentation architectures like [38], [39], [40], [41] and has been proven by Drozdzal et al. in [42].

  Zhou et al. [13], [15] brought attention towards redesigning the skip connection between the encoder and the decoder networks.
In U-Net [11], the features from the encoder are directly concatenated with the decoder which requires that they are at the same
scale. However, the authors in [13], [15] argued that even though these feature maps are at the same scale, but not semantically
similar and there is no theory to back that this fusion is the best possible strategy. Therefore, they replaced these simple connections
with dense convolutional blocks to enrich encoder features with semantic information and bring their semantic level closer to the
awaiting decoder before merging. In this way, the optimization task becomes easier. Another contribution was to introduce an
ensemble of U-Nets with different depths making the model capable of segmenting objects of varying sizes with high accuracy.
These dense skip connections are quickly adopted by researchers in models for various applications such as gallstone segmentation
[36], pelvic organ segmentation [37], and brain tumor segmentation [43], [14]. The use of these dense skip connections in [15] has
proven efficacy in Mask-RCNN segmentation as well. Likewise, the Dense U-Net++ [14] uses Half Dense U-Net [33] with the
dense skip connections along with the skip pathways. The dense block at each layer uses the aggregated features from all the                                                                                                      5



previous layers. It highlights the benefit of combining the dense skip pathways with aggregated features from Half Dense U-Net.
MDU-Net [18] redesigned the skip connections to connect each decoder with three encoders depending on their position. In
addition to this, the network uses skip connections along each encoder-decoder block to connect it with all the previous blocks.
These connections enable them to use features from different scales. The architecture demonstrates the importance of using the
features from various scales with feature concatenation from a different encoder for gland segmentation. Different medical
imagining segmentation models and variants of U-Net are summarized in Table I.


                         Table I: Development of Medical Imagining Segmentation Models over the years



  Reference  Model Type           Model Name                 Key Feature


  [10]         Baseline Encoder-         Fully convolutional Neural         Encoder Decoder Introduction
             Decoder Models of       Networks (FCN)
             Computer Vision
  [19]                                Deeplab                          Atrous convolution

  [20]                               SegNet                 VGG like encoder

  [11]        Medical Imaging         U-Net                           Designed specifically for medical images with U like encoder-decoder
              Segmentation Model                                              structure

  [16]        U-Net Backbone        R2U-Net                          Recurrent Residual Convolutional Layers in U-Net
               Modification
  [27]                           M-UNet                       Embedding dense layers in U-Net

  [29]                              DIU-Net                         Fusing Inception-Res and dense inception block in U-Net

  [12]                               MultiResUNet                      Introduction of Inception like blocks in U-Net

  [31]                                   Residual attention U-Net           Aggregated residual transformation and soft attention in the decoder of U-Net

  [33]                                  Half Dense U-Net                 Hybrid dense convolution block with different filters

  [34]                         3D U-Net                  3D Convolutional Layers in U-Net

  [35]                              V-Net                         U-Net modification for volumetric medical Images

  [13]        U-Net Skip             U-Net++                       Dense skip connections between encoder and decoder
              Connections
               Modification  [15]                             U-Net++                       Dense skip connections with modified backbones of existing architectures

  [36]                              U-Next                             Attention along decod
  - rev_ev_66c69c45dafda82cc769791a · wrk_5b6048467a1cdcedf3b0dbb9 · abs_f898c34cc4a70a7bffed35b1 [0, 1700): Multi-Task Learning (MTL) in robotics perception systems supports comprehensive 3D spatial scene understanding by integrating semantic segmentation and depth estimation. While Vision Foundation Models (VFMs) are increasingly adopted as robust feature encoders, existing decoding strategies present a critical bottleneck. To address this, we propose DPNeXt, a streamlined multi-scale feature fusion decoder and efficient alternative to the standard Dense Prediction Transformer (DPT). DPNeXt uses dual depthwise separable inverted bottlenecks to improve frozen VFM utilization through fusion-centric decoding and independent task modularization. To further mitigate negative inductive transfer between tasks, we introduce the Multi-Task Boundary Guidance (MTBG) strategy. Unlike prior boundary-aware methods that add fusion modules or gating, MTBG applies symmetric boundary-focused supervision to encourage geometric consistency without extra annotation or inference cost. Experiments on Cityscapes show that DPNeXt-S outperforms prior state-of-the-art (SOTA) MTL models, while DPNeXt-B further improves the overall performance and achieves the best results among the compared methods. On NYUv2, DPNeXt-B also achieves the best semantic segmentation and depth estimation results among the compared methods while requiring substantially fewer trainable parameters than prior large-scale MTL models. Compared with the standard DPT, DPNeXt-S reduces trainable parameters by 78.6% and achieves the fastest inference speed among the compared models on resource-constrained laptop hardware. The source code, model checkpoints, and a demo video will be made available at https://github.com/kangjehun/DPNeXt.
  - rev_ev_b78aa347da6ae5040b93b4d5 · wrk_6685de55899ae28eded0cc63 · abs_8a009ad785fba1604cbb31d0 [0, 1548): Real-time perception is a foundational requirement for advanced driver assistance systems (ADAS) and autonomous vehicles, yet embedded automotive platforms impose severe constraints on compute, memory, and power. This paper presents an optimized semantic segmentation architecture derived from the RetinaNet detection framework, adapted for dense pixel-wise prediction and tailored for deployment on resource-constrained embedded hardware. The proposed architecture, termed Opt-RetinaSeg, replaces the standard ResNet-50 backbone with a hybrid lightweight feature extractor, restructures the Feature Pyramid Network (FPN) to reduce redundant multi-scale computation, and introduces a compact segmentation head guided by focal-loss-inspired class balancing to address the severe foreground-background imbalance common in road scenes. We further apply a three-stage optimization pipeline consisting of structured channel pruning, post-training INT8 quantization, and knowledge distillation from a high-capacity teacher network. Evaluated on the Cityscapes and BDD100K datasets and deployed on an NVIDIA Jetson Xavier NX and a Qualcomm QCS610 automotive SoC, the proposed model achieves 73.9% mIoU at 70.4 FPS, representing a 7.4x inference speedup and a 4x reduction in model size relative to the ResNet-50 baseline, with less than 3% accuracy degradation. These results indicate that RetinaNet-derived architectures, when systematically optimized, are viable candidates for real-time semantic segmentation in embedded automotive perception pipelines
  - rev_ev_b28732d7757f71ca0af9aaaa · wrk_1dd576fb95ddf884e6f63877 · abs_fa1683a97f1c0008c8f95bf4 [0, 1614): Few-shot semantic segmentation is vital for deep learning-based infrastructure inspection applications, where labeled training examples are scarce and expensive. Although existing deep learning frameworks perform well, the need for extensive labeled datasets and the inability to learn new defect categories with little data are problematic. We present our Enhanced Feature Pyramid Network (E-FPN) framework for few-shot semantic segmentation of culvert and sewer defect categories using a prototypical learning framework. Our approach has three main contributions: (1) adaptive E-FPN encoder using InceptionSepConv blocks and depth-wise separable convolutions for efficient multi-scale feature extraction; (2) prototypical learning with masked average pooling for powerful prototype generation from small support examples; and (3) attention-based feature representation through global self-attention, local self-attention and cross-attention. Comprehensive experimentation on challenging infrastructure inspection datasets illustrates that the method achieves excellent few-shot performance, with the best configuration being 8-way 5-shot training configuration at 82.55% F1-score and 72.26% mIoU in 2-way classification testing. The self-attention method had the most significant performance improvements, providing 2.57% F1-score and 2.9% mIoU gain over baselines. Our framework addresses the critical need to rapidly respond to new defect types in infrastructure inspection systems with limited new training data that lead to more efficient and economical maintenance plans for critical infrastructure systems.
  - rev_ev_53a80165908516503a352489 · wrk_04b62ec014785d42cc78ee55 · parsed_22f13b975fd42773f06fd1cc [0, 8000): 
A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet

Thanks: Citation:
Tang et al. A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet. 2025.



Ruixiang Tang

Affiliation: School of Software, Yunnan University, Kunming 650500

  
Mingda Zhang

Affiliation: School of Software, Yunnan University, Kunming 650500

  
Jianglong Qin

Affiliation: School of Software, Yunnan University, Kunming 650500

  
Yan Song

Affiliation: Department of Information Technology, Army Medical University, Chongqing 400038

Affiliation: Division of Digital Medical Education & Research, Department of BiomedicalEngineering and Imaging Medicine, Army Medical University, Chongqing 400038

  
Yi Wu

Affiliation: Division of Digital Medical Education & Research, Department of BiomedicalEngineering and Imaging Medicine, Army Medical University, Chongqing 400038

  
Wei Wu

Affiliation: Department of Thoracic Surgery, Southwest Hospital, Chongqing 400038*Corresponding author: qinjianglong@ynu.edu.cn


Affiliation: Yunnan Provincial Key Laboratory of Software EngineeringYunnan University, Kunming 650500



Abstract

    
Pleural effusion semantic segmentation can significantly enhance the accuracy and timeliness of clinical diagnosis and treatment by precisely identifying disease severity and lesion areas. Currently, semantic segmentation of pleural effusion CT images faces multiple challenges. These include similar gray levels between effusion and surrounding tissues, blurred edges, and variable morphology.To address these challenges, we propose the Dual-Branch Interactive Fusion Attention model (DBIF-AUNet). This model constructs a densely nested skip-connection network and innovatively refines the Dual-Domain Feature Disentanglement module (DDFD). The DDFD module orthogonally decouples the functions of dual-domain modules to achieve multi-scale feature complementarity and enhance characteristics at different levels. Concurrently, we design a Branch Interaction Attention Fusion module (BIAF) that works synergistically with the DDFD. This module dynamically weights and fuses global, local, and frequency band features, thereby improving segmentation robustness. Furthermore, we implement a nested deep supervision mechanism with hierarchical adaptive hybrid loss to effectively address class imbalance. Through validation on 1,622 pleural effusion CT images from Southwest Hospital, DBIF-AUNet achieved IoU and Dice scores of 80.1% and 89.0% respectively. These results outperform state-of-the-art medical image segmentation models U-Net++ and Swin-UNet by 5.7%/2.7% and 2.2%/1.5% respectively, demonstrating significant optimization in segmentation accuracy for complex pleural effusion CT images.

  



     
     
    




	





  



Keywords Pleural effusion   \cdot 
Densely nested skip connections network   \cdot 
Dual-Domain Feature Disentanglement module   \cdot 
Branched-Interactive Attention Fusion module   \cdot 
Nested deep supervision




1 Introduction



Pleural effusion is a common clinical condition resulting from various etiologies, including heart failure, infection, and malignant tumors, which lead to fluid accumulation in the pleural cavity between the parietal and visceral pleura [1]. Accurate identification and segmentation of pleural effusion are crucial for assessing its severity and guiding therapeutic interventions. Currently, traditional pleural effusion identification relies primarily on manual interpretation, which suffers from low efficiency, strong subjectivity, and limited sensitivity in detecting small amounts of effusion [2]. These limitations are particularly evident in mesothelioma diagnosis, where diagnostic accuracy and sensitivity remain suboptimal [3].




In recent years, deep learning technology has achieved significant progress in medical image semantic segmentation [4]. Methods based on convolutional neural networks (CNNs) have demonstrated strong performance across various medical image segmentation tasks [5]. However, pleural effusion presents unique challenges in CT images, as it often displays similar or gradually transitioning gray values with lung parenchyma, diaphragm, chest wall, and other structures. This similarity causes traditional segmentation methods to fail, especially when effusion coexists with atelectasis and pleural thickening, which further reduces edge discrimination. Moreover, small amounts of effusion ( < 300ml) may only appear as blurred posterior costophrenic angles in supine CT, while large amounts can occupy the entire chest cavity and change from crescent to circular shapes. This morphological variability significantly increases the generalization difficulty for segmentation models. Therefore, precise segmentation remains a considerable challenge. To address these limitations, this paper proposes a network based on dual-domain module decoupling and branch interactive attention fusion (Dual-Branch Interactive Fusion Attention U-Net, DBIF-AUNet) for semantic segmentation of pleural effusion. This model leverages the synergistic advantages of dual-domain feature decoupling and multi-branch interactive attention mechanisms to better handle complex pleural effusion CT images.






2 Related Work



2.1 U-shaped Deep Learning Networks



U-shaped deep learning networks, particularly U-Net and its variants, have been extensively studied and successfully applied in biomedical image segmentation. U-Net was first proposed by Olaf Ronneberger et al. in 2015 [6], featuring a contracting path (encoder) and a symmetric expanding path (decoder) that form a distinctive U-shaped structure. The contracting path captures contextual information, while the expanding path enables precise localization. Skip connections allow the network to transfer feature maps from the contracting path to the symmetric expanding path, thereby better preserving image details. Building upon U-Net, Attention U-Net introduces attention mechanisms that help the network focus more effectively on important regions in the image, thus improving segmentation results [7].




U-Net++ further enhances feature reuse and fusion by introducing nested and dense skip connections [8]. To overcome the limitations of convolutional neural networks in learning global and long-range semantic information interactions, Hu Cao et al. proposed Swin-UNet, which integrates a Transformer-based architecture into the U-Net structure [9]. However, skip connections in traditional U-shaped deep learning networks directly concatenate shallow and deep features, inevitably leading to semantic gaps and detail loss. To address this issue, we propose a cross-level feature aggregation network with densely nested skip connections, which significantly improves multi-scale feature fusion efficiency through cross-level feature transfer via skip connections.






2.2 Dual-Domain Feature Fusion



Traditional semantic segmentation methods primarily focus on spatial domain features of images, namely spatial relationships between pixels and local texture information [10]. To address the limitations of single-domain approaches, researchers have begun exploring the use of features from other domains, particularly the frequency domain, to assist semantic segmentation. Frequency domain features in dual-domain modules can provide global structure and texture information of images, effectively complementing spatial domain features and thus improving segmentation robustness [11]. While spatial domain features describe local texture and spatial relationships of images, frequency domain features capture global structure and frequency information [11, 12]. By fusing spatial and frequency domain features, models can simultaneously focus on both local details and global structure of images, thereby improving segmentation accuracy. Dual-domain feature fusion has achieved significant results in multiple semantic segmentation tasks, including remote sensing image segmentat
  - rev_ev_9abed2fa36579decf02ed1a5 · wrk_04b62ec014785d42cc78ee55 · parsed_22f13b975fd42773f06fd1cc [8000, 16000): ion, medical image segmentation, and autonomous driving scene segmentation [10, 11]. However, current traditional dual-domain methods only enhance global features through frequency domain channel attention without explicitly decoupling structure and texture information, resulting in feature confusion problems. We orthogonally decouple traditional dual-domain feature fusion modules and design a dual-domain feature disentanglement module to effectively handle complexity and edge blurriness in images while achieving multi-scale feature complementarity.






2.3 Attention Mechanisms in Medical Image Segmentation



In deep learning, attention mechanisms enable models to focus on the most important features in input data by learning weight distributions, thereby improving model performance and efficiency [13]. These mechanisms have been widely applied in medical image analysis with remarkable success. In lung CT image semantic segmentation, Yang et al. designed AttGGO-Net, which utilizes self-attention and cross-attention mechanisms to improve segmentation accuracy [14]. Chen et al. proposed a robust Attention-Guided and Noise-Resistant framework (AGNR), which integrates attention-guided mechanisms and noise resistance learning to enhance segmentation accuracy [15].




For multi-scale attention mechanism fusion, SMANet employs superpixel-guided multi-scale attention, dividing medical images into different regions through superpixel segmentation and using multi-scale attention mechanisms to fuse features from these regions, achieving more precise segmentation [16]. To address the problem that traditional attention mechanisms tend to over-focus on globally most salient effective features while suppressing secondary salient features, Zhan et al. proposed FSA-Net, which improves medical image segmentation by releasing global suppression information [17]. However, current attention mechanisms struggle to balance global structure, local details, and frequency domain features when dealing with complex edges, and static weight allocation lacks dynamic adaptability. We propose a multi-branch interactive attention fusion module that employs three-level feature information processing and gated interactive selection mechanisms, significantly enhancing the ability to delineate complex edges and overcoming the locality limitations of traditional single attention.






2.4 Deep Supervision



Deep supervision technology has been widely applied in semantic segmentation by introducing intermediate layer supervision in neural network training to strengthen learning signals and overcome gradient vanishing problems in deep network training [18, 19]. Due to the complexity of deep networks and their dependence on large amounts of annotated data, the training process often faces problems such as gradient vanishing or convergence difficulties. Deep supervision technology improves model training efficiency and performance by optimizing intermediate layer feature representations and transmitting supervision signals more directly to intermediate layers of the network. In medical image segmentation, deep supervision has significantly improved segmentation accuracy for various pathologies [20, 21, 22], while simultaneously accelerating network convergence speed and improving final model performance by providing additional learning signals [23]. However, current deep supervision approaches (such as UNet++) [8] use identical loss functions at different levels, ignoring semantic differences between levels and struggling with class imbalance problems. We design a nested deep supervision mechanism to address these issues, effectively improving segmentation accuracy for small targets and alleviating gradient vanishing problems.








3 Method



3.1 Nested Skip Connection Structure of DBIF-AUNet



We propose DBIF-AUNet (Dual-Branch Interactive Fusion Attention U-Net) for handling images with complex and diverse edges. DBIF-AUNet adopts a nested skip connection U-shaped network architecture similar to UNet++ [8] and ANUNet [24]. Figure 1 illustrates the densely nested skip connection structure of DBIF-AUNet.




The improved densely nested skip connection structure consists of five essential parts: the DBIF-AUNet encoder, decoder, DDFD dual-domain feature fusion module, BIAF branch interactive attention fusion module, and nested deep supervision module.




As shown in Figure 1, cross-level skips first aggregate deep features and shallow features with current layer features. Note that this figure only displays the outermost skip connection structure, while the internal skip connection method follows the same pattern as the outermost. Subsequently, the input multi-level features are processed through the DDFD module with functionally decoupled three independent sub-modules to obtain deep semantics, current layer refined features, and shallow details. To avoid information loss caused by feature transfer in the decoder in traditional connection methods, the DDFD module directly transfers nested features to the three input branches of the BIAF module, which then processes feature information from different layers for interactive dynamic fusion.



 Refer to caption 
Figure 1: Nested skip connection structure of DBIF-AUNet




3.2 Dual-Domain Feature Disentanglement Module



To address the structural complexity of pleural effusion images, we select dual-domain modules that can combine spatial and frequency domains to enhance feature information. To solve the confusion limitations of traditional dual-domain fusion, we design a module decoupling enhancement method for multi-level features, performing targeted processing on features at different levels. The dual-domain module is functionally orthogonally decomposed into a dual-domain decoupling module, which strengthens boundary perception through spatial strip attention and combines with frequency domain band attention decoupling. Subsequently, it achieves multi-scale feature complementarity through bidirectional frequency band modulation and spatial-frequency domain alignment.




As shown in Figure 2, the deep, shallow, and current layer features input from skip connections are processed through the DDFD (Dual-Domain Feature Disentanglement) module after feature aggregation and normalization. For the shallow features of layer l0, these consist of shallow convolution structures with 3×3 convolution kernel plus ReLU activation. The three dual-domain module decoupling functional modules in the DDFD module explicitly separate semantic information at different levels. Specifically, the global branch captures the overall morphology of the image, the local branch strengthens edge gradient changes, and the channel branch filters noise and enhances cross-channel texture expression. The processing methods for each branch are as follows:



 Refer to caption 
Figure 2: Decoupling functional structure of the dual-domain feature disentanglement module


1. Global average pooling (GAP) is used to extract low-frequency global structure of deep features, and after enhancing cross-channel interaction through frequency domain channel attention, global context features with frequency bands are obtained and input to the global branch through bilinear interpolation.







	
 \mathbf{c}=\sigma\left(\mathbf{W}_{2}\cdot ReLU\left(\mathbf{W}_{1}\cdot\left|\mathcal{DCT}\left(\frac{1}{H\times W}\sum_{i=1}^{H}\sum_{j=1}^{W}\mathbf{X}_{i,j;}\right)\right|+\mathbf{b}_{1}\right)+\mathbf{b}_{2}\right)\odot\mathcal{DCT}\left(\frac{1}{H\times W}\sum_{i=1}^{H}\sum_{j=1}^{W}\mathbf{X}_{i,j;}\right) 	
	
(1)	





where  \sum_{i=1}^{H}\sum_{j=1}^{W}X_{i,j;}  represents calculating spatial sum and output vector independently for each channel,  W_{1}  and  W_{2}  are learnable parameters,  \mathcal{DCT}  is 2D DCT transform,  ReLU  and  \sigma  are activation functions, and  \odot  denotes element-wise multiplication.




2. Boundary perception is strengthened through Strip 
  - rev_ev_ad0a95f388b34f10f3e42b83 · wrk_04b62ec014785d42cc78ee55 · parsed_22f13b975fd42773f06fd1cc [16000, 24000): Pooling, which directly associates shallow detail features with deep semantics and combines spatial position weights with frequency domain energy distribution. After performing 2D discrete wavelet transform (DWT) on input feature  X  through wavelets, we separate low-frequency approximation component  X_{LL}  and high-frequency detail component  X_{HH} . Meanwhile, Gabor filters balance spatial resolution and frequency band resolution, achieving spatial skip attention and spatial-frequency domain balance mechanism to obtain high-frequency edge features. The fusion features are shown in Equation 5, and the results are finally input to the local branch after spatial-frequency domain alignment.







	
 \mathbf{y}_{\mathbf{c,i}}^{\mathbf{h}}=\frac{\mathbf{1}}{\mathbf{W}}\sum_{\mathbf{s}}^{\mathbf{W}}\mathbf{X}_{\mathbf{c,i,j}}\in\mathbb{R}^{\mathbf{C\times H\times 1}} 	
	
(2)	








	
 \mathbf{y}_{\mathbf{cj}}^{\mathbf{v}}=\frac{\mathbf{1}}{\mathbf{H}}\sum_{\mathbf{i=1}}^{\mathbf{H}}\mathbf{X}_{\mathbf{c,i,j}}\in\mathbb{R}^{\mathbf{C\times 1\times W}} 	
	
(3)	








	
 \mathbf{G}_{\mathbf{\theta,f}}\mathbf{(i,j)=}\exp\left(-\frac{\mathbf{i}^{{}^{\prime}2}+\mathbf{\gamma}^{2}\mathbf{j}^{{}^{\prime}2}}{\mathbf{2}\mathbf{\sigma}^{2}}\right)\cos(\mathbf{2\pi fi^{\prime}+\phi}) 	
	
(4)	





where  i^{\prime}=i\cos\theta+j\sin\theta  and  j^{\prime}=-i\sin\theta+j\cos\theta . Here, orientation parameter  \theta  and frequency  f  adaptively adjust spatial and frequency band resolution weights.







	
 \hat{\mathbf{X}}_{\mathbf{local}}=Concat(\mathbf{y}^{\mathbf{h}},\mathbf{y}^{\mathbf{v}})\otimes\mathbf{G}_{\mathbf{\theta,f}}(\mathbf{X}_{\mathbf{LL}},\mathbf{X}_{\mathbf{HH}}) 	
	
(5)	





where  \otimes  represents spatial weighting operation, enhancing collaborative expression of edges and textures.




3. Through 2D DCT transform as shown in Equation 6, we separate low-frequency (structural information) and high-frequency (texture details) of current layer features, along with cross-band texture obtained from frequency band separation. These are then reconstructed and input to the channel branch through DCT-IDCT.







	
 \mathbf{F(u,v)=\alpha(u)\alpha(v)}\sum_{\mathbf{i=0}}^{\mathbf{H-1}}\sum_{\mathbf{j=0}}^{\mathbf{W-1}}\mathbf{X}_{\mathbf{c,i,j}}\cos\left[\frac{\mathbf{\pi(2i+1)u}}{\mathbf{2H}}\right]\cos\left[\frac{\mathbf{\pi(2j+1)v}}{\mathbf{2W}}\right] 	
	
(6)	





where  \alpha(u)=\sqrt{\frac{1}{H}}  when u=0, or  \sqrt{\frac{2}{H}}  when u>0.






3.3 Branch Interactive Attention Fusion Module



Due to the variable morphology of pleural effusion in CT images, such as diffuse small effusion and encapsulated complex effusion, along with blurred boundaries with surrounding tissues including lung parenchyma and pleura, we design a module capable of multi-level feature fusion and interactive weight adjustment. This module builds upon traditional SE attention modules and combines with feature information processed by the dual-domain decoupling module. The module consists of three components: branch parallel enhancement module, branch attention fusion module, and interactive attention fusion module for weighted feature fusion, which dynamically adjusts weights interactively for different morphologies of complex images. After aligning the feature channels from Section 2.2 and inputting them into the three input branches of this module, the module adopts a three-level architecture of parallel processing, followed by feature fusion, and finally dynamic weighting. By processing features from three scales - global branch for low-frequency structure, local branch for high-frequency edges, and channel branch for frequency band texture - and then performing dynamic interactive fusion, it achieves balanced expression of structure and details in complex pleural effusion CT images, thus enhancing robustness in segmentation environments with variable morphology and blurred boundaries. Figure 3 shows the structure of the BIAF (Branched-Interactive Attention Fusion Module).



 Refer to caption 
Figure 3: Branch Interactive Attention Fusion Module


The branch fusion module further processes the input feature information before fusion by adopting parallel enhancement of frequency domain-guided global modeling strengthening, local deformation adaptive enhancement, and channel-aware noise filtering. The processing procedure is shown in the following formulas:




The global branch uses frequency domain self-attention to transform features to frequency domain through FFT, establishing long-range dependencies and solving the locality limitations of spatial convolution. Meanwhile, cross-band complementarity strengthens the interaction from low-frequency contour information to mid-frequency texture information to high-frequency edge details, avoiding loss of key information:







	
 \mathbf{A}_{\mathbf{g}}=\mathcal{CFC}(Softmax(\frac{\mathcal{F}(\mathbf{Q})\cdot\mathcal{F}(\mathbf{K})^{\mathbf{T}}}{\sqrt{\mathbf{d}_{\mathbf{k}}}})) 	
	
(7)	





where  \mathcal{CFC}()  denotes the cross-band correlation function.




The local branch adopts local feature adaptive dynamic convolution groups that adaptively adjust convolution kernel parameters according to input content, enhancing robustness to deformation occlusion. Then it uses frequency band normalization to group and standardize features at different frequencies, solving training instability caused by frequency domain distribution differences:







	
 \mathbf{A}_{\mathbf{l}}=\frac{\mathbf{1}}{\mathbf{K}}\sum_{\mathbf{k=1}}^{\mathbf{K}}Sigmoid(\mathbf{U}_{\mathbf{k}}\cdot GAP(X))(\mathbf{X}*\mathbf{W}_{\mathbf{k}})\oslash\sqrt{\mathbf{\sigma}_{\mathbf{k}}^{2}+\epsilon} 	
	
(8)	





where  \sigma_{k}^{2}  is the variance of the k-th frequency band,  \oslash  denotes element-wise division, and  \mathbf{U}_{k} ,  \mathbf{W}_{k}  are convolution kernel parameters.




The channel branch uses deformable convolution to learn spatial offsets, adapting to non-rigid deformations, while adjusting channel soft thresholds through learnable thresholds to filter irrelevant frequency band noise:







	
 \mathbf{A}_{\mathbf{c}}=\eta\left(\sum_{\mathbf{n}\in\mathbb{N}}\mathbf{w}_{\mathbf{n}}\cdot X(\mathbf{p}_{\mathbf{0}}+\mathbf{p}_{\mathbf{n}}+\Delta\mathbf{p}_{\mathbf{n}})\right)\circ\eta\left(\sum_{\mathbf{m}\in\mathcal{M}}\mathbf{v}_{\mathbf{m}}\cdot\mathbf{X}(\mathbf{q}_{\mathbf{0}}+\mathbf{q}_{\mathbf{m}}+\Delta\mathbf{q}_{\mathbf{m}})\right) 	
	
(9)	





where  \eta(z)=sign(z)\cdot\max(0,|z|-\tau) ,  p_{n}  and  q_{m}  represent offsettable spatial variables, and  \circ  is the composite function.




Subsequently, dynamic fusion is performed through the branch attention fusion module:







	
 \mathbf{Y}=\sigma\left(\mathbf{W}_{\mathbf{f}_{2}}^{\top}\cdot ReLU\left(\mathbf{W}_{\mathbf{f}_{1}}^{\top}\cdot GAP(Z)\right)\right)+Concat(\mathbf{A}_{\mathbf{g}}*\mathbf{X}_{\mathbf{1}},\mathbf{A}_{\mathbf{l}}*\mathbf{X}_{\mathbf{2}},\mathbf{A}_{\mathbf{c}}*\mathbf{X}_{\mathbf{3}}) 	
	
(10)	





where  W_{f_{1}}^{\top}  and  W_{f_{2}}^{\top}  are fully connected weights.




Finally, three-branch decoupling is performed in the interactive attention fusion module, where weights are normalized through the Softmax function and interactive dynamic weighted output is performed as shown in the following formula:







	
 \mathbf{B}_{\mathbf{i}}=\frac{\exp(\mathbf{W}_{\mathbf{b}_{\mathbf{i}}}^{\top}\cdot Y)}{\sum_{\mathbf{j=1}}^{3}\exp(\mathbf{W}_{\mathbf{b}_{\mathbf{j}}}^{\top}\cdot Y)}\quad\text{for}\quad i=1,2,3 	
	
(11)	





where  W_{b_{i}}^{\top}  represents channel attention weight.







	
 \mathbf{O}=\sum_{\mathbf{i=1}}^{3}\mathbf{B}_{\mathbf{i}}\odot\mathbf{Y}_{\mathbf{i}} 	
	
(12)	





Finally, interactive gated selection is performed for three-way information, where  B_{i}  denotes the weight vector.






3.4 Nested Deep Supervision



To implement the nested deep supervision structure designed in this pa
  - rev_ev_124d4db4c8a135ef8904ee7b · wrk_04b62ec014785d42cc78ee55 · parsed_22f13b975fd42773f06fd1cc [24000, 32000): per, we develop a multi-level nested deep supervision hybrid loss. In addition to adding supervision nodes at the end of each upsampling path in the original UNet++ deep supervision mechanism, we also insert deep supervision points in each BIAF module output path, solving the multi-level supervision balance problem through adaptive weights. The calculation process of the loss function for this method proceeds as follows:




First, we calculate a hybrid loss at each supervision point using Dice Loss, Focal Loss, and Binary Cross-Entropy Loss respectively. These losses handle class imbalance and optimize segmentation boundaries, focus on hard samples, and provide stable gradients. The weighted hybrid loss function is shown in Equation 16.







	
 \mathbf{L}_{\mathbf{Dice}}^{(k)}=1-\frac{2\sum(\mathbf{Y}_{\mathbf{true}}\odot\mathbf{Y}_{\mathbf{pred}}^{(k)})+\epsilon}{\sum\mathbf{Y}_{\mathbf{true}}+\sum\mathbf{Y}_{\mathbf{pred}}^{(k)}+\epsilon} 	
	
(13)	





where  Y_{true}  represents the ground truth label and  Y_{pred}^{(k)}  represents the prediction.







	
 \mathbf{L}_{\mathbf{Focal}}^{(k)}=-\frac{1}{N}\sum_{i=1}^{N}[\alpha(1-\mathbf{Y}_{\mathbf{pred,i}}^{(k)})^{\gamma}\mathbf{Y}_{\mathbf{true,i}}\log(\mathbf{Y}_{\mathbf{pred,i}}^{(k)})+(1-\alpha)(\mathbf{Y}_{\mathbf{pred,i}}^{(k)})^{\gamma}(1-\mathbf{Y}_{\mathbf{true,i}})\log(1-\mathbf{Y}_{\mathbf{pred,i}}^{(k)})] 	
	
(14)	








	
 \mathcal{L}_{\mathbf{BCE}}^{(k)}=-\frac{1}{N}\sum_{i=1}^{N}[\mathbf{Y}_{\mathbf{true,i}}^{(k)}\log(\mathbf{Y}_{\mathbf{pred,i}}^{(k)})+(1-\mathbf{Y}_{\mathbf{true,i}}^{(k)})\log(1-\mathbf{Y}_{\mathbf{pred,i}}^{(k)})] 	
	
(15)	








	
 \mathcal{L}_{\mathbf{hybrid}}^{(k)}=\lambda_{\mathbf{Dice}}\mathcal{L}_{\mathbf{Dice}}^{(k)}+\lambda_{\mathbf{Focal}}\mathcal{L}_{\mathbf{Focal}}^{(k)}+\lambda_{\mathbf{BCE}}\mathcal{L}_{\mathbf{BCE}}^{(k)} 	
	
(16)	





where hyperparameter weights  \lambda_{Dice} ,  \lambda_{Focal} , and  \lambda_{BCE}  are set to 0.4, 0.3, and 0.3 respectively.




The supervision point function is defined as:







	
 \mathbf{H(X)}=\mathbf{Conv}_{1\times 1}\circ ReLU\circ\mathbf{Conv}_{3\times 3}\circ Sigmoid(X) 	
	
(17)	





Upsampling endpoint supervision is calculated as:







	
 \mathcal{L}_{\mathbf{U}_{j}}=\mathcal{L}_{\mathbf{hybrid}}(\mathcal{H}(\mathbf{I}_{0j}),\mathbf{Y}_{\mathbf{true}}) 	
	
(18)	





BIAF output path loss is computed as:







	
 \mathcal{L}_{\mathbf{B}_{j}}=\mathcal{L}_{\mathbf{hybrid}}(\mathbf{Deconv}_{2j}(\mathcal{H}(\mathbf{S}_{j})),\mathbf{Y}_{\mathbf{true}}) 	
	
(19)	





Since different supervision points have varying importance, we assign different weights according to their layer depth, with weight factors as shown in Equation 21:







	
 \omega_{r}^{(j)}=\frac{Area(\mathbf{X}_{0,j})}{\sum_{m=1}^{4}Area(\mathbf{X}_{0,m})}=\frac{4^{j-1}}{\sum_{m=1}^{4}4^{m-1}} 	
	
(20)	








	
 \mathbf{w}_{\mathbf{S}_{j}}=Softmax(1.5\cdot\omega_{r}^{(j)}\cdot 0.7) 	
	
(21)	








	
 \mathbf{w}_{\mathbf{U}_{j}}=Softmax(1.5\cdot\omega_{r}^{(j)}\cdot 0.9) 	
	
(22)	





The final weighted multi-level supervision hybrid loss function is shown in Equation 24:







	
 \mathcal{L}_{\mathbf{Total}}=\sum_{j=1}^{4}\mathbf{w}_{\mathbf{U}_{j}}\mathcal{L}_{\mathbf{U}_{j}}+\sum_{j=1}^{4}\mathbf{w}_{\mathbf{S}_{j}}\mathcal{L}_{\mathbf{B}_{j}} 	
	
(23)	









4 Experiments



4.1 Dataset



Due to the lack of high-quality public 2D pleural effusion CT image datasets, the dataset used in this paper comes from 9 expert-annotated patient imaging data containing various thoracic diseases authorized by Southwest Hospital. The dataset includes 1,622 DICOM format CT files and supporting Amira annotation files, with ethics approval number (B)KY2023062. All annotations were completed by thoracic surgeons and verified for consistency with a kappa value of 0.87, and sensitive privacy information was removed from the data. The dataset processing workflow is as follows:




Standardization and Conversion: We unified DICOM files with window width and level settings using lung window parameters of 1500/-600 HU, and standardized voxel spacing to 1.0×1.0×1.0 mm³ through bilinear interpolation. All files were converted to 512×512 pixel 24-bit PNG format CT images, totaling 1,622 images. Simultaneously, we unified Amira annotation file effusion color to RGB values of 255,0,0, then normalized and converted them to 2D PNG format multi-class masks.




Binary Extraction: Based on HSV threshold settings with H \in [0,10], S \in [200,255], and V \in [200,255], we extracted pleural effusion regions from images originally containing various thoracic diseases, generating single-channel binary masks with 0 for background and 255 for foreground.




Data Pairing and Normalization: We strictly aligned CT and mask filenames, linearly normalized CT gray values to the range [0,1], and binarized masks to values of 0 and 1.




Stratified Dataset Division: Using stratified sampling by patient ID to avoid cross-patient data leakage, we divided the dataset into a training set of 1,298 images (80




Quality Control: We randomly sampled 5




The processed dataset images are shown in Figure 4:



 Refer to caption 
Figure 4: The constructed pleural effusion CT image dataset




4.2 Experimental Parameters



Our proposed DBIF-AUNet is implemented using the deep learning framework PyTorch 1.7.0 and Python 3.7.10, and trained using Intel® Xeon® E5-2686 v4 CPU and 2×NVIDIA GeForce RTX 4090 GPU with 24GB memory.




The experiment uniformly adjusts image resolution to 512×512 pixels and uses the SGD optimizer to optimize the training model. The batch size is set to 8, 16, or 24 according to different dataset sizes. The initial learning rate is set to 0.001, and we use a cosine annealing learning rate with restart dynamic update strategy to optimize the training process. The restart step size is set to 20, gamma is set to 0.5, and the training runs for 200 epochs.






4.3 Comparative Experiments



To verify the performance of our optimized model and the quality of the dataset from multiple perspectives, we train other deep learning networks on the constructed dataset and calculate the segmentation results and evaluation metrics of each network. We select U-Net [6], UNet++ [8], ANUNet [24], and Swin-UNet [9] for comparative experiments. In this paper, we choose Dice Similarity Coefficient (DSC) and Intersection over Union (IoU) as core quantitative evaluation metrics, along with commonly used metrics in semantic segmentation models including Accuracy, Precision, Recall, and Specificity. We also visualize the test set prediction results for comparison.




The calculation formulas for IoU and Dice are shown in Equations 25 and 26 respectively:







	
 \mathbf{IoU}=\frac{|A\cap B|}{|A\cup B|} 	
	
(24)	








	
 \mathbf{Dice}=\frac{2\times|A\cap B|}{|A|+|B|} 	
	
(25)	





where  A\cap B  represents the intersection area between prediction and ground truth, and  A\cup B  represents the union area between prediction and ground truth, calculated as  A+B-A\cap B . IoU focuses more on segmentation accuracy, while Dice focuses more on addressing class imbalance.




We selected currently excellent medical image segmentation networks in the medical deep learning field for horizontal comparison:




Table 1: Comparative experimental results



Model	
Year	
IoU(%)	
Dice(%)	
ACC	
Pre	
Re	
Sp	




U-Net	
2015	
71.1	
83.1	
89.1	
83.2	
83.0	
89.4	


UNet++	
2018	
74.4	
85.3	
90.4	
85.2	
85.4	
90.9	


ANU-Net	
2020	
75.1	
85.8	
91.2	
85.8	
85.8	
91.3	


Swin-UNet	
2021	
77.9	
87.6	
92.7	
87.7	
87.6	
92.1	


DBIF-AUNet (Ours)	
-	
80.1	
89.0	
94.4	
89.1	
89.0	
94.7	





From the data in the table, it can be observed that this dataset achieves good segmentation results on current classical models. Compared to other current medical deep learning models, DBIF-AUNet comprehensively leads in pleural effusion CT image segmentation accuracy with IoU of 80.1




Figure 5 shows 

### NP-2 · 比较证据不足，尚不能作出新颖性判断

提出将光谱特征与地形特征融合用于耕地提取，通过两类特征的信息互补改善识别效果。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有保留卡片中，部分文献披露了多模态特征融合或一般性的互补信息利用，但没有确认其具体融合光谱与地形特征并用于耕地提取；也未充分证明相对于仅光谱方案的识别改善。其余材料多为摘要或局部片段，未提及相关特征不能视为已证实差异。另有一篇文献的 F1、F2 判断存在待解冲突，且尚未完成定向复核。因此，现有证据不足以判断该组合是否已由单篇文献完整披露，也不足以据此作出新颖性裁定。  
**置信度：** 0.98  
**报告摘要：** 已有遥感研究采用多模态或多源特征融合开展地物分类与制图。Multi-modal land cover mapping of remote sensing images using pyramid attention and gated fusion networks在Vaihingen数据中使用IRRG与DSM/nDSM，并报告门控融合相较简单求和或拼接的性能改善；但其任务并非耕地提取，且现有材料未确认该数据组合与本查新点所述光谱—地形特征组合完全对应。其他研究涉及光谱与几何、LiDAR或SAR等信息融合，或作物时序分类，但未能确认目标特征组合及其相对仅光谱输入的效果比较。综合现有材料，尚不足以判断单篇文献是否完整披露本查新点，也不能据此作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_1b2489769ea43ed0da35114e：已读摘要可用于有限比较：该研究说明其烧毁耕地制图采用 Sentinel-2 光谱变化等信息，并评估多种特征表示；摘要还报告 Sentinel-1/Sentinel-2 特征拼接未改善光学基线。摘要未确认其构建仅光谱与光谱加地形两种输入，也未说明光谱与地形信息互补及其效果；不能将雷达与光学拼接结果等同于地形融合。
F1：摘要确认研究使用 Sentinel-2 光谱变化并评估多种特征表示，也提到 Sentinel-1/Sentinel-2 拼接；但未确认存在仅光谱与光谱加地形的对照输入，雷达—光学拼接不能证明地形特征融合，因此该特征的必要机制仍无法判断。
F2：摘要报告 Sentinel-1/Sentinel-2 特征拼接未改善光学基线，但这不是光谱与地形特征的互补性检验；摘要未确认地形信息参与或其对识别效果的影响，故无法判断该特征。 (cards: card_781765c77e21d23647183801)
  - wrk_dbc4c591c3078eb2b8ed9d89：已读摘要及正文片段可确认该文以 Sentinel-2 多时相、多光谱数据进行土地覆盖与作物分类，采用 RNN/LSTM 提取时间相关性并结合 CNN 处理模式，报告总体准确率等结果。正文还提及可用高程等辅助数据增加特征，但未显示本文实际采用地形特征，也未显示仅光谱与光谱—地形融合输入的对照或互补增益分析；因此材料可用于比较遥感作物分类及其时序建模，不能确认目标特征的关键融合机制。
F1：正文将输入定义为多时相、多光谱像元，并列出使用的光谱波段及 NDVI；实验数据张量也以时间步和光谱波段构成，分类结果针对多类土地覆盖与作物。已读片段未确认地形特征输入，也未显示仅光谱与光谱—地形融合两种影像方案的比较，故不足以判断该特征。
F2：正文提到辅助数据（如高程）可能用于增加特征，但这是背景性说明；本文实际描述的输入和实验结果围绕 Sentinel-2 光谱及时间特征，未确认光谱与地形特征共同使用，也未报告两者互补带来的识别改善。因此该机制及其效果关系仍无法判断。 (cards: card_4ea946abe36ff691835ff922)
  - wrk_29bdd46c02cba1a1a4af6fec：已读摘要说明该研究将历史年份作物在光谱特征空间中的拓扑关系迁移以生成标签，并报告了使用 Landsat-8、Sentinel-2 的作物分类实验及效果，可用于比较其光谱空间知识迁移和作物制图机制。摘要未说明构建仅光谱与光谱加地形两种输入影像，也未说明地形特征参与或光谱—地形互补带来的效果变化；这些特征关系无法由当前已读材料确认。
F1：摘要确认该研究迁移历史作物在光谱特征空间中的拓扑关系以生成标签，并用于跨年份作物分类；但未说明构建仅光谱与光谱加地形两种影像输入或进行耕地提取，因此该特征关系无法判断。
F2：摘要描述的是光谱特征空间中的历史拓扑信息迁移及作物分类结果，没有说明地形特征参与、两类特征互补机制或其对识别效果的影响，故无法判断该特征关系。 (cards: card_9f8c21fd59a01620a1590bfb)
  - wrk_ec68d8e244b82702161ee593：已读摘要确认该文提出并实验评估了用于机载多光谱点云土地覆盖分类的几何—光谱双流注意力融合框架，能够支持对多源空间—光谱特征融合机制作有限比较。摘要未说明仅光谱输入与光谱—地形融合输入的耕地提取对照，也未确认地形特征及其互补作用；因此不能据此判断这些具体特征。
F1：摘要描述的是机载多光谱点云的几何—光谱分类框架，没有说明分别使用仅光谱影像和融合光谱、地形特征的影像进行耕地提取；这些必要条件无法从已读材料确认。
F2：摘要称注意力融合整合几何—光谱特征并报告分类方法有效，但未确认几何特征等同于地形特征，也未说明光谱与地形信息的互补机制或其对识别效果的具体贡献，故该特征无法判断。 (cards: card_3213059203bd2a93cee4d64f)
  - wrk_23c23484ad2152d68dda2a77：已读摘要确认该研究以多光谱 LiDAR 点云的几何与光谱信息进行河流环境多类土地覆盖分割，并报告全特征配置优于几何基线、强度和反射率对制图准确性重要。材料未确认仅光谱输入与光谱—地形输入的对照，也未说明地形特征或光谱与地形互补机制；研究对象亦非耕地。
F1：摘要说明作者使用多光谱 LiDAR 点云的几何与光谱特征进行河流土地覆盖分割，但未说明仅光谱配置与融合光谱、地形特征配置的比较，也未确认耕地提取，因此不足以判断该特征。
F2：摘要报告全特征配置优于几何基线，并指出强度和反射率特征对准确性重要；但未确认地形特征参与，也未说明光谱与地形信息互补带来改善，故不足以判断该特征。 (cards: card_5aec9fc3826be8a69d64c3c0)
  - wrk_cbdeb8b4b34ba0881f66380d：已读摘要可用于有限比较：该研究在三维点云中以双分支 Transformer 学习几何与光谱特征，并通过跨注意力融合多模态特征，也报告了数据集评估。摘要未确认构建仅光谱与光谱—地形两种影像用于耕地提取，也未说明地形特征或光谱与地形互补带来的识别效果；这些机制仍无法由已读材料判断。
F1：摘要确认该文采用三维点云及几何、光谱双分支融合，但未确认仅光谱与光谱—地形两种输入影像的比较，也未确认耕地提取场景；因此不足以判断该特征。
F2：摘要说明跨注意力融合多模态特征，但所述模态为几何与光谱，未确认地形信息，也未说明光谱与地形互补改善识别效果；因此不足以判断该特征。 (cards: card_de0e8935ea39e2c1d3fd0175)
  - wrk_2a9f9843c4977038b64fde29：已读材料可用于有限比较：该文说明其在 Vaihingen 地物覆盖分类中使用 IRRG 与 DSM/nDSM 两种输入，并比较单模态与多模态模型；还描述门控融合如何提取互补信息、抑制噪声，并报告融合设置的分类表现差异。材料未显示其执行耕地提取，也未将 DSM 明确界定为目标特征所称的地形特征；农业数据集部分使用 RGB 与 NIR，不能据此确认光谱—地形融合。
F1：原文说明 Vaihingen 实验使用 IRRG 与 nDSM，并列出 IRRG+DSM 多模态模型及 DSM-IRRG 单模态模型；但任务是一般地物覆盖分类，未确认耕地提取，也未明确将 DSM/nDSM 作为此处所指的地形特征，因此不足以判断该特征整体关系。
F2：作者明确称 GFU 从主模态提取互补特征并并入次模态，且报告其相较求和或拼接的性能结果，确认了多模态互补融合及改善识别表现这一部分机制；但材料未确认其融合的是光谱与地形特征，且农业数据集使用 RGB 与 NIR，故必要的数据类型对应关系仍未确认。 (cards: card_63a533b91e378eb59fb0a266)
  - wrk_1ed52cdbdc698ea7dce6eca8：已读摘要确认该文提出以高光谱与 LiDAR 数据进行多模态融合，用于土地覆盖分类，并说明其融合机制及基准数据上的总体表现；因此可用于有限比较多模态遥感融合分类。摘要未说明仅光谱输入与融合输入的对照，也未涉及地形特征或耕地提取，不能据此确认这些具体机制或其效果。
F1：摘要说明该文融合高光谱与 LiDAR 数据进行土地覆盖分类，但未说明仅光谱与融合输入的对照，也未确认地形特征或耕地提取条件；因此不足以判断该具体特征。
F2：摘要称联合利用光谱、空间和结构线索，并报告多模态融合分类表现，但未确认其中包含地形特征，也未说明光谱与地形信息互补带来的效果改善；因此不足以判断该特征。 (cards: card_8c6baf70f120cda6cf741cb6)
  - wrk_8108ace02f609d3ee4159894：已读摘要可用于有限比较：该文提出基于高光谱与 SAR/LiDAR 数据的多源地物分类方法，说明其通过频率交互及原型式跨模态信息补偿建模、整合互补信息，并报告三个公开数据集上的实验表现。但摘要未说明仅光谱输入与光谱加地形输入的对照，也未涉及耕地提取或光谱—地形互补机制；因此不能据此确认这些具体特征。
F1：摘要说明该文以 HSI 与 SAR/LiDAR 数据进行地物分类，但未说明构建仅光谱输入与融合光谱、地形输入的影像，也未确认耕地提取这一任务；这些必要条件无法由已读材料判断。
F2：摘要确认该文提出的 PICNet 建模并整合多源互补信息，且报告实验表现；但所述数据源为 HSI 与 SAR/LiDAR，未确认光谱与地形信息的互补机制，也未说明相对于仅光谱方案的改善，故该具体特征无法判断。 (cards: card_5b760a2640d617f6a1a88816)
  - wrk_ec68d8e244b82702161ee593：已读摘要确认该文提出用于机载多光谱点云分类的双流注意力融合框架，融合全局光谱特征与光谱引导的几何特征，并报告其在两个数据集上相较现有方法的有效性。材料可用于有限比较多类遥感特征融合机制；但研究对象不是耕地提取，未确认仅光谱与光谱—地形输入的对照，也未说明地形特征或光谱—地形互补改善识别的机制。
F1：摘要说明该文在机载多光谱点云分类中融合全局光谱特征与光谱引导的几何特征，并未说明构建仅光谱影像与光谱—地形融合影像进行耕地提取，也未给出相应输入对照；因此该特征无法由已读材料判断。
F2：摘要将融合机制描述为几何—光谱特征融合，并称实验显示方法有效，但没有确认地形特征参与，也未将效果归因于光谱与地形信息互补；故该特征无法由已读材料判断。 (cards: card_da7819e7ae1abb5369bc842d)
  - wrk_14035623af594f8cce214e32：已读摘要说明该文提出 MIVit，用于多模态土地覆盖分类，并以互信息约束去除冗余、保留嵌入特征中的互补信息；还报告了多模态数据集上的总体分类效果。材料未说明其输入是否为光谱与地形特征、是否进行仅光谱与融合输入的耕地提取对照，也未确认互补信息是否具体来自光谱与地形两类特征。
F1：摘要将 MIVit 描述为多模态土地覆盖分类方法，但未说明其使用光谱与地形特征、构建仅光谱和融合特征两种影像，或用于耕地提取；这些必要条件无法由已读材料确认。
F2：摘要明确称互信息约束用于去除冗余并保留嵌入特征中的互补信息，确认了利用互补信息的机制；但未说明互补信息具体来自光谱与地形特征，也未将其与识别效果改善建立明确对应，故仅为部分披露。 (cards: card_989cb680479ee6fbd838df83)
  - wrk_cbdeb8b4b34ba0881f66380d：已读摘要确认该文提出在三维点云中融合几何与光谱特征，使用双分支 Transformer 和跨注意力整合多模态特征，并在多个数据集上评估；但摘要未说明光谱单独输入与融合输入的对照，也未涉及地形特征或耕地提取，因此只能用于多模态融合机制的有限比较，不能确认目标特征中的具体输入组合及互补增益。
F1：摘要确认该文作者在三维点云中融合几何与光谱特征，但未说明构建光谱单独输入与光谱—地形融合输入，也未说明耕地提取；这些必要条件无法确认。
F2：摘要说明跨注意力用于整合不同模态特征，并报告融合方法的评估结果；但未确认模态包含地形特征，也未提供光谱单独与融合输入的对照或证明两类特征互补改善识别效果。 (cards: card_1af87b3a12cc243cc56c2003)

**原文核验证据：**
  - rev_ev_bacad6a46e644615c7d277fa · wrk_dbc4c591c3078eb2b8ed9d89 · parsed_eda141fc83279a32728835c7 [0, 8000): 
Improvement in land cover and crop classification based on temporal features learning from Sentinel-2 data using Recurrent-Convolutional Neural Network (R-CNN)



Vittorio Mazzia

Affiliation: Department of Electronics and Telecommunications

Affiliation: Politecnico di Torino

Affiliation: 10124 Turin, Italy

Email: vittorio.mazzia@polito.it

  
Aleem Khaliq

Affiliation: Department of Electronics and Telecommunications

Affiliation: Politecnico di Torino

Affiliation: 10124 Turin, Italy

Email: aleem.khaliq@polito.it

  
Marcello Chiaberge

Affiliation: Department of Electronics and Telecommunications

Affiliation: Politecnico di Torino

Affiliation: 10124 Turin, Italy

Email: marcello.chiaberge@polito.it



Abstract

    
Understanding the use of current land cover, along with monitoring change over time, is vital for agronomists and agricultural agencies responsible for land management. The increasing spatial and temporal resolution of globally available satellite images, such as provided by Sentinel-2, creates new possibilities for researchers to use freely available multi-spectral optical images, with decametric spatial resolution and more frequent revisits for remote sensing applications such as land cover and crop classification (LC&CC), agricultural monitoring and management, environment monitoring. Existing solutions dedicated to cropland mapping can be categorized based on per-pixel based and object-based. However, it is still challenging when more classes of agricultural crops are considered at massive scale. In this paper, a novel and optimal deep learning model for pixel-based LC&CC is developed and implemented based on Recurrent Neural Networks (RNN) in combination with Convolutional Neural Networks (CNN) using multi temporal sentinel-2 imagery of central north part of Italy, which has diverse agricultural system dominated by economic crop types. The proposed methodology is capable of automated features extraction by learning time correlation of multiple images, which reduces manual feature engineering and modeling crops phenological stages. Fifteen classes, including major agricultural crops, were considered in this study. We also tested other widely used traditional machine learning algorithms for comparison such as support vector machine SVM, random forest (RF), Kernal SVM, and gradient boosting machine, also called XGBoost. The overall accuracy achieved by our proposed Pixel R-CNN was 96.5%, which showed considerable improvements in comparison with existing mainstream methods. This study showed that Pixel R-CNN based model offers a highly accurate way to assess and employ time-series data for multi-temporal classification tasks.

  



     
     
    




	



August 24, 2026



  



Keywords satellite imagery   \cdot 
deep Learning   \cdot 
pixel-based crops classification   \cdot 
recurrent neural networks   \cdot 
convolutional neural networks.




1 Introduction



Significant increase in population around the globe, demanding increase in agricultural productivity and thus precise land cover and crop classification and spatial distribution of various crops are becoming significant for governments, policymakers and farmers to improve decision-making process to manage agricultural practices and needs [Gomez(2016)]. Crop maps are produced relatively at large scale, ranging from global[Wu(2014)], countrywide [Jin(2019)], and local level[Yang(2007), Wang(2016)]. The growing need for agriculture in the management of sustainable natural resources becomes essential for the development of effective cropland mapping and monitoring [Matton(2015)]. Group on Earth Observations (GEO), with its Integrated Global Observing Strategy (IGOS), also emphases on an operational system for monitoring global land covers and mapping spatial distribution of crops by using remote sensing imagery. spatial information of the crop maps have been the main source for crop growth monitoring[Huang(2015), Battude(2016), Guan(2016)], water resources managment [Toureiro(2017)], decsion making for policy makers to ensure food security [Yu(2017)].

Satellite and Geographic Information System (GIS) data have been an important source factor in establishing and improving the current systems that are responsible for developing and maintaining land cover and agricultural maps [Boryan(2011)]. Freely available satellite data offers one of the most applied sources for mapping agricultural land and assessing important indices that describe conditions of crop fields [Xie(2008)]. Recently launched sentinel-2 is equipped with multispectral imager that can provide up to 10m per pixel spatial resolution with the revisit time of 5 days, which offers great opportunity to be exploited in remote sensing domain.

Multispectral time series data acquired from MODIS and LANDSAT have been widely used in many agricultural applications such as crop yield prediction [Johnson(2016)], landcover and crop classification [Senf(2015)], leaf area index estimation [Jin(2016)], plant height estimation [Liaqat(2017)], vegetation variability assessment [Senf(2017)] and many more. Two different data sources can also be used together to extract more features that lead to improving results. For example, Landsat-8 and sentinel-1 used together for LC&CC [Kussul(2016)].

There are some supervised or unsupervised algorithms for mapping cropland using mono or multi-temporal images [Xiong(2017), Yan(2015)]. Multi-temporal images have already proven to gain better performance than mono temporal mapping methods [Gomez(2016), Xiao(2018)]. The imagery used for only key phenological stages s proved to be sufficient for crop area estimation [Gallego(2008), Khaliq(2018)]. It has also found in [Zhou(2013)], that reducing time-series length affects the average accuracy of the classifier. Crop patterns were established using Enhanced Vegetation Index derived from 250 meters MODIS-Terra time series data and used to classify some major crops like corn, cotton, and soybean in Brazil [Arvor(2011)]. Centimetric resolution imagery is available at the cost of high price of commercial satellite imagery or with the extensive UAV flight campaigns to cover large area during the whole crop cycle to get better spatial and temporal details. However, most of the studies used moderate spatial resolution(10-30m) freely available satellite imagery for land cover mapping due to their high spectral and temporal resolution which is difficult in case of UAV and high resolution satellite imagery.

Other than multispectral time series data, several vegetation indices (VIs) derived from different spectral bands have been exploited and used to enrich the feature space for vegetation assessment and monitoring [Zhong(2012), Wardlow(2012)]. VIs such as normalized difference vegetation index (NDVI), normalized difference water index (NDWI), enhanced vegetation indexes (EVI), textural features, such as grey level co-occurrence matrix (GLCM), statistical features, such as mean, standard deviation, inertial moment are the features more frequently used for crop classification. It is possible to increase the accuracy of the algorithms also using ancillary data such as elevation, census data, road density, or coverage. Nevertheless, all these derived features, along with the phenological metrics involve a huge volume of data, which may increase computational complexity with little improvement in accuracy [Löw(2013)]. Several feature selection methods have been proposed [Löw(2013)] to deal with this problem. In [Hao(2015)], various features have been derived from MODIS time series and best feature selection has been made using random forest algorithm.

LC&CC can also be classified as pixel-based or object-based. Object-based image analysis (OBIA), described by Blaschke, that segmentation of satellite images into homogeneous image segments can be achieved with high-resolution sensors [Blaschke(2010)]. Various object-based classification has been proposed
  - rev_ev_f84f702385816a2cb38701e5 · wrk_dbc4c591c3078eb2b8ed9d89 · parsed_eda141fc83279a32728835c7 [8000, 16000):  to produce crop maps using satellite imagery [Novelli(2016), Long(2013), Li(2015)]. 

In this work, we proposed a unique deep neural network architecture for LC&CC, which comprises of Recurrent Neural Network (RNN) that extracts temporal correlations from time series of sentinel-2 data in combination with Convolutional Neural Network (CNN) that analyzes and encapsulate the crops pattern through its filters. The remainder of this paper is organized as follows. Section II briefs about related work done for the LC&CC along with an overview of RNN and CNN. Section III provides an overview of the raw data collected and exploited during the research. Section IV provides detailed information on the proposed model and the training strategies. Section V contains a complete description of the experiments, results, and discussion along with the comparison with previous state-of-the-art results. Finally, Section VI draws some conclusions.






2 Related work



2.1 Temporal feature representation



There are various studies proposed in the past to address LC&CC. A more common approach adopted for classification tasks is to extract temporal features and phenological metrics from the VIs time series derived from remotely sensed imagery. There are also some simple statistics and threshold-based procedures used to calculate vegetation related metrics such as Maximum VI and time of peak VI [Walker(2014), Walker(2015)], which have improved classification accuracy when compared to using only VI as features [Simonneaux(2008)]. More complex methods have been adapted to extract temporal features and patterns to address the vegetation phenology [Shao(2016)]. Further, time series of VI represented by a set of functions [Galford(2008)], linear regression [Funk(2009)], Markov model [Siachalou(2015)] and curve-fitting functions. Sigmoid function has been exploited by [Xin(2015), Xin(2016)], and achieved better results due to its robustness and ease to derive phenological features for the characterization of vegetation variability [Dannenberg(2015)]. Although above-mentioned methods of temporal feature extraction offer many alternatives and flexibilities in deployment to assess vegetation dynamics, in practice, there are some important factors such as manually designed model and feature extraction, intra-class variability, uncertain atmospheric conditions, empirical seasonal patterns, which make the selection of such methods more difficult. Thus, an appropriate approach is needed to fully utilize the sequential information from time series of VI to extract temporal patterns.
As our proposed DNN architecture is based on pixel classification, therefore the following subsections will provide relevant studies and description






2.2 Pixel based crops classification



A detailed review of the state-of-the-art supervised
pixel-based methods for land cover mapping was performed in [Khatami(2016)]. It was found that support vector machine (SVM) for mono temporal image classification was the most efficient in terms of overall accuracy (OA) of about 75%. The second approach was neural networks (NN) based classifier with almost the same OA 74%. SVM is complex and resource-consuming for time series multispectral data applications with broad area classification. Another common approach in the remote sensing applications is the random forest (RF)-based classifiers [Gislason(2006)]. Nevertheless, multiple features should be derived to feed the RF classifier for effective use.
Deep Learning (DL) is a branch of machine learning, and it is a powerful tool that is being widely used in solving a wide range of problems related to signal processing, computer vision, image processing, image understanding, and natural language processing [LeCun(2015)]. The main idea is to discover not only the mapping from representation to output but also the representation itself. That is achieved by breaking a complex problem into a series of simple mappings, each described by a different layer of the model, and then composing them in a hierarchical fashion. A large number of state of the art models, frameworks, architecture, and benchmark databases of reference imagery exist for image classification domain.






2.3 Recurrent neural network (RNN)



Sequence data analysis is an important aspect in many domains, ranging from natural language processing, handwriting recognition, image captioning, to robot automation. In recent years, Recurrent Neural Networks (RNNs) have proven to be a fundamental tool for sequence learning [Sutskever(2014)], allowing to represent information from context window of hundreds of elements. Moreover, the research community has, over the years, come up with different techniques to overcome the difficulty of training over many time steps. For example, long short-term memory (LSTM) [Sutskever(2000)] and gated recurrent unit (GRU) [Chung(2014)], based architectures have proven ground-breaking achievements [Chung(2015), Bahdanau(2014)], in comparison to standard RNN models. In remote sensing applications, RNNs are commonly used when sequential data analysis is needed. For example, Lyu et al. [Lyu(2016)] employed RNN to use sequential properties such as spectral correlation and intra-bands variability of multispectral data. They further used LSTM model to learn a combined spectral-temporal feature representation from an image pair acquired at two different dates for change detection [Lyu(2018)]






2.4 Convolutional neural network (CNN)



Convolutional Neural Networks (CNNs) date back decades [LeCun(1998)], emerging from the study of the brain’s visual cortex [Hubel(1962)] and classical concepts of computer vision theory [Hubel(2010)], [Hubel(2015)]. Since the 1990s, these have been applied successfully in image classification [LeCun(1998)]. However, due to technical constraints such as mainly lack of hardware performance, the large amount of data, and theoretical limitations, CNNs did not scale to large applications. Nevertheless, Geoffrey Hinton and his team demonstrated at the annual ImageNet ILSVRC [Krizhevsky(2012)] competition the feasibility to train large architectures capable of learning several layers of features with increasingly abstract internal representations [Zeiler(2014)]. Since that breakthrough achievement, CNNs became the ultimate symbol of the Deep Learning [LeCun(2015)] revolution, incarnating all those concepts that underpin the entire novel movement.

In recent years, DL was widely used in data mining and remote sensing applications. In particular, image classification studies exploited several DL architectures due to their flexibility in feature representation, and automation capability for end-to-end learning. In DL models, features can be automatically extracted for classification tasks without feature crafting algorithms by integrating autoencoders [Wan(2017), Mou(2017)]. 2D CNNs have been broadly used in remote sensing studies to extract spatial features from high-resolution images for object detection and image segmentation [Kampffmeyer(2016), Kampffmeyer(2017), Audebert(2018)]. In crop classification, 2D convolution in the spatial domain performed better than 1D convolution in the spectral-domain [Kussul(2017)]. These studies formed multiple convolutional layers to extract spatial and spectral features from remotely sensed imagery.








3 Study area and data



The study site near Carpi, Emilia-Romagna, situated in center-north part of Italy with central coordinates 44^{\circ}47^{\prime}01^{\prime\prime}N,10^{\circ}59^{\prime}37^{\prime\prime}E  was considered for LC& CC shown in Figure 1. The Emilia-Romagna region is one of the most fertile plains of Italy. An area almost 2640  km^{2}  was considered, which covers diverse crop land. The major crop fields in this region are Maize, Lucerne, Barley, Wheat, and Vineyards. The yearly averaged temperature and precipitation are  14^{\circ}C  and 843  mm  for this region. Most of the farmers practice sin
  - rev_ev_6ef11c5ecbe8da450cbd901c · wrk_dbc4c591c3078eb2b8ed9d89 · parsed_eda141fc83279a32728835c7 [16000, 24000): gle cropping in this area.




Table 1: Bands used in this study.





Bands used
	


Description
	


Central wavelength ( \mu m)
	


Resolution (m)
	






Band 2
	


Blue
	
0.49	
10	




Band 3
	


Green
	
0.56	
10	




Band 4
	


Red
	
0.665	
10	




Band 8
	


Near infrared
	
0.705	
10	




NDVI
	


(Band8-Band4)/ (Band8+Band4)
	


-
	
10	




 Refer to caption 
Figure 1: The study site is located in Carpi, region Emilia-Romagna is shown with the geo-coordinates (WGS84). RGB image composite derived from sentinel-2 imagery acquired in August-2015 is shown and the yellow marker showing geo-locations of ground truth land cover extracted from Land Use and Coverage Area frame Survey (LUCAS-2015).


To know about the spatial distribution of crops, we deeply studied Land Use Cover Area frame statistical Survey (LUCAS) and extracted all the information we need for ground truth data. LUCAS was carried out by Eurostat to be able to monitor the agriculture, climate change, biodiversity, forest, and water for almost all over the Europe [Kussul(2017)].




The technical reference document of LUCAS-2015 was used to prepare the ground truth data. Microdata that contains spatial information of crops and several land cover types along with the geo-coordinates for the considered region was imported in Quantum Geographic information system (QGIS) software, an Open-source software used for visualization, editing, analysis of geographical data. The selection of pixel was made manually by overlapping images and LUCAS data, so a proper amount of ground truth pixels were extracted for training and testing the algorithm. The sentinel-2 mission consists of twin polar-orbiting satellites launched by European Space Agency (ESA) in 2015 and can be used in various application areas such as land cover change detection, natural disaster monitoring, forest monitoring, and most importantly in agricultural monitoring and management
[Kussul(2017)].




Table 2: Sentinel-2 data acquisition.





Date
	


Doy
	


Sensing Orbit #
	


Cloud pixel percentage
	




7/4/2015	
185	


22-Descending
	
0	


8/3/2015	
215	


22-Descending
	
0.384	


9/2/2015	
245	


22-Descending
	
4.795	


9/12/2015	
255	


22-Descending
	
7.397	


10/22/2015	
295	


22-Descending
	
7.606	


2/19/2016	
50	


22-Descending
	
5.8	


3/20/2016	
80	


22-Descending
	
19.866	


4/29/2016	
120	


22-Descending
	
18.61	


6/18/2016	
170	


22-Descending
	
15.52	


7/18/2016	
200	


22-Descending
	
0	




 Refer to caption 
Figure 2: Few examples of zoomed in part of crop classes considered as ground truth. Shape files are used to extract pixels for reference data. 


It is equipped with multi-spectral optical sensors that capture 13 bands of different wavelengths. We used only high-resolution bands that have 10 meter/pixel resolution shown in Table 1. It also has high revisit time ( ten days at the equator and five days with twin satellites (Sentinel-2A, Sentinel-2B). It became more popular in remote sensing community due to fact that it possesses various key features such as, free access to data products available at ESA Sentinel Scientific Data Hub with reasonable spatial resolution (which is 10m for Red, Green, Blue and Near Infrared bands), high revisit time and reasonable spectral resolution among other available free data sources. In our study, we used ten multitemporal sentinel-2 images reported in Table. 2, which are well co-registered from July-2015 to July-2016 with close to zero cloud coverage. The initial image selection was performed based on the cloudy pixel contribution at the granule level. This pre-screening was followed by further visual inspection of scenes and resulted in a multi-temporal layer stack of ten images. Sentinel Application Platform (SNAP) v5.0 along with sen2core v 2.5.1 were used to apply radiometric and geometric corrections to acquire Bottom of Atmosphere (BOA) Level 2A images from Top of Atmosphere (TOA) Level 1C. Further details about geometric, radiometric correction algorithms used in sen2cor can be found in [Kaufman(1988)]. Bands with 10 meter/pixel along with the derived Normalized Difference Vegetation Index (NDVI) were used for experiments, as shown in Table 1.






4 Convolutional and recurrent neural networks for pixel-based crops classification



4.1 Formulation



A single multi-temporal, multi-spectral pixel can be represented as a two-dimensional matrix  X^{(i)}\in\mathbb{R}^{t*b}  where  t  and  b  are the number of time steps and spectral bands, respectively. Our goal is to compute from  X^{(i)}  a probability distribution  F(X^{(i)})  consisting of  K  probabilities, where  K  is equal to the number of classes. In order to achieve this objective, we propose a compact representation learning architecture composed of three main building blocks:


• 

Time correlation representations - this operation extracts temporal correlations from multi-spectral, temporal pixels  X^{(i)}  exploiting a sequence-to-sequence recurrent neural network based on Long Short-Term Memory (LSTM) cells. A final Time-Distributed layer is used to compress and maintain a sequence like structure, preserving the multidimensionality nature of the data. In this way, it is possible to take advantage of temporal and spectral correlations simultaneously.



 Refer to caption 
Figure 3: An overview of the Pixel R-CNN model used for classification. Given a multi-temporal, multi-spectral input pixel  X^{(i)} , the first layer of LSTM units extracts sequences of temporal patterns. A stack of convolutional layers hierarchically processes the temporal information.


• 

Temporal pattern extraction - this operation consists of a series of convolutional operations followed by rectifier activation functions that non linearly maps each elaborated temporal and spectral patterns onto high dimensional representations. So, RNN output temporal sequences are processed by a subsequent cascade of filters, which in a hierarchical fashion, extracts essential features for the successive stage.




• 

Multiclass classification - this final operation maps the feature space with a probability distribution  F(X^{(i)})  with  K  different probabilities, where  K , as previously stated, is equal to the number of classes.








The comprehensive pipeline of operations constitutes a lightweight, compact architecture able to non-linearly map multi-temporal information with its intrinsic nature, achieving results considerably better than previous state-of-the-art solutions. Human brain mental imagery studies [Mellet(1996)], where images are a form of internal neural representation, inspired the presented architecture. Moreover, the joint effort of RNN and CNN distributes the knowledge representation through the entire model, exploiting one of the most powerful characteristics of deep learning known as distributed learning. An overview of the overall model, dubbed Pixel R-CNN, is depicted in Fig. 3. Each pixel is extracted contemporary from all images taken at different time steps  t  with all its spectral bands  b . In this way, it is possible to create an instance  X^{(i)} , which can feed the first layer of the network. Firstly, the model extracts temporal representations from the input sample. Subsequently, these temporal features are further enriched by the convolutional layers that patterns in a hierarchical manner. The overall model act as a function  F(X^{(i)})  that map the input sample with its related probabilities  K . So, evaluating the probability distribution is possible to identify the class of belonging to the input sample.




It is worth to notice that this model is known as unrolled through time representation. Indeed, only after all time steps have been processed, the CNN is able to analyze and transform the temporal pattern. In the following subsections, we are going to describe in detail each individual block.




4.1.1 Time correlation representation



Nowadays, a popular strategy in time series data
  - rev_ev_0fd479d0e125fe8c382735e9 · wrk_dbc4c591c3078eb2b8ed9d89 · parsed_eda141fc83279a32728835c7 [24000, 32000):  analysis is the use of RNNs that have proven excellent results in many fields of the application over the years. Looking at the simplest possible RNN shown in Fig. 4, composed of just one layer, it looks very similar to a feedforward neural network, except it also has a connection going backward. Indeed, the layer is not only fed by an input vector  x^{(i)} , but it also receives  h^{(i)}  (cell state), which is equal to the output neuron itself,  y^{(i)} . So, at each time step  t , this recurrent layer receives an input 1-D array  x^{(i)}_{t}  as well as its own output from the previous time step,  y_{(t-1)}^{(i)} . In general, since the output of a recurrent neuron at time step  t  is a function of all inputs from previous time steps, it has, intuitively, a sort of memory that influences all successive outputs. In this example, it is straightforward to compute a cell’s output, as shown in Eq. 1.



 Refer to caption 
Figure 4: A recurrent layer and its unrolled through time representation. A multi-temporal, multi-spectral pixel  X^{(i)}  is made by a sequence of time steps,  x^{(i)}_{t} , that along the previous output  h^{(i)}  feed the next iteration of the network.





	
 y_{t}^{(i)}=\phi(x^{(i)}_{t}\cdot W_{x}+y^{(i)}_{(t-1)}\cdot W_{y}+b) 	
	
(1)	





where, in the context of this research,  x_{t}^{(i)}\in\mathbb{R}^{(1*b)}  is a single time step of a pixel with  n_{inputs}  equal to the number of spectral bands b.  y_{t}^{(i)}  and  y_{(t-1)}^{(i)}  are the output of the layer at time  t  and  {t-1} , respectively,  W_{x}  and  W_{y}  are the weights matrices. It is important to point out that  y_{t}  as  x_{t}^{(i)}  are vectors and they can have an arbitrary number of elements, but the representation Fig. 4 does not change. Simply, all neurons are hidden in the depth dimension.
Unfortunately, the basic cell just described suffer from major limitations, but most of all are the fact that, during training, the gradient of the loss function gradually fades away. For this reason, for the time correlation representation, we adopted a more elaborated cell known as peephole LSTM unit, see Fig. 5. That is an improved variation of the concept proposed in 1997 by Sepp Hochreiter and Jurgen Schmidhuber [Sutskever(2000)]. The key idea is that the network can learn what to store in a long-term state,  c_{(t)}  what to throw away and what to use for the current state  h_{(t)}  and  y_{(t)}  that, as for the basic unit, are equal. That is performed with simple element-wise multiplications working as  "valves"  for the fluxes of information. Those elements,  V_{1} ,  V_{2}  and  V_{3}  are controlled by fully connected (FC) layers that have as input the current input state  x_{(t)}  and the previous short-term memory term  h_{(t-1)} . Moreover, for the peephole LSTM cell, the previous long-term state  c_{(t-1)}  is added as an input to the FC of the forgot gate, V_{1} , and the input gate,  V_{2} . Finally, the current long-term state  c_{t}  is added as an input to the FC of the output gate. All "gates controllers" have sigmoid as activation functions (green boxes) instead of tanh ones to process the signals themselves (red boxes). So, to summarize, a peephole LSTM block has three signals as input and output; two are the standard input state  x_{(t)}  and cell output  y_{(t)} . Instead,  c  and  h  are the long and short-term state, respectively, that the unit, utilizing its internal controllers and valves, can feed with useful information. Formally, as for the basic cell seen before, Eq (2). Eq (7). summarizes how to compute the cell’s long-term state, its short-term state, and its output at each time step for a single instance.



 Refer to caption 
Figure 5: LSTM with peephole connections. A time step  t  of a multi-spectral pixel  x^{(i)}_{t}  is processed by the memory cell which decides what to add and forgot in the long-term state  c_{(t)}  and what discard for the present state  y_{t}^{(i)} .





	
 i_{(t)}=\sigma(W^{T}_{ci}\cdot c_{(t-1)}+W^{T}_{hi}\cdot h_{(t-1)}+W^{T}_{xi}\cdot x^{(i)}_{(t)}+b_{i}) 	
	
(2)	





	
 f_{(t)}=\sigma(W^{T}_{cf}\cdot c_{(t-1)}+W^{T}_{hf}\cdot h_{(t-1)}+W^{T}_{xf}\cdot x^{(i)}_{(t)}+b_{f}) 	
	
(3)	





	
 o_{(t)}=\sigma(W^{T}_{co}\cdot c_{(t)}+W^{T}_{ho}\cdot h_{(t-1)}+W^{T}_{xo}\cdot x^{(i)}_{(t)}+b_{o}) 	
	
(4)	





	
 g_{(t)}=\tanh(W^{T}_{hg}\cdot h_{(t-1)}+W^{T}_{xg}\cdot x^{(i)}_{(t)}+b_{g}) 	
	
(5)	





	
 c_{(t)}=f_{(t)}\otimes c_{(t-1)}+i_{(t)}\otimes g_{(t)} 	
	
(6)	





	
 y_{(t)}=h_{(t)}=o_{(t)}\otimes\tanh(c_{(t)}) 	
	
(7)	





In conclusion, multi-temporal, multi-spectral pixel  X^{(i)}  is processed by a first layer of LSTM peephole cells obtaining a cumulative output  Y_{(lstm)}^{(i)} . Finally, a TimeDistributedDense layer is applied which executes simply a Dense function across every output over time, using the same set of weights, preserving the multidimensional nature of the processed data Eq.(8). In Fig. 6 is presented a graphical representation of the first layer of the network. LSTM cells extract temporal representations from input samples  X^{(i)}  with  x_{t}^{(i)}\in\mathbb{R}^{(1*b)}  as columns. The output matrix  Y_{(lstm)}^{(i)}  feeds the subsequent TimeDistributedDense layer.




	
 F_{timeD}(F_{lstm}(X^{(i)}))=(W\cdot Y_{(lstm)}^{(i)}+B) 	
	
(8)	




 Refer to caption 
Figure 6: Pixel R-CNN first layer for time correlations extraction. Peephole LSTM cells extracts temporal representations from input instances  X^{(i)}\in\mathbb{R}^{t*b} . The output matrix  Y^{(i)}_{(lstm)}  feeds a TimeDistributedDense layer, that preserves the multidimensional nature of the processed data extracting multi-spectral patterns.




4.1.2 Temporal patterns extraction



The first set of layers extract a 2-dimensional tensor  Y_{(timeD)}^{(i)}  for each instance. In the second operation, after a simple reshaping operation in order to increase the dimensionality of the input tensor from two to three and beeing able to apply the following operations, we map each of these 3-dimensional array  \textbf{Y}^{(i)}_{(reshape)}  into an higher dimensional space. That is accomplished by two convolutional operations, built on top of each other, that hierarchically apply learned filters, extracting gradually more abstract representations. More formally, the temporal patterns extraction is expressed, for example, for the first convolutional layer, as an operation  F_{conv1} 




	
 F_{conv1}(F_{timeD}(F_{lstm}(X^{(i)})))=\max(0,W_{1}\ast\textbf{Y}_{(reshape)}^{(i)}+B_{1}) 	
	
(9)	


where  W_{1}  and  B_{1}  represent filters and biases, respectively, and ’ \ast ’ is the convolutional operation.  W_{1} , contains  n_{1}  filters with kernel dimension  f_{1}  x  f_{1}  x  c , where  f_{1}  is the spatial size of a filter and  c  is the number of input channels. As common for CNN, rectified linear unit (ReLU), max(0,x), has been chosen as activation function for both layers units. In Fig. 7 is depicted a graphical scheme of this section of the model. So, summarizing, output matrix  Y_{(timeD)}^{(i)}  of the TimeDistributedDense layer, after adding an extra dimension, feeds a stack of two convolutional networks that progressively reduce the first two dimensions, gradually extracting higher level representations and generating high dimensional arrays. Moreover, being the  n_{1}  and  n_{2}  filters shared across all units, the same operation carried out with a similarly-sized dense fully connected layers would require a much greater number of parameters and computational power. Instead, the synergy of RNN and CNN opens the possibility to elaborate the overall temporal canvas in an optimize and efficient way.




Figure 7: Pixel R-CNN convolutional layers. Firstly, output from TimeDistributedDense layer  Y_{(timeD)}^{(i)}  is reshaped in a 3-dimensional tensor  \textbf{Y}^{(i)}_{(reshape)}  and then it feeds a stack of two convolutional layers that progressively reduce the first two dimensions, gradually extractin
  - rev_ev_d5e77a3b384c694eefa9c0ea · wrk_dbc4c591c3078eb2b8ed9d89 · parsed_eda141fc83279a32728835c7 [32000, 40000): g higher level represenetations.




4.1.3 Multiclass classification



In the last stage of the network, the extracted feature tensor  \textbf{Y}_{(conv2)}^{(i)} , after removing the extra dimensions with a simple flatten operation, is mapped to a probability distribution consisting of  K  probabilities, where  K  is equal to the number of classes.
This is achieved by a weighted sum followed by a softmax activation function:




	
 \hat{p}_{k}=\sigma(s(x))_{k}=\frac{\exp{s_{k}(x)}}{\sum_{j=1}^{K}\exp{s_{j}(x)}}for\ j=1..,K 	
	
(10)	


where  s(x) =  W^{T} . y_{(flatten-conv2)}^{(i)}  +  B  is a vector containing the scores of each class for the input vector  y_{(flatten-conv2)}^{(i)} , that after the flatten operaton is a 1-dimensional array. Weights W and bias B are learned, during the training process, in such a way to classify arrays of the high dimensional space into the K different classes. So,  \hat{p}_{k}  is the estimated probability that the extracted feature vector  y_{(flatten-conv2)}^{(i)}  belongs to class k given the scores of each class for that instance.








4.2 Training



Learning the overall mapping function F requires the estimation of all network parameters  \Theta  of the three different model parts. This is simply achieved through minimizing the loss between each pixel class prediction  F(X^{(i)})  and the corresponding ground truth  y^{(i)}  with a supervised learning strategy. So, given a data set with  n  pixel samples  \left\{X_{i}\right\} and the respective true classes set \left\{y_{i}\right\} , we use categorical cross-entropy as the loss function:




	
 J(\Theta)=-1/n\sum_{i=1}^{n}\sum_{k=1}^{K}y_{k}^{(i)}\log(\hat{p}_{k}^{(i)}) 	
	
(11)	


where  y_{k}^{(i)}  cancels all classes loss except for the true one. Equation (11). is minimized using AMSGrad optimizer [Reddi(2019)], an adaptive learning rate method which modifies the basic ADAM optimizer [Kingma(2019)] algorithm. The overall algorithm update rule without the debiasing step is:







	
 m_{t}=\beta_{1}m_{t-1}+(1-\beta_{1})g_{t} 	
	
(12)	





	
 v_{t}=\beta_{2}v_{t-1}+(1-\beta_{2})g_{t}^{2} 	
	
(13)	





	
 \hat{v}_{t}=\max(\hat{v}_{t-1},v_{t}) 	
	
(14)	





	
 \theta_{t+1}=\theta_{t}-\frac{\eta}{\sqrt{\hat{v}_{t}+\epsilon}}m_{t} 	
	
(15)	


Equation (12). and Eq. (13). are the exponential decay of the gradient and gradient squared, respectively. Instead, with the Eq. (14)., keeping a higher  v_{t}  term results in a much lower learning rate,  \eta  , fixing the exponential moving average and preventing to converge to a sub-optimal point of the cost function. Moreover, we use a technique known as cosine aneling in order to cyclically vary the learning rate value between certain boundary values [Smith(2017)]. This value can be obtained with a preliminary training procedure, linearly increasing the learning rate while observing the value of the loss function. Finally, we employ, as only regularization methodology, "Dropout" [Srivastava(2014)] in the time representation stage, inserted between the LSTM and Time-Distributed layer. This simple tweak allows training a more robust and resilient to noise temporal patterns extraction stage. Indeed, forcing CNN to work without relying on certain temporal activations can greatly improve the abstraction of the generated representations distributing the knowledge across all available units.








5 Experimental Results and discussion



We first processed raw data in order to create a set of n pixel samples  \mathbb{X}  = \{\textbf{X}_{i}\}  with the related ground truth labels  \mathbb{Y} = \{y_{i}\} .
Then, in order to have a visual inspection of the data set, principal component analysis (PCA), one of the most popular dimensionality reduction algorithms, have been applied to project the training set onto a lower tri-dimensional hyperplane. Finally, quantitative and qualitative results are discussed with a detail description of the architecture settings.




5.1 Training data



Sample pixels require to be extracted from the raw data and then reordered in order to feed the devised architecture. Indeed, the first RNN stage requires data points to be collected in slices of time series.



 Refer to caption 
Figure 8: Overview of the tensor  \textbf{X}\in\mathbb{R}^{i\times t\times b}  generation. The first dimension  i  represents the collected instances  X^{(i)} , the second  t  the different time steps, and finally the last one  b  the five spectral bands, red, green, blue, near-infrared and NDVI. On the top, labeled pixels are extracted simultaneously, from all-time steps and bands starting from the raw satellite images. Then,  X_{i,j,k}  are reshaped in order to set up the  X^{(i)}=\textbf{X}_{i,:,:}  of the data set tensor X.


So, we separated labeled pixels from raw data, and we divided them in chunks of data, forming a tri-dimensional tensor  \textbf{X}\in\mathbb{R}^{i\times t\times b}  for the successive pre-processing pipeline. In Fig. 8, a visual representation of the data set tensor X generation, where fixing the first dimension Xi,:,: there are the individual pixel samples  X^{(i)}  with  t=9  time steps and  b=5  spectral bands. It is worth to notice that the number of time steps and bands are completely an arbitrary choice dictated by the raw data availability.




Table 3: Land cover types contribution in the reference data.





Class
	


Pixels
	


Percentage
	






Tomatoes
	
3020	
3.20%	




Artificials
	
9343	
10.14%	




Trees
	
7384	
8.01%	




Rye
	
4382	
4.75%	




Wheat
	
12826	
13.92%	




Soya
	
5836	
6.33%	




Apple
	
849	
0.92%	




Peer
	
495	
0.53%	




Temp Grass
	
1744	
1.89%	




Water
	
2451	
2.66%	




Lucerne
	
17942	
19.47%	




Drum Wheat
	
1188	
1.28%	




Vineyard
	
6110	
6.63%	




Barley
	
2549	
2.76%	




Maize
	
15997	
17.37%	




Total
	
92116	
100%	





Subsequently, we adopted a simple pipeline of two steps to pre-process the data. Stratified sampling has been applied in order to divide the data set tensor X, with shape (92116, 9, 5), in a training and test set. Due to the natural unbalanced number of instances per class present in the data set Table. 3, this is an important step in order to preserve the same percentage in the two sets. After selecting a split percentage for the training of 60%, we obtained two tensors Xtrain and Xtest with shape (55270, 9, 5) and (36846, 9, 5), respectively. Secondly, as common practice, in order to facilitate the training, we adopted standard scaling,  (x-\mu)/\sigma , to normalize the two sets of data points.



 Refer to caption 
Figure 9: Visual representation of the data points projected in the tri-dimensional space using PCA. The three principal components took into account preserve 64.5% of the original data set variance.




5.2 Dataset Visualization



In order to explore and visualize the generated set of points, we exploit Principle Component Analysis (PCA), reducing the high dimensionality of the data set. For this operation, we considered the components t and b as features of our data points. So, applying Singular Value Decomposition (SVD) and then selecting the first three principal components,  W_{d}=(c_{1},c_{2},c_{3}) , it was possible to plot the different classes in a tri-dimensional space, having a visual representation of the projected data points.
In Fig. 9 the projected data points are plotted in tri-dimensional space. Except for water bodies, it is worth to point out how much intra-class variance is present. Indeed, most of the classes lay on more than one hyperplane, demonstrating the difficulty of the task and the studied data set. Finally, it was possible to analyze the explained variance ratio varying the number of dimensions. From Fig. 10, it is worth to notice that approaching higher components, the explained variance trend stops growing fast. So, that can be considered as the intrinsic dimensionality of the data set. Due to this fact, it is reasonable to assume that reducing the number of time st
  - rev_ev_6e812258a604809574e5d7bf · wrk_dbc4c591c3078eb2b8ed9d89 · parsed_eda141fc83279a32728835c7 [40000, 48000): eps would not significantly affect the overall results.



 Refer to caption 
Figure 10: Pareto Chart of the explained variance as a function of the number of components.




5.3 Experimental settings



In this section, we examine the settings of the final network architecture. The basic Pixel R-CNN model, shown in Fig. 3, is the result of a careful design aimed at obtaining the best performance in terms of accuracy and computational cost. Indeed, the final model is a lightweight model with 30,936 trainable parameters (less than 1 MB), fast and more accurate than the existing state-of-the-art solutions. With the suggested approach, we employed only an RNN layer with 32 output units for each peephole LSTM cell randomly turned off, with a probability  p  = 0.2, by a Dropout regularization operation. For all experiments, peephole LSTM has shown an improvement in overall accuracy around 0.8% over standard LSTM cells. Then, Time Distributed Dense transforms  Y_{(lstm)}^{(i)}  in a 9x9 square matrix that feed a stack of two CNN layers with a number of features  n_{1}  = 16 and  n_{2}  = 32, respectively. The first layer as a filter size of  f_{1} =3 and the second one  f_{2}  = 7 producing a one-dimensional output array. Finally, a fully connected layer with SoftMax activation function maps  Y_{(conv2)}^{(i)}  to the probability of the  K=15  different classes. Except for the final layer, we adopted ReLU as activation functions. In order to find the best training hyperparameters for the optimizer, we used 10% of the training set to perform a random search evaluation, with few epochs, in order to select the most promising parameters. Then, after this first preliminary phase, the analysis has been focused only on the most promising hyperparameters value, fine-tuning them with a grid search strategy.




So, for the AMSGrad optimizer we set  \beta_{1}=0.86 ,  \beta_{2}=0.98  and  \epsilon=10^{-9} . Finally, as previously introduced, with a preliminary procedure, we linearly increased the learning rate of  \eta  while observing the value of the loss function in order to estimate the initial value of this important hyperparameter. In conclusion, we fed our model with more than 62000 samples for 150 epochs with a batch size of 128 while cyclically varying the learning rate value with a cosine aneling strategy. All tests have been carried out with the TensorFlow framework on a workstation with 64 GB RAM, Intel Core i7-9700K CPU, and an Nvidia 2080 Ti GPU.






5.4 Classification



Performance of the classifier was evaluated by user’s
accuracy (UA), producer’s accuracy (PA), overall accuracy (OA), and the kappa coefficient (K) shown in the confusion matrix see Table. 4, which is the most common metric that has been used for classification tasks [Kussul(2016), Congalton(1991), Conrad(2014), Skakun(2015)]. Overall accuracy indicates the overall performance of our proposed Pixel R-CNN architecture by calculating a ratio between the correctly classified total number of pixels and total ground truth pixels for all classes. The diagonal elements of the matrix represent the pixels that were classified correctly for each class. Individual class accuracy was calculated by dividing the number of correctly classified pixels in each category by the total number of pixels in the corresponding row called User’s accuracy, and columns called Producer’s accuracy. PA indicates the probability that a certain crop type on the ground is classified as such.



 Refer to caption 
Figure 11: (a). Final classified map using Pixel R-CNN, (b). zoomed in region of the classified map, and (c). Raw Sentinel-2 RGB composite of the zoomed region.


UA represents the probability that a pixel classified in a given class belongs to that class. Our proposed pixel-based Pixel R-CNN method achieved OA=96.5% and Kappa=0.914 with 15 number of classes for a diverse large scale area, which exhibits significant improvement as compared to other mainstream methods.
Water bodies and trees stand highest in terms of UA with 99.1% and 99.3%, respectively. That is mainly due to intra-class variability and the minor change of NIR band reflectance over the time, which was easily learned by our Pixel R-CNN. Most of the classes, including the major types of crops such as Maize, Wheat, Lucerne, Vineyard, Soya, Rye, and Barley, were classified with more than 95% UA. Grassland being the worst class, which was classified with the PA = 65% and UA = 63%. The major confusion of grassland class was with Lucerne and Vineyard. It is worth mentioning that, Artificial class, which belongs to roads, buildings, urban areas, represents mixed nature of pixel reflectances, was accurately detected with UA = 97% and PA=99%.




Table 4: Obtained confusion matrix.







Ground Truth

Classified Classes







Total



PA





TM



AR



TR



RY



WH



SY



AP



PR



GL



WT



LN



DW



VY



BL



MZ






Tomatoes (TM)

1096
0
0
0
4
11
0
0
0
0
0
0
0
0
0
1111
98%



Artificial (AR)

0
3752
8
1
2
0
2
1
9
9
12
2
6
0
4
3808
99%



Trees (TR)

0
31
2967
1
0
0
0
3
10
0
17
0
2
0
0
3031
98%



Rye (RY)

0
1
0
1960
25
0
0
0
0
0
0
0
0
5
0
1991
98%



Wheat (WH)

38
7
0
221
4981
6
0
0
10
0
14
1
2
38
42
5360
93%



Soya (SY)

3
0
0
0
3
1226
0
0
0
0
11
0
3
0
41
1287
95%



Apple (AP)

0
0
0
0
0
0
142
0
0
0
2
0
21
0
0
165
86%



Peer (PR)

0
0
11
0
0
0
27
124
0
0
0
0
6
0
0
168
73%



Grassland (GL)

0
39
3
7
0
1
0
0
239
0
72
0
3
0
4
368
65%



Water (WT)

0
0
0
0
0
0
0
0
0
906
0
0
0
0
0
906
100%



Lucerne (LN)

0
0
0
2
0
2
0
0
48
0
7250
0
26
0
10
7338
98%



Durum.Wheat (W)

0
4
0
0
0
0
0
0
2
0
0
322
0
0
0
328
98%



Vineyard (VY)

11
7
4
4
11
1
50
1
21
0
93
0
2139
0
7
2349
91%



Barley (BL)

0
1
0
2
24
0
0
0
1
0
1
0
0
817
0
846
96%



Maize (MZ)

17
14
0
0
10
24
0
3
10
0
16
1
6
0
7689
7790
99%



Total

1165
3856
2993
2198
5060
1271
221
132
350
915
7488
326
2214
860
7797





UA

94%
97%
99%
89%
98%
96%
64%
93%
68%
99%
96%
99%
96%
95%
98%







Table 5: An overview and performance of recent studies.







Study



Details







Sensor



Features



Classifier



Accuracy



Classes




Our



Sentinel-2



BOA Reflectances



Pixel R-CNN

96.50%
15



Rußwurm and Körner[Lawrence(2018)], 2018



Sentinel-2



TOA Reflectances



Recurrent Encoders

90%
17



Skakun et al. [Skakun(2015)], 2016



Radarsat-2 + Landsat-8



Optical+SAR



NN and MLPs

90%
11



Conrad et al. [Conrad(2014)], 2014



RapidEye



Vegetation Indices



RF and OBIA

86%
9



Vuolo et al. [Vuolo(2018)], 2018



Sentinel-2



Optical



RF



91-95%

9



Hao et al. [Hao(2015)], 2015



MODIS



Stat + phenological



RF

89%
6



J.M. Pena-Barragán [Peña(2011)], 2011



ASTER



Vegetation Indices



OBIA+DT

79%
13





For class Apple, obtained PA was 86% while UA = 68%, which shows that 86% of the ground truth pixels were identified as Apple, but only 68% of the pixels classified as Apple in the classification were actually belonged to class Apple. Some Pixels (see Table. 4 ) belongs to Peer and Vineyard were mistakenly classified as Apple.
The final classified map is shown in Fig. 11 with the example of the zoomed part and actual RGB image. To the best of our knowledge, a multi-temporal benchmark dataset is not available to compare classification approaches on equal footings. There are some data sets available online for crop classification without having ground truth of other land cover types such as Trees, Artificial land (build ups), Water bodies, Grassland. Therefore it is difficult to compare classification approaches on equal footings. Indeed, a direct quantitative comparison of the classification performed in these studies is difficult due to various dependencies such as the number of evaluated ground truth samples, the extent of the considered study area, and the number of classes to be evaluated. Nonetheless, we provided an overview of recent studies and their performances of the study domain by their applied approaches, the number of cons
  - rev_ev_75a3eb23e1aba598e97e0a9e · wrk_29bdd46c02cba1a1a4af6fec · abs_fb0206adb08c723c70269ffd [0, 1914): Land cover classification in remote sensing is often faced with the challenge of limited ground truth. Incorporating historical information has the potential to significantly lower the expensive cost associated with collecting ground truth and, more importantly, enable early- and in-season mapping that is helpful to many pre-harvest decisions. In this study, we propose a new approach that can effectively transfer knowledge about the topology (i.e. relative position) of different crop types in the spectral feature space (e.g. the histogram of SWIR1 vs RDEG1 bands) to generate labels, thereby support crop classification in a different year. Importantly, our approach does not attempt to transfer classification decision boundaries that are susceptible to inter-annual variations of weather and management, but relies on the more robust and shift-invariant topology information. We tested this approach for mapping corn/soybeans in the US Midwest and paddy rice/corn/soybeans in Northeast China using Landsat-8 and Sentinel-2 data. Results show that our approach automatically generates high-quality labels for crops in the target year immediately after each image becomes available. Based on these generated labels from our approach, the subsequent crop type mapping using a random forest classifier reach the F1 score as high as 0.887 for corn as early as the silking stage and 0.851 for soybean as early as the flowering stage and the overall accuracy of 0.873 in Iowa. In Northeast China, F1 scores of paddy rice, corn and soybeans and the overall accuracy can exceed 0.85 two and half months ahead of harvest. Overall, these results highlight unique advantages of our approach in transferring historical knowledge and maximizing the timeliness of crop maps. Our approach supports a general paradigm shift towards learning transferrable and generalizable knowledge to facilitate land cover classification.
  - rev_ev_c345cba32d29f0f792240878 · wrk_23c23484ad2152d68dda2a77 · abs_3e4e7c6401734350a2240e57 [0, 1680): Accurate land cover mapping in riverine environments is essential for effective river management, ecological understanding, and geomorphic change monitoring. This study explores the use of Point Transformer v2 (PTv2), an advanced deep neural network architecture designed for point cloud data, for land cover mapping through semantic segmentation of multispectral LiDAR data in real-world riverine environments. We utilize the geometric and spectral information from the 3-channel LiDAR point cloud to map land cover classes, including sand, gravel, low vegetation, high vegetation, forest floor, and water. The PTv2 model was trained and evaluated on point cloud data from the Oulanka river in northern Finland using both geometry and spectral features. To improve the model's generalization in new riverine environments, we additionally investigate multi-dataset training that adds sparsely annotated data from an additional river dataset. Results demonstrated that using the full-feature configuration resulted in performance with a mean Intersection over Union (mIoU) of 0.950, significantly outperforming the geometry baseline. Other ablation studies revealed that intensity and reflectance features were the key for accurate land cover mapping. The multi-dataset training experiment showed improved generalization performance, suggesting potential for developing more robust models despite limited high-quality annotated data. Our work demonstrates the potential of applying transformer-based architectures to multispectral point clouds in riverine environments. The approach offers new capabilities for monitoring sediment transport and other river management applications.
  - rev_ev_356dbf84df6e432f3b5bb810 · wrk_2a9f9843c4977038b64fde29 · parsed_54c8b31bedc637f8207162d5 [0, 8000): 
Multi-modal land cover mapping of remote sensing images using pyramid attention and gated fusion networks



Qinghui Liua,b , Michael Kampffmeyerb,a, Robert Jenssenb,a and Arnt-Børre Salberga
††thanks: CONTACT Qinghui Liu. Email: samleoqh@gmail.com††thanks: All the authors are associated with the Centre for Research-based Innovation Visual Intelligence: http://visual-intelligence.no, funded by the Research Council of Norway and consortium partners. RJ, MK and QL are with the UiT Machine Learning Group: http://machine-learning.uit.no.


Abstract

    
Multi-modality data is becoming readily available in remote sensing (RS) and can provide complementary information about the Earth’s surface. Effective fusion of multi-modal information is thus important for various applications in RS, but also very challenging due to large domain differences, noise, and redundancies.
There is a lack of effective and scalable fusion techniques for bridging multiple modality encoders and fully exploiting complementary information. To this end, we propose a new multi-modality network (MultiModNet) for land cover mapping of multi-modal remote sensing data based on a novel pyramid attention fusion (PAF) module and a gated fusion unit (GFU). The PAF module is designed to efficiently obtain rich fine-grained contextual representations from each modality with a built-in cross-level and cross-view attention fusion mechanism, and the GFU module utilizes a novel gating mechanism for early merging of features, thereby diminishing hidden redundancies and noise. This enables supplementary modalities to effectively extract the most valuable and complementary information for late feature fusion. Extensive experiments on two representative RS benchmark datasets demonstrate the effectiveness, robustness, and superiority of the MultiModNet for multi-modal land cover classification.

  


keywords

Multiple modalities, Pyramid attention, Gated fusion, Multi-modal segmentation, Remote sensing


††affiliation: aNorwegian Computing Center, Dept. SAMBA, P.O. Box 114 Blindern, NO-0314 Oslo, Norway; bUiT Machine Learning Group, Department of Physics and Technology, UiT the Arctic University of Norway, Tromsø, Norway

1 Introduction



Automatic mapping of land cover using remote sensing (RS) data is of great importance for a wide range of earth observation applications since it provides a fast and cost-effective solution for analyzing large areas  (Salberg 2011; Audebert, Le Saux, and Lefèvre 2016). This includes applications like urban planning (Noor, Abdullah, and Hashim 2018), precision agriculture (Chiu et al. 2020a; Liu et al. 2020b), and disaster management (Salberg, Rudjord, and Solberg 2014; Bello and Aina 2014; Fan et al. 2021), to name a few. In the past few years, the emergence of deep learning and convolutional neural networks (CNNs) has led to significant improvements for land cover mapping in RS (Maggiori et al. 2017; Audebert, Le Saux, and Lefèvre 2018; Pashaei et al. 2020; Liu et al. 2020). Many existing deep learning approaches, however, only use unimodal remote sensing images, e.g., the standard three-channel data such as RGB or IRRG (NIR-Red-Green) images. Multi-modality data is becoming readily available and increasingly essential in remote sensing.
This raises open challenges such as ”what,” ”how,” and ”where” to effectively fuse multi-modal data (Hong et al. 2020) in order to develop joint representations of multiple modalities for enhancing land cover mapping performance.




Remote sensing imagery is often characterized by complex data properties in the form of heterogeneity and class imbalance, as well as overlapping class-conditional distributions that bring severe challenges for generating land cover maps or detecting and localizing objects, producing a high degree of uncertainty in obtained results. As shown in Fig. 1, mismapped or mislabeled results appear in the unimodal case for objects with similar color and texture, e.g., the roof of buildings vs. surfaces, and, the trees vs. low vegetation in Vaihingen dataset. On the other hand, our proposed multi-modal learning-based method alleviates these problems.



 Refer to caption 
Figure 1: Mismapped or mislabeled examples in the Vaihingen dataset. (a) the IRRG images, (b) the labels, (c) the mapping results from a unimodal (only IRRG) model, and (d) the mapping results from our multi-modal (IRRG + DSM) model.


In order to improve the performance of semantic mapping that can be obtained from a single modality (e.g., RGB or IRRG), additional modalities, either from the same sensor (e.g. multi-spectral or hyperspectral images) or from a different one (e.g., LiDAR point cloud data or SAR) are increasingly used for land cover mapping (Hazirbas et al. 2016; Xu et al. 2017; Audebert, Le Saux, and Lefèvre 2018). Examples include Synthetic Aperture Radar (SAR) images (Hong et al. 2020; Li et al. 2020), hyperspectral imagery (HSI) (Xu et al. 2017; Audebert, Le Saux, and Lefèvre 2019) and Digital Surface Models (DSM) (Hazirbas et al. 2016; Audebert, Le Saux, and Lefèvre 2018). Multi-modal data has been proven to provide rich complementary information to deal with complex scenes as different imaging technologies in RS are capable of capturing a variety of properties from the earth’s surface, such as height information, spectral radiance, and reflectance (Gómez-Chova et al. 2015).




One of the main challenges in the utilization of multi-modal data is how to effectively extract and fuse multi-modal features. Although deep learning-based methods can automatically learn representative features, multi-modal inputs and features often provide unequal, redundant, or even contradictory information. Current multi-modal models tend to extract features independently using two separate encoders, combining feature maps indiscriminately at early and/or late layers via concatenation or summation (Couprie et al. 2013; Audebert, Le Saux, and Lefèvre 2018). We argue that this design leads to both inaccurate and computationally inefficient models. In particular, it brings high sensitivity to missing or noisy data (Audebert, Le Saux, and Lefèvre 2018), which has a significant negative influence on overall model performance when dealing with missing or noisy modality scenarios (Kampffmeyer, Salberg, and Jenssen 2018). Another challenge of pixel-wise classification of multi-modal images is the increased model size and computational burden (Marmanis et al. 2016; Audebert, Le Saux, and Lefèvre 2018) that also limit the application in most scenarios with real-time requirements. Hence, the effective and efficient fusion of multi-modal information is still an open research direction and also needs to be further optimized for scalability and real-time consideration for real-world applications.




Recently, the usage of attention mechanisms and graph-based approaches has led to promising performance and computational efficiency gains on a range of different computer vision tasks (Mou and Zhu 2019; Fu et al. 2019; Liu et al. 2020b).
These works, typically use these mechanisms to emphasize salient features and suppress irrelevant signals in unimodal settings. Further, they tend to ignore multi-scale information by only leveraging same-dimensional representations of the same scale (e.g., typically low-spatial-resolution feature spaces) in order to alleviate the computational cost. To facilitate an efficient multi-scale (pyramid) attention feature extraction from each modality, we propose a pyramid attention fusion (PAF) module for extracting multiple hierarchical-scale representations. By using a novel gated fusion unit (GFU) to blend complementary features between multi-modal encoders,
we introduce a lightweight multi-modal segmentation network (MultiModNet). For more details, please refer to Section 3.




Our experiments demonstrate that the network achieves robust and accurate results on the representative ISPRS Semantic Labeling Contest Vaihingen dat
  - rev_ev_5333a9bd01b3219d87c1d83b · wrk_2a9f9843c4977038b64fde29 · parsed_54c8b31bedc637f8207162d5 [8000, 16000): aset (Rottensteiner et al. 2012) and the Agriculture-Vision challenge dataset (Chiu et al. 2020b). The main contributions of this paper are as follows:


1. 

We present a novel pyramid attention and gated fusion mechanism for multi-modality data that builds on our proposed gated fusion unit (GFU) and our pyramid attention fusion (PAF) module. It facilitates interactions between the encoders of each modality to effectively combine the extracted features from multiple modalities and weaken the influence of noise and redundancies among the multi-modal data.




2. 

The proposed PAF module is a lightweight network with a built-in cross-hierarchical-scale and cross-view attention fusion mechanism that can obtain rich and robust contextual representations. It can be used as a stand-alone decoder for a unimodal model to improve segmentation performance, or as a vital fusion mechanism to merge several modalities when combined with our gated fusion unit.




3. 

Built upon the PAF and GFU modules, our end-to-end multi-modal segmentation model (MultiModNet) achieves state-of-the-art performance and outperforms the baselines on two representative remote sensing datasets with considerably fewer parameters and at a lower computational cost. We also validate the effectiveness and flexibility of our framework through extensive ablation studies.








The paper is structured as follows. Section 2 provides an overview of the related work. In Section 3, we present the methodology in detail. Experimental procedure and evaluation of the proposed method is performed in Section 4. Section 5 further discusses and evaluates our method via ablation studies. Finally, we draw conclusions and outline future research directions in Section 6.






2 Related work



The state-of-the-art deep learning-based segmentation models are mostly inspired by the idea of fully convolutional networks (FCNs) (Long, Shelhamer, and Darrell 2015). FCN models generally consist of an encoder-decoder architecture in which all layers are based on convolutions (and upsampling/downsampling operations). However, vanilla FCNs tend to cause a loss of spatial information due to the presence of pooling layers that reduce the resolution of feature maps by sacrificing the positional information of objects. The UNet (Ronneberger, Fischer, and Brox 2015) extends the FCN by introducing symmetric skip connections (i.e., concatenations) between the encoder and decoder modules to maintain spatial information. The precise spatial information can be gradually recovered in the decoder module by combining multiple skipped connections with upsampling or de-convolution layers. Since then, the encoder-decoder architecture has been widely extended in recent works including, among others, pyramid scene parsing network (PSPNet) (Zhao et al. 2017), SegNet (Badrinarayanan, Kendall, and Cipolla 2017), DeepLabV3+ (Chen et al. 2018), Dual attention network (Fu et al. 2019), and HRNet-OCR (Yuan, Chen, and Wang 2020).




The FCN-based or UNet-based encoder-decoder architectures have also been widely adopted and applied to the ISPRS Semantic Labeling Contest (Paisitkriangkrai et al. 2015; Kampffmeyer, Salberg, and Jenssen 2016; Sherrah 2016; Lin et al. 2016; Marmanis et al. 2016; Audebert, Le Saux, and Lefèvre 2016; Audebert, Le Saux, and Lefèvre 2017; Wang et al. 2017; Kampffmeyer, Salberg, and Jenssen 2018; Liu et al. 2020), and the Agriculture-Vision benchmark dataset for automatic mapping of land pattern types  (Chiu et al. 2020b; Liu et al. 2020b; Chiu et al. 2020a). In general, these architectures differ from each other in how they capture rich and global contextual information at multiple scales. For instance, the stacked UNet architecture is proposed by Ghosh et al. (2018) for land cover segmentation in remote sensing imagery, which merges high-resolution details and long range contextual information captured at low-resolution to generate segmentation maps. Further, Liu et al. (2020) introduced a dense dilated convolutions merging (DDCM) network that sequentially stacked the output of each layer with its input features before feeding it to the next layer to capture global and multi-scale contextual features.




Despite the aforementioned impressive progress on unimodal deep learning, deep learning has also been exploited for multi-modal data processing to obtain finer representations of different modalities. From the perspective of multi-modal fusion in remote sensing, a multi-modal deep learning model normally involves concatenation of extracted features from unimodal networks (e.g., a backbone network) and then learning a joint representation for classification or segmentation. A representative work proposed by Audebert, Le Saux, and Lefèvre (2018) investigated two fusion strategies, namely early and late fusion methods based on the FuseNet framework, using SegNet or ResNet to classify multi-modal remote sensing data (such as LiDAR and multispectral images). Specifically, one CNN-based encoder (e.g, VGG or ResNet) is used to extract the features from RGB or IRRG images while another encoder is exploited to extract the features from LiDAR data and other bands (e.g NDVI). Note that the LiDAR data has been rasterized in the image domain as a digital surface model (DSM) with normalization (nDSM). Early fusion concatenates the features after each convolutional block from both encoders, while later fusion merges the last feature maps from the two deep networks. The results show that late fusion improves the overall accuracy at the cost of less balanced predictions, while early fusion achieves better performance for all classes but inducing higher sensitivity to missing or noisy data. Indeed, such fusion techniques do require all modalities to be available to the classification during both training and testing. Kampffmeyer, Salberg, and Jenssen (2018) therefore presented a novel CNN architecture based on so-called hallucination networks for urban land cover classification that can replace missing data modalities in the test phase. This enables fusion capabilities even when data modalities are missing in testing. Lately, Feng et al. (2019) presented an adaptive approach to fuse HSI and LiDAR data, in which a two-stream CNN is used to extract LiDAR and HSI features separately. Then an adaptive method based on squeeze-and-excitation networks (Hu, Shen, and Sun 2018) is designed to combine the features with adaptive weights instead of simply concatenation. Xu, Du, and Zhang (2018) and Xu et al. (2019) further proposed a Fusion-FCN framework for the classification of multi-source remote sensing data using fused FCNs where three different types of data (LiDAR data, hyperspectral images, and very high-resolution RGB images) are utilized in one model.




Recently, the usage of attention mechanisms in deep learning models has been increasingly explored in various visual inference tasks and has shown very promising performance gain (Fu et al. 2019; Mou and Zhu 2019; Mohla et al. 2020). Generally, the attention modules highlight the prominent features while suppressing the irrelevant features through a self-attention learning method (Vaswani et al. 2017). Recent work by Liu et al. (2020b) proposed a multi-view graph-based attention paradigm (MSCG) that demonstrated significant performance gain in contrast to a single-view attention module (SCG) (Liu et al. 2020a) for land cover mapping of multi-spectral aerial images. However, in most of these works, the attention modules are carried out only on single-level features with coarse resolution from a single modality to alleviate the computational cost. This brings challenges when attempting to accurately classify relatively small objects in very high-resolution remote sensing data. To alleviate these problems, our focus in this paper is mainly on land cover mapping (pixel-wise classification) tasks of multi-modal remote sensing images, facilitated through our proposed multi-scale and
  - rev_ev_99d3b34d9868e9438f9ecbed · wrk_2a9f9843c4977038b64fde29 · parsed_54c8b31bedc637f8207162d5 [16000, 24000):  cross-view attention fusing mechanism.






3 Method



The proposed multi-modality network (MultiModNet) consists of four key modules: a backbone encoder (ENC), a pyramid attention fusion (PAF) module, a gated fusion unit (GFU), and a decoder (DEC) that produces the final output.



 Refer to caption 
Figure 2: General concept structure of our multi-modality network (MultiModNet) based on proposed pyramid attention and gated fusion methods. Here ENC denotes the feature encoder, GFU accounts for a gated fusion unit, PAF is our proposed pyramid attention fusion module, ⓒ denotes concatenation, Input-1, Input-2 and  \text{Input-}i  are the primary, the secondary and the  i -th modalities respectively, and, DEC is the decoder layer to output the final prediction. Note that our PAF module normally takes three different scale (i.e. 3-level) features of each modality as the input shown with blue, orange and green line.


Given a primary and a secondary modality11
            1
            
            
            
          There will be a third or even more supplementation modalities, we thus describe them using the  i -th modality as illustrated in Figure 2, and assume they are ordered depending on informational richness and significance, i.e., Input- 1   \geq  Input- 2   \geq   \cdots   \geq  Input- i . In other words, each preceding modality can be seen as a primary modality with respect to the following (succeeding, if any) ones.  Input-1 and Input-2, respectively, where Input-1, e.g. IRRG or RGB images, contains more valuable information than Input-2 , e.g. DSM or NIR images, off-the-shelf encoders (ENC), such as multi-layer CNN based backbones (e.g. ResNet), are used to extract multi-level feature maps for each modality. Then we utilize PAF modules (Section 3.1) to generate fine-grained cross-level features and GFUs (Section 3.2) to merge complementary features from the primary modality into the secondary modality. Finally, we concatenate all PAF generated features from each modality and feed them into a simple decoder (DEC) module, which in this work is composed of only a single convolution layer and a bi-linear interpolation function, to output the pixel-wise classification maps. As shown in Fig. 2, our MultiModNet framework has a scalable structure that allows it to easily extend to more than two modalities. The parts that follow will go through our PAF and GFU modules in detail.




3.1 Pyramid Attention Fusion


 Refer to caption 
Figure 3: The illustration diagram of the pyramid attention fusion (PAF) module. Overall PAF is composed of three key blocks, i.e., the pyramid coss-view encoder that transforms the input pyramid features (i.e.,  \textbf{X}_{\text{q}} ,  \textbf{X}_{\text{z}}  and  \textbf{X}_{\text{k}} , obtained by the ENC module) to corresponding multi-scale latent spaces (i.e., Q, Z and  \textbf{K}^{(i)} ), the attention construction and updating block that constructs the cross-view attention matrix and then transforms the high-level features onto high-resolution 2D attention features (H) by a message-passing function (see Eq. 3), and the feature fusion unit, which combines the latent multi-scale features with a CNN network ( \psi ) and sums the learned attention features (H) to eventually generate the fused feature map (F), which can then be fed into the DEC module to produce the final output.


We develop the lightweight PAF module with a built-in cross-hierarchical-scale and cross-view attention fusion mechanism that can obtain rich and robust representations. The features produced from the PAF module at each previous modality will be integrated into the encoder layer of its successor modality through a GFU module. The proposed PAF module thus plays a vital role in fusing a range of modalities in a compact yet effective manner, while it can still be used as a stand-alone decoding layer for unimodal models to improve segmentation performance.




As illustrated in Fig. 3, our PAF module contains three key sub-blocks: the pyramid cross-view encoder, the attention construction and updating block, and the feature fusion block:


• 

The pyramid cross-view encoder transforms the selected three-different-size feature maps (e.g.,  \textbf{X}_{\text{q}} ,  \textbf{X}_{\text{z}} ,  \textbf{X}_{\text{k}} ) to corresponding cross-level and cross-view latent representations (i.e., Q, Z and  \textbf{K}^{(i)} ), in order to decrease computational burden while extracting salient latent features for late cross-view attention map generation.




• 

The attention construction and updating block constructs the cross-view and cross-level attention matrix (see Eq. 2) and then transforms the high-level features onto high-resolution 2D attention representations H by a message-passing function (see Eq. 3), in order to obtain robust non-local and high-resolution contextual features.




• 

The feature fusion module combines the latent cross-level and cross-view features with a CNN network (denoted by  \psi ) and sums the learned high-resolution attention representation H, in order to eventually produce the fine-grained contextual features F, which can then be fed into the DEC module to produce the final output.








We describe each component of the framework in detail as follows.




3.1.1 Pyramid cross-view encoder



To reduce computational cost while obtaining robust latent feature representations for late constructing attention maps, we utilize a multi-view augmenting method (Liu et al. 2020b) in the pyramid cross-view encoder to explicitly exploit the rotation invariance in the deep features. We first define a view generation function  \textbf{X}_{\text{k}}^{(i)}=\tau(\textbf{X}_{\text{k}},i) , and a view reversion function  \textbf{X}_{\text{k}}=\tau^{-1}(\textbf{X}_{\text{k}}^{(i)},i)  for three different views ( i\in\{1,2,3\} ). We let  \textbf{X}_{\text{k}}^{(1)}=\textbf{X}_{\text{k}} , and generate  \textbf{X}_{\text{k}}^{(2)}  and  \textbf{X}_{\text{k}}^{(3)}  by transposing and vertically flipping, respectively. Then the module learns pyramid-level and cross-view latent representations, i.e, a low-level feature matrix  \textbf{Q}\in\mathbb{R}^{h_{4}\times w_{4}\times c} , a middle-level latent matrix  \textbf{Z}\in\mathbb{R}^{h_{2}\times w_{2}\times c}  and the high-level 3-view matrix  \textbf{K}^{(i)}\in\mathbb{R}^{h\times w\times c}  from the multi-scale features  \textbf{X}_{\text{q}}\in\mathbb{R}^{h_{4}\times w_{4}\times d_{4}} ,  \textbf{X}_{\text{z}}\in\mathbb{R}^{h_{2}\times w_{2}\times d_{2}} , and  \textbf{X}_{\text{k}}\in\mathbb{R}^{h\times w\times d} , respectively, using CNNs, i.e.,




	
 \textbf{Q}=\varphi\left(\textbf{X}_{\text{q}};\boldsymbol{\theta}_{\text{q}}\right),\quad\textbf{Z}=\varphi\left(\textbf{X}_{\text{z}};\boldsymbol{\theta}_{\text{z}}\right),\quad\text{and}\quad\textbf{K}^{(i)}=\tau^{-1}\left(\varphi\left(\textbf{X}_{\text{k}}^{(i)};\boldsymbol{\theta}_{\text{k}}\right),i\right)\;, 	
	
(1)	


where  \varphi  denotes the convolution layers with parameter kernels of  \boldsymbol{\theta}_{\text{q}}\in\mathbb{R}^{d_{4}\times 3\times 3\times c} ,  \boldsymbol{\theta}_{\text{z}}\in\mathbb{R}^{d_{2}\times 3\times 3\times c} , and  \boldsymbol{\theta}_{\text{k}}\in\mathbb{R}^{d\times 3\times 3\times c}  respectively. Note that  d_{4} ,  d_{2} , and  d  represent the input feature dimensions of  \textbf{X}_{\text{q}} ,  \textbf{X}_{\text{z}}  and  \textbf{X}_{\text{k}}  respectively,  c  is the output feature dimension, and typically  c<d_{4}<d_{2}<d . Here,  h_{4}\times w_{4} ,  h_{2}\times w_{2}  and  h\times w  denote the spatial sizes of both the input and the output feature maps, and commonly  h_{4}=2h_{2}=4h ,  w_{4}=2w_{2}=4w . We also use zero-padding methods in CNN layers of the module to keep the output spatial resolution the same as the input.






3.1.2 Attention construction and updating



To obtain a robust non-local and high-resolution contextual feature space based on these learned three-le
  - rev_ev_d2d33afc74dcc6dedd1d8e9a · wrk_2a9f9843c4977038b64fde29 · parsed_54c8b31bedc637f8207162d5 [24000, 32000): vel and three-view latent representations (i.e., Q, Z,  \textbf{K}^{(i)}:i=1,2,3. ), we propose a novel attention construction and updating module that can efficiently model long-range and cross-level pixel-wise dependencies and effectively produce rich non-local and high-resolution contextual representations via an upsampling-based attention-passing mechanism. This module is formed of two key components: attention construction and attention-passing. They are described in detail as follows.




Attention construction. Inspired by the success of self-attention (Vaswani et al. 2017) to encode the structural information of a sequence of data, we present a long-range cross-level attention method that uses latent feature similarity to model the interactions between every pair of pixels in cross-level feature maps. Furthermore, we introduce a multi-view fusion strategy in the attention module, which allows us to encode cross-level as well as cross-view pixel-wise dependencies to improve its robustness. Specifically, we first reshape the low-level high-resolution latent matrix Q to  \hat{\textbf{Q}}\in\mathbb{R}^{(h_{4}w_{4})\times c} , the middle-level latent matrix Z to  \hat{\textbf{Z}}\in\mathbb{R}^{(h_{2}w_{2})\times c}  and the high-level view matrices  \textbf{K}^{(i)}  to  \hat{\textbf{K}}^{(i)}\in\mathbb{R}^{(hw)\times c} . Then our cross-view and cross-level attention construction function is defined as




	
 \textbf{A}=\operatorname{norm}\left(\overbrace{\sum_{i=1}^{3}w_{i}}^{\begin{subarray}{c}\text{cross-view}\\
\text{fusion}\end{subarray}}\operatorname{ReLU}\left(\overbrace{\hat{\textbf{Q}}\left(\underbrace{\operatorname{tanh}\left(\hat{\textbf{Z}}^{\top}\hat{\textbf{Z}}\right)+\textbf{I}_{\alpha}}_{\text{channel-wise attention}}\right)\hat{\textbf{K}}^{\text{T}(i)}}^{\text{long-range cross-level attention}}\right)\right)\in\mathbb{R}^{(h_{4}w_{4})\times(hw)} 	
	
(2)	


where  w_{i}  is a learnable parameter initialized as 1 for our attention construction function,  \operatorname{tanh}(\cdot)  and  \operatorname{ReLU}(\cdot)  denote the  \operatorname{tanh}  and  \operatorname{ReLU}  non-linear functions respectively, and  \textbf{I}_{\alpha}\in\mathbb{R}^{c\times c}  is a learnable bias kernel initialized as  \mathbf{I} . Note that the attention matrix A is constructed from features from different scales, resulting in long-range cross-level attention. The matrix is therefore a tall matrix, i.e. it has more rows (e.g.,  16hw ) than columns (e.g.,  hw ), and it is further normalized, i.e.  \operatorname{norm}(\cdot) , along rows by dividing by the sum of each row, so that the elements of each row vector in the matrix add up to 1. Figure 4 illustrates the attention matrix constructing process.



 Refer to caption 
Figure 4: The illustration of attention construction


Note that our attention construction process differs from the self-attention scheme in three major ways, i.e.,


• 

Cross-level attention: Our cross-level attention scheme utilizes three distinct level feature maps as the sources of multi-scale latent representations to efficiently generate a tall non-local interaction matrix instead of a square self-attention matrix. This allows our attention module to learn high-resolution features from low-resolution but high-abstract feature space. Based on our observations, using our cross-level attention to capture contextual information leads to faster training and better performance on remote sensing data than using self-attention methods based on one-scale low-resolution features or image patches (Dosovitskiy et al. 2021).




• 

Channel-wise attention: We also integrate a channel-wise attention method, i.e.,  \operatorname{tanh}\left(\hat{\textbf{Z}}^{\top}\hat{\textbf{Z}}\right)+\textbf{I}_{\alpha} , into our long-range cross-level attention scheme (see Eq. 2) to improve feature discriminability by blending channel-wise weights learned from the middle-level feature (Z) space. We observe that this results in better training stability and less sensitivity to latent feature dimensionalities (i.e.,  c ) when compared to not using the channel-wise attention mechanism. We think that the channel-wise attention, like the dual attention network (Fu et al. 2019), could enhance our long-range attention mechanism by merging both channel and spatial attention attributes to capture robust cross-level information.




• 

Cross-view fusion: Furthermore, we introduce a cross-view fusion strategy into our attention module, inspired by our previous work (Liu et al. 2020b), to explicitly encode the rotation invariance in the high-abstract and deep-level latent features (i.e., K).
We fuse (add up) three-view long-range attention maps using learnable weights (i.e.,  w_{i}  in Eq. 2) to further improve the model’s robustness. Base on our experiments, using cross-view attentions can further speed up the model’s learning process and result in better performance than using single-view attention maps.








Attention-passing. To produce a non-local but high-resolution feature representation (i.e., H: typically 4 times the size of  \mathbf{X}_{\text{k}} ) from the high-level but low-resolution features  \mathbf{X}_{\text{k}} , we develop an upsampling-based attention-passing function  f(\cdot)  (Eq. 3). It is parameterized by the normalized attention matrix A and  \mathbf{X}_{\text{k}}  with trainable parameters  \textbf{W}\in\mathbb{R}^{d\times u}  where  u  denotes the output feature dimension. Our attention-passing mechanism, i.e.,  \textbf{A}\hat{\textbf{X}}_{\text{k}}\textbf{W} , is similar to the one-hop neighborhood message-passing function of graph convolutional networks (Kipf and Welling 2016) when viewing our learned tall attention matrix as a special type of adjacency matrix. Note that  \hat{\textbf{X}}_{\text{k}}\in\mathbb{R}^{(hw)\times d}  is obtained by reshaping of  \textbf{X}_{\text{k}} .




	
 \displaystyle\mathbf{H} 	
 \displaystyle=f\left(\mathbf{X}_{\text{k}}\in\mathbb{R}^{h\times w\times d};\mathbf{A},\mathbf{W}\right)=\delta\left(\mathbf{A}\hat{\mathbf{X}}_{\text{k}}\textbf{W}\right)\in\mathbb{R}^{h_{4}\times w_{4}\times u}\;. 	
	
(3)	


With a combination operator, denoted by  \delta(\cdot)  in Eq. 3, of non-linear activation function (e,g.  \operatorname{ReLU} ) with bath normalization and reshaping, we eventually obtain a high-resolution attention representation  \textbf{H}\in\mathbb{R}^{h_{4}\times w_{4}\times u}  as illustrated in Figure 5.



 Refer to caption 
Figure 5: The illustration of attention-passing pipeline.




3.1.3 Feature fusion



Finally, we fuse the high-resolution attention features with cross-level and cross-view latent features in order to produce fine-grained high-resolution representations with robust non-local contextual and spatial information as the output using




	
 \mathbf{F}=\psi\left(\textbf{Q}\parallel\tilde{\textbf{Z}}\parallel\tilde{\textbf{K}}^{(1)}\parallel\tilde{\textbf{K}}^{(2)}\parallel\tilde{\textbf{K}}^{(3)};\boldsymbol{\theta}_{\psi}\right)+\textbf{H}\;, 	
	
(4)	


where  \psi  denotes the convolution layer with parameter kernels of  \boldsymbol{\theta}_{\psi}\in\mathbb{R}^{5c\times 3\times 3\times u} , batch normalization and non-linearity, and  \parallel  denotes concatenation.
Please note that middle-level latent and high-level view feature matrices ( \textbf{Z}\text{ and }\textbf{K}^{(i)} ) are up-sampled using bi-linear interpolation to  \tilde{\textbf{Z}}\text{ and }\tilde{\textbf{K}}^{(i)}  in order to match the dimension of the high-resolution (i.e.  h_{4}\times w_{4} ) feature matrix Q for concatenating. This is similar to the multi-level feature fusion method of pyramid feature networks (FPNs) (Lin et al. 2017), which fuse multi-level features from the top-down path by upsampling and summing, but instead of summation, we use concatenation and convolution operations to merge multi-level feature maps for remote sensing data.








3.2 Gated Fusion Unit



The GFU module is de
  - rev_ev_60ff982bf080e80f311500ff · wrk_2a9f9843c4977038b64fde29 · parsed_54c8b31bedc637f8207162d5 [32000, 40000): signed to serve as a fusion gateway between the main and secondary modalities. It utilizes a novel gating mechanism to allow the primary modality to aid its secondary modality in extracting the supplementary information via a gating network, thereby minimizing the influence of hidden noise and redundancies.
Specifically, the GFU module is composed of two CNN layers with two gating operations (element-wise multiplications) as shown in Fig. 6. The first gate operation helps to weaken redundancies and capture salient useful features from the secondary modality, while the second gate operation aims to obtain complementary features from the primary modality and merge them into the secondary modality.



 Refer to caption 
Figure 6: The gated fusion unit (GFU) consists of 2 CNN layers ( \varphi_{\text{g}} ) with batch normalization, and an activation function ( \sigma , i.e, Sigmoid), where ’1-’ denotes one minus the input activation maps.


The operation of the GFU module can be summarized by the following mathematical equations:




	
 \textbf{G}=\varphi_{\text{g}}\left(\textbf{F};\boldsymbol{\theta}_{\text{s}}\right),\qquad\textbf{X}_{\text{q}}=\sigma\left(\textbf{G}\right)\odot\textbf{X}_{\text{q}}+\left(1-\sigma\left(\textbf{G}\right)\right)\odot\varphi_{\text{g}}\left(\textbf{G};\boldsymbol{\theta}_{\text{r}}\right)\;, 	
	
(5)	


where F represents the fused representations by the PAF module of the primary modality and  \textbf{X}_{\text{q}}  denotes the low-level features extracted by the encoder of the secondary modality. Here  \varphi_{\text{g}}  represents the convolution layers with  1\times 1  filters  \boldsymbol{\theta}_{\text{s}}  and  \boldsymbol{\theta}_{\text{r}}  respectively, and combine a batch normalization operator.  \sigma  is a sigmoid activation function. Note that the updated  \textbf{X}_{\text{q}}  (the output of GFU) will feed the remaining layers of the encoder and also serve as one of the three input feature maps to the PAF module.








4 Data, experiments and results



4.1 Benchmark datasets



In this paper, we focus on two different representative databases, namely the ISPRS Vaihingen 2D dataset (Rottensteiner et al. 2012) and the Agriculture-Vision22
              2
              
              
              
            https://www.agriculture-vision.com/agriculture-vision-2021/dataset-2021 challenge dataset (Chiu et al. 2020b). The ISPRS Vaihingen 2D dataset33
              3
              
              
              
            http://www2.isprs.org/commissions/comm3/wg4/2d-sem-label-vaihingen.html is comprised of aerial remote sensing images over the city Vaihingen in Germany. The Agriculture-Vision dataset consists of large-scale high-quality aerial images from  3,432  farmlands across the US and has been annotated with nine types of field anomaly patterns that are most important to farmers. Each dataset provides online leaderboards and reports test metrics measured on hold-out test images.



 Refer to caption 
Figure 7: Overview of the ISPRS Vaihingen 2D semantic labeling benchmark dataset that contains 33 tiles: (a) overview of the entire dataset (the ID number labeled in the upper right corner of each area), (b) the IRRG image patch, (c) the DSM, (d) the ground truth.


4.1.1 Vaihingen dataset



The Vaihingen dataset is composed of 33 orthorectified image tiles acquired by a near-infrared (NIR) - red (R) - green (G) aerial camera and has been labeled with six common land cover categories: impervious surfaces (i.e., roads and concrete surfaces), buildings, low vegetation, trees, cars and clutter (representing uncategorizable land covers). 16 out of the 33 tiles are fully annotated at pixel level as the training set, and 17 tiles (i.e., areas: 2, 4, 6, 8, 10, 12, 14, 16, 20, 22, 24, 27, 29, 31, 33, 35 and 38) are used as hold-out test images as shown in Fig. 7. The average size of the tiles is approximately  2500\times 2000  pixels with a ground resolution of 9cm.




Images are accompanied by a digital surface model (DSM) that is derived from dense image matching techniques and represents the absolute height of pixels. Normalized DSM (nDSM) data are also included, which represent the pixels heights relative to the elevation of the nearest ground surface. We use both IRRG and nDSM data for training and test. Fig. 7 shows some examples of the dataset.



 Refer to caption 
Figure 8: Some image examples of the agriculture-vision dataset: (a) the double plant patches (left: RGB image, middle: NIR image, right: the ground truth), (b) the drybown patches, (c) the endrow patches, (d) the nutrient deficiency patches, (e) the planter skip patches, (f) the water patches, (g) the waterway patches, (h) the weed cluster patches.




4.1.2 Agriculture-Vision dataset



The Agriculture-Vision dataset consists of  94,986  aerial farmland images, of which  19,708  images are used as the hold out test set, and  18,334  are used as the local validation set. Each image consists of  512\times 512  RGB and NIR channels with resolution as high as  10  cm per pixel. Nine types of the most important field patterns are annotated: double plant, drydown, endrow, nutrient deficiency, planter skip, storm damage, water, waterway, and weed cluster. In addition, each image has a boundary map that indicates the region of the farmland, and a mask that indicates valid pixels in the image. Fig. 8 shows some examples of the dataset (note that the black regions in the ground truth denote invalid areas).




Due to the fact that some annotations may overlap in the dataset, for pixels with multiple labels, a prediction of either label will be counted as a correct pixel classification for that label. Therefore, the conventional mean Intersection-over-Union (mIoU) metric is modified accordingly by categorizing predictions of any label in a pixel as a correct prediction. This customized mIoU is used as the main quantitative evaluation metric of the contest dataset (Chiu et al. 2020a).








4.2 Variants of MultiModNet



Built upon PAF, GFU, and the incorporation of different backbone encoders, we develop various MultiModNet models for land cover mapping tasks on different remote sensing data as shown in Table 4.2.



\tbl


Detailed configurations of variants of MultiModNet with quantitative comparison of parameters size, FLOPs (measured on input image size of  4\times 512\times 512 ), Inference time on CPU and GPU separately.





 


Models

 


Inputs

 


ENC-1

 


ENC-2

 


PAF-1

 


PAF-2

 


GFU

 


Parameters

(Million)

 


FLOPs

(Giga)

 


Inference time

(ms - CPU/GPU)




 \text{PAFNet}^{a} 
 


DSM-IRRG

(unimodal 4-band)

 


Se_ResNext50

(output: 256/512/1024)

✗
 


latent:6

output:24

✗
✗
9.52
18.12
513 / 24

 \text{PAGNet}^{a} 
 


IRRG, DSM

(Two-modal)

 


Se_ResNext50

(output: 256/512/1024)

 


MobileNetV3

(output: 40/112/960)

 


latent:6

output:24

 


latent:6

output:24

 


output:40

12.62
21.34
564 / 36

 \text{PAFNet}^{b} 
 


NIR-RGB

(unimodal 4-band)

 


MobileNetV3

(output: 40/112/960)

✗
 


latent:8

output:32

✗
✗
4.86
5.23
68 / 6

 \text{PAGNet}^{b} 
 


RGB, NIR

(Two-modal)

 


MobileNetV3

(output: 40/112/960)

 


MobileNetV3

(output: 40/112/960)

 


latent:8

output:32

 


latent:8

output:32

 


output:40

6.14
7.86
127 / 11






Specifically, we use different backbone encoders (all are pretrained on ImageNet in this work) for Vaihingen and Agriculture-vision datasets. Our models, i.e.,  \text{PAFNet}^{a}  and multi-modal  \text{PAGNet}^{a}  for the Vaihingen dataset, use the Se_ResNext50 (Hu, Shen, and Sun 2018) as the ENC-1 for IRRG images and the MobileNetV3 (Howard et al. 2019) as ENC-2 for DSM data respectively, while for the Agriculture-Vison dataset, the models i.e.  \text{PAFNet}^{b}  and  \text{PAGNet}^{b} , we use two identical MobileNetV3 models as the encoders for both RGB and NIR data. We were not able to use Se_ResNext50 for the Agriculture-Vision dataset due to th
  - rev_ev_d93a915c2fdbc91b61eeb729 · wrk_2a9f9843c4977038b64fde29 · parsed_54c8b31bedc637f8207162d5 [40000, 48000): e memory limitation (11Gb) of our GPU, since Se_ResNext50 requires much more memory compared to MobileNetV3 when taking larger input size and batch size required for training models on the Agriculture-vision dataset.






4.3 Training details



According to best practices, we train all our models using Adam (Kingma and Ba 2014) as the optimizer for the first 10k iterations and then change the optimizer to SGD in the remaining iterations with weight decay  2\times 10^{-5}  applied to all learnable parameters except biases and batch-norm parameters. We use a polynomial learning rate ( \operatorname{lr} ) decay  (1-\frac{cur\_iter}{max\_iter})^{0.9}  with the maximum iterations set to  10^{8} . We also set  2\times\operatorname{lr}  to all bias parameters in contrast to weights parameters. Based on our training observations to achieve fast and stable convergence, we apply the adaptive multi-class weighting loss ( \mathcal{L}_{acw} ) function (Liu et al. 2020b) for all our experiments.




Guided by our empirical results and our previous work (Liu et al. 2020; Liu et al. 2020b), we train and validate the networks for the Vaihingen dataset with 5000 randomly sampled patches of size  448\times 448  as input and a batch size of five. For the experiments on the Agriculture-Vison dataset, we randomly sample images of size  512\times 512  as input and train it using mini-batches of size  12 . We conduct all experiments using PyTorch on a computer with a single GeForce GTX 2080Ti. For the Vaihingen dataset, we set the initial learning rate to  1.8\times 10^{-4}  and utilized a stepwise learning-rate schedule method that reduces the learning rate by a factor of 0.75 every 5 epochs based on our training observations and empirical evaluation, while for Agriculture-vison models, we use initial learning rates of  2.8\times 10^{-4}  and apply a cosine annealing scheduler that reduces the learning rates over epochs (for a maximum epoch of 40).






4.4 Augmentation and evaluation methods



During training, all data is sampled uniformly and augmented with random flip (horizontal and vertical), rotation ( 90  degree), Gaussian noise, and brightness contrast (all probabilities are 0.5) for each epoch. The albumentations library  (Buslaev et al. 2020) for data augmentation is utilized in this work. Please note that all training images are normalized to [0.0, 1.0] after data augmentation.




During test and evaluation, we apply test time augmentation (TTA) in terms of flipping and mirroring. For Vaihingen data, we use sliding windows (with  448\times 448  size at a 100-pixel stride) on a test image and stitch the results together by averaging the predictions of the over-lapping TTA regions to form the output. For the agriculture-vision data, we first apply TTA on the full size test image ( 512\times 512 ) and average the predictions to get the final output. The performance is measured by the F1-score for Vaihingen dataset, and the modified Intersection over Union (IoU) (Chiu et al. 2020a) for the agriculture-vision dataset. Please note that the mIoU metric was computed by averaging over the nine classes (including the ’Background’ class) in the Agriculture-Vision benchmark dataset.






4.5 Test results



We tested our trained models on the hold out test sets of the Vaihingen and Agriculture-Vision datasets. The test results are shown in Table 4.5 and Table 4.5, respectively. It is clearly visible for all the cases that our method outperforms all the state-of-the-art methods with a significant margin. For the Vaihingen dataset, it can be seen that the accuracy for the ’Car’ class (90.8% F1-score) is notably improved (+2.5%) using our method in comparison to other methods. In case of the Agriculture-Vision dataset, many difficult classes also show significant increases in terms of IoU accuracies, e.g., double plant (+9.4%), drydown (+5.8%), endrow (+8.2%), and planter skip (+5.3%), etc.




A qualitative comparison of the segmentation results from our trained models and the ground truths on the validation data are shown in Fig. 9 and Fig. 10. It can be visually verified that the classification maps obtained from our PAG-Net models tend to be less noisy and have smooth and fine-gained boundary recovery without any post-processing. In addition, our multi-modal  \text{PAGNet}^{b}  model obtained the best performance on the Agriculture-Vision dataset with  48.2\%  mIoU ( +4.2\% ) with fewer training parameters ( 6.14 M) and  2\times  faster training and inference speed on both CPU ( 127 ms) and GPU ( 11 ms) in comparison to MSCG-Net50 as shown in Table 4.2. It is worth noting that our two PAF-base unimodal models ( \text{PAFNet}^{a}  and  \text{PAFNet}^{b} ) also obtain the best performance compared to other unimodal methods on both the Vaihingen and Agriculture-Vision datasets.



\tbl


Comparisons between our method with other published methods on the hold-out test images of Vaihingen Dataset.




Models
OA
Surface
Building
Low-veg
Tree
Car
mF1

UOA (Lin et al. 2016)
0.876
0.898
0.921
0.804
0.882
0.820
0.865

DNN_HCRF (Liu et al. 2019)
0.878
0.901
0.932
0.814
0.872
0.720
0.848

ADL_3 (Paisitkriangkrai et al. 2015)
0.880
0.895
0.932
0.823
0.882
0.633
0.833

DST_2 (Sherrah 2016)
0.891
0.905
0.937
0.834
0.892
0.726
0.859

ONE_7 (Audebert, Le Saux, and Lefèvre 2016)
0.898
0.910
0.945
0.844
0.899
0.778
0.875

DLR_9 (Marmanis et al. 2016)
0.903
0.924
0.952
0.839
0.899
0.812
0.885

GSN (Wang et al. 2017)
0.903
0.922
0.951
0.837
0.899
0.824
0.887

RWSNet (Jiang et al. 2020)
0.899
0.916
0.947
0.840
0.893
0.860
0.891

DDCM-R50 (Liu et al. 2020)
0.904
0.927
0.953
0.833
0.894
0.883
0.898

 \operatorname{SCG-GCN}  (Liu et al. 2020b)
0.904
0.924
0.948
0.839
0.897
0.880
0.898

FuseNet(IRRG+DSM/NDVI)
0.908
0.913
0.943
0.848
0.899
0.859
0.901

 \text{PAFNet}^{a} (DSM-IRRG)
0.906
0.929
0.949
0.826
0.894
0.905
0.900

 \text{PAGNet}^{a} (IRRG+DSM)
0.913
0.930
0.952
0.843
0.900
0.908
0.907




\tbl


Comparisons between our method with other published methods in terms of mIoUs and class IoUs on the hold-out Agriculture-Vision test set.





 


Models

 


mIoU

 


Background

 


Double

plant

 


Drydown

 


Endrow

 


Nutrient

deficiency

 


Planter

skip

 


Water

 


Waterway

 


Weed

cluster




DeepLabv3(os=8)
0.322
0.704
0.215
0.510
0.126
0.394
0.204
0.157
0.337
0.250

DeepLabv3+(os=8)
0.391
0.710
0.197
0.509
0.195
0.413
0.244
0.623
0.341
0.280

DeepLabv3(os=16)
0.422
0.727
0.252
0.536
0.210
0.440
0.246
0.704
0.386
0.299

DeepLabv3+(os=16)
0.424
0.725
0.260
0.536
0.241
0.442
0.244
0.703
0.379
0.288

FPN-ResNet (Chiu et al. 2020b)
0.437
0.726
0.279
0.523
0.243
0.438
0.310
0.713
0.388
0.309

MSCG-Net50 (Liu et al. 2020b)
0.441
0.716
0.289
0.513
0.270
0.442
0.331
0.692
0.366
0.349

 \text{PAFNet}^{b} (IR-RGB)
0.442
0.687
0.343
0.562
0.281
0.420
0.305
0.680
0.378
0.324

 \text{PAGNet}^{b} (RGB+IR)
0.482
0.740
0.383
0.581
0.352
0.460
0.384
0.686
0.373
0.379





 Refer to caption 
Figure 9: Segmentation results for the test image of Vaihingen tile-27: (a) the test IRRG image, (b) the DSM image, (c) the ground truth, (d) DDCM-R50, (e) SCG-GCN, (f)  \text{PAGNet}^{a} 

 Refer to caption 
Figure 10: Segmentation results on the validation images of the agriculture-vision dataset: (a) the RGB images, (b) the NIR images, (c) the ground truth, (d) MSCG-Net50, (e)  \text{PAFNet}^{b} , (f)  \text{PAGNet}^{b} 








5 Discussion



In our network, pyramid attention fusion (PAF) modules are employed to capture multi-level and cross-view robust representations, and gated fusion units (GFU) are designed to bridge and interact among different modalities to better combine multi-modality information. To validate the effectiveness of these modules, we perform ablation experiments on the Vaihingen dataset.




5.1 Effect of the pyramid attention fusion module



In Table 5.1, we evaluate our model’s performance by removing the key components of the PAF module, i.e., pyramid cross-view enco
  - rev_ev_90931a1c1c60c54feb8c8d31 · wrk_2a9f9843c4977038b64fde29 · parsed_54c8b31bedc637f8207162d5 [48000, 56000): der (PCE), attention construction and updating (ACU) module as shown in Fig. 3. Since PCE and ACU are interdependent, we are not able to just use ACU without the PCE unit. We, therefore, evaluated the following two variations: 1) V-1: replacing both PCE and ACU with using multi-level concatenation fusion networks (FPN-style) with the same number of hidden features of the PAF module. 2) V-2: only removing ACU module.
It is evidently shown that in absence of our pyramid attention fusion module, the V-1 model tends to underperform a lot on small objects (e.g., ’Car’  -4.8\% ), while only applying our pyramid cross-view encoder block, our V-2 model improves the performance a bit overall (mF1:  +0.9\%  in contrast to V-1 model) but still underperforms on the small class ’Car’ (mF1:  -2.4\%  in contrast to PAGNet).



\tbl


The effect of the two key units (PCE, ACU) of our PAF module on the hold-out test images of Vaihingen Dataset.




Model
PCE
ACU
OA
 \Delta\% 
Building
 \Delta\% 
Car
 \Delta\% 
mF1
 \Delta\% 
Steps (K)

V-1
✗
✗
0.898
-1.5
0.942
-1.0
0.860
-4.8
0.890
-1.7
31

V-2
✓
✗
0.906
-0.7
0.945
-0.7
0.884
-2.4
0.899
-0.8
25

PAGNet
✓
✓
0.913
-
0.952
-
0.908
-
0.907
-
29





We also investigated the effect of the latent features and cross-view settings on the performance. Note that, we assume that the number of latent features ( c ) should be close to the number for classes (i.e.,  6  for Vaihingen dataset). The latent features are thus set to be in the range of  \{4,6,8,12\} , and the number of views ( v ) are in the range of  \{1,2,3\} . Table 5.1 presents the details of the evaluation results where five models are trained on various latent features and cross-view settings. Our model with latent features of 6 and view number of 3 achieves the best results. Note that the latent feature number does not show a significant impact on overall performance (mF1:  \pm 0.5\% ), while the number of views seems to be more sensitive on both overall results (mF1:  \pm 1.0\% ) and the performance on small objects (mF1:  \pm 2.9\% ).



\tbl


The effect of different the number of latent features and views of our PAF module on the hold-out Vaihingen test set.




Model
 c 
 v 
OA
 \Delta\% 
Building
 \Delta\% 
Car
 \Delta\% 
mF1
 \Delta\% 
Steps (K)

PAG-v1
4
3
0.907
-0.6
0.950
-0.2
0.904
-0.4
0.903
-0.4
35

PAG-v2
8
3
0.910
-0.3
0.957
+0.3
0.905
-0.3
0.904
-0.3
21

PAG-v3
12
3
0.908
-0.5
0.952
0
0.891
-1.7
0.902
-0.5
17

PAG-v4
6
1
0.902
-1.1
0.947
-0.5
0.879
-2.9
0.897
-1.0
19

PAG-v5
6
2
0.909
-0.4
0.949
-0.3
0.898
-1.0
0.904
-0.3
23

PAGNet
6
3
0.913
-
0.952
-
0.908
-
0.907
-
29

 \tabnote* c  is the number of latent features and  v  denotes the number of views. Here Steps K= 1000  denote training iterations.





5.2 Effect of the gated fusion unit



The GFU module plays a very important role for the effectiveness and efficiency of our multi-modal PAGNet. We, therefore, evaluate GFU by comparing it with the other two commonly used fusion methods (i.e., element-wise summing, and concatenation).
Table 5.2 displays the performance of these three methods. It is clearly shown that simply concatenating or summing multi-modality features will cause a degradation in performance to unimodal models. Our GFU approach, instead, shows notable performance gains (mF1:  +1.1\sim 1.4\% ) in general and significantly boosts the results on small objects (mF1:  +2.2\sim 3.3\% ) and improves the training converges speed (+ 2\text{x}  faster). We visualized the GFU module learned attention gate map as shown in Figure 11. It illustrates that GFU module is able to capture a significant or complementary part of the information contained in the DSM data and diminish the influence of noisy data as well.



\tbl


Test performance of different fusion settings on Vaihingen test set.




+⃝
ⓒ
ⓖ
OA
 \Delta\% 
Building
 \Delta\% 
Car
 \Delta\% 
mF1
 \Delta\% 
Steps (K)
 \Delta 

✓


0.901
-1.2
0.950
-0.2
0.875
-3.3
0.893
-1.4
67
2.3x


✓

0.906
-0.7
0.946
-0.6
0.886
-2.2
0.896
-1.1
92
3.1x



✓
0.913
-
0.952
-
0.908
-
0.907
-
29
-


\tabnote*+⃝ denote point-wise summing fusion, ⓒ is concatenation fusion, and ⓖ is our gated fusion method.


 Refer to caption 
Figure 11: Heatmap of the GFU learned attention gate : (a) the DSM image (containing some noisy patch), (b) the attention gate heatmap, (c) the IRRG image, (d) the prediction.




5.3 Effect of missing and noisy data



We also evaluate the performance of our model to handle situations where DSM data are missing, noisy and completely interfered during testing. Specifically, we assume that the IRRG data modality of the Vaihingen dataset is available, while the DSM modality is
missing (letting DSM data to 0), random noisy signal (using white noise data sampled from 0 to 255), or completely interfered (setting data value to 255). Table 5.3 illustrates the results. It clearly indicates that our model is capable of dealing with missing or noisy data. In other words, our model, which was trained with all data modalities (e.g., IRRG+DSM), generalizes well to circumstances in which extra modality data (e.g, DSM) is absent or entirely noisy during the testing phase. Our model’s weakness for missing and noisy data modalities is that it does not handle missing primary modalities adequately (e.g., IRRG or RGB). In many situations, this is not an issue because it is usual to merely evaluate a small number of extra data modalities in remote sensing.



\tbl


Evaluation results with missing, noisy and interfered DSM data on the hold-out test images of Vaihingen Dataset.




Modalities
OA
Surface
Building
Low-veg
Tree
Car
mF1

Baseline (IRRG+DSM)
0.913
0.930
0.952
0.843
0.900
0.908
0.907

(IRRG+missing-DSM)
0.908
0.926
0.949
0.839
0.897
0.903
0.903

(IRRG+random-noisy-data)
0.904
0.923
0.943
0.837
0.898
0.900
0.900

(IRRG+interferred-data)
0.899
0.905
0.943
0.836
0.892
0.902
0.896









6 Conclusions



We presented a novel pyramid attention and gated fusion method for multi-modality land cover and land use mapping in remote sensing. Our proposed pyramid attention fusion (PAF) module can effectively capture multi-level and cross-view attention maps to obtain rich and robust representations, that can further be flexibly harnessed as a key fusion bridge between multiple modalities using our developed gated fusion (GFU) algorithms. The GFU module can tune the noisy modalities and extract complementary features to improve the performance of our multimodal models. Built upon the PAF and GFU modules, our MultiModNet framework provides an end-to-end and lightweight multi-modal segmentation solution, which achieves the state-of-the-art performance and outperforms the strong baselines on two different representative remote sensing datasets. In addition, our methods easily generalize to more than two modalities for addressing more complicated problems in remote sensing.






Acknowledgements



The benchmark datasets: the Vaihingen dataset was provided by the International Society for Photogrammetry and Remote Sensing (ISPRS); the Agriculture-Vision dataset was provided by UIUC, IntelinAir and University of Oregon. This work was supported by the foundation of the Research Council of Norway under Grant 272399 and Grant 309439.






Disclosure statement



No potential conflict of interest was reported by the authors.






Funding



This work was supported by the foundation of Norges Forskningsråd under Grant 272399 and Grant 309439.






References



      
Audebert, Le Saux, and Lefèvre (2016)

Audebert, Nicolas, Bertrand Le Saux, and Sébastien Lefèvre. 2016.
“Semantic segmentation of earth observation data using multimodal and
multi-scale deep networks.” In Asian Conference on Computer Vision,
180–196. Springer.



      
Audebert, Le Saux, and Lefèvre (2017)

Audebert, Nicolas, Bertrand Le Saux, and Sébastien Lefèvre. 2017. “Joint
learning from earth observation and OpenStreetMap data to get faster better
semantic maps.” In Proceedings of the 
  - rev_ev_ab80e47858f22bdaacaf1d66 · wrk_1ed52cdbdc698ea7dce6eca8 · abs_6913b321200ca66ebb495615 [0, 1378): The fusion of hyperspectral (HS) and Light Detection and Ranging (LiDAR) data plays a crucial role in enhancing land-cover classification by jointly exploiting spectral, spatial, and structural cues. However, existing multimodal fusion methods still struggle to model long-range dependencies and complex anisotropic interactions while maintaining computational efficiency. This paper introduces M2Heat, a physics-inspired framework that investigates multimodal fusion through the lens of heat conduction. At its core, a physics-driven visual heat conduction module (vHeat) and enhanced Frequency Value Embeddings (FVEs) simulate anisotropic information flow, enabling the capture of global dependencies with sub-quadratic complexity and physical interpretability. This mechanism, combined with a hybrid spatial-frequency fusion strategy named Cross-Frequency Fusion (CFF) module, produces highly discriminative and robust feature representations. M2Heat achieves competitive overall performance on three benchmarks, i.e., Trento, Houston2013, and Augsburg, while providing an interpretable heat-conduction-guided perspective for multimodal feature fusion. These results indicate the potential of heat-conduction-guided neural operators for efficient and interpretable RS multimodal fusion. The source code is publicly available at https: /github.com/Weikan0425/M2Heat_HSI_LiDAR.
  - rev_ev_2d171b15e5cd87ab4a82c851 · wrk_ec68d8e244b82702161ee593 · abs_2f2107e588766f085b6bf29b [0, 1557): Multispectral point cloud (MPC) is composed of 3D spatial-spectral information, which holds tremendous potential for accurate land-cover classification. However, the representation power of classification models is limited by inherent high-dimensional and heterogeneous spatial-spectral information, unbalanced sample distribution, and inter-class spectral similarity of airborne MPCs. We build two MPC datasets and propose an enhanced geometric-spectral feature learning framework based on attentions for airborne MPC classification. A key component in our model is a two-stream feature fusion method with attention mechanisms, which enhances the representation capability of spatial-spectral features from high-dimensional heterogeneous MPCs. The first stream aims to extract position-encoded global spectral features with fusion self-attention, and the second stream comprises a multikernel point convolution and feature aggregation attention to extract spectral-guided geometric features. We then develop a residual attention fusion block to integrate the most informative geometric-spectral features from the two parallel streams. Another important contribution of this work is a joint loss function to improve the learning ability on unbalanced and interclass similar samples. Experimental results on two airborne MPC datasets demonstrate the effectiveness of the proposed method compared with the state-of-the-art methods. Furthermore, the codes and datasets used in this paper will be made available freely at https://github.com/HITlixian/TGRS_GSFF.
  - rev_ev_d91156136b83ba0572fb3259 · wrk_14035623af594f8cce214e32 · abs_6acb5ca6c4edd821d0d5baff [0, 1840): In multimodal land cover classification (MLCC), a common challenge is the redundancy in data distribution, where irrelevant information from multiple modalities can hinder the effective integration of their unique features. To tackle this, we introduce the Multimodal Informative Vit (MIVit), a system with an innovative information aggregate-distributing mechanism. This approach redefines redundancy levels and integrates performance-aware elements into the fused representation, facilitating the learning of semantics in both forward and backward directions. MIVit stands out by significantly reducing redundancy in the empirical distribution of each modality's separate and fused features. It employs oriented attention fusion (OAF) for extracting shallow local features across modalities in horizontal and vertical dimensions, and a Transformer feature extractor for extracting deep global features through long-range attention. We also propose an information aggregation constraint (IAC) based on mutual information, designed to remove redundant information and preserve complementary information within embedded features. Additionally, the information distribution flow (IDF) in MIVit enhances performance-awareness by distributing global classification information across different modalities' feature maps. This architecture also addresses missing modality challenges with lightweight independent modality classifiers, reducing the computational load typically associated with Transformers. Our results show that MIVit's bidirectional aggregate-distributing mechanism between modalities is highly effective, achieving an average overall accuracy of 95.56% across three multimodal datasets. This performance surpasses current state-of-the-art methods in MLCC. The code for MIVit is accessible at https://github.com/icey-zhang/MIViT.
  - rev_ev_ed4626f8b1c9f977e3c5604c · wrk_cbdeb8b4b34ba0881f66380d · abs_7e44f073641acfe96b054fa8 [0, 1840): Multimodal remote sensing data, including spectral and lidar or photogrammetry, is crucial for achieving satisfactory land-use / land-cover classification results in urban scenes. So far, most studies have been conducted in a 2D context. When 3D information is available in the dataset, it is typically integrated with the 2D data by rasterizing the 3D data into 2D formats. Although this method yields satisfactory classification results, it falls short in fully exploiting the potential of 3D data by restricting the model's ability to learn 3D spatial features directly from raw point clouds. Additionally, it limits the generation of 3D predictions, as the dimensionality of the input data has been reduced. In this study, we propose a fully 3D-based method that fuses all modalities within the 3D point cloud and employs a dedicated dual-branch Transformer model to simultaneously learn geometric and spectral features. To enhance the fusion process, we introduce a cross-attention-based mechanism that fully operates on 3D points, effectively integrating features from various modalities across multiple scales. The purpose of cross-attention is to allow one modality to assess the importance of another by weighing the relevant features. We evaluated our method by comparing it against both 3D and 2D methods using the 2018 IEEE GRSS Data Fusion Contest (DFC2018) dataset. Our findings indicate that 3D fusion delivers competitive results compared to 2D methods and offers more flexibility by providing 3D predictions. These predictions can be projected onto 2D maps, a capability that is not feasible in reverse. Additionally, we evaluated our method on different datasets, specifically the ISPRS Vaihingen 3D and the IEEE 2019 Data Fusion Contest. Our code will be published here: https://github.com/aldinorizaldy/hyperpointformer.

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-1：比较证据不足，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：比较证据不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_da8ec9c3b4455dc894001da6: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_25311393306a60fb3951054d: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_7cf9eb57b42b983dbb6e12f5: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_0165ba82ac56c7ce54b28259: retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；doi_org: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；doi_org: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded
- 被拒绝证据：card_655bb8453aaa57fd6c5a5505: retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded
- NP-1：已记录检索执行：arxiv 成功 3 次、失败 0 次、未执行 0 项、部分成功 2 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 8 次、失败 0 次、未执行 0 项、部分成功 3 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- NP-1 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.
- NP-2 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

- card_da8ec9c3b4455dc894001da6：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_25311393306a60fb3951054d：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_7cf9eb57b42b983dbb6e12f5：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_0165ba82ac56c7ce54b28259：retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；doi_org: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；doi_org: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded
- card_655bb8453aaa57fd6c5a5505：retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 0：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；arxiv: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；crossref: HTTP=None, error_type=ProviderPhysicalBudgetExceeded; retrieval.budget.requests_exhausted: 来源项 1：检索请求预算耗尽；datacite: HTTP=None, error_type=ProviderPhysicalBudgetExceeded

### 检索到的文献

- DualSwinFusionSeg: Multimodal Martian Landslide Segmentation via Dual Swin Transformer with Multi-Scale Fusion and UNet++：[https://arxiv.org/pdf/2603.14132](https://arxiv.org/pdf/2603.14132)
- Real-Time Semantic Segmentation with Optimized RetinaNet Architectures for Embedded Automotive Systems：[https://arxiv.org/pdf/2607.22714](https://arxiv.org/pdf/2607.22714)
- A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet：[https://arxiv.org/pdf/2508.06191](https://arxiv.org/pdf/2508.06191)
- DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction：[https://arxiv.org/pdf/2607.16012](https://arxiv.org/pdf/2607.16012)
- SCUNet++: Swin-UNet and CNN Bottleneck Hybrid Architecture with Multi-Fusion Dense Skip Connection for Pulmonary Embolism CT Image Segmentation：[https://arxiv.org/pdf/2312.14705](https://arxiv.org/pdf/2312.14705)
- From Boundaries to Semantics: Prompt-Guided Multi-Task Learning for Petrographic Thin-section Segmentation：[https://arxiv.org/pdf/2604.14805](https://arxiv.org/pdf/2604.14805)
- R2U++: A Multiscale Recurrent Residual U-Net with Dense Skip Connections for Medical Image Segmentation：[https://arxiv.org/pdf/2206.01793](https://arxiv.org/pdf/2206.01793)
- Attention-Enhanced Prototypical Learning for Few-Shot Infrastructure Defect Segmentation：[https://arxiv.org/pdf/2510.05266](https://arxiv.org/pdf/2510.05266)
- Calibrated Weak Supervision for Post-Harvest Burned-Cropland Mapping Under Label Scarcity：[https://arxiv.org/pdf/2610.05040](https://arxiv.org/pdf/2610.05040)
- An Enhanced Geometric-Spectral Feature Learning Framework for Airborne Multispectral Point Cloud Classification：[https://arxiv.org/pdf/2606.09123](https://arxiv.org/pdf/2606.09123)
- Improvement in Land Cover and Crop Classification based on Temporal Features Learning from Sentinel-2 Data Using Recurrent-Convolutional Neural Network (R-CNN)：[https://arxiv.org/pdf/2004.12880](https://arxiv.org/pdf/2004.12880)
- Riverine Land Cover Mapping through Semantic Segmentation of Multispectral Point Clouds：[https://arxiv.org/pdf/2603.22230](https://arxiv.org/pdf/2603.22230)
- HyperPointFormer: Multimodal Fusion in 3D Space with Dual-Branch Cross-Attention Transformers：[https://arxiv.org/pdf/2505.23206](https://arxiv.org/pdf/2505.23206)
- Dual Selective Fusion Transformer Network for Hyperspectral Image Classification：[https://arxiv.org/pdf/2410.03171](https://arxiv.org/pdf/2410.03171)
- Coherent Spectral Feature Extraction Using Symmetric Autoencoders：[https://arxiv.org/pdf/2309.14286](https://arxiv.org/pdf/2309.14286)
- Early- and in-season crop type mapping without current-year ground truth: generating labels from historical information via a topology-based approach：[https://arxiv.org/pdf/2110.10275](https://arxiv.org/pdf/2110.10275)
- Toward Interpretable Multimodal Fusion: Heat Conduction Modeling for Hyperspectral and LiDAR Joint Classification：[https://arxiv.org/pdf/2609.11040](https://arxiv.org/pdf/2609.11040)
- Prototype-Based Information Compensation Network for Multi-Source Remote Sensing Data Classification：[https://arxiv.org/pdf/2505.04003](https://arxiv.org/pdf/2505.04003)
- Multimodal Informative ViT: Information Aggregation and Distribution for Hyperspectral and LiDAR Classification：[https://arxiv.org/pdf/2401.03179](https://arxiv.org/pdf/2401.03179)
- Balanced Diffusion-Guided Fusion for Multimodal Remote Sensing Classification：[https://arxiv.org/pdf/2509.23310](https://arxiv.org/pdf/2509.23310)
- Multimodal Fusion Transformer for Remote Sensing Image Classification：[https://arxiv.org/pdf/2203.16952](https://arxiv.org/pdf/2203.16952)
- Multi-modal land cover mapping of remote sensing images using pyramid attention and gated fusion networks：[https://arxiv.org/pdf/2111.03845](https://arxiv.org/pdf/2111.03845)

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
| 任务读取、构建及补正审计 | research-runs/NP-2/T-R2-COUNT-1/attempt-2.json | [查看文件](<../research-runs/NP-2/T-R2-COUNT-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-2/T-R2-QUERY-1/attempt-2.json | [查看文件](<../research-runs/NP-2/T-R2-QUERY-1/attempt-2.json>) |

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
