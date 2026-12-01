# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | 基于深度学习的四川盆地丘陵区县域耕地遥感识别研究0 引 言基于深度学习的四川盆地丘陵区县域耕地遥感识别研究 |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T08:06:17+00:00 |
| 材料所属时间 | 2026-11-30T07:45:06+00:00 至 2026-11-30T08:06:17+00:00 |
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

- 采用密集跳跃连接改进UNet++，在解码器子网络中聚合不同层次的信息，以提升丘陵区耕地识别效果。
- 将光谱特征与地形特征融合构建遥感影像用于耕地提取，通过信息互补改善识别效果。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s15-r1-01 |
| 输入来源 | mineru |
| 页数 | 12 |
| 参考文献数量 | 0 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 采用密集跳跃连接改进UNet++，在解码器子网络中聚合不同层次的信息，以提升丘陵区耕地识别效果。 | UNet++ is improved with dense skip connections to aggregate information from different levels in the decoder subnetwork, enhancing cropland identification in hilly areas. |
| NP-2 | 将光谱特征与地形特征融合构建遥感影像用于耕地提取，通过信息互补改善识别效果。 | Spectral and terrain features are fused to construct imagery for cropland extraction, using complementary information to improve identification. |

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
  - `(all:"UNet++" OR all:"nested U-Net") AND (all:"cropland mapping" OR all:"cropland identification")`（arxiv；零命中）
  - `(all:"dense skip connections" OR all:"nested skip connections") AND (all:"decoder feature fusion" OR all:"multi-scale feature aggregation")`（arxiv；零命中）
  - `(all:"multi-scale feature fusion" OR all:"multi-level feature fusion") AND (all:"cropland mapping" OR all:"hilly terrain")`（arxiv；零命中）
  - `all:"remote sensing semantic segmentation" AND (all:"nested skip connections" OR all:"dense skip connections" OR all:"nested U-Net")`（arxiv；零命中）
  - `all:"encoder decoder network" AND (all:"decoder feature fusion" OR all:"multi-level feature aggregation" OR all:"cross-scale feature fusion")`（arxiv；有命中）
  - `all:"remote sensing land cover segmentation" AND (all:"multi-scale feature fusion" OR all:"feature pyramid network" OR all:"attention-based feature fusion")`（arxiv；零命中）
  - `(all:"nested U-Net" OR all:"nested skip connections" OR all:"dense skip connections") AND (all:"semantic segmentation" OR all:"land cover classification" OR all:"remote sensing")`（arxiv；部分成功）
  - `(all:"feature pyramid network" OR all:"multi-scale feature fusion" OR all:"multi-level feature fusion") AND (all:"semantic segmentation" OR all:"remote sensing")`（arxiv；部分成功）
  - `(all:"multi-scale context" OR all:"context aggregation" OR all:"multi-resolution features") AND (all:"land cover classification" OR all:"crop mapping" OR all:"hilly terrain")`（arxiv；零命中）
- **NP-2**
  - `(all:"cropland mapping" OR all:"cropland extraction") AND (all:"spectral features" OR all:"terrain features" OR all:"topographic features")`（arxiv；零命中）
  - `(all:"feature fusion" OR all:"data fusion") AND (all:"spectral data" OR all:"terrain attributes" OR all:"topographic variables")`（arxiv；有命中）
  - `(all:"crop classification" OR all:"cropland mapping") AND (all:"complementary information" OR all:"multi-source data")`（arxiv；零命中）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-1 | T-R2-COUNT-1 | research_gap | 2 | 因该查新点最终有效证据为0，低于所需的1项，需补足至少1项有效证据。调研方向为遥感语义分割及编码器—解码器网络中密集跳跃连接、解码器跨层信息聚合的结构与应用；需要能够核实相关网络连接方式、特征融合位置及其对耕地或丘陵地物识别作用的文献证据。与已执行的英文检索不同，本任务不重复局限于UNet++与耕地识别的组合、密集跳跃连接与解码器融合的原有组合，或多尺度融合与丘陵场景的组合，而扩展到更广泛的遥感分割方法及其网络结构研究。 |
| NP-1 | T-R2-QUERY-1 | replan_query | 2 | 因既有英文检索在 arXiv 上成功执行但零候选，需调整检索概念层次与研究范围；不再局限于 UNet++/耕地制图的直接组合或原有密集跳跃连接、解码器融合与丘陵场景组合，而应考察语义分割网络中嵌套或密集跨层连接、解码阶段多层信息聚合等结构机制，并扩展至遥感地物分类等相邻应用。需要获得可核验的相关研究及其网络连接方式、特征聚合位置和应用任务等证据，以判断其与本查新点所述机制的可比性；零候选仅反映此前查询未发现候选，不代表相关工作不存在。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |

### 5.5 元数据核验来源

arxiv、Crossref、DataCite、DOI.org

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 2 轮检索计划，生成 18 张原始证据卡；Validator 通过 17 张，报告采用 16 张，拒绝 1 张。

### 6.2 相关文献

### card_f2fa1895ebb09b442e383303 · Band Prompting Aided SAR and Multi-Spectral Data Fusion Framework for Local Climate Zone Classification

- 查新点：NP-2
- 主要贡献：提出用于局地气候区分类的BP-LCZ框架，通过按物理特性分组SAR与多光谱波段，并以波段组文本提示引导图像特征与文本语义对齐、增强融合特征；另提出多变量监督矩阵训练策略以缓解正负样本混淆。
- 相关性：0.78
- 置信度：0.98
- 来源：
  - Band Prompting Aided SAR and Multi-Spectral Data Fusion Framework for Local Climate Zone Classification：https://arxiv.org/pdf/2412.18235
    - 引文：In summary, this paper proposed a band prompting aied SAR and multi-spectral data fusion framework for LCZ classification, namely BP-LCZ, which consists of two main contributions, i.e., BGP strategy and MSM based training strategy. Specifically, BP-LCZ first utilizes BGP strategy to guide the model in learning the physical attributes of different bands and semantics of various categories inherent in SAR and multi-spectral data to augment the fused feature. Then, MSM based training strategy is introduced to complete the supervised information, thus enhancing LCZ classification performance.
    - 位置：artifact parsed_320ec9d2db66b850c3a7c26a chars:5867-6462
  - Band Prompting Aided SAR and Multi-Spectral Data Fusion Framework for Local Climate Zone Classification：https://arxiv.org/pdf/2412.18235
    - 引文：After acquiring the image features for each band group, our approach concatenates them for feature fusion and feeds them into the classifier  {\bf\mathcal{D}} . The fused feature  {\bf I}  is obtained as follows:
    - 位置：artifact parsed_320ec9d2db66b850c3a7c26a chars:12973-13185
  - Band Prompting Aided SAR and Multi-Spectral Data Fusion Framework for Local Climate Zone Classification：https://arxiv.org/pdf/2412.18235
    - 引文：Recently, several studies [5, 6, 7, 8] make efforts to fuse the multimodal remote sensing data, e.g., SAR and multi-spectral, to enhance LCZ classification performance by exploiting their complementary information [9].<br>Among them, both [5] and [7] employ band grouping techniques to facilitate the fusion of multimodal features.<br>However, the lack of effective guidance in these approaches prevents the adequately capture of the distinct physical properties of each modality, limiting the ultimate classification performance.<br>Interestingly, recent studies in visual representation, such as [10] and [11], can address a similar problem of limited visual feature.<br>These methods, which introduce text data with visual data, have shown promising results in visual recognition and classification tasks.
    - 位置：artifact parsed_320ec9d2db66b850c3a7c26a chars:2820-3616

### card_701d200f7073f6d8ac5b8132 · Spectral Image Data Fusion for Multisource Data Augmentation

- 查新点：NP-2
- 主要贡献：提出光谱影像数据融合方法，通过插值使不同来源的光谱数据相互兼容，以扩大可用于机器学习训练或应用的数据来源，并评估插值结果及其对语义分割模型训练的影响。
- 相关性：0.48
- 置信度：0.97
- 来源：
  - Spectral Image Data Fusion for Multisource Data Augmentation：10.1080/22797254.2025.2492295
    - 引文：Multispectral and hyperspectral images are increasingly popular in different research fields, such as remote sensing, astronomical imaging, or precision agriculture. However, the amount of free data available to perform machine learning tasks is relatively small. Moreover, artificial intelligence models developed in the area of spectral imaging require input images with a fixed spectral signature, expecting the data to have the same number of spectral bands or the same spectral resolution. This requirement significantly reduces the number of usable sources that can be used for a given model. The scope of this study is to introduce a methodology for spectral image data fusion, in order to allow machine learning models to be trained and/or used on data from a larger number of sources, thus
    - 位置：artifact abs_a61216c51e82fdc6f83bb8ba chars:0-798
  - Spectral Image Data Fusion for Multisource Data Augmentation：10.1080/22797254.2025.2492295
    - 引文：providing better generalization. For this purpose, we propose different interpolation techniques, in order to make multisource spectral data compatible with each other. The interpolation outcomes are evaluated through various approaches. This includes direct assessments using surface plots and metrics such as a Custom Mean Squared Error (CMSE) and the Normalized Difference Vegetation Index (NDVI). Additionally, indirect evaluation is done by estimating their impact on machine learning model training, particularly for semantic segmentation.
    - 位置：artifact abs_a61216c51e82fdc6f83bb8ba chars:799-1344

### card_923e6cadad227bff57a50bf9 · Mineral segmentation using electron microscope images and spectral sampling through multimodal graph neural networks

- 查新点：NP-2
- 主要贡献：提出基于图神经网络的多模态数据融合方法，将扫描电子显微镜的背散射电子图像与点位能量色散 X 射线光谱测量结合，用于矿物相分割；少量稀疏光谱数据即可支持准确分割。
- 相关性：0.72
- 置信度：0.99
- 来源：
  - Mineral segmentation using electron microscope images and spectral sampling through multimodal graph neural networks：10.1016/j.patrec.2025.04.012
    - 引文：We propose a novel Graph Neural Network-based method for segmentation based on data fusion of multimodal Scanning Electron Microscope (SEM) images. In most cases, Backscattered Electron (BSE) images obtained using SEM do not contain sufficient information for mineral segmentation. Therefore, imaging is often complemented with point-wise Energy-Dispersive X-ray Spectroscopy (EDS) spectral measurements that provide highly accurate information about the chemical composition but that are time-consuming to acquire. This motivates the use of sparse spectral data in conjunction with BSE images for mineral segmentation. The unstructured nature of the spectral data makes most traditional image fusion techniques unsuitable for BSE-EDS fusion. We propose using graph neural networks to fuse the two
    - 位置：artifact abs_309dacc183ecab41774f8d00 chars:0-797
  - Mineral segmentation using electron microscope images and spectral sampling through multimodal graph neural networks：10.1016/j.patrec.2025.04.012
    - 引文：modalities and segment the mineral phases simultaneously. Our results demonstrate that providing EDS data for as few as 1% of BSE pixels produces accurate segmentation, enabling rapid analysis of mineral samples. The proposed data fusion pipeline is versatile and can be adapted to other domains that involve image data and point-wise measurements.
    - 位置：artifact abs_309dacc183ecab41774f8d00 chars:798-1146

### card_7106149b9620f420c0c33554 · Fusing Global Diagnostic Signals and Spectral Data for Electron and Ion Temperature Profile Prediction on EAST via Attention-based Neural Networks

- 查新点：NP-2
- 主要贡献：提出面向 EAST 的多模态融合注意力神经网络，联合全局宏观诊断信号与光谱数据，同时预测离子温度和电子温度的径向分布，并支持缺少光谱诊断的运行场景。
- 相关性：0.42
- 置信度：0.98
- 来源：
  - Fusing Global Diagnostic Signals and Spectral Data for Electron and Ion Temperature Profile Prediction on EAST via Attention-based Neural Networks：https://arxiv.org/pdf/2610.00243
    - 引文：joint Ti/Te modeling and failing under missing spectral measurements. In this work, we propose a multi-modal (i.e., global macroscopic diagnostic signals and spectral data) fusion attention neural network for simultaneous reconstruction of Ti/Te profiles on EAST. It leverages an adaptive attention module to weight global diagnostic features and suppress noise interference, employs convolutional layers to extract deep spectral representations, and utilizes multi-head self-attention to facilitate cross-modal feature interaction. Two separate prediction heads are constructed to output full radial distributions of Ti and Te. This work builds the first EAST-oriented joint Ti/Te prediction model compatible with operating scenarios without spectral diagnostics. Hierarchical attention mechanisms
    - 位置：artifact abs_d7f6a8fdb6ff141cff05d3e3 chars:797-1595
  - Fusing Global Diagnostic Signals and Spectral Data for Electron and Ion Temperature Profile Prediction on EAST via Attention-based Neural Networks：https://arxiv.org/pdf/2610.00243
    - 引文：Ion temperature Ti and electron temperature Te are fundamental kinetic parameters for evaluating tokamak plasma confinement, turbulent transport and magnetohydrodynamic stability. Reliable prediction of their spatiotemporal profiles is essential for long-pulse steady-state operation on the Experimental Advanced Superconducting Tokamak (EAST). However, existing EAST diagnostic systems have obvious measurement limitations, including narrow applicable conditions of charge exchange recombination spectroscopy and severe signal degradation of edge temperature diagnostics during long discharges. Classical physics-based transport codes suffer from high computational cost and error accumulation, while existing data-driven models only separately predict Ti or Te relying on spectral data, lacking
    - 位置：artifact abs_d7f6a8fdb6ff141cff05d3e3 chars:0-796
  - Fusing Global Diagnostic Signals and Spectral Data for Electron and Ion Temperature Profile Prediction on EAST via Attention-based Neural Networks：https://arxiv.org/pdf/2610.00243
    - 引文：excavate nonlinear multi-modal correlations to realize high-performance dual-temperature profile prediction. The source code of this paper is available on https://github.com/Event-AHU/OpenFusion/tree/main/TiTe_Prediction
    - 位置：artifact abs_d7f6a8fdb6ff141cff05d3e3 chars:1596-1816

### card_c1b7880315c17de167396946 · SpecZoo: An AI-Powered Platform for Spectral Analysis and Visualization in Science and Education

- 查新点：NP-2
- 主要贡献：提出面向天文光谱可视化与分析的 AI 平台 SpecZoo，集成交互式可视化、自动光谱分类、物理参数测量、光谱标注及多波段/多模态数据融合等功能。
- 相关性：0.20
- 置信度：0.99
- 来源：
  - SpecZoo: An AI-Powered Platform for Spectral Analysis and Visualization in Science and Education：10.3390/universe12030064
    - 引文：Astronomical spectra, which encode rich astrophysical and chemical information, are fundamental to understanding celestial objects and universal laws. The advent of large-scale spectroscopic surveys, generating tens of millions of spectra, presents significant challenges for efficient data processing and analysis. To address these challenges, we develop an AI-powered platform (named ``SpecZoo'') for spectral visualization and analysis. This platform integrates modern information technology and machine learning to lower the barrier to spectral data utilization and enhance research efficiency. Its core functionalities include interactive visualization, automated spectral classification, physical parameter measurement, spectral annotation, and multi-band/multi-modal data fusion, all
    - 位置：artifact abs_8cf7139b8369eba6bdefe281 chars:0-790
  - SpecZoo: An AI-Powered Platform for Spectral Analysis and Visualization in Science and Education：10.3390/universe12030064
    - 引文：supported by flexible user and data management systems. It has become an essential tool for the National Astronomical Data Center, directly supporting spectral data processing and research for major projects including LAMOST, SDSS, DESI, and so on. Furthermore, the platform demonstrates strong potential for science-education integration, providing a novel resource for cultivating talent in astronomy and data science.
    - 位置：artifact abs_8cf7139b8369eba6bdefe281 chars:791-1211

### card_c0cd2dabc6bd628fd0295e19 · FSP-Diff: Full-Spectrum Prior-Enhanced DualDomain Latent Diffusion for Ultra-Low-Dose Spectral CT Reconstruction

- 查新点：NP-2
- 主要贡献：提出 FSP-Diff，一种用于超低剂量光谱 CT 重建的全光谱先验增强双域潜在扩散框架，结合图像重建与投影域去噪结果、全光谱先验及潜在空间扩散，以改善重建质量和计算效率。
- 相关性：0.35
- 置信度：0.99
- 来源：
  - FSP-Diff: Full-Spectrum Prior-Enhanced DualDomain Latent Diffusion for Ultra-Low-Dose Spectral CT Reconstruction：https://arxiv.org/pdf/2602.07979
    - 引文：Spectral computed tomography (CT) with photon-counting detectors holds immense potential for material discrimination and tissue characterization. However, under ultra-low-dose conditions, the sharply degraded signal-to-noise ratio (SNR) in energy-specific projections poses a significant challenge, leading to severe artifacts and loss of structural details in reconstructed images. To address this, we propose FSP-Diff, a full-spectrum prior-enhanced dual-domain latent diffusion framework for ultra-low-dose spectral CT reconstruction. Our framework integrates three core strategies: 1) Complementary Feature Construction: We integrate direct image reconstructions with projection-domain denoised results. While the former preserves latent textural nuances amidst heavy noise, the latter provides
    - 位置：artifact abs_bd2d114150fbdfad54a1b4f7 chars:0-798
  - FSP-Diff: Full-Spectrum Prior-Enhanced DualDomain Latent Diffusion for Ultra-Low-Dose Spectral CT Reconstruction：https://arxiv.org/pdf/2602.07979
    - 引文：a stable structural scaffold to balance detail fidelity and noise suppression. 2) Full-Spectrum Prior Integration: By fusing multi-energy projections into a high-SNR full-spectrum image, we establish a unified structural reference that guides the reconstruction across all energy bins. 3) Efficient Latent Diffusion Synthesis: To alleviate the high computational burden of high-dimensional spectral data, multi-path features are embedded into a compact latent space. This allows the diffusion process to facilitate interactive feature fusion in a lower-dimensional manifold, achieving accelerated reconstruction while maintaining fine-grained detail restoration. Extensive experiments on simulated and real-world datasets demonstrate that FSP-Diff significantly outperforms state-of-the-art methods
    - 位置：artifact abs_bd2d114150fbdfad54a1b4f7 chars:799-1597

### card_86d121ad5d4d674e0dd0f9d4 · UXNet: Searching Multi-level Feature Aggregation for 3D Medical Image Segmentation

- 查新点：NP-1
- 主要贡献：提出用于3D医学图像分割的UXNet神经架构搜索框架，联合搜索编码器—解码器网络中的多尺度特征聚合策略与逐层算子，以自动确定特征连接和融合方式。
- 相关性：0.91
- 置信度：0.98
- 来源：
  - UXNet: Searching Multi-level Feature Aggregation for 3D Medical Image Segmentation：https://arxiv.org/pdf/2009.07501
    - 引文：The main contributions of this paper are three folds.<br>(1) We present a novel architecture searching setting: searching for the optimal multi-level feature aggregation strategy to fuse the feature maps in UNet-like architecture for 3D medical image analysis.<br>(2) A novel UXNet searching scheme is proposed by leveraging block-wise operation searching, as well as scale-wise aggregation searching in a uniform framework.<br>(3) Extensive experiments demonstrate that UXNet outperforms existing state-of-the-art results on most challenging semantic segmentation benchmarks on the 3D Medical Segmentation Decathlon (MSD) challenge [16]. UXNet’s computational complexity is cheap, such that the best-performing network can be searched less than 1.5 days on two TitanXP GPUs.
    - 位置：artifact parsed_c5eb1c2b80726ac5f812a23d chars:6970-7736
  - UXNet: Searching Multi-level Feature Aggregation for 3D Medical Image Segmentation：https://arxiv.org/pdf/2009.07501
    - 引文：We propose MSSA to learn to connect/disconnect the information propagation pathways.<br>As illustrated in Fig. 3, we search aggregations over multiple stages.<br>At each stage, all levels of feature maps have searchable connections (see the feature aggregation module in Fig. 3(b)) with feature maps at the next stage.<br>To compute the feature map  N_{i,j}  at the  i^{th}  stage of the  j^{th}  level, we use searchable connections to combine the multi-scale information as:
    - 位置：artifact parsed_c5eb1c2b80726ac5f812a23d chars:11780-12247
  - UXNet: Searching Multi-level Feature Aggregation for 3D Medical Image Segmentation：https://arxiv.org/pdf/2009.07501
    - 引文：where the weight  \beta  is learnable weight of each searchable connection, we use  \sigma  function to map it to  [0,1] , which is used to measure the importance of the propagated feature, and more larger score means the corresponding connection is more important.<br>The  i=0  indicates the aggregations are occurred in the encoder network, and  L  represents the number of candidate features in last stage.<br>The  T  means a series of transformation to align feature maps with different level, we use a sum operator to aggregate all input features. Fig. 1 shows that our multi-scale search space is able to cover existing human-designed networks for medical segmentation.
    - 位置：artifact parsed_c5eb1c2b80726ac5f812a23d chars:12441-13110

### card_55b46831b7fab617c2073cbd · ELKPPNet: An Edge-aware Neural Network with Large Kernel Pyramid Pooling for Learning Discriminative Features in Semantic Segmentation

- 查新点：NP-1
- 主要贡献：提出用于语义分割的 ELKPPNet，结合平衡式编码器—解码器、多层特征聚合、大核金字塔池化模块及边缘感知损失，以提取多尺度上下文并细化分割边界。
- 相关性：0.88
- 置信度：0.97
- 来源：
  - ELKPPNet: An Edge-aware Neural Network with Large Kernel Pyramid Pooling for Learning Discriminative Features in Semantic Segmentation：https://arxiv.org/pdf/1906.11428
    - 引文：information stored<br>in the low-level encoder feature maps. In order to recover accurate object structures, the decoder part<br>upsamples the output of the LKPP module with the multi-level encoder features delivered by the transfer<br>layers, which reduces the semantic and resolution gaps in the multi-level feature aggregation and adds<br>long-range contextual information into the decoding path. Such a framework with transfer layers helps<br>keep a balance between semantic information extraction and geometric structure protection, and is thus<br>called the balanced encoder-decoder architecture. At the end of the decoding, the semantic segmentationmap separately goes through a softmax activation and a sigmoid function for probability prediction. The<br>softmax probability map is used to form the standard
    - 位置：artifact parsed_8e6a474e6d3ff5a7890022af chars:19488-20282
  - ELKPPNet: An Edge-aware Neural Network with Large Kernel Pyramid Pooling for Learning Discriminative Features in Semantic Segmentation：https://arxiv.org/pdf/1906.11428
    - 引文：important issue that should be noted: the<br>semantic and resolution gaps between layers. Theoretically, straight concatenation (as in U-Net) may fail<br>to finely fuse the features from the layers at several levels in the decoder, and may propagate unnecessary<br>semantic information to the lower layers. Such a characteristic may even introduce information confusion<br>into the whole network, and impede low-level feature learning in the bottom layers during training.<br>Focusing on this issue, the balanced encoder-decoder employs a simple 1×1 convolution as the transfer<br>layer in each skip pathway, to narrow the semantic and resolution gaps. Unlike the complex well-<br>designed skip pathways in models such as U-Net++ and RefineNet, the transfer layer acts more like a<br>buffer zone. In backpropagation,
    - 位置：artifact parsed_8e6a474e6d3ff5a7890022af chars:21577-22369
  - ELKPPNet: An Edge-aware Neural Network with Large Kernel Pyramid Pooling for Learning Discriminative Features in Semantic Segmentation：https://arxiv.org/pdf/1906.11428
    - 引文：The proposed LKPP module is a SPP module based on HADC. In the proposed method, LKPP<br>includes three HADC blocks to detect objects at different scales, and fuses local and long-range<br>features. The two-layer convolution in an HADC block can be arranged in two ways for semantic<br>segmentation in different situations—in cascade fashion or parallel fashion—as illustrated in Fig. 4.                                     Concatenation                                               Pixel-wise Addition<br>                                                                           Two-layer pair
    - 位置：artifact parsed_8e6a474e6d3ff5a7890022af chars:29186-29769
  - ELKPPNet: An Edge-aware Neural Network with Large Kernel Pyramid Pooling for Learning Discriminative Features in Semantic Segmentation：https://arxiv.org/pdf/1906.11428
    - 引文：which may fill<br>the gap between two separate parts. In this part, we focus on directly refining the edge map of the<br>semantic segmentation results by a novel edge-aware cross-entropy loss (ECE loss) function.
    - 位置：artifact parsed_8e6a474e6d3ff5a7890022af chars:33623-33829

### card_38915fc02e6637490d44c25c · Multi-scale frequency separation network for image deblurring

- 查新点：NP-1
- 主要贡献：提出用于图像去模糊的多尺度频率分离网络 MSFS-Net，在编码器—解码器架构中引入频率分离模块以捕获多尺度低频和高频信息，并通过循环一致性策略、对比学习模块及跨尺度特征融合模块处理和融合不同尺度特征。
- 相关性：0.35
- 置信度：0.97
- 来源：
  - Multi-scale frequency separation network for image deblurring：https://arxiv.org/pdf/2206.00798
    - 引文：Image deblurring aims to restore the detailed texture information or structures from blurry images, which has become an indispensable step in many computer vision tasks. Although various methods have been proposed to deal with the image deblurring problem, most of them treated the blurry image as a whole and neglected the characteristics of different image frequencies. In this paper, we present a new method called multi-scale frequency separation network (MSFS-Net) for image deblurring. MSFS-Net introduces the frequency separation module (FSM) into an encoder-decoder network architecture to capture the low- and high-frequency information of image at multiple scales. Then, a cycle-consistency strategy and a contrastive learning module (CLM) are respectively designed to retain the
    - 位置：artifact abs_a2c0764268fdabd3e2f25a5e chars:0-789
  - Multi-scale frequency separation network for image deblurring：https://arxiv.org/pdf/2206.00798
    - 引文：low-frequency information and recover the high-frequency information during deblurring. At last, the features of different scales are fused by a cross-scale feature fusion module (CSFFM). Extensive experiments on benchmark datasets show that the proposed network achieves state-of-the-art performance.
    - 位置：artifact abs_a2c0764268fdabd3e2f25a5e chars:790-1091

### card_c7e4337d248dd321a5307b20 · UNet#: A UNet-like Redesigning Skip Connections for Medical Image Segmentation

- 查新点：NP-1
- 主要贡献：提出面向医学图像分割的UNet#，结合密集跳跃连接与全尺度跳跃连接，在解码器中聚合不同尺度特征；并加入深度监督以支持模型剪枝和层级特征学习，以及分类引导模块以减少假阳性。
- 相关性：0.91
- 置信度：0.98
- 来源：
  - UNet#: A UNet-like Redesigning Skip Connections for Medical Image Segmentation：https://arxiv.org/pdf/2205.11759
    - 引文：segmentation of tiny objects when the number of samples is small. This paper proposes a novel network structure combining dense skip connections and full-scale skip connections, named UNet-sharp (UNet#) for its shape similar to symbol #. The proposed UNet# can aggregate feature maps of different scales in the decoder sub-network and capture fine-grained details and coarse-grained semantics from the full scale, which benefits learning the exact location and accurately segmenting the boundary of organs or lesions. We perform deep supervision for model pruning to speed up testing and make it possible for the model to run on mobile devices; furthermore, designing two classification-guided modules to reduce false positives achieves more accurate segmentation results. Various experiments of
    - 位置：artifact parsed_07816519694ed02e1ee63609 chars:1559-2354
  - UNet#: A UNet-like Redesigning Skip Connections for Medical Image Segmentation：https://arxiv.org/pdf/2205.11759
    - 引文：Skip connections (Wu et al., 2020) play an influential role in improving the model’s performance in the deep neural network. It can connect the shallow layer with the deep layer to retain the low-level features, avoiding the model performance degradation when adding multiple layers. We redesign the skip connections in the proposed network, interconnecting the features of each level encoder extracted through a dense revolution block, besides intraconnecting the deep and shallow features via full-scale skip connections. Furthermore, we also perform intraconnection through full-scale skip connections for decoders at different levels. Compared with the state-of-the-art network models (UNet, UNet2+, UNet3+), this redesigned skip connection method has a stronger full-scale information
    - 位置：artifact parsed_07816519694ed02e1ee63609 chars:9563-10352

### card_d4ed4d5299d59551be6c3455 · P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation

- 查新点：NP-1
- 主要贡献：提出用于遥感语义分割的并行多尺度扩散模型P-MSDiff，在WNetFormer主干中加入并行分支以进行多尺度去噪与特征融合，并提出交叉桥线性注意力机制CBLA。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation：https://arxiv.org/pdf/2405.20443
    - 引文：1) A parallel multi-scale diffusion model with interconnected branches is proposed for denoising, which enhances dimension-specific feature integration.
    - 位置：artifact parsed_d1f17c361081da12145f706c chars:8639-8791
  - P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation：https://arxiv.org/pdf/2405.20443
    - 引文：2) A cross-bridge linear attention mechanism is proposed to dynamically improve the weight distribution of the multi-head attention mechanism.
    - 位置：artifact parsed_d1f17c361081da12145f706c chars:8796-8938
  - P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation：https://arxiv.org/pdf/2405.20443
    - 引文：The network model proposed, P-MSDiffNet, is illustrated in Figure 1. The framework is built upon the RNDiff model, with the incorporation of parallel multi-scale computational branches integrated into its backbone structure, WNetFormer. Subsequently, the linear self-attention mechanism in the transformer architecture is replaced with the plug-and-play Cross-Bridge Linear Attention (CBLA) module. Ultimately, a composite loss function is utilized to train the proposed framework.
    - 位置：artifact parsed_d1f17c361081da12145f706c chars:20227-20708

### card_e1db267d0748e8dad7cb3a5b · Difference-Driven Gating: Adaptive Feature Fusion for U-Net Decoder

- 查新点：NP-1
- 主要贡献：提出两种基于特征差异的门控方法：FDG利用全局与局部特征的绝对差异生成自适应门控图，EDG利用两路特征表征熵的有符号差异生成注意力权重；两者同时调制全局和局部特征，用于U-Net式结构中的多尺度特征融合。
- 相关性：0.88
- 置信度：0.97
- 来源：
  - Difference-Driven Gating: Adaptive Feature Fusion for U-Net Decoder：https://arxiv.org/pdf/2607.11096
    - 引文：The U-Net style models have been widely used in many applications. A critical step in these models is to reconstruct the lower-level features using a top-down decoder. This reconstruction requires precise fusion of high-level semantics and low-level details. Existing attention-based fusion methods typically derive attention weights from the top-down decoder features (global) alone or the correlation between the top-down decoder features and the bottom-up encoder features (local), then modulate the encoder features using these weights. In this work, we explore a different paradigm: deriving attention weights from the difference between the two feature streams. To this end, we propose two difference-based gating approaches: Feature-difference gating (FDG), which directly uses the absolute
    - 位置：artifact abs_a9506ffc0195bf6a43802512 chars:0-797
  - Difference-Driven Gating: Adaptive Feature Fusion for U-Net Decoder：https://arxiv.org/pdf/2607.11096
    - 引文：difference between global and local features to generate adaptive gating maps, and Entropy-difference gating (EDG), which measures the representational certainty of each stream via information entropy and uses their signed entropy difference to derive the attention weights. Both methods produce coupled gating maps that simultaneously modulate the global and local features. Experiments on different tasks including medical image segmentation, remote sensing image cloud removal and speech separation showed that both methods outperformed existing attention-based fusion methods, and EDG performed better. The results suggested a new paradigm for multi-scale feature fusion in the U-Net style structures.
    - 位置：artifact abs_a9506ffc0195bf6a43802512 chars:798-1503

### card_833c40bb240b2006e6cf20ac · CryoNet: A Deep Learning Framework for Multi-Modal Debris-Covered Glacier Mapping. A Case Study of the Poiqu Basin, Central Himalaya

- 查新点：NP-1
- 主要贡献：提出 CryoNet 多模态深度学习框架，结合多源遥感与地形数据、带嵌套跳跃连接和 scSE 注意力的编码器—解码器网络，用于冰川及冰碛覆盖冰川制图，并评估其跨区域迁移能力。
- 相关性：0.72
- 置信度：0.94
- 来源：
  - CryoNet: A Deep Learning Framework for Multi-Modal Debris-Covered Glacier Mapping. A Case Study of the Poiqu Basin, Central Himalaya：https://arxiv.org/pdf/2605.21527
    - 引文：Glaciers play a critical role as freshwater reserves and indicators of climate change, yet their automatic delineation, especially for debris-covered glaciers, remains challenging due to spectral similarity with surrounding terrain. This study introduces CryoNet, a deep learning framework that leverages a rich multi-modal dataset combining Sentinel-2 optical imagery, DEM-derived topographic variables, spectral indices, Principal Component Analysis (PCA), InSAR coherence and phase, tasseled-cap features, and GLCM texture to discriminate clean-ice glaciers, debris-covered glaciers, and glacial lakes. CryoNet is an encoder-decoder CNN with nested skip connections and spatial-channel Squeeze-and-Excitation (scSE) attention, built upon a ResNet101 encoder to capture hierarchical contextual and
    - 位置：artifact abs_9c5709b2a466fb9507513d07 chars:0-799
  - CryoNet: A Deep Learning Framework for Multi-Modal Debris-Covered Glacier Mapping. A Case Study of the Poiqu Basin, Central Himalaya：https://arxiv.org/pdf/2605.21527
    - 引文：spatial features. The study is conducted in the Poiqu Basin in the central Himalaya, and transferability is evaluated by applying the trained model to the Mont Blanc Massif in the Alps. We additionally analyse the importance of each data layer in improving glacier mapping performance. The proposed model achieves an overall IoU of 90.52%, mean Recall of 98.08%, and mean Precision of 92.26%. For debris-covered glaciers specifically, CryoNet obtains an IoU of 90.46%, a recall of 95.79%, and a precision of 94.21%. Across both per-class and overall metrics, CryoNet surpasses DeepLabV3+, SegFormer, and U-Net, taken as state-of-the-art (SOTA) references, demonstrating its effectiveness for robust glacier mapping in complex high-mountain environments.
    - 位置：artifact abs_9c5709b2a466fb9507513d07 chars:800-1553

### card_88828918b717d3901ac8a302 · DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction

- 查新点：NP-1
- 主要贡献：提出 DPNeXt，一种面向基于视觉基础模型的多任务稠密预测的轻量级多尺度特征融合解码器，并提出多任务边界引导策略，以改善任务间几何一致性。
- 相关性：0.76
- 置信度：0.96
- 来源：
  - DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction：https://arxiv.org/pdf/2607.16012
    - 引文：Multi-Task Learning (MTL) in robotics perception systems supports comprehensive 3D spatial scene understanding by integrating semantic segmentation and depth estimation. While Vision Foundation Models (VFMs) are increasingly adopted as robust feature encoders, existing decoding strategies present a critical bottleneck. To address this, we propose DPNeXt, a streamlined multi-scale feature fusion decoder and efficient alternative to the standard Dense Prediction Transformer (DPT). DPNeXt uses dual depthwise separable inverted bottlenecks to improve frozen VFM utilization through fusion-centric decoding and independent task modularization. To further mitigate negative inductive transfer between tasks, we introduce the Multi-Task Boundary Guidance (MTBG) strategy. Unlike prior boundary-aware
    - 位置：artifact abs_f898c34cc4a70a7bffed35b1 chars:0-798
  - DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction：https://arxiv.org/pdf/2607.16012
    - 引文：methods that add fusion modules or gating, MTBG applies symmetric boundary-focused supervision to encourage geometric consistency without extra annotation or inference cost. Experiments on Cityscapes show that DPNeXt-S outperforms prior state-of-the-art (SOTA) MTL models, while DPNeXt-B further improves the overall performance and achieves the best results among the compared methods. On NYUv2, DPNeXt-B also achieves the best semantic segmentation and depth estimation results among the compared methods while requiring substantially fewer trainable parameters than prior large-scale MTL models. Compared with the standard DPT, DPNeXt-S reduces trainable parameters by 78.6% and achieves the fastest inference speed among the compared models on resource-constrained laptop hardware. The source
    - 位置：artifact abs_f898c34cc4a70a7bffed35b1 chars:799-1595

### card_94c4f15a314af5c5190130e1 · Real-Time Semantic Segmentation with Optimized RetinaNet Architectures for Embedded Automotive Systems

- 查新点：NP-1
- 主要贡献：提出面向嵌入式汽车系统的 RetinaNet 衍生实时语义分割架构 Opt-RetinaSeg，通过轻量特征提取器、精简特征金字塔网络和紧凑分割头，并结合剪枝、量化与知识蒸馏优化部署效率。
- 相关性：0.68
- 置信度：0.91
- 来源：
  - Real-Time Semantic Segmentation with Optimized RetinaNet Architectures for Embedded Automotive Systems：https://arxiv.org/pdf/2607.22714
    - 引文：Real-time perception is a foundational requirement for advanced driver assistance systems (ADAS) and autonomous vehicles, yet embedded automotive platforms impose severe constraints on compute, memory, and power. This paper presents an optimized semantic segmentation architecture derived from the RetinaNet detection framework, adapted for dense pixel-wise prediction and tailored for deployment on resource-constrained embedded hardware. The proposed architecture, termed Opt-RetinaSeg, replaces the standard ResNet-50 backbone with a hybrid lightweight feature extractor, restructures the Feature Pyramid Network (FPN) to reduce redundant multi-scale computation, and introduces a compact segmentation head guided by focal-loss-inspired class balancing to address the severe foreground-background
    - 位置：artifact abs_8a009ad785fba1604cbb31d0 chars:0-799
  - Real-Time Semantic Segmentation with Optimized RetinaNet Architectures for Embedded Automotive Systems：https://arxiv.org/pdf/2607.22714
    - 引文：imbalance common in road scenes. We further apply a three-stage optimization pipeline consisting of structured channel pruning, post-training INT8 quantization, and knowledge distillation from a high-capacity teacher network. Evaluated on the Cityscapes and BDD100K datasets and deployed on an NVIDIA Jetson Xavier NX and a Qualcomm QCS610 automotive SoC, the proposed model achieves 73.9% mIoU at 70.4 FPS, representing a 7.4x inference speedup and a 4x reduction in model size relative to the ResNet-50 baseline, with less than 3% accuracy degradation. These results indicate that RetinaNet-derived architectures, when systematically optimized, are viable candidates for real-time semantic segmentation in embedded automotive perception pipelines
    - 位置：artifact abs_8a009ad785fba1604cbb31d0 chars:800-1548

### card_5605a61f092166c15e8d2440 · A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet

- 查新点：NP-1
- 主要贡献：提出用于胸腔积液 CT 图像语义分割的 DBIF-AUNet，采用密集嵌套跳跃连接，并结合双域特征解耦、分支交互注意力融合及嵌套深度监督等设计。
- 相关性：0.78
- 置信度：0.96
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

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 10 | 有证据 |
| NP-2 | 7 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 0 |
| NP-2 | T-1 | completed | 8 |
| NP-1 | T-R2-COUNT-1 | completed | 3 |
| NP-1 | T-R2-QUERY-1 | partial | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 19 | 19 | 37 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 18 |
| Validator 通过卡 | 17 |
| 最终 accepted 卡 | 17 |
| 拒绝记录 | 1 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_46da0ecbf24ab497313341f4 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | reviewed | not_novel | 剩余卡片中，UNet# 明确披露密集跳跃连接，并在解码器子网络聚合不同尺度特征，单篇文献已覆盖两项核心结构特征；DBIF-AUNet 也披露密集嵌套跳跃连接，但现有摘要不足以确认其解码器内的跨层聚合。其他文献分别支持或部分支持解码器多层特征聚合，或对密集连接仅有部分依据、未知或明确不符。因而，密集跳跃连接与解码器跨层聚合的组合并非未见于已有文献；但这些材料不能证明该组合提升丘陵区耕地识别效果，相关应用效果仍需目标论文自身证据支持。 | — | 0 | 25 |
| NP-2 | insufficient_evidence | — | 现有保留判断未能确认目标方案的关键特征。部分文献支持其他领域中光谱与其他数据的融合，或报告融合带来的效果，但融合对象并非地形特征，应用任务也不是耕地提取；其余材料对目标特征的关系为未知，不能据此认定存在差异。没有一篇已评审文献被确认披露“仅光谱”与“光谱加地形”两种影像方案用于耕地提取的完整组合，也没有证据足以判断该组合是否已由其他文献公开。因此目前无法可靠裁定该查新点的新颖性。 | budget_exhausted | 0 | 19 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_f2fa1895ebb09b442e383303 | completed | partially_usable | 已读材料可确认该文献将SAR与多光谱数据按波段组处理，提取各组图像特征后拼接用于局地气候区分类，并报告融合策略改善该任务表现；背景部分也提及利用SAR与多光谱的互补信息。材料未显示仅用光谱特征与融合光谱、地形特征的耕地提取方案，也未确认地形特征参与融合或与光谱特征互补。 |
| card_701d200f7073f6d8ac5b8132 | completed | partially_usable | 已读摘要及正文片段确认，该文提出以插值统一不同多光谱/高光谱数据的光谱波长与分辨率，并将处理后的数据用于语义分割；材料可用于比较其光谱数据预处理与多源光谱融合机制。已读内容未确认地形特征参与融合，也未确认耕地提取任务或光谱与地形信息互补机制，因此相关比较仍有限。 |
| card_923e6cadad227bff57a50bf9 | completed | partially_usable | 已读摘要及正文材料可确认该文提出并实验评估了将BSE图像与稀疏、点位EDS光谱数据构成联合图并用GAT融合，以改善矿物分割；还报告了仅用BSE的UNet基线及不同EDS比例下的结果。材料未涉及耕地提取、遥感光谱与地形特征，也未披露目标特征所述的两种耕地影像方案，因此只能用于多模态融合的一般机制比较，不能确认目标特征的具体方案。 |
| card_7106149b9620f420c0c33554 | completed | partially_usable | 已读摘要确认该文将全局宏观诊断信号与光谱数据输入多模态融合注意力网络，并以卷积提取光谱表示、通过多头自注意力进行跨模态交互，用于重建等离子体温度剖面。材料可支持对一般多源融合机制作有限比较；但未涉及遥感影像、地形特征、耕地提取，也未确认仅用光谱与融合输入的对照方案或信息互补效果。 |
| card_c1b7880315c17de167396946 | completed | partially_usable | 已读摘要确认 SpecZoo 面向天文光谱分析，并将多波段/多模态数据融合列为平台功能；这可用于有限比较其涉及光谱数据融合。摘要未说明融合对象包含地形特征、构建用于耕地提取的影像方案，或融合所实现的信息互补机制，因此这些具体关系仍无法由已读材料判断。 |
| card_c0cd2dabc6bd628fd0295e19 | completed | partially_usable | 已读摘要可用于有限比较：该文提出超低剂量光谱CT重建框架，结合直接图像重建与投影域去噪结果，并融合多能投影形成全光谱结构参考；但摘要未涉及耕地提取、地形特征或仅光谱与光谱—地形两种影像方案，不能据此确认这些机制在全文中的情况。 |
| card_86d121ad5d4d674e0dd0f9d4 | completed | partially_usable | 已读材料包括论文摘要、引言及方法部分，足以比较其多层特征聚合与跨阶段连接机制：UXNet通过可搜索连接融合不同层级特征，并明确提及编码器中的候选密集连接。但已读内容未确认解码器是否采用相同的跨层聚合机制；该文献面向3D医学图像分割，不能据此推及丘陵耕地识别效果。 |
| card_55b46831b7fab617c2073cbd | completed | usable | 已读材料包括摘要及网络结构相关正文，足以确认该文提出的平衡式编码器—解码器通过各跳跃路径中的1×1卷积传递层，将多层编码器特征送入解码器并进行聚合；正文还明确将其与U-Net++等复杂跳跃路径区分。材料可用于比较多层特征聚合机制，但该文所述结构并非密集跳跃连接。 |
| card_38915fc02e6637490d44c25c | completed | partially_usable | 已读摘要及方法正文可用于有限比较：文中明确说明 MSFS-Net 的 CSFFM 将编码器与解码器不同尺度的特征连接并融合，且在解码阶段传递不同上下文信息；但已读部分没有说明该网络采用密集跳跃连接。该材料支持比较跨尺度解码特征融合机制，不足以确认密集跳跃连接。 |
| card_c7e4337d248dd321a5307b20 | completed | usable | 已读摘要及方法部分可用于比较该文提出的跳跃连接结构：原文明确描述密集跳跃连接与全尺度跳跃连接的组合，并说明解码器不同层级之间的连接及多路特征拼接；其应用和实验对象为医学图像分割。已读材料足以确认密集连接机制及解码器多尺度特征聚合，但不能据此判断其在丘陵区耕地识别中的效果。 |
| card_d4ed4d5299d59551be6c3455 | completed | partially_usable | 已读摘要及正文片段可用于比较该文的并行多尺度分支、分支间特征融合及解码阶段结构。正文明确描述了不同尺度分支在上采样时与主干对应尺度特征拼接，并将分支解码段与主干解码段连接；但这些材料描述的是并行分支融合，未确认采用密集跳跃连接，也未充分说明在解码器中聚合不同层次编码信息的机制。因此可作有限结构比较，不能据此推及未读全文或丘陵耕地应用。 |
| card_e1db267d0748e8dad7cb3a5b | completed | partially_usable | 已读摘要说明该文提出FDG与EDG，以全局和局部特征之间的差异生成门控权重，并同时调制两路特征；也指出U-Net式解码器需要融合高层语义与低层细节。因此可用于比较解码阶段的特征融合机制，但摘要未说明采用密集跳跃连接，也未确认其连接拓扑是否在解码器子网络中聚合不同层次信息。 |
| card_833c40bb240b2006e6cf20ac | completed | partially_usable | 已读摘要确认 CryoNet 是采用嵌套跳跃连接的编码器—解码器 CNN，并用于冰川制图；这为比较其网络连接类型提供有限依据。但摘要未说明连接的具体拓扑，也未确认解码器中是否聚合不同层次的信息，因此不能据此确认密集连接机制或解码器内的跨层聚合方式。 |
| card_88828918b717d3901ac8a302 | completed | partially_usable | 已读摘要确认 DPNeXt 是用于语义分割与深度估计的多尺度特征融合解码器，并提及双深度可分离倒置瓶颈及融合式解码；摘要未说明密集跳跃连接，也未交代跨层特征在解码器中的具体聚合路径和条件，因此只能用于有限的解码器融合比较。 |
| card_94c4f15a314af5c5190130e1 | completed | partially_usable | 已读材料为该文摘要，能够确认其提出面向嵌入式汽车语义分割的 Opt-RetinaSeg，并重构特征金字塔网络以减少冗余多尺度计算；摘要未说明密集跳跃连接的具体结构，也未确认解码器子网络中跨层信息的抓取与聚合机制，因此只能用于有限的架构背景比较。 |
| card_5605a61f092166c15e8d2440 | completed | partially_usable | 已读摘要明确说明该文作者提出 DBIF-AUNet，并构建密集嵌套跳跃连接网络；因此可用于比较密集跳跃连接这一结构特征。摘要还提及多尺度特征互补及全局、局部和频带特征融合，但未说明这些融合是否发生在解码器子网络、如何连接不同层级，故不足以确认解码器跨层信息聚合机制。 |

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
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| — | NP-1；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-1；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |
| reviewer.model | NP-2；— | harness.budget_exhausted | Reviewer execution incomplete | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| harness.finalize | NP-1；T-R2-QUERY-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-1 | evidence.missing | research_gap | planned | T-R2-COUNT-1 | 当前有效证据为0，低于所需的1项，需补足至少1项能够支持或区分该查新点技术特征的有效证据。既有英文尝试已围绕UNet++与耕地识别、密集跳跃连接及多层特征融合开展检索，但未产生候选；本次应转向更广泛的遥感语义分割与编码器—解码器网络研究脉络，重点核实密集跳跃连接及解码器多层信息聚合的具体结构和应用证据，而非重复原有的耕地场景组合。 |
| 1 | NP-1 | coverage.no_match | replan_query | planned | T-R2-QUERY-1 | 初次检索在 arXiv 上围绕 UNet++ 与耕地制图、密集跳跃连接与解码器特征融合，以及多尺度特征融合与耕地/丘陵场景开展的查询均成功执行但未返回候选，因此这是检索覆盖范围未命中的问题，而非技术执行失败或已证明不存在相关研究。下一轮应改变概念层次与研究范围，从特定模型名称和耕地应用的直接组合扩展到语义分割网络中的嵌套/密集跨层连接及多层特征聚合机制，并纳入遥感地物分类等相邻应用，以寻找可比较该查新点结构机制的研究证据。 |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 不新颖

采用密集跳跃连接改进UNet++，在解码器子网络中聚合不同层次的信息，以提升丘陵区耕地识别效果。

**Reviewer 裁定：** 不新颖  
**裁定理由：** 剩余卡片中，UNet# 明确披露密集跳跃连接，并在解码器子网络聚合不同尺度特征，单篇文献已覆盖两项核心结构特征；DBIF-AUNet 也披露密集嵌套跳跃连接，但现有摘要不足以确认其解码器内的跨层聚合。其他文献分别支持或部分支持解码器多层特征聚合，或对密集连接仅有部分依据、未知或明确不符。因而，密集跳跃连接与解码器跨层聚合的组合并非未见于已有文献；但这些材料不能证明该组合提升丘陵区耕地识别效果，相关应用效果仍需目标论文自身证据支持。  
**置信度：** 0.88  
**报告摘要：** 已有分割网络研究涉及跨层特征聚合：UXNet探索编码器—解码器网络的多层特征连接，ELKPPNet在解码器中融合多层编码器特征，但其跳跃路径并非密集连接。更直接地，UNet#明确结合密集跳跃连接与全尺度跳跃连接，并在解码器子网络聚合不同尺度特征，与本查新点的两项核心结构特征相符；DBIF-AUNet也披露密集嵌套跳跃连接，但现有材料未确认其解码器内的跨层聚合。综合而言，密集跳跃连接与解码器跨层特征聚合的组合已有文献涉及，因此该结构组合不具新颖性；不过，相关文献的应用场景不同，不能据此证明其对丘陵区耕地识别的效果。  
**未完成原因：** —  
**高度相关 Work：**
  - wrk_429e0f0192861f69155e1393：已读材料包括论文摘要、引言及方法部分，足以比较其多层特征聚合与跨阶段连接机制：UXNet通过可搜索连接融合不同层级特征，并明确提及编码器中的候选密集连接。但已读内容未确认解码器是否采用相同的跨层聚合机制；该文献面向3D医学图像分割，不能据此推及丘陵耕地识别效果。
F1：方法部分明确称编码器也包含用于特征聚合的候选密集连接，并说明跨阶段各层特征可通过可搜索连接聚合；因此确认了网络中存在密集连接及其聚合用途，但连接是否构成目标特征所指的密集跳跃连接形式及其必要结构条件未完全确认。
F2：已读材料说明UXNet在编码器—解码器网络中搜索多层特征聚合，并具体指出编码器中的聚合连接；但未确认这些不同层级特征是否在解码器子网络中被抓取并聚合，故不足以判断该特征。 (cards: card_86d121ad5d4d674e0dd0f9d4)
  - wrk_1ada215c354c0ed0dfea08c0：已读材料包括摘要及网络结构相关正文，足以确认该文提出的平衡式编码器—解码器通过各跳跃路径中的1×1卷积传递层，将多层编码器特征送入解码器并进行聚合；正文还明确将其与U-Net++等复杂跳跃路径区分。材料可用于比较多层特征聚合机制，但该文所述结构并非密集跳跃连接。
F1：正文说明该文在各跳跃路径中采用简单的1×1卷积传递层，并明确将其与U-Net++等复杂设计的跳跃路径区分；因此该文自身采用的连接机制与密集跳跃连接不符。
F2：正文明确描述解码器利用传递层接入多层编码器特征，并通过这些特征进行多层特征聚合；这确认了解码器中的跨层信息聚合机制，但未说明其采用密集跳跃连接。 (cards: card_55b46831b7fab617c2073cbd)
  - wrk_0dc78096bac29c2750e870dc：已读摘要及方法正文可用于有限比较：文中明确说明 MSFS-Net 的 CSFFM 将编码器与解码器不同尺度的特征连接并融合，且在解码阶段传递不同上下文信息；但已读部分没有说明该网络采用密集跳跃连接。该材料支持比较跨尺度解码特征融合机制，不足以确认密集跳跃连接。
F1：已读方法正文描述 CSFFM 连接编码器和解码器的不同尺度特征，并以跨尺度融合传递上下文信息；但没有确认网络采用密集跳跃连接，故该特征关系仍无法判断。
F2：作者明确说明 CSFFM 在解码阶段连接并融合编码器、解码器的不同尺度特征，使不同上下文信息相互传递，确认了解码器中的跨尺度信息聚合；但材料未确认其聚合是否涵盖目标特征所要求的所有不同层次信息，故为部分披露。 (cards: card_38915fc02e6637490d44c25c)
  - wrk_0bdb270881abb0b6626de20f：已读摘要及方法部分可用于比较该文提出的跳跃连接结构：原文明确描述密集跳跃连接与全尺度跳跃连接的组合，并说明解码器不同层级之间的连接及多路特征拼接；其应用和实验对象为医学图像分割。已读材料足以确认密集连接机制及解码器多尺度特征聚合，但不能据此判断其在丘陵区耕地识别中的效果。
F1：方法部分说明该文重设计跳跃连接，并通过密集跳跃连接将同层不同节点的特征互连；节点计算还明确拼接多个特征图，确认其网络采用密集跳跃连接。该机制与此特征相符；其医学图像应用效果不能外推至其他场景。
F2：摘要直接称该网络在解码器子网络聚合不同尺度特征；方法部分进一步说明不同层级解码器间的全尺度连接，并以多路特征拼接计算解码节点，确认解码器中的跨层信息聚合机制。已读材料未涉及丘陵区耕地识别效果。 (cards: card_c7e4337d248dd321a5307b20)
  - wrk_7ee17111df84aa4a9782d695：已读摘要及正文片段可用于比较该文的并行多尺度分支、分支间特征融合及解码阶段结构。正文明确描述了不同尺度分支在上采样时与主干对应尺度特征拼接，并将分支解码段与主干解码段连接；但这些材料描述的是并行分支融合，未确认采用密集跳跃连接，也未充分说明在解码器中聚合不同层次编码信息的机制。因此可作有限结构比较，不能据此推及未读全文或丘陵耕地应用。
F1：已读摘要提到U-net-like架构包含dense skip connections，但仅将其作为背景并指出其可能带来的问题；本文方法部分实际描述的是并行多尺度分支及其融合，未确认该文自身采用密集跳跃连接的具体连接机制和必要条件，故不足以判断。
F2：正文确认并行分支在上采样时与主干对应尺度特征拼接，并称分支解码段与主干解码段连接；这说明存在解码阶段的跨分支融合，但未确认其聚合的是不同层次信息，也未说明目标特征所需的解码器内跨层抓取机制，故不足以判断。 (cards: card_d4ed4d5299d59551be6c3455)
  - wrk_cd89096dba8f7b468b5d00b7：已读摘要说明该文提出FDG与EDG，以全局和局部特征之间的差异生成门控权重，并同时调制两路特征；也指出U-Net式解码器需要融合高层语义与低层细节。因此可用于比较解码阶段的特征融合机制，但摘要未说明采用密集跳跃连接，也未确认其连接拓扑是否在解码器子网络中聚合不同层次信息。
F1：摘要描述的是依据全局与局部特征差异生成门控图并调制特征，未说明网络采用密集跳跃连接；现有材料不足以确认该连接机制，亦不能据此判定不符。
F2：摘要确认U-Net式自顶向下解码需融合高层语义与低层细节，并描述门控机制同时调制全局和局部特征，支持存在跨层级特征融合；但未交代这些特征是否在解码器子网络内按不同层次聚合及其具体连接方式，故仅能确认部分机制。 (cards: card_e1db267d0748e8dad7cb3a5b)
  - wrk_3d48b3fa42aa58c0af6e7e4c：已读摘要确认 CryoNet 是采用嵌套跳跃连接的编码器—解码器 CNN，并用于冰川制图；这为比较其网络连接类型提供有限依据。但摘要未说明连接的具体拓扑，也未确认解码器中是否聚合不同层次的信息，因此不能据此确认密集连接机制或解码器内的跨层聚合方式。
F1：摘要直接称 CryoNet 具有“nested skip connections”，确认了网络采用嵌套跳跃连接；但未交代连接是否达到密集连接所需的连接范围或具体拓扑，故只能确认部分机制。
F2：摘要提到编码器—解码器结构及捕获层次上下文和空间特征，但没有说明不同层次的信息是否在解码器子网络中被抓取并聚合；现有摘要不足以确认该机制及其位置。 (cards: card_833c40bb240b2006e6cf20ac)
  - wrk_5b6048467a1cdcedf3b0dbb9：已读摘要确认 DPNeXt 是用于语义分割与深度估计的多尺度特征融合解码器，并提及双深度可分离倒置瓶颈及融合式解码；摘要未说明密集跳跃连接，也未交代跨层特征在解码器中的具体聚合路径和条件，因此只能用于有限的解码器融合比较。
F1：摘要描述多尺度特征融合解码器及其瓶颈模块，但没有说明网络采用密集跳跃连接或给出相应连接机制，故无法确认该特征；已读材料也不足以判断其方法归属。
F2：摘要确认其采用多尺度特征融合解码器和融合式解码，但未说明是否从不同层次提取信息、这些信息如何在解码器子网络中聚合，故关键机制仍无法确认；已读材料不足以判断具体方法归属。 (cards: card_88828918b717d3901ac8a302)
  - wrk_6685de55899ae28eded0cc63：已读材料为该文摘要，能够确认其提出面向嵌入式汽车语义分割的 Opt-RetinaSeg，并重构特征金字塔网络以减少冗余多尺度计算；摘要未说明密集跳跃连接的具体结构，也未确认解码器子网络中跨层信息的抓取与聚合机制，因此只能用于有限的架构背景比较。
F1：摘要说明该文重构FPN以减少冗余多尺度计算，但没有说明网络是否采用密集跳跃连接或其连接方式；因此无法确认该特征，摘要也不足以推断全文不存在该机制。
F2：摘要提及FPN的多尺度计算处理，但未说明特征是否在解码器子网络中抓取并聚合，也未交代跨层信息融合的位置与机制；故无法判断该特征。 (cards: card_94c4f15a314af5c5190130e1)
  - wrk_04b62ec014785d42cc78ee55：已读摘要明确说明该文作者提出 DBIF-AUNet，并构建密集嵌套跳跃连接网络；因此可用于比较密集跳跃连接这一结构特征。摘要还提及多尺度特征互补及全局、局部和频带特征融合，但未说明这些融合是否发生在解码器子网络、如何连接不同层级，故不足以确认解码器跨层信息聚合机制。
F1：摘要直接称作者构建了“densely nested skip-connection network”，明确披露其网络采用密集嵌套跳跃连接；具体连接拓扑细节未在摘要中展开。
F2：摘要提到多尺度特征互补以及全局、局部和频带特征融合，但未说明这些机制位于解码器子网络，也未交代其如何聚合不同层级的信息，因此无法确认该特征。 (cards: card_5605a61f092166c15e8d2440)

**原文核验证据：**
  - rev_ev_6d441a0f2ebc839daf19bc14 · wrk_429e0f0192861f69155e1393 · parsed_c5eb1c2b80726ac5f812a23d [0, 8000): 
UXNet: Searching Multi-level Feature Aggregation for 3D Medical Image Segmentation



Yuanfeng Ji

Affiliation: The University of Hong Kong

Affiliation: SenseTime Research

  
Ruimao Zhang

Affiliation: SenseTime Research

  
Zhen Li

Affiliation: Shenzhen Research Institute of Big Data, The Chinese University of Hong Kong, Shenzhen, Guangdong, China


  
Jiamin Ren

Affiliation: SenseTime Research

  
Shaoting Zhang

Affiliation: SenseTime Research

  
Ping Luo
††thanks: Ping Luo is the corresponding author of this paper.
Affiliation: The University of Hong Kong



Abstract

    
Aggregating multi-level feature representation plays a critical role in achieving robust volumetric medical image segmentation, which is important for the auxiliary diagnosis and treatment.
Unlike the recent neural architecture search (NAS) methods that typically searched the optimal operators in each network layer,
but missed a good strategy to search for feature aggregations,
this paper proposes a novel NAS method for 3D medical image segmentation, named UXNet,
which searches both the scale-wise feature aggregation strategies as well as the block-wise operators in the encoder-decoder network.
UXNet has several appealing benefits.
(1) It significantly improves flexibility of the classical UNet architecture, which only aggregates feature representations of encoder and decoder in equivalent resolution.
(2) A continuous relaxation of UXNet is carefully designed, enabling its searching scheme performed in an efficient differentiable manner.
(3)
Extensive experiments demonstrate the effectiveness of UXNet compared with recent NAS methods for medical image segmentation.
The architecture discovered by UXNet outperforms existing state-of-the-art models in terms of Dice on several public 3D medical image segmentation benchmarks, especially for the boundary locations and tiny tissues.
The searching computational complexity of UXNet is cheap, enabling to search a network with best performance less than 1.5 days on two TitanXP GPUs.

  



1 Introduction



Volumetric medical image segmentation, which provides the detailed pixel-wise categorization of organ regions, is critical to a series of medical analysis, e.g., lung tumour detection [3, 10], gland disease classification [9, 19].
Recently, a family of deep models, including
fully convolutional networks (FCNs) [14] and 3D convolutions [17],
has been proposed to improve the segmentation accuracy,
by extracting the powerful feature representation of organ regions.
However, a lot of the progress of deep models come from the design of neural network architectures, which heavily relies on expert domain knowledge.




Inspired by the AutoML [2, 13], there has been significant interest in automatically searching the neural network architecture (NAS) through the given searching space.
The goal of NAS is to discover better neural network architectures with the higher performance, the fewer parameters, and even lower computation cost [2, 13].
For medical image segmentation, Weng et al.[18], Kim et al. [8], Bae et al. [1], Zhu et al. [23] explore to search the building blocks to construct UNet[15] structure in a gradient-based manner or reinforce learning methods.
Yu et al. [20] further develop a more effective search strategy to alliterative the huge memory-cost problems caused by the 3D task.
In the field of computer vision, Liu et al. [12] also search resolution sampling strategy, which is a operator configuration.
Despite the successes of these methods, the searching schemes mainly focus on searching the effective operators in different layers.
However, the huge variations in abnormalities’ size, shape, location in 3D medical images usually require information from multi-level feature representations for the robust and dense prediction (i.e. multi-level feature aggregations).




Figure 1: Comparisons of UXNet with previous methods. UXNet’s feature aggregation search space in (d) is more general than existing manual designs for medical image segmentation such as (a) UNet (Olaf et al. [15]), (b) Res/Dense-Unet (Li et al. [10], Yu et al. [19]), and (c) Deep Layer Aggregation (Zhou et al. [22]).


In literature, many previous studies have demonstrated that aggregation of multi-level features could address the issues of the huge variations in abnormalities for more accurate segmentation [6, 10, 11, 15, 22].
Intuitively, merging the high-level and low-level features extracted from different layers helps to enrich semantic representation and capture detailed information.
For example, the latest studies [6, 7, 10, 21] designed to propagate coarse semantic context information back to the shallow layers through top-down and lateral skip-connections, where different layers have various size of 3D receptive field capturing the multi-scale context.
More recently, Zhou et al. [22] exploit more effectively connected architectures via deeper aggregation strategy, which iteratively and hierarchically merges features across adjacent layers, yielding better performance.
However, all of the existing aggregation strategies under the preset are designed manually.
Specifically, they perform feature fusion among adjacent or all layers based on a fixed pattern, which may miss useful or involve useless information.




To address the above drawbacks, we advocate the idea that searching block-wise operators as well as scale-wise aggregations strategies are equally important for medical segmentation task,
and investigate a novel searching method, UXNet, for more general aggregation search space as shown in Fig. 1.
Concretely, during the searching process, UXNet allows each layer of the network to select optimum operation (e.g. traditional convolution or dilated convolution) with a proper receptive field to generate better feature representations.
As shown in Fig. 2, based on the extracted multi-level feature representations, a searching strategy for multi-level feature aggregation is further conducted to discover a more efficient fusion method (i.e. which levels of the feature representations are selected to be aggregated in a specific node) for precise segmentation.
Besides, the block-wise operators and scale-wise aggregations can be jointly searched in a differentiable manner through a continuous relaxation.
Thus, the overall optimization process of NAS can be automatically driven by the segmentation accuracy,
surpassing the methods of using a pre-fixed set of 3D receptive fields to construct the multi-scale context modelling.




Figure 2: An illustration of our multi-scale search architecture, including (a) all candidate
searchable connections (grey dashed arrows) are initially regarded as equal, (b) joint optimization of the architecture weights (i.e. operators and feature aggregations) and the network weights by solving a bi-level optimization, (c) pruning the learned network according to some preset rules, and (d) the final searching result.


The main contributions of this paper are three folds.
(1) We present a novel architecture searching setting: searching for the optimal multi-level feature aggregation strategy to fuse the feature maps in UNet-like architecture for 3D medical image analysis.
(2) A novel UXNet searching scheme is proposed by leveraging block-wise operation searching, as well as scale-wise aggregation searching in a uniform framework.
(3) Extensive experiments demonstrate that UXNet outperforms existing state-of-the-art results on most challenging semantic segmentation benchmarks on the 3D Medical Segmentation Decathlon (MSD) challenge [16]. UXNet’s computational complexity is cheap, such that the best-performing network can be searched less than 1.5 days on two TitanXP GPUs.






2 Methods



We illustrate the proposed UNXet in Fig. 3. The network has encoder and decoder architectures, which is the same as classical UNet, along with the Searchable Building Block (SBB) and Multi-Scale Searchable Aggregation (MSSA) architecture in-bet
  - rev_ev_39fa1cc7528a347e523e3f32 · wrk_429e0f0192861f69155e1393 · parsed_c5eb1c2b80726ac5f812a23d [8000, 16000): ween.
The former is applied to search the optimum operations in each layer, while the later is used to determine whether or not aggregate the feature maps from various levels in each node.




In practice, we input the volumetric image into the encoder network, producing convolution feature maps (i.e.,  N_{0,0},N_{0,1},N_{0,2},N_{0,3},N_{0,4} ) at different levels. For each levels, input feature maps are fed into a SBB, which enables a flexible combination of various convolution and pooling operators (i.e. the yellow ellipse in Fig. 3), to do the transformation.




MSSA aggregates multi-scale information for assisting the segmentation of organ regions having various sizes.
As illustrated in Fig. 3, MSSA includes several stages.
At each stage, the feature maps from all of the levels are firstly regarded as the candidates for aggregation to generate feature maps of the next stage (e.g., at the  0^{th}  stage,  N_{0,0},N_{0,1},N_{0,2},N_{0,3},N_{0,4}  is connected to  N_{1,1}  at the  1^{st}  stage).
It is worthy note that the encoder network also involves candidate dense connections for feature aggregation.
Compared with the existing approaches that adjust the weight of the connection, MSSA further enables/disables the connection based on its importance to the final recondition task.
It facilitates a more straightforward way to guide the search of a connection between feature maps at different stages.
Besides, thanks to SBBs that preserve useful information, MSSA can simplify the search process by eliminating the unnecessary lowest-resolution feature maps at each stage (e.g.,  N_{1,4}  and  N_{2,3} ), while yielding better segmentation result.



 Refer to caption 
Figure 3: The overall searching space of UXNet, our goal is to implement scale-wise aggregation searching over multi-stage to learn effective feature aggregation for precise segmentation in (b). Besides, the block-wise operation searching is also conducted to search optimum operations for each layer in (a). Blue circle and yellow oval represent the feature aggregation node and the network building block respectively.


2.1 Searchable Building Block



As illustrated in Fig. 3(a),
SBB takes input as a conventional feature map. The block has two layers of convolution/pooling operations. In each layer, we search for an appropriate operation from all options (e.g. traditional convolution or dilated convolution), using the appropriate receptive field to capture useful image content at different levels.




In each SBB, there are three types of layers: (1) normal layer (i.e., 3 \times 3 \times 3  conv, 3 \times 3 \times 1 conv, 5 \times 5 \times 5 conv, pseudo-3d conv, 2*3 \times 3 \times 3 conv, 3 \times 3 \times 3 conv with rate 2 or 5 \times 5 \times 5 conv with rate 2; (2) reduction layer (i.e., max pooling, average pooling or 3 \times 3 \times 3 conv with stride 2; (3) expansion layer (i.e., transpose conv or trilinear interpolation).
We define the SBB in encoder to be the combination of normal and reduction layers for yielding higher level feature maps. The SBB in the decoder has normal and expansion layers to recover spatial resolution of feature maps.




Specifically, in each layer of SBB, we select from all candidate operations. We formulate this selection as a search process:  y=\sum_{i=1}^{n}\alpha_{i}O_{i}(x) ,
where  \alpha_{i}  is a learnable weight. Given a layer, we denote  O  as a set of candidate operations.  x  is the input feature map to each candidate. Here, the feature map  y  plays as a weighted summation of outputs of all candidates. During the network training, we optimize learnable weights by using the continuous relaxation [2], where the operation having the maximum weight is selected.






2.2 Multi-Scale Search Aggregation



We propose MSSA to learn to connect/disconnect the information propagation pathways.
As illustrated in Fig. 3, we search aggregations over multiple stages.
At each stage, all levels of feature maps have searchable connections (see the feature aggregation module in Fig. 3(b)) with feature maps at the next stage.
To compute the feature map  N_{i,j}  at the  i^{th}  stage of the  j^{th}  level, we use searchable connections to combine the multi-scale information as:




	
 N_{i,j}=\begin{cases}\sum_{k=0}^{j-1}(\sigma(\beta_{i,k\rightarrow i,j})T(N_{i,k}))&i=0\\
\sum_{k=0}^{L-1}(\sigma(\beta_{i-1,k\rightarrow i,j})T(N_{i-1,k}))&i>0\\
\end{cases} 	
	
(1)	


where the weight  \beta  is learnable weight of each searchable connection, we use  \sigma  function to map it to  [0,1] , which is used to measure the importance of the propagated feature, and more larger score means the corresponding connection is more important.
The  i=0  indicates the aggregations are occurred in the encoder network, and  L  represents the number of candidate features in last stage.
The  T  means a series of transformation to align feature maps with different level, we use a sum operator to aggregate all input features. Fig. 1 shows that our multi-scale search space is able to cover existing human-designed networks for medical segmentation.




Furthermore, we minimize the discretization gap with a simple regulation to improve the sparsity, pushing the connection weight to the extreme (i.e., 0 or 1).
That is, we aim to either enable or disable a specific pathway. The regulation is formulated as:







	
 \pazocal{J}=-(\sigma(\beta)-0.5)^{2} 	
	
(2)	





After searching the connections for aggregating multi-scale information, we prune the searchable pathway to satisfy the rules as follows (as illustrated in Figure 1).
(a) A threshold  \tau  is pre-defined, when  \sigma(\beta)\geq\tau , we keep the corresponding connections. (b) Once the aggregation node has no connection with features in the next stage, we delete the relevant connections.



 Refer to caption 
Figure 4: The network discovered by our UXNet on the brain dataset of MSD challenge.




2.3 Network Training



All of the learnable weights (i.e.,  \alpha  in SBB and  \beta  in MSSA) can be optimized efficiently using gradient descent.
To further avoid overfitting the training data, we follow the bi-level optimization policy in [2, 13].
That is, we divide the training data into two sets  trainA  and  trainB , which are used to train the set of operation weights  w  (e.g., convolutional layers) and the set of connection weights  \alpha,\beta , respectively.
We solve the objective  \pazocal{L}_{trainA}(w,\alpha,\beta)  for  w , by fixing the connection weights. Then we fix the operation weights and solve the objective  \pazocal{L}_{trainB}(w,\alpha,\beta)  and  \pazocal{J}_{trainB}(\beta)  for the connection weights.
Here,  \pazocal{L}_{trainA}(w,\alpha,\beta)  represents the cross-entropy loss.  \pazocal{L}_{trainB}(w,\alpha,\beta)  and  \pazocal{J}_{trainB}(\beta)  denotes the L2-regulation (see Eqn.2).








3 Experiments



3.1 Datasets and Settings



Following previous NAS-based methods, we evaluate UXNet on three subset of 3D Medical Segmentation Decathlon (MSD) challeng[16] (i.e. the brain, heart, and prostate), which contains 484, 20, 32 cases for training respectively.
We adopt the same image pre-processing strategy in [7].
Since the annotation of test datasets are not publicly available, we report the 5-fold cross-validation results as in [1, 7, 8].
We also report the validation results on the 2D lesion segmentation dataset released by the Skin Lesion Segmentation and Classification 2018 challenge[5], which provides 2594 training images.
We publish all results in terms of the dice coefficient and the higher score indicates the better result.




When learning network weights  w  in Sec. 2.3, we use Adam optimizer with an initial learning rate of 0.0003, and the betas range from 0.9 to 0.99.
The initial values of  \alpha  and  \beta  are set as 1 and 0.
They are optimized using Adam optimizer with a learning rate of 0.003 and weight. When we finish searching and pruning the network, we retrain the derive
  - rev_ev_73d269d583224462746148e1 · wrk_1ada215c354c0ed0dfea08c0 · parsed_8e6a474e6d3ff5a7890022af [0, 8000): ELKPPNet: An Edge-aware Neural Network with Large
Kernel Pyramid Pooling for Learning Discriminative
Features in Semantic Segmentation

         Xianwei Zheng1,*, Linxi Huan1, Hanjiang Xiong1, Jianya Gong1,2
1The State Key Laboratory of Information Engineering in Surveying, Mapping and
Remote Sensing, Wuhan University, Wuhan, China
2School of Remote Sensing and Information Engineering, Wuhan University, Wuhan,
China
E-mail address: zhengxw@whu.edu.cn; whu_hlx@whu.edu.cn

                                June 7, 2019


                                 Abstract

    Semantic segmentation has been a hot topic across diverse research fields. Along with the success
of deep convolutional neural networks, semantic segmentation has made great achievements and
improvements, in terms of both urban scene parsing and indoor semantic segmentation. However, most
of the state-of-the-art models are still faced with a challenge in discriminative feature learning, which
limits the ability of a model to detect multi-scale objects and to guarantee semantic consistency inside
one object (i.e. intra-class consistency) or distinguish different adjacent objects with similar appearance
(i.e. inter-class distinction). In this paper, a practical and efficient edge-aware neural network—
ELKPPNet—is presented for semantic segmentation. This end-to-end trainable engine consists of a new
encoder-decoder network, a large kernel spatial pyramid pooling (LKPP) block, and an edge-aware loss
function. The encoder-decoder network was designed as a balanced structure to narrow the semantic and
resolution gaps in multi-level feature aggregation, while the LKPP block was constructed with a densely
expanding receptive field for multi-scale feature extraction and fusion. Furthermore, the new powerful
edge-aware loss function is proposed to refine the boundaries directly from the semantic segmentation
prediction for more robust and discriminative features. The effectiveness of the proposed model was
demonstrated using two popular outdoor datasets—Cityscapes and CamVid—and the NYUDv2 indoor
benchmark dataset. The performance of the two structures and the edge-aware loss function in
ELKPPNet was validated on the Cityscapes dataset, while the complete ELKPPNet was evaluated on the
CamVid and NYUDv2 datasets. A comparative analysis with the state-of-the-art methods under the same
conditions confirmed the superiority of the proposed algorithm. A TensorFlow implementation of
ELKPPNet will be available at https://github.com/XianweiZheng104/ELKPPNet.

1 Introduction

    Semantic segmentation is a dense classification task that assigns categorical labels to every
pixel in an image, with a wide range of applications. These include autonomous driving, outdoor
and indoor scene parsing (Li and Yang 2016; Jiang et al. 2017), urban 3D semantic modeling
(Rouhani et al. 2017; Zhang et al. 2018), support relationship inferences (Yang et al. 2017) and
remote sensing image classification (Kemker et  al. 2018; Politz and Sester 2018). Semantic
segmentation developed slowly because the various objects found in an image limit the efficiencyof automatic scene parsing, until the popularization of deep learning. Since then, deep convolutional
neural networks (DCNNs) have enabled semantic segmentation algorithms to achieve remarkable
progress in RGB scenes. As DCNNs have the ability to learn rich hierarchical features, they have
become the mainstream approach for scene understanding.
     Since the success of the first end-to-end deep neural network for semantic segmentation (Long et
al. 2015), much effort has been devoted to the improvement of semantic segmentation accuracy. Despite
the impressive results achieved by recent networks in some scenarios, there are still two main challenges.
The first problem exists in multi-scale object detection. In semantic segmentation, when there is scale
variance in an image, a neural network with an inappropriate receptive field size will give unbalanced
attention to multi-scale objects. A neural network with small view field will pay more attention to small
things and divide the larger objects into several smaller parts, while one with large view field will ignore
details and fail to separate small adjacent objects. In mainstream semantic segmentation architectures,
common methods focus on receptive field diversity and enlargement. As shown in Fig. 1, these methods
can be grouped into four categories: 1) methods based on image pyramids (Zhao et al. 2018); 2) methods
using an extra subnetwork (Yang et al. 2018); 3) methods applying an encoder-decoder structure
(Badrinarayanan et al. 2017); and 4) methods deploying spatial pyramid pooling (SPP) (Zhao et al. 2017;
Chen et al. 2017). However, the image pyramid and extra subnetwork approaches involve a high
computational cost, while the encoder-decoder methods encounter semantic and resolution gaps in the
multi-level features. The current SPP modules either have a large number of parameters or lack the
necessary relational information between local features. Thus, multi-scale object detection remains a
significant impediment to further improvements in segmentation accuracy.




                 Merge                                                                                                             ×2

                                                              Atrous\Dilated                                                         ×2                 Spatial Pyramid Pooling
                                                            Convolution

                                                                                                                                          ×2





        Image               with                        Image with                                             Image                  Image               Image                                        Image         larger                 scale                           smaller                                      scale

   (a) Image Pyramid         (b) Extra Subnetwork           (c) Encoder-Decoder     (d) Spatial Pyramid Pooling
              Fig 1. Existing methods for multi-scale context extraction (Chen et al. 2017).
    The other difficulty for precise semantic segmentation lies in detail refinement. Most deep learning
methods are not sensitive to detail information, and thus they often cannot maintain semantic consistency
inside a single object (intra-class inconsistency) or distinguish two semantically different adjacent objects
with similar appearances (inter-class indistinction) (Yu et al. 2018). In both instances, the boundaries
between objects will have ambiguous contours that might confuse the network. For example, if a line
between shadow and light on a desk is viewed as part of an object contour, then a model may be
misguided and divide the desk into two parts; similarly, if the boundary between two semantically
different objects is ignored, a model will recognize them as one object. A general solution for these two
issues is to strengthen the ability of a model to extract edge information, which can determine the
localization of an object. However, most of the current methods rely on post-processing techniques or an
extra subnetwork for edge information capture, both of which fail to refine the contours in semantic
segmentation prediction directly, resulting in expensive computational requirements.
    Based on these observations, we have reformulated these challenges as a discriminative feature
learning problem, and proposed an edge-aware deep neural network, termed as ELKPPNet, for robustpixel-wise semantic segmentation. The proposed ELKPPNet is composed of two newly developed
structures, i.e., a balanced encoder-decoder and a large kernel pyramid pooling (LKPP) module, which
are combined with a novel powerful edge-aware loss function to learn discriminative features. In
ELKPPNet, the balanced bottom-up encoder-decoder narrow
  - rev_ev_f133b5057d7e8e1f787ca82c · wrk_1ada215c354c0ed0dfea08c0 · parsed_8e6a474e6d3ff5a7890022af [8000, 16000): s the semantic and spatial gaps in the multi-
level features with simple transformation layers, which are more resourceful than the sophisticated blocks
used by Lin et al. (2017) and Zhou et al. (2018). This approach also refines the semantic boundary for
prediction using geometrical information from the low-level features. The SPP module, i.e., LKPP, is
constructed with large kernels with hybrid asymmetric dilated convolutions to overcome the limitations
of the existing SPP modules. The LKPP module can encode rich  spatial information  at a low
computational cost, thus alleviating the “gridding” problem caused by dilated convolution (Wang et al.
2018). Furthermore, to address the “intra-class inconsistency” and “inter-class indistinction” issues, an
edge-aware loss function is introduced to directly refine the semantic edge details and model the semantic
dependency of regions.
    The rest of this paper is organized as follows. The related work is reviewed in Section 2. The
framework of ELKPNet and its components are detailed in Section3. The performance of the two new
structures, the novel edge-aware loss function and the complete ELKPNet is evaluated in Section 4.
Finally, our conclusions are drawn in Section 5.

2 Related work

2.1 Multi-scale Object Detection

     Scale variance of objects occurs frequently in natural and remote sensing images, and influences
the learning ability of deep networks for semantic segmentation. Many researches have focused on
enhancing the robustness to scale variance by view field enlargement and effective multi-level feature
fusion. The most powerful approaches are the image pyramid technique, the extra sub network method,
the encoder-decoder structure, and the SPP architecture.
    Although these methods have been widely used, they still have drawbacks and limitations. An image
pyramid works by parallel networks to learn features from inputs of several sizes, where the long-range
context and small object details become prominent with different input sizes. Typical examples of such
methods include the method developed by Eigen and Fergus (2016) , which uses coarse-to-fine multi-
scale inputs, and the methods proposed by Farabet et al. (2013), Zhao et al. (2018), and Chen et al. (2016),
which feed images of multiple scales to a network and then merge the feature maps from all the scales.
The main shortcomings of the image pyramid approach are that it usually requires a lot of graphics
processing unit (GPU) memory, a long training time for multi-size inputs, and prior knowledge or extra
convolutional layers  for  multi-size output  fusion. Furthermore,  it does not combine  multi-level
information from parallel networks.
    The extra subnetwork approach performs multi-scale feature detection by cascading a feature
extractor on top of the main network. Some methods add DenseCRF (Krähenbühl and Koltun 2011) to
model region similarities (Zheng 2015; Li 2016; Chen 2016), and some adopted several sequential
convolutional layers to extract long-range information (Yu and Koltun 2016; Liu et al. 2015). DenseASPP
involves organizing atrous convolutional layers with increasing rates in a dense fashion to enlarge
receptive filed size (Yang et  al. 2018). However, in practice, the extra subnetwork brings heavy
computational complexity and a high memory footprint. Structures such as DenseASPP, in particular,
suffer from high computational cost and optimization trouble coming from the dense connection andconcatenation.
    The encoder-decoder framework achieves multi-level feature aggregation by merging low-level and
high-level features. Due to the fact that low-level features are rich in spatial details but lack semantic
information, while high-level features are just the opposite, semantic and resolution gaps exist between
the multi-level features. This means that it can be inappropriate to directly fuse low-level high-resolution
and high-level low-resolution features, as in U-Net (Ronneberger et al. 2015). To alleviate the semantic
and resolution gaps in the multi-level features, RefineNet introduces a complicated refinement module
between the encoder and the decoder (Lin et al. 2017), instead of a simple skip connection. U-Net++
employs a deeply supervised encoder-decoder network (Zhou et al. 2018), where the encoder and decoder
subnetworks are connected through a series of nested dense skip pathways. ExFuse performs feature
aggregation by deeply supervised learning (Zhang et al. 2018). Jegou et al. (2016) and Li et al. (2019)
constructed dense multi-scale connections for feature aggregation, and Yu et al. (2018) hierarchically
fused multi-level features by deep layer aggregation. However, these methods often need well-designed
aggregation structures, which require prior knowledge and introduce a large number of parameters, which
come with a high computational cost.
     Spatial pyramid pooling (SPP) captures rich context features by multiple effective receptive fields,
which come from parallel pooling operations or convolution layers. Since the successful application of
spatial pyramid pooling in object detection task (He et al. 2014), many applicable variants have been put
forward, specifically for semantic segmentation. For example, the pyramid pooling module in PSPNet is
composed of convolutions with kernels of four varying sizes (Zhao et al. 2017), while atrous spatial
pyramid pooling (ASPP) module proposed in DeepLabv2 groups parallel atrous convolution layers with
different rates (Chen et al. 2016). However, the drawback of these current popular SPP structures lies in
three aspects: 1) the SPP with standard convolution has difficulty in expanding the receptive field by a
large kernel size, since increasing the kernel size will result in a large number of parameters; 2) the SPP
with small kernels (e.g. ASPP) lacks enough connection between local features; and 3) the “gridding”
problem, which happens when the view field is enlarged by dilated convolutional layers (Wang et al.
2018).
     In the proposed network, the balanced encoder-decoder framework is capable of efficient and
computation-saving multi-level feature aggregation, and the novel spatial pyramid pooling module—
LKPP—can obtain highly rich contextual features with a relatively low computational burden and no
missing information.

2.2 Discriminative Feature Learning

    Deep neural networks are famous for their ability to learn robust and discriminative feature
representations. However, in situations where objects are adjacent or have a similar appearance, the
features extracted through a neural network are often poor at separating neighboring items or maintaining
semantic consistency. This is because neural networks tend to learn local texture features instead of a
geometric prior, and over-smooth the edges of objects, which include significant information for
localization. To capture the local relationship of pixels and contour details, most models utilize post-
processing techniques such as conditional random fields (CRFs) or edge maps yielded by a subnetwork.
Popular models such as those developed by Li and Yang (2016) and Chen et al. (2016) capture fine details
by employing DenseCRF (Krähenbühl and Koltun 2011), while Yu et al. (2018) combined semantic
segmentation and boundary detection by two subnetworks—Smooth Network and Border Network—to
address the “intra-class inconsistency” issue and enlarge the “inter-class distinction”. Jiang et al. (2017),Lee et al. (2017) and Marmanis et al. (2018) extracted edge features from DEM data or a depth map.
However, techniques such as DenseCRF are often computationally expensive, and extra data such as a
DEM or depth map are not always available. Furthermore, the edge maps predicted with networks
presented by Xie et al. (2015) and Liu et al. (2017) are usually over-smoothed, which results in local
ambiguities for accurate segmentation, and they may even distort object outlines.
     In fact, the segmentation lab
  - rev_ev_294ad3dbaf70027f549b254e · wrk_1ada215c354c0ed0dfea08c0 · parsed_8e6a474e6d3ff5a7890022af [16000, 24000): els and predictions contain rich and fine contour details, but most works
just ignore such advantageous edge information and fail to directly optimize the edges from the semantic
segmentation prediction. In this study, an edge-aware loss function was designed to take advantage of
this direct edge information source, and force the network to concentrate more on discriminative features
for precise boundary detection, which plays a key role in achieving high intra-class consistency and clear-
cut inter-class distinction.

3 Architecture

     This section first describes the overall workflow of the proposed ELKPPNet, and then gives a
detailed elaboration of the working mechanism of the balanced encoder-decoder structure, the main
components of ELKPPNet (including the construction of the LKPP module and its related theories), and
the design of the edge-aware loss function.

                                                                                                                                      Conv+Pool
                                                                                                                                          ResNet Block
                                                                                                               LKPP module
                                                                                                                                  1×1 Convolution
                                                                                       Transfer                                             Edge Extractor
                                                                                  Layer            CE Loss                       Transformation Layer                                                                          Transfer
                                                                     Layer                                                                               Classifier block
                                                             Transfer                                                                                 Concatenation
                                                         Layer



                                                                                             ×2          ×2          ×4
                                 Res1    Res2     Res3      Res4   LKPP                                                         ExtractorEdge       Edge Loss




                       Encoder                    Decoder

                Fig. 2. The whole network architecture of the proposed ELKPPNet.

3.1 The Workflow of ELKPPNet

    The proposed ELKPPNet framework, as illustrated in Fig. 2, features a residual network as an
encoder, and a decoder followed by a classifier layer and an edge extractor. ELKPPNet takes an RGB
image as input, and outputs a semantic segmentation prediction at the classifier layer with an edge map
through the edge extractor, which directly processes the segmentation result. In the whole framework,
the four residual blocks (Res1, Res2, Res3, and Res4) first encode the input image, and the LKPP module
uses the features in the fourth block for richer contextual feature learning. During encoding, the image
increasingly losses its representation details, which is not beneficial for the boundary delineation in
segmentation. It is therefore necessary for the decoder network to reuse the boundary information stored
in the low-level encoder feature maps. In order to recover accurate object structures, the decoder part
upsamples the output of the LKPP module with the multi-level encoder features delivered by the transfer
layers, which reduces the semantic and resolution gaps in the multi-level feature aggregation and adds
long-range contextual information into the decoding path. Such a framework with transfer layers helps
keep a balance between semantic information extraction and geometric structure protection, and is thus
called the balanced encoder-decoder architecture. At the end of the decoding, the semantic segmentationmap separately goes through a softmax activation and a sigmoid function for probability prediction. The
softmax probability map is used to form the standard cross-entropy loss, and the sigmoid one is processed
by the edge extractor to infer the object contours, which are modified by the edge loss function for direct
semantic detail refinement and discriminative feature learning. The final combination of standard cross-
entropy loss and edge loss is named edge-aware loss for its detail mining function. In the training stage,
the whole of ELKPPNet is trained by this edge-aware loss function.

3.2 Feature aggregation with Balanced Encoder-Decoder

    With the ability of aggregating multi-level features, the encoder-decoder network has become a
popular framework in generic networks. A standard encoder-decoder neural network has two components:
an encoder path and a decoder part. In many frameworks, these components are connected through simple
or well-designed skip pathways. With the skip connections, a network can recover fine-grained details
of the target objects and generate detailed segmentation masks, even against a complex background. U-
Net adopts direct concatenation between the same-level layers in the encoder and decoder (Ronneberger
et al. 2015), while other networks such as U-Net++ (Zhou et al. 2018) and RefineNet (Lin et al. 2017)
choose complex structures.
    However, in multi-level feature aggregation, there is an important issue that should be noted: the
semantic and resolution gaps between layers. Theoretically, straight concatenation (as in U-Net) may fail
to finely fuse the features from the layers at several levels in the decoder, and may propagate unnecessary
semantic information to the lower layers. Such a characteristic may even introduce information confusion
into the whole network, and impede low-level feature learning in the bottom layers during training.
Focusing on this issue, the balanced encoder-decoder employs a simple 1×1 convolution as the transfer
layer in each skip pathway, to narrow the semantic and resolution gaps. Unlike the complex well-
designed skip pathways in models such as U-Net++ and RefineNet, the transfer layer acts more like a
buffer zone. In backpropagation, gradients are first calculated in the transfer layer, and this prevents
direct parameter update in the lower layers of the encoder subnetwork. The transfer layer can thus avoid
having a serious impact on the low-level feature learning. Moreover, after the transformation of the
transfer layer, features from multiple levels will share similar semantic information while preserving
discriminative details. This makes it easier for the proposed model to more effectively capture fine-
grained details of the objects. See Fig. 2 for an illustration of the whole encoder-decoder network
framework.

3.3 Multi-scale Feature Capture with Large Kernel Pyramid

    SPP module deployed in atrous (dilated) convolution fashion has been proved to be able to
effectively extract denser multi-scale high-level feature maps, without downsampling operations or extra
parameter learning. To learn dense contextual features without “gridding” effect brought by dilated
convolutions, a new SPP module based on hybrid asymmetric dilated convolution, namely LKPP, is
introduced in this part.

3.3.1 Atrous (Dilated) Convolution

     Atrous convolution, which is also known as dilated convolution, is equivalent to inserting holes
(zeros) into kernel weights. For a feature map X  and its corresponding output Y , a 2-D atrous
convolution with filter w  is defined as                     Y [i ]   X [i r k ]  w[ k ]                               (1)             
                                                        k
where  i  and  k denote the location in the output Y and filter w , respectively. The atrous rate  r
corresponds to the str
  - rev_ev_f14cf896a5b7aab06f8cc154 · wrk_1ada215c354c0ed0dfea08c0 · parsed_8e6a474e6d3ff5a7890022af [24000, 32000): ide. For a dilated convolution with a filter of size of k  k , its dilated filter covers
a region of size k d  k d , where dk  k  ( k  1)  ( r  1) , as illustrated in Fig. 3(a). By changing the
rate of an atrous convolution, the receptive field size of its filters can be effectively enlarged, without

pooling or strided convolution.



           Rate=1               Rate=3               Rate=12




                         (a)





         Layer3, rate=2         Layer2, rate=2           Layer1, rate=2
                        (b)





        Layer3, rate=3          Layer2, rate=2          Layer1, rate=1
                         (c)                                                 (d)

Fig. 3. Gridding problem of Atrous Convolution. (a) An example of atrous convolution (Chen et al. 2017). (b)
Subsequent convolutional layers with the same dilation of 2. (c) Subsequent convolutional layers with dilation rates
1, 2, 3. (d) Effectiveness of LKPP module in eliminating the gridding effect: the first column is the original image
patch, the second column is the ground truth patch, the third column indicates the gridding effect result from Atrous
Convolution, and the fourth column is the prediction result of ResNet-50 (He et al. 2016) with the proposed LKPP
module. It can be seen that gridding effect produces checkboard-like patterns, while the proposed LKPP effectively
eliminate such an effect.
    As demonstrated in Chen et al. (2017), the larger the dilation rate grows, the small the number of

effective kernel weights will become. For example, if the filter size is close to the feature map size, it

will simply work like a 1×1 filter. To expand the view field without degeneration, it is advisable to use

stacked atrous convolution layers with large rates, as in DenseASPP (Yang et al. 2018), but such a
solution also causes the problem known as “gridding” (Wang et al. 2018). Taking k  3 and r  2
for illustration, if a group of sequential convolutional layers have the same rate  r , then given an arbitrary
pixel  p  of the top layer   il , its receptive field is formed in a checkerboard fashion, meaning much of
the information from the input is discarded, as indicated in Fig. 4(b). Such an issue may cause three

obstacles for dense prediction: 1) the local information may be impaired; 2) the long-distance information

may be irrelevant; and 3) the consistency of the local features may be severely violated, since the
information of pixels in the neighboring r  r  regions of   il may be contributed by uncorrelated pixels
in previous layer   il .1

3.3.2 Hybrid asymmetric dilated convolution

    Hybrid dilated convolution (HDC) (Wang et al. 2018) is a solution to address the ‘gridding’ issue.Given N  convolutional layers l1,..., l N   with kernels of size k  k  chained in cascade, and
r1,..., rN  denote their dilation rates, we can define the maximum distance between nonzero weights
at layer   il  as:
           M i  max( M i 1  2ri , ri )                                  (2)
where M N  rN . If M 2  k , the final size of the receptive field of the convolution series l1,..., l N 
will fully cover a large square region, without any holes or missing edges.

    Although original HDC structure can view a large region without information loss through sequent

layers, the features from one layer will still not be richer enough due to the fixed small kernel size, which
can lead to a lack of discriminative features. Actually, in a series of layers l1,..., l N  , layer   il  obtains
higher-level features by mixing features from the lower layer   il -1 , which indicates that richer information
in layer   il -1  could be helpful for the feature extraction in layer   il . Richer information is usually
obtained by large kernel, but it is hard to expand the kernel size with standard convolution since the
kernel size grows in the form of 2k , which leads to high calculation cost.
      Inspired by Szegedy et al. (2016), we factorize the dilated convolution of HDC with asymmetric
filters of k1  k 2  size, where k1  k 2 and max( k1 , k 2 )  3 , generating filters of rectangle shape.
Zeros are inserted along the dimension with max( k1 , k 2 ) , while the dilation rate in the other dimension
maintains 1 . Consider, for example, the case of a 5  1  convolution followed by another 1  5
convolution, the receptive field of this two-layer block is the same as that of a 5  5 convolutional layer,
while the number of parameters is 60% smaller. Unlike the 1 k  or k1  filters used in Szegedy et
al. (2016), which easily ignores the local relationship of a certain dimension, our asymmetric dilated

convolution  satisfies  the following  condition,  to encode  local  relationship information of both

dimensions:
                               min( k1 , k 2 )  2                               (3)

In this case, the hybrid asymmetric dilated convolution (HADC) block, formed by three two-layer

modules, can extract rich contextual information with large kernels and low computational burden, and

enlarge the whole receptive field without the “gridding” problem.

3.3.3 Large Kernel Pyramid Pooling

    The proposed LKPP module is a SPP module based on HADC. In the proposed method, LKPP
includes three HADC blocks to detect objects at different scales, and fuses local and long-range
features. The two-layer convolution in an HADC block can be arranged in two ways for semantic
segmentation in different situations—in cascade fashion or parallel fashion—as illustrated in Fig. 4.                                     Concatenation                                               Pixel-wise Addition
                                                                           Two-layer pair

           HADC Block                                      1×K            1×K

                                                                                                                                                              ...

           HADC Block                                      K×1            K×1

                                                                                           rate =1               rate =rn
                                                                                        Parallel LKPP
           HADC Block             1×1 conv
                                                                           (b)

                                                                Two-layer pair
                   Global Average
                       Pooling

                                                          1×K    K×1          ...    1×K    K×1
                  1×1 conv


                                                                                  rate =1   rate =1           rate =rn  rate =rn
            Large Kernel Pyramid Pooling                                                                        Cascade LKPP
                          (a)                                                 (c)

Fig. 4. The two-layer convolution in an HADC block. (a) Large Kernel Pyramid Pooling. (b) The HADC block in

parallel LKPP. (c) The HADC block in cascade LKPP.

    Cascade LKPP: In cascade LKPP, each HADC branch consists of three two-layer pairs, and
the layers in each pair are joined sequentially, which can greatly expand receptive field size, and
therefore is applicable to outdoor scenes, where many large-scale and regular objects exist, such as
buildings, streets and cars.
     Parallel LKPP: In parallel LKPP, the two convolutions in each two-layer pair are placed in
parallel and merged by pixel-wise addition, in which case features in two dimensions will be equally
treated. Unlike cascade LKPP that sees a rectangle area, parallel LKPP extracts cross-shaped
features. Compared to the cascade structure, receptive field in parallel LKPP grows more slowly so
as to capture features in a denser way, and its irregular shape tends to find objec
  - rev_ev_a6f62f6819d13e08cc09bc98 · wrk_1ada215c354c0ed0dfea08c0 · parsed_8e6a474e6d3ff5a7890022af [32000, 40000): ts of unfixed shape,
e.g., sheets and clothes. Therefore, the parallel LKPP is more suitable for indoor scenes, since indoor
scenes are generally characterized by occlusion and overlap caused by limited and enclosed space.
     In LKPP, we also apply a 1×1 convolution as a skip connection to reuse the original signals.
To further alleviate the “gridding” effect and incorporate global contextual information, we compute
image-level features by a global context branch made up of a global average pooling operation
followed by a 1×1 convolution and batch normalization (Ioffe and Szegedy 2015). The image-level
features are then reshaped into the desired spatial dimension by bilinear interpolation, for later
concatenation with the features from other branches.

3.4 Detail refinement with Edge-aware Cross-Entropy loss

    Softmax with cross-entropy loss, which is also referred as cross-entropy loss (CE loss), is the
objective function most often used in the semantic segmentation task.  It has many varieties, e.g.,
weighted softmax loss (Xie and Tu 2015), focal loss (Lin et al. 2017), etc., to help excavate fine details.
In a DCNN-based semantic segmentation algorithm, over-smoothing is a common problem that affects
the segmentation quality, since it can impair the boundary between two adjacent objects, making it
difficult to distinguish apparently similar but semantically different objects or keep semantic consistency
within an object. For example, holistically nested edge detection often produces over-smoothed border(Xie and Tu 2015), and DeepLab tends to yield droplet-like patches (Chen et al. 2017), which may fill
the gap between two separate parts. In this part, we focus on directly refining the edge map of the
semantic segmentation results by a novel edge-aware cross-entropy loss (ECE loss) function.

3.4.1 Cross-entropy loss

    Given the feature map of the classifier layer as Z   H W C  (where H , W , C  represent the
height, width and channel of the feature map, respectively, and C  is equal to the number of classes),

the prediction map produced by softmax layer is defined as (4):

                                                     Z ijk      C   Z ijc                                               e   )                        (4)                    p ( yij  k | I , )  e    / (  c 1
    where  I , , y  denote the input image, the model parameters, and the predicted label, respectively,
and p ( yij  k | I , )  refers to the probability of a pixel at location  (i , j )  belonging to the object
denoted by class k . If we let  ,yˆ pˆ  be the ground truth and the corresponding probability, then the
segmentation loss takes the form of (5).
                         pˆ ( yˆ ij  k | I )ln p ( yij  k | I , )                      (5)                              l seg  
                                                                    i , j , k

    Although cross-entropy loss  is adopted in many methods,  it does not directly consider the
relationship between different objects. Actually, it treats every pixel separately in the semantic map
without linking pixels with their neighbors, which is where the proposed edge-aware loss works.

3.4.2 Edge Loss

     In image  processing, edge  detection  is  often performed by  different  gradient-based and
mathematical morphological techniques. Defined by the divergence of the gradient, Laplacian operator
(Gonzalez and Wintz 2002) is a simple second order differential operator, and its 2-D form is defined by
(6).

                                   2 f    2 f
                f        2      2                               (6)                                   x   y

     In digital image processing, a 2-D Laplacian operator consists of a 3×3 mask and has an extended
template (7).

                                 0  1  0         1  1  1
                                                                                    1  -4  1        1  -8  1                          (7)                                                           
                                 0  1  0         1  1  1                                                           

    Because the segmentation map contains rich edge information and Laplacian operator is suitable
for signal without noise, where it could yield strong responses at boundary, we thus choose Laplacian
operator to directly draw gradient information from the semantic segmentation prediction map. The
output of the Laplacian operator is defined as gradient map. Here, we define a more general Laplacian
operator template with flexible receptive field (8):
                                     I k  k    I k  k    I k  k 
                                                                                                                                                         (8)                                                         k  k   -8I k  k   I k  k                      Lk  I                                                       
                                                                         I k  k    I k  k    I k  k where  I k  k  is a k  k  identity matrix, and the Laplacian operator is a special case when k =1 . The
value of k  determines how much information should be considered in the gradient computation. The
bigger k   is, the thicker detected edge line is, i.e., pixels close to edge will have strong responses, as
illustrated in Fig. 5(a).

                                                                                  Predicted
                                                                        Segmentation Maps                                    Predicted Edge Map



                                                                                                   Laplacian
                                                                                                        Squash
                                           H                          Operator

                                                                                   Channel
                                    W       (Number of Classes)

                      (a)                                                (b)
Fig 5. Edge Extractor. (a) Edge map under different k . Left: Edge map with k =1 ; Right: Edge map with k =3 .
(b) The mechanism of edge extractor.

    Edge detection is a binary classification problem, but the gradient map only contains semantic
edge information and optimizing semantic edge, may introduce unnecessary computation and
require more GPU memory, as in Liu et al. (2018). In this case, a function is needed to convert the
gradient map into an edge probability map.
                             H W C    Given a gradient map G               , the 11 C  vector at every position   ,i j   records
the gradient information for every class. To obtain the edge probability map, a squash function (9)
is further applied to calculate the gradient intensity, and to compress the intensity value into   0,1 ,
to represent the probability of a pixel belonging to an edge, as shown in Fig. 5(b).
                                         g ij
                           eij  squash ( g ij )                                   (9)
                                        g ij  
In (9), g ij  and  ije respectively denote the vector and edge probability at   ,i j  ,       is the  2l -norm,
and is a hyper-parameter that controls the model’s sensitivity to “intra-class inconsistency” and “inter-
class indistinction”. In fact, if  g ij  , the edge probability  ije  at location   ,i j   will be greater
than 0.5, meaning that the pixel at   ,i j   is more likely to belong to an edge. Intuitively, when  is
small, pixels with a weak response (i.e. small  g ij  ) will be viewed as part of the edges, and slight
oscillation will result in the wrong edge inside an object. With a small value of , the mode
  - rev_ev_54f43647477f472acda27497 · wrk_1ada215c354c0ed0dfea08c0 · parsed_8e6a474e6d3ff5a7890022af [40000, 48000): l pays more
attention to correcting the wrong edge predictions inside objects, and therefore enhances the intra-class
consistency; similarly, when  is large, the model focuses more on modifying the boundary between
two adjacent objects, and instead magnifies the inter-class distinction. In our experiments,  was set
to 1 to make a balance between inter-class distinction and intra-class consistency.
    Given the predicted edge map E  [eij ]H W  and the label Eˆ  ˆ[eij ]H W  , the edge loss is
formulated as a weighted binary cross-entropy loss as in (10):
                     eˆij ln eij  1  1  e                                                                      ˆij  ln 1  eij                                     ledge   
                                                                                 i , j
                                                                              (10)
                                Eˆ 
                  
                              Eˆ   Eˆ 

where  ˆE  and  ˆE  denote the number of positive and negative samples, respectively. The hyper-
parameter   is used to balance the number of edge and non-edge samples. In our experiments, we chose=1 .

3.4.3 Edge-aware cross-entropy loss

     In training the whole semantic segmentation model, the objective function  is defined as a

combination of standard cross-entropy and edge loss as in (11):
                        ECELoss  lseg  1ledge  2  2                   (11)
In (11), 1  is a penalty parameter for balancing the standard cross-entropy term and the edge fidelity
                                                    is the  2l -norm of all the model parameters. In ECE loss, theterm, 2  is the decay weight, and  2
penalty parameter 1  controls the strength of the edge fidelity term. When 1=0 , ECE loss is
equivalent to the standard CE loss (cross-entropy loss). As 1 increases, the edge fidelity term gets more
importance, so that the detail refinement gets more attention, and the network will be more sensitive to
the gradient changes in the predicted segmentation map. Therefore, an appropriate 1 can assist the
model in learning features more related to the object contours, but a large 1 may make the network
more sensitive to the possible edge texture in the original images, which can be inconsistent with the
edge ground truth (e.g. the grid pattern on the window). In practice, we set 1 as 0.5 to prevent learning
features that are too distinctive to weaken the generalization ability, and we add the commonly used
regularization term,     , to prevent over-fitting.                             2

4 Experiments

     For the purpose of evaluation and comparison, the ResNet-50 (He et al. 2016) network was selected
as the backbone for all the models, and the experiments were conducted on three challenging semantic
segmentation datasets: the Cityscapes (Cordts et al. 2015; Cordts et al. 2016), and CamVid (Fauqueur et
al. 2007; Badrinarayanan et al. 2017) outdoor datasets and the NYUDv2 indoor scene parsing benchmark
dataset (Silberman et al. 2012; Lee et al. 2017). Ablation studies were first conducted on the Cityscapes
dataset to validate the proposed balanced encoder-decoder structure, the LKPP module, and the ECE loss
function, respectively. To allow a comprehensive evaluation, the whole ELKPPNet was further compared
with the state-of-the-art DCNN algorithms on the CamVid and NYUDv2 datasets, including DeepLab
V3+ (Chen et al. 2018) and PSPNet (Zhao et al. 2017). In all the experiments, except for mirror flip, no
extra training tricks were used, especially those related to detail augmentation and multi-scale detection,
because other training tricks add more random information, making it difficult to determine whether the
discriminative feature learning ability is boosted by the given model structures.

4.1 Datasets and Implementation Details

     Cityscapes: The Cityscapes dataset is a popular benchmark for urban scene understanding (Cordts
et al. 2016). It contains 5,000 2048×1024 images with manually annotated pixel-level labels. There are
19 semantic classes in this dataset. Samples in this dataset are split into three parts: a training set of 2,979
images, a validation set of 500 images, and a test set of 1,525 images.
    CamVid dataset: The Cambridge-driving Labeled Video Database (CamVid) contains 32 semantic
classes (with 0 referring to the void class, which is treated as the background) and 701 segmentation
images (Fauqueur et al. 2007). The CamVid dataset is divided into training, validation, and test sets. Inour experiments, there were 421 images in the training set, 112 images in the validation set, and 168
images in the test set.
   NYUDv2 dataset: The NYU-Depthv2 dataset is a challenging indoor scene parsing dataset with
1449 densely labeled pairs of aligned RGB and depth images (Silberman et al. 2012). The comparison
with the state-of-the-art methods was divided into two parts. The first task was to classify the objects into
13 indoor scene classes, and the second was to classify the objects into 37 classes. Since classes in indoor
images are typically more varied than those in outdoor scenes, frequent partial occlusions are a big issue,
making this one of the most challenging datasets. In our training and testing, only the RGB modality was
used. The dataset was split into separate training and test sets: 795 training images and 654 test images
for the 13-class dataset, and 1304 training images and 145 test images for the 37-class dataset.

4.2 Training Strategy

     In the training, the background was masked out to alleviate the impact of inconsistent texture. All

the models were trained by the Adam optimizer with 2.5×10-4 as the initial learning rate, and a poly
                                                                                                                                                                  iter     0.9learning rate policy was employed where the initial learning rate was multiplied by  (1  total _ iter )
after each iteration. The decay weight was set as 5×10-4. We used TensorFlow (Abadi et al. 2016) to train

and evaluate all the models.
     In order to validate the proposed model’s superiority in detail capture and discriminative feature
learning, all the experiments were conducted under simple conditions with no data augmentation,
especially random scaling and cropping, which is a key trick for most of the state-of-the-art models.
Because random scaling and cropping actually acts like the image pyramid technique, i.e., different
scaling rates randomly change the object size and the cropping helps the model focus on certain detailed
discriminative features. With random scaling and cropping, it is difficult to determine the model’s ability
of multi-scale object detection and edge refinement. Therefore, in all studies, the images are only resized
to a fixed proper shape for training.

4.3 Evaluation Metrics

    The model prediction performance is comprehensively assessed by a group of metrics, where pixels
labeled as void do not contribute to the score.
     (1) Pixel accuracy (PixelAcc) and mean pixel accuracy (MeanPixelAcc): Accuracy is a common
metric that evaluates how frequently a prediction matches  its corresponding label. Pixel accuracy
evaluates the accuracy over the whole image, while mean pixel accuracy averages the accuracy across
all categories, as defined in (13):

                                 TP
                               PixelAcc                ,
                               TP  FP
                                                  N                             (13)                                    1     TPk                       MeanPixelAcc                                              N  k 1 TPk  FPk

    where TP and FP  are the numbers of true positive and false positive; N  is the number of
classes, and TPk  and FPk  denote the TP an
  - rev_ev_e639412e4b9b0c086cc9ea44 · wrk_0dc78096bac29c2750e870dc · parsed_770cede90d6b619a07a5921b [0, 8000): 
Multi-scale frequency separation network for image deblurring



Yanni Zhang

  
Qiang Li

  
Miao Qi

  
Di Liu

  
Jun Kong

  
Jianzhong Wang



Abstract

    
Image deblurring aims to restore the detailed texture information or structures from blurry images, which has become an indispensable step in many computer vision tasks. Although various methods have been proposed to deal with the image deblurring problem, most of them treated the blurry image as a whole and neglected the characteristics of different image frequencies. In this paper, we present a new method called multi-scale frequency separation network (MSFS-Net) for image deblurring. MSFS-Net introduces the frequency separation module (FSM) into an encoder-decoder network architecture to capture the low- and high-frequency information of image at multiple scales. Then, a cycle-consistency strategy and a contrastive learning module (CLM) are respectively designed to retain the low-frequency information and recover the high-frequency information during deblurring. At last, the features of different scales are fused by a cross-scale feature fusion module (CSFFM). Extensive experiments on benchmark datasets show that the proposed network achieves state-of-the-art performance.

  



    

1 College of Information Science and Technology, Northeast Normal University, China

2 Key Laboratory of Applied Statistics of MOE, Northeast Normal University, China



  



Introduction



The blur artifact will affect the image quality and severely degrade the performance of downstream computer vision tasks, such as video surveillance, object detection and face recognition. Therefore, accurate and efficient image deburring techniques have attracted much attention in both academic and industrial communities.




In the early studies, most image deblurring methods focused on estimating the blurry kernel by introducing some prior information (Koh, Lee, and Yoon 2021). However, since the blur in an image may be induced by multiple reasons, image deblurring becomes a highly ill-posed problem and it is difficult to model the complex blur kernel by simple and linear assumptions.



 Refer to caption 
Figure 1: The distributions of entropy obtained by samples in GoPro dataset. In this figure, the LF component of each image is obtained by a low-pass Gaussian filter and the HF component is obtained by subtracting the LF component from the original image. Top: From left to right are the distributions of entropy obtained by HF components of sharp ( HF_{Sharp} ) and blurry ( HF_{Blur} ) images at original, 1/2 and 1/4 scales. Down: From left to right are the distributions of entropy obtained by LF components of sharp ( LF_{Sharp} ) and blurry ( LF_{Blur} ) images at original, 1/2 and 1/4 scales.


With the development of deep learning, some deep convolutional neural networks (CNNs) have been adopted as blur kernel estimator and showed satisfied deblurring performance (Gong et al. 2017). However, these methods always need two stages (i.e. blur kernel estimation and blurry image decovolution) to accomplish the image deblurring task. Therefore, they may suffer from both high computational burden and inaccurate blur kernel estimation. More recently, some other CNN based image deblurring methods were proposed to directly learn the relationship between blurry and sharp images by an image-to-image regression manner (Nah, Kim, and Lee 2017; Cho et al. 2021; Zou et al. 2021; Tao et al. 2018; Liu et al. 2020). Compared with other works, the advantage of image-to-image regression methods is that they could avoid the deblurring errors induced by inadequate blur kernel estimation. Besides, the CNN has also been combined with some other techniques such as recurrent neural network (RNN) and generative adversarial network (GAN) for image deblurring.




Although the aforementioned CNN based deblurring methods adopted various techniques to remove the blur from images, most of them leveraged the encoder-decoder architecture to capture multi-scale image features. That is, they first leverage encoder to gradually reduce the input blurry image to low-resolution representations, and then utilize decoder to progressively recover the original resolution for deblurring. This multi-scale strategy is reasonable for image deblurring because the low-resolution representations can easily capture coarse image features while the high-resolution representations are more suitable to recover fine image details. However, the differences of image information not only exist in the resolution scales but also can be reflected by different frequencies. That is, the smoothly changing structure and outline of an image are mainly described by its low-frequency (LF) component, while the fine details with rapid variations in image are usually described by its high-frequency (HF) component. Therefore, since the existing CNN based image deblurring methods dealt the image feature at each scale as a whole and neglected to distinguish image frequencies, their performance may not be optimal.




To overcome the above limitation, we propose a multi-scale frequency separation network (MSFS-Net) for image deblurring. MSFS-Net combines the multi-scale strategy with a frequency separation module (FSM) to capture different image features from both resolution scale and frequency aspects. Furthermore, different frequency information of the image is processed discriminatively in our work. Specifically, a simple cycle-consistency criteion is employed to maintain the LF features and a contrastive learning based module is proposed to progressively restore the HF features at different scales. Finally, a cross-scale feature fusion module (CSFFM) is also designed to compensate the information loss caused by the down-sampling of resolution scale and better fuse the feature of different scales. Experimental results and ablation analysis on three benchmark datasets demonstrate that with the help of frequency separation module and other components in our method, the proposed MSFS-Net can achieve state-of-the-art performance.




Our main contributions are fourfold:





• 

We propose a frequency separation module (FSM) to divide the image features into LF and HF components. Through embedding FSM into an encoder-decoder network architecture, our MSFS-Net can comprehensively capture image features of different frequencies and scales.




• 

To differentially deal with the various features, a cycle-consistency strategy and a contrastive learning module (CLM) are proposed to constrain the LF and HF features, respectively.




• 

We propose a cross-scale feature fusion module (CSFFM) to fuse the features of encoder and decoder from different scales, so that the multi-scale information can be better used to facilitate the deblurring.




• 

Extensive experiments are conducted to demonstrate the effectiveness of our proposed MSFS-Net and the modules in it.










Related Works



Image Deblurring



Nowadays, the deep CNN models with image-to-image regression strategy have been proved to be effective for image deblurring task. The pioneer work was multi-scale CNN (MSCNN) proposed by (Nah, Kim, and Lee 2017). Inspired by MSCNN,  (Gao et al. 2019) proposed a coarse-to-fine image deblurring network with selective parameter sharing and nested skip connections between different sub-networks. (Purohit and Rajagopalan 2020) adopted an encoder-decoder backbone with dense deformable and self-attention modules to improve the deblurring performance. (Cho et al. 2021) presented a multi-input multi-output U-net (MIMO-UNet) which utilized a single U-Net (i.e., encoder-decoder with short connections) but multiple input and output images to handle the coarse-to-fine image deblurring. (Chi et al. 2021) utilized an encoder-decoder network to extract multi-scale image features, and then integrated the auxiliary and meta learning to enhance the deblurring performance. (Chen et al. 2021) also applied en
  - rev_ev_b5afa127c3bb9f8393c9f04f · wrk_0dc78096bac29c2750e870dc · parsed_770cede90d6b619a07a5921b [8000, 16000): coder-decoder architecture to implement multi-scale and multi-stage image restoration tasks by introducing a new normalization method. In order to achieve better deblurring effect, (Zhang et al. 2018) proposed an image deblurring approach by utilizing RNN to receive different directional sequence of CNN features. (Tao et al. 2018) proposed a scale-recurrent network (SRN) by introducing the long-short term memory (LSTM) and ResBlock into an encoder-decoder based deblurring model. The success of GAN also promoted image deblurring research. (Kupyn et al. 2018) proposed a DeblurGAN to model different blur sources, in which a CNN with encoder-decoder architecture was employed as generator and a convolutional patch-based classifier was adopted as discriminator. Based on DeblurGAN, DeblurGAN-v2 (Kupyn et al. 2019) was proposed to incorporate a double-scale discriminator and a feature pyramid network into GAN to achieve better deblurring result.






Frequency Separation



An image can be decomposed into different frequency bands, and different frequency bands contain structures and textures with distinct characteristics. Therefore, analyzing the image feature in frequency domain is a commonly used technique in many conventional low-level computer vision tasks. Recently, researchers have also proposed some deep learning based deblurring methods which consider the characteristics of different image frequency. (Chakrabarti 2016; Schuler et al. 2015) employed CNN for blur kernel estimation in frequency domain. In image-to-image regression framework, (Liu et al. 2020) designed a two-stage method which first separates the HF residual information from the blurry image and then adopts an encoder-decoder network to realize the information refinement. (Zou et al. 2021) utilized discrete wavelet transform to divide the dilated convolution features into four frequency bands, so that different frequency features can be refined independently. Nevertheless, the above two methods only separated the image frequency in the first or last layer of the network. Thus, they can only capture the image features of different frequencies from a specific scale and ignored the different image frequency features of multiple scales.






Contrastive Learning



Contrastive learning (Hadsell, Chopra, and Lecun 2006) is a widely used self-supervised strategy. Motivated by the success of its application in representation learning (Komodakis and Gidaris 2018), some researchers have adopted contrastive learning to model the comparative relationships between features in computer vision tasks (Chen et al. 2020; Grill et al. 2020). Recently, (Park et al. 2020b) adopted contrastive learning in an image-to-image translation network. (Wu et al. 2021) designed a network using contrastive learning to remove the haze from hazy image. (Wang et al. 2021) also applied contrastive learning to obtain invariant degradation representation in image super-resolution problem. Although these methods demonstrated that contrastive learning can help to improve the performance of some low-level vision tasks, there are few works employ contrastive learning in image deblurring problem. Therefore, how to make good use of contrastive learning to facilitate the performance of image deblurring is still needed to be studied.








Method



Motivation



In multi-scale and hierarchical image deblurring methods, researchers have realized that the image features of different scales or spatial resolutions reflect diverse characteristics (Nah, Kim, and Lee 2017). Nevertheless, previous deblurring works seldom took the frequency information of image into consideration. In this study, we observe that the difference between blurry and sharp images lies in both the scale and frequency aspects. To justify our observation, we compare the entropy obtained by all samples with different frequencies and scales in GoPro dataset. From the distributions in Fig. 1, we can find that the discrepancy between blurry and sharp images at the same scale is mainly reflected by their HF components. Specifically, the Jensen–Shannon divergences between entropy distributions obtained by HF components of sharp and blurry images are much larger than those obtained by LF components. This phenomenon may due to that blurring can be regarded as a process of diffusing the information encoded in sharp edges across an image, which would not dramatically alter the smoothly changing structure and outline of the image (Koh, Lee, and Yoon 2021). Moreover, we can also see that the difference between entropy distributions of sharp and blurry images with large scale is greater than that with small image scale since the down-sampling will sacrifice the texture details of images.






Overview



Motivated by the observation from Fig. 1, we propose a multi-scale frequency separation network (MSFS-Net), which makes full use of different frequency features at different scales, to achieve better deblurring performance. Figure 2 shows the overall architecture of the MSFS-Net.



 Refer to caption 
Figure 2: The architecture of the proposed MSFS-Net.


As can be seen from Fig. 2, the architecture of MSFS-Net is based on an encoder-decoder structure to hierarchically extract multi-scale image features. First, a blurry image is input and a 3 \times 3 convolution is applied to get shallow features. Then, the down-sampling module and frequency separation module (FSM) are combined in the encoder stage to progressively extract the LF and HF features of image at different scales. The down-sampling module consists of 3 \times 3 convolution with step 2 and LeakyRelu, and FSM is proposed to decompose the down-sampled features into different frequency. After the encoder stage, multiple RCABs (Shi et al. 2016) are further adopted to refine the latent feature and improve the model capacity. Next, we use up-sampling module to achieve scale restoration of features in the decoder stage. The up-sampling module consists of RCAB with pixel-shuffle (Shi et al. 2016) and FSM is also adopted to decompose the restored features at each scale. Since the decoder stage requires delicately use of fine-grained details to reconstruct features, the cross-scale feature fusion module (CSFFM) is applied to connect features at different scales of encoder and decoder stages so that different context information can be passed to each other and well preserved. In order to minimize the loss of information and make the network converge rapidly, we fuse the feature of input image with the features after the last 3 \times 3 convolution of decoder by an element-wise summation. Last but most important, in order to take full advantage of LF and HF information, we reuse the encoder of network to obtain different frequency features of output sharp image at different scales, and two distinct strategies are carried out to constrain the LF and HF features in the intermedia layers of our network. On the one hand, since LF features of the blurry and sharp images at the same scale are similar, a simple cycle-consistency criterion is utilized to ensure that the LF features of the output sharp and input blurry images are not far away from each other. On the other hand, we propose a contrastive learning module (CLM) to regularize the HF features in the decoder stage, so that the interference of HF features in blurry image can be effectively removed. Here, it should be noted that we utilize the LF and HF components of output sharp image to constrain the intermedia features of different stages in the backbone network (i.e., LF for encoder constraint and HF for decoder constraint). This is because that the encoder is mainly used to extract context and outline information of the blurry image while the detailed information of sharp image is mostly generated by the decoder. Moreover, the cycle-consistency and CLM introduce multiple closed-loop structure in our network, which is helpful to reduce the solution space of our model 
  - rev_ev_e8615771e67aad67c5e9758b · wrk_0dc78096bac29c2750e870dc · parsed_770cede90d6b619a07a5921b [16000, 24000): (Guo et al. 2020).






Frequency Separation Module


 Refer to caption 
Figure 3: (a) The architecture of OctConv. (b) The architecture of frequency separation module (FSM).


Inspired by (Chen et al. 2019), Octave Convolution (OctConv) is used as the basic block of our frequency separation module (FSM). The structure of OctConv is shown in Fig. 3(a). Suppose  X\in\mathbb{R}^{c_{in}\times h\times w}  is the input feature in which  \emph{h}  and  \emph{w}  denote the spatial dimensions and  c_{in}  is the number of channels. OctConv first decomposes  \emph{X}  into two parts, one is HF  X^{H}\in\mathbb{R}^{(1-\alpha_{in})c_{in}\times h\times w} , and the other is LF  X^{L}{\in\mathbb{R}}^{\alpha_{in}c_{in}\times 0.5h\times 0.5w} . The parameter  \alpha_{in}  adjusts the number of channels in  X^{H}  and  X^{L} . Then, the LF and HF features are processed by convolution and the interaction between two frequencies will be carried out through pooling and up-sampling operations. The process of OctConv can be expressed by the following equations:







	
 \displaystyle Y^{H}=f\left(X^{H};W^{H\rightarrow H}\right)+up\left(f\left(X^{L};W^{L\rightarrow H}\right),2\right) 	
	
(1)	





	
 \displaystyle Y^{L}=f\left(X^{L};W^{L\rightarrow L}\right)+f\left(pool\left(X^{H},2\right);W^{H\rightarrow L}\right) 	
	
(2)	


where  \emph{f(X;W)}  represents the convolution with kernel  \emph{W} , and  \emph{W}  is divided into  W^{H}  and  W^{L}  to convolve with  X^{H}  and  X^{L}  respectively.  W^{H}  can be further divided into  W^{H\rightarrow H}  and  W^{L\rightarrow H}  for intra- and inter-frequency processing. Similarly,  W^{L}  can also be divided into  W^{L\rightarrow L}  and  W^{H\rightarrow L} . This process can realize the communication of LF and HF information. To deal with the mismatch between spatial scales of  X^{H}  and  X^{L} ,  \emph{pool(X,2)}  and  \emph{up(X,2)}  are used.  \emph{pool(X,2)}  represents average pooling with kernel size 2  \times  2 and stride 2, and  \emph{up(X,2)}  is an up-sampling operation by a factor of 2. Through the above operations, the output HF features  Y^{H}{\in\mathbb{R}}^{(1-\alpha_{out})c_{out}\times h\times w}  and LF features  Y^{L}{\in\mathbb{R}}^{\alpha_{out}c_{out}\times 0.5h\times 0.5w}  can be obtained. The parameter  \alpha_{out}  is a parameter adjusts the output channels  c_{out} .




Based on OctConv, the proposed FSM is shown in Fig. 3(b). First, a 1 \times 1 OctConv ( \alpha_{in} =0,  \alpha_{out} =0.5) is utilized to divide the input feature into LF and HF parts. Then a 3 \times 3 OctConv ( \alpha_{in} =0.5 and  \alpha_{out} =0.5) is applied to obtain the LF and HF features (denoted by  Y^{L}  and  Y^{H} ). Next, a 1 \times 1 OctConv ( \alpha_{in} =0.5,  \alpha_{out} =0) is used to fuse the LF and HF features into a whole for the subsequent down-sampling or up-sampling operation. At last, a residual connection is utilized to integrate the input feature with the output of the last OctConv, so that important information is not lost in FSM.






Cross-scale Feature Fusion Module


 Refer to caption 
Figure 4: The architecture of the cross-scale feature fusion module (CSFFM).


From the analysis and observation in previous sections, we know that the image features with different scales exhibit different characteristics. The image feature with large scale contains fine structures such as clear edges and textures. However, with the down-sampling of feature scale, the fine structures will gradually degenerate and only the coarse structures (such as the rough contours) in the image are left. To make up for the information loss caused by down-sampling and achieve a cross-scale feature fusion, a CSFFM is proposed in our study. The CSFFM is based on the idea of adaptive mix-up operation (Zhang et al. 2017) and its specific process is shown in Fig. 4. The process can be formulated as the following equations:







	
 \displaystyle f_{de\_\frac{1}{2}}=up\left(\left[{\begin{pmatrix}{Sigmoid(\theta)*f_{en\_\frac{1}{4}}}\\
{+\left({1-Sigmoid(\theta)}\right)*f_{de\_\frac{1}{4}}}\\
\end{pmatrix},f_{en\_\frac{1}{4}}}\right]\right) 	
	
(3)	








	
 \displaystyle f_{de\_1}=up\left(\left[{\begin{pmatrix}{Sigmoid(\gamma)*f_{en\_\frac{1}{2}}+}\\
{\left(1-Sigmoid(\gamma)\right)*f_{de\_\frac{1}{2}}}\\
\end{pmatrix},f_{en\_\frac{1}{2}}}\right]\right) 	
	
(4)	


where  f_{en\_\frac{1}{i}}  and  f_{de\_\frac{1}{i}}  represent the features of 1/ \emph{i}  scale in encoder and decoder stages (the value of  \emph{i}  is 1, 2 and 4 in our study),  \theta  and  \gamma  are the parameters optimizable by network,  \emph{up}  represents the up-sampling operation and [] denotes the concatenation. CSFFM not only realizes the fusion of features at different scales but also connects the features of encoder and decoder, so that the important features of input image can be retained.






Contrastive Learning Module



The main idea of contrastive learning is to pull the positive paired samples together while push negative paired samples far apart in a feature space. In our study, a contrastive learning module (CLM) is proposed to regularize the HF features in decoder stage to get better restored images. According to Fig. 2, we can see that each CLM leverages three different features at the same scale to construct the positive and negative pairs for contrast. Here, we take the HF features obtained by the encoder stage, output sharp image and decoder stage as negative samples, positive samples and anchors, respectively. The reasons for this design are two-fold. First of all, the HF features in each scale of encoder stage are mainly captured from the blurry image, so the information contained in them is unclear and undesirable. Secondly, since the output sharp image of backbone is closest to ground-truth, its HF features can be considered as guidance for the intermedia features in the decoder stage. Through the CLMs at multiple scales and the loss function associated with them, the adverse information in the HF features of blurry image can be effectively suppressed.






Loss Functions



Multi-scale Consistent Loss for Low-frequency Features



Inspired by cycle-consistency, we minimize the  \mathcal{L}_{1}  distance between the LF features in encoder stage and those generated by the output sharp image, so that the LF features can be maintained during deblurring. Therefore, the multi-scale loss for LF features can be expressed by:







	
 \displaystyle\mathcal{L}_{low}=min{\sum\limits_{k=0}^{2}\left|\middle|f_{k}^{en\_low}-f_{k}^{low}\middle|\right|_{1}} 	
	
(5)	


where  \emph{k}  represents scale level,  f_{k}^{en\_low}  and  f_{k}^{low}  represent the  \frac{1}{2^{k}}  scale LF features got by encoder and output sharp image. Here, we should point out that since the input blurry image and output sharp image are both decomposed into multi-scale LF and HF components by the same network, the consistent loss of LF features in Eq. (5) will lead the diversity of blurry and sharp images to be mainly reflected by their HF components at each scale, which could facilitate our contrastive learning module for HF features.






Multi-scale Contrastive Loss for High-frequency Features



Considering all CLMs at different scales, the multi-scale contrastive loss ( \mathcal{L}_{high} ) for regularizing the HF features in our network can be expressed by the following equation:







	
 \displaystyle\mathcal{L}_{high}={\mathit{\min}{\sum\limits_{k=0}^{2}{\frac{\mathcal{L}_{1}\left(f_{k}^{anchor},f_{k}^{positive}\right)}{\mathcal{L}_{1}\left({f_{k}^{anchor},f_{k}^{negative}~}\right)}}}} 	
	
(6)	


where  \emph{k}  represents the scale level of feature,  f_{k}^{anchor} ,  f_{k}^{positive}  and  f_{k}^{negative}  represent the  \frac{1}{2^{k}}  scale HF features obtained by decoder, output sharp image and encoder, respectively.  \mathcal{L}_{1}  represents the  \mathcal{L}_{1} -distance. Minimizing Eq. (6) can pull the  f_{k}^{anchor}  and  f_{k}^{p
  - rev_ev_e9ad643d01f7c37705ed8859 · wrk_0bdb270881abb0b6626de20f · parsed_07816519694ed02e1ee63609 [0, 8000): 
UNet#: A UNet-like Redesigning Skip Connections for Medical Image Segmentation



Ledan Qian

Affiliation: College of Mathematics and Physics

Affiliation: Wenzhou University

Affiliation: Wenzhou, China 325025

Email: 00802005@wzu.edu.cn

  
Xiao Zhou

Affiliation: Information Technology Center

Affiliation: Wenzhou University

Affiliation: Wenzhou, China 325025

Email: 00802002@wzu.edu.cn

  
Yi Li

Affiliation: College of Computer Science and Artificial Intelligence

Affiliation: Wenzhou University

Affiliation: Wenzhou, China 325025

Email: liyi@wzu.edu.cn

  
Zhongyi Hu

Affiliation: College of Computer Science and Artificial Intelligence

Affiliation: Wenzhou University

Affiliation: Wenzhou, China 325025

Email: huzhongyi@wzu.edu.cn



Abstract

    
As an essential prerequisite for developing a medical intelligent assistant system, medical image segmentation has received extensive research and concentration from the neural network community. A series of UNet-like networks with encoder-decoder architecture has achieved extraordinary success, in which UNet2+ and UNet3+ redesign skip connections, respectively proposing dense skip connection and full-scale skip connection and dramatically improving compared with UNet in medical image segmentation. However, UNet2+ lacks sufficient information explored from the full scale, which will affect the learning of organs’ location and boundary. Although UNet3+ can obtain the full-scale aggregation feature map, owing to the small number of neurons in the structure, it does not satisfy the segmentation of tiny objects when the number of samples is small. This paper proposes a novel network structure combining dense skip connections and full-scale skip connections, named UNet-sharp (UNet#) for its shape similar to symbol #. The proposed UNet# can aggregate feature maps of different scales in the decoder sub-network and capture fine-grained details and coarse-grained semantics from the full scale, which benefits learning the exact location and accurately segmenting the boundary of organs or lesions. We perform deep supervision for model pruning to speed up testing and make it possible for the model to run on mobile devices; furthermore, designing two classification-guided modules to reduce false positives achieves more accurate segmentation results. Various experiments of semantic segmentation and instance segmentation on different modalities (EM, CT, MRI) and dimensions (2D, 3D) datasets, including the nuclei, brain tumor, liver and lung, demonstrate that the proposed method outperforms state-of-the-art models.

  



1 Introduction



Computer-aided diagnosis(CAD) system plays a vital role in disease diagnosis and treatment (Doi, 2007). Medical image segmentation is the first step of all tasks for the medical image processing task based on a CAD system. Essentially, it classifies the input medical images with pixel granularity, aiming to make the human tissue or pathological structure more extinct and intuitive. Medical workers can model the relevant organizations by using the segmentation results for subsequent applications. Medical image segmentation is a crucial significance in providing noninvasive information about the human structure. It is also helpful for radiologists to visualize the anatomical structure, simulate biological processes, locate pathological tissues, track the progress of diseases, and provide the information needed to evaluate radiotherapy or surgery (Norouzi et al., 2014).




Medical images are the discrete image representation generated by sampling or reconstructing. Its values mapping to different spatial locations can reflect the anatomical structure or functional organization of the human body. Medical images include computed tomography (CT), Ultrasound (US), Magnetic Resonance Imaging (MRI), X-ray, etc. These images are different from natural images with obvious boundaries, showing human tissue or lesion area obtained from professional imaging instruments; accordingly, medical images have the unclear edge contour of organs and tissues and complex brightness changes. The application of segmentation technology in these two images consequently presents different performance requirements. It is worth mentioning that medical images have higher standards for segmentation details.




The emergence and development of deep learning technology have effectively solved many issues encountered in medical image segmentation. Using the powerful learning ability of the deep neural network can abstract lesions or organ targets in high-dimensional through nonlinear transformation and in-depth extract the high-level semantic information of medical images layer by layer. This information describes the internal attributes of lesions or organs and can more accurately segment the image region of interest (ROI) automatically in medical images. UNet (Ronneberger et al., 2015) is the most classic application case in medical image segmentation. Recently, it has been used as a benchmark network to investigate a series of novel strategies, such as the introduction of ResNet and DesNet structural blocks (Drozdzal et al., 2016; Li et al., 2018), the development of attention mechanism (Oktay et al., 2018; Gaál et al., 2020), the reconstruction of convolution mode (Chen et al., 2017), and the redesign of skip connection (Zhou et al., 2018; Zhou et al., 2019; Huang et al., 2020).




Benefiting from the redesign of the skip connection, UNet2+ (Zhou et al., 2019) and UNet3+ (Huang et al., 2020) have brought significant performance improvement compared with UNet. Nevertheless, it can not be ignored that UNet2+ lacks sufficient, comprehensive information exploring from the full scale, which makes it unable to learn the location and boundary of organs distinctly. Due to the fewer neurons in the UNet3+ structure, the segmentation of small targets is not ideal for the training with a small number of samples. Inspired by these two networks, we propose a novel structure of UNet_like shown in Figure 1 (d), which is very similar to the grid structure of # symbols, named UNet-sharp (UNet#). UNet# has the advantages of UNet2+ and UNet3+, which can aggregate feature maps of different scales in the encoder sub-network and capture fine-grained details incorporating coarse-grained semantics from the full-scale feature map.



 Refer to caption 
Figure 1: The model architecture comparison between UNet(a), UNet2+(b), UNet3+(c) and UNet#(d). The elements of node matrix(e) composed of the UNet#’s units shown as (d) are expressed by Eq. 1, easily comprehending the calculation method of the proposed UNet#. The number of feature channels from each stage in backbone is 32, 64, 128, 256 and 512. The implementation of deep supervision in UNet# is different from that in UNet2+ and UNet3+, which is detailed in Sec. 2.2.


In addition, we add the loss function to the four decoder branch outputs, comparing with the post-downscale ground truth to supervise the model training, which further learn the hierarchical representation from the full-scale aggregation feature map. Moreover, introducing deep supervision to the other four middle layers and the final decoder branch with the same scale as the input image can realize the pruning function of the model. To suppress the false-positive problem further, we develop a classification-guided module (CGM) and apply it to all eight branch outputs to promote a more accurate segmentation for lesions and organs in medical images.




Contributions.

Our contributions are as follows:


1.  

Proposing A novel medical image segmentation structure UNet#.




2.  

Adding deep supervision into the decoder branches’ output to further capture coarse-grained and fine-grained semantic information from the full scale, and introducing deep supervision into the first layer nodes (including the final output node) can guide the model pruning.




3.  

Designing two classification-guided modules for different ou
  - rev_ev_eb59b853caca83104aec576f · wrk_0bdb270881abb0b6626de20f · parsed_07816519694ed02e1ee63609 [8000, 16000): tput branches to achieve higher precision organ and lesion segmentation.




4.  

Carrying out extensive experiments on the different data sets to verify the consistent improvement of the method proposed in this paper from multiple aspects.










2 Methods



The redesigned nested and dense skip connections for UNet2+ make full use of the semantics from the feature maps at different layers. In UNet3+, the proposed full-scale skip connections can obtain enough information from the full-scale feature map. The network we designed combines the dense skip connection and full-scale skip connection to learn enough full-scale semantics while incorporating low-level details so that the model can yield more accurate segmentation results.



 Refer to caption 
Figure 2: The schematic diagram of deep supervision in the proposed UNet#. Deep supervision in our model has tow functions: (a) model pruning and (b) improving the learning skill of hierarchical representations. Adding loss function to the branches followed by  1\times 1  or  3\times 3  convolution operation produces the loss  \mathcal{L}^{i},i\in(1\sim 4) .  \mathcal{L}_{In}  is used for supervision of model pruning, and  \mathcal{L}_{De}  is used to supervise the improvement of the feature learning for the model. Most notably, the implementation methods of these two deep supervision (a) and (b) are not the same. The ground truth (GT) is from BraTs19 dataset (brain tumor). The MaxPool2d operation is used for down sampling (d x2, d x4, d x8, d x16).


2.1 Re-designed skip connections



Skip connections (Wu et al., 2020) play an influential role in improving the model’s performance in the deep neural network. It can connect the shallow layer with the deep layer to retain the low-level features, avoiding the model performance degradation when adding multiple layers. We redesign the skip connections in the proposed network, interconnecting the features of each level encoder extracted through a dense revolution block, besides intraconnecting the deep and shallow features via full-scale skip connections. Furthermore, we also perform intraconnection through full-scale skip connections for decoders at different levels. Compared with the state-of-the-art network models (UNet, UNet2+, UNet3+), this redesigned skip connection method has a stronger full-scale information exploration ability and receptive fields of diverse sizes, which can realize high-precision segmentation organs with different sizes.




The proposed model structure is shown in Figure 1 (d). As a UNet-like network, our model is similar to the UNet2+ design, adding six intermediate units, but the skip connections are redesigned. To better understand the model structure, a matrix, as shown in figure 1 (e), composing 5-row and 5-columns cell nodes is used to abstractly represent the model structure units. The first column nodes of the matrix are the model’s encoder, marked as  X_{En}^{i,0},i\in[0,1,2,3,4] . The calculation for the second column unit module is conducted as follows: firstly, upsamples the encoder feature of the deeper level with a two-scale factor; secondly, concatenates with the encoder of the same level on the channel, and finally outputs the final result of the unit using convolution operation. For instance, the encoder unit  X_{In}^{0,1}  is obtained by the convolution calculation after operating the channel concatenation between the same level layer encoder  X_{En}^{0,0}  and the 2-times upsampling of the deeper layer encoder  X_{En}^{1,0} . The other column nodes of the matrix are calculated from two aspects: on the one hand, the feature information of the same level is thoroughly obtained through dense skip connections (interconnections). On the other hand, a chain of intra-decoder skip connections (intraconnections) transmits the high-level semantic information from the smaller-scale decoder layer. For example, the encoder  X_{In}^{0,2}  is calculated via the convolution operation following the channel concatenation of the four feature maps consisting of dense skip interconnections from  X_{En}^{0,0} ,  X_{In}^{0,1} , full-scale skip intraconnection from  X_{En}^{2,0} , and the two-scale factor upsampling of  X_{In}^{1,1} . The final output of the model, decoder  X_{De}^{0,4} , is achieved by the convolution operation and the channel concatenation of the eight feature maps composed of dense skip interconnections from  X_{En}^{0,0} ,  X_{In}^{0,1} ,  X_{In}^{0,2} ,  X_{In}^{0,3}  full-scale skip intraconnections from  X_{En}^{4,0} ,  X_{De}^{3,1} ,  X_{De}^{2,2}  and the two-scale factor upsampling of  X_{De}^{1,3} . The redesigned skip connections make the network more similar between encoder and decoder features at the semantic level than UNet2+ and UNet3+. This similarity can make the optimizer easier to optimize during computation, but also make the model more capable of full-scale feature information exploration from the full-scale aggregated feature maps.




The calculation of each model unit in the matrix is expressed as Eq. 1.







	
 A^{I,J}=\left\{\begin{array}[]{ll}f^{2}\left(p\left(A^{I,0}\right)\right),&J=0\\
f^{2}\left(\left[A^{I,0},u\left(A^{I+1,0}\right)\right]\right),&J=1\\
f^{2}\left(\left[\left[A^{I,j}\right]_{j=0}^{J-1},u\left(A^{I+1,J-1}\right),\left[f\left(u^{J-j}\left(A^{i,j}\right)\right)\right]_{i=I+J,j=0}^{I+2,J-2}\right]\right),&J>1\end{array}\right. 	
	
(1)	





Where  A^{I,J}   (I=[0,1,2,3,4])  represents the calculation results of each model unit. When  J=0 , the first sub-formula defines the calculation method for the first column of node matrix, that is, the calculation method of the model encoder  X_{En}^{i,0},i\in[0,1,2,3,4] . When  J=1 , the second sub-formula is the calculation method of the second column of the matrix. When  J>1   (J\in[2,3,4]) , the third sub-formula is the calculation method of the matrix’s 3, 4, and 5 columns.  P(\cdot)  indicates  2\times 2  Maxpool2d operation meaning downsampling.  u(\cdot)  means to upsample on  2\times , and  u^{n}(\cdot)  means  2^{n}  times upsampling.  [\cdot]  denotes that the feature maps of each unit are concatenated on the channel;  f(\cdot)  represents 1-time sequential operation including Conv2d, BatchNorm2d, and ReLU activation function,  f^{n}(\cdot)  indicates n-times sequential operations.






2.2 Deep supervision



As a training trick, deep supervision was proposed in DSN (Deeply-Supervised Nets) (Lee et al., 2015) in 2014, aiming to get more totally training in shallow layers, which can avoid gradient disappearance and slow convergence. Compared with the conventional deep learning mechanism, deep supervision outputs the result out at the terminal branch of the network while obtaining the result out_m with the same size after operating deconvolution or upsampling on the middle feature map of the network, sequentially, combining out_m and out to train the network jointly. According to this idea, deep supervision applied in UNet2+ and UNet3+ achieve better results than the original structure.




We introduce deep supervision into the proposed model structure to make it operate in two modes (Zhou et al., 2018): 1) accurate mode, wherein the branch output of the model will be averaged to calculate loss; 2) fast mode, which selects the branch with the best result, actually prunes the model (see Sec. 2.4 for details) to improve the speed. As shown in Figure 2, we add the loss function to the eight branches’ output of the proposed UNet#. Specifically, implementation is as follows. The first layer feature maps  {X_{In}^{0,j},j\in[1,2,3]}  and  X_{De}^{0,4}  generated by dense skip interconnections and full-scale skip intraconnections at multiple semantic levels, are followed by the operation of  1\times 1  convolution and ReLU activation function, producing the output results. Then comparing the results with GT calculates the loss  \mathcal{L}_{In}  used to supervise the model for pruning. Additionally, the decoder  X_{De}^{1,3} 
  - rev_ev_58387f97e0fa86a67124d2eb · wrk_0bdb270881abb0b6626de20f · parsed_07816519694ed02e1ee63609 [16000, 24000): ,  X_{De}^{2,2} ,  X_{De}^{3,1} ,  X_{En}^{4,0}  branches followed by a  3\times 3  convolution and ReLU activation function bring the output results. Subsequently, respectively comparing with the GT of the corresponding size after down-scaling (consistent with the size of each output result) calculates the loss value  \mathcal{L}_{De} , realizing the supervision of the model to the improvement of skills for learning hierarchical representations from full-scale feature maps.




Here, we use a mixed loss to calculate the loss value of each branch, which is composed of focal loss (Lin et al., 2017), Laplace smoothing dice loss, and Lovasz hinge loss (Yu and Blaschko, 2018). Mixing loss can bring smooth gradient and handling of class imbalance, which can capture both large-scale and delicate structures with clear boundaries. The mixed segmentation loss  \ell_{seg}  is defined as follows:







	
 \ell_{seg}=0.5*\ell_{fl}+\ell_{lsd}+0.5*\ell_{lh} 	
	
(2)	





Where  \ell_{fl}  is focal loss, defined as follows:







	
 \ell_{fl}=-\alpha(1-\hat{Y})^{\beta}\log(\hat{Y}) 	
	
(3)	





Where  \alpha  and  \beta  are parameters,  \alpha  can control the shared weight of positive and negative samples to the total loss,  \beta  controls the weight of easy classify and difficult classify samples, and Y represents the predicted samples. In the experiment, we specify  \alpha=0.25  and  \beta=2  according to the setting with the best experimental effect in [4].




 \ell_{lsd}  from Eq. 2 is the soft Dice coefficient loss after Laplace smoothing, which can avoid the problem of division by 0 and overfitting, defined as follows:







	
 \ell_{lsd}=1-\frac{2\cdot Y\cdot\hat{Y}+1}{Y+\hat{Y}+1} 	
	
(4)	





Where  Y  is the label,  \hat{Y}  is the predicted sample.




 \ell_{lh}  from Eq. 2 is Lovasz hinge loss, defined as follows:







	
 \ell_{lh}=(1-Y\cdot\hat{Y})_{+} 	
	
(5)	





Where  Y  is the label,  \hat{Y}  is the predicted sample,  (\cdot)_{+}=max(\cdot,0) .




So mathematically, the hybrid segmentation loss can eventually be expressed as Eq. 6:







	
 \begin{split}\ell_{seg}(Y,\hat{Y})=-\frac{1}{N}\sum_{n=1}^{N}\Big(0.5*\left(-\alpha\left(1-\hat{Y}_{n}\right)^{\beta}\log\left(\hat{Y}_{n}\right)\right)+\\
\frac{2\cdot Y_{n}\cdot\hat{Y}_{n}+1}{Y_{n}+\hat{Y}_{n}+1}+0.5*\left(Y_{n}\cdot\hat{Y}_{n}\right)_{+}\Big)\end{split} 	
	
(6)	





Where  Y_{n}\in Y ,  \hat{Y}_{n}\in\hat{Y} , respectively represents the  n-th  tiling GT picture and the tiling prediction probability picture,  N  represents the batch size.



 Refer to caption 
Figure 3: The principle of calculation for classification-guided module. The first layer nodes  X_{In}^{0,j},j\in[1,2,3]  apply CGM in the same way as  X_{De}^{0,4} , , so it is not drawn separately in the picture. The channel number of each node is displayed below the cuboids.




2.3 Classification-guided module



In the process of deep supervision calculation, some noisy information from the shallow layer background will lead to false positives, which will lead to over-segmentation, reducing the segmentation accuracy in the image segmentation task. Therefore, we refer to Huang et al. (2020) and propose a classification-guided module (CGM) applied in deep supervision. This module can classify the input image and judge whether it includes the organs or tissues to be segmented, avoiding the wrong segmentation caused by false positives to a certain extent, and improving the segmentation accuracy.




Different from the CGM structure proposed in UNet3+ (Huang et al., 2020), we propose two different CGM structures and apply them to the eight deep supervision branches of the model. As depicted in Figure 3, the green CGM structure is proposed to be applied in the deep supervision branches  X_{En}^{4,0}  and  X_{De}^{3,1} . Specifically, firstly, concatenates the global semantic features obtained through AdaptiveAvgPool2d and AdaptiveMaxPool2d operations. Then flattens the feature map by Flatten, followed by the sequential operation including BatchNorm1d, Dropout, Linear, ReLU, and one more time of the sequential operation, will get a 2-channel feature map. Finally, using a Softmax activation function generates a 2-dimensional tensor indicating the possibility of whether the input image has organs, which realizes the classification that is optimized by the BCE loss function. Applying the Argmax function yields the final output result composing of 0,1, which is multiplied by the deep supervision branches, and finally gets the branch results after CGM operation. These results rectify some defects of over-segmentation caused by false positives. Considering that the channel number of  X_{De}^{2,2} ,  X_{De}^{1,3} ,  X_{De}^{0,4} , and  {X_{In}^{0,j}},j\in[1,2,3]  six branch feature maps are relatively small, we simplify the CGM structure shown with blue in Figure 3. It includes AdaptiveAvgPool2d, AdaptiveMaxPool2d, Flatten, BatchNorm1d, Dropout, Linear, Softmax, Argmax operations.






2.4 Model pruning



The introduction of deep supervision in our proposed network model makes the model have two operation modes (see Sec. 2.2), in which the fast mode can realize the model pruning function. As shown in Figure 4, the four pruning levels are signified as  L^{i},i\in[1,2,3,4] . During the training phase of the model, the weight calculation includes both forward propagation and back-propagation, while in the test phase, the weight calculation only includes forward propagation calculation. Benefiting from the added deep supervision, the pruned branches of the model will have an impact on the remaining results due to back-propagation in the training stage; differently, they will not impact the output results in the inference stage. In other words, the  L^{4}  level model participates training in the training phase, whose branches to be pruned contribute to the weight back-propagation. Meanwhile, in the inference time, according to the validation results, the model is pruned into the  L^{1} ,  L^{2} , or  L^{3}  level to reduce the network parameters, improving the network speed (Pruning  L^{4} , a full model means no pruning in the inference).



 Refer to caption 
Figure 4: Illustration for the different levels of the proposed UNet# pruning. Training the model with deep supervision prunes the model to  L^{4} ,  L^{3} ,  L^{2}  and  L^{1}  at the inference time. Model pruning  L^{4} (a) indicates no pruning, whereas Model pruning  L^{1} (d) represents the maximum pruning level, and its structure is the same as that of UNet2+ pruning of the same level. The calculation method of loss value  \mathcal{L}  in each pruning level is similar, which takes the average loss value of all branches in the training time. See Figure 2 and Sec. 2.2 for specific diagrams and calculation process.






3 Experiments and results



3.1 Datasets



To evaluate the performance of the proposed model more comprehensively, we consider using datasets with different modalities and organs, specifically including Dsb2018 (Nuclei segmentation) , BraTs19 (Brain tumor segmentation), Lits17 (Liver segmentation) , LIDC-IDRI (Lung 2D segmentation), Luna16 (Lung 3D segmentation), wherein the first four datasets are used for the training and validation of the 2D network model and Luna16 dataset is used for the 3D network model. All these datasets will be separately divided into training set, validation set, and test set in the experiment.






3.2 Evaluation metrics



In our experiments, Dice-Coefficient (DC) and Intersection over Union (IoU) are used as the evaluation metrics of model performance. DC is a set similarity measurement function that calculates the pixel-wise similarity between the predicted image and the GT. IoU is a standard for measuring the accuracy of detecting corresponding objects in a specific dataset, representing the pixel-wise overlap rate or degree of the prediction and GT, namely, their intersection to union ratio.






3.3 Implementation 
  - rev_ev_79a3f627c1429daccdf2bdcd · wrk_7ee17111df84aa4a9782d695 · parsed_d1f17c361081da12145f706c [0, 8000): 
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
  - rev_ev_9a530b370f669bc9230d7619 · wrk_7ee17111df84aa4a9782d695 · parsed_d1f17c361081da12145f706c [8000, 16000):  aforementioned concerns, this study presents a parallel multi-scale diffusion model that employs WNetFormer as its foundation. This model replaces the traditional single branch with parallel structures operating at different scales. This approach facilitates hierarchical multi-scale learning and the integration of additional information from branches at each diffusion stage. The methodology is elaborated in Section 3, and subsequent sections include comparative and ablation experiments carried out on the UAVid[34] and Vaihingen Buildings[35] datasets.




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
  - rev_ev_f34f9a44ae6bff78b1eb6f6f · wrk_7ee17111df84aa4a9782d695 · parsed_d1f17c361081da12145f706c [16000, 24000): iding in remote sensing image segmentation by reducing noise. Our study extends the RNDiff by using it as a baseline and improving denoising performance through a stacked branching approach. Further elaboration on this methodology will be provided in Section 3.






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
  - rev_ev_fc6db9116ffa0d02fe51b1eb · wrk_7ee17111df84aa4a9782d695 · parsed_d1f17c361081da12145f706c [24000, 32000): e restoration procedure. This approach consequently improves the efficacy and resilience of the model in managing scenarios involving multiple categories and varying scales.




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
  - rev_ev_170ef1dc103e3ee7e958596e · wrk_7ee17111df84aa4a9782d695 · parsed_d1f17c361081da12145f706c [32000, 40000): s of our proposed methodology, comprehensive experiments were carried out using the publicly accessible UAVid and Vaihingen segmentation datasets. In this section, an overview of the datasets and experimental setups is presented. Subsequently, comparative experiments were conducted on both datasets, along with a comprehensive presentation of the qualitative outcomes obtained from different comparative methodologies. Subsequently, the datasets were subjected to comprehensive ablation experiments.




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
  - rev_ev_8d3aa4bc34f46f9ffa74ce7d · wrk_7ee17111df84aa4a9782d695 · parsed_d1f17c361081da12145f706c [40000, 48000): B2 Quantitative Results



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
  - rev_ev_16c9ea3421b7c2b66953e638 · wrk_7ee17111df84aa4a9782d695 · parsed_d1f17c361081da12145f706c [48000, 56000): ngs dataset, P-MSDiff shows significant improvements in IoU for small targets such as Moving Car, Static Car, and Human on UAVid, with increases of 2.6%, 2.8%, and 5.6% respectively. This improvement in IoU comes at a reasonable cost compared to the slight decrease observed in the baseline IoU, making it worthwhile. The final mIoU achieved is 68.7%, representing a 1.40% improvement over RNDiff.






IV-C3 Qualitative Results


 Refer to caption 
Fig. 6: The ablation results conducted results on the Vaihingen revealed the impact of various modifications on the performance of the model. These modifications included: the following: (a) RNDiff; (b) Addition of 1/2 scale branch; (c) Addition of 1/2 scale and 1/4 scale branches; (d) Addition of 1/2 scale and 1/4 scale branches along with the CBLA module; (e) Implementation of the CBLA module; (f) Addition of 1/2 scale branch and the CBLA module.


The visual segmentation results on the UAVid dataset, as depicted in Figure 5, align with the quantitative findings. Our proposed method exhibits qualitatively similar segmentation errors to RNDiff in most large-scale categories, with a notable decrease in misidentification rate for the Road classes, avoiding confusion with Clutter scenes. Additionally, in segmenting similar classes like Moving Car and Static Car, P-MSDiff rectifies an error in RNDiff where a single Car may simultaneously include both moving and static states, ensuring each vehicle entity remains independent. This improvement is attributed to the finer-grained information the low-scale branch network captured. This refinement is evident in the segmentation boundaries of various category masks, where, apart from Tree, other classes show logically shaped and bounded visualizations with reduced noise points. Furthermore, from a holistic perspective, our proposed method exhibits smoother transitions at class junctions.




TABLE III: Different settings on Vaihingen dataset.


Backbone	
1/2-Scale Branch	
1/4-Scale Branch	
CBLA	
mIoU	
F1-score	


✓	
-	
-	
-	
92.50	
98.68	


✓	
✓	
-	
-	
92.94	
98.77	


✓	
✓	
✓	
-	
92.79	
98.73	


✓	
✓	
✓	
✓	
93.14	
98.79	


✓	
-	
-	
✓	
93.34	
98.83	


✓	
✓	
-	
✓	
93.90	
98.93	








IV-D Ablation Studies



In this section, ablation studies were conducted on the text structure, with a primary focus on the parallel multi-scale branches and the CBLA module as key points of reference.




IV-D1 Ablation Design



Upon examination of the proposed P-MSDiff algorithm, we attribute its main benefits to the incorporation of the 1/2 scale sub-branch structure and the plug-and-play CBLA module. Table III presents the mean Intersection over Union (mIoU) and F1-score metrics for different structural configurations.




In the context of the binary segmentation task using the Vaihingen dataset, we developed various versions of P-MSDiff structures for conducting ablation studies.




(a) RNDiff: The original network remains unaltered.




(b) P-MSDiff with an added 1/2 scale branch: As depicted in Figure 1, the structure involves the concurrent operation of a sub-branch processing at a 1/2 scale, thereby expanding the fundamental framework of RNDiff.




(c) P-MSDiff with 1/2 scale and 1/4 scale branches: This variation extends the approach described in (b) by incorporating an extra parallel sub-branch at a reduced scale.




(d) P-MSDiff enhanced with 1/2 scale and 1/4 scale branches and the CBLA module: This version replaces the LA module in (c) with the CBLA module.




(e) RNDiff with integrated CBLA module: This setup involves substituting the LA module in RNDiff with the CBLA module.




(f) P-MSDiff with 1/2 scale branch and CBLA Module: This version replaces the LA module in (b) with the CBLA module.




The examination of sub-branch scales indicates that the 1/4 scale sub-branch, responsible for handling very low-resolution mask noise, might not always have a beneficial impact on the segmentation results in the ultimate feature reconstruction.






IV-D2 Result Analysis



A comparison was conducted on the qualitative and quantitative results among various configurations. The outcomes obtained from parallel branches and the CBLA module exhibit a higher level of semantic accuracy in segmentation when contrasted with networks that have a single branch. The statement suggests that the incorporation of parallel branch structures and modules enhances the ability to capture and interpret intricate semantic information present in images. In this architectural framework, parallel branches are dedicated to distinct levels of features and semantic nuances. The CBLA module plays a crucial role in refining and adjusting the representations of local areas by leveraging information from these branches. This process enhances the accuracy of the final model output in delineating subject boundaries and internal structures within images. This configuration offers notable benefits in addressing boundary ambiguity and objects with comparable semantics but varying structures, thereby improving the precision and resilience of segmentation. Furthermore, in qualitative experiments, these configurations demonstrated exceptional performance in terms of mean Intersection over Union (mIoU) and F1-score metrics.




Secondly, the qualitative results of incorporating a 1/4 scale sub-branch suggest that the integration of an extra low-resolution channel brings forth semantic details of secondary elements, such as shadows, vegetation, and terrain associated with buildings. This aspect of performance deterioration is also evident in the quantitative findings. In the optimal network configuration of P-MSDiff with a 1/2 scale branch and the CBLA module, the delineation of building boundaries yields the most favorable outcomes, and the segmentation results closely align with the ground truth labels. While certain segmentation outcomes may contain category errors, the mIoU performance remains state-of-the-art.










V Conclusion



This paper introduces a P-MSDiff network as a solution for semantic segmentation in remote sensing images. The P-MSDiff network effectively captures multi-scale information from input images of various resolutions by employing a multi-branch architecture. By stacking multiple branches within the P-MSDiff module, the network denoises features of images at various resolutions concurrently. This process guarantees the extraction of semantic information and shallow textures during segmentation. The parallel multi-scale information integrates a variety of features, offering a more robust basis for semantic segmentation tasks. Moreover, the CBLA module reconstructs the computational framework of linear multi-head attention by dynamically resetting the adaptive weight allocation of queries within the transformer framework. It dynamically adapts the weights of segmentation masks to account for varying scale information, thereby substantially improving the resilience of the segmentation model. Extensive experiments conducted on the UAVid dataset and the Vaihingen building dataset illustrate the efficacy of the proposed P-MSDiff network in comparison to other contemporary methodologies.




The increasing prevalence of diffusion models in remote sensing land cover analysis is anticipated to expand with additional research. The utilization of high-resolution and hyperspectral imagery poses increased challenges for model implementation. Through continuous research and innovation, it is anticipated that diffusion models will enhance their ability to accommodate diverse remote sensing data, thereby providing more precise and comprehensive geographic information support for the sustainable development of industrial deployment, geological exploration, and satellite detection sectors.






References



      
[1]

Z. Li, F. Liu, W. Yang, S. Peng, and J. Zhou, “A survey of convolutional
neural networks: Analysis, applications, and prospects,” IEEE
Transactions on Neural Networks and Learni
  - rev_ev_49d6b2440f63913583f45d2c · wrk_7ee17111df84aa4a9782d695 · parsed_d1f17c361081da12145f706c [56000, 64000): ng Systems, vol. 33, no. 12, pp.
6999–7019, 2022.



      
[2]

K. O’Shea and R. Nash, “An introduction to convolutional neural networks,”
arXiv preprint arXiv:1511.08458, 2015.



      
[3]

A. Ghosh, A. Sufian, F. Sultana, A. Chakrabarti, and D. De, “Fundamental
concepts of convolutional neural network,” Recent trends and advances
in artificial intelligence and Internet of Things, pp. 519–567, 2020.



      
[4]

A. Krizhevsky, I. Sutskever, and G. E. Hinton, “Imagenet classification with
deep convolutional neural networks,” Advances in neural information
processing systems, vol. 25, 2012.



      
[5]

F. Sultana, A. Sufian, and P. Dutta, “Advancements in image classification
using convolutional neural network,” in 2018 Fourth International
Conference on Research in Computational Intelligence and Communication
Networks (ICRCICN). IEEE, 2018, pp.
122–129.



      
[6]

R. Girshick, J. Donahue, T. Darrell, and J. Malik, “Rich feature hierarchies
for accurate object detection and semantic segmentation,” in
Proceedings of the IEEE conference on computer vision and pattern
recognition, 2014, pp. 580–587.



      
[7]

V. Badrinarayanan, A. Kendall, and R. C. SegNet, “A deep convolutional
encoder-decoder architecture for image segmentation,” arXiv preprint
arXiv:1511.00561, vol. 5, 2015.



      
[8]

B. Hariharan, P. Arbeláez, R. Girshick, and J. Malik, “Simultaneous
detection and segmentation,” in Computer Vision–ECCV 2014: 13th
European Conference, Zurich, Switzerland, September 6-12, 2014, Proceedings,
Part VII 13. Springer, 2014, pp.
297–312.



      
[9]

——, “Hypercolumns for object segmentation and fine-grained localization,”
in Proceedings of the IEEE conference on computer vision and pattern
recognition, 2015, pp. 447–456.



      
[10]

Y. Gong, L. Liu, M. Yang, and L. Bourdev, “Compressing deep convolutional
networks using vector quantization,” arXiv preprint arXiv:1412.6115,
2014.



      
[11]

K. He, X. Zhang, S. Ren, and J. Sun, “Spatial pyramid pooling in deep
convolutional networks for visual recognition,” IEEE transactions on
pattern analysis and machine intelligence, vol. 37, no. 9, pp. 1904–1916,
2015.



      
[12]

S. Ren, K. He, R. Girshick, and J. Sun, “Faster r-cnn: Towards real-time
object detection with region proposal networks,” Advances in neural
information processing systems, vol. 28, 2015.



      
[13]

K. He, G. Gkioxari, P. Dollár, and R. Girshick, “Mask r-cnn,” in
Proceedings of the IEEE international conference on computer vision,
2017, pp. 2961–2969.



      
[14]

J. Long, E. Shelhamer, and T. Darrell, “Fully convolutional networks for
semantic segmentation,” in Proceedings of the IEEE conference on
computer vision and pattern recognition, 2015, pp. 3431–3440.



      
[15]

O. Ronneberger, P. Fischer, and T. Brox, “U-net: Convolutional networks for
biomedical image segmentation,” in Medical Image Computing and
Computer-Assisted Intervention–MICCAI 2015: 18th International Conference,
Munich, Germany, October 5-9, 2015, Proceedings, Part III 18. Springer, 2015, pp. 234–241.



      
[16]

A. Dosovitskiy, L. Beyer, A. Kolesnikov, D. Weissenborn, X. Zhai,
T. Unterthiner, M. Dehghani, M. Minderer, G. Heigold, S. Gelly et al.,
“An image is worth 16x16 words: Transformers for image recognition at
scale,” arXiv preprint arXiv:2010.11929, 2020.



      
[17]

D. Bahdanau, K. Cho, and Y. Bengio, “Neural machine translation by jointly
learning to align and translate,” arXiv preprint arXiv:1409.0473,
2014.



      
[18]

——, “Neural machine translation by jointly learning to align and
translate,” arXiv preprint arXiv:1409.0473, 2014.



      
[19]

K. Choromanski, V. Likhosherstov, D. Dohan, X. Song, A. Gane, T. Sarlos,
P. Hawkins, J. Davis, A. Mohiuddin, L. Kaiser et al., “Rethinking
attention with performers,” arXiv preprint arXiv:2009.14794, 2020.



      
[20]

A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez,
Ł. Kaiser, and I. Polosukhin, “Attention is all you need,”
Advances in neural information processing systems, vol. 30, 2017.



      
[21]

J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, “Bert: Pre-training of deep
bidirectional transformers for language understanding,” arXiv preprint
arXiv:1810.04805, 2018.



      
[22]

J. Xu, S. De Mello, S. Liu, W. Byeon, T. Breuel, J. Kautz, and X. Wang,
“Groupvit: Semantic segmentation emerges from text supervision,” in
Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern
Recognition, 2022, pp. 18 134–18 144.



      
[23]

S. Zheng, J. Lu, H. Zhao, X. Zhu, Z. Luo, Y. Wang, Y. Fu, J. Feng, T. Xiang,
P. H. Torr et al., “Rethinking semantic segmentation from a
sequence-to-sequence perspective with transformers,” in Proceedings of
the IEEE/CVF conference on computer vision and pattern recognition, 2021,
pp. 6881–6890.



      
[24]

J. Chen, Y. Lu, Q. Yu, X. Luo, E. Adeli, Y. Wang, L. Lu, A. L. Yuille, and
Y. Zhou, “Transunet: Transformers make strong encoders for medical image
segmentation,” arXiv preprint arXiv:2102.04306, 2021.



      
[25]

E. Xie, W. Wang, Z. Yu, A. Anandkumar, J. M. Alvarez, and P. Luo, “Segformer:
Simple and efficient design for semantic segmentation with transformers,”
Advances in Neural Information Processing Systems, vol. 34, pp.
12 077–12 090, 2021.



      
[26]

J. Sohl-Dickstein, E. Weiss, N. Maheswaranathan, and S. Ganguli, “Deep
unsupervised learning using nonequilibrium thermodynamics,” in
International conference on machine learning. PMLR, 2015, pp. 2256–2265.



      
[27]

J. Ho, A. Jain, and P. Abbeel, “Denoising diffusion probabilistic models,”
Advances in neural information processing systems, vol. 33, pp.
6840–6851, 2020.



      
[28]

D. Baranchuk, A. Voynov, I. Rubachev, V. Khrulkov, and A. Babenko,
“Label-efficient semantic segmentation with diffusion models,” in
International Conference on Learning Representations, 2021.



      
[29]

J. Wu, R. Fu, H. Fang, Y. Zhang, Y. Yang, H. Xiong, H. Liu, and Y. Xu,
“Medsegdiff: Medical image segmentation with diffusion probabilistic
model,” in Medical Imaging with Deep Learning. PMLR, 2024, pp. 1623–1639.



      
[30]

B. Kolbeinsson and K. Mikolajczyk, “Multi-class segmentation from aerial views
using recursive noise diffusion,” in Proceedings of the IEEE/CVF
Winter Conference on Applications of Computer Vision, 2024, pp. 8439–8449.



      
[31]

L. Wang, R. Li, C. Zhang, S. Fang, C. Duan, X. Meng, and P. M. Atkinson,
“Unetformer: A unet-like transformer for efficient semantic segmentation of
remote sensing urban scene imagery,” ISPRS Journal of Photogrammetry
and Remote Sensing, vol. 190, pp. 196–214, 2022.



      
[32]

Z. Shen, M. Zhang, H. Zhao, S. Yi, and H. Li, “Efficient attention: Attention
with linear complexities,” in Proceedings of the IEEE/CVF winter
conference on applications of computer vision, 2021, pp. 3531–3539.



      
[33]

G. Lovisotto, N. Finnie, M. Munoz, C. K. Mummadi, and J. H. Metzen, “Give me
your attention: Dot-product attention considered harmful for adversarial
patch robustness,” in Proceedings of the IEEE/CVF Conference on
Computer Vision and Pattern Recognition (CVPR), June 2022, pp.
15 234–15 243.



      
[34]

Y. Lyu, G. Vosselman, G.-S. Xia, A. Yilmaz, and M. Y. Yang, “Uavid: A semantic
segmentation dataset for uav imagery,” ISPRS journal of photogrammetry
and remote sensing, vol. 165, pp. 108–119, 2020.



      
[35]

M. Cramer, “The dgpf-test on digital airborne camera evaluation overview and
test design,” Photogrammetrie-Fernerkundung-Geoinformation, pp.
73–82, 2010.



      
[36]

F. Yu and V. Koltun, “Multi-scale context aggregation by dilated
convolutions,” arXiv preprint arXiv:1511.07122, 2015.



      
[37]

Y. Wei, H. Xiao, H. Shi, Z. Jie, J. Feng, and T. S. Huang, “Revisiting dilated
convolution: A simple approach for weakly-and semi-supervised semantic
segmentation,” in Proceedings of the IEEE conference on computer
vision and pattern recognition, 2018, pp. 7268
  - rev_ev_a43c16d986c5139487ca1f95 · wrk_cd89096dba8f7b468b5d00b7 · abs_a9506ffc0195bf6a43802512 [0, 1503): The U-Net style models have been widely used in many applications. A critical step in these models is to reconstruct the lower-level features using a top-down decoder. This reconstruction requires precise fusion of high-level semantics and low-level details. Existing attention-based fusion methods typically derive attention weights from the top-down decoder features (global) alone or the correlation between the top-down decoder features and the bottom-up encoder features (local), then modulate the encoder features using these weights. In this work, we explore a different paradigm: deriving attention weights from the difference between the two feature streams. To this end, we propose two difference-based gating approaches: Feature-difference gating (FDG), which directly uses the absolute difference between global and local features to generate adaptive gating maps, and Entropy-difference gating (EDG), which measures the representational certainty of each stream via information entropy and uses their signed entropy difference to derive the attention weights. Both methods produce coupled gating maps that simultaneously modulate the global and local features. Experiments on different tasks including medical image segmentation, remote sensing image cloud removal and speech separation showed that both methods outperformed existing attention-based fusion methods, and EDG performed better. The results suggested a new paradigm for multi-scale feature fusion in the U-Net style structures.
  - rev_ev_6d7845dec536eec0e3e89fa0 · wrk_5b6048467a1cdcedf3b0dbb9 · abs_f898c34cc4a70a7bffed35b1 [0, 1700): Multi-Task Learning (MTL) in robotics perception systems supports comprehensive 3D spatial scene understanding by integrating semantic segmentation and depth estimation. While Vision Foundation Models (VFMs) are increasingly adopted as robust feature encoders, existing decoding strategies present a critical bottleneck. To address this, we propose DPNeXt, a streamlined multi-scale feature fusion decoder and efficient alternative to the standard Dense Prediction Transformer (DPT). DPNeXt uses dual depthwise separable inverted bottlenecks to improve frozen VFM utilization through fusion-centric decoding and independent task modularization. To further mitigate negative inductive transfer between tasks, we introduce the Multi-Task Boundary Guidance (MTBG) strategy. Unlike prior boundary-aware methods that add fusion modules or gating, MTBG applies symmetric boundary-focused supervision to encourage geometric consistency without extra annotation or inference cost. Experiments on Cityscapes show that DPNeXt-S outperforms prior state-of-the-art (SOTA) MTL models, while DPNeXt-B further improves the overall performance and achieves the best results among the compared methods. On NYUv2, DPNeXt-B also achieves the best semantic segmentation and depth estimation results among the compared methods while requiring substantially fewer trainable parameters than prior large-scale MTL models. Compared with the standard DPT, DPNeXt-S reduces trainable parameters by 78.6% and achieves the fastest inference speed among the compared models on resource-constrained laptop hardware. The source code, model checkpoints, and a demo video will be made available at https://github.com/kangjehun/DPNeXt.
  - rev_ev_ecc5edc8bc39efb9dedf5fd7 · wrk_04b62ec014785d42cc78ee55 · abs_56ec0b38b0677976a2413e24 [0, 1748): Pleural effusion semantic segmentation can significantly enhance the accuracy and timeliness of clinical diagnosis and treatment by precisely identifying disease severity and lesion areas. Currently, semantic segmentation of pleural effusion CT images faces multiple challenges. These include similar gray levels between effusion and surrounding tissues, blurred edges, and variable morphology. Existing methods often struggle with diverse image variations and complex edges, primarily because direct feature concatenation causes semantic gaps. To address these challenges, we propose the Dual-Branch Interactive Fusion Attention model (DBIF-AUNet). This model constructs a densely nested skip-connection network and innovatively refines the Dual-Domain Feature Disentanglement module (DDFD). The DDFD module orthogonally decouples the functions of dual-domain modules to achieve multi-scale feature complementarity and enhance characteristics at different levels. Concurrently, we design a Branch Interaction Attention Fusion module (BIAF) that works synergistically with the DDFD. This module dynamically weights and fuses global, local, and frequency band features, thereby improving segmentation robustness. Furthermore, we implement a nested deep supervision mechanism with hierarchical adaptive hybrid loss to effectively address class imbalance. Through validation on 1,622 pleural effusion CT images from Southwest Hospital, DBIF-AUNet achieved IoU and Dice scores of 80.1% and 89.0% respectively. These results outperform state-of-the-art medical image segmentation models U-Net++ and Swin-UNet by 5.7%/2.7% and 2.2%/1.5% respectively, demonstrating significant optimization in segmentation accuracy for complex pleural effusion CT images.

### NP-2 · 文献比较评审预算已耗尽，尚不能作出新颖性判断

将光谱特征与地形特征融合构建遥感影像用于耕地提取，通过信息互补改善识别效果。

**Reviewer 裁定：** 文献比较评审预算已耗尽，尚不能作出新颖性判断  
**裁定理由：** 现有保留判断未能确认目标方案的关键特征。部分文献支持其他领域中光谱与其他数据的融合，或报告融合带来的效果，但融合对象并非地形特征，应用任务也不是耕地提取；其余材料对目标特征的关系为未知，不能据此认定存在差异。没有一篇已评审文献被确认披露“仅光谱”与“光谱加地形”两种影像方案用于耕地提取的完整组合，也没有证据足以判断该组合是否已由其他文献公开。因此目前无法可靠裁定该查新点的新颖性。  
**置信度：** 0.96  
**报告摘要：** 已有研究在不同任务中融合多源数据或特征，例如局地气候区分类中的SAR与多光谱数据融合、矿物分割中的电子显微镜图像与EDS光谱融合，以及多源光谱数据的插值整合。这些工作与本查新点在利用多类信息构建输入或改善识别方面有一般性关联，但其融合对象和应用任务均不同，未能确认其采用光谱与地形特征融合进行耕地提取，也未披露仅光谱与光谱—地形两种影像方案的对照。因此，现有材料不足以判断该具体方案是否具有新颖性。  
**未完成原因：** 文献比较评审预算已耗尽，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_2ac1f612e54c16f122d52f08：已读材料可确认该文献将SAR与多光谱数据按波段组处理，提取各组图像特征后拼接用于局地气候区分类，并报告融合策略改善该任务表现；背景部分也提及利用SAR与多光谱的互补信息。材料未显示仅用光谱特征与融合光谱、地形特征的耕地提取方案，也未确认地形特征参与融合或与光谱特征互补。
F1：原文说明该方法按SAR和多光谱波段分组并拼接特征用于局地气候区分类，但未说明光谱单独方案与光谱—地形融合方案的对照，也未涉及耕地提取；因此不足以判断该特征。
F2：原文提及SAR与多光谱数据的互补信息，并描述按波段组提取、拼接特征；但没有确认地形特征参与融合或光谱与地形之间的信息互补机制，因此不足以判断该特征。 (cards: card_f2fa1895ebb09b442e383303)
  - wrk_efc502c972bba1712423cbae：已读摘要及正文片段确认，该文提出以插值统一不同多光谱/高光谱数据的光谱波长与分辨率，并将处理后的数据用于语义分割；材料可用于比较其光谱数据预处理与多源光谱融合机制。已读内容未确认地形特征参与融合，也未确认耕地提取任务或光谱与地形信息互补机制，因此相关比较仍有限。
F1：正文说明作者通过插值将多源光谱数据转换为统一数据集，并用于语义分割；但已读材料未确认仅光谱与光谱加地形两种方案的对照，也未确认耕地提取，故不足以判断该特征。
F2：作者提出的融合机制是对不同来源的多光谱/高光谱数据进行插值与聚合；已读材料没有确认地形特征参与融合或光谱与地形信息互补，故不足以判断该特征。 (cards: card_701d200f7073f6d8ac5b8132)
  - wrk_741924d294780e1ac9505a95：已读摘要及正文材料可确认该文提出并实验评估了将BSE图像与稀疏、点位EDS光谱数据构成联合图并用GAT融合，以改善矿物分割；还报告了仅用BSE的UNet基线及不同EDS比例下的结果。材料未涉及耕地提取、遥感光谱与地形特征，也未披露目标特征所述的两种耕地影像方案，因此只能用于多模态融合的一般机制比较，不能确认目标特征的具体方案。
F1：原文说明该文以BSE图像和EDS光谱进行矿物分割，并将仅用BSE的UNet作为基线；但未说明构建仅含光谱与融合光谱、地形特征的耕地提取影像方案，故不足以判断该具体特征。
F2：原文直接说明BSE图像与EDS光谱提供不同信息，并通过联合图和GAT融合；实验还报告融合数据改善矿物分割表现，确认了异质图像与光谱信息融合及其互补效用的一部分机制。但其光谱是化学成分测量而非地形特征，任务也不是耕地提取，目标特征所需的光谱—地形组合及相应条件未确认。 (cards: card_923e6cadad227bff57a50bf9)
  - wrk_a6b82b652e8dc2e3045f07bf：已读摘要确认该文将全局宏观诊断信号与光谱数据输入多模态融合注意力网络，并以卷积提取光谱表示、通过多头自注意力进行跨模态交互，用于重建等离子体温度剖面。材料可支持对一般多源融合机制作有限比较；但未涉及遥感影像、地形特征、耕地提取，也未确认仅用光谱与融合输入的对照方案或信息互补效果。
F1：摘要说明该文融合全局诊断信号与光谱数据以预测温度剖面，但没有说明构建仅含光谱与融合光谱、地形特征的影像方案，也未涉及耕地提取；因此不足以判断该特征。
F2：摘要确认该文将光谱表示与全局诊断特征进行跨模态交互，表明存在多源特征融合；但未说明融合对象是地形特征，也未确认其作用是实现信息互补，故仅能确认一般融合机制的一部分，必要条件仍未证实。 (cards: card_7106149b9620f420c0c33554)
  - wrk_99e7c05324ab4a162f9ddb4f：已读摘要确认 SpecZoo 面向天文光谱分析，并将多波段/多模态数据融合列为平台功能；这可用于有限比较其涉及光谱数据融合。摘要未说明融合对象包含地形特征、构建用于耕地提取的影像方案，或融合所实现的信息互补机制，因此这些具体关系仍无法由已读材料判断。
F1：摘要将 SpecZoo 描述为天文光谱可视化与分析平台，并提及多波段/多模态数据融合；但未说明构建光谱单独及光谱与地形融合的影像方案，也未说明耕地提取用途，故该特征的关键机制和必要条件无法确认。
F2：摘要确认平台具有多波段/多模态数据融合功能，但未交代融合是否涉及地形特征，也未说明其通过光谱与地形信息互补实现识别改善；因此不足以判断该特征。 (cards: card_c1b7880315c17de167396946)
  - wrk_71f27ef088a193ca636434a5：已读摘要可用于有限比较：该文提出超低剂量光谱CT重建框架，结合直接图像重建与投影域去噪结果，并融合多能投影形成全光谱结构参考；但摘要未涉及耕地提取、地形特征或仅光谱与光谱—地形两种影像方案，不能据此确认这些机制在全文中的情况。
F1：摘要说明该文针对光谱CT重建，并结合图像重建与投影域去噪结果、融合多能投影形成全光谱图像；未说明耕地提取或仅光谱与光谱—地形两种影像方案，故无法确认该特征。
F2：摘要确认该文采用互补特征构造及多能投影融合，但所述信息来自CT重建中的图像重建、投影域去噪和多能投影；未确认光谱与地形特征的融合及其互补关系，故无法判断该特征。 (cards: card_c0cd2dabc6bd628fd0295e19)

**原文核验证据：**
  - rev_ev_0abcfc418b23b95f272b91a5 · wrk_2ac1f612e54c16f122d52f08 · parsed_320ec9d2db66b850c3a7c26a [0, 8000): 
Band Prompting Aided SAR and Multi-Spectral Data Fusion Framework for Local Climate Zone Classification



Haiyan Lan1,
Shujun Li1,
Mingjie Xie2,
Xuanjia Zhao1,
Hongning Liu3,

Pengming Feng4,
Dongli Xu5,
Guangjun He4,
Jian Guan1∗
††thanks: *˜Corresponding author.
Affiliation: 1College of Computer Science and Technology, Harbin Engineering University, Harbin, China

2School of Astronautics, Beihang University, Beijing, China

3School of Software, Dalian University of Technology, Dalian, China

4State Key Laboratory of Space-Ground Integrated Information Technology, Beijing, China

5Independent Researcher



Abstract

    
Local climate zone (LCZ) classification is of great value for understanding the complex interactions between urban development and local climate.
Recent studies have increasingly focused on the fusion of synthetic aperture radar (SAR) and multi-spectral data to improve LCZ classification performance. However, it remains challenging due to the distinct physical properties of these two types of data and the absence of effective fusion guidance.
In this paper, a novel band prompting aided data fusion framework is proposed for LCZ classification, namely BP-LCZ, which utilizes textual prompts associated with band groups to guide the model in learning the physical attributes of different bands and semantics of various categories inherent in SAR and multi-spectral data to augment the fused feature, thus enhancing LCZ classification performance.
Specifically, a band group prompting (BGP) strategy is introduced to align the visual representation effectively at the level of band groups, which also facilitates a more adequate extraction of semantic information of different bands with textual information.
In addition, a multivariate supervised matrix (MSM) based training strategy is proposed to alleviate the problem of positive and negative sample confusion by completing the supervised information.
The experimental results demonstrate the effectiveness and superiority of the proposed data fusion framework.

  



Index Terms: 
Data fusion, Local climate zone (LCZ) classification, Deep learning, Prompt learning




I Introduction



Local climate zone (LCZ) classification plays a crucial role in urban environment research such as urban heat island (UHI) and urban planning, by providing an objective and culturally agnostic classification scheme of urban and natural landscapes [1].
According to the surface structure, surface cover and human activities, LCZ scheme introduces 17 classes, including 10 built types and 7 land cover types [2]. The standardized taxonomy provided by LCZ scheme has led to its increasing application across a wide range of urban-related studies, such as population density estimation, disaster mitigation and infrastructure planning [3, 4].




Recently, several studies [5, 6, 7, 8] make efforts to fuse the multimodal remote sensing data, e.g., SAR and multi-spectral, to enhance LCZ classification performance by exploiting their complementary information [9].
Among them, both [5] and [7] employ band grouping techniques to facilitate the fusion of multimodal features.
However, the lack of effective guidance in these approaches prevents the adequately capture of the distinct physical properties of each modality, limiting the ultimate classification performance.
Interestingly, recent studies in visual representation, such as [10] and [11], can address a similar problem of limited visual feature.
These methods, which introduce text data with visual data, have shown promising results in visual recognition and classification tasks.



 Refer to caption 
Fig. 1: The overall framework of the proposed method, which consists of four steps, i.e., band grouping, band group prompting (BGP), multivariate supervised matrix (MSM) and classification. BGP is used to align image features and text features during training, so as to guide the model to learn the physical attributes of different bands and semantics of different categories contained in SAR and multi-spectral data to augment the feature fusion. MSM is used to alleviate the positive and negative sample confusion problem.



Building on recent advancements, this paper explores the use of textual prompts to aid in multimodel remote sensing data (i.e., SAR and multi-spectral) fusion.
Inspired by [5] and [12], we first divide multiple bands of SAR and multi-spectral data into different band groups based on their physical characteristics, while each group is processed separately by dedicated image encoders for better band information extraction. Then, the band and semantic information are introduced via textual prompts to guide the extraction of visual features from different bands and modalities, enabling the fused features that can reflect band characteristics and semantic content accurately. Specifically, a band group prompting (BGP) strategy is proposed, which generates customized textual prompts for each band group and aligns textual prompts and band groups within a unified feature space. It allows the model to extract visual representation guided by band-specific and semantic information, using textual prompts associated with band groups and LCZ categories.




In addition, following [12], we jointly train the image encoder and text encoder to predict the correct pairings of a batch of input image-text training samples. However, [12] only treats the diagonal elements of the similarity matrix as positive samples and others as negative samples, due to the image-text pairs used in the [12] are one-to-one correspondence, which is suboptimal for the LCZ classification task with customized textual prompts for each band group. Therefore, a multivariate supervised matrix (MSM) based training strategy is introduced in our study to alleviate the problem of positive and negative sample confusion.




In summary, this paper proposed a band prompting aied SAR and multi-spectral data fusion framework for LCZ classification, namely BP-LCZ, which consists of two main contributions, i.e., BGP strategy and MSM based training strategy. Specifically, BP-LCZ first utilizes BGP strategy to guide the model in learning the physical attributes of different bands and semantics of various categories inherent in SAR and multi-spectral data to augment the fused feature. Then, MSM based training strategy is introduced to complete the supervised information, thus enhancing LCZ classification performance.






II Methodology



To utilize and fuse the information of different bands in SAR and multi-spectral data, we introduce a band prompting aided data fusion framework for LCZ classification. The overall framework of our proposed method is illustrated in Fig. 1, which is mainly composed of four steps, i.e., band grouping, band group prompting strategy, multivariate supervised matrix based training strategy and classification.




TABLE I: Examples of the extended description used to replace the LCZ class name in prompt template. Here, only three LCZ categories are given to illustrate that the extended descriptions have more detailed category information.




ID	
Class Name	
Extended Description	




1	
compact high-rise	
dense clusters of vertical edifices with limited spatial gaps, representing urban centers	


9	
sparsely built	
areas with minimal building density, characterized by isolated structures and significant open spaces	


G	
water	
bodies of water such as rivers, lakes, or seas, appearing as uniform blue areas on images	







II-A Band Grouping



In order to better utilize the rich band information in SAR and multi-spectral data, our approach first separates the data into different band groups based on the physical properties of the different bands. Following [5] and [13], we also divide SAR and multi-spectral data into 7 different groups according the spectral characteristics of different bands. Specifically, SAR data is divided into 3 band groups, i.e., 1st, 2nd and 5th bands for VH group, 3rd,
  - rev_ev_7ba08e22c533f87acba9226f · wrk_2ac1f612e54c16f122d52f08 · parsed_320ec9d2db66b850c3a7c26a [8000, 16000):  4th and 6th bands for VV group, and 7th and 8th bands for PolSAR group. As for multi-spectral data, it is divided into 4 band groups, i.e., 1st, 2nd and 3rd band for RGB group, 4th, 5th, 6th and 8th bands for VRE group, 7th band fo NIR group, and 9th and 10th band for SWIR group.
Let  \ddot{\bf{X}}  and  \tilde{\bf{X}}\in\mathbb{R}^{H\times W\times C}  denote the input SAR and multi-spectral data, respectively. Here,  H ,  W  and  C  represent the height, width and channels of the input data, respectively. After band grouping, the input SAR and multi-spectral data are divided into the set of band groups  \{{\bf{X}}_{i}\in\mathbb{R}^{H\times W\times C_{i}}\}_{i=1}^{n} , where  n  means the total number of band groups, i.e.,  n=7  in this work.  {\bf{X}}_{i}  indicates the  i -th band group.






II-B Band Group Prompting Strategy



II-B1 Prompt Design for Band Groups



We generate textual prompt  {\bf{t}}_{i}  for each band group  {\bf{X}}_{i}  by using specially designed prompt template, which can be formalized as “a photo of a {class} with {group} bands”. Here, {class} indicates the category information, and {group} represents the band group information. In this paper, the category information is described empirically in an extended description instead of the simple class name or index, as shown in Table I. Whereas the band group information is described with the name of the band grouping, e.g., using “red green blue”, “vegetation red edge”, “near infrared”, “short wave infrared”, “vh”, “vv” and “pol” to represent the RGB, VRE, NIR, SWIR, VH, VV, and PolSAR band groups, respectively. Specifically, taking the RGB band group with the category of water as an example, the generated textual prompt is “a photo of a bodies of water such as rivers, lakes, or seas, appearing as uniform blue areas on images with red green blue bands”. In this way, the prompts for different band groups are generated.






II-B2 Feature Extraction



For each band group, we employ the image-text dual-encoder scheme to obtain the features of the two modalities separately. Specifically, given a band group  {\bf{X}}_{i}  and the corresponding textual prompt  {\bf{t}}_{i} , the image feature  {\bf{I}}_{i}  and text feature  {\bf{T}}_{i}  are extracted as follows:




	
 {\bf{I}}_{i}=E_{m}({\bf{X}}_{i}) 	
	
(1)	





	
 {\bf{T}}_{i}=E_{t}({\bf{t}}_{i}) 	
	
(2)	


where  E_{m}(\cdot)  and  E_{t}(\cdot)  represent the image encoder and text encoder, respectively. Thus, the set of image features  \mathcal{I}_{i}=[{\bf{I}}_{i}^{1},{\bf{I}}_{i}^{2},\cdots,{\bf{I}}_{i}^{B}]  and text features  \mathcal{T}_{i}=[{\bf{T}}_{i}^{1},{\bf{T}}_{i}^{2},\cdots,{\bf{T}}_{i}^{B}]  for the  i -th band group among a batch of input data are obtained. Here,  B  represents the batch size.
After that,  \mathcal{I}_{i}  and  \mathcal{T}_{i}  are normalized and then multiplied directly to calculate the cosine similarity to obtain image-text similarity matrix  {\bf S}_{i}\in\mathbb{R}^{B\times B}  and text-image similarity matrix  \hat{\bf S}_{i}\in\mathbb{R}^{B\times B} . Then, we weight and fuse the similarity matrices of each band group to obtain the final similarity matrices  {\bf S}  and  \hat{\bf S}  for model training as




	
 {\bf S}=\alpha\sum_{i}^{n}{\bf S}_{i} 	
	
(3)	





	
 \hat{\bf S}=\alpha\sum_{i}^{n}\hat{\bf S}_{i} 	
	
(4)	


where  {\alpha}  denotes the weighting coefficient.








II-C Multivariate Supervised Matrix Based Training Strategy



Considering that the categories in a batch of data may be the same and actual positive sample pairs may appear in the off-diagonal position of the similarity matrix, the multivariate supervised matrix (MSM) based training strategy is proposed to complete the real positive samples in the supervised matrix, thereby enhancing the model’s performance.




Specifically, we first construct the supervised matrix  {\bf W}\in\mathbb{R}^{B\times B}  based on the categories of the training data for each batch, as follows:




	
 {\bf W}_{j,k}=\begin{cases}1,\quad&\text{if}\quad y^{*}_{j}=y^{*}_{k}\\
0,\quad&\text{otherwise}\end{cases} 	
	
(5)	


where  {y^{*}}  denotes the label of the sample, and the range of  {j}  and  {k}  is  [1,B] . Here, the positions with the value of 1 in the supervised matrix are considered as positive samples and other positions are considered as negative samples.
After obtaining the supervised matrix  {\bf W}  and the similarity matrices  {\bf S}  and  \hat{\bf S} , the image-text based contrastive learning loss function  L_{con}  is formulated, as follows:




	
 L_{con}=(L_{i2t}+L_{t2i})/2 	
	
(6)	


where  L_{i2t}  and  L_{t2i}  denote the image-text and text-image loss functions respectively, as follows:




	
 L_{i2t}=BCE(\sigma({\bf S}),{\bf W}) 	
	
(7)	





	
 L_{t2i}=BCE(\sigma(\hat{\bf S}),{\bf W}) 	
	
(8)	


where  BCE(\cdot)  represents binary cross-entropy loss function, and  \sigma(\cdot)  is the Sigmoid function.






II-D Classification



After acquiring the image features for each band group, our approach concatenates them for feature fusion and feeds them into the classifier  {\bf\mathcal{D}} . The fused feature  {\bf I}  is obtained as follows:




	
 {\bf I}=Concat([{\bf I}_{1},{\bf I}_{2},\cdots,{\bf I}_{n}]) 	
	
(9)	


Thus, we can obtain the predicted labels as  \hat{{\bf c}}={\bf\mathcal{D}}({\bf I}) . Then, the total loss function  L  is constructed with two types of loss, i.e, classification loss  L_{cls}  and contrastive learning loss  L_{con} , denoted as:




	
 L=L_{cls}+\beta*L_{con} 	
	
(10)	


where  {\beta}  is the penalty parameter to balance these two types of loss. The classification loss is formulated as:




	
 L_{cls}=CE(\hat{{\bf c}},{\bf c^{*}}) 	
	
(11)	


where  CE(\cdot)  denotes the cross-entroy loss function, and  {\bf c^{*}}  is the ground truth for classification.








III Experiments



III-A Experimental Setup



Dataset: The So2Sat LCZ42 dataset [14] is adopted for performance evaluation, which contains paired SAR and multi-spectral image patches from Sentinel-1 and Sentinel-2 satellites, respectively, with 17 LCZ categories. All the image patches are 32 \times 32 pixels, whereas the number of channels for SAR and multi-spectral image patches are 8 and 10, respectively. In this dataset, images are collected from different cities around the world. Thus, in order to avoid category imbalance and domain shift due to geographic bias, we reorganized the dataset for the experiments from the training set. Specifically, following [5], we randomly selected 1306 samples for each category to construct training set and 12117 samples as the test set, and there are no intersections between the training and test sets.




Implementation:
In our experiments, the models are trained for 200 epochs, where the learning rate is set to be 0.0001 and the batch size is 32.
Stochastic gradient descent (SGD) [15] is used as the optimizer, and the momentum and weight decay are set to be 0.9 and 0.002, respectively. The hyperparameters  {\alpha}  and  {\beta}  are set to 0.25 and 2. For ease of reproduction, the random seed is fixed at 47.
Overall accuracy (OA) and Kappa coefficient are used as the evaluation metrics following [13].






III-B Results



III-B1 Performance Comparison



To validate BP-LCZ for feature fusion to enhance LCZ classification performance, we adopt it for performance comparison with ResNet [16], ResNeXt [17], ConvNeXt [18], DenseNet121 [19], ExViT [20] and EB-CNN [5]. Among these methods, ResNet, ResNeXt, DenseNet121 and ConvNeXt are methods commonly used in natural images, EB-CNN and ExViT are methods used in remote sensing images. Our BP-LCZ is adopted in EB-CNN and ExViT to show its advantages, denoted as EB-CNN (BP-LCZ) and ExViT (BP-LCZ), respectively.




TABLE II: Performance comparison with the different models.



Method	
OA (%)	
Kappa (%)	


ResNet50 [16]	
51.14	
47.10	


ResNeXt [17]	
53.68	
49.69	


ConvNeXt [18]	
62.84	
59.49	


DenseNet121 [19]	
64.74	
61.
  - rev_ev_d1842869148acf7b087a21f6 · wrk_2ac1f612e54c16f122d52f08 · parsed_320ec9d2db66b850c3a7c26a [16000, 24000): 68	


ExViT [20]	
77.21	
75.10	


ExViT (BP-LCZ)	
79.85 (+2.64)	
77.91 (+2.81)	


EB-CNN [5]	
79.29	
77.39	


EB-CNN (BP-LCZ)	
86.69 (+7.40)	
85.40 (+8.01)	





As illustrated in Table II, OA and Kappa coefficient of ResNet50, ResNeXt, DenseNet121 and ConvNeXt are notably lower than those of ExVit and EB-CNN, indicating that models designed for natural images are not well-suited for remote sensing image analysis. By integrating the BP-LCZ strategy into ExViT and EB-CNN, we observed a substantial improvement, with OA increasing by 2.64% and 7.40%, and the Kappa coefficient improving by 2.81% and 8.01%, respectively.
These results demonstrate that BP-LCZ can effectively achieve the fusion of SAR and multi-spectral data through band grouping, and further refine visual representations using textual prompts, thereby enhancing feature fusion and overall performance.



 Refer to caption 
Fig. 2: Confusion matrix of the classification results from EB-CNN with the proposed BP-LCZ method.


As depicted in Fig. 2, built types (e.g., compact middle-rise) and land cover types (e.g., dense tree) exhibit more misclassification within their respective types. This observation indicates that the distinction between built-type and land cover-type is more pronounced than the distinction within each type of categories.
In addition, we randomly selected 70 samples per class for t-SNE visualization, where Fig. 3 (a) refers to EB-CNN and Fig. 3 (b) represents EB-CNN (BP-LCZ). Our strategy can better distinguish the categories in the red circles and the same category is more concentrated, indicating the effectiveness of our method.



 Refer to caption 
Fig. 3: The t-SNE visualization of EB-CNN and EB-CNN (BP-LCZ).


TABLE III: Results of ablation study.



BGP	
MSM	
OA (%)	
Kappa (%)	




✗	
✗	
79.29	
77.39	


✓	
✗	
86.15	
84.81	


✓	
✓	
86.69	
85.40	







III-B2 Ablation Study



To validate the effectiveness of each component of our method, we conducted ablation experiments using EB-CNN as the baseline. As presented in Table III, the introduction of the BGP strategy led to improvements of 6.86% in OA and 7.42% in the Kappa coefficient compared to the baseline, indicating that band prompting effectively exploits band-specific and semantic information. Furthermore, the introduction of the MSM-based training strategy contributed an additional increase of 0.54% in OA and 0.59% in the Kappa coefficient, demonstrating that the multivariate supervised matrix effectively mitigates the impact of negative samples, thereby reducing their potential to mislead the model.










IV Conclusion



In this paper, we presented a novel band prompting based SAR and multi-spectral data fusion framework, namely BP-LCZ, for LCZ classification. In which, a BGP strategy was introduced to facilitate SAR and multi-spectral fusion by extracting semantic information from different bands more efficiently through textual prompts and images alignment. In addition, a MSM strategy was proposed to alleviate the positive and negative sample confusion problem. The experimental results demonstrate the effectiveness and robustness of the proposed method. However, this work still faces the challenge of domain shift caused by geographical variations. Thus, we will try to tackle the domain shift issue to further enhance classification performance in future work.






References



      
[1]

Jun Yang, Yichen Wang, Chunliang Xiu, Xiangming Xiao, Jianhong Xia, and Cui Jin,


“Optimizing Local Climate Zones to Mitigate Urban Heat Island Effect in Human Settlements,”


Journal of Cleaner Production, vol. 275, pp. 123767, 2020.



      
[2]

Fan Huang, Sida Jiang, Wenfeng Zhan, Benjamin Bechtel, Zihan Liu, Matthias Demuzere, Yuan Huang, Yong Xu, Lei Ma, Wanjun Xia, et al.,


“Mapping Local Climate Zones for Cities: A Large Review,”


Remote Sensing of Environment, vol. 292, pp. 113573, 2023.



      
[3]

Narein GR Perera and Rohinton Emmanuel,


“A “Local Climate Zone” based Approach to Urban Planning in Colombo, Sri Lanka,”


Urban Climate, vol. 23, pp. 188–203, 2018.



      
[4]

Ayman Aslam and Irfan Ahmad Rana,


“The Use of Local Climate Zones in the Urban Environment: A Systematic Review of Data Sources, Methods, and Themes,”


Urban Climate, vol. 42, pp. 101120, 2022.



      
[5]

Pengming Feng, Youtian Lin, Jian Guan, Yan Dong, Guangjun He, Zhenghuan Xia, and Huifeng Shi,


“Embranchment CNN based Local Climate Zone Classification Using SAR and Multispectral Remote Sensing Data,”


in Proc. International Geoscience and Remote Sensing Symposium (IGARSS). IEEE, 2019, pp. 6344–6347.



      
[6]

Lin Zhou, Zhenfeng Shao, Shugen Wang, and Xiao Huang,


“Deep Learning-based Local Climate Zone Classification Using Sentinel-1 SAR and Sentinel-2 Multispectral Imagery,”


Geo-Spatial Information Science, vol. 25, no. 3, pp. 383–398, 2022.



      
[7]

Jakob Gawlikowski, Michael Schmitt, Anna Kruspe, and Xiao Xiang Zhu,


“On the Fusion Strategies of Sentinel-1 and Sentinel-2 Data for Local Climate Zone Classification,”


in Proc. International Geoscience and Remote Sensing Symposium (IGARSS). IEEE, 2020, pp. 2081–2084.



      
[8]

Pengming Feng, Youtian Lin, Guangjun He, Jian Guan, Jin Wang, and Huifeng Shi,


“A Dynamic End-to-End Fusion Filter for Local Climate Zone Classification Using SAR and Multi-Spectrum Remote Sensing Data,”


in Proc. International Geoscience and Remote Sensing Symposium (IGARSS). IEEE, 2020, pp. 4231–4234.



      
[9]

Antonio Mazza, Matteo Ciotola, Giovanni Poggi, and Giuseppe Scarpa,


“Synergic Use of SAR and Optical Data for Feature Extraction,”


in Proc. International Geoscience and Remote Sensing Symposium (IGARSS). IEEE, 2023, pp. 2061–2064.



      
[10]

Xin Yuan, Zhe Lin, Jason Kuen, Jianming Zhang, Yilin Wang, Michael Maire, Ajinkya Kale, and Baldo Faieta,


“Multimodal Contrastive Training for Visual Representation Learning,”


in Proc. IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2021, pp. 6995–7004.



      
[11]

Longhui Wei, Lingxi Xie, Wengang Zhou, Houqiang Li, and Qi Tian,


“MVP: Multimodality-Guided Visual Pre-Training,”


in Proc. European Conference on Computer Vision (ECCV). Springer, 2022, pp. 337–353.



      
[12]

Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry, Amanda Askell, Pamela Mishkin, Jack Clark, et al.,


“Learning Transferable Visual Models from Natural Language Supervision,”


in Proc. International Conference on Machine Learning (ICML). PMLR, 2021, pp. 8748–8763.



      
[13]

Guangjun He, Zhe Dong, Jian Guan, Pengming Feng, Shichao Jin, and Xueliang Zhang,


“SAR and Multi-Spectral Data Fusion for Local Climate Zone Classification with Multi-Branch Convolutional Neural Network,”


Remote Sensing, vol. 15, no. 2, pp. 434, 2023.



      
[14]

Xiao Xiang Zhu, Jingliang Hu, Chunping Qiu, Yilei Shi, Jian Kang, Lichao Mou, Hossein Bagheri, Matthias Häberle, Yuansheng Hua, Rong Huang, et al.,


“So2Sat LCZ42: A Benchmark Dataset for Global Local Climate Zones Classification,”


arXiv preprint arXiv:1912.12171, 2019.



      
[15]

Léon Bottou,


“Large-Scale Machine Learning with Stochastic Gradient Descent,”


in Proc. International Conference on Computational StatisticsParis France (COMPSTAT), 2010, pp. 177–186.



      
[16]

Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun,


“Deep Residual Learning for Image Recognition,”


in Proc. IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016, pp. 770–778.



      
[17]

Saining Xie, Ross Girshick, Piotr Dollár, Zhuowen Tu, and Kaiming He,


“Aggregated Residual Transformations for Deep Neural Networks,”


in Proc. IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2017, pp. 1492–1500.



      
[18]

Zhuang Liu, Hanzi Mao, Chao-Yuan Wu, Christoph Feichtenhofer, Trevor Darrell, and Saining Xie,


“A ConvNet for the 2020s,”


in Proc. IEEE Conference on Compute
  - rev_ev_0817ed320f42cf7b61495a9b · wrk_efc502c972bba1712423cbae · parsed_e64e6278829ca31ec1dd8b17 [0, 8000): 
Spectral Image Data Fusion for Multisource Data Augmentation

Journal: "Preprint. Under review"


Roberta Iuliana LUCA

Note: Faculty of Mathematics and Computer Science, Transilvania University of Bra


s	


,	

ov, Romania, e-mail: roberta.luca@student.unitbv.ro

  
Alexandra BĂICOIANU

Note: Department of Mathematics and Computer Science, Transilvania University of Braşov, Romania, e-mail: a.baicoianu@unitbv.ro

  
Ioana Cristina PLAJER∗,

Note: $ˆ*$ Corresponding author, Department of Mathematics and Computer Science, Transilvania University of Braşov, Romania, e-mail: ioana.plajer@unitbv.ro



Abstract

    
Multispectral and hyperspectral images are increasingly popular in different research fields, such as remote sensing, astronomical imaging, or precision agriculture. However, the amount of free data available to perform machine learning tasks is relatively small. Moreover, artificial intelligence models developed in the area of spectral imaging require input images with a fixed spectral signature, expecting the data to have the same number of spectral bands or the same spectral resolution. This requirement significantly reduces the number of usable sources that can be used for a given model. The scope of this study is to introduce a methodology for spectral image data fusion, in order to allow machine learning models to be trained and/or used on data from a larger number of sources, thus providing better generalization. For this purpose, we propose different interpolation techniques, in order to make multisource spectral data compatible with each other. The interpolation outcomes are evaluated through various approaches. This includes direct assessments using surface plots and metrics such as a Custom Mean Squared Error (CMSE) and the Normalized Difference Vegetation Index (NDVI). Additionally, indirect evaluation is done by estimating their impact on machine learning model training, particularly for semantic segmentation.

  



Keywords: 

Spectral images , interpolation , data fusion , multisource data , neural networks.




1 Introduction



The ongoing progress in remote sensing sensors helps us to better understand various phenomena around us [1]. Each type of material possesses different spectral characteristics that alter how the light is absorbed. This leads to unique spectral fingerprints. Unlike RGB images that only have three spectral bands, multispectral (MS) and hyperspectral (HS) sensors are capable of capturing data from tens or even hundreds of different wavelengths. As a result, each pixel in the image holds a wealth of information, including spectral data related to the chemical composition of the objects [2]. These HS sensors can be found on spaceborne platforms like Hyperion [3], PRISMA [4], or AVIRIS [5], or on aircraft equipped with sensors such as APEX [6]. The information given by the high spectral resolution sensors is extremely valuable for enabling accurate classifications and detection of pure materials. Therefore, MS and HS images can be very useful in numerous domains like agriculture [7], coastal areas monitoring [8], mineral detection [9], and military applications [10].




Although the interest in spectral images is growing and the public availability of more and more satellite data increases there are serious limitations in using them for machine learning tasks, as the different satellites and other equipment produce images with different spectral signatures and spatial resolutions. Additionally, in this context, labeled data for training and testing the models is sparse, which further restricts the datasets that can be practically used. Therefore, we can say that is exceptionally difficult to generalize models for the available data without a preprocessing step. Such a step should enable the fusion of the data based on their characteristics, leading to a uniform and consistent dataset that can be used in any machine learning model. Moreover, it could enable a model trained on a certain dataset to infer spectral data from other sources or sensors. Unfortunately, the research done in this direction is very limited and a standard solution is yet to be found. Moreover, it is crucial to analyze the available data and decide objectively if the fusion is indeed possible for a given task, by example segmentation.




Semantic segmentation of MS and HS images is an important operation in the area of remote sensing. It plays a fundamental role in tasks such as land cover classification, monitoring environmental changes, and overseeing military spaces by labeling each pixel to its respective category. Lately, this task has gained significant attention in the sector of machine learning research. Traditional approaches require human assistance to identify and design the features that will then be used for image segmentation. In contrast, the methods based on machine learning can automatically perform this task in an end-to-end manner by training specific neural networks [11], [12], [13]. These networks can range from shallow ones, like fully connected neural networks (FCNN) [14], to more complex and deep ones, often with better results in semantic segmentation, such as convolutional neural networks (CNN)[15].




In this paper, we introduce a methodology for MS and HS data fusion, aiming to create a larger collection of images that can be used in different machine-learning algorithms. The process of data fusion has always been a complex task and still represents a challenge. It has been extensively researched in machine learning and big data, aiming to optimize and improve the overall data quality. Furthermore, this operation is considered to be an integral component of the applications developed in the present [16], [17].




Moreover, in this study we analyze the available datasets, identify the similarities and differences, choose a reference dataset, and execute an interpolation operation to aggregate all images into a single dataset. Furthermore, to demonstrate this approach’s utility, correctness, and accuracy, we also introduce two neural networks specialized in semantic segmentation, which are trained and tested on the aggregated dataset. The networks are also tested on images from other sources, which were not used for the training. Since both FCNNs and CNNs are employed as backbones in the field of spectral image classification and semantic segmentation, we will evaluate our results on both types.






2 Materials and Methods



To perform the data fusion, our initial step involved a comprehensive analysis of the publicly available MS and HS datasets, trying to understand their characteristics and selecting those we considered appropriate for our study. Then, we aggregated the data using various interpolation methods to create a unitary dataset.




Two key methods were used to validate the suggested methodology for spectral data fusion. Through direct comparison of the interpolated spectral image with the original using some of the metrics outlined in Section 3, and indirectly through an examination of the segmentation accuracy of the networks trained on the combined datasets.




2.1 Dataset Description



The following public MS and HS datasets, with various spectral signatures, were used for the experiments. Firstly we selected Pavia University, Kennedy Space Center (KSC), Botswana, and Indian Pines [18], which also come with labels for classification. These were chosen because they share some of the classes, enabling the testing of the interpolation results on classification tasks with neural networks. In order to further analyze the accuracy of the different interpolation methods, we additionally used the well-known CAVE [19] and UGR [20] datasets.




Given the difficulty in finding several MS and HS images with the same labeled classes, we decided to combine the existing labels into two main categories that can be easily found in multiple scenes: Vegetation and Non-Vegetation. For each of the dat
  - rev_ev_3cb92b60f5ebab39989fcee6 · wrk_efc502c972bba1712423cbae · parsed_e64e6278829ca31ec1dd8b17 [8000, 16000): asets, an illustration of the original labels and the fused ones is provided in the following.




2.1.1 Pavia University





 Refer to caption 
(a) 


 Refer to caption 
(b) 


 Refer to caption 
(c) 



Figure 1: Pavia University: (a) Visualization using 3 bands; (b) Original Ground Truth; (c) Processed Ground Truth (black for unknown; green for vegetation; red for non-vegetation)


The Pavia University image was obtained in 2001 by the Reflective Optics System Imaging Spectrometer (ROSIS) sensor. It was captured during a flight campaign over Pavia, Northern Italy. The uncorrected data consists of 610 x 610 pixels and 115 spectral bands between 430 and 860 nm, with a spectral resolution of 4 nm. However, some samples did not contain useful information, so they were removed. This resulted in a corrected dataset of 610 x 340 pixels with 103 spectral bands and a spatial resolution of 1.3 m per pixel [18]. The image is divided into nine ground truth classes. Figure 1 illustrates the results for these classes as well as for the two ones considered in our study.




This dataset is frequently explored in the literature for tasks related to image classification using different types of Convolutional Networks. An example of this is the Multiscale Spectral-Spatial Convolutional Neural Network presented in [21].






2.1.2 Kennedy Space Center (KSC)



The KSC image, captured in 1996 by the NASA Airborne Visible/Infrared Imaging Spectrometer (AVIRIS) sensor, provides a view over the Kennedy Space Center, Florida. It contains a wide wavelength range of 224 spectral bands between 400 and 2500 nm, with a spectral resolution of 10 nm. Among these bands, 48 had to be removed (water absorption and low SNR bands), resulting in 176 bands available for analysis. The image, with a resolution of 512 x 614 and a spatial resolution of 18 m per pixel, originally contained 13 ground truth classes [18]. The ground truth for these classes, as well, as for the two classes considered by our study, are presented in Figure 2.






 Refer to caption 
(a) 


 Refer to caption 
(b) 


 Refer to caption 
(c) 



Figure 2: KSC image: (a) Visualization using 3 bands; (b) Original Ground Truth; (c) Processed Ground Truth (black for unknown; green for vegetation; red for non-vegetation)


KSC is well-known for its applications in classification tasks [22] but also in the field of band selection based on different criteria. The study presented in [23] uses this dataset to demonstrate the accuracy of extracting discriminative properties from HS images.






2.1.3 Botswana



The Botswana image was collected in 2001 by the Hyperion sensor on EO-1 over the Okavango Delta, Botswana. The original uncorrected data consists of 1476 x 256 pixels, each with a spatial resolution of 30 m and 242 spectral bands, spanning from 400 to 2500 nm, with a sampling interval of 10 nm. After the removal of uncalibrated and noisy bands, 145 bands remain for further use [18]. The original 14 labels and the two merged labels are presented in Figure 3.






 Refer to caption 
(a) 



 Refer to caption 
(b) 



 Refer to caption 
(c) 



Figure 3: Botswana image: (a) Visualization using 3 bands; (b) Original Ground Truth; (c) Processed Ground Truth (black for unknown; green for vegetation; red for non-vegetation)


Apart from classification tasks, Botswana served as an essential tool for experimental tasks in the field of hyperspectral unmixing [24].






2.1.4 Indian Pines



The Indian Pines dataset was gathered in 1992 by the Airborne Visible/Infrared Imaging Spectrometer (AVIRIS) sensor over the Indian Pines test site in northwestern Indiana. The uncorrected data consists of 145 x 145 pixels, with a spatial resolution of 20 m. The 224 spectral bands range from 400 to 2500 nm, having a spectral resolution of 10 nm. After removing the bands that cover the water absorption region, 200 bands remained in the corrected dataset [18]. Initially, there were 16 ground truth classes. Figure 4 shows these classes and the merged two classes considered.






 Refer to caption 
(a) 


 Refer to caption 
(b) 


 Refer to caption 
(c) 



Figure 4: Indian Pines image: (a) Visualization using 3 channels; (b) Original Ground Truth; (c) Processed Ground Truth (black for unknown; green for vegetation; red for non-vegetation)


The Indian Pines dataset represents a valuable hyperspectral image used across a broad spectrum of applications. These include classification tasks using Fast 3D CNNs, as presented in [25]. It also finds extensive use in the field of super-resolution classification [26] and band selection studies [27].






2.1.5 CAVE



The CAVE dataset consists of 32 MS scenes, each of 512 x 512 pixels, captured using a cooled CCD camera. There are 31 spectral bands, spanning from 400 nm to 700 nm, with a spectral resolution of 10 nm. All scenes were captured indoors under controlled lighting conditions. There are no segmentation labels provided.




This dataset is appropriate for applications in the domain of RGB visualization [2], using various artificial intelligence methodologies. Additionally, it is used for the fusion of multispectral channels [28] to improve the image quality.






2.1.6 UGR



The UGR dataset contains 14 outdoor urban MS scenes, each captured using a V-EOS HS camera by Photon. The images have a resolution of 1000 x 900 pixels. There are 61 spectral bands between 400 nm and 1000 nm, with a spectral resolution of 10 nm. Similarly, no segmentation labels are provided.




This multispectral image is used in various scenarios, particularly for the evaluation of machine learning models that are specialized in detecting anomalies, as referenced in [29].








2.2 Interpolation Approach



In practice, the MS and HS data fusion concept is associated with generating integrated data from multiple MS and HS sources [30]. However, directly merging different datasets into a single one may not produce a usable dataset for a machine-learning task. Traditional neural networks require the input data to be in a consistent format, but gathering a substantial amount of such data for MS and HS images can be challenging. The proposed approach aims to show that a preprocessing step applied to the samples in the datasets, which will then be used in the neural network, can address this issue. This step intends to transform the data to a predetermined format based on the available datasets using the concept of interpolation.




Different interpolation techniques are used in the area of digital image processing [31] because they can improve the quality of the output in different scenarios. Interpolation can be used to determine the unknown value of a sample from known values present in a dataset. Moreover, using interpolation for MS and HS images may not only generate values for different channels but may also increase the quantity of the information contained in each pixel.




We needed to establish a reference for the interpolation to properly aggregate or fuse the selected spectral datasets. Most of the chosen datasets have a spectral resolution of 10 nm, except for the Pavia University scene, which has a spectral resolution of 4 nm. As this image, has the best resolution in terms of the wavelength spectrum, it is the most appropriate as a reference for the interpolation. In this way, by increasing the number of wavelengths considered for each image, we expect to improve the quantity of the information contained in each pixel. Additionally, given that the maximum wavelength for the CAVE dataset is 700 nm, we decided to further limit the wavelengths to a maximum of 690 nm. This decision was made because interpolating values for the interval [700 - 860 nm] for images in this dataset would have produced unrealistic results.




Considering Pavia University as the reference dataset, for each wavelength of any other image, the value of each Pavia University channel is interpolated from the values of the adjace
  - rev_ev_20d4ee8b87fb175f82eac2d4 · wrk_efc502c972bba1712423cbae · parsed_e64e6278829ca31ec1dd8b17 [16000, 24000): nt channels of the processed image. We used four different interpolation methods on the five selected images and compared their results. The methods used are well-known in the literature for applications in different domains, including image processing, and will be presented subsequently.




2.2.1 Linear Interpolation



Linear interpolation is a mathematical method that generates new data points within the boundaries of a set of known discrete data using linear functions. The formula used to calculate the interpolated value  y  for a new point  x  is given by:







	
 y=y_{1}+(x-x_{1})\frac{(y_{2}-y_{1})}{(x_{2}-x_{1})} 	
	
(1)	


where  (x_{1},y_{1})  and  (x_{2},y_{2}) , are the known data points.




This method has been used since antiquity for finding missing values in tables, and it is successfully used in various domains such as medical science [32], simulations [33], electronics [34] and image processing [35].






2.2.2 Quadratic Interpolation



Quadratic interpolation assumes that the points follow a parabolic curve modeled by a quadratic equation with the following general form:  y=ax^{2}+bx+c . Having three known data points  (x_{0},y_{0}) ,  (x_{1},y_{1})  and  (x_{2},y_{2}) , the following quadratic equation is used to estimate the value of a new point:







	
 y=y_{0}\times L_{0}(x)+y_{1}\times L_{1}(x)+y_{2}\times L_{2}(x) 	
	
(2)	


where  L_{0}(x),L_{1}(x),L_{2}(x)  are the Lagrange basis polynomials.




This method is widely used in data analysis and curve fitting, but it also has applicability in the image resampling field [36].






2.2.3 Cubic Spline Interpolation



Cubic spline interpolation, a more complex procedure, is a mathematical method used to create a curve that connects data points with a degree of three, using piecewise third-degree polynomials. It is a special case for Spline interpolation, which successfully avoids Runge’s phenomenon [37].




Given  n+1  data points  (x_{i},y_{i})  for  i=0,1,...,n , the cubic spline interpolation creates a set of cubic polynomials  C_{i}(x)  defined on each interval  [x_{i},x_{i+1}]  as follows:







	
 S(x)=\begin{cases}C_{1}(x),&x_{0}\leq x\leq x_{1}\\
...\\
C_{i}(x),&x_{i-1}\leq x\leq x_{i}\\
...\\
C_{n}(x),&x_{n-1}\leq x\leq x_{n}\end{cases} 	
	
(3)	





where each  C_{i}=a_{i}+b_{i}x+c_{i}x^{2}+d_{i}x^{3} ,  d_{i}\neq 0 ,  i=1,...,n  is a cubic function.
The coefficients for the cubic spline  S(x)   a_{i},b_{i},c_{i},d_{i}  are calculated for each interval  [x_{i},x_{i+1}]  by solving the equations:







	
 \begin{split}C_{i}(x_{i-1})=y_{i-1},&i=1,...,n\\
C_{i}(x_{i})=y_{i},&i=1,...n\\
C^{\prime}_{i}(x_{i})=C^{\prime}_{i+1}(x_{i}),&i=1,...,n-1\\
C^{\prime\prime}_{i}(x_{i})=C^{\prime\prime}_{i+1}(x_{i}),&i=1,...,n-1\\
\end{split} 	
	
(4)	





This method is commonly employed in computer graphics, animations, robots [38], and image magnifying [39].






2.2.4 Piecewise Cubic Hermite Interpolating Polynomial



Piecewise cubic Hermite interpolating polynomial, or PCHIP, is a piecewise polynomial function with a degree of three. It maintains the original shape of the data and, unlike cubic splines, aims to match only the first-order derivatives at the data points with those of the preceding and following intervals [40]. We used SciPy from Python [41] for the implementation.










3 Results



We used two main approaches to validate the proposed method and compare the results of the interpolations. The first one is visual inspection and some quantitative measures, and the second one is by analyzing the impact of the methodology on the accuracy of the segmentation using neural networks.




3.1 Quality Assessment by Different Measurement



The first way of assessing the outcome of the interpolation methods of the spectral pixels was done visually by 2D and 3D comparative plots and is described below.




3.1.1 Plots



The interpolation results for an image were compared both with the reference and among themselves. This was done by the generation of two distinct types of graphical representations: 2D plots of given pixels and 3D surface plots of the entire image. In this way, we can identify which interpolation result models better the shape of the original sample. Moreover, it provides early indications if certain interpolation types are unsuitable for a specific dataset. However, this information alone cannot validate or invalidate the interpolation because its goal is not only to preserve the initial information but also to augment the quantity of information contained.




For the 2D plots, we selected a random pixel and represented its spectral signature graphically. Each plot contains the pixel from the original image as well as all the interpolated versions. Results on pixels from each dataset are illustrated in Figures 5 (CAVE), 6 (UGR), 7 (Indian Pines), 8 (KSC), and 9 (Botswana).



 Refer to caption 
Figure 5: Reference and Interpolated Pixel for CAVE Balloons

 Refer to caption 
Figure 6: Reference and Interpolated Pixel for UGR

 Refer to caption 
Figure 7: Reference and Interpolated Pixel for Indian Pines

 Refer to caption 
Figure 8: Reference and Interpolated Pixel for KSC

 Refer to caption 
Figure 9: Reference and Interpolated Pixel for Botswana


The 3D plots offer a comprehensive visualization of the pixel surface distribution across the entire image. They also contain the reference dataset together with the results of the interpolation methods. Some plots can be seen in Figures 10 (one image of CAVE dataset), 11 (one image of UGR dataset), 12 (Indian Pines), 13 (KSC), and 14 (Botswana).



 Refer to caption 
Figure 10: Pixels Surface for CAVE Balloons

 Refer to caption 
Figure 11: Pixels Surface for UGR

 Refer to caption 
Figure 12: Pixels Surface for Indian Pines

 Refer to caption 
Figure 13: Pixels Surface for KSC

 Refer to caption 
Figure 14: Pixels Surface for Botswana


By analyzing the graphical representations, we can affirm that all selected interpolation techniques provide satisfactory results. They predominantly follow the original shape of the pixel, but there are also different changes in intensities. The tests performed on the neural networks will provide a better perception, enabling us to estimate the impact of these alterations.






3.1.2 Surface Differences



There are a lot of well-known metrics in the academic literature used for assessing the quality of MS and HS images. These include but are not limited to, Spectral Discrepancy, Correlation Coefficient, Mean Square Error (MSE), Root Mean Square Error (RMSE), Spectral Angle Mapper (SAM), Standard Deviation, Peak Signal to Noise Ratio (PSNR), and Image Fidelity [42], [43]. Nevertheless, these metrics are extremely valuable only if the compared images have the same number of spectral bands.




In the context of this study, we increased the number of spectral bands, starting with a spectral resolution of 10 nm and interpolating the intensities for the missing wavelengths to have a spectral resolution of 4 nm. Given these circumstances, we opted to use as one of the validation methods the results provided by computing the surfaces under the 2D plots using the Trapezoidal Rule [44] and comparing the average differences between the reference and the interpolations. This approach offers a more precise comparison than the visual one offered by the plots, as it enables a quantitative assessment. This criterion allows us to identify if specific methods are not appropriate to be used on different datasets, as indicated by exceptionally high or low values compared to the rest of the results. Table 1 presents a summary of the obtained results for these surfaces.




The results for the interpolations across all datasets have a high degree of similarity, with no prominent outliers, suggesting that all proposed methods are valid. Nevertheless, depending on the dataset, we can choose the most appropriate interpolation technique depending on the task that we further want to 
  - rev_ev_d84d71b0dec52d6f9ecaa982 · wrk_efc502c972bba1712423cbae · parsed_e64e6278829ca31ec1dd8b17 [24000, 32000): solve.







Dataset	
Interpolation	
Surface Average Difference	




CAVE Balloons	
Linear	
3.60	


Cubic	
3.56	


Quadratic	
3.60	


PCHIP	
3.56	


UGR	
Linear	
3.90	


Cubic	
3.89	


Quadratic	
3.88	


PCHIP	
3.90	


Indian Pines	
Linear	
1.89	


Cubic	
1.88	


Quadratic	
1.95	


PCHIP	
2.13	


KSC	
Linear	
6.01	


Cubic	
7.32	


Quadratic	
6.53	


PCHIP	
5.54	


Botswana	
Linear	
5.90	


Cubic	
5.80	


Quadratic	
5.79	


PCHIP	
5.87	



Table 1: Surface Average Differences




3.1.3 Custom Mean Squared Error (CMSE) Metric



In order to consistently evaluate and compare the different interpolation methods, we searched for an appropriate metric. Except for the plot-based measures, we could not find in literature such a measure, and therefore, we tried to adapt one of the most used metrics for the evaluation of results, i.e., the Mean Squared Error (MSE). The MSE usually compares two signals/functions with the same data points, yielding the degree of similarity between them. In our case, it could compare two MS pixels that have the same spectral signature. Alternatively, MSE could be used in the case of interpolation if a ground truth exists to compare with, which, in our case, does not exist.




In the case of interpolating MS images, we want to compare an interpolated pixel with the original one and evaluate how well the resulting interpolated MS pixel respects the shape of the original one; the MSE formula cannot be directly used.
If we assume that the interpolated pixel faithfully replicates the shape of the original one, then interpolating back on the source wavelengths should produce a result very similar to the source pixel. As a consequence, we elaborated a custom mean square error (CMSE) measure, which, for each MS pixel, calculates the MSE between this pixel and the result of its interpolation onto the desired wavelengths and then back onto the original ones. We could express this formula by:




	
 CMSE(p)=\frac{(p-I_{b}(I_{f}(p))^{2}}{nw} 	
	


in which  I_{f}(p)  represents the forward interpolation, i. e the interpolation of pixel  p  on the new wavelengths and  I_{b}(p)  represents the backward interpolation of  p , i.e. the interpolation onto the source wavelength, and  nw  the number of wavelengths.




The results of this measure are represented in Table 2. It can be observed that, for the linear interpolation, the CMSE is very large, while for the quadratic and cubic, it is relatively small.
In our opinion, this is an expected result, as linear interpolation is usually the most rough approximation for a signal. This observation underlines the results observed in the plot presented in Figure 15, which presents a magnified section from the 2D plot of a pixel of the KSC dataset.



 Refer to caption 
Figure 15: Magnified plot for a selected pixel from the KSC dataset.





Dataset	
Interpolation	
MSE	




CAVE Balloons	
Linear	
3675.01	


Cubic	
7.75	


Quadratic	
5.27	


PCHIP	
341.31	


UGR	
Linear	
7800.99	


Cubic	
23.12	


Quadratic	
15.08	


PCHIP	
897.71	


Indian Pines	
Linear	
554.50	


Cubic	
1.65	


Quadratic	
1.09	


PCHIP	
78.59	


KSC	
Linear	
96.17	


Cubic	
0.58	


Quadratic	
0.37	


PCHIP	
8.76	


Botswana	
Linear	
311.14	


Cubic	
0.84	


Quadratic	
0.57	


PCHIP	
35.75	



Table 2: CMSE: Reference - Interpolated Interpolation




3.1.4 Normalized Difference Vegetation Index (NDVI)



In the context of MS and HS imaging processing, NDVI is a pivotal indicator for precision agriculture, providing farmers with crucial data on crop health and resource allocation [45]. The red (RED) and near-infrared (NIR) spectral bands of the MS image are used to calculate the NDVI, which is a vegetation index. The general formula is given by Equation 5.




	
 NDVI=\frac{NIR-RED}{NIR+RED} 	
	
(5)	





The NDVI values range within the interval  [-1,1] . They can be interpreted as follows:


1. 

 (0,0.33]  for bare soil with little to no vegetation cover;




2. 

 (0.33,0.66]  for unhealthy or sparse vegetation;




3. 

 (0.66,1]  for dense and healthy vegetation;




4. 

 [-1,0]  for water or inanimate things.








Our objective was to investigate the influence of interpolation on the calculation of the NDVI. From the conducted tests, as shown in Table 3, all the methods appear equally suitable. This finding is significant as it suggests that the most straightforward and quickest method, linear interpolation, can be effectively employed in this context.







Dataset	
Interpolation	
MSE for NDVI	




Indian Pines	
Linear	
0.00014	


Cubic	
0.00024	


Quadratic	
0.00020	


PCHIP	
0.00019	


KSC	
Linear	
0.00024	


Cubic	
0.00042	


Quadratic	
0.00038	


PCHIP	
0.00038	


Botswana	
Linear	
0.00075	


Cubic	
0.00155	


Quadratic	
0.00139	


PCHIP	
0.00117	



Table 3: MSE: NDVI Reference - NDVI Interpolation






3.2 Quality Assessment by the Accuracy of the Semantic Segmentation



In MS and HS imaging, semantic segmentation plays a crucial role by enabling pixel-wise labeling of the image. In this context increasing the number of samples of a dataset could be beneficial for the training of neural network models. This goal could be achieved by using interpolation for fusing several datasets, as proposed in section 2. In this subsection, we evaluate and compare the proposed fusion method in the context of training neural networks for semantic segmentation of MS and HS images.




For this purpose, two different neural networks were implemented. The first one is a simple Fully Connected Neural Network (FCNN), while the second architecture, UNet, a Convolutional Neural Network (CNN), is known for providing good accuracy for remote sensing image semantic segmentation tasks.




In practical applications, Fully Connected Neural Networks are used in a wide range of domains including object recognition [46]. On the other hand, UNet architectures provide robust solutions for a variety of tasks outperforming traditional methods and even human experts in certain cases including semantic segmentation tasks in remote sensing areas [47], [48], [49] and precision agriculture tasks [50], among many others [51], [52],[53].




3.2.1 FCNN



Assuming that the input data was preprocessed and the number of wavelengths present in all the images that will be used is 66, the input layer of the neural network will correspondingly contain 66 neurons. The network architecture includes four fully connected hidden layers and an output layer with two neurons for the two classification categories: vegetation and non-vegetation. To leverage the computational efficiency associated with powers of 2, the hidden layers contain 128, 256, 512, and 256 neurons, respectively. The Rectified Linear Unit (ReLU) is the activation function used for the hidden layers, while the Softmax function is used for the output layer to convert the output into probabilities. Figure 16 provides a schematic representation of the model architecture.



 Refer to caption 
Figure 16: Network Model


The network was trained on the Pavia University image and various other dataset combinations that are detailed in Section 3.2.3. The pixels were combined into a single set, which was then shuffled and divided into training and testing subsets. After several tests, it was determined that 150 epochs were sufficient for the classification task. We used the Cross-Entropy Loss as a loss function, and we selected Adam as the optimizer, with a learning rate of 0.0001.
After shuffling all the pixels, the dataset was split into training (80%) and testing (20%) subsets and random batches of 2048 pixels were used for training.






3.2.2 UNet



An UNet model is characterized by its U-shape, which contains a contracting path, or encoder, to capture the context and a symmetric expanding path, or decoder, for precise localization [54]. In the implemented architecture, both the encoder and decoder consist of five 3D convolutional layers, followed by a Batch Normalization layer and a ReLU activation 
  - rev_ev_02e22baf4664f2634ac0b4f7 · wrk_efc502c972bba1712423cbae · parsed_e64e6278829ca31ec1dd8b17 [32000, 40000): function. The last layer in the decoder path is a convolutional layer with the number of filters equal to the number of classes, which is two, and it uses a Softmax activation function. The output of the encoder’s last layer and the decoder’s last layer are concatenated, facilitating better localization because the high-resolution features from the encoder are combined with the upsampled output of the decoder. We used 3D convolutional layers and image patches of 10 x 10 pixels with 66 channels for each pixel, setting the input shape to (10, 10, 66, 1). The filters were selected based on the computational benefits of operations with powers of two. Therefore, for the contracting path, they were set to 64, 64, 128, 256, and 256 respectively. We used 64, 128, 256, 512, and 256 for the expanding path, respectively.




The network was trained on  10\times 10  patches from Pavia University and various other combinations of patches from different datasets that are presented in detail in Subsection 3.2.3. The patches combined from all the datasets were split into training, validation, and testing subsets. Depending on the selected datasets, the number of epochs varies because the training is stopped when a monitored metric, the loss in our case, has stopped improving. As an optimizer, we use Adam with a learning rate of 0.001.




To expand the dataset used in the training process, we used the data augmentation technique [55]. For each patch in the training dataset, we generated three more images using a horizontal flip, a vertical flip, and a rotation of the patch with a random angle between -180 and 180 degrees.






3.2.3 Training Datasets



In order to train and test the results on these networks, four of the exposed datasets can be used, namely: Pavia University, KSC, Botswana, and Indian Pines, because they also contain a ground truth image with the associated labels. These labels were merged into only two main classes: Vegetation and Non-Vegetation.




We tested the neural networks on different training scenarios using both unprocessed datasets and combinations of original and interpolated sets. Table 4 presents the most representative results obtained for the semantic segmentation using a fully connected neural network, while Table 5 displays a part of the results for the UNet architecture.










Training	


Dataset	

	



Training	


Accuracy	

	



Testing Dataset	


(Interpolation)	

	



Testing	


Accuracy	

	




Pavia University	
71.5%	
KSC (Linear)	
72.56	


KSC (Cubic)	
72.37	


KSC (Quadratic)	
72.37	


KSC (PCHIP)	
72.56	


Botswana (Linear)	
53.17	


Botswana (Cubic)	
53.48	


Botswana (Quadratic)	
53.17	


Botswana (PCHIP)	
53.17	


Indian Pines (Linear)	
90.75	


Indian Pines (Cubic)	
90.62	


Indian Pines (Quadratic)	
90.61	


Indian Pines (PCHIP)	
90.64	





Pavia University

and

Botswana (Linear)
	
88%	
KSC (Linear)	
72.56	


KSC (Cubic)	
72.40	


KSC (Quadratic)	
72.54	


KSC (PCHIP)	
72.56	


Botswana (Linear)	
90.02	


Botswana (Cubic)	
89.93	


Botswana (Quadratic)	
89.93	


Botswana (PCHIP)	
89.99	


Indian Pines (Linear)	
94.98	


Indian Pines (Cubic)	
94.84	


Indian Pines (Quadratic)	
94.89	


Indian Pines (PCHIP)	
94.97	





Pavia University

and

KSC (Cubic)
	
89.27%	
KSC (Linear)	
97.08	


KSC (Cubic)	
97.12	


KSC (Quadratic)	
97.12	


KSC (PCHIP)	
97.08	


Botswana (Linear)	
77.46	


Botswana (Cubic)	
77.77	


Botswana (Quadratic)	
77.83	


Botswana (PCHIP)	
78.14	


Indian Pines (Linear)	
92.97	


Indian Pines (Cubic)	
92.46	


Indian Pines (Quadratic)	
92.54	


Indian Pines (PCHIP)	
92.87	



Table 4: FCNN Training and Testing Results








Training	


Dataset	

	



Training	


Accuracy	

	



Testing Dataset	


(Interpolation)	

	



Testing	


Accuracy	

	







Pavia University

(82 epochs)
	
89%	
KSC (Linear)	
72.08	


KSC (Cubic)	


KSC (Quadratic)	


KSC (PCHIP)	


Botswana (Linear)	
91.70	


Botswana (Cubic)	
88.98	


Botswana (Quadratic)	
90.52	


Botswana (PCHIP)	
90.36	


Indian Pines (Linear)	
69.41	


Indian Pines (Cubic)	
71.19	


Indian Pines (Quadratic)	
71.44	


Indian Pines (PCHIP)	
71.13	





Pavia University

and

Indian Pines (Linear)

(95 epochs)
	
89%	
KSC (Linear)	
72.08	


KSC (Cubic)	


KSC (Quadratic)	


KSC (PCHIP)	


Botswana (Linear)	
86.11	


Botswana (Cubic)	
86.10	


Botswana (Quadratic)	
86.11	


Botswana (PCHIP)	
86.11	


Indian Pines (Linear)	
94.96	


Indian Pines (Cubic)	
94.95	


Indian Pines (Quadratic)	
94.96	


Indian Pines (PCHIP)	
94.96	





Pavia University

and

KSC (Cubic)

(89 epochs)
	
86%	
KSC (Linear)	
72.08	


KSC (Cubic)	


KSC (Quadratic)	


KSC (PCHIP)	


Botswana (Linear)	
92.43	


Botswana (Cubic)	
92.44	


Botswana (Quadratic)	
92.43	


Botswana (PCHIP)	
92.43	


Indian Pines (Linear)	
80.04	


Indian Pines (Cubic)	
78.79	


Indian Pines (Quadratic)	
78.70	


Indian Pines (PCHIP)	
78.83	



Table 5: UNet Training and Testing Results


We have also experimented with evaluating the FCNN using the whole Pavia University image, including all 103 spectral bands. This choice was chosen in order to take advantage of the extra data found in the supplementary spectral bands, which may be quite valuable in the case of spectral imaging. As a result, we carried out the interpolations this time, taking into account the wavelengths between 430 and 838 nm.




At first, the outcomes were less than encouraging, indicating a training accuracy of only 33%. This underperformance can be attributed to the specific architecture chosen for the neural network. Considering that we’ve nearly doubled the number of spectral bands, and consequently increased the neurons in the input layer, we recognized the potential benefit of also doubling the neurons in certain hidden layers. Our final tests were done on an architecture that includes four hidden layers with 256, 512, 256, and 128 neurons, respectively. In this setup, we observed noticeable improvements during the testing phase. We trained the neural network on the Pavia University dataset for 150 epochs and then tested the classification on the KSC, Botswana, and Indian Pines datasets. The results are presented in Table 6. We noticed significant progress with the Botswana dataset, where the accuracy nearly doubled compared to the previous results. For KSC, the results were roughly the same, while for Indian Pines they improved by 5%, resulting in a total of 95% correct classifications.










Training	


Dataset	

	



Training	


Accuracy	

	



Testing Dataset	


(Interpolation)	

	



Testing	


Accuracy	

	




Pavia University	
66.26%	
KSC (Linear)	
72.56	


KSC (Cubic)	


KSC (Quadratic)	


KSC (PCHIP)	


Botswana (Linear)	
82.85	


Botswana (Cubic)	


Botswana (Quadratic)	


Botswana (PCHIP)	


Indian Pines (Linear)	
95.33	


Indian Pines (Cubic)	


Indian Pines (Quadratic)	


Indian Pines (PCHIP)	



Table 6: FCNN Training and Testing Results using 103 spectral bands


Given the diversity across the datasets, incorporating a wide array of both vegetation and non-vegetation associated pixels, we regard the outcomes as promising. Notably, we observed improvements in the outcomes when the training incorporated a mix of unprocessed pixels from the Pavia University dataset and results from the interpolations. Moreover, in all the cases, the results from the testing phase are better than the training ones for at least one of the three tested datasets. For the others, the accuracy is similar to the training phase’s. The lower results are caused by the differences in the dataset labels. Sometimes, the vegetation is associated with the color green, while in other cases, it is correlated with dry vegetation revealing shades of brown. In such scenarios, we have observed that combining pixels from two different images significantly improves the quality of the results.










4 Discussions and Conclusions



This paper illustrates a preprocessing approach for the MS and HS data fusion task. After performing the interpol
  - rev_ev_31b888f08a74679371df0c79 · wrk_efc502c972bba1712423cbae · parsed_e64e6278829ca31ec1dd8b17 [40000, 48000): ation of the spectral pixels with respect to a chosen reference wavelength spectrum and validating the results using three distinct methods, we concluded that the results obtained are encouraging and demonstrate the validity of the proposed solution.




This study was developed on six different datasets. However, the selection of these datasets posed a serious challenge because of the variety of characteristics of the spectral images and the labels provided for them, making it hard to decide if they can or cannot be fused. This still remains a problem and represents a potential area for further enhancement of our methodology. Each MS or HS dataset has a specific description that can provide useful information and insights for gathering a collection of sets that can be fused. Therefore, developing an algorithm that analyzes these descriptions and determines whether the data can be aggregated would be the next step in improving our solution. This would also allow us to test and interpret the results on larger datasets.




Nonetheless, the exposed results based on the four manually selected datasets, which were used in the context of validation using neural networks specialized in semantic segmentation, showed to be promising, even though the merged labels could not be as accurate as desired and the segmentation networks were relatively simple ones. Therefore, the proposed fusion technique proves to be efficient, robust, and adaptable, showing potential to be used in different applications and to gain in accuracy, when provided with better labels or used with more sophisticated architectures.






Acknowledgments



This work was funded by European Union. The AI4AGRI project entitled “Romanian Excellence Center on Artificial Intelligence on Earth Observation Data for Agriculture” received funding from the European Union’s Horizon Europe research and innovation program under grant agreement no. 101079136.






References



      
[1]

S. E. Brezini, Y. Deville,


Hyperspectral and multispectral image fusion with
automated extraction of image-based endmember bundles and sparsity-based
unmixing to deal with spectral variability,


Sensors 23
(2023). doi:10.3390/s23042341.



      
[2]

I. C. Plajer, A. Baicoianu,
L. Majercsik,


AI-Based Visualization of Remotely-Sensed Spectral
Images,


in: 2023 International Symposium on Signals,
Circuits and Systems (ISSCS), 2023, pp.
1–4. doi:10.1109/ISSCS58449.2023.10190908.



      
[3]

E. M. Middleton, S. G. Ungar,
D. J. Mandl, L. Ong,
S. W. Frye, P. E. Campbell,
D. R. Landis, J. P. Young,
N. H. Pollack,


The earth observing one (eo-1) satellite mission:
Over a decade in space,


IEEE Journal of Selected Topics in Applied Earth
Observations and Remote Sensing 6 (2013)
243–256. doi:10.1109/JSTARS.2013.2249496.



      
[4]

R. Loizzo, R. Guarini,
F. Longo, T. Scopa,
R. Formaro, C. Facchinetti,
G. Varacalli,


Prisma: The italian hyperspectral mission,


in: IGARSS 2018 - 2018 IEEE International
Geoscience and Remote Sensing Symposium, 2018, pp.
175–178. doi:10.1109/IGARSS.2018.8518512.



      
[5]

J. Pancorbo, M. Quemada,
D. A. Roberts,


Drought impact on cropland use monitored with aviris
imagery in central valley, california,


Science of The Total Environment
859 (2023) 160198.
doi:https://doi.org/10.1016/j.scitotenv.2022.160198.



      
[6]

M. E. Schaepman, M. Jehle,
A. Hueni, P. D’Odorico,
A. Damm, J. Weyermann,
F. D. Schneider, V. Laurent,
C. Popp, F. C. Seidel,
K. Lenhard, P. Gege,
C. Küchler, J. Brazile,
P. Kohler, L. De Vos,
K. Meuleman, R. Meynart,
D. Schläpfer, M. Kneubühler,
K. I. Itten,


Advanced radiometry measurements and earth science
applications with the airborne prism experiment (apex),


Remote Sensing of Environment
158 (2015) 207–219.
doi:https://doi.org/10.1016/j.rse.2014.11.014.



      
[7]

T. Adão, J. Hruška,
L. Pádua, J. Bessa,
E. Peres, R. Morais,
J. Sousa,


Hyperspectral imaging: A review on uav-based sensors,
data processing and applications for agriculture and forestry,


Remote Sensing 2017
(2017) 1110.
doi:10.3390/rs9111110.



      
[8]

M. Guillaume, A. Minghelli,
Y. Deville, M. Chami,
L. Juste, X. Lenot,
B. Lafrance, S. Jay,
X. Briottet, V. Serfaty,


Mapping benthic habitats by extending non-negative
matrix factorization to address the water column and seabed adjacency
effects,


Remote Sensing 12
(2020). doi:10.3390/rs12132072.



      
[9]

F. Z. Benhalouche, O. Benabbou,
M. S. Karoui, L. W. Kebir,
A. Bennia, Y. Deville,


Minerals detection and mapping in the southwestern
algeria gara-djebilet region with a multistage informed nmf-based unmixing
approach using prisma remote sensing hyperspectral data,


in: IGARSS 2022 - 2022 IEEE International
Geoscience and Remote Sensing Symposium, 2022, pp.
6422–6425.
doi:10.1109/IGARSS46834.2022.9884746.



      
[10]

W. Kartikaningsih, R. H. Triharianto,
D. Gunawan,


Identification of military objects around indonesia
using public domain satellite images,


in: 2021 International Conference on Advanced
Computer Science and Information Systems (ICACSIS), 2021,
pp. 1–7. doi:10.1109/ICACSIS53237.2021.9631339.



      
[11]

Z. Liang, X. Wang,


Semantic segmentation network with band-location
adaptive selection mechanism for multispectral remote sensing images,


in: IGARSS 2022 - 2022 IEEE International
Geoscience and Remote Sensing Symposium, 2022, pp.
3488–3491.
doi:10.1109/IGARSS46834.2022.9884212.



      
[12]

N. Saxena, K. B. N.,
B. Raman,


Semantic segmentation of multispectral images using
res-seg-net model,


in: 2020 IEEE 14th International Conference on
Semantic Computing (ICSC), 2020, pp.
154–157. doi:10.1109/ICSC.2020.00030.



      
[13]

L. Ma, S. Li, Z. Zhou,
Y. Yao, Q. Du,


Semantic segmentation network for classification of
hyperspectral images with small size samples,


IEEE Geoscience and Remote Sensing Letters
20 (2023) 1–5.
doi:10.1109/LGRS.2023.3314466.



      
[14]

Y. Chen, Z. Lin, X. Zhao,
G. Wang, Y. Gu,


Deep learning-based classification of hyperspectral
data,


Selected Topics in Applied Earth Observations and
Remote Sensing, IEEE Journal of 7 (2014)
2094–2107. doi:10.1109/JSTARS.2014.2329330.



      
[15]

M. Paoletti, J. Haut,
J. Plaza, A. Plaza,


A new deep convolutional neural network for fast
hyperspectral image classification,


ISPRS Journal of Photogrammetry and Remote Sensing
145 (2018) 120–147.
doi:https://doi.org/10.1016/j.isprsjprs.2017.11.021,
deep Learning RS Data.



      
[16]

G. Divya, T. I. Manish,


Machine learning techniques and frameworks for
heterogeneous data fusion in big data analytics,


in: 2020 4th International Conference on
Electronics, Communication and Aerospace Technology (ICECA),
2020, pp. 1568–1574.
doi:10.1109/ICECA49313.2020.9297563.



      
[17]

L. Zhang, Y. Xie,
L. Xidao, X. Zhang,


Multi-source heterogeneous data fusion,


in: 2018 International Conference on Artificial
Intelligence and Big Data (ICAIBD), 2018, pp.
47–51. doi:10.1109/ICAIBD.2018.8396165.



      
[18]

M. Graña, M. Veganzons,
A. B., [dataset] Hyperspectral Remote
Sensing Scenes, ???? URL: https://www.ehu.eus/ccwintco/index.php/Hyperspectral_Remote_Sensing_Scenes.



      
[19]

[dataset] CAVE. Multispectral Image Database, ????
URL: https://www.cs.columbia.edu/CAVE/databases/multispectral/.



      
[20]

[dataset] Color Imaging Lab. UGR Spectral Saliency Database,
???? URL: https://colorimaginglab.ugr.es/pages/data.



      
[21]

Z. Xu, H. Yu, K. Zheng,
L. Gao, M. Song,


A novel classification framework for hyperspectral
image classification based on multiscale spectral-spatial convolutional
network,


in: 2021 11th Workshop on Hyperspectral Imaging
and Signal Processing: Evolution in Remote Sensing (WHISPERS),
2021, pp. 1–5.
doi:10.1109/WHISPERS52202.2021.9483998.



      
[22]

B. Fang, Y. Liu,
H. Zhang, J. He,


Hyperspectral image classification based on 3d
asymmetric inception network with data fusion transfer learning,


Remote Sensing 14
(2022
  - rev_ev_466cba3f398d83561df11b81 · wrk_efc502c972bba1712423cbae · parsed_e64e6278829ca31ec1dd8b17 [48000, 56000): ). doi:10.3390/rs14071711.



      
[23]

S. Jia, L. Shen, L. Deng,


Band selection-based gabor wavelet feature extraction
for hyperspectral imagery classification,


in: 2012 4th Workshop on Hyperspectral Image and
Signal Processing: Evolution in Remote Sensing (WHISPERS),
2012, pp. 1–4.
doi:10.1109/WHISPERS.2012.6874271.



      
[24]

P. Cappelaere, S. Sánchez,
S. Bernabé, A. Scuri,
D. Mandl, A. Plaza,


Cloud implementation of a full hyperspectral unmixing
chain within the nasa web coverage processing service for eo-1,


IEEE Journal of Selected Topics in Applied Earth
Observations and Remote Sensing 6 (2013)
408–418. doi:10.1109/JSTARS.2013.2250256.



      
[25]

M. Ahmad, A. M. Khan,
M. Mazzara, S. Distefano,
M. Ali, M. S. Sarfraz,


A fast and compact 3-d cnn for hyperspectral image
classification,


IEEE Geoscience and Remote Sensing Letters
19 (2022) 1–5.
doi:10.1109/LGRS.2020.3043710.



      
[26]

Y. Zhang, D. Zhang,
T. Wang,


Super-resolution classification of hyperspectral
images with a small training set using semi-supervised learning,


in: 2018 9th Workshop on Hyperspectral Image and
Signal Processing: Evolution in Remote Sensing (WHISPERS),
2018, pp. 1–5.
doi:10.1109/WHISPERS.2018.8747242.



      
[27]

Y. Wang, Q. Zhu, H. Ma,
H. Yu,


A hybrid gray wolf optimizer for hyperspectral image
band selection,


IEEE Transactions on Geoscience and Remote Sensing
60 (2022) 1–13.
doi:10.1109/TGRS.2022.3167888.



      
[28]

Y. Lu, J. Yang, L. Xiao,


Multi-supervised recursive-cnn for hyperspectral and
multispectral image fusion,


in: 2021 IEEE International Geoscience and Remote
Sensing Symposium IGARSS, 2021, pp.
2440–2443.
doi:10.1109/IGARSS47720.2021.9553598.



      
[29]

Q. P. Nguyen, L. Wai,
D. M. Divakaran, K. Low,
M. Chan,


Gee: A gradient-based explainable variational
autoencoder for network anomaly detection,


2019. doi:10.1109/CNS.2019.8802833.



      
[30]

M. K. Pal, T. M. Rasmussen,
M. Abdolmaleki,


Multiple multi-spectral remote sensing data fusion
and integration for geological mapping,


in: 2019 10th Workshop on Hyperspectral Imaging
and Signal Processing: Evolution in Remote Sensing (WHISPERS),
2019, pp. 1–5.
doi:10.1109/WHISPERS.2019.8921142.



      
[31]

S. Fadnavis,


Image interpolation techniques in digital image
processing: An overview,


International Journal Of Engineering Research and
Application 4 (2014)
2248–962270.



      
[32]

A. Kumar, V. Verma,


Modeling human genome(3d) using linear & nearest
interpolation,


in: 2022 8th International Conference on Advanced
Computing and Communication Systems (ICACCS), volume 1,
2022, pp. 751–755.
doi:10.1109/ICACCS54159.2022.9785329.



      
[33]

L. Chunlin, K. Min,
W. Xingsheng, F. Xiuqing,
Y. Jun,


Study on the finite element simulation of complex
surface turning based on piecewise linear interpolation,


in: 2014 Fifth International Conference on
Intelligent Systems Design and Engineering Applications,
2014, pp. 976–979.
doi:10.1109/ISDEA.2014.213.



      
[34]

W. Yang, H. Geng,
S. Xiao, G. Yang,


Linear interpolation model predictive control of
large wind turbines for blade asymmetric fatigue loads mitigation,


in: 2015 17th European Conference on Power
Electronics and Applications (EPE’15 ECCE-Europe), 2015, pp.
1–7. doi:10.1109/EPE.2015.7309077.



      
[35]

S. Zhu, B. Zeng, G. Liu,
L. Zeng, L. Fang,
M. Gabbouj,


Image interpolation based on non-local geometric
similarities,


in: 2015 IEEE International Conference on
Multimedia and Expo (ICME), 2015, pp. 1–6.
doi:10.1109/ICME.2015.7177417.



      
[36]

N. Dodgson,


Quadratic interpolation for image resampling,


IEEE Transactions on Image Processing
6 (1997) 1322–1326.
doi:10.1109/83.623195.



      
[37]

S. Jiabo, T. Yanxiang,


Research on runge phenomenon,


Advances in Applied Mathematics
08 (2019) 1500–1510.
doi:10.12677/AAM.2019.88175.



      
[38]

J. Ogniewski,


Spline interpolation in real-time applications using
three control points,


2019. doi:10.24132/CSRN.2019.2901.1.1.



      
[39]

Y. Chu, S. Li, M. Wang,
Y. Che,


Resarch of image magnifying algorithm based on cubic
spline interpolation,


in: Proceedings of 2011 International Conference
on Electronic & Mechanical Engineering and Information Technology,
volume 7, 2011, pp.
3391–3394. doi:10.1109/EMEIT.2011.6023064.



      
[40]

C. Rabbath, D. Corriveau,


A comparison of piecewise cubic hermite interpolating
polynomials, cubic splines and piecewise linear functions for the
approximation of projectile aerodynamics,


Defence Technology 15
(2019) 741–757.
doi:https://doi.org/10.1016/j.dt.2019.07.016, sI:
2019 International Symp. Ballistics.



      
[41]

SciPy - Fundamental algorithms for scientific computing in
Python, ???? URL: https://scipy.org/.



      
[42]

A. Gavade, V. Rajpurohit,


Multi spectral super resolution and image quality
assessment comparative analysis,


2016.



      
[43]

E. Christophe, D. Leger,
C. Mailhes,


Comparison and evaluation of quality criteria for
hyperspectral imagery,


Proceedings of SPIE - The International Society for
Optical Engineering 5668 (2004).
doi:10.1117/12.587107.



      
[44]

B. Fornberg,


Improving the accuracy of the trapezoidal rule,


SIAM Review 63
(2021) 167–180.
doi:10.1137/18M1229353.



      
[45]

I. Plajer, A. Baicoianu,
L. Majercsik, M. Ivanovici,


Ndvi computation from hyperspectral images,


13th Workshop on Hyperspectral Image and Signal
Processing: Evolution in Remote Sensing (2023).



      
[46]

M. Mazumdar, V. Sarasvathi,
A. Kumar,


Object recognition in videos by sequential frame
extraction using convolutional neural networks and fully connected neural
networks,


in: 2017 International Conference on Energy,
Communication, Data Analytics and Soft Computing (ICECDS),
2017, pp. 1485–1488.
doi:10.1109/ICECDS.2017.8389692.



      
[47]

S. Xiang, Q. Xie,
M. Wang,


Semantic segmentation for remote sensing images based
on adaptive feature selection network,


IEEE Geoscience and Remote Sensing Letters
19 (2022) 1–5.
doi:10.1109/LGRS.2021.3049125.



      
[48]

Y. Bao, W. Liu, O. Gao,
Z. Lin, Q. Hu,


E-unet++: A semantic segmentation method for remote
sensing images,


in: 2021 IEEE 4th Advanced Information
Management, Communicates, Electronic and Automation Control Conference
(IMCEC), volume 4, 2021, pp.
1858–1862. doi:10.1109/IMCEC51613.2021.9482266.



      
[49]

S. Liu, Y. Zhao,


A unet-like hybrid transformer for efficient semantic
segmentation of remote sensing images,


in: 2023 5th International Conference on
Geoscience and Remote Sensing Mapping (GRSM), 2023, pp.
149–154. doi:10.1109/GRSM60169.2023.10425696.



      
[50]

H. Abdullahi, R. Sheriff,
F. Mahieddine,


Convolution neural network in precision agriculture
for plant image recognition and classification,


2017, pp. 1–3.
doi:10.1109/INTECH.2017.8102436.



      
[51]

J. S. Suri, M. Bhagawati,
S. Agarwal, S. Paul,
A. Pandey, S. K. Gupta,
L. Saba, K. I. Paraskevas,
N. N. Khanna, J. R. Laird,
A. M. Johri, M. K. Kalra,
M. M. Fouda, M. Fatemi,
S. Naidu,


Unet deep learning architecture for segmentation of
vascular and non-vascular images: A microscopic look at unet components
buffered with pruning, explainable artificial intelligence, and bias,


IEEE Access 11
(2023) 595–645.
doi:10.1109/ACCESS.2022.3232561.



      
[52]

H. Hu, X. Peng, Q. Yang,
G. Li, X. Wang, G. Li,
J. Sun, K. Yuan,


A geometry information enhanced unet for tumor
segmentation,


in: 2021 IEEE International Conference on Medical
Imaging Physics and Engineering (ICMIPE), 2021, pp.
1–5. doi:10.1109/ICMIPE53131.2021.9698962.



      
[53]

S. Sun, Y. Zheng, G. Li,
Z. Guo, Z. Bie, J. Ma,


Missing data reconstruction method of distribution
network based on res-at-unet,


in: 2022 China International Conference on
Electricity Distribution (CICED), 2022, pp.
508–512. doi:10.1109/CICED56215.2022.9929094.



      
[54]

O. Ronneberger, P. Fischer,
T. Brox,


U-net: Convolutiona
  - rev_ev_448efa0726b1702190b42289 · wrk_efc502c972bba1712423cbae · parsed_e64e6278829ca31ec1dd8b17 [56000, 56597): l networks for biomedical image
segmentation,


in: N. Navab, J. Hornegger,
W. M. Wells, A. F. Frangi (Eds.),
Medical Image Computing and Computer-Assisted
Intervention – MICCAI 2015, Springer International
Publishing, Cham, 2015, pp.
234–241.



      
[55]

D. S. Dewantara, R. Hidayat,
H. Susanto, A. M. Arymurthy,


Cnn with multi stage image data augmentation methods
for indonesia rare and protected orchids classification,


in: 2020 International Conference on Computer
Science and Its Application in Agriculture (ICOSICA), 2020,
pp. 1–5. doi:10.1109/ICOSICA49951.2020.9243174.



    




  - rev_ev_7db92536d308c9f60b57c120 · wrk_741924d294780e1ac9505a95 · parsed_ef6829b0485b73f62e12e234 [0, 8000): 
Mineral segmentation using electron microscope images and spectral sampling through multimodal graph neural networks

Journal: Pattern Recognition Letters


Samuel Repka

Email: samuel.repka@lut.fi

Affiliation: Lappeenranta-Lahti University of Technology, Yliopistonkatu 34, Lappeenranta, 53850, Finland

Affiliation: Brno University of Technology - Faculty of Information Technology, Božetěchova 1/2, Brno, 61266, Czechia

Corresponding author: Corresponding author


  
Bořek Reich

Email: borek.reich@lut.fi

Affiliation: Lappeenranta-Lahti University of Technology, Yliopistonkatu 34, Lappeenranta, 53850, Finland

Affiliation: Brno University of Technology - Faculty of Information Technology, Božetěchova 1/2, Brno, 61266, Czechia

  
Fedor Zolotarev

Email: fedor.zolotarev@lut.fi

Affiliation: Lappeenranta-Lahti University of Technology, Yliopistonkatu 34, Lappeenranta, 53850, Finland

  
Tuomas Eerola

Email: tuomas.eerola@lut.fi

Affiliation: Lappeenranta-Lahti University of Technology, Yliopistonkatu 34, Lappeenranta, 53850, Finland

  
Pavel Zemčík

Email: pavel.zemcik@lut.fi

Affiliation: Lappeenranta-Lahti University of Technology, Yliopistonkatu 34, Lappeenranta, 53850, Finland

Affiliation: Brno University of Technology - Faculty of Information Technology, Božetěchova 1/2, Brno, 61266, Czechia



Abstract

    
We propose a novel Graph Neural Network-based method for segmentation based on data fusion of multimodal Scanning Electron Microscope (SEM) images. In most cases, Backscattered Electron (BSE) images obtained using SEM do not contain sufficient information for mineral segmentation. Therefore, imaging is often complemented with point-wise Energy-Dispersive X-ray Spectroscopy (EDS) spectral measurements that provide highly accurate information about the chemical composition but that are time-consuming to acquire. This motivates the use of sparse spectral data in conjunction with BSE images for mineral segmentation. The unstructured nature of the spectral data makes most traditional image fusion techniques unsuitable for BSE-EDS fusion. We propose using graph neural networks to fuse the two modalities and segment the mineral phases simultaneously. Our results demonstrate that providing EDS data for as few as 1% of BSE pixels produces accurate segmentation, enabling rapid analysis of mineral samples. The proposed data fusion pipeline is versatile and can be adapted to other domains that involve image data and point-wise measurements.

  



Keywords: 

Graph neural networks , Data fusion , Mineral segmentation , Scanning electron microscope




1 Introduction



Multimodal image segmentation has been widely studied (Zhang et al., 2021) due to its diverse applications, ranging from medical image analysis (Guo et al., 2019) to self-driving cars (Feng et al., 2021) and various industrial processes (Itou et al., 2023). Leveraging additional modalities to complement image data can significantly increase segmentation accuracy. When the modalities share a similar structure (e.g., RGB images and depth maps both having a regular grid-like structure), various common fusion methods can be employed, which has led to a number of well-established multimodal segmentation techniques. However, this is not the case when the modalities are structurally different, such as data sampled in a non-grid-like fashion. A good example of this is image/spectral data, such as Scanning Electron Microscope (SEM) imaging accompanied by a Energy-Dispersive X-Ray Spectroscopy (EDS), which produces images and point-wise spectral measurements. While the benefits of accurate spectral measurements are evident, fusing them with image data for segmentation is not straightforward.




Knowledge of the chemical composition of a specimen on a microscale is essential for various fields, such as mineralogy or geology. SEM with Backscattered Electrons (BSE) and EDS detectors is a commonly used process to acquire data describing the chemical composition (Girão et al., 2017). A specimen with a known chemical composition and reasonable resolution can then be segmented into different phases or grains of material with the same chemical composition.
Accurate mineral segmentation is crucial for quantifying mineral abundance, measuring size and shape, and analysing spatial relationships. This data is essential for further analysis and interpretation.
The measurements are applied abundantly in mineralogy, geology, and geometallurgy in tasks such as plant optimisation, research, ore characterisation, and/or process circuit surveys (Gottlieb et al., 2000). Other applications include uses in environmental sciences, petrology, and recycling industry (Sandmann, 2015).
One way to perform SEM image segmentation is to use only BSE data. The BSE sensor produces a greyscale image, with grey levels proportional to mean atomic number (Z). The main benefit of this approach is the speed of data acquisition, as high-quality BSE data can be acquired efficiently. However, various samples may have different chemical compositions but similar Z, which limits the segmentation ability of methods using only BSE data. An alternative segmentation approach is to utilise the EDS data, which contain more versatile information on the chemical composition of the sample.
The EDS data can be used to segment the sample into different phases accurately.
However, the acquisition of EDS data is much more time-consuming (in standard cases 1 µs per BSE pixel and 1.25 ms per EDS spectrum), making the analysis more expensive.
This can be alleviated by acquiring only sparse EDS data. The sparsity of data means that grain contours cannot be determined accurately. A possible solution is to sample more densely in the contour areas (creating the "unstructured data" problem) or to use dense BSE and sparse EDS data simultaneously via data fusion.




In this paper, we approach the problem by introducing a novel method for image segmentation utilising a graph representation and deep learning, illustrated in Fig. 1.
Graphs provide a flexible approach for data fusion capable of processing various types of modalities (e.g., images, point clouds, point-wise measurements) without additional preprocessing. The core of the proposed SEM image segmentation method lies in a graph construction that represents the raw BSE data and sparse EDS data and their subsequent processing using a Graph Attention Network (GAT) (Veličković et al., 2018).
The proposed fusion pipeline is versatile and can be adapted to other applications involving image and unstructured data, such as point-wise measurements.



 Refer to caption 
Fig. 1: Illustration of the proposed method.


In the experimental part of the work, we compare the proposed method to a baseline UNet-based segmentation method applied to BSE images, demonstrating the benefits of BSE-EDS fusion. We further compare the method with the current state-of-the-art approach (Juránek et al., 2022). We show that the proposed method performs better in almost all test cases.




The main contributions of the paper are as follows:
(a) a novel method to construct a combined graph representation of image data and spatially aligned non-grid-like data,
(b) a segmentation method using Graph Neural Networks, which does not require user-set parameters, and
(c) the application of the proposed solution on mineral segmentation from multimodal SEM data, demonstrating higher accuracy than
competing methods.






2 Related work



2.1 Multimodal segmentation



Data fusion is widely used in image segmentation, with neural networks being the dominant approach. Generally, fusion methods can be divided into (1) early fusion, (2) late fusion, and (3) hybrid fusion methods (Zhang et al., 2021).




In early fusion methods, the data is fused in raw form or at the feature level (Zhang et al., 2021). Raw-form fusion was utilised, for example, by Couprie et al. (2013), where the first attempt at deep multimodal fusion was proposed by jointl
  - rev_ev_27392b6b84367445243f953e · wrk_741924d294780e1ac9505a95 · parsed_ef6829b0485b73f62e12e234 [8000, 16000): y processing RGB and depth images with Convolutional Neural Networks (CNNs). The possibilities of fusion of RGB and sparse depth data using direct channel concatenation were explored by Jaritz et al. (2018) to perform semantic segmentation and depth completion.
Feature-level fusion is often done by encoding both modalities separately in respective encoders, with cross-modal interactions in the encoding stage. This approach is used in FuseNet (Hazirbas et al., 2017) with RGB + depth (RGB-D) data and the RGB and thermal data fusion method by Sun et al. (2019).




The paradigm of late fusion is to integrate the feature maps of the modalities at the decision level. Thus, data must first be processed separately, omitting any information sharing between feature extractors.
A representative sample of this category is the work of Gupta et al. (2014). Two separate neural networks are used to extract features from RGB and depth data, which are combined by Support Vector Machine (SVM). PIF-Net by Guo et al. (2023) is another example of such a network, adapted for the fusion of images and point clouds, capable of semantic segmentation for both input modalities. It uses two encoders and two decoders, but only encoders share information.




Hybrid fusion methods are meant to alleviate the shortcomings of early and late fusion methods. Usually, in the case where neural networks are used, skip connections are employed to bridge the encoders and a decoder to improve the segmentation performance. An example of this approach is a method proposed by Lee et al. (2017), or work by Fang et al. (2022), where hybrid data fusion is used to segment brain tumours from Magnetic Resonance Imaging (MRI) modalities.






2.2 Mineral segmentation for SEM images



Various methods of automated mineralogy have been developed. Traditional methods include watershed-based methods (Motl & Filip, 2013), Mineral Liberation Analyzer (MLA) (Fandrich et al., 2007), and Quantitative Evaluation of Minerals by Scanning Electron Microscopy (QEM*SEM) (Miller et al., 1983). Currently, many commercial solutions are available, such as TESCAN Integrated Mineral Analyzer (TIMA), Zeiss Mineralogic, Maps Min by ThermoFisher or Bruker’s AMICS. However, the workings of algorithms are frequently proprietary and not publicly known.




An alternative approach to the use of both BSE and EDS data based on spectral pansharpening was proposed in (Duma et al., 2022; Sihvonen et al., 2024). The approach was adapted from satellite data processing and it attempts to increase EDS resolution with acquired image data. The method is made to improve the EDS resolution, which is inherently lower than the resolution of an image, but it does not consider the unstructuredness of EDS data.




Juránek et al. (2022) proposed another method for mineral segmentation from SEM images. The method utilises a joint graph representation created from BSE and reduced EDS spectra.
First, the input EDS spectra are transformed by a CNN to obtain a compact descriptor for each spectrum. With this reduced representation, a graph is built by Voronoi analysis, with vertices being assigned a spectrum descriptor, BSE value and its location. The edges are assigned two values  \delta^{b}  and  \delta^{e} , capturing differences between BSE values and EDS descriptors, respectively. Edges with  \delta  values greater than user-set thresholds are removed. The resulting graph components serve as a starting point for Markov Random Field segmentation, which produces final segments.
It is worth noting that the resulting segments do not have any phase assigned; they just constitute parts of the sample with sufficiently similar chemical composition. The algorithm has several drawbacks, for example, segmentation dependence on two parameters, which need to be set by an expert, or high computational complexity.




Maps Min software (Han et al., 2022) utilises EDS spectra to produce segmentation, with a focus on potential mixed-material spectra. The proprietary "Mixel algorithm" produces pixel classification for up to three mineral phases.
AMICS by Bruker (Udayakumar et al., 2020) can operate in multiple modes, segmentation and mapping mode. In segmentation mode, the solution attempts to minimise the number of EDS points necessary to characterise a sample. A mapping mode collects EDS data in an equidistant grid and creates grains by combining similar measurements.






2.3 Graph neural networks



Graphs are versatile data structures, suitable for processing structured as well as unstructured data, such as point-wise EDS measurements. To efficiently exploit the graph representation in computation, various methods have been created to process such data. A modern approach is to use specialised neural networks.




A Graph Neural Network (GNN) applies a differentiable model to all components of the graph (nodes, edges, and global embeddings), transforming them into a new graph. Data integration between neighbouring nodes (or edges, but not node to edge or edge to node) is facilitated by pooling (Sanchez-Lengeling et al., 2021). Similarly to the convolution in CNN, for items to be pooled, data are first gathered and then aggregated by a function, the simplest of which are sum or mean.
In order to combine information from different parts of the graph (e.g., edges to nodes), a message passing layer is used. Due to the high flexibility and applicability of graphs, it is not a surprise that the architectural landscape of GNNs is quite diverse. Variants include Graph Convolutional Network (Kipf & Welling, 2017), GAT (Veličković et al., 2018) and Graph Isomorphism Network (Xu et al., 2019).




GNNs have been successfully used in various tasks including protein folding (Gligorijević et al., 2021), physics simulation (Sanchez-Gonzalez et al., 2020), various computer vision tasks (Chen et al., 2024), and more (Sanchez-Lengeling et al., 2021).








3 Proposed method



The proposed method for BSE-EDS data fusion and segmentation is based on a graph representation of both modalities, with edges constructed to leverage spatial relationships between data nodes. The graph is then processed using a Graph Attention Network (GAT), to obtain a fused representation of the modalities. The final output of the method is, in this case, the image part of the graph containing the resulting segmentation.




3.1 Pipeline



The overview of the solution is depicted in Fig. 2. It revolves around a joint representation of both modalities as a graph and data fusion by a graph processing technique.
First, the dimensionality of the raw EDS data is reduced to obtain compact-size embeddings. For this, we use CNN-based embedding method by Juránek et al. (2022).
The next step is graph construction, where a graph is constructed from both modalities, serving as a joint intermediate representation.
In the graph processing step, the data is fused to produce either a segmentation result or fused data representation. For this, we propose the utilisation of Graph Attention Network (GAT).
Finally, the graph part representing the image is extracted from the graph, producing the final segmentation mask.




Fig. 2: Proposed pipeline. Firstly, the dimensionality of EDS modality is reduced and then, together with image data, are put into a graph. The graph is then processed with a GNN. The part of the graph representing the image is extracted, which represents the segmented image.




3.2 Graph construction



Since the final goal is image segmentation, the output of the fusion framework needs to be grid-like and has the same structure as the input image. Thus, a method for the transformation of the EDS data into a structured format needs to be devised.




The proposed method assumes that a spatial relationship exists between modalities and that both modalities are aligned. For example, in the case of image and point-wise measurements, it is assumed the measurements correspond to the known spatial loc
  - rev_ev_7ad3a05ca456266ac54065e2 · wrk_741924d294780e1ac9505a95 · parsed_ef6829b0485b73f62e12e234 [16000, 24000): ations (pixels) in the image. This alignment allows for a meaningful fusion of the two modalities, as spatial relationships can be exploited to improve the segmentation results.




To stay as general as possible, a decision was made to represent both modalities in a joint form using a graph. This allows for the exact spatial representation and also allows for "weighing" of sample points with respect to each other. This can be achieved by assigning graph edges connecting points a number expressing how likely are those measurements correlated.




Edge construction



Edges of the graph should be constructed in a way, which allows for the optimal leveraging of spatial relationships between data nodes. Due to the properties of modalities, edges can be split into three subgroups: (1) edges between the nodes (pixels) of the image, (2) edges between nodes of the EDS modality, and (3) edges between nodes of different modalities.




The straightforward way to present an image as a graph is to consider pixels as nodes and to create edges between adjacent pixels. As the image is always structured, the direct solution is to create edges connecting neighbouring pixels in 4 or 8-neighbourhood. Here, a choice was made to connect the adjacent pixels using an 8-neighbourhood.




The EDS modality is unstructured, which complicates the creation process of the second edge type, as it is not unambiguous about which nodes should share an edge. One option is to use a k-Nearest Neighbours (kNN) graph (Dong et al., 2011) where, for each node, edges are formed to  k  most similar nodes based on, e.g., Euclidean distance. This, however, can create edges that are oriented in a narrow angle in a direction, if the closest nodes are in a cluster close to each other. It can also increase the graph diameter, which hinders the propagation of information. Moreover, in extreme cases, it can create isolated clusters of nodes. To obtain a cleaner graph representation, the proposed method uses Delaunay triangulation (DT) (de Berg et al., 2008) to construct edges. DT is a method of creating a triangulation of a set of points where no point is inside the circumcircle of any triangle. It maximises the smallest angle in any of the triangles, which leads to a more uniform distribution of edges.
Examples of triangulation using both kNN graph and DT can be seen in Fig. 3. As it can be seen, DT produces a simpler graph with edges spread all around most of the points, which allows for simpler usage of information from diverse neighbourhoods. The two approaches were also experimentally evaluated on the proposed pipeline. DT outperformed the kNN method in all measured metrics. Details can be seen in Sec. 4.4.






 Refer to caption 
(a) Graph constructed using 8-nearest neighbours.


 Refer to caption 
(b) Graph constructed with DT.



Fig. 3: Different types of graph constructions from point-wise measurements.


The third type of edge connects nodes of different modalities, which are spatially close to each other. It is assumed that the modalities are aligned (i.e. the  xy -coordinates of one modality correspond to the same world position as the same coordinates in the second modality). To keep things concise, let  M1  denote the graph representing the first (image) modality and  M2  denote the graph representing the second (unstructured) modality. The edge creation process begins by placing both graphs into a one-higher dimensional space (enhancing  xy -coordinates of measurement locations with a third coordinate). In the case of BSE-EDS data, the two modalities are put "above" each other. Here, a choice was made for the additional spatial dimension to be 0 for  M1  and 1 for  M2 . Next, an edge is created for every node of  M1  with the closest node of  M2 . To ensure that no point is left without an edge, the same is done vice versa, and duplicates are later deleted. Fig. 4 shows the resulting graph.



 Refer to caption 
Fig. 4: Illustration of a fully constructed graph with edges between both modalities. Green points represent the image and red points the EDS modality.




Edge attributes



All edges are added an attribute (or weight), in the form of its Euclidean distance between connected nodes. Note that the choice of values of additional dimension when constructing the third edge type heavily affects the attributes in relevant edges. As it is assumed that a minimum distance of 2 different BSE nodes is 1 (because of the discrete image grid), the values ensure that this also holds in the case of the third edge type. Moreover, it ensures that self-loops are properly distinguished from the rest of the edges.






Node attributes



The possible non-commensurability of modalities means that there is no straightforward approach for the representation of both modalities in a single graph. Two main possibilities were considered: (1) a heterogeneous graph consisting of two types of nodes, and (2) zero padding, where only one type of node exists and features from both modalities are concatenated, filling zeroes to places where data from either modality is not available.
The second option was chosen because of its relative simplicity and the fact that it allows for the usage of the existing algorithms developed for the homogeneous graphs. Applied to BSE and EDS data, the node attributes contain a 65-tuple, where the first value represents the BSE measurement and the remaining 64 values represent reduced EDS spectra. In the case of nodes representing BSE pixels, the 64 values would be set to 0, and similarly for EDS nodes, the first value would be 0.








3.3 Graph processing



A GNN is used to process the graph. The proposed method utilises GAT (Veličković et al., 2018), because of its ability to capture spatial relationships between nodes, as well as the expectation that the attention mechanism would be able to distinguish between important and less important graph edges. An implementation from the PyTorch Geometric library (Fey & Lenssen, 2019) was used, which also incorporated edge attributes into the graph processing. The network produces a new set of node features  \mathbf{x}^{\prime}_{i}  for  i -th node from the original set  \mathbf{x}_{i}  as follows:




	
 \mathbf{x}^{\prime}_{i}=\sigma\left(\sum_{j\in\mathcal{N}_{i}}\alpha_{ij}\mathbf{W}_{t}\mathbf{x}_{j}\right), 	
	
(1)	


where  \sigma  represents a nonlinear activation function,  a_{ij}  attention coefficients, and  \mathbf{W}_{t}  a weight matrix. The attention coefficients are computed as




	
 \alpha_{ij}=\frac{\exp\left(\sigma_{lrl}\left(\bm{a}_{s}^{T}\mathbf{W}_{t}\mathbf{x}_{i}+\bm{a}_{t}^{T}\mathbf{W}_{t}\mathbf{x}_{j}+\bm{a}_{e}^{T}\mathbf{W}_{e}\mathbf{e}_{ij}\right)\right)}{\sum\limits_{k\in\mathcal{N}_{i}}\exp\left(\sigma_{lrl}\left(\bm{a}_{s}^{T}\mathbf{W}_{t}\mathbf{x}_{i}+\bm{a}_{t}^{T}\mathbf{W}_{t}\mathbf{x}_{k}+\bm{a}_{e}^{T}\mathbf{W}_{e}\mathbf{e}_{ik}\right)\right)} 	
	
(2)	


where  \sigma_{lrl}  is a leaky ReLu activation function,  \mathcal{N}_{i}  is a neighbourhood of node  i  in the graph (including the node itself),  \bm{a}  are weight vectors,  \mathbf{W}_{e}  a weight matrix concerning edge attributes, and  \mathbf{e}_{ij}  attribute of an edge connecting nodes  i  and  j .




Even though in this work only GAT was used, the method is not restricted to this architecture; any graph processing technique can be used. The output of the processing can be a joint representation of modalities, an augmented version of a single modality, or even direct segmentation.




The part of the graph representing an image is to be extracted after the processing, obtaining a grid-like representation of data or a result. For example in Fig. 4, the green part of the graph would be extracted. In this case, the GAT was expected to produce direct segmentation to phases, meaning the final output graph has the same structure, but node attributes are transformed into an array of 50 numbers, each number corresponding to 
  - rev_ev_5456c69ba57e77a2c42b84a5 · wrk_741924d294780e1ac9505a95 · parsed_ef6829b0485b73f62e12e234 [24000, 32000): the likelihood of the node corresponding to a given class.




The network consists of 3 layers, each with 56 hidden channels and 4 attention heads. Moreover, while processing the graph, self-loop edges were added with weight 0 to allow the node to pass messages to itself with the highest priority. The last layer output was a 50-channel vector for each pixel, each presenting a single mineral class from the dataset.








4 Experiments



The experiments aimed to evaluate the effectiveness of a proposed method and data fusion. Using a dataset of quartz samples, the study compared the proposed approach to a UNet baseline and the Graph-based Deep Learning Segmentation (GDLS) method. The goal was to assess how well the model could learn from limited EDS data and improve segmentation accuracy.




4.1 Data



The experiments were carried out using the data from (Breiter et al., 2022).
The dataset contains a scan of a quartz sample from the Pitinga deposit.
The scan was performed with SEM Tescan TIMA. It contains various modalities, of which two were used: BSE images and EDS spectral measurements. The dataset contains 1596 measurements of the various non-intersecting locations on the sample. Each measurement has a  150\times 150  pixel BSE image (one channel), with the corresponding EDS spectrum for each pixel. The spectrum represents photon energies from 0 to 30 000 eV in 10 eV wide channels, so a single spectrum is an array of 3000 channels per pixel. An example of such a spectrum can be seen in Fig. 5.




Because the number of channels is so high, the method employs a dimensionality reduction to 64 values. The dimensionality reduction was performed by a CNN used and created by Juránek et al. (2022). Furthermore, the samples underwent liberation analysis in Tescan TIMA software, producing a mineral phase map of the sample. The map contains the segmentation of the BSE image, segmenting the minerals in the sample, which was used as a ground truth for the segmentation task. The maps were prepared by a mineralogy expert with a hand-crafted classification schema to ensure correctness and validity.
In the whole dataset, there are 50 distinct classes of minerals. An illustration of BSE image with the corresponding ground truth segmentation mask can be seen in Fig. 6. During training, the BSE modality was used as-is, while the EDS modality was decimated to contain anywhere between 0% and 70% of the original data. The dataset was split into training, validation, and testing sets, with 80% of the data used for training, 10% for validation, and 10% for testing.




One thing to note is that in a few cases, the measurements may be invalid. For example, when an edge of the sample is scanned, the spectral measurements from "beyond the edge" are not valid and may not contain any data at all. These areas were excluded from the evaluation.




Fig. 5: Example of a single pixel EDS spectrum.




 Refer to caption 
(a) BSE image from the dataset.


 Refer to caption 
(b) Segmented image.



Fig. 6: Example BSE image with its segmentation to mineral phases.




4.2 UNet Baseline



The UNet (Ronneberger et al., 2015) trained exclusively on BSE data was used as a baseline to demonstrate the segmentation accuracy without EDS data and data fusion. Example outputs are shown in Fig. 7. As can be seen, the UNet fails to capture some of the finer details and completely misclassifies certain regions or minerals.






 Refer to caption 
(a) Input BSE image.


 Refer to caption 
(b) Ground truth.


 Refer to caption 
(c) Prediction.



Fig. 7: Example data and output of the UNet baseline.


The means of precision, recall, and F1 score for UNet were 0.835, 0.804, and 0.806, respectively. These results are used in further evaluation as a comparison to a naive solution. Distributions of metrics over the test set can be seen in Fig. 8.
















Fig. 8: Histograms of UNet baseline metrics over the test set.




4.3 Hyperparameters



An extensive hyperparameter optimisation was performed for three main hyperparameters: number of layers, hidden layer size, and number of attention heads. Each model was trained with a batch size of 16 and a learning rate of 0.01 over 120 epochs. Fig. 9 shows the performance metric for various models in the test set. Based on the results, the following hyperparameters were selected: 3 GAT layers with a hidden size of 56 and 4 attention heads each. Note that adding more attention heads could improve the results even further, but it was decided to limit the number to 4 due to memory constraints.




Fig. 9: Evaluation of hyperparameters.




4.4 Results



Since the dataset contains dense EDS measurements, the data was modified to simulate the sparse unstructured measurements commonly acquired when fast measurement speed is needed. First, a parameter was chosen that describes a fraction of the spectral data that should be utilised. Based on the parameter, random spectral data points were selected for further processing. This simulates the process where a small set of randomly selected spectral measurements are made. Because of the randomness, the structured nature of the data was effectively removed. Furthermore, this process was done each time data were requested, leading to a new random spectral data selection. This allowed for better utilisation of the provided data and worked as a measure against the overfitting of the model.




The comparison of the two approaches for constructing the EDS part of the graph, Delaunay triangulation (DT) and kNN, is shown in Fig. 10. DT clearly outperformed kNN and was selected as the EDS graph construction method for the rest of the experiments.













Fig. 10: Evaluation of kNN and Delaunay graph construction. Recall and precision of the trained pipeline show that Delaunay triangulation performs better.


Example outputs can be seen in Fig. 11.
The model exhibits clear signs of successful data fusion. The figure shows the input BSE image, as well as the ground truth for the modality pair. The rest are generated segmentations with different percentages of EDS modality used. It can be seen, that segmentation produced with just 0.1% of EDS data is inaccurate, but the results are quickly improving with added data.



 Refer to caption 
Fig. 11: Visualization of outputs: Top left shows BSE image; the right shows ground truth; others display outputs with varying EDS data percentages.


The results are shown in Fig. 12 as well as in Table 1. It can be seen that the model is able to learn from the EDS data, as the performance of the model increases with the percentage of EDS data. With only 1% of EDS data, the model can achieve promising results in all evaluation metrics. An illustration of such a prediction can be seen in Fig. 13. With added data, the performance increases in a logarithmic fashion. Note that the  x -axis is not linear. The proposed method generally outperforms the baseline with 5% of EDS data. Confusion matrices illustrating mineral class predictions of UNet and of the proposed method with 5% of EDS data can be seen in the Supplementary material. The matrices show the concrete mineral classes and illustrate the benefits of data fusion.




Fig. 12: Evaluation of the proposed method with different fractions of input EDS data.


BSE + EDS sample points             Target               Prediction  Refer to caption 

Fig. 13: A single prediction using 1% of EDS data is shown. Green points indicate EDS measurement locations. The magenta frame highlights a class missed by the prediction, while the green frame shows an area of high accuracy. The blue frame highlights an area where the distribution of EDS points caused incorrect prediction, and the red frame marks an area where two similar classes were not separated accurately due to the BSE image’s limitations.


Table 1: Segmentation results with various EDS percentages.




	
UNet	
GDLS	
Proposed	


EDS (%)	
-	
1%	
5%	
10%	
1%	
5%	
10%	


Precision	
  - rev_ev_239673f7f853b3f29d3bfd4b · wrk_741924d294780e1ac9505a95 · parsed_ef6829b0485b73f62e12e234 [32000, 40000): 
.806	
.743	
.836	
.871	
.879	
.917	
.930	


Recall	
.804	
.687	
.797	
.838	
.882	
.920	
.933	


F1-score	
.835	
.701	
.811	
.851	
.877	
.917	
.931	







Comparison with GDLS 



The proposed method was compared to the GDLS method for SEM image segmentation (Juránek et al., 2022).
It is important to note that various assumptions had to be made to make the methods comparable. First, as mentioned previously, GDLS produces class-agnostic segments, whereas the proposed method provides direct segmentation to mineral phases. To alleviate this problem, the output of the GDLS was sent to the Tescan company, where the segments were transformed to the representation matching the output of the proposed method. This process required a second access to the full EDS data. This favoured the GDLS as it had access to a larger amount of EDS data for segment labelling than the proposed method. Furthermore, GDLS has two parameters influencing the final segmentation. The parameters were selected on a few samples and used for the whole dataset in such a way which prioritized a higher number of segments. Other parameters could be more suitable, but the selected ones should be enough to provide a good comparison.
Lastly, the proposed method is not nearly as general as GDLS, as it was trained on a dataset with a limited number of classes.




Evaluation with recall metric shows that the proposed method significantly outperforms the GDLS in all cases.
However, with precision, the result is not as definite. With a lower number of EDS data points, the proposed method produces better results; however, with an increasing number of data points, the situation changes. In the highest counts, the GDLS performance is better than the proposed method. The F1 score shows that the proposed method performs better than the GDLS. The results can be seen in Fig. 14. Example outputs of both methods side by side can be seen in Fig. 15. All in all, the experiments show that the method effectively fuses data and is able to outperform the state-of-the-art method.


























Fig. 14: Evaluation results with comparison of the proposed method to GDLS.

 Refer to caption 
Fig. 15: Example outputs of the proposed method and GDLS for various EDS data percentages. The leftmost column shows the input BSE image and the ground truth. The top row shows the output of the proposed method, and the bottom row shows the output of the GDLS with the same data. 








5 Conclusion



In this paper, we presented a simple yet versatile graph-based method for data fusion and multimodal image segmentation. The method constructs a joint graph representation of the input modalities and processes the graph using GAT. The main advantage of this method is its flexibility; it does not require the modalities to have a predefined structure, such as a grid-like arrangement. Instead, it can be applied to a wide variety of modalities, including images, point clouds, and point-wise measurements. We demonstrate the effectiveness of our method on SEM mineral segmentation using BSE images and sparse EDS measurements. Our results show that the proposed method outperforms competing methods. We consider the most valuable scientific contribution of the paper to be experimental proof of the feasibility of the proposed multimodal fusion of heterogeneous input data. The method, including the graph construction and processing steps, is general and can be applied to other applications involving image data and non-grid-like measurements.




Future work includes the use of heterogeneous graphs or expanding to class-agnostic segmentation.






Acknowledgments



This work was supported by the Finnish Ministry of Education and Culture’s Pilot for Doctoral Programmes (Pilot project Mathematics of Sensing, Imaging and Modelling). We would like to express our gratitude to Tescan Group company for their generous provision of data. Additionally, we extend our heartfelt thanks to David Motl for guidance and expertise.




CRediT authorship contribution statement



Samuel Repka - Software, Validation, Writing - Original draft,
Bořek Reich & Fedor Zolotarev - Supervision, Writing - Review & Editing,
Tuomas Eerola & Pavel Zemčík - Conceptualization, Supervision, Writing - Review & Editing








References



      
de Berg et al. (2008)

de Berg, M., Cheong, O., van Kreveld, M., & Overmars, M. (2008).


Computational Geometry: Algorithms and Applications.


Springer.



      
Breiter et al. (2022)

Breiter, K. et al. (2022).


Trace element composition of quartz from alkaline granites – A factor supporting genetic considerations: Case study of the Pitinga Sn–Nb–Ta–Th-cryolite deposit.


J. of S. Am. Earth Sci., 119, 104025.



      
Chen et al. (2024)

Chen, C. et al. (2024).


A survey on graph neural networks and graph transformers in computer vision: A task-oriented perspective.


IEEE Trans. on Pattern Anal. and Mach. Intell., (pp. 1–20).



      
Couprie et al. (2013)

Couprie, C., Farabet, C., Najman, L., & LeCun, Y. (2013).


Indoor Semantic Segmentation using depth information.


arXiv:1301.3572, .



      
Dong et al. (2011)

Dong, W., Moses, C., & Li, K. (2011).


Efficient k-nearest neighbor graph construction for generic similarity measures.


In Int. Conf. WWW (p. 577–586).



      
Duma et al. (2022)

Duma, Z.-S., Sihvonen, T., Havukainen, J., Reinikainen, V., & Reinikainen, S.-P. (2022).


Optimizing energy dispersive x-ray spectroscopy (eds) image fusion to scanning electron microscopy (sem) images.


Micron, 163, 103361.



      
Fandrich et al. (2007)

Fandrich, R., Gu, Y., Burrows, D., & Moeller, K. (2007).


Modern SEM-based mineral liberation analysis.


Int. J. on Miner. Process., 84, 310–320.



      
Fang et al. (2022)

Fang, F., Yao, Y., Zhou, T., Xie, G., & Lu, J. (2022).


Self-Supervised Multi-Modal Hybrid Fusion Network for Brain Tumor Segmentation.


IEEE J. of Biomed. and Health Inform., 26, 5310–5320.



      
Feng et al. (2021)

Feng, D. et al. (2021).


Deep multi-modal object detection and semantic segmentation for autonomous driving: Datasets, methods, and challenges.


IEEE Trans. on Intell. Transp. Syst., 22, 1341–1360.



      
Fey & Lenssen (2019)

Fey, M., & Lenssen, J. E. (2019).


Fast graph representation learning with PyTorch Geometric.


In ICLR Workshop Represent. Learn. Graphs Manifolds.



      
Girão et al. (2017)

Girão, A. V., Caputo, G., & Ferro, M. C. (2017).


Chapter 6 - application of scanning electron microscopy–energy dispersive x-ray spectroscopy (sem-eds).


In Characterization and Analysis of Microplastics (pp. 153–168).


Elsevier.



      
Gligorijević et al. (2021)

Gligorijević, V. et al. (2021).


Structure-based protein function prediction using graph convolutional networks.


Nat. Commun., 12, 3168.



      
Gottlieb et al. (2000)

Gottlieb, P. et al. (2000).


Using quantitative electron microscopy for process mineralogy applications.


JOM, 52, 24–25.



      
Guo et al. (2019)

Guo, Z., Li, X., Huang, H., Guo, N., & Li, Q. (2019).


Deep learning-based image segmentation on multimodal medical imaging.


IEEE Trans. on Radiat. Plasma and Med. Sci., 3, 162–169.



      
Guo et al. (2023)

Guo, Z., Xu, R., Feng, C.-C., & Zeng, Z. (2023).


PIF-Net: A Deep Point-Image Fusion Network for Multimodality Semantic Segmentation of Very High-Resolution Imagery and Aerial Point Cloud.


IEEE Trans. on Geosci. and Remote Sens., 62, 1–15.



      
Gupta et al. (2014)

Gupta, S., Girshick, R., Arbeláez, P., & Malik, J. (2014).


Learning Rich Features from RGB-D Images for Object Detection and Segmentation.


In Computer Vision (ECCV) (pp. 345–360).



      
Han et al. (2022)

Han, S. et al. (2022).


Earth system science applications of next-generation sem-eds automated mineral mapping.


Front. in Earth Sci., 10.



      
Hazirbas et al. (2017)

Hazirbas, C., Ma, L., Domokos, C., & Cremers, D. (2017).


FuseNet: Incorporating Depth into Semantic Segmentati
  - rev_ev_4498466628e1f320c445936a · wrk_741924d294780e1ac9505a95 · parsed_ef6829b0485b73f62e12e234 [40000, 43536): on via Fusion-Based CNN Architecture.


In Computer Vision (pp. 213–228).



      
Itou et al. (2023)

Itou, H., Watanabe, K., & Arima, S. (2023).


Image-multimodal data analysis for defect classification: Case study of industrial printing.


In Intelligent Decision Technologies (pp. 35–47).



      
Jaritz et al. (2018)

Jaritz, M., Charette, R. D., Wirbel, E., Perrotton, X., & Nashashibi, F. (2018).


Sparse and Dense Data with CNNs: Depth Completion and Semantic Segmentation.


In 2018 International Conference on 3D Vision (pp. 52–60).



      
Juránek et al. (2022)

Juránek, R., Výravský, J., Kolář, M., Motl, D., & Zemčík, P. (2022).


Graph-based deep learning segmentation of EDS spectral images for automated mineral phase analysis.


Comput. & Geosci., 165, 105109.



      
Kipf & Welling (2017)

Kipf, T. N., & Welling, M. (2017).


Semi-supervised classification with graph convolutional networks.


In Int. Conf. on Learn. Represent..



      
Lee et al. (2017)

Lee, S., Park, S.-J., & Hong, K.-S. (2017).


RDFNet: RGB-D Multi-level Residual Feature Fusion for Indoor Semantic Segmentation.


In 2017 IEEE International Conference on Computer Vision (pp. 4990–4999).



      
Miller et al. (1983)

Miller, P., Zuiderwyk, M., & Reid, A. (1983).


Sem image analysis in the determination of modal assays, mineral associations and mineral liberation.


In XIV Worldwide Industrial Application of Mineral Processing Technology.



      
Motl & Filip (2013)

Motl, D., & Filip, V. (2013).


Method and apparatus for material analysis by a focused electron beam using characteristic x-rays and back-scattered electrons.


US Patent App. 13/398,114.



      
Ronneberger et al. (2015)

Ronneberger, O., Fischer, P., & Brox, T. (2015).


U-Net: Convolutional Networks for Biomedical Image Segmentation.


In Medical Image Computing and Computer-Assisted Intervention (pp. 234–241).



      
Sanchez-Gonzalez et al. (2020)

Sanchez-Gonzalez, A. et al. (2020).


Learning to simulate complex physics with graph networks.


In 37th International Conference on Machine Learning.



      
Sanchez-Lengeling et al. (2021)

Sanchez-Lengeling, B., Reif, E., Pearce, A., & Wiltschko, A. B. (2021).


A Gentle Introduction to Graph Neural Networks.


Distill, .



      
Sandmann (2015)

Sandmann, D. (2015).


Method development in automated mineralogy.


Ph.D. thesis TU Bergakademie Freiberg.



      
Sihvonen et al. (2024)

Sihvonen, T., Duma, Z.-S., & Reinikainen, S.-P. (2024).


Ab-pls-da: Pansharpening tailored for scanning electron microscopy and energy-dispersive x-ray spectrometry multimodal fusion.


Micron, 177, 103578.



      
Sun et al. (2019)

Sun, Y., Zuo, W., & Liu, M. (2019).


RTFNet: RGB-Thermal Fusion Network for Semantic Segmentation of Urban Scenes.


IEEE Robot. and Autom. Lett., 4, 2576–2583.



      
Udayakumar et al. (2020)

Udayakumar, S. et al. (2020).


Chemical and mineralogical characterization of malaysian monazite concentrate.


Min. Metall. & Explor., 37, 415–431.



      
Veličković et al. (2018)

Veličković, P. et al. (2018).


Graph attention networks.


arXiv:1710.10903, .



      
Xu et al. (2019)

Xu, K., Hu, W., Leskovec, J., & Jegelka, S. (2019).


How powerful are graph neural networks?


In International Conference on Learning Representations.



      
Zhang et al. (2021)

Zhang, Y., Sidibé, D., Morel, O., & Mériaudeau, F. (2021).


Deep multimodal fusion for semantic image segmentation: A survey.


Image and Vis. Comput., 105, 104042.



    




  - rev_ev_dfe443b130ce771dd2f68b09 · wrk_a6b82b652e8dc2e3045f07bf · abs_d7f6a8fdb6ff141cff05d3e3 [0, 1816): Ion temperature Ti and electron temperature Te are fundamental kinetic parameters for evaluating tokamak plasma confinement, turbulent transport and magnetohydrodynamic stability. Reliable prediction of their spatiotemporal profiles is essential for long-pulse steady-state operation on the Experimental Advanced Superconducting Tokamak (EAST). However, existing EAST diagnostic systems have obvious measurement limitations, including narrow applicable conditions of charge exchange recombination spectroscopy and severe signal degradation of edge temperature diagnostics during long discharges. Classical physics-based transport codes suffer from high computational cost and error accumulation, while existing data-driven models only separately predict Ti or Te relying on spectral data, lacking joint Ti/Te modeling and failing under missing spectral measurements. In this work, we propose a multi-modal (i.e., global macroscopic diagnostic signals and spectral data) fusion attention neural network for simultaneous reconstruction of Ti/Te profiles on EAST. It leverages an adaptive attention module to weight global diagnostic features and suppress noise interference, employs convolutional layers to extract deep spectral representations, and utilizes multi-head self-attention to facilitate cross-modal feature interaction. Two separate prediction heads are constructed to output full radial distributions of Ti and Te. This work builds the first EAST-oriented joint Ti/Te prediction model compatible with operating scenarios without spectral diagnostics. Hierarchical attention mechanisms excavate nonlinear multi-modal correlations to realize high-performance dual-temperature profile prediction. The source code of this paper is available on https://github.com/Event-AHU/OpenFusion/tree/main/TiTe_Prediction
  - rev_ev_62000d554f893a736eb6c668 · wrk_99e7c05324ab4a162f9ddb4f · abs_8cf7139b8369eba6bdefe281 [0, 1211): Astronomical spectra, which encode rich astrophysical and chemical information, are fundamental to understanding celestial objects and universal laws. The advent of large-scale spectroscopic surveys, generating tens of millions of spectra, presents significant challenges for efficient data processing and analysis. To address these challenges, we develop an AI-powered platform (named ``SpecZoo'') for spectral visualization and analysis. This platform integrates modern information technology and machine learning to lower the barrier to spectral data utilization and enhance research efficiency. Its core functionalities include interactive visualization, automated spectral classification, physical parameter measurement, spectral annotation, and multi-band/multi-modal data fusion, all supported by flexible user and data management systems. It has become an essential tool for the National Astronomical Data Center, directly supporting spectral data processing and research for major projects including LAMOST, SDSS, DESI, and so on. Furthermore, the platform demonstrates strong potential for science-education integration, providing a novel resource for cultivating talent in astronomy and data science.

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-2：文献比较评审预算已耗尽，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_46da0ecbf24ab497313341f4: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 7 次、失败 0 次、未执行 0 项、部分成功 2 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 3 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- 部分单卡核验已保存，但查新点汇总未完成；局部核验不能替代最终裁定。

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

- card_46da0ecbf24ab497313341f4：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- Fusing Global Diagnostic Signals and Spectral Data for Electron and Ion Temperature Profile Prediction on EAST via Attention-based Neural Networks：[https://arxiv.org/pdf/2610.00243](https://arxiv.org/pdf/2610.00243)
- SpecZoo: An AI-Powered Platform for Spectral Analysis and Visualization in Science and Education：[https://arxiv.org/pdf/2603.19555](https://arxiv.org/pdf/2603.19555)
- FSP-Diff: Full-Spectrum Prior-Enhanced DualDomain Latent Diffusion for Ultra-Low-Dose Spectral CT Reconstruction：[https://arxiv.org/pdf/2602.07979](https://arxiv.org/pdf/2602.07979)
- FusionNet: Physics-Aware Representation Learning for Multi-Spectral and Thermal Data via Trainable Signal-Processing Priors：[https://arxiv.org/pdf/2512.19504](https://arxiv.org/pdf/2512.19504)
- Mineral segmentation using electron microscope images and spectral sampling through multimodal graph neural networks：[https://arxiv.org/pdf/2503.03507](https://arxiv.org/pdf/2503.03507)
- AI-Driven HSI: Multimodality, Fusion, Challenges, and the Deep Learning Revolution：[https://arxiv.org/pdf/2502.06894](https://arxiv.org/pdf/2502.06894)
- Band Prompting Aided SAR and Multi-Spectral Data Fusion Framework for Local Climate Zone Classification：[https://arxiv.org/pdf/2412.18235](https://arxiv.org/pdf/2412.18235)
- Spectral Image Data Fusion for Multisource Data Augmentation：[https://arxiv.org/pdf/2405.14883](https://arxiv.org/pdf/2405.14883)
- CryoNet: A Deep Learning Framework for Multi-Modal Debris-Covered Glacier Mapping. A Case Study of the Poiqu Basin, Central Himalaya：[https://arxiv.org/pdf/2605.21527](https://arxiv.org/pdf/2605.21527)
- Real-Time Semantic Segmentation with Optimized RetinaNet Architectures for Embedded Automotive Systems：[https://arxiv.org/pdf/2607.22714](https://arxiv.org/pdf/2607.22714)
- A Semantic Segmentation Algorithm for Pleural Effusion Based on DBIF-AUNet：[https://arxiv.org/pdf/2508.06191](https://arxiv.org/pdf/2508.06191)
- DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction：[https://arxiv.org/pdf/2607.16012](https://arxiv.org/pdf/2607.16012)
- P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation：[https://arxiv.org/pdf/2405.20443](https://arxiv.org/pdf/2405.20443)
- Difference-Driven Gating: Adaptive Feature Fusion for U-Net Decoder：[https://arxiv.org/pdf/2607.11096](https://arxiv.org/pdf/2607.11096)
- UNet#: A UNet-like Redesigning Skip Connections for Medical Image Segmentation：[https://arxiv.org/pdf/2205.11759](https://arxiv.org/pdf/2205.11759)
- From Boundaries to Semantics: Prompt-Guided Multi-Task Learning for Petrographic Thin-section Segmentation：[https://arxiv.org/pdf/2604.14805](https://arxiv.org/pdf/2604.14805)
- Multi-scale frequency separation network for image deblurring：[https://arxiv.org/pdf/2206.00798](https://arxiv.org/pdf/2206.00798)
- UXNet: Searching Multi-level Feature Aggregation for 3D Medical Image Segmentation：[https://arxiv.org/pdf/2009.07501](https://arxiv.org/pdf/2009.07501)
- ELKPPNet: An Edge-aware Neural Network with Large Kernel Pyramid Pooling for Learning Discriminative Features in Semantic Segmentation：[https://arxiv.org/pdf/1906.11428](https://arxiv.org/pdf/1906.11428)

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

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
