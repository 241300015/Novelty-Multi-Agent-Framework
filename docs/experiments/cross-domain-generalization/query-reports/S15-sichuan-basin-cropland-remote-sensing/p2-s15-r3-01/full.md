# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | 基于深度学习的四川盆地丘陵区县域耕地遥感识别研究0 引 言基于深度学习的四川盆地丘陵区县域耕地遥感识别研究 |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T09:41:38+00:00 |
| 材料所属时间 | 2026-11-30T09:20:49+00:00 至 2026-11-30T09:41:38+00:00 |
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

- 将密集跳跃连接技术引入UNet++用于丘陵区耕地遥感识别，并在所比较的模型中取得最佳识别效果。
- 将光谱特征与地形特征融合构建耕地识别影像，以信息互补改善丘陵区耕地提取效果。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p2-s15-r3-01 |
| 输入来源 | mineru |
| 页数 | 12 |
| 参考文献数量 | 0 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 将密集跳跃连接技术引入UNet++用于丘陵区耕地遥感识别，并在所比较的模型中取得最佳识别效果。 | Dense skip connections are incorporated into UNet++ for remote sensing identification of cultivated land in hilly areas, achieving the best identification performance among the compared models. |
| NP-2 | 将光谱特征与地形特征融合构建耕地识别影像，以信息互补改善丘陵区耕地提取效果。 | Fuses spectral and terrain features to construct imagery for cultivated-land identification, using complementary information to improve extraction in hilly areas. |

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
  - `(all:"UNet++" OR all:"nested U-Net") AND (all:"cultivated land" OR all:"cultivated land mapping")`（arxiv；零命中）
  - `(all:"nested skip connections" OR all:"dense skip connections") AND (all:"semantic segmentation" OR all:"image segmentation")`（arxiv；部分成功）
  - `(all:"cultivated land mapping" OR all:"land cover classification") AND (all:"remote sensing" OR all:"satellite imagery")`（arxiv；部分成功）
  - `(all:"cultivated land mapping" OR all:"land cover classification") AND (all:"remote sensing" OR all:"satellite imagery") AND (all:"multi-scale feature fusion" OR all:"feature pyramid network" OR all:"attention mechanism")`（arxiv；执行失败）
- **NP-2**
  - `(all:"cultivated land mapping" OR all:"cropland mapping") AND (all:"terrain features" OR all:"topographic features")`（arxiv；零命中）
  - `(all:"feature-level fusion" OR all:"feature fusion") AND (all:"remote sensing" OR all:"satellite imagery")`（arxiv；有命中）
  - `(all:"feature-level fusion" OR all:"feature fusion") AND (all:"remote sensing" OR all:"satellite imagery") AND (all:"topographic data" OR all:"digital elevation model")`（arxiv；零命中）
  - `(all:"land cover classification" OR all:"land cover mapping") AND (all:"hilly terrain" OR all:"mountainous areas")`（arxiv；零命中）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |

### 5.5 元数据核验来源

arxiv、Crossref、DataCite、DOI.org

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 1 轮检索计划，生成 16 张原始证据卡；Validator 通过 15 张，报告采用 15 张，拒绝 1 张。

### 6.2 相关文献

### card_39eb2be10d727f13c75cf023 · P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation

- 查新点：NP-1
- 主要贡献：提出用于遥感图像语义分割的并行多尺度扩散模型 P-MSDiff，包含并行多尺度扩散模块及跨桥线性注意力机制，旨在增强多粒度语义信息建模并支持并行去噪。
- 相关性：0.55
- 置信度：0.97
- 来源：
  - P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation：https://arxiv.org/pdf/2405.20443
    - 引文：Diffusion models and multi-scale features are essential components in semantic segmentation tasks that deal with remote-sensing images. They contribute to improved segmentation boundaries and offer significant contextual information. U-net-like architectures are frequently employed in diffusion models for segmentation tasks. These architectural designs include dense skip connections that may pose challenges for interpreting intermediate features. Consequently, they might not efficiently convey semantic information throughout various layers of the encoder-decoder architecture. To address these challenges, we propose a new model for semantic segmentation known as the diffusion model with parallel multi-scale branches. This model consists of Parallel Multiscale Diffusion modules (P-MSDiff)
    - 位置：artifact abs_f11a40588f94e2421a295509 chars:0-797
  - P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation：https://arxiv.org/pdf/2405.20443
    - 引文：and a Cross-Bridge Linear Attention mechanism (CBLA). P-MSDiff enhances the understanding of semantic information across multiple levels of granularity and detects repetitive distribution data through the integration of recursive denoising branches. It further facilitates the amalgamation of data by connecting relevant branches to the primary framework to enable concurrent denoising. Furthermore, within the interconnected transformer architecture, the LA module has been substituted with the CBLA module. This module integrates a semidefinite matrix linked to the query into the dot product computation of keys and values. This integration enables the adaptation of queries within the LA framework. This adjustment enhances the structure for multi-head attention computation, leading to enhanced
    - 位置：artifact abs_f11a40588f94e2421a295509 chars:798-1597
  - P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation：https://arxiv.org/pdf/2405.20443
    - 引文：network performance and CBLA is a plug-and-play module. Our model demonstrates superior performance based on the J1 metric on both the UAVid and Vaihingen Building datasets, showing improvements of 1.60% and 1.40% over strong baseline models, respectively.
    - 位置：artifact abs_f11a40588f94e2421a295509 chars:1598-1854

### card_26ce37ad96727b257f47ccbd · GRU-Net: Gaussian Attention Aided Dense Skip Connection Based MultiResUNet for Breast Histopathology Image Segmentation

- 查新点：NP-1
- 主要贡献：提出用于乳腺组织病理图像分割的改进 MultiResU-Net，结合高斯分布注意力模块与受控密集残差块，以利用文本信息并控制编码器到解码器的特征传递。
- 相关性：0.78
- 置信度：0.98
- 来源：
  - GRU-Net: Gaussian Attention Aided Dense Skip Connection Based MultiResUNet for Breast Histopathology Image Segmentation：https://arxiv.org/pdf/2406.08604
    - 引文：Breast cancer is a major global health concern. Pathologists face challenges in analyzing complex features from pathological images, which is a time-consuming and labor-intensive task. Therefore, efficient computer-based diagnostic tools are needed for early detection and treatment planning. This paper presents a modified version of MultiResU-Net for histopathology image segmentation, which is selected as the backbone for its ability to analyze and segment complex features at multiple scales and ensure effective feature flow via skip connections. The modified version also utilizes the Gaussian distribution-based Attention Module (GdAM) to incorporate histopathology-relevant text information in a Gaussian distribution. The sampled features from the Gaussian text feature-guided distribution
    - 位置：artifact abs_109fc3b2bee1516b39069ed5 chars:0-799
  - GRU-Net: Gaussian Attention Aided Dense Skip Connection Based MultiResUNet for Breast Histopathology Image Segmentation：https://arxiv.org/pdf/2406.08604
    - 引文：highlight specific spatial regions based on prior knowledge. Finally, using the Controlled Dense Residual Block (CDRB) on skip connections of MultiResU-Net, the information is transferred from the encoder layers to the decoder layers in a controlled manner using a scaling parameter derived from the extracted spatial features. We validate our approach on two diverse breast cancer histopathology image datasets: TNBC and MonuSeg, demonstrating superior segmentation performance compared to state-of-the-art methods. The code for our proposed model is available on https://github.com/AyushRoy2001/GRU-Net.
    - 位置：artifact abs_109fc3b2bee1516b39069ed5 chars:800-1405

### card_1193e01103ffe828815490a3 · SAR2Agri: Learning SAR Intensity Representations for Agricultural Monitoring

- 查新点：NP-1
- 主要贡献：提出仅使用SAR强度影像进行农业应用的自监督学习流程，并通过掩码与课程学习改进时间预训练任务，以增强模型对SAR物候特征的捕捉能力。
- 相关性：0.78
- 置信度：0.98
- 来源：
  - SAR2Agri: Learning SAR Intensity Representations for Agricultural Monitoring：https://arxiv.org/pdf/2608.11142
    - 引文：introduced phenology inspired temporal pretext tasks with optical imagery which has shown strong performance on agricultural downstream tasks. In this work, we propose the first self-supervised learning pipeline focused on using only SAR intensity imagery for agricultural applications. We improve the temporal pretext tasks through masking and curriculum learning to enhance the pretraining pipeline's ability to capture phenological features from SAR. On the SICKLE benchmark, our final model achieves 84.9% IoU on crop type mapping, outperforming optical baselines (by 15.3 pt) and existing SAR baselines (by 2.2 pt), demonstrating the effectiveness of our proposed pipeline for pretraining SAR intensity encoders for agricultural monitoring.
    - 位置：artifact abs_9376b6c8864c5bd6524d0cf3 chars:796-1541

### card_f2c51cfeaca0b1a56bda3c7c · When Less Is More: A Controlled Benchmark of Lightweight CNNs for Satellite Land-Cover Segmentation on DeepGlobe

- 查新点：NP-1
- 主要贡献：在DeepGlobe土地覆盖分类数据集上，对VGG16、MobileNetV2、InceptionV3、AlexNet和CNN进行受控比较，并通过逐步优化实验考察正则化、迁移学习和网络深度对分割表现的影响；结果显示轻量级MobileNetV2取得最高总体准确率和平均交并比。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - When Less Is More: A Controlled Benchmark of Lightweight CNNs for Satellite Land-Cover Segmentation on DeepGlobe：https://arxiv.org/pdf/2607.23024
    - 引文：High-resolution satellite imagery is the backbone of good land-cover classification, and without that, environmental monitoring, urban planning, and sustainable resource management all fall short. Deep learning architectures perform well in semantic segmentation, but the efficiency-accuracy trade-off across classical convolutional encoders is not well quantified under controlled, reproducible conditions. This study compares five architectures VGG16, MobileNetV2, InceptionV3, AlexNet, and CNN on the DeepGlobe Land Cover Classification dataset using three progressively optimized iterations to isolate regularisation, transfer learning, and architectural depth. To ensure performance differentials reflect architectural properties, all experiments used identical preprocessing, hyperparameter,
    - 位置：artifact abs_079befa2124308b5ac9206cb chars:0-797
  - When Less Is More: A Controlled Benchmark of Lightweight CNNs for Satellite Land-Cover Segmentation on DeepGlobe：https://arxiv.org/pdf/2607.23024
    - 引文：and training protocols without data augmentation or class-imbalance correction. At 24.98 MB, MobileNetV2_v1 had the highest overall accuracy (0.7906) and mean Intersection over Union (0.4625), outperforming deeper alternatives like InceptionV3_v2 (125.17 MB, accuracy 0.7610) and VGG16_v2 (71.13 MB, accuracy 0.7653). Class-wise analysis showed strength in urban, agricultural, and water categories, but rangeland-barren confusion showed that architectural optimization alone cannot optimize spectrally similar minority classes. Strong spatial generalization and crisp boundary delineation were confirmed on held-out test imagery, validating operational applicability. These results show that lightweight, transfer-learned models can match or outperform deeper models in resource-constrained
    - 位置：artifact abs_079befa2124308b5ac9206cb chars:798-1589
  - When Less Is More: A Controlled Benchmark of Lightweight CNNs for Satellite Land-Cover Segmentation on DeepGlobe：https://arxiv.org/pdf/2607.23024
    - 引文：remote-sensing environments, enabling scalable land-cover mapping.
    - 位置：artifact abs_079befa2124308b5ac9206cb chars:1590-1656

### card_0b59ec14216a603189faff68 · Scalable Bayesian Spatial Mixture Modelling for Remote Sensing Image Segmentation

- 查新点：NP-1
- 主要贡献：提出POTTERS，一种用于遥感图像分割的贝叶斯空间混合建模方法，通过扩展Potts模型、利用既有标注数据构建先验，并采用变分推断实现大图像的可扩展分析与不确定性量化。
- 相关性：0.48
- 置信度：0.97
- 来源：
  - Scalable Bayesian Spatial Mixture Modelling for Remote Sensing Image Segmentation：https://arxiv.org/pdf/2606.29448
    - 引文：Accurate and scalable land cover classification is essential for global conservation monitoring and policy-making. While remote sensing images provide a cost-effective alternative to ground surveys, current methods often lack principled uncertainty quantification and require substantial labelled data, limiting their usability and reliability in new regions with distribution shifts. We propose a Bayesian spatial mixture modelling approach for image segmentation, extending the classical Potts model by allowing for a generalised spatial dependence structure and incorporating informative priors estimated from pre-existing labelled data. Our framework, called POTTERS (Potts Model for Enhanced Remote Sensing), enables robust uncertainty quantification, accounts for class interactions, and can
    - 位置：artifact abs_e0260d13be731c1ea0f6cf91 chars:0-797
  - Scalable Bayesian Spatial Mixture Modelling for Remote Sensing Image Segmentation：https://arxiv.org/pdf/2606.29448
    - 引文：detect new clusters in the target region of interest. Crucially, our model does not require labelled data from the target region; instead, it incorporates prior information about the labels from pre-existing externally labelled images. To ensure scalability to large remote sensing images, we develop an efficient variational inference algorithm for posterior approximation. We demonstrate the benefits of our approach in simulation studies and apply it to land cover classification in a case study in Scotland, leveraging publicly available remote sensing data from England.
    - 位置：artifact abs_e0260d13be731c1ea0f6cf91 chars:798-1373

### card_9d381b4a167f7500b7e1b580 · A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet

- 查新点：NP-1
- 主要贡献：提出用于胸腔积液CT图像语义分割的DBIF-AUNet，采用密集嵌套跳跃连接，并结合双域特征解耦、分支交互注意力融合和嵌套深度监督，以提升复杂图像分割表现。
- 相关性：0.82
- 置信度：0.99
- 来源：
  - A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet：https://arxiv.org/pdf/2508.06191
    - 引文：Pleural effusion semantic segmentation can significantly enhance the accuracy and timeliness of clinical diagnosis and treatment by precisely identifying disease severity and lesion areas. Currently, semantic segmentation of pleural effusion CT images faces multiple challenges. These include similar gray levels between effusion and surrounding tissues, blurred edges, and variable morphology. Existing methods often struggle with diverse image variations and complex edges, primarily because direct feature concatenation causes semantic gaps. To address these challenges, we propose the Dual-Branch Interactive Fusion Attention model (DBIF-AUNet). This model constructs a densely nested skip-connection network and innovatively refines the Dual-Domain Feature Disentanglement module (DDFD). The
    - 位置：artifact abs_56ec0b38b0677976a2413e24 chars:0-796
  - A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet：https://arxiv.org/pdf/2508.06191
    - 引文：DDFD module orthogonally decouples the functions of dual-domain modules to achieve multi-scale feature complementarity and enhance characteristics at different levels. Concurrently, we design a Branch Interaction Attention Fusion module (BIAF) that works synergistically with the DDFD. This module dynamically weights and fuses global, local, and frequency band features, thereby improving segmentation robustness. Furthermore, we implement a nested deep supervision mechanism with hierarchical adaptive hybrid loss to effectively address class imbalance. Through validation on 1,622 pleural effusion CT images from Southwest Hospital, DBIF-AUNet achieved IoU and Dice scores of 80.1% and 89.0% respectively. These results outperform state-of-the-art medical image segmentation models U-Net++ and
    - 位置：artifact abs_56ec0b38b0677976a2413e24 chars:797-1593
  - A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet：https://arxiv.org/pdf/2508.06191
    - 引文：Swin-UNet by 5.7%/2.7% and 2.2%/1.5% respectively, demonstrating significant optimization in segmentation accuracy for complex pleural effusion CT images.
    - 位置：artifact abs_56ec0b38b0677976a2413e24 chars:1594-1748

### card_90c0e48a8541be681b8a9169 · Tabular Deep Learning vs Classical Machine Learning for Urban Land Cover Classification

- 查新点：NP-1
- 主要贡献：该文在城市土地覆盖分类任务中，使用统一且可复现的流程比较传统机器学习模型与表格深度学习模型，并报告表格深度学习模型在非线性交互显著且有效处理类别不平衡时可达到或超过传统模型的表现。
- 相关性：0.48
- 置信度：0.98
- 来源：
  - Tabular Deep Learning vs Classical Machine Learning for Urban Land Cover Classification：https://arxiv.org/pdf/2609.19010
    - 引文：Urban Land Cover (ULC) classification plays a crucial role in urban planning, environmental monitoring, and sustainable development. We study this task using the ULC dataset from the UCI Machine Learning Repository, which includes tabular features derived from high-resolution aerial imagery across nine classes (e.g., roads, trees, grass, water). The dataset presents typical remote sensing challenges, including high dimensionality, heterogeneous features, and class imbalance. In a unified, reproducible pipeline, we benchmark classical machine learning models (e.g., Logistic Regression, SVM, Random Forest, XGBoost, CatBoost) against Tabular Deep Learning (TDL) models (TabNet, FT-Transformer, TabTransformer, TabSeq, and 1D CNNs). To address class imbalance, we employ weighted cross-entropy
    - 位置：artifact abs_e7d6f0822d2fe47b8922d55b chars:0-797
  - Tabular Deep Learning vs Classical Machine Learning for Urban Land Cover Classification：https://arxiv.org/pdf/2609.19010
    - 引文：loss for TDL models and evaluate performance using accuracy, macro-precision, macro-recall, macro-F1, AUC-ROC, and confusion matrices. Our results show that while tree ensembles remain strong general baselines, TDL models can match or exceed their performance when non-linear interactions are significant and imbalance handling is effective, providing complementary advantages for urban land cover mapping. See code: https://github.com/mtesha/tdl-vs-ml-urbanlandcover
    - 位置：artifact abs_e7d6f0822d2fe47b8922d55b chars:798-1265

### card_802663fb40bd67697a2e3ad1 · Shared-Pattern Collaborative Network for Multi-Source Remote Sensing Data Classification

- 查新点：NP-2
- 主要贡献：提出用于高光谱与SAR/LiDAR联合分类的共享模式协同网络，通过共享模式协同模块捕获共同空间结构和自适应局部特征，并以区域自适应模态分配器进行空间变化的模态加权融合。
- 相关性：0.72
- 置信度：0.97
- 来源：
  - Shared-Pattern Collaborative Network for Multi-Source Remote Sensing Data Classification：https://arxiv.org/pdf/2611.03069
    - 引文：Multi-source remote sensing data classification has received growing attention recently. However, existing methods still struggle to jointly model long-range contextual dependencies and shared spatial patterns across heterogeneous modalities. To address this issue, we propose a Shared-Pattern Collaborative Network (SPCNet) for HSI and SAR/LiDAR joint classification. To enhance cross-modal collaborative learning, Shared-Pattern Collaborative Block (SPCB) is designed by introducing a shared large-kernel operator and a dynamic convolution branch, enabling the network to capture common spatial structures and content-adaptive local features. Furthermore, Region-Adaptive Modality Allocator (RAMA) is developed to assign spatially varying modality weights for reliable feature fusion. Experiments
    - 位置：artifact abs_b2db976339f63619f14ddb6d chars:0-798
  - Shared-Pattern Collaborative Network for Multi-Source Remote Sensing Data Classification：https://arxiv.org/pdf/2611.03069
    - 引文：on Houston2013, Augsburg, and Houston2018 datasets demonstrate that SPCNet achieves superior classification performance over several state-of-the-art methods. The code will be made publicly available at https://github.com/oucailab/SPCNet
    - 位置：artifact abs_b2db976339f63619f14ddb6d chars:799-1036

### card_6a4efb1207241d9dea3509cc · MQCODet: Modality Quality-Guided Collaborative Optimization for UAV-Based RGB-T Tiny Pedestrian Detection

- 查新点：NP-2
- 主要贡献：提出面向无人机 RGB-T 微小行人检测的模态质量引导协同优化检测器 MQCODet，将跨模态特征融合与目标定位监督协同处理，以应对模态质量不均衡和空间位置错位。
- 相关性：0.25
- 置信度：0.98
- 来源：
  - MQCODet: Modality Quality-Guided Collaborative Optimization for UAV-Based RGB-T Tiny Pedestrian Detection：https://arxiv.org/pdf/2611.28850
    - 引文：Unmanned aerial vehicle (UAV)-based RGB-thermal (RGB-T) remote sensing provides complementary visual and thermal information for pedestrian perception under complex aerial observation conditions. However, detecting tiny pedestrians in UAV-based RGB-T imagery remains challenging due to cross-modal spatial heterogeneity, manifested as modality quality imbalance and spatial position misalignment. Existing RGB-T detectors primarily address these challenges at the feature fusion stage, without establishing an effective coupling between feature fusion and object localization, potentially resulting in suboptimal detection performance. To address this limitation, we introduce a Modality Quality-Guided Collaborative Optimization Detector (MQCODet), which extends modality quality from a fusion
    - 位置：artifact abs_6112f38daa3eb393172144f6 chars:0-794
  - MQCODet: Modality Quality-Guided Collaborative Optimization for UAV-Based RGB-T Tiny Pedestrian Detection：https://arxiv.org/pdf/2611.28850
    - 引文：prior to a localization supervision cue. Specifically, we propose a Dynamic Calibration and Region-Aware Fusion (DCRF) module that progressively refines cross-modal spatial alignment and performs region-aware fusion to generate reliable multi-scale features and a scene-level modality quality prior. We further design an Efficient Contextual Interaction (ECI) encoder to enhance multi-scale feature interaction while preserving fine-grained spatial details. Moreover, we propose a Modality-Aware Adaptive (MAA) loss that incorporates the modality prior and object scale to adaptively balance spatial consistency and geometric similarity for localization supervision. Extensive experiments demonstrate that MQCODet surpasses state-of-the-art methods on two UAV-based RGB-T tiny pedestrian detection
    - 位置：artifact abs_6112f38daa3eb393172144f6 chars:795-1592
  - MQCODet: Modality Quality-Guided Collaborative Optimization for UAV-Based RGB-T Tiny Pedestrian Detection：https://arxiv.org/pdf/2611.28850
    - 引文：benchmarks while achieving real-time inference on the edge platform.
    - 位置：artifact abs_6112f38daa3eb393172144f6 chars:1593-1661

### card_a7c919acbe71966f28b5b7b5 · Centerline-Guided Multi-Class Road Surface Segmentation

- 查新点：NP-2
- 主要贡献：提出中心线引导的多类别道路表面分割框架，通过中心线特征和软概率条件化不同解码器，并以宽度分支提供横向几何信息，联合预测道路表面及其几何结构。
- 相关性：0.35
- 置信度：0.99
- 来源：
  - Centerline-Guided Multi-Class Road Surface Segmentation：https://arxiv.org/pdf/2611.28544
    - 引文：Road-surface extraction from satellite imagery supports geo- graphic mapping, but a binary mask leaves road axes, transverse extent, and junction structure implicit. Learning these proper- ties together is challenging because narrow corridors, merging roads, and occlusions require different geometric cues. We present a centerline-guided multi-class segmentation framework that makes these dependencies explicit. A hierarchical encoder sup- plies shared features, while predicted centerline features and soft probabilities condition specialized regular, intersection, and over- pass decoders. A two-component width branch supplies transverse geometry to regular-surface decoding, and learned feature fusion produces the complete road mask. Unlike independent prediction heads or a fixed union of
    - 位置：artifact abs_550dd56b291ca62ac3dcbb75 chars:0-796
  - Centerline-Guided Multi-Class Road Surface Segmentation：https://arxiv.org/pdf/2611.28544
    - 引文：component masks, this design exchanges geometric information during decoding while retaining separately inspectable outputs. Evaluation of the four-semantic-output con- figuration on CHN6-CUG achieves 65.53% complete-surface IoU, improving on a binary SegFormer-B4 baseline by 1.01 percentage points and reducing false-positive pixels by 11.94%. The results support geometry-aware surface refinement and a richer raster representation for road-map inspection.
    - 位置：artifact abs_550dd56b291ca62ac3dcbb75 chars:797-1256

### card_f8c3d1b3cc5aa22b301c170a · Attention-Guided Sequence Feature Fusion and Mixed-Space Metric Learning for Cross-View Image Sequence Geo-Localization

- 查新点：NP-2
- 主要贡献：提出用于跨视角图像序列地理定位的 ASML 方法，通过序列内容融合抑制冗余并保留地理信息，通过空间特征聚合维持序列空间布局，并以结合特征距离和地理距离的 Geo-InfoNCE 损失进行混合空间度量学习。
- 相关性：0.12
- 置信度：0.99
- 来源：
  - Attention-Guided Sequence Feature Fusion and Mixed-Space Metric Learning for Cross-View Image Sequence Geo-Localization：https://arxiv.org/pdf/2611.12051
    - 引文：Cross-view image sequence geo-localization aims to determine the geographic location of a sequence of ground images by matching it against geo-tagged satellite imagery. Although sequential observations provide complementary scene information, substantial overlap between adjacent images introduces feature redundancy, while conventional fusion strategies may weaken spatial relationships essential for cross-view matching. Therefore, we propose a cross-view image sequence geo-localization method via Attention-guided Sequence fusion and Metric Learning (ASML). Specifically, a Sequential Content Fusion (SCF) module models cross-image feature correlations to suppress redundant content and adaptively preserve geographically informative non-overlapping regions. Next, a Spatial Feature Aggregation
    - 位置：artifact abs_d817a4ace928d5160fc4205d chars:0-798
  - Attention-Guided Sequence Feature Fusion and Mixed-Space Metric Learning for Cross-View Image Sequence Geo-Localization：https://arxiv.org/pdf/2611.12051
    - 引文：(SFA) module is used to capture and aggregate the spatial and semantic information of local features, so as to maintain the spatial layout of the image sequence. Finally, a Geo-InfoNCE loss function is proposed, which comprehensively considers the feature distance and geographic distance for mixed-space metric learning, thus improving the ability of the model to distinguish hard negative samples. A new cross-view image sequence dataset CrossRoad-66K is established to provide more complex scenarios. Extensive experiments and visualizations on the SeqGeo and CrossRoad-66K datasets demonstrate that compared to state-of-the-art (SOTA) methods, the proposed method ASML achieves an improvement of 3.37% and 2.10% at R@1, respectively.
    - 位置：artifact abs_d817a4ace928d5160fc4205d chars:799-1536

### card_be23519d7434df96c12a9e3f · FloodVLM-Pix: Language-Guided Pixel-Level Flood Understanding

- 查新点：NP-2
- 主要贡献：提出 FloodVLM-Pix 及配套的大规模遥感洪水多模态基准，用于语言级洪水理解和像素级洪水分割；模型包含洪水先验模块与多时相洪水像素解码器。
- 相关性：0.28
- 置信度：0.98
- 来源：
  - FloodVLM-Pix: Language-Guided Pixel-Level Flood Understanding：https://arxiv.org/pdf/2610.23377
    - 引文：As climate change intensifies, floods are becoming more frequent and destructive, making accurate flood understanding an urgent priority. However, existing vision-language models perform poorly on flood-related tasks, suffering from attentional bias and inaccurate descriptions of flood magnitude. To bridge this gap, we construct the first large-scale remote sensing flood multi-modal benchmark that supports language-level flood understanding and pixel-level flood segmentation. The benchmark contains 131,200 flood image patches and corresponding 443,100 textual descriptions for flood severity and evolution. Based on this benchmark, we propose FloodVLM-Pix, a language-guided pixel-level flood understanding model that includes a flood prior module and a multi-temporal flood pixel decoder to
    - 位置：artifact abs_27a35c3951ceec5d48d1943b chars:0-797
  - FloodVLM-Pix: Language-Guided Pixel-Level Flood Understanding：https://arxiv.org/pdf/2610.23377
    - 引文：achieve accurate flood understanding. The flood prior module automatically distills sub-region flood spatial priors and inputs priors into FloodVLM-Pix, solving the attentional bias problem in flood language understanding. The flood pixel decoder introduces a novel general-specific feature fusion mechanism to address performance degradation caused by interference (e.g., clouds or mountain shadows) during flood segmentation. Experiments on FloodVL-Pix demonstrate that FloodVLM-Pix improves both flood description quality and pixel-level flood segmentation performance compared with state-of-the-art VLMs and flood segmentation models. Our code and data will be released at https://github.com/Haomiaoyanmeng/FloodPix.
    - 位置：artifact abs_27a35c3951ceec5d48d1943b chars:798-1518

### card_b389d1e8ce53013903bebbc3 · Frequency-Structure Complementary Modeling for Hyperspectral Image Fusion

- 查新点：NP-2
- 主要贡献：提出频率—结构互补建模网络 FSCM-Net，用于高光谱图像融合；通过频率感知依赖学习与结构自适应局部细化，协调空间—光谱表示交互和结构自适应重建。
- 相关性：0.43
- 置信度：0.97
- 来源：
  - Frequency-Structure Complementary Modeling for Hyperspectral Image Fusion：https://arxiv.org/pdf/2611.10413
    - 引文：Existing methods mainly rely on convolutional aggregation or attention-based spatial-spectral interaction. However, conventional feature-domain attention does not explicitly characterize variation patterns along spatial-token and learned latent-channel coordinates, while spatially shared local operators lack the flexibility to adapt neighborhood aggregation to heterogeneous structures. To address these limitations, we propose a Frequency-Structure Complementary Modeling Network (FSCM-Net), which couples frequency-aware dependency learning with structure-adaptive local refinement. Specifically, a Spatial-Spectral Frequency Calibration Attention (SSFCA) module constructs spatial-token affinities from Fourier-interacted query-key representations and builds latent-channel affinities after
    - 位置：artifact abs_8e9e4ab730fa36162d69dc9d chars:0-795
  - Frequency-Structure Complementary Modeling for Hyperspectral Image Fusion：https://arxiv.org/pdf/2611.10413
    - 引文：input-conditioned frequency filtering along learned channel coordinates. The latent-channel response is then calibrated by a learned shared gain and combined with the spatial-token response. Complementarily, a Structure-Coherent Dynamic Feature Fusion (SC-DFF) module combines regularized structure-tensor cues from MSI features with context-modulated HSI detail representations to generate channel- and position-dependent aggregation kernels. This design makes local HSI refinement responsive to smooth regions, edges, and textures while maintaining spectral fidelity. The two modules are progressively integrated within a multiscale encoder-decoder to coordinate representation-level interaction and structure-adaptive reconstruction. Experiments on two simulated benchmarks and one real
    - 位置：artifact abs_8e9e4ab730fa36162d69dc9d chars:796-1585
  - Frequency-Structure Complementary Modeling for Hyperspectral Image Fusion：https://arxiv.org/pdf/2611.10413
    - 引文：remote-sensing dataset demonstrate favorable performance against representative fusion methods in spatial detail reconstruction and spectral preservation.
    - 位置：artifact abs_8e9e4ab730fa36162d69dc9d chars:1586-1740

### card_1e08916db67ee65e927d3276 · PolMamba: Long-wave Infrared Polarimetric Remote Sensing Image Fusion for Vehicle Detection

- 查新点：NP-2
- 主要贡献：提出面向车辆检测的长波红外偏振遥感图像融合模型，利用偏振信息与红外强度的互补性进行跨模态特征融合，并构建数据集评估融合效果及下游检测表现。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - PolMamba: Long-wave Infrared Polarimetric Remote Sensing Image Fusion for Vehicle Detection：https://arxiv.org/pdf/2610.27018
    - 引文：Blurred vehicle contours and low contrast limit detection performance in infrared remote sensing imagery, while existing fusion methods may introduce polarization noise and fail to integrate complementary information effectively. To address these limitations, we propose a Mamba-based infrared polarimetric remote sensing image fusion model. Infrared polarization information reflects surface material properties and geometry, providing complementary information to infrared intensity. The proposed method first combines long-wave infrared total intensity S0 and the degree of linear polarization (DoLP), using a physics-inspired polarization-response proxy and spatial structural continuity to extract guidance features. It then employs bidirectional state space scanning along horizontal,
    - 位置：artifact abs_67693d9671611abd9f501234 chars:0-790
  - PolMamba: Long-wave Infrared Polarimetric Remote Sensing Image Fusion for Vehicle Detection：https://arxiv.org/pdf/2610.27018
    - 引文：vertical, and both diagonal orientations to enable cross-modal feature fusion across the entire image. Prior-guided multi-window structural similarity, reconstruction constraints, and a relative lower-bound loss for polarization saliency are jointly introduced to suppress noise while preserving global background structures and target polarization features. In addition, we construct AIR-LWIR-Pol, a dataset of 1,901 accurately registered image pairs acquired using an airborne division-of-aperture long-wave infrared polarimetric imaging system, and evaluate downstream vehicle detection using YOLO11. The experimental results show that the proposed method outperforms the comparison methods on four fusion metrics, including entropy and structural similarity. Vehicle detection mAP50 and mAP50-95
    - 位置：artifact abs_67693d9671611abd9f501234 chars:791-1590
  - PolMamba: Long-wave Infrared Polarimetric Remote Sensing Image Fusion for Vehicle Detection：https://arxiv.org/pdf/2610.27018
    - 引文：reach 55.0% and 29.4%. These results demonstrate the effectiveness of combining physical priors with state space modeling for long-wave infrared polarization image fusion and support its use for target detection in complex remote sensing scenes.
    - 位置：artifact abs_67693d9671611abd9f501234 chars:1591-1836

### card_ba54b541f7ba172959e99358 · Spectral-Aware Proposal Enhancement for Diffusion-Based Multispectral UAV Multi-Object Tracking

- 查新点：NP-2
- 主要贡献：提出 DSATrack，一种面向多光谱无人机多目标跟踪的扩散引导光谱感知框架，通过光谱编码器将多光谱信息融合进 RPN 分支以生成目标感知提议，并以局部多光谱显著性对精炼后的跟踪置信度进行调节。
- 相关性：0.28
- 置信度：0.99
- 来源：
  - Spectral-Aware Proposal Enhancement for Diffusion-Based Multispectral UAV Multi-Object Tracking：10.1109/LGRS.2026.3742763
    - 引文：Multispectral UAV multi-object tracking (MOT) with oriented bounding boxes remains challenging due to small targets, cluttered backgrounds, and unstable inter-frame associations. Although diffusion-based MOT provides an effective iterative proposal refinement paradigm, existing diffusion-based trackers lack dedicated designs for exploiting multispectral cues in proposal initialization and confidence calibration, limiting tracking robustness in complex UAV scenarios. This letter proposes DSATrack, a diffusion-guided spectral-aware tracking framework for multispectral UAV MOT. Specifically, a lightweight spectral encoder injects multispectral information into the RPN branch through feature fusion, enabling the RPN head to generate high-quality object-aware proposals. These proposals are
    - 位置：artifact abs_dbfdab7be4e2144cc3d634ea chars:0-795
  - Spectral-Aware Proposal Enhancement for Diffusion-Based Multispectral UAV Multi-Object Tracking：10.1109/LGRS.2026.3742763
    - 引文：then injected into the initial proposal set to provide reliable spatial priors for diffusion refinement. Furthermore, a spectral-saliency confidence modulation strategy recalibrates refined tracking confidence according to local multispectral saliency contrast before score thresholding, enhancing spectrally reliable candidates while suppressing unreliable ones. Without modifying the original diffusion refinement head, DSATrack improves both proposal quality and post-refinement candidate selection. Experiments on the MMOT benchmark demonstrate that DSATrack outperforms the adapted DiffusionTrack baseline by 4.6 HOTA, 9.0 MOTA, and 7.7 IDF1 points, showing its effectiveness for multispectral UAV MOT.
    - 位置：artifact abs_dbfdab7be4e2144cc3d634ea chars:796-1503

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 7 | 有证据 |
| NP-2 | 8 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-2 | T-1 | completed | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 16 | 16 | 29 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 16 |
| Validator 通过卡 | 15 |
| 最终 accepted 卡 | 15 |
| 拒绝记录 | 1 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_883cf8899fae9d03cc85b62b | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有剩余卡片均未确认目标组合：有的仅在不同任务中披露密集跳跃连接或报告特定基准上的较好表现，其他卡片的摘要或片段未提及目标影像、UNet++结构或相应比较，不能据此认定存在差异。没有一篇已评文献被确认披露“GF-6丘陵区耕地识别、添加密集跳跃连接的UNet++、且在所比较深度学习模型中最佳”这一完整组合；但现有材料也不足以核实这些文献全文是否涉及相关特征，或目标论文所述性能排序的实验范围，因此无法据此作出新颖性裁定。 | semantic_evidence | 0 | 18 |
| NP-2 | insufficient_evidence | — | 现有保留卡片主要涉及其他模态、任务或评价设置：有的确认了多源融合或互补信息的一般做法，也有道路分割研究报告了IoU提升，但没有一篇已评文献披露目标所述的完整组合——构建光谱单独与光谱—地形融合两类影像用于耕地提取，并证明融合模型相对仅光谱模型的IoU、OA和Kappa均提高。其余卡片对这些具体特征多为摘要或片段未提及、无法确认，不能据此认定存在差异或新颖性。因此，现有证据不足以对该查新点作出新颖性裁定。 | semantic_evidence | 0 | 23 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_39eb2be10d727f13c75cf023 | completed | partially_usable | 已读摘要及正文片段可用于有限比较：该文讨论遥感语义分割，明确介绍其并行多尺度扩散分支、WNetFormer骨干及CBLA机制，并报告在UAVid和Vaihingen数据集上的比较结果。材料未显示GF-6耕地识别，也未披露UNet++或向其添加密集跳跃连接；但这些未提及不能推及全文。性能结果仅适用于该文所述数据集、任务和指标，不能据此判断其他任务上的相对表现。 |
| card_26ce37ad96727b257f47ccbd | completed | partially_usable | 已读摘要及正文片段可用于有限比较：该文明确说明其在 MultiResU-Net 跳跃连接中采用受控密集残差块，并描述密集连接、控制器及信息传递机制；结果部分报告其在乳腺组织病理图像数据集上的分割表现及与若干模型的比较。材料未涉及GF-6遥感耕地识别，也未确认采用UNet++；其性能结果属于不同任务和数据集，不能据此判断目标特征所述模型在相应比较中的表现。 |
| card_1193e01103ffe828815490a3 | completed | partially_usable | 已读材料显示，SAR2Agri提出基于SAR强度影像的农业监测自监督预训练流程，采用时间差预测、未来帧预测、掩码及课程学习，并在SICKLE基准上报告作物类型制图等任务的比较结果。材料可用于比较其SAR农业监测方法及其报告的基准表现；但未见GF-6影像、UNet++或密集跳跃连接的披露，也未提供与目标特征所述丘陵区耕地识别设置相对应的比较。 |
| card_f2c51cfeaca0b1a56bda3c7c | completed | partially_usable | 已读摘要可用于有限比较：该研究使用DeepGlobe土地覆盖分类数据集比较五种卷积架构，并报告MobileNetV2在其比较中取得最高总体准确率和平均交并比。摘要未确认GF-6影像或丘陵区耕地识别，也未说明UNet++及密集跳跃连接机制；其性能结论仅适用于该研究的数据集、模型和评价设置。 |
| card_0b59ec14216a603189faff68 | completed | partially_usable | 已读材料为该文摘要，确认其提出用于遥感图像分割的POTTERS贝叶斯空间混合建模方法，并报告苏格兰土地覆盖分类案例；摘要未提供GF-6耕地识别、UNet++密集跳跃连接或与深度学习模型比较的结果细节。因此可用于有限比较其任务背景和方法概况，不能据此确认这些具体特征是否在全文其他部分出现。 |
| card_9d381b4a167f7500b7e1b580 | completed | partially_usable | 已读摘要可用于有限比较：该文提出用于胸腔积液CT分割的DBIF-AUNet，明确采用密集嵌套跳跃连接，并报告其相较U-Net++和Swin-UNet的分割指标更高。摘要未涉及GF-6影像或耕地识别；也未确认其模型是采用添加密集跳跃连接的UNet++，且其性能比较对象与任务领域不同，不能据此判断目标特征在相应条件下的关系。 |
| card_90c0e48a8541be681b8a9169 | completed | partially_usable | 已读摘要可用于有限比较：该文研究基于高分辨率航空影像派生表格特征的城市土地覆盖分类，并比较传统机器学习与表格深度学习模型，报告后者在特定条件下可匹配或超过传统模型。摘要未确认GF-6耕地识别、UNet++密集跳跃连接机制，也未报告某模型优于所比较深度学习模型；以下判断仅限已读摘要。 |
| card_802663fb40bd67697a2e3ad1 | completed | partially_usable | 已读摘要可用于有限比较：该文提出面向高光谱与SAR/LiDAR联合分类的SPCNet，描述共享空间模式建模及区域自适应模态权重融合，并报告若干数据集上的分类表现。摘要未说明构建光谱单独与光谱—地形两类影像、信息互补机制的具体条件，也未报告与仅光谱模型相比的IoU、OA和Kappa指标；这些细节不能由摘要确认。 |
| card_6a4efb1207241d9dea3509cc | completed | partially_usable | 已读材料可用于有限比较：MQCODet明确采用RGB与热红外双模态特征，进行跨模态对齐、区域可靠性加权融合，并报告检测实验及组件消融结果。其对象、输入模态、任务和评价指标均与耕地提取不同；已读内容未确认光谱与地形特征影像构建，也未报告IoU、OA、Kappa相对于仅光谱模型的比较。 |
| card_a7c919acbe71966f28b5b7b5 | completed | partially_usable | 已读摘要及正文片段可用于有限比较：该文明确描述道路表面分割中的中心线、宽度分支、专门表面分支及学习式融合，并报告相对于二值基线的IoU提升。材料未披露光谱与地形特征构成的耕地识别影像，也未报告OA或Kappa；其任务对象、输入特征和比较设置均不同，不能据此判断这些特征在全文中的情况。 |
| card_f8c3d1b3cc5aa22b301c170a | completed | partially_usable | 已读材料涵盖该文献的任务设定、序列特征融合机制及跨视角地理定位实验，可用于比较其序列图像冗余抑制、空间布局保留和检索性能报告。材料明确其输入为地面图像序列与卫星影像，SCF依据相邻图像局部相关性筛选非重叠特征并重建序列特征图；实验报告R@k等检索指标。已读内容未确认光谱与地形特征融合、耕地提取，也未报告IoU、OA或Kappa及相应的仅光谱对照。 |
| card_be23519d7434df96c12a9e3f | completed | partially_usable | 已读摘要可用于有限比较：确认该文提出面向洪水理解与分割的模型，并采用通用—特定特征融合机制处理云或山影干扰，且报告洪水分割性能提升。摘要未说明光谱与地形特征的组合、耕地提取、两类输入影像的设置，也未报告与仅光谱模型对比的IoU、OA和Kappa，因此这些具体关系仍无法判断。 |
| card_b389d1e8ce53013903bebbc3 | completed | partially_usable | 已读材料为该文摘要，足以确认其提出 FSCM-Net，并以频率感知依赖学习及结构自适应局部细化进行高光谱图像融合；其中 SC-DFF 结合 MSI 的结构张量线索与 HSI 细节表示，实验概述涉及空间细节重建和光谱保持。摘要未确认耕地提取、光谱与地形特征构成的两类输入影像，也未报告与目标指标对应的比较结果；这些判断仅限于已读摘要。 |
| card_1e08916db67ee65e927d3276 | completed | partially_usable | 已读材料为该文摘要，足以确认其提出并评估了融合长波红外总强度与偏振信息的跨模态图像融合方法，且摘要称两类信息具有互补性，并报告了融合指标及下游车辆检测结果。摘要未说明光谱与地形特征、耕地提取，也未报告与仅光谱模型对照的 IoU、OA、Kappa，因此只能用于有限的融合互补机制比较，不能据此判断这些具体特征是否在全文其他部分出现。 |
| card_ba54b541f7ba172959e99358 | completed | partially_usable | 已读摘要确认该文提出用于多光谱无人机多目标跟踪的 DSATrack，并将多光谱信息经特征融合注入 RPN 分支以生成目标感知提议；摘要还报告其相对 DiffusionTrack 基线的 HOTA、MOTA 和 IDF1 提升。材料可用于有限比较其多光谱特征融合及跟踪性能报告，但未确认耕地提取、地形特征互补，或 IoU、OA、Kappa 相对仅光谱模型的比较；这些摘要未涉及的内容不能据此推及全文。 |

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
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| provider.request | NP-1；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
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
| 1 | NP-2 | review.missing_features | stop | not_requested | — | An explicit execution budget denial prevents automatic continuation. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 比较证据不足，尚不能作出新颖性判断

将密集跳跃连接技术引入UNet++用于丘陵区耕地遥感识别，并在所比较的模型中取得最佳识别效果。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有剩余卡片均未确认目标组合：有的仅在不同任务中披露密集跳跃连接或报告特定基准上的较好表现，其他卡片的摘要或片段未提及目标影像、UNet++结构或相应比较，不能据此认定存在差异。没有一篇已评文献被确认披露“GF-6丘陵区耕地识别、添加密集跳跃连接的UNet++、且在所比较深度学习模型中最佳”这一完整组合；但现有材料也不足以核实这些文献全文是否涉及相关特征，或目标论文所述性能排序的实验范围，因此无法据此作出新颖性裁定。  
**置信度：** 0.28  
**报告摘要：** 已有研究涉及遥感影像语义分割、农业监测及分割网络中的密集连接。例如，P-MSDiff采用并行多尺度扩散结构并在UAVid、Vaihingen数据集报告较好表现；GRU-Net则在MultiResU-Net跳跃连接中使用受控密集残差块，但用于乳腺组织病理图像分割。与本查新点所述基于GF-6影像的丘陵区耕地识别及加入密集跳跃连接的UNet++组合相比，这些文献的任务、数据或模型结构并不相同，现有材料未确认其披露该完整组合。由于相关文献全文及目标论文性能比较范围尚未充分核实，目前证据不足以作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_7ee17111df84aa4a9782d695：已读摘要及正文片段可用于有限比较：该文讨论遥感语义分割，明确介绍其并行多尺度扩散分支、WNetFormer骨干及CBLA机制，并报告在UAVid和Vaihingen数据集上的比较结果。材料未显示GF-6耕地识别，也未披露UNet++或向其添加密集跳跃连接；但这些未提及不能推及全文。性能结果仅适用于该文所述数据集、任务和指标，不能据此判断其他任务上的相对表现。
F1：已读实验设置明确使用UAVid与Vaihingen数据集，并描述无人机影像及城市建筑场景；未确认GF-6影像或丘陵区耕地识别条件，因此不足以判断该特征。
F2：正文将WNetFormer作为基础分割模型，并说明加入并行多尺度计算分支及其特征融合；这些片段没有确认UNet++或向其添加密集跳跃连接，故不足以判断该特征，不能仅凭架构不同判为不符。
F3：作者报告其方法在Vaihingen建筑数据集上优于RNDiff，并在UAVid测试集报告最高mIoU；这确认了特定数据集和指标上的较好比较结果，但未证明其在所有比较模型、指标或其他任务条件下均最佳。 (cards: card_39eb2be10d727f13c75cf023)
  - wrk_b459eb0ee0f47bd3dc4fe0c2：已读摘要及正文片段可用于有限比较：该文明确说明其在 MultiResU-Net 跳跃连接中采用受控密集残差块，并描述密集连接、控制器及信息传递机制；结果部分报告其在乳腺组织病理图像数据集上的分割表现及与若干模型的比较。材料未涉及GF-6遥感耕地识别，也未确认采用UNet++；其性能结果属于不同任务和数据集，不能据此判断目标特征所述模型在相应比较中的表现。
F1：已读材料将该文方法定位为乳腺组织病理图像分割，并报告在 MonuSeg、TNBC 数据集上的实验；没有说明GF-6影像或耕地识别，因此该特征关系无法判断。
F2：原文明确在 MultiResU-Net 的编码器—解码器跳跃连接中使用 CDRB，并在 Res path 组件间引入密集连接，确认了密集连接用于跳跃连接信息传递这一部分机制；但该文骨干是 MultiResU-Net，而非 UNet++，故未确认目标特征要求的具体模型组合。
F3：结果部分报告该文提出的方法在其乳腺组织病理数据集上超过若干比较方法，并给出 Dice、IoU 等指标，确认了特定任务和比较范围内的较优表现；但比较对象、数据集及任务均不同，不能确认其在目标特征所指模型比较中的表现。 (cards: card_26ce37ad96727b257f47ccbd)
  - wrk_72a3eab16df6fb63f1315c9d：已读材料显示，SAR2Agri提出基于SAR强度影像的农业监测自监督预训练流程，采用时间差预测、未来帧预测、掩码及课程学习，并在SICKLE基准上报告作物类型制图等任务的比较结果。材料可用于比较其SAR农业监测方法及其报告的基准表现；但未见GF-6影像、UNet++或密集跳跃连接的披露，也未提供与目标特征所述丘陵区耕地识别设置相对应的比较。
F1：已读材料说明该文使用Sentinel-1 SAR强度影像，并以SICKLE数据评估作物类型制图；未确认使用GF-6高分辨率影像，也未确认丘陵区耕地识别这一数据与任务条件，因此不足以判断该特征。
F2：已读材料描述ViT编码器、时间预测任务及UPerNet下游分割头，但没有说明采用UNet++或添加密集跳跃连接；这些材料不足以确认该特征，也不能据此认定不相容。
F3：已读材料报告SAR2Agri在SICKLE作物类型任务上的比较结果，并称其在该基准的作物类型指标上优于所列若干基线；但比较范围和任务设置不同，不能据此确认其在目标特征所指的模型比较中效果最好。 (cards: card_1193e01103ffe828815490a3)
  - wrk_28a34b978da498f6abd74b9a：已读摘要可用于有限比较：该研究使用DeepGlobe土地覆盖分类数据集比较五种卷积架构，并报告MobileNetV2在其比较中取得最高总体准确率和平均交并比。摘要未确认GF-6影像或丘陵区耕地识别，也未说明UNet++及密集跳跃连接机制；其性能结论仅适用于该研究的数据集、模型和评价设置。
F1：摘要明确说明实验使用DeepGlobe土地覆盖分类数据集，但没有确认GF-6影像或丘陵区耕地识别这一数据与任务条件；因此不足以判断该特征，不能据此推及全文。
F2：摘要列出比较的VGG16、MobileNetV2、InceptionV3、AlexNet和CNN，但未说明UNet++或密集跳跃连接的结构机制；仅凭所列架构不足以确认或排除该特征。
F3：摘要直接报告MobileNetV2_v1在该研究比较中取得最高总体准确率和平均交并比，确认了特定数据集与评价指标下的最佳表现；但未确认其在GF-6丘陵区耕地识别任务或其他评价标准下仍最佳。 (cards: card_f2c51cfeaca0b1a56bda3c7c)
  - wrk_8aad37a95f4de0051a5896a6：已读材料为该文摘要，确认其提出用于遥感图像分割的POTTERS贝叶斯空间混合建模方法，并报告苏格兰土地覆盖分类案例；摘要未提供GF-6耕地识别、UNet++密集跳跃连接或与深度学习模型比较的结果细节。因此可用于有限比较其任务背景和方法概况，不能据此确认这些具体特征是否在全文其他部分出现。
F1：摘要说明该文提出遥感图像分割方法，并在苏格兰开展土地覆盖分类案例；未说明使用GF-6影像或进行耕地识别，故已读材料不足以确认该特征。
F2：摘要将该文方法描述为POTTERS贝叶斯空间混合建模，并未说明UNet++或密集跳跃连接的结构机制；仅凭摘要无法确认该特征是否在全文其他部分出现。
F3：摘要报告该方法的模拟研究及苏格兰土地覆盖分类应用，但未给出与深度学习模型的比较或最佳识别效果结果，因此无法判断该特征。 (cards: card_0b59ec14216a603189faff68)
  - wrk_04b62ec014785d42cc78ee55：已读摘要可用于有限比较：该文提出用于胸腔积液CT分割的DBIF-AUNet，明确采用密集嵌套跳跃连接，并报告其相较U-Net++和Swin-UNet的分割指标更高。摘要未涉及GF-6影像或耕地识别；也未确认其模型是采用添加密集跳跃连接的UNet++，且其性能比较对象与任务领域不同，不能据此判断目标特征在相应条件下的关系。
F1：摘要描述的是胸腔积液CT图像分割及DBIF-AUNet，未提及GF-6影像或耕地识别，故不足以判断该特征。
F2：摘要确认该文作者提出的DBIF-AUNet具有密集嵌套跳跃连接，但没有说明该模型是UNet++或在UNet++上添加该连接；因此仅凭连接术语相近不足以确认所需模型机制。
F3：摘要直接报告DBIF-AUNet在胸腔积液CT分割指标上优于U-Net++和Swin-UNet，确认了该文模型在其所述比较中的较好表现；但任务、数据和比较模型范围不同，不能确认其满足耕地识别场景下的比较条件。 (cards: card_9d381b4a167f7500b7e1b580)
  - wrk_4060ee0e74013e3d06c36d56：已读摘要可用于有限比较：该文研究基于高分辨率航空影像派生表格特征的城市土地覆盖分类，并比较传统机器学习与表格深度学习模型，报告后者在特定条件下可匹配或超过传统模型。摘要未确认GF-6耕地识别、UNet++密集跳跃连接机制，也未报告某模型优于所比较深度学习模型；以下判断仅限已读摘要。
F1：摘要确认其任务为城市土地覆盖分类，数据来自UCI且包含高分辨率航空影像派生的表格特征；未确认GF-6影像或耕地识别条件，因此不足以判断该特征。
F2：摘要列出TabNet、FT-Transformer、TabTransformer、TabSeq及1D CNN等表格深度学习模型，但未提及UNet++或密集跳跃连接机制，故不足以判断该特征。
F3：摘要报告表格深度学习模型在特定条件下可匹配或超过树集成模型，但未说明其在所比较深度学习模型中的排名或最佳识别效果，故不足以判断该特征。 (cards: card_90c0e48a8541be681b8a9169)

**原文核验证据：**
  - rev_ev_b814f476b3894d878ddbfdd6 · wrk_7ee17111df84aa4a9782d695 · parsed_1a36d451223418db3f6b8330 [0, 8000): 
P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation



Qi Zhang

  
Guohua Geng

  
Longquan Yan

  
Pengbo Zhou

  
Zhaodi Li

  
Kang Li

  
Qinglin Liu
††thanks: This research was funded by the the National Natural Science Foundation of China (62302393 and 62271393), Key Laboratory Project of Ministry of Culture and Tourism of China (1222000812). Key Research and Development Program of Shaanxi Province (2019GY215, 2021ZDLSF06-04). (Corresponding authors: Guohua Geng).††thanks: Qi Zhang, Guohua Geng, Longquan Yan, Kang Li and Qinglin Liu are with the School of Information Science and Technology, Northwest University, Xi’an, China (email:yin.shang1995@gmail.com; ghgeng@nwu.edu.cn; 18829512640@163.com; likang@nwu.edu.cn; lql@stumail.nwu.edu.cn).††thanks: Pengbo Zhou is with the School of Art and Media, Beijing Normal University, Beijing, China (email: zhoupengbo@bnu.edu.cn).††thanks: Zhaodi Li is with the School of Management, Nanjing Police University, Nanjing, China (email: 826976112@qq.com).


Abstract

    
Diffusion models and multi-scale features are essential components in semantic segmentation tasks that deal with remote-sensing images. They contribute to improved segmentation boundaries and offer significant contextual information. U-net-like architectures are frequently employed in diffusion models for segmentation tasks. These architectural designs include dense skip connections that may pose challenges for interpreting intermediate features. Consequently, they might not efficiently convey semantic information throughout various layers of the encoder-decoder architecture. To address these challenges, we propose a new model for semantic segmentation known as the diffusion model with parallel multi-scale branches. This model consists of Parallel Multiscale Diffusion modules (P-MSDiff) and a Cross-Bridge Linear Attention mechanism (CBLA). P-MSDiff enhances the understanding of semantic information across multiple levels of granularity and detects repetitive distribution data through the integration of recursive denoising branches. It further facilitates the amalgamation of data by connecting relevant branches to the primary framework to enable concurrent denoising. Furthermore, within the interconnected transformer architecture, the LA module has been substituted with the CBLA module. This module integrates a semidefinite matrix linked to the query into the dot product computation of keys and values. This integration enables the adaptation of queries within the LA framework. This adjustment enhances the structure for multi-head attention computation, leading to enhanced network performance and CBLA is a plug-and-play module. Our model demonstrates superior performance based on the J1 metric on both the UAVid and Vaihingen Building datasets, showing improvements of 1.60% and 1.40% over strong baseline models, respectively. Code and models are publicly available at: https://github.com/QiZhangsama/P-MSDiff

  



Index Terms: 
Diffusion model, multi-scale feature extraction, linear attention, remote sensing




I Introduction



Remote sensing image segmentation is a critical research area within remote sensing image processing. Its primary objective is to divide remote sensing imagery into separate semantic regions. The utilization of high-resolution or hyperspectral images for precise delineation provides essential spatial information for various applications such as geological exploration, environmental monitoring, and urban planning. The utilization and implementation of high-resolution remote sensing data are becoming more demanding in terms of accuracy and efficiency due to the progress in satellite and drone technologies. In response, researchers have devised a variety of deep learning-based semantic segmentation algorithms tailored for remote sensing imagery. The effective integration and swift advancement of deep convolutional neural networks (CNNs)[1, 2, 3] have resulted in remarkable performance across a range of tasks, such as image classification[4, 5], image segmentation[6, 7], instance segmentation[8, RN09], image vectorization[10], and object detection[11, 12, 13].




In recent years, advancements in semantic segmentation algorithms have followed three main trajectories. Fully Convolutional Networks (FCNs)[14] and U-net[15] leverage Convolutional Neural Networks (CNNs) for feature extraction in their encoding architectures. These models map interconnected features to semantic information using symmetric or asymmetric decoding structures to achieve accurate pixel-wise localization. On the other hand, frameworks based on transformers[16, 18, 19] break down images into tokens and utilize self-attention[20, 21] mechanisms to dynamically assign different weights to individual elements within the input tokens. This approach enhances the ability to capture long-range dependencies among pixels. In semantic segmentation tasks, the input sequence usually comprises pixels contained in an image, while the output corresponds to the semantic category assigned to each pixel. This is exemplified by models such as GroupViT[22], SETR[23], TransUNet[24], and SegFormer[25]. Diffusion models[26, 27] have demonstrated notable success in image segmentation by iteratively disseminating semantic information throughout images via a diffusion process. This approach aids in capturing contextual relationships among pixels. Throughout this process, the semantic correlation among pixels is taken into account, which enhances the efficiency of pixel-level classification.




To address semantic segmentation tasks across various data types, diffusion models commonly integrate masks into the diffusion process using conditional generative frameworks. Dmitry Baranchuk et al.[28] have suggested a method for extracting semantic information from input images by analyzing the intermediate activation layers of the network during the reverse diffusion process. This approach involves obtaining pixel representations through training on a restricted dataset. However, this inverse process is specifically designed for the original input images, leading to the omission of mask information during the diffusion restoration phase. Wu et al.[29] utilized dynamic conditional encoding to determine state-adaptive conditions for individual sampling steps. They also incorporated a Feature Frequency Parser to reduce the influence of high-frequency noise components in the sampling procedure. Kolbeinsson et al.[30] proposed an end-to-end semantic segmentation diffusion model that improves information capture by incorporating recursive denoising and hierarchical multi-scale enhancement processes. The UNetformer[31] framework incorporates multiple linear attention[32] modules. While these modules effectively decrease computational complexity in comparison to the dot-product attention[33] mechanism, they demonstrate a uniform attention distribution that limits the ability to concentrate on intricate spatial features. Furthermore, the Linear Attention matrix exhibits a relatively low rank, making its linear dot-product computations highly susceptible to input noise, thereby limiting the diversity of features.




The static U-net-like architecture commonly found in diffusion networks restricts the receptive field, hindering the comprehensive gathering of global information. While the U-Net architecture incorporates skip connections to enhance information flow, it is limited in capturing long-range dependencies, which may result in reduced performance for tasks that involve processing extensive dependencies. Furthermore, the encoder-decoder architecture of U-net models depends on larger image dimensions for object detection. Kolbeinsson[30] suggested mitigating model sensitivity to variations in features by incorporating multi-scale inputs; however, the backbone architecture does not include a specific strategy for processing multi-scale inputs.




Addressing the
  - rev_ev_ae700b04f037c3bd35f14239 · wrk_7ee17111df84aa4a9782d695 · parsed_1a36d451223418db3f6b8330 [8000, 16000):  aforementioned concerns, this study presents a parallel multi-scale diffusion model that employs WNetFormer as its foundation. This model replaces the traditional single branch with parallel structures operating at different scales. This approach facilitates hierarchical multi-scale learning and the integration of additional information from branches at each diffusion stage. The methodology is elaborated in Section 3, and subsequent sections include comparative and ablation experiments carried out on the UAVid[34] and Vaihingen Buildings[35] datasets.




The principal contributions of this paper can be summarized as follows:




1) A parallel multi-scale diffusion model with interconnected branches is proposed for denoising, which enhances dimension-specific feature integration.




2) A cross-bridge linear attention mechanism is proposed to dynamically improve the weight distribution of the multi-head attention mechanism.




3) Our model demonstrated state-of-the-art precision metrics on both the UAVid and Vaihingen datasets. Ablation studies have been conducted to validate the effectiveness of our modules.




The subsequent sections of this paper are structured as follows: Section 2 offers a concise review of the current research in remote sensing image segmentation. Section 3 delineates our proposed parallel multi-scale diffusion model and elucidates the fundamental components of our methodology. In Section 4, we provide a detailed analysis of comparative and ablation experiments conducted on our method, along with the presentation of qualitative and quantitative results. Section 5 concludes the study by providing a summary of the findings and presenting suggestions for future research directions in this particular field.






II Related Work



II-A Remote Sensing Image Semantic Segmentation



In recent years, there have been notable advancements in the field of remote sensing imagery due to the progress of semantic segmentation algorithms that are based on deep learning models. Since the inception of Convolutional Neural Network (CNN) architectures for image segmentation applications, researchers have been consistently enhancing the efficiency and effectiveness of models customized for particular downstream tasks and data formats. This includes efforts to tackle end-to-end automatic segmentation challenges through FCNs and U-nets. Furthermore, in order to augment the representational capabilities of networks, dilated convolutions[36, 37] have been utilized to expand the receptive field of individual convolutional operations, thereby incorporating a greater amount of contextual features. The multi-layer structure of dilated convolutions may introduce gridding effects[38]. To address this issue, [39, 40] proposed skip connections to incorporate low-level features into corresponding scale decoder networks. This approach effectively mitigates the loss of detail and spatial resolution resulting from downsampling operations. Moreover, it enhances the model’s capacity to capture terrestrial boundaries and fine structures. In order to reduce the model’s susceptibility to features with different scales, PSPNet[41] and DeepLab[42] have incorporated pyramid pooling modules to encompass a wide array of global information. GAN[43] networks have been implemented to improve the effectiveness and versatility of segmentation models by utilizing adversarial learning. They incorporate conditional generative mechanisms to ensure that both generators and discriminators make optimal use of input data throughout the training and inference processes. This approach leads to semantic segmentation results that closely mimic real labels. Recent research has investigated various self-attention mechanisms in models such as Vision Transformer (VIT)[16], DETR[44], and TransUnet[45]. These mechanisms aim to capture the relevance of categories and positions among image pixel tokens, enabling the learning of long-distance dependencies for segmentation tasks to uphold global semantic coherence.




In contrast to natural image segmentation tasks, remote sensing imagery poses notable challenges because of its high resolution and intricate land cover categories. These challenges are further compounded by the extensive incorporation of both distant and proximate information. Consequently, given the significant scale variations and stylistic diversity observed across various geographical regions, UAVFormer[46] has introduced an approach that utilizes a multi-head self-attention transformer with aggregating windows. This method aims to dynamically integrate contextual and local information to alleviate semantic ambiguities. UNetFormer[31] employs a global-local attention mechanism to capture information within the decoder, thereby improving the delineation of semantic segmentation boundaries in remote sensing images. Moreover, RNDiff[30] introduced a hierarchical multi-scale recursive diffusion model to tackle significant scale variations, leading to cutting-edge outcomes.






II-B Diffusion Model



Denoising Diffusion Probabilistic Models (DDPMs)[26] are generative models that have the ability to generate high-quality samples. Recent studies have shown the superior performance of these models compared to other types of generative models[47]. This has resulted in their extensive utilization in current research spanning various domains including image generation[48], image editing[49], text analysis[50], and speech recognition[51].



 Refer to caption 
Fig. 1: The overall framework of the P-MSDiff network. The network architecture comprises the WNetFormer core in the upper section and smaller parallel computational branches in the lower section. Feature fusion at consistent scales is denoted by black arrows. The Cross-Bridge Linear Attention (CBLA) mechanism is integrated into each module within the intermediary encoding and decoding structures to improve self-attention.


Diffusion models are primarily comprised of two stages: a forward noising process and a reverse denoising process. In the forward process  q({x}_{1}:T|{x}_{0}) , Gaussian noise is gradually introduced to the image using a Markov chain determined by  \beta_{1},\ldots,\beta_{T} , thereby transforming the initial data into an isotropic Gaussian distribution through a fixed-step  T  noise diffusion mechanism. The process of gradual forward diffusion can be defined as follows:







	
 q(\mathbf{x}_{1:T}\mid\mathbf{x}_{0})=\prod_{t=1}^{T}q(\mathbf{x}_{t}\mid\mathbf{x}_{t-1}) 	
	
(1)	








	
 q(\mathbf{x}_{t}\mid\mathbf{x}_{t-1})=\mathcal{N}\left(\mathbf{x}_{t};\sqrt{1-\beta_{t}\mathbf{x}_{t-1}},\beta_{t}\mathbf{I}\right) 	
	
(2)	





Wherein  \beta_{t}\in(0,1)  represents the variance,  x_{1},\ldots,x_{T}  are latent variables, and  T  denotes the time steps.




During the denoising procedure of reverse diffusion, the elimination of noise is progressively acquired by the Markov chain of the joint distribution  p_{\theta}(x_{0:T}) , expressed as:







	
 p_{\theta}(\mathbf{x}_{0:T})=p_{\theta}(\mathbf{x}_{T})\prod_{t=1}^{T}p_{\theta}(\mathbf{x}_{t-1}\mid\mathbf{x}_{t}) 	
	
(3)	








	
 p_{\theta}(\mathbf{x}_{t-1}\mid\mathbf{x}_{t})=\mathcal{N}\left(\mathbf{x}_{t-1};\mu_{\theta}(\mathbf{x}_{t},t),\mathbf{\Sigma}_{\theta}(\mathbf{x}_{t},t)\right) 	
	
(4)	





Classical diffusion theory is commonly utilized for high-quality generative tasks. However, the significant increase in computational power consumption has prompted researchers to predominantly leverage its pre-trained weights for downstream tasks that share similar data types. This preference substantially limits the utilization of diffusion models in the context of remote sensing image prediction. RNDiff[30] incorporates spatial and semantic features extracted from CNNs as conditional embeddings in the diffusion process. This approach pioneers an end-to-end semantic segmentation model for diffusion, which is trained from the beginning, thereby a
  - rev_ev_eed70fb273e21fbdee4091fa · wrk_7ee17111df84aa4a9782d695 · parsed_1a36d451223418db3f6b8330 [16000, 24000): iding in remote sensing image segmentation by reducing noise. Our study extends the RNDiff by using it as a baseline and improving denoising performance through a stacked branching approach. Further elaboration on this methodology will be provided in Section 3.






II-C Multi-Branch Structure



Multi-branch architectures represent a prevalent design paradigm in neural networks, distinguished from single-path networks by their additional branches designed to capture differential features from the main network. These features include, but are not limited to, modality[52], depth[53], context[54], edges[55], texture[56], and abstract representations. For instance, in change detection tasks, SNUNet-CD[57] employs a dual-path branch of a Siamese neural network to process satellite land cover images from different years, conducting differential analysis at the terminal stage to derive change prediction probabilities. Feng et al.[58] introduces a multi-branch classification fusion structure with an attention mechanism, adaptively assigning weights based on the discriminative capabilities of different branches. Overall, multi-branch structures are instrumental in extracting and utilizing feature diversity, offering broad applicability in handling multimodal information, hierarchical features, and surrounding contexts.




Multi-branch architectures are a prominent design paradigm in neural networks, characterized by the presence of multiple branches that are intended to capture distinct features from the primary network. These features encompass various aspects such as modality[52], depth[53], context[54], edges[55], texture[56], and abstract representations. For example, in change detection tasks, SNUNet-CD[57] utilizes a dual-path branch of a Siamese neural network to analyze satellite land cover images from different years. It performs a differential analysis at the final stage to generate change prediction probabilities. Feng et al.[58] study presents a multi-branch CNN including attention moudle for hyperspectral image classification that incorporates an adaptive region search. The network features a multi-branch classification fusion structure with an attention mechanism that dynamically assigns weights according to the discriminative abilities of individual branches. Multi-branch structures play a crucial role in extracting and leveraging feature diversity, providing extensive utility in processing multi-modal information, hierarchical features, and contextual surroundings.






II-D Linear Attention (LA)



The self-attention mechanism has shown remarkable versatility and effectiveness in various deep learning models, serving as a fundamental component of the transformer[59] architecture. The performance is improved by incorporating additional weight parameters, enabling the model to dynamically learn attention weights for individual elements within the input sequence. This process efficiently captures the interrelations among the elements of the sequence.




In self-attention mechanisms, the memory and computational costs associated with dot product operations exhibit a quadratic increase in relation to the input size. This phenomenon significantly limits the feasibility of training high-resolution remote sensing images. Shen et al.[32] proposed a linear attention mechanism that accomplishes automatic normalization of  QK^{T}  through accumulated softmax operations. Its form of attention is:







	
 LA(Q,K,V)=softmax_{2}(Q)softmax_{1}(K)^{T}V 	
	
(5)	





The terms  {softmax}_{1}  and  {softmax}_{2}  denote the softmax operations conducted along the first and second dimensions, respectively.



 Refer to caption 
Fig. 2: Training process of remote sensing image diffusion models. The central structure applies  T  steps of noise diffusion to the ground truth, consequently utilizing the diffusion model for  T  steps of denoising training.






III Methods



In this section, we first present the comprehensive framework suggested in this research. This is followed by a detailed explanation of the proposed Parallel Multi-Scale Diffusion (P-MSDiff) structure and the plug-and-play Cross-Bridge Linear Attention (CBLA) module.




III-A Overview



The network model proposed, P-MSDiffNet, is illustrated in Figure 1. The framework is built upon the RNDiff model, with the incorporation of parallel multi-scale computational branches integrated into its backbone structure, WNetFormer. Subsequently, the linear self-attention mechanism in the transformer architecture is replaced with the plug-and-play Cross-Bridge Linear Attention (CBLA) module. Ultimately, a composite loss function is utilized to train the proposed framework.






III-B Background Of Semantic Segmentation Diffusion



To support semantic segmentation tasks for remote sensing imagery, we introduce the input image  Img  and its associated segmentation mask  M , denoted at time step  t\in[0,T] . Therefore, the gaussian noise introduced at each time step  t  can be expressed as:







	
 N_{t}=\mathcal{N}(0,\beta_{t}\mathbf{I}) 	
	
(6)	





The mask produced by the forward diffusion at time step  t  can be characterized as:







	
 q(M_{t}\mid M_{t-1})=M_{t-1}+N(0,\beta_{t}\mathbf{I}) 	
	
(7)	





The noise schedule  \beta_{t}  is linearly correlated with  t .







	
 \beta_{t}=\delta(t) 	
	
(8)	





During the reverse process, for each denoising step, the model  D  is trained as follows:







	
 D(t-1|t,Img,M_{t})\approx M_{t}-M_{t-1} 	
	
(9)	





This, in turn, results in a recursive process:







	
 M_{0}\approx M_{T}-D(T-1\mid T,Img,M_{t})-\cdots-D(0\mid 1,Img,M_{1}) 	
	
(10)	





Wherein, the  M_{0}  state denotes the segmentation result, while the  M_{T}  state corresponds to pure gaussian noise.




The particular procedures for forward and reverse training are illustrated in Figure 2. Given an original image, along with associated labels and a designated time step denoted as  T , a consistent noising protocol is implemented. This protocol involves perturbing the input labels gradually over  T  steps until they reach a state of pure noise. Throughout each stage of the diffusion process, the diffusion model acquires image representations to assess the noise level of the mask, consequently recovering the labels to generate segmentation predictions.






III-C Parallel Multi-Scale Diffusion (P-MSDiff)



Specifically, a variant of UnetFormer, named WNetFormer, is utilized as the foundational segmentation model, replicating the structure outlined in Section 2. This network is equipped with dual inputs, enabling the simultaneous processing of RGB images and noise masks. WNetFormer integrates a hybrid model of residual convolution and linear self-attention mechanisms to capture contextual and detailed information within objects of varying resolution sizes.




WNetFormer employs ResNet50 as its encoder, establishing a network with a ”W” shape by integrating a four-stage encoding design with a fully symmetrical decoding structure. This configuration exhibits similarities with UNet-like networks by consolidating category and semantic information in the deep encoding feature space and gradually recovering size and intricate details in the decoding phase. During the diffusion stage, the image embeddings and mask embeddings are integrated to create a dual input for the network.




During the training phase, RNDiff integrates RGB images at three distinct scales as inputs, and then utilizes the diffusion model to refine the initial outputs for accurate category prediction. Nevertheless, during the processing of the coarse outputs, only single-scale contextual information is incorporated, mainly originating from the noise simulation phase of the model. In the context of remote sensing imagery encompassing vast areas and intricate spatial arrangements, the utilization of multi-scale noise learning has the capability to identify nuanced characteristics and contextual hints during th
  - rev_ev_3387a12599b7a3ffc9a65209 · wrk_7ee17111df84aa4a9782d695 · parsed_1a36d451223418db3f6b8330 [24000, 32000): e restoration procedure. This approach consequently improves the efficacy and resilience of the model in managing scenarios involving multiple categories and varying scales.




Convolutional Neural Networks (CNNs) demonstrate a preference for processing noise in isolation rather than concurrently managing noise and semantic information. The filter structures within each layer of convolution can autonomously execute denoising functions, whereas the depiction of land cover categories’ distribution relies solely on deep features. Consequently, structures have been devised to specifically handle noise processing at various scales. As depicted in Figure 1, a WNetFormer network at a 1/2 scale was utilized as a parallel branch, serving as a substructure of the WNetFormer network. In contrast to the baseline configuration, when presented with a coarse output characterized by C and N denoting the number of channels and categories, and H and W representing height and width, the initial step involves linearly reducing it to a scale of (1/8)H×(1/8)W. This reduction results in a feature size for the input that is half the size of the original network. This is succeeded by three symmetrical sets of downsampling and upsampling layers. During the process of upsampling, the regenerated features at scales of 1/32, 1/16, and 1/8 are successively integrated with the corresponding dimensions of the primary backbone via concatenation and dimension reduction. This parallel denoising branch has the capability to directly handle small-sized input masks without necessitating any feature transformation. This feature enables the independent learning of low-resolution noise patterns.




Ultimately, the decoding segments of the branches are concatenated with those of WNetFormer, followed by the diffusion process, which can be described as follows:







	
 C_{i}=[W_{i}:B_{i}] 	
	
(11)	





Wherein  W_{i}  denotes the  i-th  decoding stage of WNetFormer and  B_{i}  represents the  i-th  decoding stage of the branch, with  i\in[1:3]  in the 1/2 scale branch structure.




By utilizing a model with a consistent architecture as the branch, the model’s fitting capability and generalization performance are minimally impacted by the multi-branch structure during the recursive denoising training process. Likewise, a parallel 1/4 scale branch was constructed; nevertheless, the excessively small scale of information processed resulted in the lack of positive effects in the feature fusion process. Comprehensive findings and analyses will be delineated in Section 4.5.




The improved multi-branch structure preserves an end-to-end network model configuration, enabling it to follow the original diffusion model’s training protocol consistently throughout the training process. This adaptable adjustment can be considered a universal enhancement strategy for diffusion networks, rendering it widely applicable to analogous tasks and associated models.






 Refer to caption 
((a)) 



 Refer to caption 
((b)) 



Fig. 3: A comparison of the LA module and the CBLA module. Each box symbolizes an input, output, or intermediate matrix. The symbol  \rho  is utilized to indicate normalization through the softmax function.  N ,  d ,  d_{k} , and  d_{v}  denote the magnitude of the input and the dimensions of the input, keys, and values, respectively.





III-D Cross-Bridge Linear Attention(CBLA)



The linear attention[32] mechanism accomplishes automatic normalization by employing cumulative softmax operations. It has been theoretically demonstrated to be equally efficient as dot-product attention. The attention formulation is presented as follows:







	
 LA(Q,K,V)=softmax_{2}(Q)softmax_{1}(K)^{T}V 	
	
(12)	





The configuration of Linear Attention (LA) is illustrated in Figure 3 (a). By linearly aggregating keys (K) along with values (V), LA avoids dot-product aggregation method with queries (Q), thereby accomplishing dimensionality reduction within module  G . Nevertheless, the transformation from  QK^{T}  to  K^{T}V  overlooks the incorporation of adaptive attention towards query features. While queries are ultimately aggregated with  G  based on weights, the dimensionality reduction in  G  may not guarantee the preservation of all global contextual information. Certain essential features may be compromised as a result of dimensionality reduction, features that are pivotal for comprehending global information. This situation may result in specific challenges in the model’s management of worldwide connections.




This paper addresses a significant gap in linear attention (LA) by introducing a cross-bridge linear attention mechanism that incorporates query self-attention. This mechanism enhances aggregation computations by creating an intermediate self-attention matrix for  Q  to interact with the  K  and  V  matrices. The paper introduces the intermediate value  Q^{\prime}  to measure the self-similarity of queries, referred to as the self-attention bridge of  Q , which is mathematically expressed as:







	
 Q^{\prime}=softmax_{2}(Q)^{T}softmax_{2}(Q) 	
	
(13)	





As illustrated in Figure 3 (b), the CBLA attention mechanism involves the transformation of input feature vectors through three linear layers to generate  query(Q) ,  key(K) , and  value(V)  representations. Subsequently, a positive semi-definite matrix  Q^{\prime}  is generated by performing the dot product operation between  Q  and its transpose, which captures the self-attention expressions of  Q . During the process of linear aggregation of  K  and values  V , the dot product operation is initially conducted between  K  and  Q^{\prime} , and subsequently with  V . As the dimension of  Q^{\prime}  is  n\texttimes n , it does not affect the final matrix calculation dimension in the computation of  KTQ^{\prime}V . The computational process can be articulated as follows:







	
 CBLA(Q,K,V)=softmax_{2}(Q)softmax_{1}(K)^{T}Q^{\prime}V 	
	
(14)	





For the input feature map  X , the module flattens it into a matrix  X\in\mathbb{R}^{n_{h\times w}\times d} , applies the CBLA attention mechanism, and reshapes the result into  h\times w\times d_{v} .






III-E Loss Function



The diffusion network model employed for iterative noise restoration facilitates end-to-end training of the process, starting from Gaussian noise to the predicted outcomes. To simultaneously address noise restoration and measure segmentation standards, mean squared error (MSE) and cross-entropy functions are commonly utilized as the loss functions for the diffusion model.







	
 \mathcal{L}_{diff}=\mathcal{L}_{mse}+\mathcal{L}_{ce} 	
	
(15)	





The specific forms of  \mathcal{L}_{mse}  and  \mathcal{L}_{ce}  are as follows:







	
 \mathcal{L}_{mse}=\dfrac{1}{N}\sum_{i=1}^{N}\left(n_{i}^{gt}-n_{i}^{p}\right.)^{2} 	
	
(16)	








	
 \mathcal{L}_{ce}=-\frac{1}{N}\sum_{i=1}^{N}\sum_{c=1}^{C}y_{i,c}\log(\hat{y}_{i,c}) 	
	
(17)	





Wherein,  n^{gt}  denotes the standard-added noise,  n^{p}  represents the noise prediction,  N  signifies the total number of pixels in the image, and  C  denotes the preset classes in the segmentation.




Nevertheless, the allocation of land cover categories in remote sensing images frequently demonstrates class imbalance, resulting in a long-tail effect. To address segmentation errors resulting from imbalanced class distribution, we utilize the Dice loss as a supplementary loss function in formulating a composite loss. The formula for the Dice loss is as follows:







	
 \mathcal{L}_{dice}=1-\frac{1}{C}\sum_{c=1}^{C}\frac{2\times\sum_{i}^{N}\hat{y}_{i,c}\times y_{i,c}}{\sum_{i}^{N}\hat{y}_{i,c}^{2}+\sum_{i}^{N}y_{i,c}^{2}} 	
	
(18)	





Hence, the composite loss can be expressed as:







	
 \mathcal{L}_{diff}=\mathcal{L}_{mse}+\lambda\mathcal{L}_{ce}+(1-\lambda)\mathcal{L}_{dice} 	
	
(19)	





In this study, the experimental set value for  \lambda  is 0.2.








IV Experiments



To assess the effectivenes
  - rev_ev_9c6e5233361ec150e047a3c0 · wrk_7ee17111df84aa4a9782d695 · parsed_1a36d451223418db3f6b8330 [32000, 40000): s of our proposed methodology, comprehensive experiments were carried out using the publicly accessible UAVid and Vaihingen segmentation datasets. In this section, an overview of the datasets and experimental setups is presented. Subsequently, comparative experiments were conducted on both datasets, along with a comprehensive presentation of the qualitative outcomes obtained from different comparative methodologies. Subsequently, the datasets were subjected to comprehensive ablation experiments.




IV-A Experimental setting



IV-A1 DATASETS



Comparative and ablation experiments were performed on two publicly available datasets, namely the UAVid dataset and the Vaihingen dataset.




The UAVid dataset consists of 30 video sequences and is a high-resolution drone semantic segmentation dataset. The sequences encompass 420 high-resolution images captured at a 4K resolution from an oblique perspective. This dataset comprises 200 images for training, 70 for validation, and 150 for testing purposes. The dataset has been classified into eight semantic classes, namely buildings, roads, trees, low vegetation, moving cars, static cars, people, and others, to facilitate semantic segmentation tasks.




The Vaihingen dataset showcases urban scenes from an aerial viewpoint, encompassing a variety of detached and small multi-story buildings. The dataset comprises 33 remote sensing images of different dimensions, encompassing near-infrared, red, and green bands. For the experiments, the dataset was divided into 168 images of equal dimensions. The initial 100 images were allocated for training purposes, while the remaining 68 images were reserved for testing to assess the model’s performance. In the process of categorization, we have designated the main buildings as the exclusive focus of recognition, while all other categories have been grouped together as a background class.






IV-A2 Evaluation Metrics



The Intersection over Union (IoU) metric, also referred to as the Jaccard Index, was implemented for semantic segmentation. This metric includes the calculation of the mean IoU (mIoU) across all categories.







	
 IoU=\frac{TP}{TP+FP+FN} 	
	
(20)	








	
 mIoU=\frac{1}{N}\sum_{i=1}^{N}\frac{TP_{i}}{TP_{i}+FP_{i}+FN}_{i} 	
	
(21)	





Simultaneously, we utilized the F1-score as an additional metric.







	
 F1=\frac{2TP}{2TP+FP+FN} 	
	
(22)	





In this context,  TP  (True Positive) represents correctly identified positives,  FP  (False Positive) indicates incorrectly identified positives,  FN  (False Negative) denotes incorrectly identified negatives, and  N  denotes the total number of classes within the dataset.






IV-A3 Diffusion structure



Diffusion structure plays a crucial role in determining the final segmentation outcomes, especially in the context of developing multi-branch networks. We have minimized structural deviation to align with established parameters through the creation of the WNetFormer network. This network integrates the CBLA module along with its half-scale submodules. The structure proposed in this study does not hinder the primary training process of the diffusion model. It offers a thorough demonstration of the effectiveness of the CBLA module and P-MSDiff when compared to the baseline. Moreover, quarter-scale submodules were implemented to streamline the development of varied multi-branch network structures, and the appropriateness of scaling branches was investigated through ablation studies.






IV-A4 Training Details



The training of diffusion models usually requires longer time steps for optimization. The empirical parameters defining the baseline have undergone experimental validation by RNdiff, which has resulted in the selection of a time step of 128. To augment the training dataset, we utilized random horizontal flips (50%) and made adjustments to brightness, contrast, saturation, and hue. The models were implemented and trained utilizing the PyTorch framework on an AMD Ryzen 9 5950X with 64GB RAM and an NVIDIA GeForce RTX 3090. The training process spanned 100 epochs with a batch size of 4. The AdamW optimizer was employed with an initial learning rate of  10^{-5} . It utilized a cosine annealing strategy for adjusting the learning rate, resetting to the initial rate after every 10 epochs, and implementing a weight decay of 0.01. High-definition input images were segmented with overlap. Subsequently, both the original images and labels were organized into batches of size 512×512 for network training. Our training experiments have demonstrated that the proposed model can achieve convergence and the expected segmentation results within 80 epochs.








IV-B Binary segmentation



In this section, experiments are conducted on the Vaihingen Buildings dataset to evaluate the effectiveness of the proposed approach. Following the segmentation of the original remote sensing images, buildings located at the center of each batch are assigned as the target category, while the remaining areas are classified as background. This approach effectively simulates a binary segmentation problem. Despite the simplistic nature of this categorical approach, the intricate scenes within the dataset present substantial challenges to our model. The results from both quantitative and qualitative analyses indicate that our approach attains superior performance in the binary segmentation task using the Vaihingen Buildings dataset.




IV-B1 Comparative Methods



In order to assess the efficacy of our methodology, we conduct a comparative analysis with five traditional semantic segmentation algorithms designed for remote sensing imagery in this experimental section.




Deep Structured Active Contours (DSAC)[60] incorporates prior knowledge and constraints into the segmentation process using a CNN framework. It utilizes a polygon model that is based on constraints and priors, which is designed for end-to-end training.




Trainable Deep Active Contours (TDAC)[61] establishes an automated image segmentation framework through the integration of Trainable Deep Active Contours with a CNN, enabling a seamless and adaptive segmentation procedure.




DARNet[62] utilizes a deep convolutional neural network as its foundational framework for the prediction of energy maps. These energy maps are then employed to derive energy functions for the purpose of image segmentation.




SegDiff[63] presents the integration of diffusion models with U-Net for iterative semantic segmentation of remote sensing imagery, demonstrating the efficacy of diffusion-based approaches in this field.




RNDiff[30] integrates the transformer architecture to establish the WNetFormer framework for recursive diffusion, yielding notable segmentation outcomes through its pioneering methodology.



 Refer to caption 
Fig. 4: Visualization on the Vaihingen Buildings dataset. Our method exhibits more standard edges and achieves results closer to the ground truth labels in the recognition of main buildings, presenting a more precise visual performance compared to CNN networks and other diffusion models.


Our model consists of several key components: The Time Step Encoding Module, which documents the correlation between diffusion times and model weights, and then incorporates this information into the encoding phase; the CNN-Transformer Encoder Architecture, which operates simultaneously during both the image encoding and segmentation mask encoding phases; the Decoding Process, which is closely integrated with the encoding phase, progressively upsamples while incorporating lower-dimensional features from the encoder of the same resolution; the Cross-Bridge Linear Attention (CBLA) Module, which is embedded in each downsampling stage of the encoder and each upsampling stage of the decoder; Sub-branches, with fewer structural layers, reconstruct the core of the encoder-decoder architecture, merging with the main framework at different points in the decoding process.






IV-
  - rev_ev_48995f644fcf6ee08392c086 · wrk_7ee17111df84aa4a9782d695 · parsed_1a36d451223418db3f6b8330 [40000, 48000): B2 Quantitative Results



Table I illustrates the binary segmentation performance on the Vaihingen buildings dataset. In contrast to tasks involving multiple categories, our primary focus lies in the segmentation of central buildings. We utilize mIoU and F1 metrics to measure the accuracy of the primary subject exclusively, highlighting the highest accuracies in bold.




A comparative analysis of the quantitative outcomes obtained from the methods mentioned above indicates that algorithms utilizing CNN structures, including DSAC, TDAC, and DARNet, demonstrate subpar performance in the identification of primary subjects. The limitations observed can be attributed to the inherent constraints of networks that rely solely on CNNs. These networks extract profound contextual information mainly through a series of convolution kernels, leading to a confined perceptual field and, consequently, a limited capacity to comprehend global contexts and capture long-range dependencies. When confronted with remote sensing imagery set against intricate backgrounds, convolutional neural networks frequently encounter challenges in distinguishing subtle features and semantic attributes within the images. Consequently, this difficulty results in lower mean Intersection over Union (mIoU) scores.




The SegDiff and RNDiff algorithms exhibit relatively superior performance. SegDiff utilizes the fitting and diffusion mechanisms of noise to effectively improve the CNN’s capacity to detect and conceal intricate backgrounds. RNDiff utilizes transformers to enhance intricate spatial semantic correlations in high-dimensional data, thereby achieving superior segmentation performance through the establishment of supplementary global relationships.




In comparison to RNDiff, our approach demonstrated a 1.40%enhancement in mIoU and a 0.25% rise in F1-score when evaluated on the Vaihingen Buildings dataset. The marginal difference in the F1-score, which reached a final score of 98.93%, is ascribed to the boundary effects that may emerge in binary segmentation tasks when optimization reaches such high levels.




TABLE I: Comparison of various methodologies for analyzing Vaihingen buildings. Results are presented as reported in the respective publication. F1-score was not reported in all original publications.


Method	
mIoU	
F1-score	


DSAC[60]	
84.00	
-	


TDAC[61]	
89.16	
-	


DARNet[62]	
88.24	
-	


SegDiff[63]	
91.12	
95.14	


RNDiff[30]	
92.50	
98.68	


Ours	
93.90	
98.93	



 Refer to caption 
Fig. 5: The segmentation results on the UAVid dataset. The experimental results of this approach are generally similar to RNDiff, showing consistent segmentation errors in large-scale classes. However, in the detection of small-scale objects such as Human, Moving Car and Static Car, it exhibits more precise semantic labeling.


TABLE II: A comparison of various methods on the UAVid test dataset. Each column represents the Intersection over Union (IoU) per respective class, with the rightmost column indicating the mean IoU.


Method	
Building	
Road	
Tree	
 


Low

Vegetation
	
 


Moving

Car
	
 


Static

Car
	
Human	
Clutter	
mIoU	


UAVFormer	
81.5	
67.1	
76.2	
48.5	
62.2	
28.8	
12.5	
48.8	
53.2	


CANet	
86.6	
62.1	
79.3	
78.1	
47.8	
68.3	
19.9	
66.0	
63.5	


BANet	
85.4	
80.7	
78.9	
62.1	
52.8	
69.3	
21.0	
66.6	
64.6	


UNetFormer	
87.4	
81.5	
80.2	
63.5	
73.6	
56.4	
31.0	
68.4	
67.8	


RNDiff	
87.7	
80.1	
79.8	
63.5	
71.2	
60.1	
26.3	
68.3	
67.1	


Ours	
87.0	
81.0	
79.4	
62.9	
73.8	
62.9	
31.9	
67.3	
68.7	






IV-B3 Quantitative Results



Comparative segmentation results of the Vaihingen Buildings dataset are depicted in Figure 4. The analysis indicates a reduced noise distribution and a strong alignment with the real-world scene. Segmentation techniques utilizing CNN, such as DSAC and DARNet, produce noise segmentation outcomes that are irregular and more fragmented, characterized by rounded corners. While these methods generally differentiate between the primary building structures and other background elements, they notably diverge from the authentic architectural forms. Instances of misidentification occur in the primary segmentation, where non-primary structures are erroneously identified as main components. The segmentation masks generated also exhibit irregular edges and a significant level of noise distribution.




Meanwhile, there has been an enhancement in the performance of diffusion model techniques, as evidenced by the capabilities of SegDiff and RNDiff in attenuating noise interference to a certain degree. Nevertheless, their effectiveness is constrained by various factors, such as the scale of information, leading to inadequate detail representation. This includes irregular serrations at building edges and misclassifications caused by factors like lighting conditions. The method we propose demonstrates superior performance compared to robust baselines and alternative networks. It effectively identifies and separates noise interferences originating from neighboring buildings, interconnected spaces, shadows, and lighting in the majority of the dataset samples. Moreover, it effectively delineates essential structural components that may not be explicitly labeled, showcasing the enhanced sensitivity of our network towards detecting small targets.








IV-C Multi-class segmentation



In contrast to binary segmentation tasks, multi-class segmentation involves the pixel-level classification of two or more categories, posing greater challenges for the model due to the presence of inter-class correlations and mutual interference.




IV-C1 Comparative Methods



In the context of the multi-class segmentation task, we have incorporated four additional segmentation techniques for comparison.:




UAVFormer[18] presents an adaptive integration of contextual and local information using a multi-head self-attention transformer with aggregation windows to address semantic ambiguities.




CANet[27] establishes a dual-branch network comprising a high-resolution branch to effectively capture spatial details and a context branch incorporating a streamlined version of global aggregation and local distribution blocks to accurately capture contextual dependencies.




BANet[54] introduces a bilateral awareness network that incorporates dependency and texture paths to effectively capture long-range connections and intricate details in high-resolution images.




UNetFormer[55] utilizes a global-local attention mechanism to capture information in the decoder, aiming to improve the accuracy of semantic segmentation boundaries in remote sensing images.






IV-C2 Quantitative Results



Table II presents the segmentation performance of P-MSDiff compared to other methods on the UAVid dataset, including mIoU and IoU for each class. The best performance is highlighted in bold.




Notably, our proposed P-MSDiff has achieved state-of-the-art results on the UAVid test dataset. The table reveals a recent focus in related research on the dependence of long-range contextual relationships, building comprehensive spatial information in large-scene classes. Both UnetFormer and RNDiff exhibit significantly high IoU performance in wide-range scene classes. However, segmentation results show poorer performance in tasks involving the recognition of small-scale classes, particularly those dominated by the Human class. This is mainly due to these classes’ lower pixel proportions and strong individuality. While BANet has shown outstanding performance in the Static Car class, it must have corresponding accuracy in the relatively confusing Moving Car class.




Compared to the baseline method RNDiff, P-MSDiff demonstrates a more balanced performance across all classes. Although there is slightly decreased in IoU for large-scale classes, particularly in Building, Tree, and Low Vegetation, the decrease is minimal at 0.7%, 0.4%, and 0.6%, respectively. Similar to its performance on the Vaihingen buildi
  - rev_ev_ccadec3bb4f38e27acaa0909 · wrk_b459eb0ee0f47bd3dc4fe0c2 · parsed_ea3b41586462490df9cf8c35 [0, 8000): 
GRU-Net: Gaussian attention aided dense skip connection based MultiResUNet for Breast Histopathology Image Segmentation



Ayush Roy [Uncaptioned image] 

  
Payel Pramanik [Uncaptioned image] 

  
Sohom Ghosal [Uncaptioned image] 

  
Daria Valenkova [Uncaptioned image] 

  
Dmitrii Kaplun [Uncaptioned image] 

  
Ram Sarkar [Uncaptioned image] 



Abstract

    
Breast cancer is a major global health concern. Pathologists face challenges in analyzing complex features from pathological images, which is a time-consuming and labor-intensive task. Therefore, efficient computer-based diagnostic tools are needed for early detection and treatment planning. This paper presents a modified version of MultiResU-Net for histopathology image segmentation, which is selected as the backbone for its ability to analyze and segment complex features at multiple scales and ensure effective feature flow via skip connections. The modified version also utilizes the Gaussian distribution-based Attention Module (GdAM) to incorporate histopathology-relevant text information in a Gaussian distribution. The sampled features from the Gaussian text feature-guided distribution highlight specific spatial regions based on prior knowledge. Finally, using the Controlled Dense Residual Block (CDRB) on skip connections of MultiResU-Net, the information is transferred from the encoder layers to the decoder layers in a controlled manner using a scaling parameter derived from the extracted spatial features. We validate our approach on two diverse breast cancer histopathology image datasets: TNBC and MonuSeg, demonstrating superior segmentation performance compared to state-of-the-art methods. The code for our proposed model is available on GitHub.

  



Keywords: 
MultiResUnet Gaussian Attention Deep Learning Histopathology Text descriptor.



1 Introduction



Pathological images play a crucial role in clinical diagnosis, especially for cancer grading. Medical professionals analyze the appearance and morphology of cells, from individual cells to entire tissue slices, to provide qualitative and quantitative assessments. Cell identification and quantitative analysis are vital in pathological examinations, helping medical practitioners identify specific cancer subtypes, evaluate cancer progression stages, and establish connections with genetic mutations. Cell analysis includes various essential tasks such as cell type classification, characterization of cell shapes, and determination of nucleus and cell percentages. In the past, pathologists and medical experts have carried out these tasks manually, including cell segmentation, detection, and classification. However, this traditional approach is extremely labor-intensive and time-consuming. The shortage of pathologists in many regions, especially developing countries, has highlighted the need for alternative and effective solutions. According to Metter et al [17], the current number of pathologists is often insufficient to meet the growing demand for accurate and timely pathological assessments. Hence, innovative technologies are urgently needed to expedite the analysis of pathological images and ease the burdensome tasks that medical professionals currently face.






In recent years, there has been a significant exploration of machine learning and deep learning techniques for computer-aided diagnosis of pathological images, offering advantages over conventional segmentation algorithms such as watershed[21], color-based thresholding[31], super-pixels[26], level sets[8], and graph cut[20]. Deep learning methods, particularly convolutional neural networks (CNNs), including models like fully convolutional network (FCN)[16], U-Net[27], PSPNet[33], and DeepLab series[1, 2, 3], have shown superior performance in segmenting natural images, which form a strong foundation for their application in medical image segmentation. For instance, Histoseg by Wazir et al. [29] incorporates attention mechanisms for cell segmentation, utilizing attention units for global and local feature representations along with a multi-loss function. Singha et al.  [24] presented AlexSegNet, a deep learning model inspired by the AlexNet architecture, which employs an encoder-decoder framework and fusion of feature maps in the channel dimension within the encoder, along with skip connections in the decoder to combine low and high-level features, ensuring effective nucleus segmentation. Keaton et al. [13] introduced CellTranspose, a few-shot domain adaptation approach for cellular instance segmentation across 2D and 3D microscopy datasets. Xia et al. [30] introduced a weakly supervised nuclei segmentation method that relies solely on point annotations, leveraging dual input information from weakly supervised segmentation and auxiliary colorization tasks to enhance segmentation accuracy. Kanadath et. al [12] introduced the MMPSO (multilevel multiobjective particle swarm optimization guided superpixel) algorithm, combining multilevel multiobjective particle swarm optimization with superpixel clustering, to identify optimal threshold values in histopathology image segmentation. Whereas Naylor et. [18] suggested an automatic segmentation method of cell nuclei from H&E stained histopathology data using fully convolutional networks, with a focus on addressing the challenge of segmenting touching nuclei by formulating the problem as a regression task of the distance map.






 Refer to caption 
(a) 


 Refer to caption 
(b) 



Figure 1: Example of nuclei segmentation. Sample histopathology image and its pixel-level annotations.


1.1 Motivation & Contributions



Despite advancements and the availability of resources, challenges persist in the application of deep learning models to clinical cell segmentation. Cell segmentation remains complex due to the intricate and noisy backgrounds present in pathological images, particularly at the cellular level. In this study, we propose a method for accurately segmenting nuclei in histopathology images by leveraging text supervision to decode conditioned semantic information. Our approach also controls the transfer of information from the encoder to the decoder side through skip connections, thereby reducing the transfer of irrelevant features. The main contributions of this work include:




(i) The backbone used in this work is MultiResU-Net, which has been selected due to its ability to effectively analyze and segment complex features at multiple scales and ensure an effective feature flow via skip connections. Its capability to extract features at various levels makes it an ideal starting point for tasks such as histopathology image segmentation.




(ii) The Gaussian distribution-based Attention Module (GdAM) enables a multi-modal attention mechanism, which incorporates histopathology-relevant text information. This mechanism utilizes the statistical information of the text-encoded features and the spatial features of the bottleneck layer to highlight specific spatial regions based on prior knowledge.




(iii) Using the Controlled Dense Residual Block (CDRB) on skip connections of MultiResU-Net (used as the baseline in our work), the information transfers from the encoder layers ( MRB_{E} ) to the decoder layers ( MRB_{D} ) is controlled using a scaling parameter derived from the spatial features extracted by  MRB_{E} .




Fig. 2 shows the advantage of leveraging textual features and controlling the information transfer from the encoder to the decoder side. It can be seen that Attention-UNet and U-Net++ often over-segment the input image as highlighted by the yellow oval in the zoomed region, whereas the proposed model limits it by leveraging prior knowledge of text labels.



 Refer to caption 
Figure 2: Qualitative comparison of the proposed model with Attention-UNet and U-Net++.






2 Methodology



Our model, GRU-Net, enhances flexibility in handling histopathology image datasets of varying complexity. Using the Controll
  - rev_ev_37bc93d758b3fc1f3f8a1888 · wrk_b459eb0ee0f47bd3dc4fe0c2 · parsed_ea3b41586462490df9cf8c35 [8000, 16000): ed Dense Residual Block (CDRB), the information transfers from the encoder layers ( MRB_{E} ) to the decoder layers ( MRB_{D} ) is controlled. A multi-modal attention mechanism incorporating histopathology-relevant text information is achieved using the Gaussian distribution-based Attention Module (GdAM), which utilizes the prior statistical information of the text-encoded features and the spatial features of the bottleneck layer to highlight specific spatial regions conditioned on the prior knowledge. The text prompts used in this work are histopathology-relevant texts and the learned features help enrich the overall distribution from which the attention weights are sampled. A block diagram representation of the proposed model is shown in Fig 3.



 Refer to caption 
Figure 3: Overall workflow of the proposed GRU-Net.


2.1 MultiResUNet



The MultiResUNet [9] represents an innovative framework tailored for image segmentation and medical image analysis. Its architectural strength lies in the fusion of Multi-Residual Blocks (MRBs) for feature extraction and Residual Blocks (RBs) employed in the skip connections, further advancing upon the foundational principles of the U-Net architecture.




The effectiveness of MultiResUNet is largely due to the MRBs, which can capture information at multiple scales by combining features from various pathways. As shown in Fig. 1, the size and proximity of foreground regions can vary greatly, making it important to integrate multi-scale features that can encompass both local and global contexts. By interacting at different resolutions, this model can capture intricate details and contextual nuances necessary for precise segmentation.




In addition, the presence of residual blocks (RBs) is crucial in enabling the smooth flow of information and gradients between different layers of a deep neural network. This helps to overcome challenges related to gradients during training. By utilizing multiple pathways, the MultiResUNet model can effectively analyze and segment complex medical images, which makes it an excellent starting point for tasks like histopathological image segmentation.






2.2 Controlled Dense Residual Block



The Controlled Dense Residual Block (CDRB) is an essential part used in the skip connections between the encoder and the decoder layers, which are known as  MRB_{E}  and  MRB_{D} , respectively. The CDRB enhances and regulates the information flow between these layers. It consists of two main components: the Res path and the Controller. The block diagram of the CDRB module is shown in Fig. 4.



 Refer to caption 
Figure 4: Block diagram representation of CDRB module.


The Res path is a crucial component of the MultiResU-Net that captures multi-scale information needed to achieve accurate segmentation. Res blocks are incorporated into the network architecture, inspired by ResNet designs, making it possible to extract features from different resolutions or scales effectively. This is particularly useful in image segmentation tasks where objects or regions of interest vary significantly in size or context within the image. To ensure that features extracted by earlier layers are preserved and propagated through the network, dense connections are introduced among the components of the Res path. This enhances gradient flow, allowing the network to capture a diverse range of features at different levels of abstraction. As a result, the network can create more comprehensive and discriminative representations.




The controller unit has the important task of controlling the amount of information sent to the decoder layers. This is done to suppress irrelevant information that may negatively impact the decoder’s performance. To achieve this, the controller uses a scaling parameter called  \lambda . The controller takes the output feature from the Res path, denoted as  F , with dimensions of  B\times H\times W\times C , and flattens it using Global Average Pooling (GAP) to produce  F^{\prime}  with the dimensions of  B\times C .  F^{\prime}  then goes through Dense layers with sigmoid activation to generate  \lambda , which has dimensions of  B\times 1 . The sigmoid activation function ensures that the value of  \lambda  ranges from 0 to 1, enabling the scaling of weights to transfer either the entire information (if  \lambda  = 1), no information (if  \lambda  = 0), or a fraction of the information (if  \lambda  is between 0 and 1). Finally, the controller multiplies the scaling factor  \lambda  with  F  to produce  F_{skip} , which contains only the relevant information that the decoder can use.






2.3 Gaussian distribution-based Attention Module



Segmentation of histopathology images is a critical task in medical image analysis as it enables identifying and outlining regions of interest, such as tumor tissues, necrotic regions, and inflammatory cells. Traditional segmentation methods rely solely on visual features extracted from images, which may not take into account the contextual information available in textual descriptions associated with histopathological samples. To address this challenge, the GdAM utilizes histopathology-related textual information to enhance the performance of the attention mechanism in histopathology image segmentation. By incorporating statistical features derived from text labels, the model improves the segmentation process by conditioning attention on prior knowledge.




We have a set of carefully selected text labels that represent histopathological features, such as tumor types, tissue characteristics, and cellular components. The text labels include "tumor epithelial tissue," "necrotic tissue," "lymphocytic tissue," "tumor-associated stromal tissue," "coagulative necrosis," "liquefactive necrosis," "desmoplasia," "granular and non-granular leukocytes," "perinuclear halo," "interstitial space," "neutrophils," "macrophages," "collagen," "fibronectin," "hyperplasia," and "dysplasia." We encode these text labels using Distil-BERT [23] into numerical representations, producing a  16\times N  matrix, where N is the encoded vector dimension. The matrix is then processed further by Dense layers to convert it to a dimension of  32\times 32 . We then use GdAM to incorporate the textual embeddings and provide text-guided prior knowledge about relevant histopathological features.




GdAM incorporates a Gaussian distribution function  \eta(\mu,\sigma)  that calculates the mean  \mu  and standard deviation  \sigma  based on both the input spatial feature map  F  and the textual information  T  as shown in Eq. 1 and  2, where  \mu_{T}  and  \mu_{F}  are the mean of T and F, respectively and  \sigma_{T}  and  \sigma_{F}  are the standard deviation of T and F, respectively.







	
 \mu=\mu_{F}+\mu_{T} 	
	
(1)	








	
 \sigma=\sqrt{((\sigma_{T})^{2}+(\sigma_{F})^{2})} 	
	
(2)	





 \eta(\mu,\sigma)  is a distribution encoded with the spatial and textual statistical information. This prior knowledge-based distribution is used for extracting information for creating the attention weights. The feature maps extracted from  \eta(\mu,\sigma)  using Convolution Transpose layers ( C^{T} ) with rectified linear unit (ReLU) activation function are converted into attention maps using a convolution layer with sigmoid activation (Conv). This process ensures that the segmentation process is guided by both visual features and prior knowledge encoded in the textual information. Fig. 5 demonstrates the overall steps involved in GdAM.



 Refer to caption 
Figure 5: Block diagram representation of GdAM module.




2.4 Loss Functions



The Dice loss [25] and Binary Cross Entropy (BCE) loss [11] are crucial for image segmentation tasks, evaluating model performance by comparing predicted and actual masks.




The Dice loss, originating from the Dice Coefficient, measures the resemblance between predicted and true masks. It is computed using Eq. 3, where TP (True positive) denotes correctly
  - rev_ev_39db5a81462ddca15ce6bf3d · wrk_b459eb0ee0f47bd3dc4fe0c2 · parsed_ea3b41586462490df9cf8c35 [16000, 24000):  identified object pixels, TN (True negative) represents correctly identified non-object pixels, FP (False positive) denotes falsely identified object pixels and FN (False negative) represents falsely detected non-object pixels.







	
 \textit{Dice Loss}=1-\frac{{2\times TP}}{{2\times TP+FP+FN}} 	
	
(3)	





The BCE loss is also widely adopted, quantifying the dissimilarity between predicted and actual masks. Eq. 4 formulates it, where  N  is the pixel count,  y_{i}  denotes the true label for pixel  i , and  p_{i}  indicates the predicted foreground class probability.







	
 \textit{BCE Loss}=-\frac{1}{N}\sum_{i=1}^{N}\left(y_{i}\log(p_{i})+(1-y_{i})\log(1-p_{i})\right) 	
	
(4)	





A combination of Dice loss and BCE loss is employed to train our proposed model, which is defined in Eq. 5.







	
 \textit{Hybrid loss}=\textit{BCE Loss}+\textit{Dice Loss} 	
	
(5)	





The performance of our model is evaluated using standard metrics including dice coefficient, Intersection over Union (IoU), precision, and recall, providing quantitative insights into the model’s segmentation accuracy.








3 Results



3.1 Experimental Setup



We have conducted evaluations of our model on two distinct datasets: MonuSeg [14] and TNBC [18]. The MonuSeg dataset comprises Hematoxylin and Eosin-stained tissue images, each with dimensions of  512\times 512 . It consists of 30 training images, totaling 22,000 annotations, and 14 test images with 7,000 annotations. On the other hand, the TNBC dataset focuses specifically on Triple-Negative Breast Cancer tissues, containing 50 images with 4,022 annotated cells.




For both datasets, we have utilized the original image size of  512\times 512  as input. Training has been conducted using a split of 70% for training, 20% for validation, and 10% for testing. We have employed a learning rate of 0.0001, utilized the Adam optimizer, set a batch size of 2, and trained the model for 100 epochs. The implementation has been carried out using TensorFlow on an NVIDIA TESLA P100 GPU. This experimental setup has been consistent throughout our ablation study.






3.2 Ablation study



To figure out the optimal setup and parameters for our model, we have performed an extensive ablation study on the MonuSeg dataset. The experiments are listed below:




(i) MultiResUnet




(ii) (i) + CDRB without controller




(iii) (i) + CDRB with controller




(iv) The proposed model: (iii) + GdAM




Table 1 highlights the substantial impact of controlled information transfer from the encoder side to the decoder side via the skip connections using CDRB. Also, GdAM effectively leverages textual embeddings as prior knowledge to guide attention toward relevant histopathological features, resulting in more accurate segmentation outcomes. Fig. 6 and 7 show the segmentation results and the impact of each module of the proposed model on both datasets.




Table 1: Performance of the segmentation models. All values are in %. Bold values indicate superior performance.



Model	
Dice	
Recall	
Precision	
IoU	




(i)	
77.74	
78.79	
76.97	
63.72	


(ii)	
78.82	
85.60	
73.17	
65.10	


(iii)	
79.13	
82.18	
77.40	
66.02	


(iv)	
80.35	
84.11	
77.03	
67.21	


	
	
	
	
	







 Refer to caption 
(a) 


 Refer to caption 
(b) 



Figure 6: Segmentation results on the MonuSeg dataset. GT represents ground truth.




 Refer to caption 
(a) 


 Refer to caption 
(b) 



Figure 7: Segmentation results on the TNBC dataset. GT represents ground truth.




3.3 SOTA Comparison



We compare our proposed method with state-of-the-art (SOTA) methods on both datasets, MonuSeg and TNBC, and present the results in Table 2 and Table 3, respectively. Both the table provides an overview of various evaluation metrics, incorporating established image segmentation models including U-Net [22], Attention-UNet [19] and DIST [18]. Our proposed method surpasses SOTA models, as demonstrated in Table 2 and Table 3, regarding both Dice score and IoU. For detailed performance insights, our proposed model achieves a Dice score of 80.35% (+1.25%) on MonuSeg and 80.24% (+2.44%) on TNBC, indicating substantial similarity between ground truth and predicted segmentation masks. Furthermore, the IoU value of 67.21% (+1.11%) on MonuSeg and 66.25% (+2.05%) on TNBC highlights the model’s robustness in accurately outlining regions of interest.




Table 2: Performance comparison of the proposed model with SOTA methods on the Monuseg dataset. All values are in %. Bold values indicate superior performance.



Model	
Year	
Dice	
IoU	




U-Net [22]	
2015	
74.67	
60.89	


Attention U-Net [19]	
2018	
78.67	
66.51	


DIST [18]	
2018	
77.31	
63.77	


MedT [28]	
2021	
79.55	
66.17	


HistoSeg [29]	
2022	
75.08	
71.06	


Deep-Fuzz [4]	
2023	
79.10	
66.10	


SPPNet [32]	
2023	
79.77	
66.43	


DCSA-Net [10]	
2023	
73.20	
58.00	


MMPSO-S [12]	
2023	
72.00	
56.00	


TSCA-Net [7]	
2024	
80.23	
67.13	


Proposed	
-	
80.35	
67.21	


	
	
	
	





Table 3: Performance comparison of the proposed model with SOTA methods on TNBC dataset. All values are in %. Bold values indicate superior performance.



Model	
Year	
Dice	
IoU	




U-Net [22]	
2015	
68.61	
52.92	


Attention U-Net [19]	
2018	
71.43	
54.21	


DIST [18]	
2018	
70.51	
56.34	


MCFNet [6]	
2021	
73.37	
57.94	


Deep-Fuzz [4]	
2023	
77.80	
64.20	


CellTranspose [13]	
2023	
77.68	
59.06	


AlexSegNet [24]	
2023	
66.88	
-	


MMPSO-S [12]	
2023	
65.00	
49.00	


Proposed	
-	
80.24	
66.25	


	
	
	
	





Additionally, we have conducted a cross-dataset experiment to test the effectiveness of our model. Specifically, we have trained our model on the TNBC dataset and tested it on the MonuSeg dataset (TNBC-MonuSeg), as well as trained on the MonuSeg dataset and tested it on the TNBC dataset (MonuSeg-TNBC). Table 4 shows that our GRU-Net model outperforms popular segmentation models like ResU-Net [5] and DeepLabv3+ [15] in the TNBC-MonuSeg setup while delivering comparable results in the MonuSeg-TNBC setup.




Table 4: Performance comparison of the proposed model with SOTA methods for cross-dataset setups. All values are in %. Bold values indicate superior performance.



Model	
TNBC-MonuSeg	
MonuSeg-TNBC	


Dice	
IoU	
Dice	
IoU	


Attention U-Net[19]	
65.21	
48.60	
51.41	
35.65	


ResU-Net[5]	
64.49	
47.81	
67.58	
51.21	


DeepLabv3+[15]	
63.68	
46.76	
73.20	
57.76	


Proposed	
65.98	
49.33	
71.74	
54.41	







3.4 Analysis of error cases



Although the proposed model has achieved SOTA segmentation results on two challenging histopathology image datasets, some limitations need to be addressed. In particular, the model faces some challenges in accurately segmenting certain regions marked by red circles and rectangles in the first and second images, as shown in Fig. 8. To improve the segmentation quality, we could consider refining the boundary constraints of these regions to make them more precise and sharp. Additionally, in the third image, there is an issue of over-segmentation due to the complexity of the image, which contains various noisy points that resemble foreground pixels with similar intensity and color distribution. To tackle this specific issue, augmentation like stain-normalization could be explored in this field. Also, it is necessary to provide textual information for each patch image, even during inference. For this work, such textual information is provided at the whole slide image (WSI) level rather than at the patch level.



 Refer to caption 
Figure 8: Some error cases as produced by the proposed model.






4 Conclusion



In this paper, we have developed a new model, called GRU-Net, which is used for segmenting nuclei in histopathology images. The model has two main modules: GdAM and CDRB. The CDRB module controls the transfer of information between the encoder and the decoder layers, whereas the GdAM module uses a multi-modal attention mechanism to incorporate relevant text information and highlight specific spatial regions based on pr
  - rev_ev_27f3453af0c7890b77a56510 · wrk_72a3eab16df6fb63f1315c9d · parsed_09ff73d9100e1d263f2a4c4e [0, 8000): 
SAR2Agri: Learning SAR Intensity Representations for Agricultural Monitoring



Moti Rattan Gupta

  
Anupam Sobti



Abstract

    
Agricultural monitoring faces unique challenges, arising from the landscape’s complex temporal, phenological, and climate dynamics, yet monitoring them is critical for ensuring food security. Synthetic Aperture Radar (SAR) satellites offer all-weather day-night imaging capability supporting key monitoring tasks including crop type mapping, yield prediction and phenological event detection. Existing multimodal remote sensing foundation models including TerraMind and CopernicusFM learn SAR representations by grounding them in optical imagery using joint encoding and contrastive learning techniques, while SAR-specific foundation models such as SAR-JEPA, SARMAE, and SAR-W-MixMAE primarily focus on target detection, flood mapping, and land cover classification applications.
Recent work has introduced phenology inspired temporal pretext tasks (Gupta and Sobti 2026) with optical imagery which has shown strong performance on agricultural downstream tasks.
In this work, we propose the first self-supervised learning pipeline focused on using only SAR intensity imagery for agricultural applications.
We improve the temporal pretext tasks through masking and curriculum learning to enhance the pretraining pipeline’s ability to capture phenological features from SAR. On the SICKLE benchmark, our final model achieves 84.9% IoU on crop type mapping, outperforming optical baselines (by 15.3 pt) and existing SAR baselines (by 2.2 pt), demonstrating the effectiveness of our proposed pipeline for pretraining SAR intensity encoders for agricultural monitoring.

  



    

Plaksha University, Mohali, Punjab, India

moti.gupta@plaksha.edu.in, anupam.sobti@plaksha.edu.in



  



1 Introduction


 Refer to caption 
Figure 1: Pretext-task design space for SAR phenology modeling.
From a SAR time series, we sample acquisition pairs separated by  \Delta t  and construct three modular pretext tasks:
(1) predict the time gap  \Delta t ;
(2) forecast the future acquisition from the past;
(3) reconstruct an acquisition from a masked version of itself.
These can be combined (e.g., multi-task learning) into different objectives (Fig 2).



Food security remains a global challenge, with 713–757 million people experiencing hunger in 2023 and 582 million projected to remain undernourished by 2030 (FAO 2024). Remote sensing enables timely and accurate agricultural monitoring, supporting applications including crop type mapping, yield forecasting and phenological event detection. Self-supervised learning (SSL) allows learning representations from large unlabeled optical and radar satellite imagery (Lu et al. 2025), which has shown promise in diverse downstream domains including agriculture.




Optical and radar satellites operate in distinct regions of the electromagnetic spectrum and offer complementary views of the landscape. Optical imagery (e.g., Sentinel-2 and Landsat-8) captures spectral properties correlated with vegetation state, but is limited by cloud cover, especially in tropical regions such as Tamil Nadu, India, where the kharif cropping season coincides with persistent monsoon cloud cover.
Synthetic Aperture Radar (SAR) satellites (e.g., Sentinel-1) provide all-weather, day-night imaging by penetrating clouds and capturing structural and pedological properties of vegetation.
SAR is a complex-valued signal with both amplitude and phase, supporting applications like interferometry and polarimetry (Moreira et al. 2013). We focus on SAR intensity (squared amplitude) which is more widely used in operational monitoring (Van Tricht et al. 2023) due to its availability on platforms like Google Earth Engine (Gorelick et al. 2017) and refer to it as SAR unless otherwise specified.




Existing SAR foundation models (FMs), including SAR-JEPA (Li et al. 2024), SARMAE (Liu et al. 2026), and SAR-W-MixMAE (Caglayan et al. 2026) are designed for target detection (localizing sparse objects such as vehicles, ships, and aircraft), flood mapping (identifying transient low-backscatter flooded regions), and land cover classification (coarse, scene-level discrimination of croplands, forests, and water bodies). Agricultural monitoring requires dense spatio-temporal scene understanding to form a localized understanding of farm parcels (e.g., crop grown in the parcel) and a broader landscape understanding (e.g., nearby rivers and ponds that shape irrigation and soil moisture). We believe this requires a distinct pretraining pipeline to capture the unique spatio-temporal requirements of agricultural landscapes.




Recently, Time2Agri (Gupta and Sobti 2026) has introduced phenology-aware pretext tasks for optical imagery, arguing that the predictive causality of agricultural land (the natural cycle of sowing, growth and harvest) is an inherent inductive bias that can be leveraged to learn agriculture-relevant representations from optical imagery. Unlike optical imagery, where vegetation dynamics are primarily reflected through chlorophyll-driven spectral changes (captured through high reflectance in NIR and absorption in red), SAR backscatter responds to surface geometry and dielectric properties (Ulaby 1986) rather than spectral content, with temporal dynamics shaped by canopy volume scattering and soil moisture (Steele-Dunne et al. 2017).




Motivated by the distinct properties of SAR, we investigate learning agricultural representations by extending the phenology-inspired pretext tasks to SAR, and studying how to effectively combine them to learn representations that capture both the spatial and temporal dynamics of crop phenology from SAR (Fig 1). We restrict our scope to regional pretraining and avoid framing this work as a foundation model (FM), and instead focus on improving pretraining efficiency with SAR-only imagery. Regional models have been shown to outperform global counterparts (Gupta and Sobti 2026; Tong and Wang 2026), which is also consistent with broader findings in SSL that suggest domain-aligned pretraining data leads to more effective representations for downstream tasks (Al Kader Hammoud et al. 2024). We also found that introducing masking as spatial regularization and curriculum learning to combine different temporal objectives leads to further complementary gains over either component alone, when evaluated on the SICKLE benchmark (Sani et al. 2024) on crop type, yield, and phenological date prediction.




To the best of our knowledge, this is the first work to design a unimodal SAR pretraining pipeline to generate powerful single SAR intensity image representations for agricultural monitoring. Our key contributions are: (i) we demonstrate that temporal pretext tasks transfer effectively from optical to SAR, with SAR pretraining substantially outperforming optical for crop type and yield estimation on SICKLE; (ii) we show that masking interacts differently with temporal pretext tasks, benefiting dense prediction objectives (predicting future) while degrading global summarization objectives (predicting time differences); (iii) we show that a curriculum over the temporal pretext tasks outperforms both individual and multi-task learning, where we first learn a coarse temporal structure through a global summarization objective before learning more fine-grained temporal dynamics with a dense forecasting objective yielding strong performance on both crop type and yield prediction; and (iv) we show that masking and curriculum learning interact non-trivially, with extreme masking in the second stage of the curriculum strengthening rather than degrading the global spatio-temporal prior from the first stage.



 Refer to caption 
Figure 2: Overview of different pretraining strategies.
(a) TD: predict absolute time gap  \Delta t  from two acquisitions.
(b) FF: predict a future acquisition from a past acquisition.
(c) TD + Mask: predict  \Delta t  from t
  - rev_ev_b2afccf43762972209c816d4 · wrk_72a3eab16df6fb63f1315c9d · parsed_09ff73d9100e1d263f2a4c4e [8000, 16000): wo independently masked acquisitions.
(d) FF + Mask: predict future acquisition from a masked past acquisition.
(e) FF + TD: jointly predict  \Delta t  and the future acquisition (both acquisitions for  \Delta t , past only for forecasting).
(f) FF + TD + Mask: same as (e), with both acquisitions independently masked.
These strategies can be chained as a curriculum — pretrain to convergence on one strategy, then switch to another for continued pretraining (Sec 3.5).




2 Related Work



2.1 SAR in Multimodal Vision RSFMs



Multimodal Vision RSFMs encode multiple satellite sensors (optical, SAR, and sometimes weather) into a shared representation. CROMA (Fuller et al. 2023) aligns masked optical and SAR representations via contrastive learning. DeCUR (Wang et al. 2024) uses both same-modality and cross-modality contrastive loss to separate common and modality-unique information. DoFA (Xiong et al. 2024) and CopernicusFM (Wang et al. 2025) use a modality-specific weight generator to learn a shared encoding using MAE. TerraMind (Jakubik et al. 2025) adds a discrete token prediction loss to the existing continuous MAE objective. These models rely on grounding SAR with optical representations via joint encoding (Xiong et al. 2024; Wang et al. 2025) or contrastive learning (Wang et al. 2024; Fuller et al. 2023) to learn SAR representations. We focus on learning agricultural representations from single-timestamp SAR imagery in this work.






2.2 Pretext Tasks for SAR Intensity Imagery



Early SAR SSL targeted despeckling because of the presence of multiplicative speckle noise. Boulch et al. (2018) showed that cross-acquisition prediction can implicitly despeckle, while SAR2SAR (Dalsasso et al. 2021) despeckles synthetically corrupted images in the log-intensity domain.
Recent SAR FMs build on MAE (He et al. 2022) with speckle-related objectives: SAR-JEPA (Li et al. 2024) and SARATR-X (Li et al. 2025) add gradient feature prediction for speckle-robust features, SAR-W-MixMAE (Caglayan et al. 2026) reweights the loss toward low-backscatter regions, SARMAE (Liu et al. 2026) and SUMMIT (Du et al. 2025) use denoising, with SARMAE additionally adding optical contrastive loss, while SUMMIT adds edge and corner prediction. They perform well on target detection, flood mapping, and land cover classification, but do not focus on capturing temporal or cyclic patterns of crop growth. Our work introduces masking and curriculum over temporal pretext tasks to learn phenology-aware representations from SAR for agricultural monitoring. We avoid speckle-related objectives, since speckle may contain useful information about crop-specific structure.






2.3 Pretext Tasks for Agricultural Monitoring



Recently, few agriculture-specific remote sensing models have been proposed, including AgriFM (Li et al. 2026) and Time2Agri (Gupta and Sobti 2026). AgriFM (Li et al. 2026) is a globally pretrained time-series encoder pretrained on S2, L8, and MODIS with a supervised land cover fraction estimation objective. Time2Agri (Gupta and Sobti 2026) proposes phenology-inspired temporal pretext tasks – time difference and future frame (forecasting) prediction, which use bitemporal image pairs to pretrain a single-timestamp S2 encoder to learn representations that capture phenological patterns of crop growth. Similarly, the forecasting objective has been proven effective for AEF (Brown et al. 2025), a global pretrained RSFM.
We pretrain single-timestamp SAR encoders for agricultural monitoring to capture the temporal dynamics of crop growth from SAR backscatter, which has fundamentally different properties from optical reflectance.








3 Methodology



In this work, we push the boundaries of single-timestamp unimodal SAR representation learning for agricultural monitoring. We describe our pretraining and evaluation datasets, and the design of our pretraining pipeline, where we design a pretraining curriculum to combine strengths of different temporal pretext tasks and use masking to add further difficulty to the pretraining objective to avoid shortcuts.




3.1 Datasets



Pretraining Dataset



Our pretraining pipeline uses temporal pretext tasks (Gupta and Sobti 2026) and requires a dense SAR satellite image time series (SITS). We curate  224\times 224  chips from the S1 RTC (Microsoft ) product over Tamil Nadu, using the publicly released locations and timestamps of Time2Agri’s (Gupta and Sobti 2026) S2 pretraining dataset (permitting a 21-day time difference). This yields 242,590 chips ( \sim 12b usable pixels) from 6,602 locations, spanning January 2018–March 2021. We apply dB conversion ( 10\log_{10}(x) ) to compress dynamic range and convert multiplicative speckle to an additive component following Ulaby et al. (2014).






Evaluation Dataset



We use the SICKLE benchmark (Sani et al. 2024) for evaluation, which provides S1, L8, and S2 SITS over the Cauvery Delta region in Tamil Nadu, India. It has annotations for crop type (1937 train / 227 val. samples), crop yield, sowing, transplanting, and harvesting date (282 train / 37 val. samples). This diverse set of agricultural tasks makes it a suitable benchmark for evaluating our pretraining pipeline. Crop type mapping is a binary segmentation task, measured by intersection-over-union (IoU), while crop yield prediction and phenological date estimation are regression tasks measured by mean-absolute-percentage-error (MAPE). Following Sani et al. (2024), yield prediction uses two settings, one where we have access to SITS from the growing season (in-season), and one where we have access to complete SITS. Date prediction tasks are evaluated on the in-season setting. We use the S1 SITS and the corresponding ground truth labels for our experiments.








3.2 Setup



We process our pretraining dataset to form bitemporal image pairs, which are needed for the temporal pretext tasks. Specifically, we define our final pretraining dataset as  S=(X_{t_{i}},X_{t_{j}})  consisting of bitemporal image pairs
, where  X_{t_{i}}  and  X_{t_{j}}  are satellite images at  t_{i}  and  t_{j}  with  t_{i}\leq t_{j} . Each  X_{t_{i}}\in\mathbb{R}^{H\times W\times C} , where  H ,  W  and  C  denote height, width and number of channels respectively, is patchified into  N  non-overlapping patches, resulting in  X^{patch}_{t_{i}}\in\mathbb{R}^{N\times(P^{2}C)} , where  P  is the patch size.




We define  f_{\theta}  as a ViT (Dosovitskiy et al. 2021) encoder which extracts  Z_{t_{i}}\in\mathbb{R}^{(N+1)\times D^{in}}  from  X^{patch}_{t_{i}}\in\mathbb{R}^{N\times(P^{2}C)} , where  N  is the number of patches, and define positional encoding (Vaswani et al. 2023)  PE(i,.) 




	
 PE(i,2j)=\sin(\frac{i}{B^{\frac{2j}{D}}}) 	
	
(1)	





	
 PE(i,2j+1)=\cos(\frac{i}{B^{\frac{2j}{D}}}) 	
	
(2)	


where  i,j  denote position and feature index,  D  denotes length of the encoding and  B  is a constant, which we set to 10000.
Similar to Gupta and Sobti (2026), we define time encoding of timestamp  t_{i}  as  te_{i}  as




	
 te_{i}=[PE(m_{i});PE(y_{i})] 	
	
(3)	


where  m_{i},y_{i}  denote month and year of  t_{i} ,  [;]  denotes concatenation.






3.3 Pretext Tasks



Time Difference Prediction (TD)



TD (Gupta and Sobti 2026) predicts the absolute monthly time difference  |\Delta t|=|t_{2}-t_{1}|  (Fig 2(a)) from latent representations  Z_{t_{1}}  and  Z_{t_{2}}  by applying a lightweight temporal classifier on top of stacked CLS tokens from both representations




	
 Z_{CLS,t_{1},t_{2}}=[(Z_{t_{1}})_{CLS};(Z_{t_{2}})_{CLS}] 	
	
(4)	


where  (Z_{t_{i}})_{CLS}  denote the CLS token of  Z_{t_{i}} .
The classifier is trained to predict  |\Delta t|  discretized into  C_{T}  classes, and optimized using a cross-entropy loss.






Future Frame Prediction (FF)



FF (Gupta and Sobti 2026) predicts the future image  X_{t_{2}}  from the past image  X_{t_{1}}  of a given location (Fig 2(b)). FF uses a transformer decoder  tt_{\gamma} , called time translator,
  - rev_ev_6efa7e7e285351d08edbeaf1 · wrk_72a3eab16df6fb63f1315c9d · parsed_09ff73d9100e1d263f2a4c4e [16000, 24000):  to predict future latent representation  \hat{Z}_{t_{2}}  from the summation of  Z_{t_{1}}  and concatenation of  te_{1} ,  te_{2}  and  pe , and then uses another transformer decoder  g_{\phi}  to project the predicted latent to pixel space to get the predicted future frame  \hat{X}_{t_{2}} .




	
 \hat{Z}_{t_{2}}=tt_{\gamma}([Z_{t_{1}}]+[pe;te_{1};te_{2}]) 	
	
(5)	


where we set dimension of  pe ,  te_{1} , and  te_{2}  to be  D/3 , so their concatenation has the same dimension as  Z_{t_{1}} .




	
 \hat{X}_{t_{2}}=g_{\phi}(\hat{Z}_{t_{2}}) 	
	
(6)	


The network is optimized using norm-pix-loss (He et al. 2022) between predicted future  \hat{X}_{t_{2}}  and ground truth  X_{t_{2}} .








3.4 Adding Spatial Objective through Masking



Inspired by MAE (He et al. 2022), we introduce masking to the temporal pretext tasks to further enhance the model’s spatial understanding. Specifically, we randomly mask a proportion  p  of the input image patches by sampling masked indices  M  and remove them from the input.




	
 X^{masked}_{t_{i}}=stack([X^{patch}_{t_{i}}]_{j\notin M}) 	
	
(7)	


where  [X^{patch}_{t_{i}}]_{j}\in\mathbb{R}^{P^{2}C}  denotes the  j^{th}  patch of  X^{patch}_{t_{i}} , and  stack  denotes the operation of stacking the unmasked patches together, which are then fed into the encoder  f_{\theta}  to get the masked latent representation  Z^{masked}_{t_{i}} .




Masking in TD



To add masking to TD (Fig 2(c)), we independently mask both  X_{t_{1}}  and  X_{t_{2}} , and use the CLS token of the masked latent representation  Z^{masked}_{t_{i}}  to predict the time difference.






Masking in FF



Since FF is a dense prediction task, similar to MAE (He et al. 2022), we only mask the past frame  X_{t_{1}}  to obtain  Z^{masked}_{t_{1}} , and use it to predict the future frame  \hat{X}_{t_{2}}  (Fig 2(d)). Specifically, we concatenate a learnable mask token  m , similar to He et al. (2022), to the masked latent representation  Z^{masked}_{t_{1}}  before feeding it into the time translator  tt_{\gamma}  and decoder  g_{\phi}  to predict the future frame.








3.5 Joint Training of Pretext Tasks



As the temporal pretext tasks capture different aspects of the temporal dynamics, we want to discover how to effectively leverage their complementary strengths, by considering two training strategies:




Multi-Task Learning



Multi-Task Learning (MTL) jointly optimizes the model on both pretext tasks by optimizing a weighted sum of the losses of both tasks (Fig 2(e)-(f)).




	
 L_{MTL}=\lambda L_{FF}+(1-\lambda)L_{TD} 	
	
(8)	


where  L_{FF}  and  L_{TD}  denote the loss of FF and TD respectively, and  \lambda  is a hyperparameter that controls the relative importance of the two tasks.






Curriculum Learning



MTL can be challenging to optimize, and its pareto-optimal solution may not be optimal for downstream tasks (Shi et al. 2023). Following Shi et al. (2023), who show that sequential pretext-task learning can outperform MTL and argue that retaining previous tasks in later stages can retain the strengths of individual tasks, we implement curriculum learning by pretraining on one pretext task (e.g., TD), and then using the resulting model as initialization to jointly (multi-task) train on both that task and an additional one (e.g., FF).







	
 L_{stage_{1}}=L_{Task_{1}} 	
	
(9)	





	
 L_{stage_{2}}=\lambda L_{Task_{1}}+(1-\lambda)L_{Task_{2}} 	
	
(10)	


where  Task_{1}  and  Task_{2}  denote the first and second pretext tasks in the curriculum, and  \lambda  is a hyperparameter that controls the relative importance of the two tasks in the second stage of training.










4 Experiments






	
Model	
Modality	
Crop Type	
Crop Yield	
Crop Yield	
Sowing	
Transpl.	
Harvest	


	
	
	
	
	
In-Season	
Date	
Date	
Date	


	
	
	
(IoU%  \uparrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	


M. RSFMs	
DoFA	
S1	
61.215	
316.616	
472.536	
96.316	
291.242	
774.963	


DoFA	
S2	
58.363	
36.144	
34.571	
1.685	
2.248	
7.149	


CopFM	
S1	
68.103	
31.395	
34.398	
2.5443	
2.834	
1.167	


CopFM	
S2	
57.229	
32.334	
33.706	
2.135	
2.823	
6.834	


TerraMind	
S1	
75.930	
33.071	
33.390	
1.942	
3.071	
8.563	


SAR FMs	
SAR-JEPA	
S1	
76.725	
33.551	
34.300	
2.433	
3.012	
10.286	


SARATR-X	
S1	
61.218	
38.570	
33.267	
2.491	
3.466	
18.580	


	
S-W-MMAE	
S1	
50.791	
388.010	
377.840	
4.364	
69.162	
77.470	


	
SARMAE	
S1	
69.211	
34.312	
33.705	
2.001	
3.140	
11.174	


Sup.	
ViT-S	
S1	
69.185	
31.213	
34.111	
2.197	
3.007	
10.328	


ViT-S	
S2	
65.523	
36.357	
33.687	
1.628	
2.553	
6.959	


UNet3D	
S1	
82.670	
31.995	
34.918	
1.460	
2.493	
4.375	


UNet3D	
S2	
65.442	
38.805	
37.964	
1.248	
1.925	
4.760	


S2 SSL	
FF	
S2	
69.595	
36.765	
32.516	
1.582	
2.839	
6.806	


TD	
S2	
66.628	
36.875	
32.877	
1.784	
2.499	
6.595	


MAE	
S2	
67.138	
37.833	
32.701	
1.749	
2.341	
6.520	


S1 SSL	
FF	
S1	
82.164	
31.697	
33.070	
2.108	
2.861	
9.991	


TD	
S1	
82.712	
35.683	
33.289	
2.173	
2.967	
10.417	


MAE	
S1	
76.899	
35.596	
32.950	
1.859	
3.196	
10.239	


Ours11
                  1
                  
                  
                Our proposed pipeline: TD \rightarrow TD+FF+90% Mask (Sec 4.2)	
S1	
84.871	
30.013	
30.024	
2.292	
2.905	
10.509	



Table 1: Comparison of temporal pretext tasks (FF, TD), MAE (He et al. 2022), pretrained multimodal vision RSFMs (M. RSFMs) DoFA (Xiong et al. 2024), CopernicusFM (CopFM) (Wang et al. 2025), TerraMind (Jakubik et al. 2025), pretrained SAR FMs SAR-JEPA (Li et al. 2024), SARATR-X (Li et al. 2025), SAR-W-MixMAE (S-W-MMAE) (Caglayan et al. 2026), SARMAE (Liu et al. 2026), supervised baselines (ViT-S, UNet3D) and our proposed method on the SICKLE benchmark, evaluated separately on Sentinel-1 (S1) and Sentinel-2 (S2) splits across six agricultural monitoring tasks.  \uparrow  indicates higher is better;  \downarrow  indicates lower is better. Bold and italic denote the best and second-best per column.
Note: Pretext tasks FF, TD and MAE are executed on our pretraining dataset (3.1) for S1, or Gupta and Sobti (2026)’s Tamil Nadu S2 pretraining dataset, while globally pretrained FMs use their publicly available checkpoints.





	
Model	
Mask	
Crop Type	
Crop Yield	
Crop Yield	
Sowing	
Transpl.	
Harvest	


	
	
Ratio	
	
	
In-Season	
Date	
Date	
Date	


	
	
	
(IoU%  \uparrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	


Without Masking	
FF	
–	
82.164	
31.697	
33.070	
2.108	
2.861	
9.991	


TD	
–	
82.712	
35.683	
33.289	
2.173	
2.967	
10.417	


FF + Mask	
FF	
25%	
83.596	
32.649	
34.062	
1.950	
3.822	
12.183	


FF	
50%	
76.366	
36.603	
31.948	
2.051	
3.184	
11.062	


FF	
75%	
72.105	
31.330	
30.380	
2.072	
2.981	
11.031	


FF	
90%	
81.105	
30.920	
33.882	
2.142	
2.912	
10.57	


TD + Mask	
TD	
25%	
76.818	
33.074	
32.583	
1.874	
2.958	
10.598	


TD	
50%	
77.228	
32.477	
29.765	
1.936	
2.642	
10.887	


TD	
75%	
76.361	
33.461	
33.036	
2.327	
3.025	
11.296	


TD	
90%	
79.173	
34.126	
31.750	
2.215	
2.683	
11.971	



Table 2: Effect of masking ratio  p\in\{0.25,0.50,0.75,0.90\}  on FF and TD pretraining on the SICKLE benchmark, evaluated against unmasked baselines.  \uparrow  indicates higher is better;  \downarrow  indicates lower is better. Bold and italic denote the best and second-best per column.





	
Stage I	
Stage II	
Crop Type	
Crop Yield	
Crop Yield	
Sowing	
Transpl.	
Harvest	


	
	
	
	
	
In-Season	
Date	
Date	
Date	


	
	
	
(IoU%  \uparrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	




W/o Joint	
FF	
–	
82.164	
31.697	
33.070	
2.108	
2.861	
9.991	


TD	
–	
82.712	
35.683	
33.289	
2.173	
2.967	
10.417	


Multi-Task	
FF + TD	
–	
81.464	
33.151	
31.525	
2.104	
2.579	
11.176	


Curriculum	
FF	
FF+TD	
81.295	
34.686	
33.395	
2.244	
2.981	
10.863	


TD	
FF+TD	
83.705	
29.519	
33.856	
2.446	
3.291	
10.413	



Table
  - rev_ev_a0a7f3701b7e525f41769c54 · wrk_72a3eab16df6fb63f1315c9d · parsed_09ff73d9100e1d263f2a4c4e [24000, 32000):  3: Comparison of joint pretraining strategies on the SICKLE benchmark: multi-task learning (FF + TD trained simultaneously), two curriculum orderings (FF \rightarrow FF + TD and TD \rightarrow FF + TD), and single-task baselines (FF and TD without joint pretraining).  \uparrow  indicates higher is better;  \downarrow  indicates lower is better. Bold and italic denote the best and second-best per column.





	
Stage II	
Crop Type	
Crop Yield	
Crop Yield	
Sowing	
Transpl.	
Harvest	


	
Mask Ratio	
	
	
In-Season	
Date	
Date	
Date	


	
	
(IoU%  \uparrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	
(MAPE%  \downarrow )	


Curriculum W/o Mask	
N/A	
83.705	
29.519	
33.856	
2.446	
3.291	
10.413	


Curriculum + Mask	
50%	
77.838	
32.245	
33.889	
2.393	
2.643	
11.444	


75%	
76.723	
30.424	
30.378	
2.119	
2.844	
10.728	


90%	
84.871	
30.013	
30.024	
2.292	
2.905	
10.509	



Table 4: Effect of Stage II masking ratio on the TD \rightarrow FF + TD curriculum on the SICKLE benchmark, with mask ratios  p\in\{0.50,0.75,0.90\} . The unmasked TD \rightarrow FF + TD curriculum is included as reference.  \uparrow  indicates higher is better;  \downarrow  indicates lower is better. Bold and italic denote the best and second-best per column.
Note:  p=0.25  is excluded due to out-of-memory (OOM) during pretraining.





Step	
Configuration	
Crop Type	
 \Delta  Type	
Crop Yield	
 \Delta  Yield	


	
	
(IoU%  \uparrow )	
(IoU%)	
(MAPE%  \downarrow )	
(MAPE%)	




1	
TD	
82.712	
—	
35.683	
—	


2	
FF  +  TD	
81.464	
 \blacktriangledown  1.248	
33.151	
 \blacktriangle  2.532	


3	
TD  \rightarrow  FF  +  TD	
83.705	
 \blacktriangle  2.241	
29.519	
 \blacktriangle  3.632	


4	
TD  \rightarrow  FF  +  TD + 90% Mask	
84.871	
 \blacktriangle  1.166	
30.013	
 \blacktriangledown  0.494	



Table 5: Progressive ablation of pretraining components on the SICKLE benchmark. Each step adds one component over the previous row;  \Delta  denotes the absolute change relative to the immediately preceding step.  \blacktriangle  and  \blacktriangledown  indicate improvement and degradation respectively. Bold and italic denote the best and second-best per column.



We investigate: (i) do temporal pretext tasks designed for optical imagery remain effective when applied to SAR; (ii) does masking further improve representations learned via temporal pretext tasks; (iii) among multi-task learning and curriculum learning, which can better leverage the complementary strengths of the temporal pretext tasks; and (iv) would adding masking to the curriculum learning strategy further improve the representation.




4.1 Experimental Setup



Baselines



We consider the following baselines for comparison: a supervised ViT-S and UNet3D trained from scratch, a self-supervised MAE (He et al. 2022) pretrained on single-frame reconstruction with 75% masking, optical baselines from Gupta and Sobti (2026) pretrained on S2 SITS (FF, TD, and MAE on Tamil Nadu). These baselines allow us to evaluate the benefits of temporal pretext tasks for SAR, and to compare against pretraining on optical data. We also include globally pretrained RSFMs, namely DoFA (Xiong et al. 2024), CopernicusFM (Wang et al. 2025) and TerraMind (Jakubik et al. 2025) due to their strong performance in benchmarks (Jakubik et al. 2025), and global SAR FMs, SAR-JEPA (Li et al. 2024), SARATR-X (Li et al. 2025), SAR-W-MixMAE (Caglayan et al. 2026) and SARMAE (Liu et al. 2026), using their publicly available checkpoints and evaluate their performance on S1 split of the SICKLE benchmark.






Implementation Details



We use a ViT-S encoder for pretraining, with a 3-layer MLP for TD, and a 2-layer Time Translator + 4-layer Transformer decoder for FF. Bitemporal pairs are sampled with a max gap of 3 months. All experiments use VV and VH polarizations as the input channels. We do not use VH/VV ratio as an additional channel, due to its reduced performance in supervised settings (d’Andrimont et al. 2021).
We use a UPerNet (Xiao et al. 2018) segmentation head for all ViT backbones. For pretrained multimodal vision RSFMs and SAR FMs, we specifically use their Base variants for comparison, and adjust the input channels for UPerNet segmentation head 22
                2
                
                
              Please refer to supplementary material for more details..








4.2 Results



Do Optical Temporal Pretext Tasks Transfer to SAR?



To test whether optical temporal pretext tasks transfer to SAR, we pretrain ViT-S on S2 and S1 with FF, TD, and MAE, and evaluate on the corresponding SICKLE splits, and compare against the baselines described in Sec 4.1.




Temporal Pretext Tasks Transfer to SAR:



Table 1 shows that FF (82.2%) and TD (82.7%) pretrained on S1 outperform DoFA (61.2%), CopernicusFM (68.1%), TerraMind (75.9%), SAR-JEPA (76.7%), SARATR-X (61.2%), SAR-W-MixMAE (50.8%), SARMAE (69.2%), MAE (76.9%) pretrained on our S1 pretraining data, supervised ViT-S (69.2%), and remain competitive with UNet3D (82.7%) on crop type mapping on S1. Similarly, FF (31.697%) remains competitive on yield estimation and date prediction tasks, with exception of CopernicusFM on harvest prediction (1.167% MAPE), possibly due to inclusion of atmospheric products (Sentinel-5P) in its pretraining. The overall performance suggests that temporal pretext tasks can learn temporal dynamics from SAR as well. The performance gain switching from MAE to FF for crop type is larger for S1 (5 pt33
                  3
                  
                  
                pt denotes the change between two metric values in % points.) than for S2 (2.5 pt), suggesting that the temporal structure captured by FF is particularly beneficial for SAR data.






SAR Pretraining Outperforms Optical Pretraining for Crop Type and Yield:



Comparing S1 and S2 pretrained models, we observe S1 outperforms S2 on FF (by 12.5 pt), TD (15.5 pt), and MAE (10 pt) on crop type, and similarly on yield though with some degradation on date tasks (3.1 pt–3.9 pt for harvest). This suggests date prediction benefits more from visible maturity than structural information from SAR. The overall gain in crop type (16.1 pt on TD) and yield (5 pt on FF) suggests S1 pretraining is more effective for crop type and yield prediction. CopernicusFM shows a similar S1 advantage on crop type, while DoFA’s S1 performance substantially degrades on most tasks, suggesting its SAR representations may not transfer well for agricultural monitoring.








Can Masking Improve Pretraining With FF and TD?



To investigate the impact of masking of input patches on temporal pretext tasks, we sweep mask ratios  p\in\{0.25,0.5,0.75,0.9\}  for both FF and TD, and evaluate them on SICKLE.




Masking Improves FF but Degrades TD:



Table 2 shows a low mask ratio ( p{=}25\% ) on FF improves crop type (82.2% vs 83.6%) with slight yield degradation (0.95 pt) while TD degrades at all ratios (76.4–79.2%). Date tasks experience minimal loss across ratios, except harvest performance which increases with increasing mask ratios on FF but degrades on TD. The overall pattern is consistent with task design, where a dense prediction objective (FF) can benefit from mild masking which encourages learning spatial associations, while a CLS-based global summarization task (TD) is more sensitive to missing spatial context, making masking less suitable.






What Is the Optimal Masking Ratio for FF?



Table 2 shows 25% masking leads to good crop type (83.6%) but poor yield (32.7%) performance, while a 90% masking leads to good yield (31%) but poor crop type (81.1%) performance, despite 25% showing overall better pretraining loss (0.69 vs 0.93). This indicates general useful representation across tasks could not be learnt, which we address through curriculum learning (Sec 4.2).








Combining FF and TD



We now investigate how to effectively combine FF and TD to leverage their complementary streng
  - rev_ev_6b1afefa4b24a2604a41632a · wrk_72a3eab16df6fb63f1315c9d · parsed_09ff73d9100e1d263f2a4c4e [32000, 40000): ths, by comparing MTL (Sec 3.5) and curriculum learning (Sec 3.5). We consider both curricula: FF followed by FF+TD (FF \rightarrow FF+TD) and TD followed by FF+TD (TD \rightarrow FF+TD) to understand role of task order.




Curriculum vs Multi-Task Learning:



Table 3 shows that a well-chosen curriculum (TD \rightarrow FF+TD) can outperform MTL, achieving better crop type (83.7% vs. 81.3%) and overall yield (29.5% vs. 33.2%) than FF+TD trained jointly, while remaining competitive on date tasks.






Does Task Order Matter for Curriculum Learning?



TD \rightarrow FF+TD outperforms FF \rightarrow FF+TD on crop type (2.4 pt) and yield (5.2 pt), improving over the single-task baselines and indicating that task order is important. This is consistent with the intuition that TD, by summarizing global temporal context, can provide a rich spatio-temporal prior for the subsequent FF stage to learn more richer spatial associations, while the reverse (FF \rightarrow FF+TD) might not provide the same benefits. We use the TD \rightarrow FF+TD curricula as the basis for our later experiments.






Does Masking Further Improve the Curriculum?



On TD \rightarrow FF+TD, we investigate whether adding masking to Stage II can further improve performance. As shown in Table 4, only 90% masking improves crop type (84.9% vs. 83.7% IoU) and in-season yield (30.024% vs 33.856%) over the unmasked curriculum, while 50% and 75% masking significantly degrade crop type performance (77.8% and 76.7% respectively). This is accompanied by minimal loss in sowing (0.173 pt) and transplanting (0.262 pt), and a slight gain in harvest (0.935 pt) performance across masking ratios. The effectiveness of extreme masking (90%) can be explained by understanding the role of spatial masking on the Stage I TD initialization. The initial TD pretraining provides a rich spatio-temporal prior which can weaken on addition of easier spatial tasks (50% and 75% masking), as it allows the model to rely on local spatial cues for reconstruction. In contrast, extreme masking (90%) can reduce this spatial reliance by forcing the model to improve this existing prior by reconstructing heavily occluded inputs, improving performance on both crop type and yield prediction.






Overall Findings



Table 5 summarizes the progressive contribution of each component: naive MTL is suboptimal (crop type degrades by  1.2  pt with yield gain of  2.5  pt), curriculum learning recovers and exceeds single-task performance (83.7% IoU, 29.5% MAPE), and adding 90% masking further improves crop type to 84.9% IoU at a marginal 0.5 pt yield cost — confirming that pretext-task structure and order affect downstream performance. Our final pipeline (TD  \rightarrow  FF+TD + 90% mask) outperforms optical pretraining by 15.3 pt, supervised baselines by 2.2 pt, and even globally trained multimodal vision RSFMs by 9 pt and SAR-specific FMs by 8.1 pt on crop type, as well as yield. We see slight deterioration on sowing (0.7 pt), transplating (0.6 pt) and harvest (4 pt) prediction compared to optical pretraining, hinting at slight spatial learning bias of the pipeline (Table 1).












5 Conclusion



We develop a state-of-the-art self-supervised pretraining pipeline for agricultural monitoring using only SAR intensity imagery. We use temporal pretext tasks (FF and TD) designed for optical imagery but add a curriculum (TD \rightarrow TD+FF) and masking (90%) — showing that temporal pretext tasks transfer to SAR intensity, that masking benefits dense (FF) but harms global-summarization (TD) objectives, and that a TD-learned global prior provides better initialization for further curriculum pretraining than joint training alone. On regional pretraining over Tamil Nadu, we show it consistently outperforms optical pretraining (by 15.3 pt), supervised baselines (by 2.2 pt) and even globally pretrained multimodal vision RSFMs (by 9 pt) and SAR FMs (by 8.1 pt) on crop type, as well as yield estimation on the SICKLE benchmark, with slight deterioration on date tasks compared to optical pretraining.
SAR2Agri establishes phenology-aware pretraining as a promising approach for agricultural monitoring using SAR intensity. In the future, we plan on creating a benchmark across a diverse set of regions to understand the regional variances of these representations.






6 Acknowledgements



We are grateful to Dr. Shashank Tamaskar for his valuable feedback during various stages of this work. This research was supported by the Plaksha University Startup Research Grant and by GPU compute credits provided by Jarvis Labs.








Appendix A Pretraining Dataset Construction






Component	
Pretraining	
Downstream	
Downstream A100	




Hardware	
RTX A6000 (48GB)	
RTX A5000 (24GB)	
A100 (80GB)	


OS	
Ubuntu 24.04	
Ubuntu 22.04	
Ubuntu 22.04	


Framework	
PyTorch 2.10.0 + Lightning 2.6.1	
PyTorch 2.6.0	
PyTorch 2.11.0	


CUDA	
13.1	
12.2	
13.0	


Training	
Single GPU	
Single GPU	
Single GPU	



Table 6: Experimental Environment





Parameter	
FF	
TD	
FF+TD	
MAE	
FF+Mask	
TD+Mask	
FF+TD+Mask	


Learning Rate	
0.0001	
0.0009	
0.0009	
0.001	
0.0001	
0.0001	
0.0001	


Batch Size	
512	
256	
256	
1024	
512	
512	
512	


Image Resolution	
224 \times 224	
224 \times 224	
224 \times 224	
224 \times 224	
224 \times 224	
224 \times 224	
224 \times 224	


Warmup Epochs	
10	
10	
10	
10	
10	
10	
10	


Max Epochs	
100	
100	
100	
100	
100	
100	
100	


Early Stop Patience	
5	
5	
5	
5	
5	
5	
5	


Optimizer	
AdamW	
AdamW	
AdamW	
AdamW	
AdamW	
AdamW	
AdamW	


LR Schedule	
Cosine	
Cosine	
Cosine	
Cosine	
Cosine	
Cosine	
Cosine	


Weight Decay	
0.01	
0.01	
0.01	
0.01	
0.01	
0.01	
0.01	


Loss Function	
NPE	
CE	
weighted	
NPE	
NPE	
CE	
weighted	


	
	
	
CE & NPE	
	
	
	
CE & NPE	


 \lambda  (for Joint Training)	
–	
–	
0.5	
–	
–	
–	
0.5	



Table 7: Pretraining Hyperparameters: This table describes the hyperparameters for FF, TD, FF+TD, MAE, TD+Masking (TD+Mask), FF+Masking (FF+Mask) and FF+TD+Masking (FF+TD+Masking) pretraining. Note: the hyperparameters for curriculum learning strategies (FF \rightarrow FF+TD, TD \rightarrow FF+TD and TD \rightarrow FF+TD+Masking) use the values as the mentioned depending on the stage in the curriculum.





Parameter	
ViT-S	
DoFA	
SAR-JEPA	
SARATR-X	
SAR-W-MixMAE	
UNet	


	
Backbones	
CopFM	
	
	
	
	


	
	
TerraMind	
	
	
	
	


	
	
SARMAE	
	
	
	
	


Learning Rate	
0.001	
0.001	
0.001	
0.001	
0.001	
0.001	


Batch Size	
192	
64	
128	
64	
192	
192	


Image Resolution	
64 \times 64	
64 \times 64	
64 \times 64	
64 \times 64	
64 \times 64	
64 \times 64	


Max Epochs	
100	
100	
100	
100	
100	
100	


Optimizer	
Adam	
Adam	
Adam	
Adam	
Adam	
Adam	


Loss Function (Crop Type)	
CE	
CE	
CE	
CE	
CE	
CE	


Loss Function (Rest)	
RMSE	
RMSE	
RMSE	
RMSE	
RMSE	
RMSE	


GPU	
A5000	
A5000	
A5000	
A100 (80GB)	
A100 (80GB)	
A5000	



Table 8: Downstream Hyperparameters for Evaluation on the SICKLE benchmark: This table describes the hyperparameters for downstream evaluation on the SICKLE benchmark for crop type mapping, yield estimation, and phenological date prediction. Note: the same hyperparameters are used across all three downstream tasks except for the loss function, where crop type mapping uses cross-entropy (CE) loss while yield estimation and phenological date prediction use root mean squared error (RMSE) loss. SARATR-X and SAR-W-MixMAE use A100 (80GB) due to their high compute requirement.








Component	
Specification	


Architecture	
ViT (Small)	


Patch Size	
 16\times 16 	


Embedding Dimension	
384	


Number of Layers	
12	


Number of Heads	
12	


MLP Ratio	
4.0	


Input Channels	
2 (VV + VH)	


(a) Backbone Configuration	

	



Method	
Component	
Architecture	
Layers	
Heads	
Dim	


FF	
Time Translator	
Transformer	
2	
12	
384	


	
Decoder	
Transformer	
4	
4	
192	


TD	
Classifier	
MLP	
3	
–	
192	


FF + TD	
Time Translator	
Transformer	
2	
12	
384	


	
Decoder	
Transformer	
4	
4	
192	


	
Classifier	
MLP	
3	
–	
192	


MAE	
Decoder	
Transfo
  - rev_ev_a59e6773ba2368c3986d6124 · wrk_72a3eab16df6fb63f1315c9d · parsed_09ff73d9100e1d263f2a4c4e [40000, 48000): rmer	
6	
6	
192	


(b) Task-Specific Components	

	



Table 9: Architecture configurations:
(a) This table describes the ViT-S (Dosovitskiy et al. 2021) backbone architecture used for all pretraining methods.
(b) This table describes the architectural details for the task-specific components for each method.


To pretrain our SAR encoder, we curate a large satellite image time series (SITS) of S1 intensity imagery over Tamil Nadu, India. We illustrate the pipeline for curating the S1 pretraining dataset as follows (Fig 3):


1. 

Download Reference Locations & Timestamps We first download the reference locations and timestamps of S2 imagery from the regional pretraining dataset of Time2Agri (Gupta and Sobti 2026), which we use as a reference to query for S1 imagery, which are chips of shape  224\times 224  spanning 6602 unique spatial locations with temporal coverage from January 2018 to March 2021 at a monthly cadence. We use the S2 locations and timestamps as reference for querying S1 imagery to ensure spatial alignment between the two modalities, to ensure a fair comparison on the role of modality for learning agricultural representations, and to enable potential future work on multimodal pretraining by learning from the same locations and timestamps across both modalities.




2. 

Query Sentinel-1 RTC Collection For each chip boundary and S2 timestamp, we query the Sentinel-1 RTC collection on the Microsoft Planetary Computer (Source et al. 2022) for available S1 acquisitions over that location. We use the RTC product because it is already terrain corrected and projected to a regular grid, which allows us to directly apply the pretext tasks designed for regular grid data (e.g., optical imagery).




3. 

Filter By Temporal Proximity
For the available S1 acquisitions from the previous step, we filter them by temporal proximity to the S2 timestamp, where we select an S1 acquisition only if it is within a 21-day window of the S2 timestamp. If multiple S1 acquisitions are available within the 21-day window, we select the one closest in time to the S2 timestamp, and if no S1 acquisition is available within the 21-day window, we skip that month for that location. We allow a time difference of 21 days to ensure sufficient temporal coverage for the pretraining dataset while ensuring similar phenological state between the S1 and S2 acquisitions. We repeat this process for each monthly S2 timestamp for each location. This results in a total of 242,590 S1 chips across 6602 locations.




4. 

Select and Export to Zarr.
For each chip location, we obtain the satellite image time series (SITS) of the filtered S1 acquisitions, which have two channels corresponding to the VV and VH polarizations, and export them to a Zarr store.



 Refer to caption 
Figure 3: This figure shows the pipeline for constructing the S1 pretraining dataset for Tamil Nadu. We use the publicly released locations and timestamps of S2 imagery from the regional pretraining dataset of Time2Agri (Gupta and Sobti 2026) to sample S1 chips ensuring spatial alignment with an allowed time difference of 21 days. The chips are of the shape  224\times 224  and contain 2 channels corresponding to the VV and VH polarizations of S1.








Appendix B Further Investigation on Decline of Harvest Prediction Performance



B.1 Role of Modality



Figure 4: Distribution of absolute harvest-date prediction errors across the validation set of SICKLE. Results are shown for TD and FF considering both optical (S2) and SAR (S1) pretraining. Boxes represent the interquartile range, horizontal lines indicate medians, diamonds
denote means, and points represent individual samples. Lower values indicate more accurate harvest-date predictions.


To understand the decline in harvest date prediction performance on S1, we compare absolute error across pretraining modality (S1 vs. S2) and pretext tasks TD & FF in Fig 4. Models pretrained on S2 achieve a lower median and mean error, suggesting that the optical modality provides a more reliable signal for harvest date prediction. However, the interquartile ranges of S1 and S2 overlap considerably, indicating that S1 can match or even outperform S2 on individual farms. Fig 5 and Fig 6 illustrate this overlap with qualitative examples across four farms. While TD (S2) achieves the lowest error in (a) and (c), FF (S1) outperforms all other configurations in (b), and FF (S2) and TD (S2) both outperform their S1 counterparts in (d), suggesting no single modality or pretext task is consistently superior across farms for harvest prediction.






B.2 Comparison of S1 Pretraining



Fig 7 and Fig 8 show some examples of harvest date prediction across four farms, comparing our S1 pretrained models: TD, TD+FF (MTL), TD \rightarrow TD+FF (curriculum), and TD \rightarrow TD+FF+90% masking (ours). Our final pipeline: TD \rightarrow TD+FF+90% masking, achieves the lowest harvest prediction error in 3 out of 4 cases (a, c and d).








Appendix C Implementation Details



C.1 Experimental Environment



Table 6 describes the experimental environment for both pretraining and downstream evaluation. For all downstream experiments, we use RTX A5000 (24GB) with exception of SARATR-X (Li et al. 2025) and SAR-W-MixMAE (Caglayan et al. 2026), where we use an A100 (80GB) due to their high compute requirements.






C.2 Pretraining & Downstream Hyperparameters



Table 7 describes the hyperparameters for pretraining FF, TD, FF+TD, TD \rightarrow FF+TD, MAE, TD+Masking, FF+Masking, TD \rightarrow FF+TD+Masking, with curriculum learning experiments using hyperparameters according to the stage (e.g., TD \rightarrow TD+FF use TD’s hyperparameters for Stage I and FF+TD’s hyperparameters for Stage 2).
Table 8 describes the hyperparameters for downstream evaluation using DoFA (Xiong et al. 2024), CopernicusFM (Wang et al. 2025), TerraMind (Jakubik et al. 2025), SAR-JEPA (Li et al. 2024), SARATR-X (Li et al. 2025), SARMAE (Liu et al. 2026), SAR-W-MixMAE (Caglayan et al. 2026), UNet and ViT-S on the SICKLE benchmark.






C.3 Model Architecture



Pretraining



Table 9a describes the ViT-S (Dosovitskiy et al. 2021) backbone which is used by all pretraining methods. The pretext tasks require task-specific components, whose configurations are described in Table 9b.






Downstream



For downstream evaluation on SICKLE, we follow Sani et al. (2024) and Gupta and Sobti (2026), and use a SITS for prediction. To ingest SITS with a single-image backbone, we extract the backbone features at multiple layers (third, sixth, ninth and last layer for Small and Base variants of backbones) for each timestamp and perform a per-layer temporal max pooling. The resulting features are interpolated to form a feature pyramid and are ingested by the UperNet decoder for prediction, similar to Xiong et al. (2024) and Wang et al. (2025). SARATR-X (Li et al. 2025) and SAR-W-MixMAE (Caglayan et al. 2026) do not perform interpolation since they natively output hierarichal features which can be directly used with UperNet.





 Refer to caption 


(a)


 Refer to caption 


(b)



Figure 5: Some examples on harvest date prediction by TD & FF pretrained on S1 and S2. Each row shows three S2 (RGB) and three S1 false-color acquisitions nearest to the ground truth harvest date, with farm boundaries delineated in red. S1 images are visualized as false-color composites (R: VV, G: VH, B: VH - VV) in log domain. Predicted harvest dates are shown for TD (S1), FF (S1), TD (S2), and FF (S2).
(a) TD (S2) achieves the lowest error at 1 day, relying on visible transition from 21/03/2020 to 26/03/2020 despite presence of cloud cover while SAR shows only a slight change.
(b) FF (S1) achieves the best prediction error (11 days) by correctly anticipating the harvest between the transition from dark blue (low VV, high VH and high VH-VV on 14/03/2020) to reddish-brown (intermediate VV, low VH and low VH-VV on 26/03/2020).




 Refer to caption 

  - rev_ev_6488d00b8276b44d01c49a8f · wrk_72a3eab16df6fb63f1315c9d · parsed_09ff73d9100e1d263f2a4c4e [48000, 56000): 

(c)


 Refer to caption 


(d)



Figure 6: Some examples on harvest date prediction by TD & FF pretrained on S1 and S2 (continued from Fig 5). Each row shows three S2 (RGB) and three S1 false-color acquisitions nearest to the ground truth harvest date, with farm boundaries delineated in red. S1 images are visualized as false-color composites (R: VV, G: VH, B: VH - VV) in log domain. Predicted harvest dates are shown for TD (S1), FF (S1), TD (S2), and FF (S2).
(c) FF (S1) and TD (S2) achieve errors of 2 days and 1 day respectively. FF (S1) can correctly locate harvest within transition from 25/02/2021 to 09/03/2021 due to a more darker shade of red (high VV, low VH and low VH-VV), while TD (S2) can capture the stark visible transition from 01/03/2021 to 06/03/2021.
(d) Both FF (S2) and TD (S2) achieve the lowest errors, at 2 days and 3 days respectively, due to the presence of strong transition in optical imagery (from 24/08/2019 to 29/08/2019).



 Refer to caption 


(a)


 Refer to caption 


(b)



Figure 7: Some examples on harvest date prediction by our S1 pretrained models: TD, TD+FF, TD \rightarrow TD+FF and TD \rightarrow TD+FF+90% masking. Each row shows three S2 (RGB) and three S1 false-color acquisitions nearest to the ground truth harvest date, with farm boundaries delineated in red. S1 images are visualized as false-color composites (R: VV, G: VH, B: VH - VV) in log domain. Predicted harvest dates are shown for TD, TD+FF, TD \rightarrow TD+FF and TD \rightarrow TD+FF+90% masking.
(a) TD \rightarrow TD+FF+90% masking perfectly overlaps with ground truth, correctly anticipating a wider spread of red (high VV, low VH and low VH-VV) from 19/02/2020 to 02/03/2020 signifying harvest, while the rest of methods deviates by at least 9 days.
(b) All baselines deviate significantly with a least deviation of 12 days (FF+TD). None of them anticipated a harvest close to peak canopy (low VV, high VH and high VV-VH on 07/02/2020).




 Refer to caption 


(c)


 Refer to caption 


(d)



Figure 8: Some examples on harvest date prediction by our S1 pretrained models: TD, TD+FF, TD \rightarrow TD+FF and TD \rightarrow TD+FF+90% masking (continued from Fig 7). Each row shows three S2 (RGB) and three S1 false-color acquisitions nearest to the ground truth harvest date, with farm boundaries delineated in red. S1 images are visualized as false-color composites (R: VV, G: VH, B: VH - VV) in log domain. Predicted harvest dates are shown for TD, TD+FF, TD \rightarrow TD+FF and TD \rightarrow TD+FF+90% masking.
(c) Both TD and TD \rightarrow TD+FF achieve similar performance with a deviation of 12–13 days. None of them anticipates the harvest between two acquistions showing large VH and VH-VV scattering (17/08/2020 and 29/08/2020).
(d) TD \rightarrow TD+FF+90% masking achieve the least error of 2 days followed by TD \rightarrow TD+FF (3 days) and TD+FF (4 days). All of them correctly captures the harvest event from 02/03/2020 to 14/03/2020 due to increase in VV, but decrease in VH and VH-VV.









References



Al Kader Hammoud et al. (2024)
H. A. Al Kader Hammoud, T. Das, F. Pizzati, P. H. Torr, A. Bibi, and B. Ghanem

On pretraining data diversity for self-supervised learning.

In European Conference on Computer Vision,

pp. 54–71.

Cited by: §1.


Boulch et al. (2018)
A. Boulch, P. Trouvé, E. Koeniguer, F. Janez, and B. L. Saux

Learning speckle suppression in sar images without ground truth: application to sentinel-1 time-series.

In IGARSS 2018 - 2018 IEEE International Geoscience and Remote Sensing Symposium,

Vol. , pp. 2366–2369.

External Links: Document

Cited by: §2.2.


Brown et al. (2025)
C. F. Brown, M. R. Kazmierski, V. J. Pasquarella, W. J. Rucklidge, M. Samsikova, C. Zhang, E. Shelhamer, E. Lahera, O. Wiles, S. Ilyushchenko, N. Gorelick, L. L. Zhang, S. Alj, E. Schechter, S. Askay, O. Guinan, R. Moore, A. Boukouvalas, and P. Kohli

AlphaEarth foundations: an embedding field model for accurate and efficient global mapping from sparse label data.

External Links: 2507.22291,
Link

Cited by: §2.3.


Caglayan et al. (2026)
A. Caglayan, N. Imamoglu, and T. Kouyama

SAR-w-mixmae: polarization-aware self-supervised pretraining for masked autoencoders on sar data.

IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing.

Cited by: §C.1,
§C.2,
§C.3,
§1,
§2.2,
§4.1,
Table 1.


Dalsasso et al. (2021)
E. Dalsasso, L. Denis, and F. Tupin

SAR2SAR: a semi-supervised despeckling algorithm for sar images.

IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing 14 (), pp. 4321–4329.

External Links: Document

Cited by: §2.2.


Dosovitskiy et al. (2021)
A. Dosovitskiy, L. Beyer, A. Kolesnikov, D. Weissenborn, X. Zhai, T. Unterthiner, M. Dehghani, M. Minderer, G. Heigold, S. Gelly, J. Uszkoreit, and N. Houlsby

An image is worth 16x16 words: transformers for image recognition at scale.

External Links: 2010.11929,
Link

Cited by: Table 9,
§C.3,
§3.2.


Du et al. (2025)
Y. Du, Y. Chen, L. Huang, Y. Yang, P. Ghamisi, and Q. Du

SUMMIT: a sar foundation model with multiple auxiliary tasks enhanced intrinsic characteristics.

International Journal of Applied Earth Observation and Geoinformation 141, pp. 104624.

External Links: ISSN 1569-8432,
Document,
Link

Cited by: §2.2.


d’Andrimont et al. (2021)
R. d’Andrimont, A. Verhegghen, G. Lemoine, P. Kempeneers, M. Meroni, and M. van der Velde

From parcel to continental scale – a first european crop type map based on sentinel-1 and lucas copernicus in-situ observations.

Remote Sensing of Environment 266, pp. 112708.

External Links: ISSN 0034-4257,
Document,
Link

Cited by: §4.1.


FAO (2024)
FAO

The state of food and agriculture 2024–value-driven transformation of agrifood systems.

FAO..

Cited by: §1.


Fuller et al. (2023)
A. Fuller, K. Millard, and J. R. Green

CROMA: remote sensing representations with contrastive radar-optical masked autoencoders.

External Links: 2311.00566,
Link

Cited by: §2.1.


Gorelick et al. (2017)
N. Gorelick, M. Hancher, M. Dixon, S. Ilyushchenko, D. Thau, and R. Moore

Google earth engine: planetary-scale geospatial analysis for everyone.

Remote Sensing of Environment 202, pp. 18–27.

External Links: Link

Cited by: §1.


Gupta and Sobti (2026)
M. R. Gupta and A. Sobti

Time2Agri: temporal pretext tasks for agricultural monitoring.

In Proceedings of the AAAI Conference on Artificial Intelligence,

Vol. 40, pp. 38533–38541.

Cited by: Figure 3,
item 1,
§C.3,
§1,
§1,
§2.3,
§3.1,
§3.2,
§3.3,
§3.3,
§4.1,
Table 1,
Abstract.


He et al. (2022)
K. He, X. Chen, S. Xie, Y. Li, P. Dollár, and R. Girshick

Masked autoencoders are scalable vision learners.

In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition,

pp. 16000–16009.

Cited by: §2.2,
§3.3,
§3.4,
§3.4,
§4.1,
Table 1.


Jakubik et al. (2025)
J. Jakubik, F. Yang, B. Blumenstiel, E. Scheurer, R. Sedona, S. Maurogiovanni, J. Bosmans, N. Dionelis, V. Marsocci, N. Kopp, R. Ramachandran, P. Fraccaro, T. Brunschwiler, G. Cavallaro, J. Bernabe-Moreno, and N. Longépé

TerraMind: large-scale generative multimodality for earth observation.

External Links: 2504.11171,
Link

Cited by: §C.2,
§2.1,
§4.1,
Table 1.


Li et al. (2025)
W. Li, W. Yang, Y. Hou, L. Liu, Y. Liu, and X. Li

SARATR-x: toward building a foundation model for sar target recognition.

External Links: 2405.09365,
Link

Cited by: §C.1,
§C.2,
§C.3,
§2.2,
§4.1,
Table 1.


Li et al. (2024)
W. Li, W. Yang, T. Liu, Y. Hou, Y. Li, Z. Liu, Y. Liu, and L. Liu

Predicting gradient is better: exploring self-supervised learning for sar atr with a joint-embedding predictive architecture.

ISPRS Journal of Photogrammetry and Remote Sensing 218, pp. 326–338.

External Links: ISSN 0924-2716,
Document,
Link

Cited by: §C.2,
§1,
§2.2,
§4.1,
Table 1.


Li et al. (2026)
W. Li, S. Liang, K. Chen, Y. Chen, H. Ma, J. Xu, Y. Ma, Y. Zhang, S. Guan, H. Fang, and Z. Shi

AgriFM: a multi-source temporal remote sensing
  - rev_ev_2679c9635fed0bbfd3f7fa85 · wrk_72a3eab16df6fb63f1315c9d · parsed_09ff73d9100e1d263f2a4c4e [56000, 60320):  foundation model for agriculture mapping.

Remote Sensing of Environment 334, pp. 115234.

External Links: ISSN 0034-4257,
Link,
Document

Cited by: §2.3.


Liu et al. (2026)
D. Liu, D. Wang, H. Wang, H. Chen, W. Jiang, Y. Cheng, H. Guo, W. Cui, and J. Zhang

Sarmae: masked autoencoder for sar representation learning.

In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,

pp. 6496–6507.

Cited by: §C.2,
§1,
§2.2,
§4.1,
Table 1.


Lu et al. (2025)
S. Lu, J. Guo, J. R. Zimmer-Dauphinee, J. M. Nieusma, X. Wang, P. VanValkenburgh, S. A. Wernke, and Y. Huo

Vision foundation models in remote sensing: a survey.

External Links: 2408.03464,
Link

Cited by: §1.


[20]
Microsoft

Microsoft planetary computer.

Note: https://planetarycomputer.microsoft.com/Accessed 2026-03-05

Cited by: §3.1.


Moreira et al. (2013)
A. Moreira, P. Prats-Iraola, M. Younis, G. Krieger, I. Hajnsek, and K. P. Papathanassiou

A tutorial on synthetic aperture radar.

IEEE Geoscience and Remote Sensing Magazine 1 (1), pp. 6–43.

External Links: Document

Cited by: §1.


Sani et al. (2024)
D. Sani, S. Mahato, S. Saini, H. K. Agarwal, C. C. Devshali, S. Anand, G. Arora, and T. Jayaraman

SICKLE: a multi-sensor satellite imagery dataset annotated with multiple key cropping parameters.

In Proceedings of the IEEE/CVF Winter Conference on Applications of Computer Vision (WACV),

pp. 5995–6004.

Cited by: §C.3,
§1,
§3.1.


Shi et al. (2023)
C. Shi, C. Sun, Y. Wu, and Y. Jia

Video anomaly detection via sequentially learning multiple pretext tasks.

In 2023 IEEE/CVF International Conference on Computer Vision (ICCV),

Vol. , pp. 10296–10306.

External Links: Document

Cited by: §3.5.


Source et al. (2022)
Microsoft/planetarycomputer: october 2022

External Links: Document,
Link

Cited by: item 2.


Steele-Dunne et al. (2017)
S. C. Steele-Dunne, H. McNairn, A. Monsivais-Huertero, J. Judge, P. Liu, and K. Papathanassiou

Radar remote sensing of agricultural canopies: a review.

IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing 10 (5), pp. 2249–2273.

Cited by: §1.


Tong and Wang (2026)
X. Tong and S. Wang

Invariant features for global crop type classification.

External Links: 2509.03497,
Link

Cited by: §1.


Ulaby et al. (2014)
F. Ulaby, D. Long, W. Blackwell, C. Elachi, A. Fung, C. Ruf, K. Sarabandi, J. Zyl, and H. Zebker

Microwave radar and radiometric remote sensing.

External Links: ISBN 978-0-472-11935-6

Cited by: §3.1.


Ulaby (1986)
F. T. Ulaby

Microwave remote sensing active and passive.

theory to applications, pp. 2059–2081.

Cited by: §1.


Van Tricht et al. (2023)
K. Van Tricht, J. Degerickx, S. Gilliams, D. Zanaga, M. Battude, A. Grosu, J. Brombacher, M. Lesiv, J. C. L. Bayas, S. Karanam, S. Fritz, I. Becker-Reshef, B. Franch, B. Mollà-Bononad, H. Boogaard, A. K. Pratihast, B. Koetz, and Z. Szantoi

WorldCereal: a dynamic open-source system for global-scale, seasonal, and reproducible crop and irrigation mapping.

Earth System Science Data 15 (12), pp. 5491–5515.

External Links: Link,
Document

Cited by: §1.


Vaswani et al. (2023)
A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, L. Kaiser, and I. Polosukhin

Attention is all you need.

External Links: 1706.03762,
Link

Cited by: §3.2.


Wang et al. (2024)
Y. Wang, C. M. Albrecht, N. A. A. Braham, C. Liu, Z. Xiong, and X. X. Zhu

Decoupling common and unique representations for multimodal self-supervised learning.

External Links: 2309.05300,
Link

Cited by: §2.1.


Wang et al. (2025)
Y. Wang, Z. Xiong, C. Liu, A. J. Stewart, T. Dujardin, N. I. Bountos, A. Zavras, F. Gerken, I. Papoutsis, L. Leal-Taixé, and X. X. Zhu

Towards a unified copernicus foundation model for earth vision.

External Links: 2503.11849,
Link

Cited by: §C.2,
§C.3,
§2.1,
§4.1,
Table 1.


Xiao et al. (2018)
T. Xiao, Y. Liu, B. Zhou, Y. Jiang, and J. Sun

Unified perceptual parsing for scene understanding.

External Links: 1807.10221,
Link

Cited by: §4.1.


Xiong et al. (2024)
Z. Xiong, Y. Wang, F. Zhang, A. J. Stewart, J. Hanna, D. Borth, I. Papoutsis, B. L. Saux, G. Camps-Valls, and X. X. Zhu

Neural plasticity-inspired multimodal foundation model for earth observation.

External Links: 2403.15356,
Link

Cited by: §C.2,
§C.3,
§2.1,
§4.1,
Table 1.






  - rev_ev_7bee9eb9e37d32aa721bc29b · wrk_04b62ec014785d42cc78ee55 · abs_56ec0b38b0677976a2413e24 [0, 1748): Pleural effusion semantic segmentation can significantly enhance the accuracy and timeliness of clinical diagnosis and treatment by precisely identifying disease severity and lesion areas. Currently, semantic segmentation of pleural effusion CT images faces multiple challenges. These include similar gray levels between effusion and surrounding tissues, blurred edges, and variable morphology. Existing methods often struggle with diverse image variations and complex edges, primarily because direct feature concatenation causes semantic gaps. To address these challenges, we propose the Dual-Branch Interactive Fusion Attention model (DBIF-AUNet). This model constructs a densely nested skip-connection network and innovatively refines the Dual-Domain Feature Disentanglement module (DDFD). The DDFD module orthogonally decouples the functions of dual-domain modules to achieve multi-scale feature complementarity and enhance characteristics at different levels. Concurrently, we design a Branch Interaction Attention Fusion module (BIAF) that works synergistically with the DDFD. This module dynamically weights and fuses global, local, and frequency band features, thereby improving segmentation robustness. Furthermore, we implement a nested deep supervision mechanism with hierarchical adaptive hybrid loss to effectively address class imbalance. Through validation on 1,622 pleural effusion CT images from Southwest Hospital, DBIF-AUNet achieved IoU and Dice scores of 80.1% and 89.0% respectively. These results outperform state-of-the-art medical image segmentation models U-Net++ and Swin-UNet by 5.7%/2.7% and 2.2%/1.5% respectively, demonstrating significant optimization in segmentation accuracy for complex pleural effusion CT images.

### NP-2 · 比较证据不足，尚不能作出新颖性判断

将光谱特征与地形特征融合构建耕地识别影像，以信息互补改善丘陵区耕地提取效果。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有保留卡片主要涉及其他模态、任务或评价设置：有的确认了多源融合或互补信息的一般做法，也有道路分割研究报告了IoU提升，但没有一篇已评文献披露目标所述的完整组合——构建光谱单独与光谱—地形融合两类影像用于耕地提取，并证明融合模型相对仅光谱模型的IoU、OA和Kappa均提高。其余卡片对这些具体特征多为摘要或片段未提及、无法确认，不能据此认定存在差异或新颖性。因此，现有证据不足以对该查新点作出新颖性裁定。  
**置信度：** 0.96  
**报告摘要：** 已有研究采用多源遥感信息融合或互补特征支持分类、检测与分割；例如，SPCNet融合高光谱与SAR/LiDAR信息，MQCODet融合RGB与热红外信息，均与本查新点所述光谱—地形特征融合并非相同输入组合。道路表面分割研究报告了相对二值基线的IoU提升，但其对象和比较设置不同，且未提供OA、Kappa结果。现有材料未确认有文献同时披露仅光谱与光谱—地形两类耕地识别影像及三项指标的对应对照，因此尚不足以判断该完整技术组合的新颖性。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_662a818166f4b81fcf7b1efc：已读摘要可用于有限比较：该文提出面向高光谱与SAR/LiDAR联合分类的SPCNet，描述共享空间模式建模及区域自适应模态权重融合，并报告若干数据集上的分类表现。摘要未说明构建光谱单独与光谱—地形两类影像、信息互补机制的具体条件，也未报告与仅光谱模型相比的IoU、OA和Kappa指标；这些细节不能由摘要确认。
F1：摘要说明该文提出用于高光谱与SAR/LiDAR联合分类的网络，但未确认其构建光谱单独及光谱—地形两类影像并用于耕地提取；影像构建方式和任务条件仍未知。
F2：摘要确认该文采用区域自适应模态分配器进行多源特征融合，但未说明融合对象为光谱与地形特征，也未确认其以信息互补为机制；具体模态及互补条件仍未知。
F3：摘要仅报告SPCNet在若干数据集上优于若干先进方法，未报告与仅光谱模型的对照，也未给出IoU、OA和Kappa三项指标的比较；所需评价设置和结果无法确认。 (cards: card_802663fb40bd67697a2e3ad1)
  - wrk_0bf18c17aba6f87c03ff114f：已读材料可用于有限比较：MQCODet明确采用RGB与热红外双模态特征，进行跨模态对齐、区域可靠性加权融合，并报告检测实验及组件消融结果。其对象、输入模态、任务和评价指标均与耕地提取不同；已读内容未确认光谱与地形特征影像构建，也未报告IoU、OA、Kappa相对于仅光谱模型的比较。
F1：已读方法部分说明输入为RGB图像及配对热红外图像，并将两路特征对齐、融合后用于行人检测；未确认构建光谱单模态与光谱—地形融合两类影像并用于耕地提取，故不足以判断该特征。
F2：原文直接说明RGB与热红外提供互补信息，并披露区域可靠性加权融合机制；但该机制针对视觉与热信息，不是光谱与地形特征，故不足以确认所述特征关系。
F3：已读实验报告RGB-T行人及车辆检测的mAP等指标，并有组件消融比较；未见IoU、OA、Kappa相对于仅光谱特征模型的结果，因此不足以判断该特征。 (cards: card_6a4efb1207241d9dea3509cc)
  - wrk_9584753f3a3dc6ac81ff16d9：已读摘要及正文片段可用于有限比较：该文明确描述道路表面分割中的中心线、宽度分支、专门表面分支及学习式融合，并报告相对于二值基线的IoU提升。材料未披露光谱与地形特征构成的耕地识别影像，也未报告OA或Kappa；其任务对象、输入特征和比较设置均不同，不能据此判断这些特征在全文中的情况。
F1：已读正文描述以RGB影像为输入，并通过中心线、宽度及道路表面分支进行道路分割；未见仅光谱与光谱加地形两类影像用于耕地提取的机制，故不足以判断该特征。
F2：原文确认其融合的是中心线、宽度及道路分支的特征或输出，用于道路表面预测；没有确认光谱与地形特征的互补融合机制，因此不足以判断该特征。
F3：原文直接报告道路表面IoU由二值基线的64.53%升至多任务模型的65.53%，确认了IoU这一部分；比较并非光谱与光谱—地形模型，且未报告OA或Kappa，故其余必要条件未确认。 (cards: card_a7c919acbe71966f28b5b7b5)
  - wrk_c85c693594508b4612476196：已读材料涵盖该文献的任务设定、序列特征融合机制及跨视角地理定位实验，可用于比较其序列图像冗余抑制、空间布局保留和检索性能报告。材料明确其输入为地面图像序列与卫星影像，SCF依据相邻图像局部相关性筛选非重叠特征并重建序列特征图；实验报告R@k等检索指标。已读内容未确认光谱与地形特征融合、耕地提取，也未报告IoU、OA或Kappa及相应的仅光谱对照。
F1：原文说明SCF处理地面图像序列的局部特征，通过相邻图像相关性筛选非重叠区域并重建全局特征图；这确认的是序列特征融合机制，未确认光谱单独影像与光谱—地形融合影像两类输入，也未涉及耕地提取。
F2：原文确认SCF保留相邻地面图像中低相关、非重叠的地理信息，并称Geo-InfoNCE结合视觉特征距离与GPS地理距离；这些是序列冗余处理和度量学习中的互补信息，未确认光谱与地形特征的融合机制。
F3：已读实验材料报告的是SeqGeo和CrossRoad-66K上的R@1、R@5、R@10及R@1%检索结果；未确认IoU、OA、Kappa指标，也未提供仅光谱模型与融合模型的对应比较。 (cards: card_f8c3d1b3cc5aa22b301c170a)
  - wrk_2fc5afcb26eaa100031c8499：已读摘要可用于有限比较：确认该文提出面向洪水理解与分割的模型，并采用通用—特定特征融合机制处理云或山影干扰，且报告洪水分割性能提升。摘要未说明光谱与地形特征的组合、耕地提取、两类输入影像的设置，也未报告与仅光谱模型对比的IoU、OA和Kappa，因此这些具体关系仍无法判断。
F1：摘要说明该文构建洪水多模态基准并提出洪水像素解码器，但未说明构建光谱单独与光谱—地形融合两类影像用于耕地提取，故该特征关系无法确认。
F2：摘要确认作者提出通用—特定特征融合以应对洪水分割中的云或山影干扰，但未说明融合光谱与地形特征或以二者互补为目的，故无法确认该特征。
F3：摘要仅报告相对现有VLM和洪水分割模型的洪水分割性能提升，未给出IoU、OA、Kappa，也未说明与仅光谱特征模型比较，故无法判断该指标关系。 (cards: card_be23519d7434df96c12a9e3f)
  - wrk_dcfb64b286208ea4013d3ded：已读材料为该文摘要，足以确认其提出 FSCM-Net，并以频率感知依赖学习及结构自适应局部细化进行高光谱图像融合；其中 SC-DFF 结合 MSI 的结构张量线索与 HSI 细节表示，实验概述涉及空间细节重建和光谱保持。摘要未确认耕地提取、光谱与地形特征构成的两类输入影像，也未报告与目标指标对应的比较结果；这些判断仅限于已读摘要。
F1：摘要描述的是高光谱图像融合网络及其 MSI 结构线索与 HSI 细节表示的处理，未说明构建光谱单独影像和光谱—地形融合影像并用于耕地提取；该特征的关键机制无法由已读材料确认。
F2：摘要确认 SC-DFF 融合 MSI 结构张量线索与 HSI 细节表示，但没有确认这些分别是光谱与地形特征，也未说明以二者互补实现目标用途；因此不能据此确认该特征。
F3：摘要仅概述该方法在空间细节重建和光谱保持方面的表现，未报告 IoU、OA、Kappa，也未与仅光谱特征模型作相应比较；所需指标关系无法判断。 (cards: card_b389d1e8ce53013903bebbc3)
  - wrk_945c0b3a8682d0597ab404cc：已读材料为该文摘要，足以确认其提出并评估了融合长波红外总强度与偏振信息的跨模态图像融合方法，且摘要称两类信息具有互补性，并报告了融合指标及下游车辆检测结果。摘要未说明光谱与地形特征、耕地提取，也未报告与仅光谱模型对照的 IoU、OA、Kappa，因此只能用于有限的融合互补机制比较，不能据此判断这些具体特征是否在全文其他部分出现。
F1：摘要描述的是红外强度与偏振信息融合及车辆检测，未确认构建光谱单独与光谱—地形两类影像，也未涉及耕地提取；该特征关系无法由已读摘要判断。
F2：摘要直接说明红外偏振信息反映材料属性和几何信息，并为红外强度提供互补信息，且该文提出融合两者的模型；因此确认了不同模态融合以利用互补信息这一部分机制，但所融合的并非光谱与地形特征，不能确认目标特征所指的具体特征组合。
F3：摘要报告该方法在若干融合指标上优于比较方法，并给出车辆检测 mAP，但未报告 IoU、OA、Kappa，也未说明与仅光谱特征模型比较；所需指标及对照关系无法判断。 (cards: card_1e08916db67ee65e927d3276)
  - wrk_119ee4a62912b611dd4cbd48：已读摘要确认该文提出用于多光谱无人机多目标跟踪的 DSATrack，并将多光谱信息经特征融合注入 RPN 分支以生成目标感知提议；摘要还报告其相对 DiffusionTrack 基线的 HOTA、MOTA 和 IDF1 提升。材料可用于有限比较其多光谱特征融合及跟踪性能报告，但未确认耕地提取、地形特征互补，或 IoU、OA、Kappa 相对仅光谱模型的比较；这些摘要未涉及的内容不能据此推及全文。
F1：摘要说明多光谱信息被融合进 RPN 分支以生成目标感知提议，但未说明构建光谱单独与光谱—地形两类影像，也未涉及耕地提取，故不足以确认该特征。
F2：摘要确认的是多光谱信息与 RPN 特征融合，未说明融合地形特征或以光谱—地形互补为目的；因此无法确认该特征。
F3：摘要报告相对 DiffusionTrack 基线的 HOTA、MOTA 和 IDF1 提升，但未报告 IoU、OA、Kappa，也未比较融合特征模型与仅光谱模型，故无法确认该特征。 (cards: card_ba54b541f7ba172959e99358)

**原文核验证据：**
  - rev_ev_6f318e4c83f5feed26071125 · wrk_662a818166f4b81fcf7b1efc · abs_b2db976339f63619f14ddb6d [0, 1036): Multi-source remote sensing data classification has received growing attention recently. However, existing methods still struggle to jointly model long-range contextual dependencies and shared spatial patterns across heterogeneous modalities. To address this issue, we propose a Shared-Pattern Collaborative Network (SPCNet) for HSI and SAR/LiDAR joint classification. To enhance cross-modal collaborative learning, Shared-Pattern Collaborative Block (SPCB) is designed by introducing a shared large-kernel operator and a dynamic convolution branch, enabling the network to capture common spatial structures and content-adaptive local features. Furthermore, Region-Adaptive Modality Allocator (RAMA) is developed to assign spatially varying modality weights for reliable feature fusion. Experiments on Houston2013, Augsburg, and Houston2018 datasets demonstrate that SPCNet achieves superior classification performance over several state-of-the-art methods. The code will be made publicly available at https://github.com/oucailab/SPCNet
  - rev_ev_18cd0958489dfd4df2aa98a5 · wrk_0bf18c17aba6f87c03ff114f · parsed_e84e3700f18e64226aee12f9 [0, 8000): 
MQCODet: Modality Quality-Guided Collaborative Optimization for UAV-Based RGB-T Tiny Pedestrian Detection

Journal: ISPRS Journal of Photogrammetry and Remote Sensing


Hui Li

Email: lihui242@mails.ucas.ac.cn

Address: State Key Laboratory of Optical Field Manipulation Science and Technology, Institute of Optics and Electronics, Chinese Academy of Sciences, Chengdu 610209, China

Address: School of Electronic, Electrical and Communication Engineering, University of Chinese Academy of Sciences, Beijing 100049, China

Note: Hui Li and Jianbo Ma contributed equally to this work.

  
Jianbo Ma

Email: majianbo22@mails.ucas.ac.cn

Address: State Key Laboratory of Optical Field Manipulation Science and Technology, Institute of Optics and Electronics, Chinese Academy of Sciences, Chengdu 610209, China

Address: School of Electronic, Electrical and Communication Engineering, University of Chinese Academy of Sciences, Beijing 100049, China

Note: Hui Li and Jianbo Ma contributed equally to this work.

  
Hui Luo

Email: luohui19@mails.ucas.ac.cn

Address: State Key Laboratory of Optical Field Manipulation Science and Technology, Institute of Optics and Electronics, Chinese Academy of Sciences, Chengdu 610209, China

Corresponding author: Corresponding authors: Hui Luo and Jianlin Zhang.

  
Guanglin Qi

Email: qiguanglin@ioe.ac.cn

Address: State Key Laboratory of Optical Field Manipulation Science and Technology, Institute of Optics and Electronics, Chinese Academy of Sciences, Chengdu 610209, China

  
Zhixing Wang

Email: 202111012048@std.uestc.edu.cn

Address: State Key Laboratory of Optical Field Manipulation Science and Technology, Institute of Optics and Electronics, Chinese Academy of Sciences, Chengdu 610209, China

  
Haorui Zuo

Email: zuohaorui@ioe.ac.cn

Address: State Key Laboratory of Optical Field Manipulation Science and Technology, Institute of Optics and Electronics, Chinese Academy of Sciences, Chengdu 610209, China

  
Jianlin Zhang

Email: jlin@ioe.ac.cn

Address: State Key Laboratory of Optical Field Manipulation Science and Technology, Institute of Optics and Electronics, Chinese Academy of Sciences, Chengdu 610209, China

Corresponding author: Corresponding authors: Hui Luo and Jianlin Zhang.



Abstract

    
Unmanned aerial vehicle (UAV)-based RGB-thermal (RGB-T) remote sensing provides complementary visual and thermal information for pedestrian perception under complex aerial observation conditions. However, detecting tiny pedestrians in UAV-based RGB-T imagery remains challenging due to cross-modal spatial heterogeneity, manifested as modality quality imbalance and spatial position misalignment. Existing RGB-T detectors primarily address these challenges at the feature fusion stage, without establishing an effective coupling between feature fusion and object localization, potentially resulting in suboptimal detection performance. To address this limitation, we introduce a Modality Quality-Guided Collaborative Optimization Detector (MQCODet), which extends modality quality from a fusion prior to a localization supervision cue. Specifically, we propose a Dynamic Calibration and Region-Aware Fusion (DCRF) module that progressively refines cross-modal spatial alignment and performs region-aware fusion to generate reliable multi-scale features and a scene-level modality quality prior. We further design an Efficient Contextual Interaction (ECI) encoder to enhance multi-scale feature interaction while preserving fine-grained spatial details. Moreover, we propose a Modality-Aware Adaptive (MAA) loss that incorporates the modality prior and object scale to adaptively balance spatial consistency and geometric similarity for localization supervision.
Extensive experiments demonstrate that MQCODet surpasses state-of-the-art methods on two UAV-based RGB-T tiny pedestrian detection benchmarks while achieving real-time inference on the edge platform.

  



Keywords: 

UAV-based RGB-T tiny object detection , modality awareness , region-aware fusion , bounding-box regression




1 Introduction



Unmanned aerial vehicle (UAV)-based RGB-T pedestrian detection has emerged as an important remote sensing task. UAV-based sensing systems provide flexible observation perspectives and broad spatial coverage, while RGB and thermal modalities offer complementary visual information. These advantages enable reliable pedestrian perception across diverse scenarios, including disaster rescue (Zhang et al., 2025a), traffic monitoring (Sun et al., 2022; Ma et al., 2025), and public surveillance (Du et al., 2018; Zhu et al., 2018).
Despite its practical value and potential for all-day perception, UAV-based RGB-T pedestrian detection remains challenging under complex imaging conditions, where modality quality exhibits substantial variation across scenes and spatial regions.




These variations stem from the distinct motion patterns of UAV platforms (Ma et al., 2026) and the different imaging mechanisms of RGB and thermal sensors (Hwang et al., 2015), resulting in pronounced cross-modal spatial heterogeneity that hinders reliable tiny pedestrian detection.
Specifically, this heterogeneity mainly exhibits two aspects: modality quality imbalance and spatial position misalignment. Modality quality imbalance refers to the spatial heterogeneity of modality quality. For example, the visible modality degrades in low-light regions, whereas the thermal modality becomes unreliable in areas with high background radiation (see Fig. 1(a)).
Such spatially varying modality quality complicates cross-modal feature fusion, as unreliable responses may impair object representations.
Furthermore, inherent viewpoint differences between RGB and thermal sensors lead to spatial misalignment of the same object across the paired images, which is particularly detrimental to tiny pedestrians with limited spatial details and high sensitivity to slight spatial displacement (see Fig. 1(b)).
Consequently, effectively mitigating cross-modal spatial heterogeneity is essential for UAV-based RGB-T tiny pedestrian detection under complex aerial conditions.



 Refer to caption 
Figure 1: Challenges in UAV-based RGB-T tiny pedestrian detection.
(a) Regional modality quality imbalance. Low illumination and thermal clutter cause spatially varying modality reliability within a scene. Green and red boxes denote reliable and unreliable regions, respectively.
(b) Spatial position misalignment. Yellow circles denote thermal pedestrian locations, and red circles denote RGB pedestrian locations. Spatial offsets impair cross-modal correspondence.


Existing RGB-T detection methods have explored different strategies to mitigate cross-modal spatial heterogeneity.
Illumination-aware fusion methods (Zhang et al., 2023c; Hu et al., 2025; Zhao et al., 2025a) exploit environmental conditions to adaptively adjust the contributions of RGB and thermal modalities during fusion, improving robustness to global or local illumination changes.
However, illumination cues alone cannot capture cross-modal spatial correspondence, potentially resulting in suboptimal fusion under spatial position misalignment.
Alignment-aware fusion paradigms (Yuan and Wei, 2024; Guo et al., 2024; Peng et al., 2025a) establish cross-modal spatial correspondence before or during feature interaction, mitigating the adverse effects of spatial position misalignment.
Nevertheless, these paradigms focus on spatial correspondence without explicitly modeling spatially varying modality reliability, potentially limiting adaptive modality fusion.
Recently, some works (Zhang et al., 2023b; Zhang et al., 2025b) have explored quality-aware fusion strategies that incorporate regional modality quality to guide spatially adaptive fusion, enabling dynamic weighting of modality contributions.
However, these methods primarily use modality quality to guide feature fusion, without propagating this reliability information to subsequent localization.
This separation betw
  - rev_ev_57a4a33267f6eac85061f998 · wrk_0bf18c17aba6f87c03ff114f · parsed_e84e3700f18e64226aee12f9 [8000, 16000): een quality-aware feature construction and quality-agnostic localization is particularly problematic for UAV-based RGB-T tiny pedestrian detection, where localization is sensitive to local modality reliability.




Building on this insight, we propose a Modality Quality-Guided Collaborative Optimization Detector (MQCODet) for UAV-based RGB-T tiny pedestrian detection.
MQCODet is a unified detection framework that propagates modality quality from cross-modal feature fusion to localization supervision, while jointly enhancing cross-modal alignment and contextual feature interaction.
First, we propose a Dynamic Calibration and Region-Aware Fusion (DCRF) module to address modality quality imbalance and spatial position misalignment.
DCRF progressively refines cross-modal spatial alignment and performs region-aware fusion to generate reliable multi-scale fused features and a scene-level modality prior.
Second, we introduce an Efficient Contextual Interaction (ECI) encoder that enhances multi-scale feature interaction while preserving fine-grained spatial details through lightweight channel recalibration.
Third, we introduce a Modality-Aware Adaptive (MAA) loss that leverages a scene-level modality prior to adaptively balance spatial consistency and geometric similarity for localization supervision.



 Refer to caption 
Figure 2: Accuracy and complexity comparison on RGBTDronePerson. The vertical axis shows  mAP_{50}^{\mathrm{all}} , the horizontal axis shows parameter count, and bubble area indicates FLOPs. MQCODet achieves the highest detection accuracy while offering a favorable trade-off between accuracy and computational complexity.


As shown in Fig. 2, MQCODet achieves a favorable accuracy-efficiency trade-off on RGBTDronePerson, demonstrating its effectiveness while maintaining computational efficiency.
The main contributions can be summarized as follows:


1. 

We propose a modality quality-guided collaborative optimization paradigm that extends modality quality from a fusion prior to a localization supervision cue, unifying quality-aware feature fusion and reliability-aware localization for UAV-based RGB-T tiny pedestrian detection.




2. 

We develop a Dynamic Calibration and Region-Aware Fusion module with an Efficient Contextual Interaction encoder to refine cross-modal spatial alignment, enhance regional feature fusion, and preserve fine-grained details in multi-scale representations.




3. 

We introduce a modality-aware adaptive loss that leverages scene-level modality prior and object scale to adaptively balance spatial consistency and geometric similarity for accurate pedestrian localization.










2 Related Work



2.1 UAV Object Detection



UAV imagery contains dense pedestrians with small spatial extent, large scale variation, and cluttered backgrounds (Ma et al., 2024a). The UAV benchmark (Du et al., 2018) and VisDrone (Zhu et al., 2018) established standard testbeds for detection under diverse aerial conditions. Early detectors improved aerial representations through feature pyramids (Lin et al., 2017a), class-balanced supervision (Lin et al., 2017b), and adaptive spatial sampling (Dai et al., 2017; Ma et al., 2024b). Later studies strengthened tiny-object features with sparse high-resolution queries (Yang et al., 2022) or auxiliary super-resolution learning (Zhang et al., 2023a). The listed methods improve scale handling and spatial detail, but visible imagery alone cannot support reliable perception under poor illumination.
Recent UAV detectors exploit RGB and thermal observations to improve all-day perception. COXNet (Peng et al., 2025a) couples adaptive alignment with cross-level scale integration. IM-CMDet (Luo et al., 2025) combines intramodal enhancement and cross-modal fusion. Dynamic gated fusion (Gu et al., 2025; Li et al., 2025) adjusts multimodal feature aggregation, while LF-DETR (Qi et al., 2026) strengthens frequency cues within a DETR detector. C2DFF-Net further combines spatial and frequency information within a multimodal remote-sensing detector (Zhang et al., 2025b). HyperDet (Li et al., 2026) further models higher-order relations across modalities.
Existing UAV detectors treat alignment, scale interaction, and
localization as independent components.
Such decoupled optimization prevents modality reliability from guiding the detection process.






2.2 RGB-T Object Detection



RGB-T object detection exploits color and texture from RGB images and thermal responses under limited illumination. The KAIST benchmark (Hwang et al., 2015) supported early multispectral pedestrian detection, while cross-modal representation learning (Xu et al., 2017) established joint feature learning across both modalities. More recently, a visible–thermal tiny-object benchmark has extended multispectral evaluation to the challenging small-object regime (Ying et al., 2025). Illumination-aware detection (Li et al., 2019) adjusted modality contributions with a global scene estimate. Shadows, thermal clutter, and uneven radiation create local quality variations beyond global scene estimates. Region-dependent degradation therefore requires spatially resolved modality assessment.
Cross-modal misalignment creates another source of unreliable evidence. Weakly aligned learning (Zhang et al., 2019) reduced dependence on accurate registration. C2Former (Yuan and Wei, 2024) learned calibrated correspondence with cross-attention, while adaptive offset learning (Chen et al., 2024) and reflectance-guided alignment (Zhao et al., 2025c) corrected spatial offsets in UAV imagery. Alignment improves feature correspondence but does not determine the reliability of aligned responses. A reliable detector must jointly estimate spatial correspondence and regional modality quality.
Feature fusion methods select complementary responses after feature extraction. GAFF (Zhang et al., 2021) uses guided attention, and ICAFusion (Shen et al., 2024) performs iterative cross attention. GM-DETR (Xiao et al., 2024) introduces an efficient fusion encoder for end-to-end detection. MGFM (Wang et al., 2024) and WaveMamba (Zhu et al., 2025) model cross-modal dependencies with state-space architectures. Removal-then-selection (Zhao et al., 2025b) suppresses degraded information before feature selection. For UAV-based tiny pedestrian detection, QFDet (Zhang et al., 2023b) and CCRDet (Gu et al., 2026) use regional scene cues to improve complementary fusion. Existing fusion methods confine modality quality to feature aggregation. Independent localization losses ignore the reliability of multimodal evidence.






2.3 Tiny Object Localization



Tiny-object localization requires stable supervision because a small coordinate shift causes a relative box error. IoU-based losses optimize geometric overlap. GIoU (Rezatofighi et al., 2019) extends overlap supervision to disjoint boxes, while DIoU (Zheng et al., 2020) adds center distance and aspect ratio constraints. Overlap-based objectives remain sensitive to pixel perturbations when a pedestrian occupies a few pixels. NWD (Xu et al., 2022) represents boxes as Gaussian distributions and provides smoother supervision for aerial tiny objects. Deformation sensitive localization (Tang et al., 2025) links RGB-T fusion with geometric variation. Distribution-based objectives improve stability for tiny boxes, but weaker boundary constraints can reduce localization precision for larger boxes.
DETR variants improve localization through query design and distribution refinement. Deformable DETR (Zhu et al., 2020) samples sparse multiscale features. DAB-DETR (Liu et al., 2022) formulates queries as dynamic anchor boxes, and DINO (Zhang et al., 2022a) improves query initialization and denoising. RT-DETR (Zhao et al., 2024) develops an efficient hybrid encoder for real-time detection. D-FINE (Peng et al., 2025b) refines box distributions, while DEIM (Huang et al., 2025b) improves matching quality and convergence. Localization objectives apply 
  - rev_ev_bf4f2786412fde266e869251 · wrk_0bf18c17aba6f87c03ff114f · parsed_e84e3700f18e64226aee12f9 [16000, 24000): fixed regression rules across object scales and imaging conditions. Fixed rules cannot account for scale-dependent geometry or region-dependent modality ambiguity.








3 Methodology



This section presents the proposed MQCODet framework. Section 3.1 describes the overall architecture. Section 3.2 introduces the Dynamic Calibration and Region-Aware Fusion (DCRF) module. Section 3.3 presents the Efficient Contextual Interaction (ECI) encoder. Section 3.4 details the Modality-Aware Adaptive (MAA) localization loss.




3.1 Overall Architecture



Fig. 3(a) presents the overall architecture of MQCODet. Given an RGB image  I^{\mathrm{rgb}}  and its paired thermal image  I^{\mathrm{t}} , we use two independent backbones to extract modality-specific features. Both inputs are represented as three-channel images,  I^{m}\in\mathbb{R}^{3\times H\times W} , where  H  and  W  denote the input height and width. The two backbones have identical architectures and are initialized from the same pretrained weights, but maintain separate trainable parameters during joint optimization. Each branch extracts features at four levels and projects them to a common channel dimension:




	
 F_{\ell}^{m}=\Psi_{\ell}^{m}\!\left(\Phi_{\ell}^{m}(I^{m})\right),\qquad m\in\{\mathrm{rgb},\mathrm{t}\},\quad\ell\in\{2,3,4,5\}. 	
	
(1)	


Here,  m  indexes the modality and  \ell  the feature level. The mapping  \Phi_{\ell}^{m}  extracts the level- \ell  feature from the corresponding modality-specific backbone, and  \Psi_{\ell}^{m}  denotes a separate  1\times 1  convolution followed by batch normalization for each modality and level. The projected feature  F_{\ell}^{m}\in\mathbb{R}^{C_{f}\times H_{\ell}\times W_{\ell}}  has  C_{f}=192  channels, with  H_{\ell}=H/2^{\ell}  and  W_{\ell}=W/2^{\ell} .




At each level, DCRF aligns the RGB features to the thermal reference and fuses the two modalities according to their regional reliability. ECI then exchanges information across the fused feature levels through top-down and bottom-up paths. Finally, the query-based detection decoder predicts object categories and bounding boxes. During training, MAA combines a scene-level quality prior derived from DCRF responses with object scale and boundary-distribution ranking to balance spatial consistency and geometric similarity in localization supervision.



 Refer to caption 
Figure 3: Overview of MQCODet. (a) Two independent backbones extract RGB and thermal features, respectively. The features are projected to a common channel dimension and processed by DCRF, ECI, and the detection decoder. (b) DCRF estimates spatial offsets and modality reliability for feature calibration and fusion. (c) ECI propagates contextual information through top-down and bottom-up paths. (d) During training, a scene-level quality prior and object scale determine a base gate, while matched boundary-distribution ranks produce bounded instance-level adjustments.




3.2 Dynamic Calibration and Region-Aware Fusion



As illustrated in Fig. 3(b), DCRF processes paired feature maps at each level through offset estimation, spatial calibration, and reliability-weighted fusion. Specifically, to estimate local offsets efficiently, we first project the two modalities to a lower-dimensional space and use their difference to guide an offset predictor:




	
 \displaystyle V_{\ell}^{m} 	
 \displaystyle=\mathcal{V}_{\ell}(F_{\ell}^{m}), 	
	
(2)	


	
 \displaystyle\Delta_{\ell} 	
 \displaystyle=s_{\Delta}\tanh\!\left(\mathcal{O}_{\ell}\!\left([V_{\ell}^{\mathrm{t}},V_{\ell}^{\mathrm{rgb}},|V_{\ell}^{\mathrm{t}}-V_{\ell}^{\mathrm{rgb}}|]\right)\right). 	
	


Here,  \mathcal{V}_{\ell}  is a shared  1\times 1  projection for both modalities at level  \ell , reducing the channel width from  192  to  32 , and  V_{\ell}^{m}  is the projected feature.  [\cdot]  denotes channel-wise concatenation,  |\cdot|  denotes element-wise absolute value, and  \mathcal{O}_{\ell}  contains depthwise and pointwise convolutions with GELU activations. The output  \Delta_{\ell}\in\mathbb{R}^{2\times H_{\ell}\times W_{\ell}}  is a two-dimensional offset field. We set  s_{\Delta}=2  to restrict each component to two feature-grid cells.




Using the thermal feature grid as the reference, we then sample the RGB feature map by bilinear interpolation:




	
 \widetilde{F}_{\ell}^{\mathrm{rgb}}(\mathbf{x})=\mathcal{B}\!\left(F_{\ell}^{\mathrm{rgb}},\mathbf{x}+\Delta_{\ell}(\mathbf{x})\right). 	
	
(3)	


Here,  \mathbf{x}  is a location on the reference grid,  \mathcal{B}  denotes bilinear sampling, and  \widetilde{F}_{\ell}^{\mathrm{rgb}}  is the calibrated RGB feature. The final layer of the offset predictor is initialized to zero, so that calibration starts from zero displacement.




Subsequently, we concatenate the calibrated RGB and thermal features and estimate their regional reliability:




	
 Z_{\ell}=\mathcal{R}_{\ell}\!\left([\widetilde{F}_{\ell}^{\mathrm{rgb}},F_{\ell}^{\mathrm{t}}]\right),\qquad R_{\ell}^{m}=\sigma(Z_{\ell}^{m}). 	
	
(4)	


Here,  \mathcal{R}_{\ell}  is a reliability estimator composed of pointwise, depthwise, and pointwise convolutions with an intermediate width of  32 . Its output  Z_{\ell}\in\mathbb{R}^{2\times H_{\ell}\times W_{\ell}}  contains a raw response  Z_{\ell}^{m}  for each modality;  \sigma  is the sigmoid function and  R_{\ell}^{m}  is the corresponding per-location reliability.




The resulting reliability responses are then normalized at each spatial location and used to combine the feature maps:




	
 \displaystyle W_{\ell}^{m} 	
 \displaystyle=\frac{R_{\ell}^{m}}{\max(R_{\ell}^{\mathrm{rgb}}+R_{\ell}^{\mathrm{t}},\varepsilon_{w})}, 	
	
(5)	


	
 \displaystyle F_{\ell}^{\mathrm{f}} 	
 \displaystyle=W_{\ell}^{\mathrm{rgb}}\odot\widetilde{F}_{\ell}^{\mathrm{rgb}}+W_{\ell}^{\mathrm{t}}\odot F_{\ell}^{\mathrm{t}}. 	
	


Here,  W_{\ell}^{m}  denotes the modality-specific spatial weight,  \odot  denotes element-wise multiplication with weights broadcast across feature channels, and  \varepsilon_{w}=10^{-6}  ensures numerical stability.  F_{\ell}^{\mathrm{f}}  is the fused feature map. The final reliability layer is initialized to zero, giving equal initial modality weights. During training, we supervise the reliability responses over annotated target regions with the task-oriented quality target defined in Eq. (18).






3.3 Efficient Contextual Interaction



The ECI module performs bidirectional cross-level feature interaction on the multi-scale features fused by DCRF. As shown in Fig. 3(c), the top-down path propagates high-level semantic information to high-resolution features to strengthen the representation of tiny objects. The bottom-up path conveys fine-grained spatial details to deeper features to support localization across scales.




To establish global contextual dependencies, we flatten the highest-level fused feature  F_{5}^{\mathrm{f}}  into a sequence of tokens and use a Transformer encoder to model long-range interactions. We reshape the encoded tokens back to the original spatial dimensions for cross-level propagation.




	
 P_{\ell}=F_{\ell}^{\mathrm{f}}\;(\ell=2,3,4),\qquad P_{5}=\mathcal{T}(F_{5}^{\mathrm{f}}). 	
	
(6)	


Here,  \mathcal{T}  uses one encoder layer with two-dimensional positional embeddings, eight attention heads, and a feed-forward width of  512 .




For the top-down path, we start from  Y_{5}=P_{5} . For  \ell=4,3,2 , we project and upsample  Y_{\ell+1}  to match the spatial resolution of  P_{\ell} , then use context compensation fusion (CCF) and aggregation to integrate the two levels.




	
 \displaystyle\Lambda_{\ell+1} 	
 \displaystyle=\mathcal{J}^{\mathrm{lat}}_{\ell+1}(Y_{\ell+1}), 	
	
(7)	


	
 \displaystyle Y_{\ell} 	
 \displaystyle=\mathcal{A}^{\mathrm{td}}_{\ell}\!\left(\mathcal{C}^{\mathrm{td}}_{\ell}\!\left(\mathcal{U}(\Lambda_{\ell+1}),P_{\ell}\right)\right). 	
	


Here,  \mathcal{J}^{\mathrm{lat}}_{\ell+1}  applies a lateral convolution and normalization. We
  - rev_ev_1993a3b6409c09b8efd079a3 · wrk_0bf18c17aba6f87c03ff114f · parsed_e84e3700f18e64226aee12f9 [24000, 32000):  retain its output  \Lambda_{\ell+1}  for the bottom-up path.  \mathcal{U}  denotes nearest-neighbor upsampling, and  \mathcal{C}^{\mathrm{td}}_{\ell}  and  \mathcal{A}^{\mathrm{td}}_{\ell}  denote the CCF and aggregation blocks.




Given features  X_{1}  and  X_{2}  with matching spatial and channel dimensions, we concatenate their global average pooling (GAP) descriptors into a joint context vector  \bm{\psi}\in\mathbb{R}^{2C_{f}} .




	
 \displaystyle\bm{\psi} 	
 \displaystyle=[\operatorname{GAP}(X_{1}),\operatorname{GAP}(X_{2})], 	
	
(8)	


	
 \displaystyle[a_{1},a_{2}] 	
 \displaystyle=\operatorname{Softmax}_{\mathrm{branch}}\left(\operatorname{Reshape}_{2\times C_{f}}(\mathcal{M}_{\mathrm{ctx}}(\bm{\psi}))\right). 	
	


The two-layer fully connected mapping  \mathcal{M}_{\mathrm{ctx}}  has dimensions  384\rightarrow 24\rightarrow 384  and a GELU activation. We reshape its output into two  C_{f} -dimensional vectors and apply a softmax across the branches to obtain the channel weights  a_{1}  and  a_{2}  for fusion.




	
 \mathcal{C}(X_{1},X_{2})=2\left(a_{1}\odot X_{1}+a_{2}\odot X_{2}\right). 	
	
(9)	


We broadcast the weights over spatial positions. Zero initialization of the final layer of  \mathcal{M}_{\mathrm{ctx}}  yields  a_{1}=a_{2}=1/2 , so  \mathcal{C}  initially produces  X_{1}+X_{2} .




For the bottom-up path, we retain  E_{2}=Y_{2}  as the enriched feature at the shallowest level. At each deeper level, we downsample  E_{\ell-1}  to the resolution of the retained lateral feature  \Lambda_{\ell}  and integrate the two through CCF and aggregation.




	
 E_{\ell}=\mathcal{A}^{\mathrm{bu}}_{\ell}\!\left(\mathcal{C}^{\mathrm{bu}}_{\ell}\!\left(\mathcal{D}_{\ell-1}(E_{\ell-1}),\Lambda_{\ell}\right)\right),\quad\ell=3,4,5. 	
	
(10)	


Here,  \mathcal{D}_{\ell-1}  denotes downsampling, and  \mathcal{C}^{\mathrm{bu}}_{\ell}  and  \mathcal{A}^{\mathrm{bu}}_{\ell}  are the bottom-up CCF and aggregation blocks. We use separate CCF parameters at the six adjacent-scale connections. The enriched features  \{E_{2},E_{3},E_{4},E_{5}\}  are fed to the query decoder.






3.4 Modality-Aware Adaptive Loss



Tiny-object overlap is sensitive to small localization errors, while objects of similar scale can exhibit different localization responses. As shown in Fig. 3(d), we use object scale and image quality to construct a base localization gate, and adjust the gate according to the boundary distributions of matched queries.




3.4.1 Regional quality readout and image prior



For an image with  N_{g}  annotated objects, let  b_{i}=(c_{i}^{x},c_{i}^{y},w_{i},h_{i})  denote the normalized ground-truth box of object  i\in\{1,\ldots,N_{g}\} , where  (c_{i}^{x},c_{i}^{y})  is its center and  w_{i},h_{i}  are its width and height. Using these boxes, we read the original reliability responses over each target region and form a scene-level quality prior:




	
 \displaystyle q_{i,\ell}^{m} 	
 \displaystyle=\sigma\!\left(\operatorname{ROI}_{3}(Z_{\ell}^{m},b_{i})\right), 	
	
(11)	


	
 \displaystyle\bar{q} 	
 \displaystyle=\operatorname{clip}_{[\varepsilon_{q},1-\varepsilon_{q}]}\!\left(\frac{1}{4N_{g}}\sum_{i=1}^{N_{g}}\sum_{\ell=2}^{5}\max_{m}q_{i,\ell}^{m}\right). 	
	


Here,  \operatorname{ROI}_{3}  applies  3\times 3  ROIAlign (He et al., 2017) to a ground-truth region and averages its nine outputs.  q_{i,\ell}^{m}  is the resulting quality readout;  \max_{m}  selects the larger modality readout, and  \bar{q}  aggregates these values over targets and levels within the image.  \operatorname{clip}  restricts its input to the indicated interval, with  \varepsilon_{q}=10^{-6} . An image without annotated objects does not require an object gate.




We then map normalized target dimensions to a  640\times 640  reference coordinate system and use the resulting scale with the image prior to determine the base gate:




	
 \displaystyle d_{i} 	
 \displaystyle=\sqrt{(640w_{i})(640h_{i})+\varepsilon_{d}}, 	
	
(12)	


	
 \displaystyle g_{i}^{0} 	
 \displaystyle=\sigma\!\left(\frac{d_{i}-C_{g}}{C_{g}\alpha_{g}\left[1+\beta_{g}\left(1-\operatorname{sg}(\bar{q})\right)\right]}\right). 	
	


Here,  d_{i}  is the target scale in the reference coordinate system and  \varepsilon_{d}=10^{-7} .  C_{g}=32  controls the scale transition;  \alpha_{g}=1  and  \beta_{g}=1  control the base temperature and the strength of image-quality modulation, respectively.  \operatorname{sg}  denotes stop-gradient and  g_{i}^{0}  is the base gate. The base allocation favors spatial distance for smaller objects and progressively increases the geometric-overlap contribution with object scale.






3.4.2 Instance-level modulation from localization distributions



The decoder predicts a discrete localization distribution for each of the four box edges. During training, let  \pi(i)  be the final-layer query matched to ground-truth object  i  by Hungarian matching. We then compute the probability and ranking score as




	
 \displaystyle p_{i,\chi,k} 	
 \displaystyle=\operatorname{Softmax}_{k}\!\left(\operatorname{sg}(\zeta_{\pi(i),\chi,k})\right), 	
	
(13)	


	
 \displaystyle\rho_{i} 	
 \displaystyle=\frac{1}{4}\sum_{\chi=1}^{4}\sum_{k=0}^{32}p_{i,\chi,k}\log p_{i,\chi,k}. 	
	


Here,  \chi\in\{1,2,3,4\}  indexes box edges,  k\in\{0,\ldots,32\}  indexes discrete locations, and  \zeta_{\pi(i),\chi,k}  is the predicted logit.  p_{i,\chi,k}  is the softmax probability over the discrete locations,  \log  is the natural logarithm, and  \rho_{i}  is the mean negative entropy across the four edges. A more concentrated distribution gives a larger  \rho_{i} .




Subsequently, we divide the objects in each image into five scale groups,  (0,8] ,  (8,12] ,  (12,20] ,  (20,32] , and  (32,+\infty) , according to  d_{i} , and sort their scores in ascending order within each group. For a group  \mathcal{G}  with at least three objects, all matched and with distinct scores, we calculate




	
 \displaystyle\eta_{\mathcal{G}} 	
 \displaystyle=\min\!\left(\eta,\min_{i^{\prime}\in\mathcal{G}}\min(g_{i^{\prime}}^{0},1-g_{i^{\prime}}^{0})\right), 	
	
(14)	


	
 \displaystyle\delta_{i} 	
 \displaystyle=\eta_{\mathcal{G}}\frac{2r_{i}-(n_{\mathcal{G}}-1)}{n_{\mathcal{G}}-1},\qquad g_{i}=g_{i}^{0}+\delta_{i}. 	
	


Here,  n_{\mathcal{G}}  is the group size,  r_{i}\in\{0,\ldots,n_{\mathcal{G}}-1\}  is the ascending rank of object  i , and  i^{\prime}  indexes objects in the group.  \eta=0.02  is the maximum adjustment,  \eta_{\mathcal{G}}  is the group-specific bounded amplitude,  \delta_{i}  is the residual, and  g_{i}  is the final gate. For other groups, we set  \delta_{i}=0 . The construction keeps the gates in  [0,1]  and the sum of residuals within each eligible group equal to zero. Higher-ranked objects receive more geometric-overlap weight, while lower-ranked objects receive more spatial-distance weight.






3.4.3 Mixed localization objective



For a predicted box  \widehat{b}_{j}^{(\tau)}  in prediction branch  \tau  matched to object  i , we first multiply its normalized coordinates and those of  b_{i}  by  640  to obtain reference-coordinate boxes  \widehat{\mathbf{b}}_{j}^{(\tau)}  and  \mathbf{b}_{i} . We then compute their spatial and geometric similarities as




	
 \displaystyle S_{\mathrm{spa}}(\widehat{\mathbf{b}}_{j}^{(\tau)},\mathbf{b}_{i}) 	
 \displaystyle=\exp\!\left(-\frac{\|\nu(\widehat{\mathbf{b}}_{j}^{(\tau)})-\nu(\mathbf{b}_{i})\|_{2}}{C_{n}}\right), 	
	
(15)	


	
 \displaystyle S_{\mathrm{geo}}(\widehat{\mathbf{b}}_{j}^{(\tau)},\mathbf{b}_{i}) 	
 \displaystyle=\frac{1+\operatorname{GIoU}(\widehat{\mathbf{b}}_{j}^{(\tau)},\mathbf{b}_{i})}{2}. 	
	


Here,  j  indexes predictions within branch  \tau . For a reference-coordinate box  b=(c^{x},c^{y},w,h_{b})  with center  (c^{x},c^{y}) , width  w , and height  h_{b} ,  \nu(b)=(c^{x},c^{y},w/2,h_{b}/2) .  \|\cdot\|_{2}  denotes the Euclidean norm,  \exp  is the exponential function, and  C_{n}=32  is the scale constant of the normalized W
  - rev_ev_5713ac068fdf0f2b22c6385a · wrk_0bf18c17aba6f87c03ff114f · parsed_e84e3700f18e64226aee12f9 [32000, 40000): asserstein distance (Xu et al., 2022).  \operatorname{GIoU}  denotes generalized intersection over union (Rezatofighi et al., 2019). The two similarities measure spatial consistency and geometric overlap, respectively.




Let  \Omega_{\tau}  be the set of matched prediction–target index pairs for branch  \tau , and  N_{\tau}  its loss-normalization factor. We then formulate the MAA localization loss using these similarities:




	
 \mathcal{L}_{\mathrm{MAA}}^{(\tau)}=\frac{1}{N_{\tau}}\sum_{(j,i)\in\Omega_{\tau}}\left[(1-g_{i})(1-S_{\mathrm{spa}})+g_{i}(1-S_{\mathrm{geo}})\right]. 	
	
(16)	


The similarities are evaluated for the matched pair in Eq. (15). We compute each ground-truth gate once and reuse it for the corresponding main, auxiliary, encoder, and denoising localization losses according to their target indices. Each branch retains its own matching and normalization. Gate computation is detached, while localization gradients propagate through the predicted boxes.






3.4.4 Reliability supervision and joint training



To supervise the reliability responses, we attach local classification and regression probes to the two modality features at each level. Specifically, at the feature-grid location corresponding to target  i , let  \kappa_{i,\ell}^{m}  be the logit for its true category and  \widetilde{b}_{i,\ell}^{m}  the normalized local box prediction. With  \bm{\xi}_{i}=(w_{i},h_{i},w_{i},h_{i}) , the positive-class classification error and box error are




	
 \displaystyle e_{i,\ell}^{m,\mathrm{cls}} 	
 \displaystyle=\operatorname{BCELogits}(\kappa_{i,\ell}^{m},1)=-\log\sigma(\kappa_{i,\ell}^{m}), 	
	
(17)	


	
 \displaystyle e_{i,\ell}^{m,\mathrm{box}} 	
 \displaystyle=\frac{1}{4}\sum_{\mu=1}^{4}\log\!\left(1+\frac{|\widetilde{b}_{i,\ell,\mu}^{m}-b_{i,\mu}|}{\max(\xi_{i,\mu},1/640)}\right). 	
	


Here,  \operatorname{BCELogits}  denotes binary cross-entropy applied directly to logits;  \mu  indexes the center–width–height coordinates, and  \widetilde{b}_{i,\ell,\mu}^{m} ,  b_{i,\mu} , and  \xi_{i,\mu}  are the corresponding vector components. For object  i  at feature level  \ell , we define the task-oriented quality of modality  m  as the probe-derived score  \vartheta_{i,\ell}^{m} . This score quantifies how well the local features of that modality support classification and localization using the two errors measured against the ground truth.




	
 \vartheta_{i,\ell}^{m}=\operatorname{clip}_{[0.01,0.99]}\!\left(\exp\!\left[-\operatorname{sg}\!\left(e_{i,\ell}^{m,\mathrm{cls}}+e_{i,\ell}^{m,\mathrm{box}}\right)\right]\right). 	
	
(18)	


The reliability loss  \mathcal{L}_{\mathrm{rel}}  uses  \vartheta_{i,\ell}^{m}  to supervise the pooled DCRF logit corresponding to the regional quality estimate  q_{i,\ell}^{m}  in Eq. (11). We train the local probes with  \mathcal{L}_{\mathrm{probe}} .




	
 \displaystyle\mathcal{L}_{\mathrm{rel}} 	
 \displaystyle=\left\langle\operatorname{BCELogits}\!\left(\operatorname{ROI}_{3}(Z_{\ell}^{m},b_{i}),\vartheta_{i,\ell}^{m}\right)\right\rangle_{\ell,m,i}, 	
	
(19)	


	
 \displaystyle\mathcal{L}_{\mathrm{probe}} 	
 \displaystyle=\frac{1}{8}\sum_{\ell=2}^{5}\sum_{m\in\{\mathrm{rgb},\mathrm{t}\}}\left[\mathcal{L}_{\mathrm{focal}}^{m,\ell}+\frac{\sum_{i\in\mathfrak{D}}e_{i,\ell}^{m,\mathrm{box}}}{\max(1,N_{\mathrm{gt}})}\right], 	
	


	
 \displaystyle\mathcal{L}_{\mathrm{focal}}^{m,\ell} 	
 \displaystyle=\frac{\sum_{\omega\in\mathfrak{C}_{\ell}}\alpha_{\omega}(1-p_{t,\omega})^{2}\operatorname{BCELogits}(\varphi_{\omega}^{m,\ell},y_{\omega})}{\max(1,N_{+}^{\ell})}. 	
	


Here,  \langle\cdot\rangle_{\ell,m,i}  denotes the mean over feature levels, modalities, and valid ground-truth objects.  \mathfrak{D}  is the set of ground-truth objects in the current mini-batch, with  i  identifying both the image and its target, and  N_{\mathrm{gt}}=|\mathfrak{D}| ; the box-error sum is zero for an empty batch.  \mathcal{L}_{\mathrm{focal}}^{m,\ell}  is the dense local classification focal loss (Lin et al., 2017b).  \mathfrak{C}_{\ell}  contains all grid–class entries in the batch,  \omega  indexes these entries,  \varphi_{\omega}^{m,\ell}  is a predicted logit, and  y_{\omega}\in\{0,1\}  is its binary target. We let  N_{+}^{\ell}=\sum_{\omega\in\mathfrak{C}_{\ell}}y_{\omega}  and  p_{\omega}=\sigma(\varphi_{\omega}^{m,\ell}) , with  p_{t,\omega}=y_{\omega}p_{\omega}+(1-y_{\omega})(1-p_{\omega})  and  \alpha_{\omega}=0.25y_{\omega}+0.75(1-y_{\omega}) . The true class at each target-center grid position is marked positive and the remaining entries are negative. The positive-class BCE in Eq. (17) constructs the teacher, whereas the focal loss trains the local classification probe.




Finally, the detection objective combines MAA with the classifier, box-regression, and distribution-learning losses:




	
 \displaystyle\mathcal{L}_{\mathrm{det}} 	
 \displaystyle=\sum_{\tau}\left(\mathcal{L}_{\mathrm{MAL}}^{(\tau)}+5\mathcal{L}_{1}^{(\tau)}+0.15\mathcal{L}_{\mathrm{FGL}}^{(\tau)}+1.5\mathcal{L}_{\mathrm{DDF}}^{(\tau)}+2\mathcal{L}_{\mathrm{MAA}}^{(\tau)}\right), 	
	
(20)	


	
 \displaystyle\mathcal{L}_{\mathrm{total}} 	
 \displaystyle=\mathcal{L}_{\mathrm{det}}+0.1\left(\mathcal{L}_{\mathrm{probe}}+\mathcal{L}_{\mathrm{rel}}\right). 	
	


Here,  \mathcal{L}_{\mathrm{det}}  is the sum of detection losses over prediction branches and  \mathcal{L}_{\mathrm{total}}  is the total training objective.  \mathcal{L}_{\mathrm{MAL}}  is the Matchability-Aware Loss (Huang et al., 2025b),  \mathcal{L}_{1}  is the bounding-box  L_{1}  loss,  \mathcal{L}_{\mathrm{FGL}}  is the Fine-Grained Localization loss, and  \mathcal{L}_{\mathrm{DDF}}  is the Decoupled Distillation Focal loss (Peng et al., 2025b). Each branch contributes only the losses associated with its outputs. At inference, the backbones, DCRF, ECI, and decoder produce detections; the local probes, annotated-region readout, and MAA objective are used for training.










4 Experiments



4.1 Experimental setup



4.1.1 Datasets



We evaluate MQCODet on three UAV-based RGB-T object detection benchmarks: RGBTDronePerson (Zhang et al., 2023b), VTUAV-det (Zhang et al., 2023b; Zhang et al., 2022b), and DroneVehicle (Sun et al., 2022). All methods are trained separately on each dataset.




RGBTDronePerson.
This dataset contains 6,125 RGB-T image pairs collected under diverse illumination and thermal conditions. The annotations include person, rider, crowd, and uncertain labels, with uncertain instances excluded from training and evaluation under the benchmark protocol. It features tiny targets and spatially varying modality quality. Following the established split, we use 4,900 image pairs for training and 1,225 for validation, and report detection performance on the validation split.




VTUAV-det.
VTUAV-det is a pedestrian detection benchmark derived from VTUAV, a visible-thermal UAV tracking dataset. It contains 16,770 RGB-T image pairs and considers only the person category. The dataset covers diverse scenes and weather conditions, with substantial variation in object scale. Following the benchmark split, 11,392 image pairs are used for training and 5,378 for testing.




DroneVehicle.
DroneVehicle contains 28,439 RGB-T image pairs annotated with five vehicle categories: car, truck, bus, van, and freight car. The dataset covers vehicles of different shapes and scales across diverse road scenes and thermal conditions. The official split comprises 17,990 training pairs, 1,469 validation pairs, and 8,980 test pairs. In this work, all methods are trained on the official training split and evaluated on the validation split.






4.1.2 Compared Methods



D-FINE† (Peng et al., 2025b) and DEIM† (Huang et al., 2025b) are adapted from single-modal detectors to accept six-channel RGB-T inputs, with  \dagger  indicating this adaptation. The RGB-T comparison methods include QFDet (Zhang et al., 2023b), LF-DETR (Qi et al., 2026), IM-CMDet (Luo et al., 2025), COXNet (Peng et al., 2
  - rev_ev_0f92bd0b5ee27fa961dbaa93 · wrk_0bf18c17aba6f87c03ff114f · parsed_e84e3700f18e64226aee12f9 [40000, 48000): 025a), CCRDet (Gu et al., 2026), C2Former (Yuan and Wei, 2024), TINet (Zhang et al., 2023c), EI2Det (Hu et al., 2025), and M2D-LIF (Zhao et al., 2025a).
QFDet∗ and COXNet∗ denote the  l_{2} – l_{6}  configurations of the corresponding methods. Results for LF-DETR are taken from its original paper. All other comparison methods are reproduced using their original training settings, except for the six-channel adaptations, which follow the unified multimodal training setting.






4.1.3 Metrics



For RGBTDronePerson, we follow the benchmark evaluation protocol (Zhang et al., 2023b) and report mAP {}_{25}^{\mathrm{all}}  and mAP {}_{50}^{\mathrm{all}} , which denote mean average precision at intersection over union (IoU) thresholds of 0.25 and 0.50, respectively. The superscript “all” indicates evaluation over all object sizes. We also report mAP50 for the tiny, tiny1, tiny2, tiny3, and small subsets to assess detection performance at different scales. Object size is defined as  s=\sqrt{wh}  in pixels, where  w  and  h  are the width and height of the ground-truth bounding box, respectively. The tiny1, tiny2, tiny3, and small subsets correspond to size ranges of  [0,8) ,  [8,12) ,  [12,20) , and  [20,32] , respectively. The tiny subset is the union of tiny1, tiny2, and tiny3.




For VTUAV-det and DroneVehicle, we adopt the COCO evaluation protocol (Lin et al., 2014) and report AP, AP50, AP75, APs, APm, and APl. AP is averaged over object categories and IoU thresholds from 0.50 to 0.95 in increments of 0.05. AP50 and AP75 are computed at IoU thresholds of 0.50 and 0.75, respectively. APs, APm, and APl are computed over the same IoU thresholds as AP for small, medium, and large objects, respectively, using the COCO area thresholds of  32^{2}  and  96^{2}  square pixels.




In addition, we report the number of parameters (M) and computational cost (GFLOPs) to characterize model complexity, and frames per second (FPS) to measure inference speed.






4.1.4 Implementation Details



MQCODet is built on DEIM (Huang et al., 2025b) with two independent HGNetv2-B0 backbones initialized from the same pretrained weights. The model is trained separately on each dataset using two NVIDIA RTX 5090 GPUs with a global batch size of 8 for up to 90 epochs with early stopping. We use AdamW with learning rates of  2.5\times 10^{-5}  for the backbone feature extractors and  5\times 10^{-4}  for the remaining parameters, a weight decay of  10^{-4} , and a flat-cosine schedule. Training employs synchronized geometric augmentation, MixUp, CopyBlend, and multi-scale inputs of 480–800 pixels; evaluation uses  640\times 640  inputs. Parameters and GFLOPs are measured on the inference model using native MMCV 1.6.1 counting, treating one multiply–add as one operation. Inference speed is measured on an NVIDIA Jetson AGX Xavier using an optimized TensorRT FP16 engine with batch size 1, based on the combined latency of model inference and post-processing.








4.2 Results on RGBTDronePerson



Table 1: Comparison with representative methods on RGBTDronePerson (%). Bold values indicate the best results.  \dagger  denotes six-channel adaptations of single-modal detectors;  \ast  denotes the  l_{2} – l_{6}  configurations of QFDet and COXNet. LF-DETR results are taken from its original paper. Dashes indicate unreported values.


	
mAP25	
mAP50	




Method
	


all
	


tiny
	


tiny1
	


tiny2
	


tiny3
	


small
	


all
	




D-FINE† (Peng et al., 2025b)
	


58.5
	


48.3
	


15.6
	


35.5
	


53.0
	


27.9
	


47.6
	




DEIM† (Huang et al., 2025b)
	


59.7
	


49.8
	


29.1
	


39.6
	


54.6
	


28.3
	


48.9
	




LF-DETR (Qi et al., 2026)
	


–
	


53.4
	


–
	


–
	


–
	


30.2
	


50.9
	




QFDet (Zhang et al., 2023b)
	


57.3
	


44.0
	


20.3
	


30.1
	


50.4
	


26.8
	


42.1
	




QFDet∗ (Zhang et al., 2023b)
	


61.6
	


48.8
	


22.2
	


37.9
	


53.7
	


28.4
	


46.7
	




IM-CMDet (Luo et al., 2025)
	


58.1
	


43.2
	


18.5
	


29.0
	


49.8
	


27.6
	


41.7
	




COXNet (Peng et al., 2025a)
	


59.0
	


47.2
	


27.4
	


35.6
	


52.6
	


29.7
	


45.6
	




COXNet∗ (Peng et al., 2025a)
	


62.8
	


51.8
	


23.1
	


40.1
	


56.8
	


30.9
	


50.0
	




CCRDet (Gu et al., 2026)
	


57.9
	


44.2
	


17.8
	


32.2
	


49.9
	


29.0
	


42.3
	




C2Former (Yuan and Wei, 2024)
	


42.8
	


44.6
	


7.1
	


34.9
	


49.1
	


18.2
	


34.9
	




TINet (Zhang et al., 2023c)
	


37.0
	


27.0
	


0.0
	


21.5
	


32.6
	


31.1
	


26.6
	




EI2Det (Hu et al., 2025)
	


43.6
	


44.5
	


7.7
	


30.3
	


53.8
	


26.5
	


36.0
	




M2D-LIF (Zhao et al., 2025a)
	


32.4
	


33.3
	


13.2
	


21.1
	


39.0
	


12.7
	


26.5
	




MQCODet (Ours)
	


64.1
	


55.7
	


26.4
	


46.0
	


58.9
	


32.0
	


54.7
	




As shown in Table 1, MQCODet achieves the best results on six of the seven reported metrics, reaching 54.7% mAP {}_{50}^{\mathrm{all}}  and 64.1% mAP {}_{25}^{\mathrm{all}} . Compared with the DEIM† baseline, MQCODet achieves gains of 5.8% and 4.4% in these two metrics, respectively. Its mAP {}_{50}^{\mathrm{tiny}}  also increases from 49.8% to 55.7%, demonstrating improved detection performance on tiny targets.




Compared with the representative RGB-T detectors, MQCODet surpasses LF-DETR by 3.8% in mAP {}_{50}^{\mathrm{all}}  and 2.3% in mAP {}_{50}^{\mathrm{tiny}} . It also outperforms COXNet∗ by 4.7% and 1.3% in mAP {}_{50}^{\mathrm{all}}  and mAP {}_{25}^{\mathrm{all}} , respectively. These comparisons show that MQCODet improves both overall detection accuracy and performance on the tiny subset.




The results across different size groups further characterize these gains. MQCODet achieves the highest mAP50 on the tiny2, tiny3, and small subsets, reaching 46.0%, 58.9%, and 32.0%, respectively. The largest improvement over DEIM† occurs on tiny2, with a gain of 6.4%; MQCODet also exceeds COXNet∗ by 5.9% on this subset. However, its mAP {}_{50}^{\mathrm{tiny1}}  is 26.4%, compared with 29.1% for DEIM†. Detection of the smallest targets therefore remains an area for further improvement.




Fig. 4 further compares the detection results of CCRDet, QFDet, and MQCODet under low illumination, background clutter, and occlusion. MQCODet detects pedestrians missed by QFDet in the low-illumination scene and recovers some targets missed by CCRDet or QFDet in the cluttered and occluded scenes. These visual comparisons complement the quantitative results by showing fewer missed pedestrians in the illustrated scenes.



 Refer to caption 
Figure 4: Qualitative comparison on RGBTDronePerson under low illumination, background clutter, and occlusion (from top to bottom). The columns show the ground truth and the detection results of CCRDet, QFDet, and MQCODet, respectively. Green boxes mark ground-truth objects in the first column and correct detections in the remaining columns; red boxes indicate missed ground-truth objects.




4.3 Results on VTUAV-det



Table 2: Comparison with representative methods for person detection on VTUAV-det (%). Bold values indicate the best results.  \dagger  denotes six-channel adaptations of single-modal detectors;  \ast  denotes the  l_{2} – l_{6}  configurations of QFDet and COXNet.




Method
	


mAP
	


mAP50
	


mAP75
	


mAPs
	


mAPm
	


mAPl
	




D-FINE† (Peng et al., 2025b)
	


32.8
	


74.6
	


25.4
	


21.0
	


30.9
	


56.1
	




DEIM† (Huang et al., 2025b)
	


33.0
	


73.7
	


26.1
	


21.8
	


30.8
	


57.4
	




QFDet (Zhang et al., 2023b)
	


31.1
	


70.4
	


22.9
	


12.5
	


20.4
	


56.8
	




QFDet∗ (Zhang et al., 2023b)
	


33.3
	


75.5
	


24.2
	


18.1
	


32.4
	


57.2
	




IM-CMDet (Luo et al., 2025)
	


31.5
	


70.7
	


23.0
	


12.8
	


30.7
	


57.8
	




COXNet (Peng et al., 2025a)
	


31.5
	


71.8
	


23.1
	


15.3
	


30.6
	


56.0
	




COXNet∗ (Peng et al., 2025a)
	


33.5
	


76.1
	


25.1
	


18.6
	


32.6
	


56.8
	




CCRDet (Gu et al., 2026)
	


32.6
	


73.1
	


24.4
	


14.8
	


32.1
	


57
  - rev_ev_c69f72c8f76eaabbb304b1c4 · wrk_0bf18c17aba6f87c03ff114f · parsed_e84e3700f18e64226aee12f9 [48000, 56000): .6
	




C2Former (Yuan and Wei, 2024)
	


28.2
	


64.5
	


20.6
	


11.2
	


27.8
	


53.2
	




TINet (Zhang et al., 2023c)
	


26.8
	


59.6
	


19.8
	


1.2
	


29.1
	


52.6
	




EI2Det (Hu et al., 2025)
	


32.9
	


76.1
	


25.3
	


17.1
	


33.2
	


57.9
	




M2D-LIF (Zhao et al., 2025a)
	


32.1
	


68.9
	


24.9
	


13.4
	


31.6
	


57.5
	




MQCODet (Ours)
	


37.1
	


79.4
	


29.5
	


24.1
	


35.2
	


60.4
	



 Refer to caption 
Figure 5: Qualitative comparison for person detection on VTUAV-det under background clutter and partial occlusion. Green boxes indicate correct detections, and red boxes indicate missed ground-truth objects.


As shown in Table 2, MQCODet achieves the best results across all six metrics, obtaining 37.1% mAP and 79.4% mAP50. Compared with the DEIM† baseline, MQCODet achieves absolute gains of 4.1% and 5.7% in these two metrics, respectively. It also outperforms COXNet∗ by 3.6% and 3.3% in mAP and mAP50, respectively.
Under the stricter IoU threshold of 0.75, MQCODet achieves 29.5% mAP75, surpassing DEIM† by 3.4%. Furthermore, MQCODet obtains 24.1%, 35.2%, and 60.4% mAP on small, medium, and large pedestrians, respectively, improving over DEIM† by 2.3%, 4.4%, and 3.0%. These results demonstrate improved detection performance under stricter localization requirements and across different pedestrian scales.
Fig. 5 further presents qualitative comparisons of person detection in VTUAV-det scenes with cluttered backgrounds and partial occlusion.






4.4 Results on DroneVehicle



Table 3: Comparison with representative methods for vehicle detection on the DroneVehicle validation set (%). Bold values indicate the best results.  \dagger  denotes six-channel adaptations of single-modal detectors;  \ast  denotes the  l_{2} – l_{6}  configurations of QFDet and COXNet.




Method
	


mAP
	


mAP50
	


mAP75
	


mAPs
	


mAPm
	


mAPl
	




D-FINE† (Peng et al., 2025b)
	


61.7
	


81.6
	


73.7
	


31.5
	


61.6
	


80.6
	




DEIM† (Huang et al., 2025b)
	


63.4
	


83.9
	


74.8
	


32.2
	


63.4
	


81.7
	




QFDet (Zhang et al., 2023b)
	


55.5
	


78.1
	


67.1
	


20.6
	


56.1
	


73.1
	




QFDet∗ (Zhang et al., 2023b)
	


56.4
	


79.6
	


68.0
	


21.2
	


57.0
	


73.6
	




COXNet (Peng et al., 2025a)
	


53.5
	


75.2
	


64.3
	


18.5
	


55.2
	


68.4
	




COXNet∗ (Peng et al., 2025a)
	


53.9
	


75.8
	


65.4
	


21.2
	


55.5
	


68.5
	




CCRDet (Gu et al., 2026)
	


55.7
	


78.5
	


67.2
	


23.5
	


56.4
	


72.9
	




C2Former (Yuan and Wei, 2024)
	


45.7
	


71.3
	


53.4
	


19.6
	


47.9
	


43.7
	




TINet (Zhang et al., 2023c)
	


54.1
	


77.4
	


65.3
	


18.4
	


54.6
	


70.3
	




EI2Det (Hu et al., 2025)
	


61.2
	


83.5
	


73.6
	


26.6
	


61.6
	


77.4
	




M2D-LIF (Zhao et al., 2025a)
	


59.9
	


79.2
	


71.6
	


28.1
	


59.9
	


78.8
	




MQCODet (Ours)
	


66.1
	


86.3
	


78.0
	


32.8
	


66.0
	


84.2
	




As shown in Table 3, MQCODet achieves the best results across all six metrics on the DroneVehicle validation set, obtaining 66.1% mAP, 86.3% mAP50, and 78.0% mAP75. Compared with the DEIM† baseline, these results represent absolute gains of 2.7%, 2.4%, and 3.2%, respectively. MQCODet also outperforms EI2Det by 4.9%, 2.8%, and 4.4% in these three metrics, respectively.
Across object scales, MQCODet achieves 32.8% mAPs, 66.0% mAPm, and 84.2% mAPl, improving over DEIM† by 0.6%, 2.6%, and 2.5%, respectively. The gains are larger for medium and large vehicles, while a smaller improvement is observed for small vehicles. These results support the applicability of MQCODet to vehicle detection across different object scales.
Fig. 6 further presents qualitative comparisons of vehicle detection under low illumination and in cluttered road scenes.



 Refer to caption 
Figure 6: Qualitative comparison for vehicle detection on DroneVehicle under low illumination and in cluttered road scenes. Green boxes indicate correct detections, and red boxes indicate missed ground-truth objects.




4.5 Ablation Studies



We conduct ablation studies on RGBTDronePerson to evaluate the contributions of the proposed components and examine the design choices of DCRF, ECI, and MAA.




4.5.1 Contribution of the Main Components



Table 4: Ablation of DCRF, ECI, and MAA on RGBTDronePerson.




DCRF
	


ECI
	


MAA
	


mAP {}_{50}^{\mathrm{all}} 
	


mAP {}_{25}^{\mathrm{all}} 
	


GFLOPs
	


Params (M)
	




–
	


–
	


–
	


48.9
	


59.7
	


21.1
	


9.2
	




 \checkmark 
	


–
	


–
	


51.3
	


61.8
	


19.6
	


9.0
	




–
	


 \checkmark 
	


–
	


50.4
	


61.3
	


21.1
	


9.4
	




 \checkmark 
	


 \checkmark 
	


–
	


52.5
	


63.4
	


19.6
	


9.1
	




 \checkmark 
	


–
	


 \checkmark 
	


53.2
	


63.6
	


19.6
	


9.0
	




 \checkmark 
	


 \checkmark 
	


 \checkmark 
	


54.7
	


64.1
	


19.6
	


9.1
	




Table 4 evaluates different combinations of DCRF, ECI, and MAA. Adding DCRF and ECI individually to the DEIM† baseline yields absolute gains of 2.4% and 1.5% in mAP {}_{50}^{\mathrm{all}} , respectively. Combining DCRF and ECI raises this metric to 52.5%, improving over the DCRF configuration by 1.2%. MAA further improves mAP {}_{50}^{\mathrm{all}}  by 1.9% when used with DCRF and by 2.2% when used with both DCRF and ECI. The complete model achieves 54.7% mAP {}_{50}^{\mathrm{all}}  and 64.1% mAP {}_{25}^{\mathrm{all}} , exceeding the baseline by 5.8% and 4.4%, respectively.




The complete model uses 9.1 M parameters and 19.6 GFLOPs, compared with 9.2 M parameters and 21.1 GFLOPs for the baseline. Enabling MAA in the DCRF–ECI configuration improves accuracy while leaving the reported parameter count and GFLOPs unchanged. Fig. 7 further presents a visual comparison of the fused feature responses for the baseline, the configuration with DCRF, and the complete model.



 Refer to caption 
Figure 7: Modality-fused feature responses on RGBTDronePerson for the baseline, the configuration with DCRF, and the complete model.




4.5.2 DCRF Component Analysis



We first examine the roles of modality-aware fusion, feature alignment, and the scene-level quality prior in Table 5. Within this comparison, modality-aware fusion without alignment or the quality prior achieves 52.2% mAP {}_{50}^{\mathrm{all}}  and 62.6% mAP {}_{25}^{\mathrm{all}} . Introducing feature alignment improves these metrics by 1.3% and 0.8%, respectively. Further incorporating the quality prior yields 54.7% and 64.1%, with additional gains of 1.2% and 0.7%. These results support the combined use of alignment and quality information. Fig. 8 provides a visual comparison of feature responses without and with DCRF alignment.




Table 5: Ablation of region-aware modality fusion, feature alignment, and the scene-level quality prior on RGBTDronePerson.




Modality
	


Align
	


Prior
	


mAP {}_{50}^{\mathrm{all}} 
	


mAP {}_{25}^{\mathrm{all}} 
	




 \checkmark 
	


–
	


–
	


52.2
	


62.6
	




 \checkmark 
	


 \checkmark 
	


–
	


53.5
	


63.4
	




 \checkmark 
	


 \checkmark 
	


 \checkmark 
	


54.7
	


64.1
	



 Refer to caption 
Figure 8: Feature response comparison without alignment and with DCRF alignment. Orange regions indicate strong responses.


Table 6: Comparison of cross-modal alignment directions on RGBTDronePerson.




Direction
	


mAP {}_{25}^{\mathrm{all}} 
	


mAP {}_{50}^{\mathrm{tiny}} 
	


mAP {}_{50}^{\mathrm{tiny1}} 
	


mAP {}_{50}^{\mathrm{tiny2}} 
	


mAP {}_{50}^{\mathrm{tiny3}} 
	


mAP {}_{50}^{\mathrm{small}} 
	


mAP {}_{50}^{\mathrm{all}} 
	




RGB  \rightarrow  T
	


64.1
	


55.7
	


26.4
	


46.0
	


58.9
	


32.0
	


54.7
	




T  \rightarrow  RGB
	


63.8
	


55.0
	


23.9
	


42.8
	


60.2
	


32.7
	


53.9
	




Bidirectional
	


63.3
	


54.1
	


22.8
	


42.2
	


58.6
	


30.8
	


53.0
	




To determine the alignment direction, Table 6 compares RGB-to-thermal, thermal-to-RGB, and bidirectional alignment. RGB-to-thermal alignment achieves the highest 
  - rev_ev_63846b216d5641793eb4041a · wrk_9584753f3a3dc6ac81ff16d9 · parsed_80a4c85126c356841ca41d0d [0, 8000): 
Centerline-Guided Multi-Class Road Surface Segmentation

CCS: Computing methodologies Image segmentationCCS: Information systems Geographic information systems


Xu Ouyang

Affiliation: HERE North America, United States

, 
Lin Gan

Affiliation: HERE North America, United States

, 
Di Ma

Affiliation: HERE North America, United States

, 
Sonnie Chen

Affiliation: HERE North America, United States

 and 
Sanjay Boddhu

Affiliation: HERE North America, United States


© none


Abstract.

    
Road-surface extraction from satellite imagery supports geographic
mapping, but a binary mask leaves road axes, transverse extent, and
junction structure implicit. Learning these properties together is
challenging because narrow corridors, merging roads, and occlusions
require different geometric cues. We present a centerline-guided
multi-class segmentation framework that makes these dependencies
explicit. A hierarchical encoder supplies shared features, while
predicted centerline features and soft probabilities condition
specialized regular, intersection, and overpass decoders.
A two-component width branch supplies transverse geometry to
regular-surface decoding, and learned feature fusion produces the
complete road mask. Unlike independent prediction heads or a fixed
union of component masks, this design exchanges geometric information
during decoding while retaining separately inspectable outputs.
Evaluation of the four-semantic-output configuration on CHN6-CUG
achieves 65.53% complete-surface IoU, improving on a binary
SegFormer-B4 baseline by 1.01 percentage points and reducing
false-positive pixels by 11.94%. The results support geometry-aware
surface refinement and a richer raster representation for road-map
inspection.

  



Keywords: 
road extraction, satellite imagery, multi-task learning,
centerline guidance, width estimation, geographic information systems



1. Introduction



Road maps support infrastructure inventory, accessibility analysis,
and network updating. These applications use related representations:
surface masks describe extent, centerlines summarize longitudinal
structure, and width describes transverse geometry. At intersections,
corridors merge and cannot be described as a single narrow strip.
Joint outputs expose this geometry rather than only a binary raster.



 Conceptual comparison of standard road-surface
segmentation with centerline-guided multi-branch prediction,
two-sided widths, and final surface fusion. 
Figure 1. From binary road extent to structured road representations.
Conceptual comparison of standard surface segmentation with our
centerline-guided regular, intersection, and overpass branches,
two-sided width estimation, and surface fusion.Conceptual comparison of standard road-surface
segmentation with centerline-guided multi-branch prediction,
two-sided widths, and final surface fusion.


Narrow roads can be confused with their surroundings or interrupted
by vegetation and shadows. Centerlines are sensitive to displacement,
while width requires a plausible location and directional consistency.
This motivates sharing geometric predictions during surface decoding.




A SegFormer-B4 encoder (Xie et al., 2021) supplies shared features.
Predicted centerline features and probabilities condition regular,
intersection, and overpass branches. Width features and
local left- and right-side widths further guide regular surface. Learned
refinement combines branch features and logits into a complete mask,
rather than a fixed union. Figure 1 contrasts binary
extent with our structured prediction framework.




The contributions of this study are:


• 

Centerline-conditioned surface decoding.
Predicted centerline features and soft probabilities guide downstream
surface branches, making longitudinal road structure available during
decoding rather than only through an auxiliary loss or post-processing.




• 

Two-sided width-guided regular-surface prediction.
Width estimates and latent width features jointly condition the regular
branch, coupling transverse extent with centerline guidance instead of
treating width as an independent output.




• 

Complementary-region modeling with learned refinement.
Specialized regular, intersection, and overpass branches retain
region-specific representations. Feature-and-logit fusion combines
them into complete surface without imposing mutually exclusive
classes or a fixed mask union.








On the public CHN6-CUG dataset (Zhu et al., 2021; CUG-URS, ),
paired evaluation against identical complete-surface targets shows an
IoU increase from 64.53% to 65.53%, supported by class-wise measurements
and qualitative analysis.






2. Related Work



2.1. Dense Road Surface Extraction



Encoder–decoder models combine contextual recognition with spatial
localization. U-Net introduced a contracting path and an expanding path
for precise dense prediction (Ronneberger et al., 2015). Although developed
for biomedical images, this design also underlies road-oriented models
such as the stacked U-Nets of Sun et al. (Sun et al., 2018).
For roads, the central difficulty is not simply identifying pavement:
parking areas, roofs, and construction sites can resemble road
surfaces, while shadows and vegetation can obscure genuine corridors.
The output must combine broad context with localized boundaries.




D-LinkNet addresses road extraction with a pretrained encoder and
dilated convolutions that enlarge the receptive field without reducing
feature-map resolution (Zhou et al., 2018). DeepLabv3+ combines
multi-scale atrous context with an encoder–decoder refinement
module (Chen et al., 2018). These approaches illustrate complementary
roles for contextual aggregation and spatial recovery. GCB-Net further
investigates global context and batch-independent road extraction from
very-high-resolution imagery (Zhu et al., 2021). Our fusion stage
likewise aggregates spatial scales, but the decoder separates the
geometric cues used for subsequent surface prediction.






2.2. Hierarchical Features and Structured Decoding



SegFormer combines a hierarchical Transformer encoder with an efficient
multi-scale segmentation decoder (Xie et al., 2021). Hierarchical
features are attractive for roads because local boundary evidence and
larger-scale corridor context occur at different resolutions.
We use its MiT-B4 encoder as a common backbone for the binary baseline
and proposed model. The methodological focus is how the decoder exposes
and reuses road-specific representations rather than a new Transformer
block.




Independent heads share a backbone but need not exchange predictions.
Our decoder instead exposes centerline features and soft probabilities
to later tasks, and width features and estimates to regular surface.
This separates generic multi-scale fusion from geometric conditioning.






2.3. Multiple Outputs and Geometric Supervision



Sun et al. investigate stacked U-Nets with multiple outputs, hybrid
supervision, and post-processing for road
extraction (Sun et al., 2018). Batra et al. jointly learn road
orientation and segmentation with a stacked multi-branch module, then
apply connectivity refinement (Batra et al., 2019). These studies
motivate sharing information between road-related tasks and distinguishing
an auxiliary target’s meaning from the mechanism that incorporates it.




Unlike orientation supervision, our decoder couples an explicit
centerline with two width components and specialized surface branches.
Their independently supervised masks may overlap, and learned
refinement combines them rather than imposing a fixed union.






2.4. Road Graphs and Connectivity



Raster segmentation and road-graph extraction address related but
different mapping requirements. DeepRoadMapper begins with segmentation
and reasons about missing connections using a shortest-path
formulation (Mattyus et al., 2017). RoadTracer instead constructs
a graph through iterative exploration guided by a learned decision
functi
  - rev_ev_92b7c45452b2898d61195637 · wrk_9584753f3a3dc6ac81ff16d9 · parsed_80a4c85126c356841ca41d0d [8000, 16000): on (Bastani et al., 2018). VecRoad combines point-based
exploration with segmentation and junction cues to improve alignment
and connectivity (Tan et al., 2020). Sat2Graph encodes a road graph
as a tensor, enabling prediction of graph structure with a
non-recurrent model (He et al., 2020).




More recent methods further connect dense features and graph prediction.
RNGDet++ adds instance-segmentation supervision and multi-scale backbone
features to road-graph detection (Xu et al., 2023). SAM-Road adapts a
foundation-model encoder to road/intersection masks and predicts edge
existence with a lightweight graph network (Hetang et al., 2024).
Both reinforce the value of structured intermediate representations,
while targeting vector graphs rather than width-aware road surfaces.




Unlike graph prediction, our outputs are dense masks and width maps.
Surface overlap and centerline agreement assess their geometry,
not route quality or graph connectivity.






2.5. Thin Structures, Imbalance, and Evaluation



Thin centerlines make exact overlap sensitive to displacement.
The clDice measure couples masks with their morphological skeletons
and provides differentiable supervision (Shit et al., 2021).
We instead supervise an explicit centerline head with cross-entropy
and Dice and report exact and tolerant agreement.




Class imbalance also affects dense road extraction. Focal loss reduces
the relative contribution of easy examples (Lin et al., 2017); we use
it in the binary baseline, while the proposed model combines weighted
binary cross-entropy, Dice, and sparse width regression.
Benchmarks such as DeepGlobe establish task-specific data and evaluation
protocols (Demir et al., 2018). Here, all comparisons use a common
CHN6-CUG complete-surface target. Published results on other datasets
are methodological context, not directly comparable scores.



 Final supplied architecture with MiT-B4 encoding,
projected feature fusion, centerline guidance, two-sided width,
regular, intersection and overpass branches, and final surface fusion. 
Figure 2. Centerline-guided multi-branch architecture.
Shared multi-scale features and predicted centerline information form
 Q . Width features guide the regular-surface decoder; intersection
and overpass branches decode complementary regions.
Final refinement fuses shared features, centerline features and
probability, and all surface-branch features and logits.Final supplied architecture with MiT-B4 encoding,
projected feature fusion, centerline guidance, two-sided width,
regular, intersection and overpass branches, and final surface fusion.

 Regular-road branch diagram showing local left- and
right-side width prediction, full-resolution outputs, normalized width
inputs, and the regular-surface decoder. 
Figure 3. Width-conditioned regular-road branch. The width decoder
predicts local left- and right-side widths, which are upsampled for
pixel-space supervision. Low-resolution widths are normalized only
for concatenation with  Q  and  F_{W}  before regular-surface decoding.
The crop in the output panel is illustrative, not a model prediction.Regular-road branch diagram showing local left- and
right-side width prediction, full-resolution outputs, normalized width
inputs, and the regular-surface decoder.






3. Centerline-Guided Model



3.1. Problem Formulation



For an RGB image  X\in\mathbb{R}^{H\times W\times 3} , let
 Y_{S},Y_{C},Y_{R},Y_{I},Y_{O}\in\{0,1\}^{H\times W}  denote complete surface,
centerline, regular surface, intersection surface, and overpass regions.
These are binary
target planes, not the categories of one softmax classifier. In
particular, road extent and centerline describe overlapping aspects of
the same scene. Here, multi-class denotes these semantic outputs,
implemented as overlapping binary masks within a multi-task model,
not mutually exclusive softmax categories.




Width supervision adds a validity mask  V  and two component maps
 W_{1},W_{2} . The full architectural target representation is




(1)	
	
 Y=[Y_{S},Y_{C},Y_{R},Y_{I},Y_{O},V,W_{1},W_{2}]. 	
	


The architecture provides five semantic probability maps and two local
side-width maps in one forward pass. Width errors are evaluated only where
 V=1 , not over unannotated background. Complete surface is the primary
comparison target; the remaining outputs expose complementary road
geometry and provide intermediate supervision. Dataset details and
derived-target provenance appear in Section 5.






3.2. Hierarchical Encoding and Shared Fusion



MiT-B4 produces four feature maps  E_{\ell} , with channel dimensions
 (64,128,320,512)  and spatial strides  (4,8,16,32) .
The configured stage depths are  (3,8,27,3) . Let  \phi_{\ell}  denote a
 1\times 1  projection followed by GroupNorm and ReLU, and let
 \mathcal{U}_{4}  bilinearly resize a feature map to stride 4. We form




(2)	
	
 S=\sum_{\ell=1}^{4}\mathcal{U}_{4}(\phi_{\ell}(E_{\ell})), 	
	


where each projected feature has 128 channels. A ConvBlock denotes
two  3\times 3  convolutions, each followed by eight-group GroupNorm
and ReLU. The projections align feature dimensions before addition.
The experimental decoder additionally refines the summed features
with a ConvBlock before task decoding.




All decoders use the same 128-channel stride-4 grid. Output resizing
uses bilinear interpolation; align_corners is false.






3.3. Centerline-Conditioned Representation



The centerline decoder first computes a 128-channel feature map
 F_{C}=\mathcal{B}_{C}(S)  and a single-channel soft centerline output
 L_{C}=\sigma(\psi_{C}(F_{C}))  through a  1\times 1  classifier and sigmoid.
We use  F  for feature tensors and  L  for branch outputs. Specifically,
 L_{C}  denotes the post-sigmoid centerline probability, while the
surface outputs  L_{R} ,  L_{I} ,  L_{O} , and  L_{S}  denote logits.
The downstream representation is




(3)	
	
 Q=\operatorname{concat}(S,F_{C},L_{C}). 	
	


 Q  has 257 channels and exposes centerline features and soft confidence,
without thresholding intermediate information.




Training and inference both condition on the predicted centerline,
not ground truth. Neither  F_{C}  nor  L_{C}  is detached, allowing
downstream losses to propagate through these paths.






3.4. Local Left- and Right-Side Width Prediction



The width branch produces features  F_{W}=\mathcal{B}_{W}(Q)  and two
nonnegative outputs:




(4)	
	
 \widehat{W}^{(4)}=\operatorname{Softplus}(\psi_{W}(F_{W})). 	
	


At valid target locations, the two values are distances from a regular-road
centerline to its boundaries along opposite sides of the local normal.
Under the target generator’s path-orientation convention,  W_{1}  is the
local left-side distance along the positive normal and  W_{2}  is the local
right-side distance along the negative normal. Left and right are local
labels tied to the oriented centerline, not compass directions; reversing
the path orientation swaps the side labels, so the two channels retain
their stored order. A centerline with these two side widths describes a
locally varying-width regular-road strip. It does not by itself define
or reconstruct the complete road-surface mask: intersections and overpass
regions are handled by separate surface branches and learned fusion.




Softplus produces positive predictions without a hard clipping boundary.
The stride-4 prediction is bilinearly resized to  H\times W  for
regression. Its numeric values remain image-pixel widths: interpolation
changes the sampling grid, not the unit of the regressed target. Thus,
there is no additional factor of four applied to the output values.




The same low-resolution width estimates are divided by the configured
256-pixel scale before being provided to the regular-surface decoder.
This normalization controls their input scale; it is not a hard cap on
the Softplus output and does not rescale the width regression target.
The branch predicts the two stored components in their supplied order.
Th
  - rev_ev_502fb7c689a51f517352b800 · wrk_9584753f3a3dc6ac81ff16d9 · parsed_80a4c85126c356841ca41d0d [16000, 24000): e evaluated objective does not minimize over permutations of the two
channels, so component ordering is part of the target definition.






3.5. Surface Branches and Final Refinement



The regular-surface branch combines centerline conditioning with width
features and normalized width maps:




(5)	
	
 F_{R}=\mathcal{B}_{R}\left([Q,F_{W},\widehat{W}^{(4)}/256]\right),\quad L_{R}=\psi_{R}(F_{R}). 	
	


Figure 3 details this dataflow. Its 387-channel
input combines latent width context with explicit geometric estimates.




The intersection and overpass branches receive  Q :




(6)	
	
 F_{k}=\mathcal{B}_{k}(Q),\qquad L_{k}=\psi_{k}(F_{k}),\quad k\in\{I,O\}. 	
	


The intersection branch represents merged junction regions. The
overpass branch represents road regions where grade-separated crossings
complicate the surface appearance. Both branches retain
their own features and logits and do not receive the extra width
features or maps.




The complete-surface decoder uses the joint representation




(7)	
	
 H_{S}=[Q,F_{R},F_{I},F_{O},L_{R},L_{I},L_{O}],\quad L_{S}=\mathcal{D}_{S}(H_{S}). 	
	


 H_{S}  has  5C+4=644  channels for  C=128 .  \mathcal{D}_{S}  consists of a two-convolution
block, Dropout2D with rate 0.1, and a  1\times 1  classifier. Branch logits
are concatenated before thresholding. Consequently, refinement can use
both their confidence and their feature representations, and is not
restricted to a Boolean union or intersection of predicted masks.




The five full-resolution outputs are independently transformed by a
sigmoid. No hard constraint enforces inclusion of the centerline in the
surface, compatibility between the two width components, or exact
agreement between the complete mask and the surface sub-branches.
Those are possible consistency objectives, not features of the
evaluated implementation.








4. Training Objectives



4.1. Weighted Semantic Supervision



For each semantic task  k , let  p_{i}=L_{C,i}  for the centerline task
and  p_{i}=\sigma(L_{k,i})  for surface tasks, and let  y_{i}  be
the corresponding binary label. Weighted binary cross-entropy is




	
 \displaystyle\mathcal{L}^{\mathrm{BCE}}_{k}=-\frac{1}{N}\sum_{i}\big[ 	
 \displaystyle a_{k}y_{i}\log p_{i} 	
	


(8)	
	
	
 \displaystyle+(1-y_{i})\log(1-p_{i})\big], 	
	


with positive task weights  a_{k} . The evaluated surface and intersection
weights are 8; centerline and regular-surface weights are 4.
These weights affect positive terms, not both sides of the binary
classification problem. The soft Dice term uses smoothing constant 1:




(9)	
	
 \mathcal{L}^{\mathrm{Dice}}_{k}=1-\frac{2\sum_{i}p_{i}y_{i}+1}{\sum_{i}p_{i}+\sum_{i}y_{i}+1}. 	
	


The implementation computes this overlap per image and averages across
the batch. Each semantic objective is
 \mathcal{L}_{k}=\mathcal{L}^{\mathrm{BCE}}_{k}+\mathcal{L}^{\mathrm{Dice}}_{k} .




Cross-entropy supplies local gradients; Dice measures soft overlap.
Outer task coefficients balance the objectives.






4.2. Sparse Width Regression



Let  \Omega_{V}=\{i:V_{i}=1\} . Direct regression averages Smooth L1
over both components at valid pixels:




(10)	
	
 \mathcal{L}_{\mathrm{reg}}=\frac{\sum_{i\in\Omega_{V}}\sum_{d=1}^{2}\rho(\widehat{W}_{d,i}-W_{d,i})}{\max(2|\Omega_{V}|,1)}, 	
	


where  \rho(e)=e^{2}/2  for  |e|<1  and  |e|-1/2  otherwise.
The mask prevents missing width annotations from acting as zero-valued
targets. An image without valid width labels contributes zero direct
width error, rather than a fictitious background regression loss.




The additional smoothness term is directional and target-gated. A local
 5\times 5  centerline neighborhood supplies coordinate moments. The
principal-direction angle is




(11)	
	
 \theta_{i}=\frac{1}{2}\operatorname{atan2}(2\Sigma_{xy,i},\Sigma_{xx,i}-\Sigma_{yy,i}), 	
	


giving a unit tangent  t_{i}=(\cos\theta_{i},\sin\theta_{i}) . For neighboring
centerline pixels  i,j  that both have valid widths, let  d_{ij}  be
their unit displacement and let
 b_{ij}=|\langle\operatorname{norm}(t_{i}+t_{j}),d_{ij}\rangle| .
The four tested offsets are  (0,1),(1,0),(1,1),(1,-1) .




With total annotated width  u_{i}=W_{1,i}+W_{2,i} , the pair weight is




(12)	
	
 \omega_{ij}=\mathbf{1}_{\mathrm{valid}(i,j)}b_{ij}^{4}\mathbf{1}_{b_{ij}\geq 0.8}\exp\left(-4\frac{|u_{i}-u_{j}|}{\max((u_{i}+u_{j})/2,1)}\right). 	
	


Alignment favors variation along a road rather than arbitrary
neighbor directions. The exponential gate reduces the smoothness
penalty near changes already present in the annotated width. The
normalized term is




(13)	
	
 \mathcal{L}_{\mathrm{smooth}}=\frac{\sum_{(i,j)}\omega_{ij}\|\widehat{W}_{i}-\widehat{W}_{j}\|_{1}}{\max(2\sum_{(i,j)}\omega_{ij},1)}. 	
	


Ground-truth geometry determines these training-loss weights,
not forward-pass inputs at inference.






4.3. Joint Objective



The width objective and the architecture’s joint loss are




(14)	
	
 \displaystyle\mathcal{L}_{W} 	
 \displaystyle=\mathcal{L}_{\mathrm{reg}}+0.05\mathcal{L}_{\mathrm{smooth}}, 	
	


(15)	
	
 \displaystyle\mathcal{L} 	
 \displaystyle=\mathcal{L}_{S}+\sum_{k\in\{C,R,I,O\}}\lambda_{k}\mathcal{L}_{k}+\lambda_{W}\mathcal{L}_{W}. 	
	


Complete surface has unit weight because it is the main comparison
target. The additional losses supervise interpretable intermediate
products while maintaining complete surface as the primary target.
The evaluated run uses  \lambda_{C}=\lambda_{R}=\lambda_{I}=0.3  and
 \lambda_{W}=0.2  for its supervised outputs.








5. Experimental Protocol



5.1. Dataset and Target Preparation



CHN6-CUG is a public dataset released by the China University of
Geosciences team with GCB-Net (Zhu et al., 2021; CUG-URS, ).
It contains 4,511 Google Earth images of  512\times 512  pixels at
0.5 m/pixel: 3,608 training and 903 test images. Its six urban areas
are Chaoyang in Beijing, Yangpu in Shanghai, central Wuhan, Nanshan
in Shenzhen, Sha Tin in Hong Kong, and Macao. We follow the published
train/test partition. The release restricts the imagery to
non-commercial research and educational use.




Besides the public imagery and complete-surface labels, our experiments
use locally derived centerline, regular-surface, intersection, and sparse
width targets. These auxiliary labels are not part of the public release.
The target-generation procedure remains necessary documentation for a
reproducible training release.




The published train/test identifiers are disjoint. The local test labels
contain 13,563,927 complete-surface pixels out of 236,716,032 pixels (5.73%).
Centerline, regular, intersection, and valid-width counts are
481,069, 12,368,452, 1,195,475, and 465,040, respectively.
These counts describe the supplied local representation, not a new
published dataset statistic.






5.2. Training and Initialization



The available checkpoint evaluates the four-output configuration
 (S,C,R,I)  with width regression; it uses neither the overpass branch
nor its labels. Its final fusion has 515 channels, and all reported
scores and prediction figures refer to this configuration, not to
an evaluated five-output system.




The multi-task model uses AdamW (Loshchilov and Hutter, 2019) with base
learning rate  10^{-5} , weight decay 0.01, and a tenfold decoder
learning-rate multiplier. Batch size is one with four-step gradient
accumulation. A 1,000-iteration linear warm-up precedes polynomial
decay with power 1 over a configured 160,000-iteration schedule.
The seed is 663097139, and evaluation/checkpoint intervals are 8,000
iterations. Logs record an NVIDIA GeForce RTX 2080 Ti, PyTorch 1.13.1,
and CUDA 11.7.




Training crops are  512\times 512 . Augmentation includes random
shadowing, horizontal flips, rotations within  \pm 20^{\circ} , and
photometric distortion. RGB normalization means are 123.675, 116.28,
and 103.53; standard deviations are 58.395, 57.12, and 57.375.
The preprocessor applies the configured BGR-to-RGB conversion.
The width-aware rotatio
  - rev_ev_6d966c8b17dbb989ed98b38d · wrk_9584753f3a3dc6ac81ff16d9 · parsed_80a4c85126c356841ca41d0d [24000, 32000): n transform handles multi-channel road targets.
Inference uses whole-image processing rather than test-time ensembling.




The multi-task run initializes through a compatibility hook from its
MGP/APAC checkpoint at iteration 128,000. The selected CHN6-CUG
checkpoint is from iteration 96,000. The binary baseline is a separate
two-class SegFormer-B4 model with a 256-channel decoder, focal
cross-entropy ( \gamma=2 ; background/foreground weights 1 and 8), and
foreground Dice weight 0.5. It initializes from its own MGP/APAC
checkpoint at iteration 64,000. The configurations share the optimizer
family, base schedule, crop size, seed, and broad augmentation families,
but not the heads, objectives, initial weights, or target loaders.




Checkpoint selection.



We use the published train/test partition, but the provided training
configurations also monitor its 903-image test partition for checkpoint
selection (complete-surface F1 for multi-task and foreground IoU for
binary). The reported numbers are therefore test-partition scores
exposed to model selection, not an untouched held-out estimate.








5.3. Evaluation



The multi-task operating threshold is fixed at 0.8, selected using
training data. The binary baseline uses 0.5. These settings are fixed
for all reported metrics and visualizations.




For each target, pixel counts are summed over the entire 903-image
partition before computing




(16)	
	
 \displaystyle\mathrm{IoU} 	
 \displaystyle=\frac{TP}{TP+FP+FN}, 	
 \displaystyle\mathrm{F1} 	
 \displaystyle=\frac{2TP}{2TP+FP+FN}, 	
	


(17)	
	
 \displaystyle\mathrm{Precision} 	
 \displaystyle=\frac{TP}{TP+FP}, 	
 \displaystyle\mathrm{Recall} 	
 \displaystyle=\frac{TP}{TP+FN}. 	
	


These micro-aggregated scores are not averages of per-image scores.
All semantic results in the two tables are percentages.




For tolerant centerline evaluation, let  \mathcal{D}_{2}  be a
 5\times 5  square dilation, equivalent to a two-pixel tolerance in
the  L_{\infty}  grid distance. Tolerant precision is
 |P_{C}\cap\mathcal{D}_{2}(Y_{C})|/|P_{C}| , and tolerant recall is
 |Y_{C}\cap\mathcal{D}_{2}(P_{C})|/|Y_{C}| . Their harmonic mean is reported
separately. This rule allows multiple nearby pixels to match and is
neither one-to-one matching nor a route-connectivity metric.




Width MAE is the absolute error summed over both components and all
valid pixels, divided by twice the valid-pixel count. It is independent
of the semantic threshold. At the source dataset’s nominal 0.5 m/pixel,
2.57 pixels correspond to approximately 1.28 m per component, but this
conversion is not a field-survey accuracy estimate or the error of the
sum of the two widths.






5.4. Paired Prediction Audit



We aligned saved predictions by image identifier, applied the fixed
thresholds, and verified pixelwise equality of the paired complete-surface
targets. Recomputed pooled metrics reproduce all four reported
complete-surface scores.




For tile  n , define the paired difference in percentage points:




(18)	
	
 \Delta_{n}=100\left(\mathrm{IoU}^{\mathrm{multi}}_{n}-\mathrm{IoU}^{\mathrm{binary}}_{n}\right). 	
	


We record per-image confusion counts, IoU, F1, precision, and recall in
an accompanying CSV. For an empty IoU union, we assign zero, following
the multi-task metric convention. Because any empty ground-truth mask
also has zero foreground IoU when predictions are nonempty, such ties
do not establish equal false-positive behavior. We explicitly count
false positives on empty-target tiles.








6. Quantitative Results



Table 1. Complete-surface comparison on the common 903-image CHN6-CUG
test partition. Best scores in each column are in bold.



Model	
IoU	
F1	
Prec.	
Rec.	




Binary SegFormer-B4	
64.53	
78.44	
74.51	
82.80	


Multi-class (ours)	
65.53	
79.18	
76.65	
81.88	





6.1. Complete Surface



Table 1 reports the primary comparison. The multi-task
system obtains 65.53% IoU and 79.18% F1, compared with 64.53% and
78.44% for the binary baseline. Using the unrounded scores, the
absolute differences are +1.01 percentage points in IoU and +0.74
points in F1. Precision increases by 2.14 points, while recall decreases
by 0.93 points, giving a higher overall foreground-overlap score.




The corresponding confusion counts make the aggregate trade-off
concrete. Binary prediction produces 11,231,241 true positives,
3,841,249 false positives, and 2,332,686 false negatives. Multi-task
prediction produces 11,105,769 true positives, 3,382,519 false
positives, and 2,458,158 false negatives. It removes 458,730 false
positives, a reduction of 11.94%, with 125,472 fewer true positives.
This net trade-off improves both IoU and F1. The visual comparisons
further show that the model can recover specific missed corridors
while reducing false foreground in other scenes.




Table 2. Class-wise results of the proposed model on the 903-image
CHN6-CUG test partition. The output masks may overlap.



Target	
IoU	
F1	
Prec.	
Rec.	




Complete surface	
65.53	
79.18	
76.65	
81.88	


Centerline	
7.52	
13.98	
14.07	
13.90	


Regular surface	
61.06	
75.83	
75.56	
76.10	


Intersection surface	
30.54	
46.79	
49.40	
44.44	







6.2. Target-Specific Behavior



Table 2 reports each semantic output separately. The
class-wise visualization in Figure 5 shows how the
regular and intersection outputs describe different parts of the road
scene, which the binary baseline does not distinguish.




Centerline exact-pixel F1 is 13.98%. With the specified two-pixel
tolerance, precision is 66.70%, recall is 34.32%, and F1 is 45.32%.
The difference between exact and tolerant scores reflects the
importance of small spatial displacements for thin centerlines.
Width MAE is 2.5681 pixels over valid annotations. Together, these
measurements characterize geometric outputs beyond the complete
road mask.






6.3. Distribution of Paired Outcomes



Multi-task IoU exceeds the binary result on 292 images and is lower on
191. The remaining 420 ties include all 404 empty-target images under
the foreground-IoU convention. Across the 499 nonempty images, mean
per-image IoU changes from 58.01% to 59.79%, and the median paired
difference is +0.88 points. Across all images, mean paired difference
is +0.98 points and median difference is zero. These macro summaries
complement, rather than replace, the micro scores of
Table 1.




On the 404 empty-target images, binary prediction produces 59,893
false-positive pixels on 10 images; multi-task prediction produces
55,596 on 9 images. These pixels are included in global IoU and
precision. Reporting them separately avoids treating the many
zero-IoU ties as proof of equal background suppression.








7. Qualitative Results


 Three complete-surface comparison rows with image,
ground truth, binary-baseline errors, and multi-task errors. 
Figure 4. Complete-surface comparison on three selected scenes.
Columns show the image, ground truth, binary agreement, and
proposed-model agreement. Green: correctly predicted road;
red: extra prediction; blue: missed ground truth, not predicted
road. Both models have substantial overlap in every displayed case.Three complete-surface comparison rows with image,
ground truth, binary-baseline errors, and multi-task errors.


7.1. Disclosed Case Selection



Figure 4 compares three scenes with substantial
annotated road support and nonzero baseline overlap. We rank positive
paired IoU differences after requiring at least 15,000 road pixels,
baseline IoU at least 0.35, and proposed-model IoU at least 0.70,
then select three distinct region prefixes. Ties are broken by image
identifier. This retains meaningful binary detections while making
the additional refinement visible. These are selected qualitative
cases; the tables use all 903 images.




The comparison overlays use the same RGB image and target for both
systems. Green denotes true positives, red false positives, and blue
false negatives. No prediction is manually edited, locally
rethreshol
  - rev_ev_5230bfe27b4b165b9d7ce88d · wrk_9584753f3a3dc6ac81ff16d9 · parsed_80a4c85126c356841ca41d0d [32000, 40000): ded, or morphologically repaired; displayed IoUs are
computed before rendering. The accompanying scripts record the
selection and rendering procedures.



 Four distinct scenes and seven columns showing the
image, combined ground truth, and five prediction overlays including
two-sided actual-width bands in purple and bright green. 
Figure 5. Multi-class predictions on four distinct test scenes.
Columns show RGB, composite ground truth, predicted centerline,
predicted centerline with width, regular surface, intersection,
and complete surface. Ground truth combines regular (gold),
intersection (coral), centerline (cyan), and valid width samples.
Left/right width components are shown in purple/bright green at
their actual pixel lengths, allowing overlap with semantic classes.
Ground truth uses stored normals; prediction uses normals estimated
from its own centerline without ground-truth conditioning.
Cases are selected for joint
output quality, not used to compute aggregate scores.Four distinct scenes and seven columns showing the
image, combined ground truth, and five prediction overlays including
two-sided actual-width bands in purple and bright green.




7.2. Suppressing False Road Extent



In am100772, a road passes construction
and industrial-looking surroundings. The baseline recognizes the
main corridor but also assigns substantial nearby area to road.
Multi-task precision rises from 48.72% to 81.38%, with recall
changing from 95.63% to 91.18%. IoU consequently increases from
47.65% to 75.44%. The benefit here is predominantly suppression
of false foreground rather than recovery from an empty prediction.




In sz100818, the scene contains container stacks and broad
paved areas beside a comparatively narrow annotated road corridor.
The binary model extends foreground into the neighboring pavement.
The proposed output follows the annotated strip more closely,
reducing the wide band of false positives. IoU rises from 62.35%
to 81.60%, a gain of 19.25 points. This example separates road
surface extraction from indiscriminate paved-area recognition.




Tile bj100477 contains a broad horizontal road and a diagonal
linear feature below it. Relative to the supplied complete-surface
target, the binary output has excess foreground along the diagonal
feature and at the main corridor boundary. The proposed output
suppresses much of that response while retaining the annotated road.
IoU improves from 65.26% to 84.07%. The interpretation is agreement
with the benchmark mask; it does not assert that every unannotated
paved feature is physically non-road.




Across these scenes, the visible advantage is better control of
surface extent where the binary baseline already detects roads.
The examples therefore complement the aggregate 11.94% reduction
in false-positive pixels without relying on zero-overlap baseline
cases.






7.3. Multi-Class Road Representations



Figure 5 shows four different scenes rather than
repeating one scene across task rows. To select examples with useful
output in every class, we require at least 15,000 complete-surface
and 700 intersection pixels. We rank the mean and minimum of
complete IoU, tolerant centerline F1, regular IoU, and intersection
IoU with equal weight, then retain four distinct region prefixes.
The second case is curated for centerline continuity and visible
junctions, allowing a repeated region; selection records are provided.




The second column combines ground-truth surface classes and centerline
with width annotations in one reference panel. The separate predicted
centerline-plus-width column expands the two saved width components
along local normals at their actual lengths in image pixels.
Purple denotes the local left-side component, component 0 along the
positive path normal; bright green denotes the local right-side
component, component 1 along the negative normal. These sides are
relative to the oriented path, not compass directions. Ground truth
uses stored normals at valid annotations. Prediction estimates normals
from its skeletonized
centerline using the target generator’s path-based rule with radius
8. Adjacent aligned cross sections are joined into bands without
clipping to semantic masks or scaling width values. No ground-truth
geometry is used to render prediction columns.




In am100809, elongated regular-road segments are separated
by localized intersection predictions, and the complete output
combines their spatial support. The centerline follows the road
axes without filling the whole paved width. In am100787,
long centerline segments follow building blocks, with distinct
junction predictions.
In bj100494, the outputs describe a major road crossing
a shadowed residential scene, with junction support near the right
image edge. In wh100711, the regular branch follows the
dominant oblique corridor while the intersection branch localizes
the junction near its right end.




These overlays make the outputs interpretable in a common geographic
frame: longitudinal structure, non-junction surface, junction area,
and complete extent can be inspected separately on the same input.
They illustrate the intended joint representation; the class-wise
table remains the measure of performance over the full test set.








8. Discussion and Limitations



8.1. Benefits for Road Surface Mapping



The proposed model improves complete-surface IoU, F1, and precision
while providing regular-surface, intersection, centerline, and width
outputs. This extends binary extraction in two ways: better pooled
foreground overlap and a richer road representation. The visual
cases distinguish recovery of missing corridors from suppression
of spurious surrounding foreground; both contribute to practical
inspection of road maps.






8.2. Scope and Future Work



The comparison evaluates complete systems with different heads,
losses, and initial checkpoints; it does not isolate the effect of
one branch. The checkpoint-selection exposure is stated in the
experimental protocol. Matched ablations, repeated seeds, and
separate final model evaluation would strengthen the comparison.
The auxiliary-target construction and component ordering also need
to accompany a reproducible training release.




The present evaluation pools tiles from the six CHN6-CUG urban
areas. Spatially disjoint regional experiments and graph-level
evaluation are useful next steps for geographic transfer and
network applications. The current evidence concerns raster
segmentation and sparse width estimation.








9. Conclusion



We presented centerline-guided multi-class road surface segmentation,
with centerline conditioning, width-guided regular-surface decoding,
and learned surface refinement. On the common
903-image CHN6-CUG test partition, its complete-surface output
achieves 65.53% IoU and 79.18% F1, compared with 64.53% and 78.44%
for the binary baseline. The gains are accompanied by improved
precision and higher mean IoU on nonempty images. Selected visual
comparisons show refinement of annotated road extent and suppression
of false foreground. Class-wise results and multi-class
visualizations demonstrate the complementary road representations
produced by the same model.






References



Bastani et al. (2018)
F. Bastani, S. He, S. Abbar, M. Alizadeh, H. Balakrishnan, S. Chawla, S. Madden, and D. DeWitt

RoadTracer: automatic extraction of road networks from aerial images.

In Proceedings of the IEEE Conference on Computer Vision and
Pattern Recognition,

pp. 4720–4728.

External Links: Document,
Link

Cited by: §2.4.


Batra et al. (2019)
A. Batra, S. Singh, G. Pang, S. Basu, C. V. Jawahar, and M. Paluri

Improved road connectivity by joint learning of orientation and segmentation.

In Proceedings of the IEEE/CVF Conference on Computer
Vision and Pattern Recognition,

pp. 10385–10393.

External Links: Link

Cited by: §2.3.


Chen et al. (2018)
L. Chen, Y. Zhu, G. Papandreou, F. Schroff, and H. Adam

Encoder-decoder with atrous separable conv
  - rev_ev_c10c3d94d88ba7819ac85bc2 · wrk_9584753f3a3dc6ac81ff16d9 · parsed_80a4c85126c356841ca41d0d [40000, 44290): olution for semantic image segmentation.

In Proceedings of the European Conference on Computer Vision,

pp. 801–818.

External Links: Link

Cited by: §2.1.


[4]
CUG-URS

CHN6-CUG roads dataset, version 1.0.

Note: Official dataset repositoryAccessed November 16, 2026

External Links: Link

Cited by: §1,
§5.1.


Demir et al. (2018)
I. Demir, K. Koperski, D. Lindenbaum, G. Pang, J. Huang, S. Basu, F. Hughes, D. Tuia, and R. Raskar

DeepGlobe 2018: a challenge to parse the earth through satellite images.

In Proceedings of the IEEE Conference on Computer Vision
and Pattern Recognition Workshops,

pp. 172–181.

External Links: Link

Cited by: §2.5.


He et al. (2020)
S. He, F. Bastani, S. Jagwani, M. Alizadeh, H. Balakrishnan, S. Chawla, M. M. Elshrif, S. Madden, and M. A. Sadeghi

Sat2Graph: road graph extraction through graph-tensor encoding.

In Computer Vision – ECCV 2020,

pp. 51–67.

External Links: Document,
Link

Cited by: §2.4.


Hetang et al. (2024)
C. Hetang, H. Xue, C. Le, T. Yue, W. Wang, and Y. He

Segment anything model for road network graph extraction.

In Proceedings of the IEEE/CVF Conference on Computer Vision
and Pattern Recognition Workshops,

pp. 2556–2566.

External Links: Link

Cited by: §2.4.


Lin et al. (2017)
T. Lin, P. Goyal, R. Girshick, K. He, and P. Dollar

Focal loss for dense object detection.

In Proceedings of the IEEE International Conference on
Computer Vision,

pp. 2980–2988.

External Links: Document,
Link

Cited by: §2.5.


Loshchilov and Hutter (2019)
I. Loshchilov and F. Hutter

Decoupled weight decay regularization.

Note: International Conference on Learning Representations
(ICLR)

External Links: Link

Cited by: §5.2.


Mattyus et al. (2017)
G. Mattyus, W. Luo, and R. Urtasun

DeepRoadMapper: extracting road topology from aerial images.

In Proceedings of the IEEE International Conference on Computer Vision,

pp. 3438–3446.

External Links: Link

Cited by: §2.4.


Ronneberger et al. (2015)
O. Ronneberger, P. Fischer, and T. Brox

U-Net: convolutional networks for biomedical image segmentation.

Note: arXiv:1505.04597

External Links: Link

Cited by: §2.1.


Shit et al. (2021)
S. Shit, J. C. Paetzold, A. Sekuboyina, I. Ezhov, A. Unger, A. Zhylka, J. P. W. Pluim, U. Bauer, and B. H. Menze

clDice – a novel topology-preserving loss function for tubular structure segmentation.

In Proceedings of the IEEE/CVF Conference on Computer Vision
and Pattern Recognition,

pp. 16560–16569.

External Links: Document,
Link

Cited by: §2.5.


Sun et al. (2018)
T. Sun, Z. Chen, W. Yang, and Y. Wang

Stacked U-Nets with multi-output for road extraction.

In Proceedings of the IEEE Conference on Computer Vision
and Pattern Recognition Workshops,

pp. 202–206.

External Links: Link

Cited by: §2.1,
§2.3.


Tan et al. (2020)
Y. Tan, S. Gao, X. Li, M. Cheng, and B. Ren

VecRoad: point-based iterative graph exploration for road graphs extraction.

In Proceedings of the IEEE/CVF Conference on Computer Vision
and Pattern Recognition,

pp. 8910–8918.

External Links: Link

Cited by: §2.4.


Xie et al. (2021)
E. Xie, W. Wang, Z. Yu, A. Anandkumar, J. M. Alvarez, and P. Luo

SegFormer: simple and efficient design for semantic segmentation with transformers.

In Advances in Neural Information Processing Systems,

Vol. 34, pp. 12077–12090.

External Links: Link

Cited by: §1,
§2.2.


Xu et al. (2023)
Z. Xu, Y. Liu, Y. Sun, M. Liu, and L. Wang

RNGDet++: road network graph detection by transformer with instance segmentation and multi-scale features enhancement.

IEEE Robotics and Automation Letters 8 (5), pp. 2991–2998.

External Links: Document

Cited by: §2.4.


Zhou et al. (2018)
L. Zhou, C. Zhang, and M. Wu

D-LinkNet: LinkNet with pretrained encoder and dilated convolution for high resolution satellite imagery road extraction.

In Proceedings of the IEEE Conference on Computer Vision
and Pattern Recognition Workshops,

pp. 182–186.

External Links: Link

Cited by: §2.1.


Zhu et al. (2021)
Q. Zhu, Y. Zhang, L. Wang, Y. Zhong, Q. Guan, X. Lu, L. Zhang, and D. Li

A global context-aware and batch-independent network for road extraction from VHR satellite imagery.

ISPRS Journal of Photogrammetry and Remote Sensing 175, pp. 353–365.

External Links: Document,
Link

Cited by: §1,
§2.1,
§5.1.






  - rev_ev_9f8fcc0a73d1418ce8b0b305 · wrk_c85c693594508b4612476196 · parsed_f78130ce33860ad6bd1b0b7f [0, 8000): 
Attention-Guided Sequence Feature Fusion and Mixed-Space Metric Learning for Cross-View Image Sequence Geo-Localization



Nan Wu,
Chunfang Yang,
Jiangshan Li,
Xiangyang Luo
††thanks: This work was supported in part by the National Natural Science Foundation of China (No.U23A20305, No.62472440), and in part by the Innovation Scientists and Technicians Troop Construction Projects of Henan Province (No.254000510007).††thanks: Nan˜Wu, Chunfang˜Yang, Xiangyang˜Luo are with Information Engineering University, Zhengzhou, 450001, China, and the Henan Key Laboratory of Cyberspace Situation Awareness, Zhengzhou, 450001, China. (e-mail: myhofzy@163.com; chunfangyang@126.com; luoxy_ieu@sina.com). (Corresponding author: Chunfang Yang.) ††thanks: Jiangshan˜Li is with the College of Electronic Science and Technology, National University of Defense Technology, Changsha 410073, China. (e-mail:lijiangshan@nudt.edu.cn)


Abstract

    
Cross-view image sequence geo-localization aims to determine the geographic location of a sequence of ground images by matching it against geo-tagged satellite imagery. Although sequential observations provide complementary scene information, substantial overlap between adjacent images introduces feature redundancy, while conventional fusion strategies may weaken spatial relationships essential for cross-view matching. Therefore, we propose a cross-view image sequence geo-localization method via Attention-guided Sequence fusion and Metric Learning (ASML). Specifically, a Sequential Content Fusion (SCF) module models cross-image feature correlations to suppress redundant content and adaptively preserve geographically informative non-overlapping regions. Next, a Spatial Feature Aggregation (SFA) module is used to capture and aggregate the spatial and semantic information of local features, so as to maintain the spatial layout of the image sequence. Finally, a Geo-InfoNCE loss function is proposed, which comprehensively considers the feature distance and geographic distance for mixed-space metric learning, thus improving the ability of the model to distinguish hard negative samples. A new cross-view image sequence dataset CrossRoad-66K is established to provide more complex scenarios. Extensive experiments and visualizations on the SeqGeo and CrossRoad-66K datasets demonstrate that compared to state-of-the-art (SOTA) methods, the proposed method ASML achieves an improvement of 3.37% and 2.10% at R@1, respectively.

  



Index Terms: 
Image Sequence, Geo-localization, Cross-view, Image Retrieval.




I Introduction



cross-view image sequence geo-localization is a technique that retrieves the most similar image from a database of geo-tagged aerial images (usually satellite images) for a ground image sequence, thus estimating the geographic location where the ground image was captured [1, 2, 3, 4, 5]. Previous studies focused on matching a single ground image with aerial images in a reference dataset [6, 7, 8]. In recent years, with the rise of short-form video social media platforms, numerous ground image sequences have been produced quickly. These ground image sequences contain richer semantic information than a single image. Therefore, it is significantly meaningful to geo-localize the ground image sequence in many applications, such as autonomous driving[9], augmented reality[10], drone navigation[11].







(a) Average ratio of overlapping area under different sequence lengths



 Refer to caption 
(b) Visualization of the overlapping areas in ground images



Fig. 1: Quantitative and qualitative analysis of overlapping areas in cross-view image sequences. (a) The average ratio of overlapping areas among ground image sequences with different sequence lengths on the SeqGeo and CrossRoad-66K datasets. (b) Visualization of overlapping regions between adjacent ground images. This figure provides a dataset-level analysis of sequence redundancy rather than a performance comparison between different methods.


Cross-view image sequence geo-localization is an extension of cross-view image geo-localization. Existing cross-view image geo-localization methods [12, 13, 14, 15, 16, 17] aim to minimize the distance between the features of the matched ground image and satellite image while maximizing the distance between the features of the unmatched ones. Cross-view image sequence geo-localization methods [18, 19, 20, 21] essentially follow the same principles. The difference lies on extracting the feature representation of the image sequence by fusing the local features of multiple ground images in the sequence, which is significant for subsequent feature matching.




The early cross-view image sequence methods extract the feature of each ground image independently, and then concatenate these features along the sequence dimension [20]. Recently, researchers [21] propose to select the important components from the features of ground images by multi-head attention mechanism. However, these methods do not consider the influence of overlapping areas in the image sequence, which may introduce redundant information and disrupt the spatial layout of objects in different images. Fig. 1 analyzes the inherent redundancy characteristics of image sequences in different datasets, which motivates the design of the proposed overlap-aware feature selection strategy. In other words, if the redundant content from overlapping areas are not effectively suppressed, it would weaken the discriminative ability of the feature representation and decrease the geo-localization accuracy.




Therefore, this work proposes a cross-view image sequence geo-localization method via attention-guided sequence feature fusion and metric learning (ASML). In the proposed method, the Sequential Content Fusion (SCF) module is designed to fuse geographic-related features from sequential ground images while eliminating redundant content through the attention-guided feature selection. The Geo-InfoNCE loss function is presented to perform mixed-space metric learning, which simultaneously combines feature space and geographic distance to guide model optimization. Extensive experiments on the SeqGeo and CrossRoad-66K datasets demonstrate that ASML significantly improves geo-localization accuracy and reduces computational costs compared to existing methods.




The main contributions can be summarized as follows.





• 

We propose a cross-view image sequence geo-localization method ASML, with a task-specific Sequential Content Fusion (SCF) module. Unlike conventional attention-based feature fusion strategies, SCF transforms cross-image correlation into an overlap-aware selection mechanism, enabling redundancy suppression and spatially ordered feature reconstruction.




• 

A Geo-InfoNCE loss function is designed to integrate feature space and geographic space. It enables more accurate quantification of the prediction error by a mixed-space alignment mechanism and guides the optimization of the model.




• 

We establish a new cross-view image sequence dataset CrossRoad-66K to provide a complementary benchmark with urban-dominant scenarios. Compared with existing datasets, CrossRoad-66K contains more complex scenarios, enabling a more comprehensive evaluation of cross-view image sequence geo-localization methods.




• 

Extensive experiments demonstrate that, compared to existing methods, the proposed ASML achieves improvements of 3.37% and 2.10% at R@1 on the SeqGeo and CrossRoad-66K datasets, respectively, while effectively controlling computational costs.








The remainder of this manuscript is organized as follows. Section II reviews the related work on cross-view image geo-localization and image sequence geo-localization. Section III discusses the key challenge of cross-view image sequence geo-localization that this work aims to address. Section IV provides a detailed introduction to the proposed method ASML and its core modules. Section V presents extensive experiments and anal
  - rev_ev_26541f51b012740ae34947f2 · wrk_c85c693594508b4612476196 · parsed_f78130ce33860ad6bd1b0b7f [8000, 16000): yses of ASML, and compares its performance with existing methods. Finally, Section VI summarizes the main contributions of this work.






II Related Work



In this section, we briefly review existing works on cross-view image geo-localization and image sequence geo-localization.




II-A Cross-View Image Geo-Localization



The key points of cross-view image geo-localization lie in the feature aggregation approach and the loss function.




Due to the drastic difference in spatial layouts between ground and satellite views, researchers developed a series of feature aggregation methods to enhance the representational capability of ground image and satellite image features. For example, Hu et al.[22] proposed CVM-Net, which added a NetVLAD[23] layer on the VGG16 network to embed ground images and satellite images in a unified feature space. Shi et al.[24] added two consecutive fully connected layers after the backbone network as the Spatial Aware Feature Aggregation Module (SAFA), which encodes the scenery information in ground and satellite images to improve the robustness of feature representation. To reduce the view difference between ground images and satellite images, Ye et al. [25] transformed street-view panoramas into BEV (Bird’s Eye View) image and combine panorama-to-satellite and BEV-to-satellite retrieval branches to improve geo-localization accuracy. Ouyang et al. [15] proposed CLGT, which integrates causal learning and BEV-based geometric topology fusion to improve the robustness and discriminability of cross-view image features.




The loss function also plays a significant role in enhancing the model’s generalization ability and robustness. In the early years, Hu et al.[22] proposed a weighted soft-margin triplet loss, which adds a scaling factor to amplify the loss based on the soft-margin triplet loss. To further improve the model’s ability to distinguish hard negative samples, Cai et al. [26] and Guo et al. [27] introduced a hard sample mining strategy that differentiates the simple and hard samples within a batch and re-weights them.




Existing methods have achieved impressive performance, some of them have been extended to cross-view image sequence geo-localization. However, because these methods independently extract features from each ground image in an image sequence, it is difficult for them to capture the spatial layout of the objects in the realistic scenario, leading to poor geo-localization performance.






II-B Image Sequence Geo-Localization



Image sequence geo-localization can be divided into same-view and cross-view image sequence geo-localization according to the view of the reference image. In the early years, same-view image sequence geo-localization is the mainstream methods. For example, Gonzalo et al.[28] segmented street view videos into query frames, then matched the handcrafted features of query frames and reference ground images to estimate the trajectory of the query video. Regmi et al.[29] designed a temporal feature extraction network to extract the features of query frames and reference ground images and proposed a deep learning approach to correct the offsets of estimated GPS positions.




In recent years, with the improvement of satellite image resolution, cross-view image sequence geo-localization has attracted increasing attention. Vyas et al.[18] matched video-frame features with aerial image patches to localize the geographic region covered by a video. Shi et al.[30] proposed CVLNet, which projects sequential ground-view features into the overhead view and aggregates them into a global sequence representation while estimating relative displacement for cross-view alignment. Pillai et al.[19] further adopted a coarse-to-fine strategy, first retrieving a large aerial region using the global video feature and then matching individual frames with local aerial patches for trajectory prediction.




For sequence-level representation learning, Zhang et al.[20] randomly masked ground-image features and concatenated the retained features to suppress redundant content. Yuan et al.[21] employed multi-head attention between adjacent ground images to aggregate temporal features. More recently, Wu et al.[31] introduced the Set-CVGL task and the FlexGeo framework to adaptively fuse features from unordered ground-view image sets for cross-view geo-localization.




However, existing methods mainly focus on sequence-level feature aggregation or coarse image-level selection, while the redundant overlapping content between adjacent ground images is not explicitly modeled.



 Refer to caption 
Fig. 2: A pair of samples in SeqGeo dataset. (a) shows the satellite image. (b)-(d) show the ground images captured along a straight road, whose locations are marked by green points in (a). (e)-(g) show the ground images captured around a corner, whose locations are marked by red points in (a).






III Problem Statement



Given a ground image sequence  S^{\mathrm{grd}}=\{I_{i}^{\mathrm{grd}}\}_{i=1}^{K} , where  K  is the sequence length, cross-view image sequence geo-localization aims to retrieve the satellite image covering the geographic area captured by the sequence from a reference gallery  \{I_{j}^{\mathrm{sat}}\}_{j=1}^{R} . In this task, multiple ground images are first encoded and compressed into a sequence-level descriptor:




	
 d^{\mathrm{grd}}=\mathcal{A}\left(f(I_{1}^{\mathrm{grd}}),f(I_{2}^{\mathrm{grd}}),\cdots,f(I_{K}^{\mathrm{grd}})\right), 	
	
(1)	


where  f(\cdot)  denotes the image feature extractor and  \mathcal{A}(\cdot)  denotes the sequence-level feature fusion function. The geo-localization result is then obtained by matching  d^{\mathrm{grd}}  with the descriptor of each reference satellite image  d_{j}^{\mathrm{sat}} :




	
 b=\underset{j\in{1,\cdots,R}}{\operatorname{arg\min}}~D\left(d^{\mathrm{grd}},d_{j}^{\mathrm{sat}}\right), 	
	
(2)	


where  D(\cdot,\cdot)  denotes the feature distance, and  b  represents the index of the matched satellite image.




As shown in Fig. 1b, adjacent ground images usually contain large overlapping regions, where scenery objects such as buildings, roadsides, trees, and traffic facilities repeatedly appear. To evaluate the influence of such redundancy, we randomly select 100 sample pairs from SeqGeo and compare the similarity between the fused ground image sequence feature and the corresponding satellite feature under different random masking settings. The similarity is measured by L2 distance, cosine similarity, G2S KL divergence, and S2G KL divergence. In Table I, Max Masks denotes the maximum number of ground images randomly removed from an input sequence in SeqGeo [20]. Larger values of Max Masks indicate that more images may be discarded before feature concatenation, thus reducing part of the redundant content.




TABLE I: Comparative Analysis of Ground Image Sequence Feature with Satellite Image Feature Using Structural Similarity and KL Divergence.  \downarrow  Indicates Lower Values with Greater Similarity and  \uparrow  Indicates Higher Values with Greater Similarity.



Max Masks	
Structural Similarity	
KL Divergence	


L2 Distance \downarrow 	
Cosine Similarity \uparrow 	
G2S( 10^{-5} ) \downarrow 	
S2G( 10^{-5} ) \downarrow 	


5	
0.1033	
0.0465	
1.7548	
1.7551	


3	
0.1019	
0.0480	
1.6820	
1.6826	


1	
0.1021	
0.0478	
1.6935	
1.6945	


0	
0.1024	
0.0475	
1.7083	
1.7088	






As shown in Table I, these results suggest that both excessive redundancy and overly aggressive random masking may weaken cross-view feature similarity. Therefore, coarse image-level masking is insufficient, demanding local overlap-aware feature selection.




Spatial layout preservation is another key issue. For straight-road sequences, adjacent ground images often maintain horizontal continuity, so direct feature concatenation may partially preserve object layout. However, for corner-road sequences, abrupt trajectory changes break this continuity, and direct conca
  - rev_ev_9a6ec72820206577f6425564 · wrk_c85c693594508b4612476196 · parsed_f78130ce33860ad6bd1b0b7f [16000, 24000): tenation or random masking may distort the spatial relationship among geographic objects, especially when the ground observations correspond to a turning road structure in the satellite view.




Therefore, the main challenge is not merely aggregating multiple ground image features, but constructing an overlap-aware sequence representation that suppresses redundant overlapping contents while preserving the spatial organization of non-overlapping geographic-related features for cross-view matching.



 Refer to caption 
Fig. 3: Overview architecture of ASML. Specifically, the Sequential Content Fusion Module (SCF) integrates the geographical semantics among the ground image sequence, and reduces the number of tokens in the subsequent processing. Spatial Feature Aggregation Module (SFA) mainly contains a Transformer Encoder, which is used to aggregate feature descriptors. The Geo-InfoNCE Loss is used to learn discriminative features in feature space and geographic space.




IV Methodology



Inspired by the analysis in Section III, the most intuitive idea is to eliminate redundant information while maintaining the spatial layout information of the objects within the ground images. Therefore, we propose a cross-view image sequence geo-localization method via attention-guided sequence feature fusion and metric learning (ASML). In this section, we introduce the architecture and each component of ASML in detail.




IV-A Method Overview: ASML



As shown in Fig. 3, the proposed method ASML mainly consists of the following components: (1) a ConvNeXt backbone [32] for feature extraction, (2) a Sequential Content Fusion (SCF) module for global feature integration, (3) a Spatial Feature Aggregation (SFA) module for feature aggregation, and (4) a Geo-InfoNCE loss function for mixed-space metric learning.




These components constitute two pipelines: the ground image pipeline and the satellite image pipeline. The ground image pipeline takes the ground image sequence  S^{\mathrm{grd}}  in an image sequence as input. First, we feed them into the ConvNeXt backbone to extract local semantic features. The extracted feature maps  F_{i}^{\mathrm{grd}}  are then inputted into the SCF module to obtain the global ground feature map  F_{\mathrm{global}}^{\mathrm{grd}} . Next, the global feature map is aggregated into a ground image descriptor  d^{\mathrm{grd}}  through the SFA module. The satellite image pipeline takes the satellite image  I^{\mathrm{sat}}  as input. Similarly, the ConvNeXt backbone extracts the local feature map  F^{\mathrm{sat}}  from the satellite image, which is then aggregated into the satellite image descriptor  d^{\mathrm{sat}}  using the SFA module. Finally, the Geo-InfoNCE loss function is used to measure the difference between the ground image feature descriptor  d^{\mathrm{grd}}  and the satellite image feature descriptor  d^{\mathrm{sat}} , allowing for optimization of model parameters.




Notably, ASML constructs the image sequence descriptor through global feature reconstruction and descriptor aggregation, while the Transformer-based SFA module further aggregates the cross-view feature map into a compact descriptor for matching. Therefore, SFA serves as a descriptor aggregation component rather than a generic sequence fusion module.



 Refer to caption 
Fig. 4: The operational workflow of the Sequential Content Fusion Module (SCF). First, a similarity scores map  S_{i}  is calculated between the adjacent local features. Next, an attention scores map  A_{i+1}  is generated from similarity scores map, which is then translated to an attention mask  M_{i+1} . Finally, the attention mask is utilized to select the features in non-overlapping areas and eliminate redundant features.




IV-B Sequential Content Fusion Module (SCF)



Unlike direct concatenation or generic Transformer-based fusion, the proposed Sequential Content Fusion (SCF) module performs task-specific feature selection before aggregation, as shown in Fig. 4. It calculates the local correlations between adjacent ground images to identify the overlapping regions, then preserves the non-overlapping regions that provide richer geographic information. The selected features are further reconstructed into a spatially ordered global feature map.




Different from conventional cross-attention modules that aim to enhance feature interaction, SCF uses correlation scores as an indicator of spatial redundancy rather than feature importance. Specifically, SCF implements the sequence-level feature fusion through three steps: local similarity calculation, adaptive feature selection, and global feature map reconstruction.




IV-B1 Step 1: Local Similarity Calculation



The inputs of the SCF module are  K  sequential local feature maps  F_{i}^{\mathrm{grd}}\in\mathbb{R}^{C_{1}\times H\times W} , where  C_{1},H,  and  W  represent the channel dimension, height, and width of the local ground feature map, respectively. Through reshaping operations along the spatial dimension, the three-dimensional feature maps are flattened to the two-dimensional version  \tilde{F}_{i}^{\mathrm{grd}}\in\mathbb{R}^{C_{1}\times(H\times W)} .
Then, the local similarity matrix  S_{i}\in\mathbb{R}^{(H\times W)\times(H\times W)}  is calculated between the adjacent feature maps.




	
 S_{i}=(\tilde{F}_{i}^{\mathrm{grd}})^{\mathrm{T}}\times{\tilde{F}_{i+1}^{\mathrm{grd}}}, 	
	
(3)	


where  S_{i}(m,n),\;m,n\in[1,H\times W]  represents the dot product between the  m -th local feature of  \tilde{F}_{i}^{\mathrm{grd}}  and the  n -th local feature of  \tilde{F}_{i+1}^{\mathrm{grd}} . Low similarity scores indicate weak attention correlation between the paired areas, which geometrically corresponds to the non-overlapping areas between adjacent ground images. Therefore, the objective of SCF is opposite to conventional attention weighting strategies: instead of emphasizing highly correlated regions, it suppresses redundant correlated regions and retains complementary geographic information.






IV-B2 Step 2: Adaptive Feature Selection



To identify potentially non-overlapping areas, we first generate an attention mask  M_{i+1}\in\{0,1\}^{H\times W}  through:




	
 M_{i+1}(k,l)=\left\{\begin{array}[]{ll}1,&\text{if }A_{i+1}(k,l)<\tau_{i}(k),\\
0,&\text{otherwise},\end{array}\right. 	
	
(4)	





	
 A_{i+1}(k,l)=\max_{1\leq j\leq H\times W}S_{i}\big(j,(k-1)W+l\big), 	
	
(5)	





	
 \tau_{i}(k)=\text{Quantile}\left(A_{i+1}(k,:),\beta_{i}\right), 	
	
(6)	


where  A_{i+1}  is the attention scores map of  F_{i+1}^{\mathrm{grd}} , and  (k-1)W+l  denotes the flattened spatial index corresponding to position  (k,l) .  \tau_{i}(k)  is the row-wise quantile threshold of the attention scores, and  \beta_{i}\in[\beta_{\min},\beta_{\max}]  denotes the adaptive feature selection ratio for the  i -th pair of adjacent ground images. The selection ratio  \beta_{i}  is adaptively determined from the attention-score distribution. Accordingly, the lowest-scoring features in each row are selected to suppress redundant content.




The generated attention mask  M_{i+1}  is a binary matrix, whose one-valued elements indicate regions with relatively low cross-image correlation, which are potentially non-overlapping areas in the feature map  F_{i+1}^{\mathrm{grd}} . Then, the attention mask  M_{i+1}\in\{0,1\}^{H\times W}  is broadcast to  M^{\prime}_{i+1}\in\{0,1\}^{C_{1}\times H\times W}  by replicating it  C_{1}  times along the channel dimension, which is used to extract the selected local features:




	
 \hat{F}_{i+1}^{\mathrm{grd}}=F_{i+1}^{\mathrm{grd}}\odot M^{\prime}_{i+1}, 	
	
(7)	


where  \odot  denotes point-wise multiplication, and  \hat{F}_{i+1}^{\mathrm{grd}}  is the masked feature map.






IV-B3 Step 3: Global Feature Map Reconstruction



First, we reshape  \hat{F}_{i+1}^{\mathrm{grd}}  to select its geographic-related features and adjust its spatial dimension. Since the adaptive selection ratio  \beta_{i}  may vary across
  - rev_ev_3d3dda956f8c5c4d0e5cd35c · wrk_c85c693594508b4612476196 · parsed_f78130ce33860ad6bd1b0b7f [24000, 32000):  adjacent image pairs, a fixed output width  W_{\max}=\lceil\beta_{\max}W\rceil  is adopted to ensure consistent feature dimensions:




	
 F_{i+1}^{s}=\text{Padding}\left(\text{Reshape}\left(\hat{F}_{i+1}^{\mathrm{grd}}\right),{W_{\max}}\right), 	
	
(8)	


where the Reshape operation compacts the selected features in each row according to their original spatial order, and the Padding operation fills the remaining positions with zeros to maintain a fixed output width. Specifically, approximately  \lceil\beta_{i}W\rceil  features are retained per row, while the output feature map has a fixed dimension  F_{i+1}^{s}\in\mathbb{R}^{C_{1}\times H\times W_{\max}} . This process preserves the relative spatial order of the selected features and constructs a compact representation for subsequent descriptor aggregation.




By repeating the above operations on subsequent images in the sequence,  K-1  feature maps  F_{i+1}^{s} ,  i\in\{1,\ldots,K-1\} , are obtained. Finally, a global feature map  F_{\mathrm{global}}^{\mathrm{grd}}\in\mathbb{R}^{C_{1}\times H\times[W+(K-1)W_{\max}]}  is reconstructed as follows:




	
 F_{\mathrm{global}}^{\mathrm{grd}}=F_{1}^{\mathrm{grd}}\|F_{2}^{s}\|\cdots\|F_{K}^{s}, 	
	
(9)	


where  \|  denotes width-wise concatenation.




In summary, the SCF module adaptively fuses sequential local feature into a global feature map through attention-guided spatial feature selection, thus preserving spatial layout and eliminating redundant content. Unlike generic feature fusion, SCF is specifically designed for the redundancy and spatial layout challenges in cross-view image sequence geo-localization. As no additional learnable parameters are introduced, it can also control computational cost.






 Refer to caption 
(a) 


 Refer to caption 
(b) 



Fig. 5: The main processing of the spatial feature aggregation module (SFA). (a) shows the workflow of SFA module. (b) shows the detailed structure of the Transformer Encoder in (a).






IV-C Spatial Feature Aggregation Module (SFA)



Feature aggregation modules [22, 23, 24] are commonly used to enhance spatial and semantic consistency between matched ground-satellite features. Following recent works [19, 33, 34], we adopt DeiT [35] as the Spatial Feature Aggregation Module (SFA), since its class and distillation tokens can aggregate local features and capture positional-semantic correlations to produce discriminative global descriptors.




The specific processing of the SFA module is illustrated in Fig. 5. The input feature map is first decomposed into  N  unit-scale (1×1) patches. These patches are then fed into a linear projection layer to generate the corresponding patch tokens  t_{i}\in\mathbb{R}^{C_{2}},i\in[1,N] , where  C_{2}  is the channel dimension of each token. Then, the distillation token  t_{\mathrm{dis}}  and the class token  t_{\mathrm{cls}}  are inserted into patch tokens, where  t_{\mathrm{dis}}  serves as an auxiliary learnable aggregation token to provide complementary discriminative information and  t_{\mathrm{cls}}  is used to collect global contextual information from all patch tokens. These tokens are augmented with a learnable positional encoding  E_{\mathrm{pos}}\in\mathbb{R}^{C_{2}\times(N+2)} :




	
 X_{0}=[t_{\mathrm{dis}},t_{\mathrm{cls}},t_{1},t_{2},\cdots,t_{N}]+E_{\mathrm{pos}}, 	
	
(10)	


where  X_{0}  is the input of the Transformer Encoder. The positional encoding  E_{\mathrm{pos}}  corresponds to the positions in the reconstructed global feature map, rather than the original coordinates of the unmasked feature map. Therefore, it can model the relative and global spatial order of the compact sequence-level representation. Finally, the global feature descriptor  d_{\mathrm{global}}  is generated as follows:




	
 X_{l}=T(X_{0})=[d_{\mathrm{dis}},d_{\mathrm{cls}},d_{1},d_{2},\cdots,d_{N}], 	
	
(11)	





	
 d_{\mathrm{global}}=\operatorname{LP}(d_{\mathrm{dis}})+\operatorname{LP}(d_{\mathrm{cls}}), 	
	
(12)	


where  T  represents the  l -layer Transformer Encoder,  X_{l}  is the output of the  l -layer Transformer Encoder,  \operatorname{LP}  represents linear projection,  d_{i}\in\mathbb{R}^{C_{2}},i\in[1,N]  are the output of patch tokens.
Notably, when the input is the global ground feature map  F^{\mathrm{grd}}_{\mathrm{global}} ,  d_{\mathrm{global}}  corresponds to the ground descriptor  d^{\mathrm{grd}} . When the input is the satellite feature map  F^{\mathrm{sat}} ,  d_{\mathrm{global}}  corresponds to the satellite descriptor  d^{\mathrm{sat}} .
Relying on the powerful multi-head attention mechanism of DeiT, the distillation token  d_{\mathrm{dis}}  and the class token  d_{\mathrm{cls}}  can effectively integrate the global contexts of each token, thus keeping the spatial layout information.




In summary, the SFA module is adopted as a descriptor aggregation component to encode the reconstructed global feature map. It can capture the spatial layout of scenery objects in ground images and aggregate semantically discriminative global feature descriptors, thus significantly enhancing cross-view image geo-localization robustness.






 Refer to caption 
(a) 


 Refer to caption 
(b) 


 Refer to caption 
(c) 



Fig. 6: Visualization of some hard negative samples in the SeqGeo dataset, which are easily confused. (a) shows one image within the ground image sequence. (b) shows the matched satellite image. (c) shows the unmatched satellite image. The left ground image and the right satellite image are a pair of difficult samples. Each image is labeled with the GPS coordinates of the capture location.

 Refer to caption 
Fig. 7: The mixed distance metric optimization strategy for the samples within a batch. The samples matrix represents the relationship between the samples within a batch, where the elements on the diagonal are positive samples, while the others are negative samples.  M  refers to the feature distance matrix  D  minus the GPS distance matrix  G .




IV-D Geo-InfoNCE Loss Function



Cross-view image geo-localization aims to pull matched ground-satellite pairs closer in the feature space while pushing unmatched pairs apart. The InfoNCE loss[36] has been widely adopted in contrastive representation learning and cross-view geo-localization tasks [37, 38]. It can be formulated as:




	
 \mathcal{L}_{\mathrm{InfoNCE}}=-\log\frac{\exp\left((1-D_{i,i})/\tau\right)}{\sum_{j=1}^{B}\exp\left((1-D_{i,j})/\tau\right)}, 	
	
(13)	





	
 D_{i,j}=1/2\left\lVert\mathbf{q}_{i}-\mathbf{k}_{j}\right\rVert_{2}=1-\mathbf{q}_{i}\cdot\mathbf{k}_{j}, 	
	
(14)	


where  \left\lVert\mathbf{q}_{i}-\mathbf{k}_{j}\right\rVert_{2}  denotes the L2 distance between the  i -th query image’s feature vector  \mathbf{q}_{i}  and the  j -th reference image’s feature vector  \mathbf{k}_{j} ,  i,j\in[1,B] ,  B  is the batch size, and  \tau  is a learnable temperature parameter. Although InfoNCE effectively optimizes feature-space similarity, it does not explicitly consider the geographic distance between samples. Therefore, visually similar but geographically distant satellite images may be treated as hard negative samples and interfere with model optimization, as shown in Fig. 6. Existing works have introduced geographic constraints into the loss function [39, 40, 41], but they are usually formulated as an additional matching constraint and may still provide insufficient penalties for visually similar but geographically distant hard negatives.




To address this issue, we propose a Geo-InfoNCE loss function  \mathcal{L}_{\mathrm{Geo}} , which integrates feature distance and geographic distance into a unified mixed-space metric:




	
 \mathcal{L}_{\mathrm{Geo}}=-\log\frac{\exp\left((1-\overline{D}_{i,i})/\tau\right)}{\sum_{j=1}^{B}\exp\left((1-\overline{D}_{i,j})/\tau\right)}, 	
	
(15)	





	
 \overline{D}_{i,j}=D_{i,j}-\lambda_{g}\cdot\mathrm{Norm}(G_{i,j}), 	
	
(16)	





	
 G_{i,j}=\sqrt{\left(\mathrm{lon}_{i}-\mathrm{lon}_{j}\right)^{2}+\left(\mathrm{lat}_
  - rev_ev_3ae72974a0c155dec0f1e71f · wrk_c85c693594508b4612476196 · parsed_f78130ce33860ad6bd1b0b7f [32000, 40000): {i}-\mathrm{lat}_{j}\right)^{2}}, 	
	
(17)	


where  \overline{D}_{i,j}  denotes the mixed distance between the  i -th query feature and the  j -th reference feature.  D_{i,j}  represents the feature distance between the corresponding feature representations.  G_{i,j}  denotes the GPS distance between the center points of the satellite images corresponding to the  i -th and  j -th samples within a batch.  \lambda_{g}  is a scaling coefficient that controls the contribution of geographic distance in the mixed-space metric.  \mathrm{Norm}(\cdot)  denotes a batch-wise normalization operation applied to the geographic distance matrix. Therefore, Geo-InfoNCE serves as a task-oriented mixed-space metric for contrastive optimization, where  D_{i,j}  measures the discrepancy between the learned visual representations, while  G_{i,j}  provides complementary geographic information to suppress visually similar but geographically inconsistent negative pairs.




It should be noted that  D ,  G , and  \overline{D}  are all  B\times B  matrices, whose elements are scalar terms rather than high-dimensional vectors. Empirically, the feature distance  D  and the geographic distance  G  in city-scale datasets exhibit comparable numerical magnitudes and remain within the same order of magnitude. Therefore, this lightweight batch-wise normalization is sufficient to stabilize their numerical scales without introducing additional learnable parameters or a more complex mapping function. The scaling coefficient  \lambda_{g}  is further introduced to adjust the relative contribution of geographic distance, and its effectiveness is verified by an ablation study. Since the samples are captured from the same city, the distance deviation caused by the Earth’s curvature has negligible influence on the loss optimization. Therefore, we calculate the GPS distance using the L2 distance through latitude and longitude.




Generally, Geo-InfoNCE loss  \mathcal{L}_{\mathrm{Geo}}  integrates feature space and geographic space through a mixed-space alignment mechanism, as demonstrated in Fig. 7. It can prevent the model from the interference caused by hard negative samples, thus better guiding the optimization of the model parameters.








V Experiment



V-A Cross-View Image Sequence Datasets



The experiments were performed on SeqGeo and CrossRoad-66K datasets, which are introduced as follows.




V-A1 SeqGeo Dataset



SeqGeo dataset[20] is a large-scale cross-view image sequence dataset collected in Vermont, USA, comprising 38,863 ground image sequences and 38,863 satellite images. This dataset was split into a training set with 31,091 image pairs and a testing set with 7,772 image pairs. The ground images in this dataset were collected on approximately 500  km  of urban and suburban roads, with around 70% from suburban areas and 30% from urban areas. Each ground image sequence contains 7 images, with 8 meters between the capture coordinates of adjacent images, and the FoV (field-of-view) of each ground image is approximately 120∘.




TABLE II: Comparison between the proposed CrossRoad-66K dataset and existing cross-view image datasets.



Datasets	
CVACT[42]	
CVUSA[43]	
VIGOR[44]	
SeqGeo[20]	
CrossRoad-66K	


Satellite Images	
44,416	
44,416	
90,618	
38,863	
21,320	


Ground Images	
44,416	
44,416	
105,214	
118,549	
66,384	


Ground Images per Satellite Image	
1	
1	
5	
7	
6	


Seamless Sampling	
 \times 	
 \times 	
 \checkmark 	
 \checkmark 	
 \checkmark 	


Sequential Ground Images	
 \times 	
 \times 	
 \times 	
 \checkmark 	
 \checkmark 	


Full Panorama	
 \checkmark 	
 \checkmark 	
 \checkmark 	
 \times 	
 \times 	


Ground Image Center Orientation	
North	
North	
North	
Random	
Random	


Coverage	
Urban, Suburban	
Urban, Suburban	
Suburban	
Urban, Suburban	
Urban, Suburban	






TABLE III: Hyperparameter tuning for the quantile threshold  \beta .



 \beta 	
SeqGeo	
CrossRoad-66K	


R@1	
R@5	
R@1%	
R@1	
R@5	
R@1%	


8.3%	
15.89%	
34.61%	
74.15%	
4.57%	
13.02%	
38.30%	


16.7%	
21.53%	
41.46%	
79.04%	
5.25%	
15.75%	
42.82%	


25%	
21.34%	
41.69%	
78.44%	
4.99%	
14.81%	
41.76%	


33.3%	
19.97%	
38.45%	
76.37%	
4.61%	
14.24%	
41.38%	


Adap.	
23.53%	
44.30%	
80.77%	
6.20%	
16.83%	
43.94%	








V-A2 CrossRoad-66K Dataset



We establish a new cross-view image sequence dataset CrossRoad-66K to evaluate the performance of the proposed method in challenging scenarios. It is an urban-dominant dataset that contains more complex scenarios such as road structures, denser buildings, and diverse variations. The specific establishment process of the CrossRoad-66K dataset is as follows.




Ground Image Sampling: Real driving video data was collected on approximately 400  km  of roads in Ziyang City, Sichuan Province, China, combined with the corresponding GPS coordinates. Then these driving videos were segmented into frames as ground images, with a size of 2560 × 1180 and a FoV of approximately  {140}^{\circ} . The total number of ground images is 66,384, and the distance between the capture coordinates of adjacent images is 8 meters. Similar to the SeqGeo dataset, every 6 successive ground images are grouped into a ground image sequence.
Due to the consecutive sampling strategy of the satellite images in the CrossRoad-66K dataset, there are overlapping areas between adjacent satellite images, which results in some ground images being covered by two or three satellite images. Therefore, the total number of ground images is not six times of the satellite images.




Satellite Image Sampling: Since each ground image sequence contains 6 images, the average GPS coordinate of all ground images in a ground image sequence was calculated as the central coordinate. The satellite image at the central coordinate of each ground image sequence was then downloaded from Bing Maps. In order to cover all the capture coordinates of the images in each ground image sequence, the satellite images are 300 × 300 pixels in size and have a spatial resolution of 0.298  \mathrm{m/pixel} .




The CrossRoad-66K dataset was split into a training set containing 17,056 image pairs and a testing set containing 4,264 image pairs. The training and testing sets were collected from different regions. The differences between the CrossRoad-66K dataset and existing cross-view image datasets are shown in Table II.








V-B Implementation Details and Evaluation Metrics



Implementation Details: ASML was implemented in PyTorch and deployed on two NVIDIA RTX 3090 GPUs (24GB). ConvNeXtV2-F pre-trained on ImageNet-1k was utilized as the backbone. DeiT-S pre-trained on ImageNet-21k was utilized as the SFA module, which was the same as TransGeo[33]. The number of layers  l  in DeiT-S was set to 12 while the patch size was set to 1. Each experiment was trained for 200 epochs with a batch size of 64 using the AdamW optimizer with an initial learning rate of 0.0001, and the weight decay coefficient was set to 0.03. The ground image size and the satellite image size were set to 192 × 384 and 320 × 320, respectively. The scaling coefficient  \lambda_{g}  of Geo-InfoNCE Loss is set to 0.75. To ensure the fairness of experiments, all the experimental results used for comparison are obtained from their papers or evaluated using their public code.




TABLE IV: Comparison with existing methods. boldfaced texts denote the best results and underlined texts denote the suboptimal results.



Methods	
SeqGeo	
CrossRoad-66K	


R@1	
R@5	
R@10	
R@1%	
R@1	
R@5	
R@10	
R@1%	


SeqGeo[20]	
2.07%	
8.12%	
13.16%	
40.10%	
1.86%	
7.69%	
13.56%	
35.65%	


GeoDTR+[45]	
2.52%	
7.29%	
11.69%	
36.85%	
1.29%	
3.89%	
6.32%	
17.93%	


GeoDTR[46]	
3.20%	
9.03%	
14.08%	
39.98%	
3.15%	
9.14%	
14.18%	
27.33%	


GAReT[19]	
3.34%	
11.19%	
17.18%	
44.39%	
4.10%	
14.24%	
21.46%	
40.48%	


L2LTR[47]	
3.78%	
12.00%	
18.21%	
47.59%	
2.53%	
9.71%	
15.74%	
23.15%	


TransGeo[33]	
9.38%	
22.43%	
29.81%	
57.41%	
2.37%	
9.85%	
15.62%	
34.47%	


Sample4Geo[37]	
20.16%	
39.63
  - rev_ev_520bc337f44555afd0988cce · wrk_c85c693594508b4612476196 · parsed_f78130ce33860ad6bd1b0b7f [40000, 48000): %	
49.38%	
75.24%	
2.35%	
7.34%	
11.37%	
23.57%	


FlexGeo[31]	
3.51%	
14.22%	
20.77%	
48.53%	
3.82%	
14.17%	
21.15%	
41.41%	


ASML (Ours)	
23.53%	
44.30%	
53.23%	
80.77%	
6.20%	
16.83%	
24.40%	
43.94%	






The feature selection ratio  \beta_{i}  in SCF controls the proportion of low-correlation features retained from each ground image. A small  \beta_{i}  may discard informative geographic features, whereas a large  \beta_{i}  may introduce redundant content. To accommodate varying overlap characteristics across image sequences, we adaptively determine  \beta_{i}  from the attention-score distribution, with  \beta_{\min}=8.3\%  and  \beta_{\max}=33.3\% . We further compare the adaptive strategy (Adap.) with different fixed selection ratios, as reported in Table III. The adaptive strategy consistently outperforms all evaluated fixed ratios across the retrieval metrics on both SeqGeo and CrossRoad-66K, demonstrating the effectiveness of dynamically adjusting the feature selection budget according to cross-image correlations.



 Refer to caption 
Fig. 8: Visualization comparison of attention maps between the baseline method and ASML. (a) shows the satellite images, (b) presents the attention maps generated by the baseline method[33], and (c) shows the attention maps produced by the proposed ASML. Compared with the baseline, ASML generates more concentrated responses on geographically discriminative regions while suppressing redundant regions, demonstrating its effectiveness in selecting informative features for cross-view matching.


Evaluation Metrics. We adopt the recall rate at top- k  (R@ k ) and the recall rate at 1% (R@1%) to measure the retrieval accuracy. Given a query ground image sequence, R@ k  and R@1% represent the probability of the correct satellite image ranking within the top- k  and top-1% retrieval results, respectively. In the experiments, we evaluate the performance of all methods using the following four evaluation metrics: R@1, R@5, R@10, and R@1%.






 Refer to caption 
(a) Ground Images


 Refer to caption 
(b) Ground-Truth


 Refer to caption 
(c) Top-3 Results from ASML


 Refer to caption 
(d) Top-3 Results from Sample4Geo [37]


 Refer to caption 
(e) Top-3 Results from GAReT [19]



Fig. 9: Qualitative comparison of ASML and other methods. (a) shows the first images of the query ground image sequences. (b) shows the ground-truth results. (c) shows the Top-3 satellite images returned from ASML. (d) shows the Top-3 satellite images returned from Sample4Geo. (e) shows the Top-3 satellite images returned from GAReT. The first and second rows show the geo-localization results of dense-building areas, the third and fourth rows show the results of sparse-building areas, and the last row shows the results of overpass-intersection areas. The satellite images marked with green boxes denote the ground-truth results, which provide a common reference for all compared methods. The images marked with red boxes represent incorrect retrieval results. The first and fourth rows are samples from the CrossRoad-66K dataset, while the rest are samples from the SeqGeo.




V-C Comparing ASML with State-of-the-art Methods



V-C1 Quantitative Performance Comparisons



The performance of the proposed ASML and several advanced methods was tested on the SeqGeo and CrossRoad-66K datasets. For single-image methods[47, 33, 37, 46, 45] , we adapted them to the sequence setting by concatenating each ground image feature. For sequence-based methods, we followed their original sequence processing strategy. Table IV shows the R@1, R@5, R@10, and R@1% of these methods on the two datasets. On the SeqGeo dataset, ASML outperforms the suboptimal method Sample4Geo [37] with 3.37%, 4.67%, 3.85%, and 5.53% at R@1-R@1%, respectively. On the more challenging CrossRoad-66K dataset, ASML outperforms the suboptimal methods with 2.10%, 2.59%, 2.94%, and 2.53% at R@1-R@1%. It demonstrates that explicit geographic feature selection and redundant information removal are important for image sequence geo-localization. It can also be observed that there is a significant gap in the recall rates across the two datasets, indicating that the complex scenario of the CrossRoad-66K dataset is a real challenge for geo-localization.






V-C2 Attention Map Analysis



As shown in Fig. 8, the baseline method tends to assign attention responses to broad visual regions, including redundant areas that are less beneficial for cross-view localization. In contrast, the proposed ASML produces more focused attention distributions on geographically informative structures, such as distinctive building layouts and road configurations. This difference originates from the Sequential Content Fusion (SCF) module, which explicitly models the correlation between adjacent ground images and suppresses redundant overlapping information before feature aggregation.






V-C3 Geo-Localization Results Visualization



The geo-localization results obtained from ASML and other methods are visualized in Fig. 9. It shows several geo-localization results in three typical scenarios: dense-building areas, sparse-building areas, and overpass-intersection areas.




Geo-Localization Results in Dense-Building Areas: The first and second rows of Fig. 9 show the geo-localization results in dense-building areas. For the given ground images, ASML can match the target satellite image accurately, while Sample4Geo fails to do so. This is because the images captured in dense-building areas contain more scenery objects, whose spatial layout is relatively complex. The proposed ASML not only eliminates redundant content, but also keeps spatial layout information. In contrast, when Sample4Geo is used for image sequence geo-localization, the redundant content among the ground images cannot be removed. Therefore, it will cause repeated appearance of certain scenery features and the loss of spatial layout information, thus adversely affecting geo-localization performance.




Geo-Localization Results in Sparse-Building Areas: The third and fourth rows of Fig. 9 show the geo-localization results in sparse-building areas. For these given images, ASML also achieves better geo-localization performance than Sample4Geo. This is because the images captured in sparse-building areas contain fewer scenery objects, whose spatial layout is relatively simple, resulting in more hard negative samples in sparse-building areas. Therefore, the Geo-InfoNCE loss function can guide ASML to better distinguish these hard negative samples during training. Consequently, ASML exhibits great geo-localization performance even in sparse-building areas.




Geo-Localization Results in Overpass-Intersection Areas: The last row of Fig. 9 shows the geo-localization result in overpass-intersection area. For the given ground image, neither ASML nor Sample4Geo is able to geo-localize the correct satellite image. Occlusions at overpasses and intersections can cause certain scene elements to be visible in ground images but absent from satellite imagery. It would introduce interference to the geo-localization task.




TABLE V: Ablation study of each component on SeqGeo and CrossRoad-66K datasets.



Ablations	
SeqGeo	
CrossRoad-66K	
	


Fusion	
Aggregation	
Position Encoding	
Loss Function	
R@1	
R@5	
R@10	
R@1%	
R@1	
R@5	
R@10	
R@1%	


Concat	
SFA	
Compact	
Geo-InfoNCE	
3.95%	
12.46%	
19.29%	
50.86%	
2.24%	
7.27%	
11.94%	
29.35%	


Random Mask	
SFA	
Sparse	
Geo-InfoNCE	
20.61%	
40.33%	
49.21%	
76.52%	
5.01%	
14.28%	
21.12%	
39.42%	


SCF	
GAP	
Compact	
Geo-InfoNCE	
3.55%	
12.18%	
18.54%	
50.08%	
3.11%	
10.90%	
16.97%	
38.89%	


SCF	
ViT-S	
Compact	
Geo-InfoNCE	
12.24%	
29.08%	
38.79%	
72.30%	
3.18%	
11.13%	
16.81%	
37.52%	


SCF	
SFA	
Compact	
Soft-Margin Triplet	
13.58%	
29.80%	
38.17%	
70.37%	
1.69%	
5.56%	
9.79%	
25.40%	


SCF	
SFA	
Compact	
InfoNCE	
17.70%	
35.76%	
44.32%	
73.39%	
2.99%	
10.29%	
16.43%	
34.68%	


SCF	
SFA	
Sparse	
Geo-InfoNCE	
20.89%	
41.30
  - rev_ev_db5cb26944743777ece2c2df · wrk_2fc5afcb26eaa100031c8499 · abs_27a35c3951ceec5d48d1943b [0, 1518): As climate change intensifies, floods are becoming more frequent and destructive, making accurate flood understanding an urgent priority. However, existing vision-language models perform poorly on flood-related tasks, suffering from attentional bias and inaccurate descriptions of flood magnitude. To bridge this gap, we construct the first large-scale remote sensing flood multi-modal benchmark that supports language-level flood understanding and pixel-level flood segmentation. The benchmark contains 131,200 flood image patches and corresponding 443,100 textual descriptions for flood severity and evolution. Based on this benchmark, we propose FloodVLM-Pix, a language-guided pixel-level flood understanding model that includes a flood prior module and a multi-temporal flood pixel decoder to achieve accurate flood understanding. The flood prior module automatically distills sub-region flood spatial priors and inputs priors into FloodVLM-Pix, solving the attentional bias problem in flood language understanding. The flood pixel decoder introduces a novel general-specific feature fusion mechanism to address performance degradation caused by interference (e.g., clouds or mountain shadows) during flood segmentation. Experiments on FloodVL-Pix demonstrate that FloodVLM-Pix improves both flood description quality and pixel-level flood segmentation performance compared with state-of-the-art VLMs and flood segmentation models. Our code and data will be released at https://github.com/Haomiaoyanmeng/FloodPix.
  - rev_ev_64786af4d60f880cdcbaf13a · wrk_dcfb64b286208ea4013d3ded · abs_8e9e4ab730fa36162d69dc9d [0, 1740): Existing methods mainly rely on convolutional aggregation or attention-based spatial-spectral interaction. However, conventional feature-domain attention does not explicitly characterize variation patterns along spatial-token and learned latent-channel coordinates, while spatially shared local operators lack the flexibility to adapt neighborhood aggregation to heterogeneous structures. To address these limitations, we propose a Frequency-Structure Complementary Modeling Network (FSCM-Net), which couples frequency-aware dependency learning with structure-adaptive local refinement. Specifically, a Spatial-Spectral Frequency Calibration Attention (SSFCA) module constructs spatial-token affinities from Fourier-interacted query-key representations and builds latent-channel affinities after input-conditioned frequency filtering along learned channel coordinates. The latent-channel response is then calibrated by a learned shared gain and combined with the spatial-token response. Complementarily, a Structure-Coherent Dynamic Feature Fusion (SC-DFF) module combines regularized structure-tensor cues from MSI features with context-modulated HSI detail representations to generate channel- and position-dependent aggregation kernels. This design makes local HSI refinement responsive to smooth regions, edges, and textures while maintaining spectral fidelity. The two modules are progressively integrated within a multiscale encoder-decoder to coordinate representation-level interaction and structure-adaptive reconstruction. Experiments on two simulated benchmarks and one real remote-sensing dataset demonstrate favorable performance against representative fusion methods in spatial detail reconstruction and spectral preservation.
  - rev_ev_6ad764a755e9d5be7ed48a30 · wrk_945c0b3a8682d0597ab404cc · abs_67693d9671611abd9f501234 [0, 1836): Blurred vehicle contours and low contrast limit detection performance in infrared remote sensing imagery, while existing fusion methods may introduce polarization noise and fail to integrate complementary information effectively. To address these limitations, we propose a Mamba-based infrared polarimetric remote sensing image fusion model. Infrared polarization information reflects surface material properties and geometry, providing complementary information to infrared intensity. The proposed method first combines long-wave infrared total intensity S0 and the degree of linear polarization (DoLP), using a physics-inspired polarization-response proxy and spatial structural continuity to extract guidance features. It then employs bidirectional state space scanning along horizontal, vertical, and both diagonal orientations to enable cross-modal feature fusion across the entire image. Prior-guided multi-window structural similarity, reconstruction constraints, and a relative lower-bound loss for polarization saliency are jointly introduced to suppress noise while preserving global background structures and target polarization features. In addition, we construct AIR-LWIR-Pol, a dataset of 1,901 accurately registered image pairs acquired using an airborne division-of-aperture long-wave infrared polarimetric imaging system, and evaluate downstream vehicle detection using YOLO11. The experimental results show that the proposed method outperforms the comparison methods on four fusion metrics, including entropy and structural similarity. Vehicle detection mAP50 and mAP50-95 reach 55.0% and 29.4%. These results demonstrate the effectiveness of combining physical priors with state space modeling for long-wave infrared polarization image fusion and support its use for target detection in complex remote sensing scenes.

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-1：比较证据不足，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：比较证据不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_883cf8899fae9d03cc85b62b: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 1 次、失败 1 次、未执行 0 项、部分成功 2 次。存在检索执行失败；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 4 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- NP-1 恢复停止：An explicit execution budget denial prevents automatic continuation.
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

- card_883cf8899fae9d03cc85b62b：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet：[https://arxiv.org/pdf/2508.06191](https://arxiv.org/pdf/2508.06191)
- Tabular Deep Learning vs Classical Machine Learning for Urban Land Cover Classification：[https://arxiv.org/pdf/2609.19010](https://arxiv.org/pdf/2609.19010)
- GRU-Net: Gaussian Attention Aided Dense Skip Connection Based MultiResUNet for Breast Histopathology Image Segmentation：[https://arxiv.org/pdf/2406.08604](https://arxiv.org/pdf/2406.08604)
- SAR2Agri: Learning SAR Intensity Representations for Agricultural Monitoring：[https://arxiv.org/pdf/2608.11142](https://arxiv.org/pdf/2608.11142)
- P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation：[https://arxiv.org/pdf/2405.20443](https://arxiv.org/pdf/2405.20443)
- When Less Is More: A Controlled Benchmark of Lightweight CNNs for Satellite Land-Cover Segmentation on DeepGlobe：[https://arxiv.org/pdf/2607.23024](https://arxiv.org/pdf/2607.23024)
- SCUNet++: Swin-UNet and CNN Bottleneck Hybrid Architecture with Multi-Fusion Dense Skip Connection for Pulmonary Embolism CT Image Segmentation：[https://arxiv.org/pdf/2312.14705](https://arxiv.org/pdf/2312.14705)
- Scalable Bayesian Spatial Mixture Modelling for Remote Sensing Image Segmentation：[https://arxiv.org/pdf/2606.29448](https://arxiv.org/pdf/2606.29448)
- MQCODet: Modality Quality-Guided Collaborative Optimization for UAV-Based RGB-T Tiny Pedestrian Detection：[https://arxiv.org/pdf/2611.28850](https://arxiv.org/pdf/2611.28850)
- Centerline-Guided Multi-Class Road Surface Segmentation：[https://arxiv.org/pdf/2611.28544](https://arxiv.org/pdf/2611.28544)
- Attention-Guided Sequence Feature Fusion and Mixed-Space Metric Learning for Cross-View Image Sequence Geo-Localization：[https://arxiv.org/pdf/2611.12051](https://arxiv.org/pdf/2611.12051)
- Frequency-Structure Complementary Modeling for Hyperspectral Image Fusion：[https://arxiv.org/pdf/2611.10413](https://arxiv.org/pdf/2611.10413)
- Shared-Pattern Collaborative Network for Multi-Source Remote Sensing Data Classification：[https://arxiv.org/pdf/2611.03069](https://arxiv.org/pdf/2611.03069)
- PolMamba: Long-wave Infrared Polarimetric Remote Sensing Image Fusion for Vehicle Detection：[https://arxiv.org/pdf/2610.27018](https://arxiv.org/pdf/2610.27018)
- Spectral-Aware Proposal Enhancement for Diffusion-Based Multispectral UAV Multi-Object Tracking：[https://arxiv.org/pdf/2610.24642](https://arxiv.org/pdf/2610.24642)
- FloodVLM-Pix: Language-Guided Pixel-Level Flood Understanding：[https://arxiv.org/pdf/2610.23377](https://arxiv.org/pdf/2610.23377)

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
