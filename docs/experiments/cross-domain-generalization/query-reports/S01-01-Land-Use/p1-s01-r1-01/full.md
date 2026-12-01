# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Land Use and Land Cover Classification |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T05:29:23+00:00 |
| 材料所属时间 | 2026-11-30T05:17:00+00:00 至 2026-11-30T05:29:23+00:00 |
| 查新范围 | 论文相关技术领域 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

Land Use and Land Cover Classification
Using Deep Learning Techniques
by
Nagesh Kumar Uba
A Thesis Presented in Partial Fulfillment of the Requirements for the Degree Master of Science
Approved April 2016 by the Graduate Supervisory Committee:
John Femiani, Chair Anshuman Razdan Ashish Amresh
ARIZONA STATE UNIVERSITY
May 2016

---

## 二、项目科学技术要点

- 将ImageNet图像识别任务训练的深度卷积网络迁移至遥感土地利用分类，并通过微调适配目标任务，以较少标注数据完成高分辨率RGB航拍影像分类。
- 针对地理空间影像特点采用数据集增强方法，以改善土地利用分类器在未见影像上的泛化表现。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s01-r1-01 |
| 输入来源 | mineru |
| 页数 | 53 |
| 参考文献数量 | 1 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 将ImageNet图像识别任务训练的深度卷积网络迁移至遥感土地利用分类，并通过微调适配目标任务，以较少标注数据完成高分辨率RGB航拍影像分类。 | Transfer deep convolutional networks trained for ImageNet image recognition to remote-sensing land-use classification and adapt them to the target task through fine-tuning, enabling classification of high-resolution RGB aerial imagery with limited labeled data. |
| NP-2 | 针对地理空间影像特点采用数据集增强方法，以改善土地利用分类器在未见影像上的泛化表现。 | Apply dataset-augmentation approaches suited to geospatial imagery to improve the generalization of land-use classifiers on unseen imagery. |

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
  - `(all:"ImageNet pretrained" OR all:"ImageNet pre-trained") AND (all:"remote sensing scene classification" OR all:"aerial image classification" OR all:"land use classification")`（arxiv；有命中）
  - `(all:"ImageNet pretrained" OR all:"ImageNet pre-trained") AND (all:"fine-tuning" OR all:"transfer learning" OR all:"convolutional neural network")`（arxiv；部分成功）
  - `(all:"high-resolution aerial image classification" OR all:"remote sensing scene classification") AND (all:"few labeled samples" OR all:"limited training data" OR all:"semi-supervised learning")`（arxiv；零命中）
- **NP-2**
  - `(all:"remote sensing data augmentation" OR all:"geospatial data augmentation") AND (all:"land use classification" OR all:"land cover classification")`（arxiv；零命中）
  - `(all:"remote sensing image augmentation" OR all:"satellite image augmentation") AND (all:"domain generalization" OR all:"cross-domain generalization")`（arxiv；零命中）
  - `(all:"land use classification" OR all:"land cover classification") AND (all:"domain adaptation" OR all:"cross-domain transfer")`（arxiv；有命中）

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

记录 1 轮检索计划，生成 12 张原始证据卡；Validator 通过 11 张，报告采用 11 张，拒绝 1 张。

### 6.2 相关文献

### card_f191b5ba91fdd937a8b197ce · Self-Supervised Pretraining on Satellite Imagery: a Case Study on Label-Efficient Vehicle Detection

- 查新点：NP-1
- 主要贡献：该文在卫星影像上以fMoW数据集进行MoCoTP自监督预训练，并加入适应俯视影像的旋转增强及屏蔽时间视图假负样本的改动；随后将表征迁移至车辆检测与分类，研究标注效率，并报告低标注量下优于ImageNet预训练。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - Self-Supervised Pretraining on Satellite Imagery: a Case Study on Label-Efficient Vehicle Detection：https://arxiv.org/pdf/2210.11815
    - 引文：We apply a method based on MoCo with temporal positives [1] to learn self-supervised representations of remote sensing images, that we improve using (i) additional augmentations for rotational invariance; (ii) a fixed loss function that removes the false temporal negatives in the learning process.
    - 位置：artifact parsed_834622ca575259b166bc575a chars:6341-6639
  - Self-Supervised Pretraining on Satellite Imagery: a Case Study on Label-Efficient Vehicle Detection：https://arxiv.org/pdf/2210.11815
    - 引文：We investigate the benefit of in-domain self-supervised pretraining as a function of the annotation effort, using different budgets of annotated instances for detecting vehicles.
    - 位置：artifact parsed_834622ca575259b166bc575a chars:6648-6826
  - Self-Supervised Pretraining on Satellite Imagery: a Case Study on Label-Efficient Vehicle Detection：https://arxiv.org/pdf/2210.11815
    - 引文：Furthermore, our in-domain SSL model is more label-efficient than ImageNet: when using very limited annotations budgets ( \simeq 20 images totalling  \simeq 12k observables), we outperform ImageNet pretraining by 4 points AP on vehicle detection and 0.5 point mAP on joint detection and classification.
    - 位置：artifact parsed_834622ca575259b166bc575a chars:7001-7303

### card_c28193d4cd7fae0dce32fdef · Domain-Specific Self-Supervised Learning for Cuneiform Sign Representation

- 查新点：NP-1
- 主要贡献：提出面向楔形文字符号识别的领域特定自监督预训练方法 CuneiMAE，并评估其在符号识别及跨时期迁移中的表现；摘要报告其在标注稀缺时优于 ImageNet 预训练基线。
- 相关性：0.63
- 置信度：0.96
- 来源：
  - Domain-Specific Self-Supervised Learning for Cuneiform Sign Representation：https://arxiv.org/pdf/2611.28712
    - 引文：Recognizing cuneiform signs is challenging: sign shapes vary across historical periods, scribal practices, and preservation conditions, while expert annotations are scarce. We study whether domain-specific self-supervised pretraining yields better cuneiform sign representations than generic natural-image pretraining. We pretrain a masked autoencoder, CuneiMAE, on over 900K unlabeled sign crops and compare it with ImageNet-pretrained MAE, CLIP, and DINOv2 on a 218-class sign recognition benchmark. CuneiMAE learns substantially stronger frozen representations (43.7% linear-probe accuracy vs. 25.2% for ImageNet-MAE), with gains over ImageNet-MAE on cross-period transfer. Under fine-tuning, CuneiMAE outperforms ImageNet-pretrained baselines on our internal benchmark, with the largest gains
    - 位置：artifact abs_e032672166d2ae15af043416 chars:0-796
  - Domain-Specific Self-Supervised Learning for Cuneiform Sign Representation：https://arxiv.org/pdf/2611.28712
    - 引文：when labels are scarce (+20.4 pp over ImageNet-MAE with 1% of labels). On an external benchmark, CuneiMAE reaches 69.9% top-1 accuracy after fine-tuning, about 8 pp above the ResNet-18 baseline from prior work. Explicit structural priors, such as edge-guided masking and part bottlenecks, do not improve over standard masked reconstruction. Overall, domain-specific self-supervision shows strong performance on cuneiform recognition tasks, particularly when labels are limited.
    - 位置：artifact abs_e032672166d2ae15af043416 chars:797-1274

### card_9472533131c062abc2063aa4 · RespCCT and FreqCCT: Compact, Explainable and Cost-Aware Convolutional Transformers for Multi-Class Respiratory Disease Classification

- 查新点：NP-1
- 主要贡献：提出 RespCCT 和 FreqCCT 两种紧凑型卷积 Transformer，用随机初始化在呼吸音特征图上进行多类别疾病分类，并比较其与 ImageNet 预训练网络的性能、成本及可解释性相关表现。
- 相关性：0.25
- 置信度：0.99
- 来源：
  - RespCCT and FreqCCT: Compact, Explainable and Cost-Aware Convolutional Transformers for Multi-Class Respiratory Disease Classification：https://arxiv.org/pdf/2611.24323
    - 引文：Chest auscultation depends on the listener, and software that classifies lung sounds could give a second reading where trained listeners are scarce. The most accurate published classifiers fine-tune large pretrained networks, and their accuracy is rarely reported with running cost or paired statistics. This study makes three contributions. (i) It proposes RespCCT and FreqCCT, two compact convolutional transformers of 173,187 and 124,999 parameters that learn from random initialization on mel, constant-Q and cepstral images of 5 s frames from three public databases, ICBHI, KAUH and RD@TR, with 1,665 audio files in seven classes. (ii) It compares both models with five ImageNet-pretrained networks and larger distilled variants on one test set, using paired bootstrap intervals. (iii) It
    - 位置：artifact abs_3deb785eede5c7f394b8fdf2 chars:0-793

### card_b878a4089347e87ff841110d · Sky Monitor AI: classifying night-sky conditions from an observatory all-sky camera with a CNN ensemble, label-free sky types and exact evidence maps

- 查新点：NP-1
- 主要贡献：提出 Sky Monitor AI，利用全天空相机图像分类天况，并结合 CNN 集成、无标签嵌入聚类和可解释证据图等方法；研究还指出，在约 24 个训练夜晚的数据规模下微调更深的 ResNet 层会过拟合。
- 相关性：0.78
- 置信度：0.98
- 来源：
  - Sky Monitor AI: classifying night-sky conditions from an observatory all-sky camera with a CNN ensemble, label-free sky types and exact evidence maps：https://arxiv.org/pdf/2611.14987
    - 引文：Small and remotely operated observatories must decide every night whether the sky is clear enough to observe. We classify frames of the auxiliary all-sky camera of the Higashi-Hiroshima Observatory as clear or cloudy, using 8806 frames from 32 nights. A circular sky mask removes a printed date stamp that would act as a shortcut, and all evaluations use whole held-out nights. On six test nights, hand-crafted sky statistics reach 77.1% accuracy, a small CNN trained from scratch 84.3%, and a validation-selected ensemble of the small CNN and two ImageNet-pretrained ResNet-18 variants 86.7% (AUC 0.924) with the smallest night-to-night scatter. Moonlight is the dominant difficulty: across Moon altitude the ensemble's accuracy varies by 5 percentage points, the hand-crafted model's by 20.
    - 位置：artifact abs_522d784cc88deae64ad3986e chars:0-792
  - Sky Monitor AI: classifying night-sky conditions from an observatory all-sky camera with a CNN ensemble, label-free sky types and exact evidence maps：https://arxiv.org/pdf/2611.14987
    - 引文：Fine-tuning deeper ResNet layers overfits with about 24 training nights, underlining the need to match model capacity to the number of independent nights. The labels were assigned in blocks of 1-2 h, and many remaining errors are mislabelled or partly cloudy frames. Without labels, clustering of pretrained CNN embeddings recovers the clear/cloudy split with 87% purity and isolates frames with water droplets on the camera dome. Gradient-based maps and a rim test indicate that the networks rely on sky regions. For networks ending in global average pooling, the decision decomposes exactly into local logits, giving gradient-free evidence maps and a cloud-cover estimate. We release Sky Monitor AI, an open-source application for single frames, whole nights and live cameras.
    - 位置：artifact abs_522d784cc88deae64ad3986e chars:793-1571

### card_f0518e3d962e8e9ec475c018 · Temporal Pseudo-RGB Encoding for Label-Free Detection of VEEV Infection in Human Brain Endothelial Cells

- 查新点：NP-1
- 主要贡献：提出时间伪 RGB 编码方法，将不同时间点的明场图像作为 RGB 通道输入 ImageNet 预训练卷积神经网络，以利用细胞形态随感染进程的变化检测 VEEV 感染，并联合预测感染状态与感染后时间。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - Temporal Pseudo-RGB Encoding for Label-Free Detection of VEEV Infection in Human Brain Endothelial Cells：10.1016/j.array.2026.101421
    - 引文：Label-free detection of viral infection is central to antiviral screening and pathogen surveillance. Most deep-learning methods analyze individual frames and do not model temporal progression. We evaluate temporal pseudo-RGB encoding, which stacks three time-offset brightfield frames ($t{-}6$ h, $t{-}3$ h, $t$) as the red, green, and blue channels of a single image so that morphological change becomes color and an ImageNet-pretrained convolutional neural network (CNN) can be trained on infection trajectories without architectural modification. In human brain microvascular endothelial cells (HBMVEC) infected with Venezuelan equine encephalitis virus (VEEV) TC-83, a multi-task network predicts infected-versus-mock status and time post-infection in one forward pass. Across three experimental
    - 位置：artifact abs_91d87aab92403ec9633d3c8a chars:0-799

### card_0478211940763ccbdc8d3b85 · Is a CNN-Transformer Ensemble Worth It When a Chest X-Ray Foundation Model Is Available?

- 查新点：NP-1
- 主要贡献：比较胸部X光片分类中ImageNet预训练模型集成与胸片基础模型的表现和成本；报告在该实验设置下，测试的ImageNet模型集成未能优于采用自身训练方案微调的单一胸片基础模型。
- 相关性：0.55
- 置信度：0.99
- 来源：
  - Is a CNN-Transformer Ensemble Worth It When a Chest X-Ray Foundation Model Is Available?：https://arxiv.org/pdf/2611.13014
    - 引文：Ensembles of ImageNet-pretrained convolutional networks and Vision Transformers are a common way to improve multi-label chest X-ray classification. We ask whether such an ensemble is still worth its cost when a model pretrained on chest radiographs is available. On the official patient-disjoint split of NIH ChestX-ray14 (25,596 test images, 2,797 patients), we train five ImageNet-pretrained backbones and the EVA-X-S foundation model with validation-only model selection, compare five fusion rules, and estimate every difference with a patient-level paired bootstrap. EVA-X-S alone reached a test macro-AUROC of 0.828; the five-model ensemble reached 0.814 (difference -0.0136, 95% CI -0.0178 to -0.0098) at about 7.8 times the summed backbone latency and ten times the parameters. Averaging the
    - 位置：artifact abs_a6596ac249a82cb946ebbd1f chars:0-798
  - Is a CNN-Transformer Ensemble Worth It When a Chest X-Ray Foundation Model Is Available?：https://arxiv.org/pdf/2611.13014
    - 引文：five ImageNet models with EVA-X-S changed AUROC by -0.0056 (-0.0095 to -0.0021). With all five ImageNet backbones trained with the EVA-X-S recipe, their ensemble scored 0.817, still -0.0109 (-0.0142 to -0.0076) below EVA-X-S, and across three seeds EVA-X-S varied by at most 0.001 AUROC. Under the ImageNet models' recipe, however, EVA-X-S fell to 0.798. Our full-stacking configuration never outperformed calibrated averaging. In this setting, the tested ImageNet ensembles did not improve on a single chest X-ray foundation model fine-tuned with its own recipe.
    - 位置：artifact abs_a6596ac249a82cb946ebbd1f chars:799-1362

### card_a6b1bc1100ecaf45d9672f96 · Quantum-inspired orthogonal adapters for certifiably robust medical image classification

- 查新点：NP-1
- 主要贡献：提出基于量子启发正交 butterfly 层的微调方法，用于在适配预训练认证网络时保留 Lipschitz 界和认证鲁棒性；该结构以较少可训练参数保持正交，并应用于医学图像分类。
- 相关性：0.55
- 置信度：0.99
- 来源：
  - Quantum-inspired orthogonal adapters for certifiably robust medical image classification：https://arxiv.org/pdf/2611.18775
    - 引文：Medical image classifiers require not only high accuracy but also reliable predictions under small input perturbations. Certified robustness provides mathematical guarantees of prediction stability, but preserving these guarantees when adapting pretrained models to new tasks remains challenging. We propose a fine-tuning approach based on quantum-inspired orthogonal butterfly layers that preserves the Lipschitz bounds of pretrained certified networks. Inspired by quantum circuits of reconfigurable beam splitters, these layers preserve orthogonality by construction using only $\mathcal{O}(n\log n)$ trainable parameters. Their structured design enables efficient classical implementation and offers a path toward future quantum implementations with logarithmic circuit depth under suitable
    - 位置：artifact abs_333e9ae38a68db749ba85d95 chars:0-794
  - Quantum-inspired orthogonal adapters for certifiably robust medical image classification：https://arxiv.org/pdf/2611.18775
    - 引文：connectivity assumptions. Controlled experiments on MNIST and MedMNIST demonstrate improved certified robustness compared with conventional alternatives and, in the DermaMNIST transfer, greater resistance to the tested attacks than low-rank adaptation (LoRA). We then apply it to trichoscopic image classification for alopecia diagnosis and alopecia areata activity assessment. By adapting a certified ImageNet-pretrained network, butterfly fine-tuning achieves approximately twice the certified accuracy of conventional fine-tuning and LoRA, with comparable classification accuracy on the same backbone and data split and similar empirical resistance to the tested adversarial attacks. Larger robustness guarantees, including certificates covering certain image-processing transformations, can be
    - 位置：artifact abs_333e9ae38a68db749ba85d95 chars:795-1592
  - Quantum-inspired orthogonal adapters for certifiably robust medical image classification：https://arxiv.org/pdf/2611.18775
    - 引文：obtained at the cost of reduced accuracy. These results highlight the potential of quantum-inspired butterfly layers for parameter-efficient adaptation of medical image classifiers while preserving the mathematical guarantees underlying certified robustness.
    - 位置：artifact abs_333e9ae38a68db749ba85d95 chars:1593-1851

### card_21f7be2345c9a3234fe033cb · Scale Aware Adaptation for Land-Cover Classification in Remote Sensing Imagery

- 查新点：NP-2
- 主要贡献：提出面向遥感土地覆盖语义分割的尺度感知对抗域适应框架，通过特征判别器与尺度判别器分别处理跨地点特征差异和跨尺度差异，并以尺度注意力模块增强多尺度特征；在跨数据集实验中，该方法优于所比较的域适应基线。
- 相关性：0.88
- 置信度：0.98
- 来源：
  - Scale Aware Adaptation for Land-Cover Classification in Remote Sensing Imagery：https://arxiv.org/pdf/2012.04222
    - 引文：We therefore develop a novel domain adaptation framework that explicitly accounts for scale changes in order to improve generalization in cross-location semantic segmentation for RS imagery.<br>The proposed framework contains dual adversarial discriminators including a standard feature discriminator and a novel scale discriminator as well as a scale attention module. There are separate discriminators for feature and scale adaptation between the source and target domains. The scale attention module selectively weights concatenated multi-scale features to obtain scale-enhanced features.<br>Our novel contributions include:
    - 位置：artifact parsed_aa6cbb2f2f9d050b128448f6 chars:6917-7538
  - Scale Aware Adaptation for Land-Cover Classification in Remote Sensing Imagery：https://arxiv.org/pdf/2012.04222
    - 引文：We show our proposed approach outperforms state-of-the-art domain adaptation methods on several cross-dataset segmentation tasks such as Potsdam  \leftrightarrow  Vaihingen and DeepGlobe  \leftrightarrow  Vaihingen.
    - 位置：artifact parsed_aa6cbb2f2f9d050b128448f6 chars:7975-8190
  - Scale Aware Adaptation for Land-Cover Classification in Remote Sensing Imagery：https://arxiv.org/pdf/2012.04222
    - 引文：We establish that scale is a significant factor for domain adaptation in RS image segmentation. We propose a scale adaptive adversarial learning framework to address the challenging cross-scale, cross-location problem. This framework includes a new scale discriminator that explicitly adapts for differences in scale. It also includes a scale attention module to produce scale-enhanced features. Our framework outperforms standard domain adaptation methods, achieving state-of-the-art results for small (Potsdam  \leftrightarrow  Vaihingen) and large (DeepGlobe  \leftrightarrow  Vaihingen) domain gap scenarios.
    - 位置：artifact parsed_aa6cbb2f2f9d050b128448f6 chars:38783-39395

### card_bf6607e673a58bb87f431d64 · Domain-Adversarial Training of Self-Attention Based Networks for Land Cover Classification using Multi-temporal Sentinel-2 Satellite Imagery

- 查新点：NP-2
- 主要贡献：研究将领域对抗神经网络（DANN）与自注意力 Transformer 分类器结合，用于多光谱、多时相卫星影像的土地覆盖与作物分类；通过源区域与无标签目标区域的对抗式表示学习缩小特征分布差异，并在 BreizhCrops 不同地理区域间测试迁移效果。
- 相关性：0.94
- 置信度：0.98
- 来源：
  - Domain-Adversarial Training of Self-Attention Based Networks for Land Cover Classification using Multi-temporal Sentinel-2 Satellite Imagery：10.3390/rs13132564
    - 引文：In this work, unsupervised domain adaptation is considered in the field of land cover classification from satellite images. The study aims to tackle the problem of low generalization capability of classifiers only trained on a peculiar geographical region dataset. Moreover, the lack of rich available datasets of labeled satellite images increases the interest towards this challenge. In particular, the proposed methodology is intended to investigate the application of representation learning (RL) techniques for domain adaptation when dealing with multi-temporal data. For this purpose, a Transformer Encoder-based classifier is adapted to a Domain-Adversarial Neural Networks (DANN) architecture and trained accordingly.
    - 位置：artifact parsed_17fcf6565bf0bd7b0e157b0a chars:23374-24099
  - Domain-Adversarial Training of Self-Attention Based Networks for Land Cover Classification using Multi-temporal Sentinel-2 Satellite Imagery：10.3390/rs13132564
    - 引文：We carried out a complete set of experiments to compare the Transformer encoder classifier performance with and without DANN. The standard classifier is trained separately on each of the single regions of the dataset, then tested on the other ones. By contrast, DANN models are trained on each source-target pair to gain the desired adaptation capability and tested an all the regions except for the source domain. No validation set is used for model selection. Tests are always performed with the model resulting from a fixed number of training epochs.
    - 位置：artifact parsed_17fcf6565bf0bd7b0e157b0a chars:40484-41037
  - Domain-Adversarial Training of Self-Attention Based Networks for Land Cover Classification using Multi-temporal Sentinel-2 Satellite Imagery：10.3390/rs13132564
    - 引文：classification accuracy, associated with an evident reduction of the features distance metrics MMD from 0.6700 to 0.0104. Moreover, our investigations conduct to a clear identification of the scenarios where it is advantageous to apply the DANN domain adaptation mechanism. More in detail we identified three different cases that highlight the strategy for a correct adoption of the methodology. A graphical visualization of the effect of DANN on the crop classification task has also been proposed and discussed exploiting the 2D class-wise and the 3D principal components of crops features distribution.
    - 位置：artifact parsed_17fcf6565bf0bd7b0e157b0a chars:60192-60797

### card_9558c6eee023fe42666e2abc · A Cycle GAN Approach for Heterogeneous Domain Adaptation in Land Use Classification

- 查新点：NP-2
- 主要贡献：提出一种基于 CycleGAN 的异构域适应土地利用分类方法，在模型中加入分类损失与度量对齐损失，以保持生成图像的标签一致性并对齐不同域的样本关系；在 Google Earth 与 Sentinel-2 影像数据上进行了分类实验。
- 相关性：0.82
- 置信度：0.96
- 来源：
  - A Cycle GAN Approach for Heterogeneous Domain Adaptation in Land Use Classification：https://arxiv.org/pdf/2004.11245
    - 引文：In the field of remote sensing and more specifically in Earth Observation, new data are available every day, coming from different sensors. Leveraging on those data in classification tasks comes at the price of intense labelling tasks that are not realistic in operational settings. While domain adaptation could be useful to counterbalance this problem, most of the usual methods assume that the data to adapt are comparable (they belong to the same metric space), which is not the case when multiple sensors are at stake. Heterogeneous domain adaptation methods are a particular solution to this problem. We present a novel method to deal with such cases, based on a modified cycleGAN version that incorporates classification losses and a metric space alignment term. We demonstrate its power on a
    - 位置：artifact parsed_443cc6805b78d6592a2d0e9e chars:445-1244
  - A Cycle GAN Approach for Heterogeneous Domain Adaptation in Land Use Classification：https://arxiv.org/pdf/2004.11245
    - 引文：NWPU-RESISC45 [10] contains 31,500 images and cover 45 scene classes. The images come from Google Earth, have a size of 256*256 and are in RGB. The spatial resolution of this dataset varies from about 30 m to 0.2 m per pixel.<br>EuroSAT [11], [12] contains 27,000 images and cover 10 scene classes. The images come from Sentinel-2 satellite, are composed by 13 spectral bands and have a size of 64*64.<br>Since EuroSAT dataset contains only 10 classes, we choose to start from this dataset, we look for common classes between the two datasets. We have 9 classes (annual crop, permanent crop, forest, highway, industrial, pasture, residential, river and sea lake) and we choose to merge annual crop and permanent crop into crop because the images were very similar. Then we selected the corresponding one
    - 位置：artifact parsed_443cc6805b78d6592a2d0e9e chars:11329-12126
  - A Cycle GAN Approach for Heterogeneous Domain Adaptation in Land Use Classification：https://arxiv.org/pdf/2004.11245
    - 引文：In this paper, we presented a novel approach for classification with heterogeneous domain adaptation using a cycle GAN based approach. Our contribution lies in the addition of specific classification and metric alignment losses, that also helps in the generation process. Experimental results on a Land Use classification problem involving very different remote sensing images indicate the power of our method, in both semi-supervised and unsupervised settings. Future works will consider ablation studies to fully undertstand the role of each loss independently, and compare with existing unsupervised or semi-supervised deep HDA methods.
    - 位置：artifact parsed_443cc6805b78d6592a2d0e9e chars:15146-15785

### card_5d45409bd8fd83e23932a3f2 · Generalizable Multispectral Land Cover Classification via Frequency-Aware Mixture of Low-Rank Token Experts

- 查新点：NP-2
- 主要贡献：提出 Land-MoE，通过频率感知的低秩 Token 专家模块对视觉基础模型进行参数高效微调，以应对多光谱土地覆盖分类中的光谱偏移；方法结合实例级特征调整与频域调制，并在跨传感器、跨地理条件的任务中取得优于既有方法的表现。
- 相关性：0.88
- 置信度：0.96
- 来源：
  - Generalizable Multispectral Land Cover Classification via Frequency-Aware Mixture of Low-Rank Token Experts：https://arxiv.org/pdf/2505.14088
    - 引文：We introduce Land-MoE, a novel approach for multispectral land cover classification (MLCC). Spectral shift, which emerges from disparities in sensors and geospatial conditions, poses a significant challenge in this domain. Existing methods predominantly rely on domain adaptation and generalization strategies, often utilizing small-scale models that exhibit limited performance. In contrast, Land-MoE addresses these issues by hierarchically inserting a Frequency-aware Mixture of Low-rank Token Experts, to fine-tune Vision Foundation Models (VFMs) in a parameter-efficient manner. Specifically, Land-MoE comprises two key modules: the mixture of low-rank token experts (MoLTE) and frequency-aware filters (FAF). MoLTE leverages rank-differentiated tokens to generate diverse feature adjustments
    - 位置：artifact abs_c5c2e9fc36c8e2b783b7f30b chars:0-797
  - Generalizable Multispectral Land Cover Classification via Frequency-Aware Mixture of Low-Rank Token Experts：https://arxiv.org/pdf/2505.14088
    - 引文：for individual instances within multispectral images. By dynamically combining learnable low-rank token experts of varying ranks, it enhances the robustness against spectral shifts. Meanwhile, FAF conducts frequency-domain modulation on the refined features. This process enables the model to effectively capture frequency band information that is strongly correlated with semantic essence, while simultaneously suppressing frequency noise irrelevant to the task. Comprehensive experiments on MLCC tasks involving cross-sensor and cross-geospatial setups demonstrate that Land-MoE outperforms existing methods by a large margin. Additionally, the proposed approach has also achieved state-of-the-art performance in domain generalization semantic segmentation tasks of RGB remote sensing images.
    - 位置：artifact abs_c5c2e9fc36c8e2b783b7f30b chars:798-1592

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 7 | 有证据 |
| NP-2 | 4 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-2 | T-1 | partial | 7 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 15 | 15 | 30 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 12 |
| Validator 通过卡 | 11 |
| 最终 accepted 卡 | 11 |
| 拒绝记录 | 1 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_f7f74ef139d8897e6d89d748 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 3：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 3：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 4：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 4：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | reviewed | partially_novel | 现有保留判断显示，参考文献分别披露了若干局部机制：有文献使用 ImageNet 预训练网络并进行下游适配或微调，也有文献报告遥感土地利用分类微调及甚高分辨率 RGB 影像分类。但这些披露分散于不同研究，且相关遥感分类实例所用预训练基础并非 ImageNet；没有一篇已评审文献被确认披露了“ImageNet 图像识别预训练深度网络迁移并微调至遥感土地利用分类，同时使用甚高分辨率、正射校正 RGB 影像”的完整组合。部分卡片仅基于摘要或局部材料，且正射校正条件未获确认；未提及不能视为已证实差异。因此，现有材料支持该组合具有一定新颖性，但不足以据此断言所有关键条件均未被既有研究披露。 | — | 0 | 32 |
| NP-2 | insufficient_evidence | — | 现有卡片对两项特征均未形成足以裁定新颖性的完整证据。F1方面，一篇文献确认以 CycleGAN 生成跨域样本并扩充分类训练数据，但未确认该增强是否针对地理空间影像特点设计；其余文献对增强机制的判断为未知，不能据此认定存在或不存在该特征。F2方面，若干文献报告跨区域、跨数据集或跨传感器评估，但现有判断未核实测试影像数据集是否未参与训练；跨域评估本身不足以证明满足这一严格条件。现有材料也未显示同一篇文献披露了两项特征的完整组合，因此无法据此作出点级新颖性裁定。 | semantic_evidence | 0 | 14 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_f191b5ba91fdd937a8b197ce | completed | usable | 已读材料包括该文摘要、方法、实验设置及结果，可用于有限比较其遥感预训练、下游迁移和土地利用分类实验。文中明确采用ImageNet监督预训练作为对照基线，而自身主要采用fMoW上的自监督预训练；也报告了fMoW土地利用分类的微调评估及RGB影像分辨率。已读内容未确认ImageNet预训练网络被用于其下游迁移，也未确认影像经过正射校正；其主要实际迁移任务是车辆检测与分类。 |
| card_c28193d4cd7fae0dce32fdef | completed | usable | 已读摘要及正文片段可用于有限比较：参考文献研究楔形文字符号识别，说明其以 ImageNet-MAE 等作为比较基线，并在下游任务中进行端到端微调；另有外部基准采用 ImageNet-MAE 初始化后继续进行领域预训练。已读材料未涉及遥感土地利用/土地覆盖分类，也未确认正射校正的甚高分辨率可见光 RGB 影像；这些结论仅限于已读内容。 |
| card_9472533131c062abc2063aa4 | completed | partially_usable | 已读材料可用于有限比较：正文明确说明该文提出的 RespCCT、FreqCCT 从随机初始化训练，并将五种 ImageNet 权重网络作为基线在呼吸音分类数据上端到端微调；也说明了输入为音频生成的 mel、CQT 和 MFCC 特征图。材料因此能确认其与 ImageNet 预训练及微调机制的比较背景，但研究对象和输入模态是呼吸音而非遥感影像；已读内容没有说明遥感土地利用分类，也没有涉及正射校正的甚高分辨率可见光 RGB 影像。 |
| card_b878a4089347e87ff841110d | completed | partially_usable | 已读摘要及正文片段可用于比较该文采用 ImageNet 预训练 ResNet-18 进行天况分类的做法，并确认其分类对象为全天空相机夜空图像；正文还说明了冻结骨干、训练线性分类头及尝试微调末层的具体设置。材料未涉及遥感土地利用/土地覆盖分类，也未说明正射校正或甚高空间分辨率影像；因此这些方面不能据此判断。 |
| card_f0518e3d962e8e9ec475c018 | completed | usable | 已读材料可用于有限比较：正文明确说明该文采用 ImageNet 预训练的 ResNet50，并对全部骨干层进行微调，以处理时间伪 RGB 明场显微图像并预测病毒感染条件及感染后时间；同时明确其研究对象、成像方式和任务范围。材料不涉及遥感土地利用/土地覆盖分类，也未确认甚高分辨率正射校正可见光航拍影像的分类条件。 |
| card_0478211940763ccbdc8d3b85 | completed | partially_usable | 已读摘要可用于有限比较：该文明确涉及ImageNet预训练骨干网络，并报告其在胸部X光多标签分类中的训练与集成比较；但摘要未确认这些网络是否以迁移学习方式适配遥感土地利用/土地覆盖任务，也未涉及甚高空间分辨率、正射校正的可见光RGB影像。 |
| card_a6b1bc1100ecaf45d9672f96 | completed | partially_usable | 已读摘要可用于有限比较：参考文献作者提出了以量子启发正交 butterfly 层微调预训练认证网络的方法，并说明其应用于医学图像分类；摘要还明确提到适配认证的 ImageNet 预训练网络。摘要未确认该网络是否为深度卷积网络，也未涉及遥感土地利用/土地覆盖分类或甚高分辨率、正射校正的可见光 RGB 影像。当前判断仅限已读摘要，不能据此推断全文未披露这些内容。 |
| card_21f7be2345c9a3234fe033cb | completed | partially_usable | 已读材料包括摘要及论文部分正文，足以确认该文提出尺度感知的对抗域适应框架，并在 Potsdam、Vaihingen、DeepGlobe 等跨数据集分割任务上报告评估结果。正文还明确比较了图像重采样和数据增强作为尺度失配处理基线，但当前已读片段未说明其采用了适用于地理空间影像的数据集增强机制；已读实验可确认跨数据集测试，但未完整核实各项测试数据与训练数据的具体隔离安排。 |
| card_bf6607e673a58bb87f431d64 | completed | usable | 已读材料足以比较该文的领域适应机制及跨区域测试设置：作者采用 DANN 对源域与目标域特征进行对抗式对齐，并报告在不同区域间训练、测试的分类结果。已读部分未显示该文采用数据集增强；但这不足以推断全文不存在此类方法。 |
| card_9558c6eee023fe42666e2abc | completed | partially_usable | 已读摘要及正文片段可确认该文作者提出并采用 CycleGAN 异构域适应方法，加入分类损失与度量对齐损失，并在 Google Earth 来源的 NWPU-RESISC45 与 Sentinel-2 来源的 EuroSAT 上进行土地利用分类实验；正文还说明生成跨域图像并将其用于最终分类器训练。已读实验材料报告 EuroSAT 上的分类准确率，但未确认其是否在训练未涉及的独立影像数据集上评估泛化。 |
| card_5d45409bd8fd83e23932a3f2 | completed | partially_usable | 已读摘要可用于有限比较：确认该文提出 Land-MoE，以低秩 Token 专家和频域滤波处理多光谱土地覆盖分类中的光谱偏移，并报告跨传感器、跨地理条件实验。摘要未说明采用地理空间数据集增强，也未明确评估数据是否为未参与训练的影像数据集；因此相关机制和评估条件仍需正文核实。 |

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
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 3：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 3：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 4：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 4：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| harness.finalize | NP-2；T-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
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

将ImageNet图像识别任务训练的深度卷积网络迁移至遥感土地利用分类，并通过微调适配目标任务，以较少标注数据完成高分辨率RGB航拍影像分类。

**Reviewer 裁定：** 部分新颖  
**裁定理由：** 现有保留判断显示，参考文献分别披露了若干局部机制：有文献使用 ImageNet 预训练网络并进行下游适配或微调，也有文献报告遥感土地利用分类微调及甚高分辨率 RGB 影像分类。但这些披露分散于不同研究，且相关遥感分类实例所用预训练基础并非 ImageNet；没有一篇已评审文献被确认披露了“ImageNet 图像识别预训练深度网络迁移并微调至遥感土地利用分类，同时使用甚高分辨率、正射校正 RGB 影像”的完整组合。部分卡片仅基于摘要或局部材料，且正射校正条件未获确认；未提及不能视为已证实差异。因此，现有材料支持该组合具有一定新颖性，但不足以据此断言所有关键条件均未被既有研究披露。  
**置信度：** 0.68  
**报告摘要：** 已有研究分别涉及 ImageNet 预训练网络的下游适配，以及遥感土地利用分类中的微调和甚高分辨率 RGB 影像应用。例如，Self-Supervised Pretraining on Satellite Imagery: a Case Study on Label-Efficient Vehicle Detection 在 fMoW 土地利用分类中微调模型，并使用 0.5 米分辨率 RGB 影像，但其迁移基础是 fMoW 自监督预训练，ImageNet 仅作对照；其他文献则在不同领域使用 ImageNet 预训练网络。现有证据未确认单篇文献披露了本查新点所述完整组合，尤其正射校正条件尚未核实。因此，该组合具有一定新颖性，但现有材料不足以断言所有关键条件均未被既有研究披露。  
**未完成原因：** —  
**高度相关 Work：**
  - wrk_f78f8e067440a75bbd7bb73a：已读材料包括该文摘要、方法、实验设置及结果，可用于有限比较其遥感预训练、下游迁移和土地利用分类实验。文中明确采用ImageNet监督预训练作为对照基线，而自身主要采用fMoW上的自监督预训练；也报告了fMoW土地利用分类的微调评估及RGB影像分辨率。已读内容未确认ImageNet预训练网络被用于其下游迁移，也未确认影像经过正射校正；其主要实际迁移任务是车辆检测与分类。
F1：原文将ImageNet监督预训练明确列为与fMoW自监督预训练比较的基线，并称下游模型使用fMoW预训练权重；因此在该文所述实验中，ImageNet网络是对照而非迁移基础。此判断限于文中报告的实验，其他设置未确认。
F2：原文说明fMoW含土地利用分类标签，并将其用于下游分类评估；还明确描述对网络全部参数进行finetuning。因此确认该文采用微调适配遥感土地利用分类，但其预训练权重来自fMoW自监督学习，而非ImageNet。
F3：原文确认分类实验使用fMoW-RGB三波段影像，地面分辨率为0.5米，支持甚高分辨率可见光RGB分类这一部分；已读材料未说明这些影像经过正射校正，故该必要条件尚未确认。 (cards: card_f191b5ba91fdd937a8b197ce)
  - wrk_a99dfbf5560f2cad8246e2f9：已读摘要及正文片段可用于有限比较：参考文献研究楔形文字符号识别，说明其以 ImageNet-MAE 等作为比较基线，并在下游任务中进行端到端微调；另有外部基准采用 ImageNet-MAE 初始化后继续进行领域预训练。已读材料未涉及遥感土地利用/土地覆盖分类，也未确认正射校正的甚高分辨率可见光 RGB 影像；这些结论仅限于已读内容。
F1：正文将 ImageNet-MAE 列为预训练比较基线，并说明外部基准另评估了由 ImageNet-MAE 初始化、再以楔形文字图像继续预训练的检查点；这确认了 ImageNet 预训练模型作为基础的部分机制，但未确认其预训练任务为 ImageNet 图像识别，也未表明该设置用于遥感任务。
F2：正文确认模型在楔形文字符号识别任务上进行下游评估及端到端微调，但已读材料没有说明遥感土地利用/土地覆盖分类；因此无法判断该特征所要求的具体目标任务关系。
F3：已读正文描述的是楔形文字符号裁剪图像及平板图像数据，未确认影像为正射校正的甚高空间分辨率可见光 RGB 航拍影像；现有材料不足以判断该特征。 (cards: card_c28193d4cd7fae0dce32fdef)
  - wrk_46b7c3c3a30413e37e7ad9b2：已读材料可用于有限比较：正文明确说明该文提出的 RespCCT、FreqCCT 从随机初始化训练，并将五种 ImageNet 权重网络作为基线在呼吸音分类数据上端到端微调；也说明了输入为音频生成的 mel、CQT 和 MFCC 特征图。材料因此能确认其与 ImageNet 预训练及微调机制的比较背景，但研究对象和输入模态是呼吸音而非遥感影像；已读内容没有说明遥感土地利用分类，也没有涉及正射校正的甚高分辨率可见光 RGB 影像。
F1：正文明确将五种 ImageNet 权重网络作为预训练基线，并说明其在相同呼吸音帧上端到端微调；这确认了 ImageNet 预训练网络作为迁移基础的机制，但该处描述的是对比基线，且未说明其预训练任务是否具体为 ImageNet 图像识别。
F2：正文确认预训练基线在呼吸音分类帧上端到端微调，但已读材料没有说明其适配遥感土地利用/土地覆盖任务；因此无法判断该特征。
F3：已读正文说明输入由音频帧生成 mel、CQT 和 MFCC 特征图，并据此分类；没有涉及甚高空间分辨率、正射校正或可见光 RGB 影像，故不足以判断该特征。 (cards: card_9472533131c062abc2063aa4)
  - wrk_ab297d5adb74e9454690be96：已读摘要及正文片段可用于比较该文采用 ImageNet 预训练 ResNet-18 进行天况分类的做法，并确认其分类对象为全天空相机夜空图像；正文还说明了冻结骨干、训练线性分类头及尝试微调末层的具体设置。材料未涉及遥感土地利用/土地覆盖分类，也未说明正射校正或甚高空间分辨率影像；因此这些方面不能据此判断。
F1：正文明确称 ResNet-18 在 ImageNet 上预训练，并将其用于该文的天况分类；因此确认了以 ImageNet 预训练深度网络为基础。该文还报告冻结骨干并训练线性分类头，及尝试解冻末层微调。
F2：正文确认网络适配的是全天空相机的晴空/多云分类，并描述了训练分类头及微调设置；但已读材料没有遥感土地利用/土地覆盖任务的依据，故无法判断该特定任务特征。
F3：已读正文描述的是鱼眼全天空相机的夜空彩色图像及其掩膜、缩放和分类流程；没有说明正射校正或甚高空间分辨率可见光RGB影像，故不足以判断该特征。 (cards: card_b878a4089347e87ff841110d)
  - wrk_718d211dc8d13861ff7304af：已读材料可用于有限比较：正文明确说明该文采用 ImageNet 预训练的 ResNet50，并对全部骨干层进行微调，以处理时间伪 RGB 明场显微图像并预测病毒感染条件及感染后时间；同时明确其研究对象、成像方式和任务范围。材料不涉及遥感土地利用/土地覆盖分类，也未确认甚高分辨率正射校正可见光航拍影像的分类条件。
F1：正文明确称 ResNet50 使用 ImageNet 权重初始化，并说明骨干层全部微调；这确认了 ImageNet 预训练网络作为迁移基础。其具体预训练任务是否严格为图像识别任务，所读段落未进一步说明。
F2：正文明确将网络训练用于 VEEV 感染条件分类及感染后时间回归，并说明全部骨干层微调；该文的训练对象和任务是细胞显微图像中的病毒感染分析，而非遥感土地利用/土地覆盖分类，因此与该特征所要求的任务条件不符。
F3：正文明确描述输入为活细胞明场显微图像，并以三个时间点的灰度帧构成伪 RGB 通道；这与该文实际采用的成像对象和输入机制不相容于正射校正航拍影像分类。材料未提供航拍影像的空间分辨率或正射校正信息。 (cards: card_f0518e3d962e8e9ec475c018)
  - wrk_08a9595da0a3f5777f774604：已读摘要可用于有限比较：该文明确涉及ImageNet预训练骨干网络，并报告其在胸部X光多标签分类中的训练与集成比较；但摘要未确认这些网络是否以迁移学习方式适配遥感土地利用/土地覆盖任务，也未涉及甚高空间分辨率、正射校正的可见光RGB影像。
F1：摘要明确称作者训练了五个ImageNet预训练骨干网络，确认了ImageNet预训练网络这一部分；但未说明其预训练任务是否为图像识别，也未确认其作为迁移学习基础的具体适配机制。
F2：摘要所述目标任务是胸部X光多标签分类，并提及按不同方案训练模型，但没有披露遥感土地利用/土地覆盖分类任务或针对该任务的微调机制，故无法判断该特征。
F3：摘要描述的是胸部X光影像分类实验，未说明影像具有甚高空间分辨率、经过正射校正或为可见光RGB；这些必要条件均无法从已读材料确认。 (cards: card_0478211940763ccbdc8d3b85)
  - wrk_6e054f94eefc9144f938c372：已读摘要可用于有限比较：参考文献作者提出了以量子启发正交 butterfly 层微调预训练认证网络的方法，并说明其应用于医学图像分类；摘要还明确提到适配认证的 ImageNet 预训练网络。摘要未确认该网络是否为深度卷积网络，也未涉及遥感土地利用/土地覆盖分类或甚高分辨率、正射校正的可见光 RGB 影像。当前判断仅限已读摘要，不能据此推断全文未披露这些内容。
F1：摘要直接说明作者通过适配认证的 ImageNet 预训练网络进行 butterfly 微调，确认了以 ImageNet 预训练网络为基础并进行适配这一部分；但未说明该网络是否为深度卷积网络，也未明确其预训练任务是否为图像识别，故必要条件尚未全部确认。
F2：摘要确认该方法用于医学图像分类适配，但没有提及遥感土地利用或土地覆盖分类，也未说明面向该任务的微调机制；因此无法判断其是否披露这一特征，不能仅凭应用领域不同认定不符。
F3：摘要所述应用为医学及毛发镜图像分类，未说明影像是否为甚高空间分辨率、正射校正的可见光 RGB 影像；这些成像条件在已读材料中无法确认。 (cards: card_a6b1bc1100ecaf45d9672f96)

**原文核验证据：**
  - rev_ev_c1a80561d2085eaf14f8dc79 · wrk_f78f8e067440a75bbd7bb73a · parsed_834622ca575259b166bc575a [0, 8000): 
Self-Supervised Pretraining on Satellite Imagery: a Case Study on Label-Efficient Vehicle Detection



1st Jules Bourcier

Affiliation: Preligens (ex-Earthcube)

Paris, France

Inria, Univ. Grenoble Alpes,

CNRS, Grenoble INP, LJK

Grenoble, France

jules.bourcier@preligens.com

  
2nd Thomas Floquet

Affiliation: Preligens (ex-Earthcube)

Paris, France

MINES Paris - PSL University

Paris, France

thomas.floquet@preligens.com

  
3rd Gohar Dashyan

Affiliation: Preligens (ex-Earthcube)

Paris, France

gohar.dashyan@preligens.com

  
4th Tugdual Ceillier

Affiliation: Preligens (ex-Earthcube)

Paris, France

tugdual.ceillier@preligens.com

  
5th Karteek Alahari

Affiliation: Inria, Univ. Grenoble Alpes,

 CNRS, Grenoble INP, LJK

Grenoble, France

  
6th Jocelyn Chanussot

Affiliation: Inria, Univ. Grenoble Alpes,

 CNRS, Grenoble INP, LJK

Grenoble, France



Abstract

    
In defense-related remote sensing applications, such as vehicle detection on satellite imagery, supervised learning requires a huge number of labeled examples to reach operational performances. Such data are challenging to obtain as it requires military experts, and some observables are intrinsically rare. This limited labeling capability, as well as the large number of unlabeled images available due to the growing number of sensors, make object detection on remote sensing imagery highly relevant for self-supervised learning.
We study in-domain self-supervised representation learning for object detection on very high resolution optical satellite imagery, that is yet poorly explored. For the first time to our knowledge, we study the problem of label efficiency on this task.
We use the large land use classification dataset Functional Map of the World to pretrain representations with an extension of the Momentum Contrast framework. We then investigate this model’s transferability on a real-world task of fine-grained vehicle detection and classification on Preligens proprietary data, which is designed to be representative of an operational use case of strategic site surveillance.
We show that our in-domain self-supervised learning model is competitive with ImageNet pretraining, and outperforms it in the low-label regime.

  



Index Terms: 
deep learning, computer vision, remote sensing, self-supervised learning, object detection, land use classification, label-efficient learning




I Introduction



Very high resolution (VHR) satellite imagery is one of the key data from which geospatial intelligence can be gathered. It is an essential tool to detect and identify a wide range of objects, on very large areas and on a very frequent basis.
Recently, we have seen the multiplication of available sensors, which has led to a large increase in the volume of data available. This makes it very challenging for human analysts to exploit these data without resorting to automatic solutions.
Deep learning techniques today have been highly effective to perform such tasks.
However, training those models requires very large labeled datasets.
Annotating objects of interest in VHR images can prove to be very costly, being both difficult and time-consuming, and requiring fine domain expertise. In specific contexts such as in geospatial intelligence, the targets can be intrinsically rare, difficult to localize and to identify accurately. This makes the acquisition of thousands of examples impractical, as is typically required for classic supervised deep learning methods to generalize.
Consequently, a major challenge is the development of label-efficient approaches, i.e. models that are able to learn with few annotated examples.




To reduce the number of training samples for difficult vision tasks such as object detection, transfer learning of pretrained neural networks is used extensively. The idea is to reuse a network trained upstream on a large, diverse source dataset. ImageNet [18] has become the de facto standard for pretraining: due to its large-scale and genericity, ImageNet-pretrained models show to be adaptable beyond their source domain, including remote sensing imagery [16].
Nonetheless, the domain gap between ImageNet and remote sensing domains brings questions about the limitations of this transfer when there are very few samples on the task at hand, e.g. the detection of rare observables from satellite images. To fit the distributions of downstream tasks with maximum efficiency, one would ideally use generic in-domain representations, obtained by pretraining on large amounts of remote sensing data. This is infeasible in the remote sensing domain due to the difficulty of curating and labeling these data at the scale of ImageNet. However, imaging satellites provide an ever-growing amount of unlabeled data, which makes it highly relevant for learning visual representations in an unsupervised way.




Self-supervised learning (SSL) has recently emerged as an effective paradigm for learning representations on unlabeled data. It uses unlabeled data as a supervision signal, by solving a pretext task on these input data, in order to learn semantic representations. A model trained in a self-supervised fashion can then be transferred using the same methods as a network pretrained on a downstream supervised task. In the last two years, SSL has shown impressive results that closed the gap or even outperformed supervised learning for multiple benchmarks [8, 3, 7, 2].
Recently, SSL has been applied in the remote sensing domain to exploit readily-available unlabeled data, and was shown to reduce or even close the gap with transfer from ImageNet [1, 15, 25]. Nonetheless, the capacity of these methods to generalize from few labels was not been explored on the important problem of object detection in VHR satellite images.




In this paper, we explore in-domain self-supervised representation learning for the task of object detection on VHR optical satellite imagery. We use the large land use classification dataset Functional Map of the World (fMoW) [5] to pretrain representations using the unsupervised framework of MoCo [8]. We then investigate the transferability on a difficult real-world task of fine-grained vehicle detection on proprietary data, which is designed to be representative of an operational use case of strategic site surveillance.
Our contributions are:


• 

We apply a method based on MoCo with temporal positives [1] to learn self-supervised representations of remote sensing images, that we improve using (i) additional augmentations for rotational invariance; (ii) a fixed loss function that removes the false temporal negatives in the learning process.




• 

We investigate the benefit of in-domain self-supervised pretraining as a function of the annotation effort, using different budgets of annotated instances for detecting vehicles.




• 

We show that our method is better than or at least competitive with supervised ImageNet pretraining, despite using no upstream labels and 3× less upstream data.





Furthermore, our in-domain SSL model is more label-efficient than ImageNet: when using very limited annotations budgets ( \simeq 20 images totalling  \simeq 12k observables), we outperform ImageNet pretraining by 4 points AP on vehicle detection and 0.5 point mAP on joint detection and classification.






II Related work



II-A Self supervised representation learning



SSL methods use unlabeled data to learn representations that are transferable to downstream tasks (e.g. image classification or object detection) for which annotated data samples are insufficient. In recent years, these methods have been successfully applied to computer vision with impressive results that closed the gap or even outperformed supervised representation learning on ImageNet, on multiple benchmarks including classification, segmentation, and object detection [8, 3, 2, 7]. They commonly rely on a pretraining phase, where a neural network, a representation encoder, is trained to solve a pretext task, for w
  - rev_ev_6e36a79470ccd6e8acd27b1b · wrk_f78f8e067440a75bbd7bb73a · parsed_834622ca575259b166bc575a [8000, 16000): hich generating labels does not require any effort or human involvement. Solving the pretext task is done only for the true purpose of learning good data representations that allow for efficient training on a downstream task of genuine interest.






II-B Contrastive learning



Contrastive learning has recently become the most competitive unsupervised representation learning framework, with approaches such as MoCo [8], SimCLR [3], and SwAV [2]. Contrastive methods work by attracting embeddings of pairs of samples known to be semantically similar (positive pairs) while simultaneously repelling pairs of unlike samples (negative pairs). The most common way to define similarity is to use the instance discrimination pretext task [6, 23], in which positives are generated as random data augmentations on the same image, and negatives are simply generated from different images. Thanks to this pretext task, the encoder learns similar representations for several views of the same object instance in an image and distant representations for different instances. Momentum Contrast (MoCo) [8] is a strong contrastive method that implements a dynamic dictionary with a queue and a moving-averaged encoder, which enables building a large and consistent dictionary on-the-fly (see section III-A for more details). In this paper, we adopt a recent geography-aware rework of this approach made by [1].






II-C Representation learning in remote sensing



Building on that success in computer vision, SSL has recently been applied to remote sensing and was shown to reduce or even close the gap with transfer from ImageNet. [11] first made use of contrastive learning for remote sensing representation learning and [12] also apply a spatial augmentation criteria on top of MoCo [8]. These works exploit relevant prior knowledge about the remote sensing domain: the assumption that images that are geographically close should be semantically more similar than distant images. Another way of making the learning procedure geography-aware is to exploit the image time series that one can get from a given geographic area thanks to the frequent revisit of satellites. This approach is adopted by [1], that use spatially aligned images over time to construct temporal positive pairs. With their geography-aware representations learned on the fMoW dataset [5], they improve significantly on classification, segmentation and object detection downstream tasks. However, they do not study label efficiency. In this paper, we apply this method, called MoCoTP, to an operational use-case. We study the label efficiency and bring small extensions to this model, that further improve its performance. In the same vein, [15] present a pipeline for self-supervised pretraining on uncurated remote sensing data and propose a method that learns representations that are simultaneously variant and invariant to temporal changes. They outperform significantly ImageNet pretraining on classification from few labels on medium resolution images (10m). One can also exploit the multi-spectral and multi-sensor nature of remote-sensing. [19] split multispectral images into two different subsets of channels and use them as augmented (positive) views. [20] extend this to multiple sensors, taking subsets of the combination of all bands.
Regarding the domain of pretraining data in remote sensing, [16] show that the relatedness of the pretraining distribution to the downstream task can improve performances in low-labeled settings. However, they only study supervised pretraining and classification tasks, and show that transfer performance is very dependent on the labeling and data curation quality in the pretraining dataset. Therefore this leaves unresolved the problem of obtaining generic representations with less dependence on labels and this is where SSL can help.








III Method



In this section, we detail our approach to explore the applicability of SSL to vehicle detection and classification on optical satellite imagery. The overall procedure is described in Fig. 1. We first pretrain a ResNet-50 backbone on the fMoW dataset [5] in an unsupervised way with a recent SSL method, MoCoTP [1]. See section III-A for details on the approach and section IV-A2 for implementation details.




We use the weights of this pretrained backbone on two downstream tasks: (i) fMoW image recognition task: we inject the weights in a classifier, and perform linear probing and finetuning. See section IV-A for more details. (ii) Vehicle detection and classification on Preligens proprietary data: we inject the weights in a RetinaNet detector [14], and finetune the entire model. See section IV-B2 for implementation details.




Fig. 1: Schematic outline of our method. The top block represents the pretraining phase. The bottom block represents the pretrained weights that are injected into the downstream task model.


III-A Self-supervised learning with MoCo and Temporal Positives



We employ the MoCo [8] framework for contrastive SSL. The base method we use is from the improved variant MoCo-V2 [4].
MoCo learns to match an input query  q  to a key  k^{+}  (representing the encoded views of the same sample) among a set of negative keys  {k^{-}} , using the instance discrimination pretext task [23]. It uses a deep encoder (e.g. a ResNet [9]) to map input image queries and keys to a vector representation space.
Negative keys are extracted with a moving average network (momentum encoder) to maintain consistent representations during training, and are drawn from a memory queue. We refer readers to [8] for details on this.
MoCo uses the popular choice of InfoNCE [17] for the contrastive loss:




	
 \mathcal{L}(q,k^{+})=-\log\frac{e^{(q\cdot k^{+}/\tau)}}{e^{(q\cdot k^{+}/\tau)}+\sum_{k^{-}}e^{(q\cdot k^{-}/\tau)}} 	
	
(1)	





where  \tau  is a temperature scaling parameter.




On top of MoCo, we adopt the extension to temporal views proposed in [1], MoCo with Temporal Positives (MoCoTP). It extends the instance discrimination pretext task to use spatially aligned images from different times as positives. Maximizing similarity between temporal views can provide richer semantic information that extracts persistent scene features over time. The same random augmentations as in MoCo-V2 are also applied on the temporal samples.




Improvements to MoCoTP



Compared to MoCoTP, we further add two modifications to the framework of [1] to improve it:
(i) In addition to the geometric and color perturbations of MoCo-V2, we apply random horizontal flips and rotations by multiples of 90°. Since the data augmentation scheme plays a leading role in contrastive learning [21], we aim to learn representations more suited to overhead images thanks to rotational invariance.
(ii) [1] introduces temporal positives as a drop-in replacement for  q  and  k^{+}  in (1). However, this can introduce false negatives. Indeed, at each iteration of training, it may happen that the set of negatives  {k^{-}}  contains temporal views for samples of the current mini-batch of queries. Such false negatives will cause an incorrect repulsion between the embeddings of similar samples. To what extent this is detrimental to the learned representations depends on the probability of sampling temporal pairs in the training set, as well as on the size of the queue. To avoid the false negatives to interfere with the learning objective, we simply mask out the logits  q\cdot k^{-}  in the InfoNCE loss in (1) for every  k^{-}  that happens to be a temporal view of  q .




After being trained on the pretext task for a given number of iterations, the query encoder is extracted and can be transferred to downstream tasks.








III-B Transfer to dowstream task



Following the MoCoTP pretraining on fMoW, we transfer the obtained weights on two downstream tasks: fMoW image recognition task and a real-world use-case, vehicle detection and classification on Preligens proprietary data. We refer to the downs
  - rev_ev_419e945dc76dfbd3a1d8240e · wrk_f78f8e067440a75bbd7bb73a · parsed_834622ca575259b166bc575a [16000, 24000): tream training initialized with SSL weights learned on the fMoW dataset as fMoW-MoCoTP init. For each downstream task, we compare fMoW-MoCoTP init with two baselines:


• 

IN-sup init: the backbone has been pretrained on ImageNet in a supervised way;




• 

Random init: the backbone is initialized randomly (i.e. no pretraining).












IV Experimental setup



IV-A Pretraining and evaluation on fMoW



IV-A1 Dataset



For the sake of learning semantic representations in remote sensing, we adopt the fMoW dataset [5], following [1]. fMoW is a public dataset of VHR imagery from Maxar Earth observation satellites, is large-scale with 363,571 training images, and covers 207 countries. It provides images from same locations over time. We apply the self-supervised MoCoTP method for pretraining on fMoW using these available temporal views.
fMoW also includes ground-truths labels for functional land use classification with 62 diverse categories with a long-tailed distribution. We do not use those labels for self-supervised pretraining, but use them downstream to evaluate representations learned directly for the classification of the images seen during pretraining.
Following [5] and [1], we use the fMoW-RGB products for our experiments, which provides 3-bands imagery at 0.5m ground resolution. Preprocessing is applied identically to [5] to resize input images to 224×224 pixels.




Ensuing the pretraining stage, the model is evaluated on the land use classification task with the two protocols of linear probing (training a linear classifier on top of frozen features from the pretrained encoder) or finetuning (updating all parameters of the network).
To study the label efficiency of the learned representations, supervised evaluation is performed on 1%, 10%, and 100% of the labeled training data. For 1% and 10% labels, we subsample by preserving the base class distribution. The evaluation metric is the F1-score averaged over classes. Testing is performed on the validation set for comparison with [1], which consists of 53,041 images.






IV-A2 Implementation details



In all our experiments, we use MoCoTP with ResNet-50 for the query and key encoders. Self-supervised pretraining is performed with the following hyperparameters: learning rate of 3e-2 with a cosine schedule, batch size of 256, dictionary queue size of 65536, temperature scaling of 0.2, SGD optimizer with a momentum of 0.9, weight decay of 1e-4. Pretraining is performed for 200 epochs.
For linear probing, we use a learning rate of 1, no weight decay, and only random resized cropping for the augmentations. For finetuning, we use a learning rate of 3e-4 for ResNet weights and 1 for the final classification layer, weight decay of 1e-4, and the same augmentations used for pretraining.
We compare self-supervised pretraining against Random init and IN-sup init, under the different label regimes. Models are trained with cross-entropy loss and evaluated on epoch with the highest top-1 accuracy on the validation set.








IV-B Transfer to vehicle instance detection



IV-B1 Dataset



We describe here the Preligens proprietary datasets used for the transfer to object detection.
We call "S" our base dataset. It consists of 204 Maxar WorldView-3 satellite images at 0.3m resolution, and approximately 120k vehicles.




To study the label efficiency, we subsample this base dataset S into smaller datasets, "XS" and "XXS", targeting respectively 50% and 10% of the observables present in S. We ensure that XXS is included in XS, so that our datasets follow a "Matriochka" structure which simulates the incremental nature of annotation efforts. The sampling strategy is such that the class distribution is satisfactorily preserved. To perform variance experiments on our results, we perform the sampling thrice and get three different variants of the XS and XXS datasets. We proceed similarly for the S training set by selecting other satellite images that match the class distribution of the initial S dataset.




We keep the same validation and testing sets throughout the experiments, and make sure that the geographical sites of the images are distinct between train and test splits. The training and validation raster images are divided into tiles of 512x512 pixels with an overlap of 128 pixels. Positive tiles (i.e. tiles containing at least one instance) are all kept, but only some negative tiles are kept randomly, to focus training efforts on positive tiles while keeping a fair amount of negative tiles.




Ground truth labels are non-oriented bounding boxes of target observables with their class label. Our classification problem is composed of 8 vehicle categories: civilian, military, armored, launcher, ground support equipment (GSE), electronics, heavy equipment (HE), and lifting equipment (LE). The datasets statistics are reported in Table I.




TABLE I: Data statistics for vehicle training, validation and testing sets. For each of the XXS, XS and S training sets, the reported numbers are the mean number of observables between the different sampled sets.








Dataset
Images
Pos. tiles
Neg. tiles
Vehicles
Civilian
Military
Armored
GSE
Launcher
Electronics
HE
LE



XXS
19
597
113
11,833
6,668
3,215
1,516
154
158
64
33
23

XS
108
3,152
599
58,189
32,937
14,719
8,466
571
732
385
237
139

S
204
6,438
1,231
115,617
66,504
29,332
16,148
820
1364
698
432
319

Val
63
2,526
4,178
53,204
31,339
11,919
8,464
607
412
270
130
101

Test
88
–
–
32,550
19,923
7,542
3,872
361
334
237
184
97










IV-B2 Implementation details



The detection model. The object detection model used is a RetinaNet [14] with a ResNet-50 backbone. The RetinaNet employs a ResNet-FPN [13] architecture. The backbone is initialized with the pretrained weights learned on fMoW with MoCoTP, and the specific layers of the RetinaNet are initialized randomly. We finetune the RetinaNet model end-to-end, and use the focal loss objective for the classification [14].




Hyperparameters



We selected a learning rate of 1e-4, an Adam optimizer and a batch size of 8.
We used traditional rotations and flips, as well as CLAHE as data augmentations.
Once the validation loss is converged, the epoch selected for the evaluation of the model is the one achieving the best F1-score calculated on the validation set, with a fixed detection score threshold of 0.15.






Evaluation



The F1-score is computed from the precision-recall curves obtained by varying the detection threshold from 0.15 to 0.9. In the following, we refer to the results on the task of vehicle detection (regardless of the class) as level-1 results, and on the task of joint detection and classification as level-2 results.
The IoU threshold matching the predictions with the ground truths is set to 0.0, which is operationally relevant for observable counting purposes.
In addition to the F1-score, we also compute the level-1 average precision (AP) and level-2 mean average precision (mAP) which are commonly used metrics to evaluate detection models. Level-1 AP measures the area under the precision-recall curve of level-1 detection, and level-2 mAP is the average of the per class APs.












V Results



V-A fMoW classification



Table II shows the results of linear probing and finetuning on the 62-class land use classification task of fMoW. With 100% labels, we see that our improved reproduction of MoCoTP increases performance by 4.36 pts compared to [1] in linear probing and 1.62 pts in finetuning. This shows that the use of the rotation augmentations and the correction of false negatives in the loss function is helpful, especially for linear probing, which closes the gap with finetuning completely. As a note, the sole additional augmentations also improve the baselines Random init and IN-sup init of [1] by 1.29 pts and 0.68 pts respectively.
Moreover, MoCoTP shows impressive label-efficiency: in the semi-supervised settings of 1% and 10% labels, we see that it gives respectively 96% and 8
  - rev_ev_c44a2160b385158da63b3afc · wrk_f78f8e067440a75bbd7bb73a · parsed_834622ca575259b166bc575a [24000, 32000): 7% of the performance of the network trained with 100% labels, and surpassing IN-sup init by large margins. These results indicate that MoCoTP is very efficient at learning semantic features from the upstream dataset. Therefore, this is encouraging in order to transfer to a downstream operational task where labeled data are scarce.




TABLE II: Results on fMoW classification (F1-score in %). For 1% and 10% labels, the values are ’mean (sd)’ across 3 replicates with varying training samples. * denote our improved reproductions as detailed in section III-A



	
1% labels	
10% labels	
100% labels	


	
Frozen	
Finetune	
Frozen	
Finetune	
Frozen	
Finetune	




Random init [1]	
–	
–	
–	
–	
–	
64.71	


IN-sup init [1]	
–	
–	
–	
–	
–	
64.72	


fMoW-MoCoTP init[1]	
–	
–	
–	
–	
64.53	
67.34	


Random init *	
–	
19.29 (1.65)	
–	
51.87 (0.5)	
–	
65.39	


IN-sup init *	
32.41 (0.17)	
39.43 (1.53)	
43.86 (0.07)	
57.32 (0.07)	
50.25	
66.01	


fMoW-MoCoTP init *	
60.05 (0.11)	
60.0 (0.43)	
66.15 (0.11)	
66.35 (0.75)	
68.89	
68.96	







V-B Transfer to vehicle detection



TABLE III: Results of each method on each dataset for vehicle detection (%). The values are ’mean (sd)’ across 3 replicates with varying training samples.








Metric

F1


AP


mAP


Training set
XXS
XS
S
XXS
XS
S
XXS
XS
S



Random init
26.0 (1.9)
55.1 (2.2)
74.7 (1.4)
12.3 (1.9)
46.9 (2.4)
75.3 (3.4)
2.2 (0.3)
8.4 (0.6)
16.3 (0.5)

IN-sup init
61.4 (0.5)
75.1 (0.8)
79.5 (0.6)
56.1 (0.9)
75.6 (0.5)
80.9 (0.9)
9.3 (0.4)
14.9 (0.6)
19.7 (1.1)

fMoW-MoCoTP init
65.1 (0.8)
76.1 (0.4)
79.9 (0.3)
60.1 (1.6)
77.3 (0.1)
81.6 (0.5)
9.7 (0.2)
14.4 (0.4)
19.3 (1.0)








TABLE IV: AP per class (%). Results on GSE and LE are omitted because they are close to zero due to the poor number of examples in the datasets. The values are ’mean (sd)’ across 3 replicates with varying training samples.








Dominant classes

Civilian


Military


Armored




Training set
XXS
XS
S
XXS
XS
S
XXS
XS
S

Random init
14.4 (1.8)
48.1 (1.2)
75.4 (4.5)
3.1 (1.5)
14.8 (0.6)
29.1 (3.2)
0.0 (0.0)
3.9 (3.5)
14.9 (7.7)

IN-sup init
54.2 (1.0)
75.4 (0.8)
81.9 (0.7)
17.2 (3.8)
25.0 (2.1)
32.8 (1.9)
0.8 (0.4)
5.7 (0.8)
21.4 (11.4)

fMoW-MoCoTP init
59.9 (1.0)
79.5 (0.8)
83.6 (1.1)
17.9 (0.9)
25.0 (1.4)
35.4 (3.0)
0.2 (0.1)
6.5 (1.6)
22.4 (11.3)

Rare classes

Launcher


Electronics


HE


Training set
XXS
XS
S
XXS
XS
S
XXS
XS
S

Random init
0.0 (0.0)
0.4 (0.3)
6.0 (2.8)
0.0 (0.0)
0.0 (0.0)
0.1 (0.1)
0.0 (0.0)
0.0 (0.0)
0.0 (0.0)

IN-sup init
0.3 (0.2)
9.4 (2.4)
18.8 (4.7)
0.0 (0.0)
1.5 (0.8)
5.0 (0.2)
0.0 (0.0)
0.3 (0.5)
1.1 (1.0)

fMoW-MoCoTP init
0.1 (0.1)
4.1 (1.1)
13.0 (5.7)
0.0 (0.0)
0.4 (0.4)
1.6 (0.4)
0.0 (0.0)
0.0 (0.0)
0.0 (0.1)








Label efficiency



Table III and Fig. 2 show the results on vehicle detection. The F1-score with fMoW-MoCoTP init is always higher than with IN-sup init or Random init. fMoW-MoCoTP init achieves an F1-score of 65.1% with only 12k observables on dataset XXS. On dataset XS, with 50% less examples than on dataset S, fMoW-MoCoTP init is only 3.8 pts below the score obtained on dataset S.
Moreover, the smaller the dataset, the larger the gap between fMoW-MoCoTP init and IN-sup init or Random init: on dataset S, fMoW-MoCoTP init’s F1-score is 5.20 pts better than Random init on average, and also 0.40 pts better than IN-sup init, whereas on the XXS dataset, fMoW-MoCoTP init’s F1-score is 39 pts better than Random init, and 3.7 pts better than IN-sup init. These results show that self-supervised in-domain pretraining can be competitive with supervised pretraining on ImageNet, and even give better results in low-label regimes.






Dominant vs. rare classes



Table IV shows the AP in level-2. fMoW-MoCoTP init achieves significantly higher results than Random init on these six classes.
fMoW-MoCoTP init achieves higher AP than IN-sup init on the three dominant classes (Civilian, Military and Armored), that cover  \sim 96.5% of the vehicles in our datasets. However, IN-sup init outperforms fMoW-MoCoTP init on the Launcher, Electronics and Heavy Equipment classes. These are very rare classes that cover  \sim 2.2% of the vehicles in our datasets. Since mAP gives equal importance to all classes, this translates into much closer values for mAP scores than level-1 AP scores between fMoW-MoCoTP init and IN-sup init methods, as one can see in Fig. 2.
This might suggest that fMoW-MoCoTP init is lazier and mainly focuses on the dominant classes.
The fMoW dataset used for pretraining contains a long-tailed distribution of semantic categories. One could hypothesize that this leads to representations being more skewed towards over-represented visual concepts than ImageNet, as the latter contains a balanced set of categories, and that such bias may also negatively impact the transfer to under-represented classes downstream. However, further work is needed to provide ground for this hypothesis.




Fig. 2: Graphic view of the results of Table III

 Refer to caption 
Fig. 3: Example of cherry-picked predictions. In this particular case, the models have been finetuned on the dataset S.








VI Conclusion



In this work, we explored the added value of in-domain SSL for a real-world defense-related remote sensing application: vehicle detection and classification on VHR optical satellite imagery. Considering this downstream task, we compared in-domain pretraining on the fMoW dataset with the traditional supervised ImageNet pretraining. We showed that self-supervised pretraining on fMoW is either competitive with or better than supervised ImageNet pretraining, despite using no upstream labels and 3× less upstream data. To study label efficiency, experiments were performed for different downstream dataset sizes, thereby mimicking different annotation budgets. We showed that in-domain SSL pretraining leads to better label efficiency than supervised pretraining on ImageNet. This result is particularly suitable for defense industry use cases, where labeling data is challenging.




Further work could include additional studies such as increasing the amount of in-domain pretraining data, using a vehicle dataset that is more balanced in terms of classes (or deprived of its dominant classes), extending the range of sizes for the downstream dataset, and experimenting other SSL methods, including methods designed specifically for dense downstream tasks like detection such as [22, 10, 24].




Acknowledgments



This work was performed using HPC resources from GENCI–IDRIS (Grant 2021-AD011013097).








References



      
[1]

Ayush, K., Uzkent, B., Meng, C., Tanmay, K., Burke, M., Lobell, D., Ermon, S.:
Geography-aware self-supervised learning. In: Proceedings of the IEEE/CVF
International Conference on Computer Vision. pp. 10181–10190 (2021)



      
[2]

Caron, M., Misra, I., Mairal, J., Goyal, P., Bojanowski, P., Joulin, A.:
Unsupervised learning of visual features by contrasting cluster assignments.
Advances in Neural Information Processing Systems 33, 9912–9924
(2020)



      
[3]

Chen, T., Kornblith, S., Norouzi, M., Hinton, G.: A simple framework for
contrastive learning of visual representations. In: International conference
on machine learning. pp. 1597–1607. PMLR (2020)



      
[4]

Chen, X., Fan, H., Girshick, R., He, K.: Improved baselines with momentum
contrastive learning. arXiv preprint arXiv:2003.04297 (2020)



      
[5]

Christie, G., Fendley, N., Wilson, J., Mukherjee, R.: Functional map of the
world. In: Proceedings of the IEEE Conference on Computer Vision and Pattern
Recognition. pp. 6172–6180 (2018)



      
[6]

Dosovitskiy, A., Springenberg, J.T., Riedmiller, M., Brox, T.: Discriminative
unsupervised feature learning with convolutional neural networks. Advances in
neural information processing systems 27 (2014)



      
[7]

Grill, J.B., Strub, F., Altché, F., Tallec, C., Richemond, P., Buchatskaya,
E., Doersch, C., Avila Pires, B., Guo, Z., Gheshlaghi Azar, M., et al.:
Bootstrap 
  - rev_ev_df378a24906f71f57317d754 · wrk_f78f8e067440a75bbd7bb73a · parsed_834622ca575259b166bc575a [32000, 36432): your own latent-a new approach to self-supervised learning.
Advances in Neural Information Processing Systems 33, 21271–21284
(2020)



      
[8]

He, K., Fan, H., Wu, Y., Xie, S., Girshick, R.: Momentum contrast for
unsupervised visual representation learning. In: Proceedings of the IEEE/CVF
conference on computer vision and pattern recognition. pp. 9729–9738 (2020)



      
[9]

He, K., Zhang, X., Ren, S., Sun, J.: Deep residual learning for image
recognition. In: Proceedings of the IEEE conference on computer vision and
pattern recognition. pp. 770–778 (2016)



      
[10]

Hénaff, O.J., Koppula, S., Alayrac, J.B., van den Oord, A., Vinyals, O.,
Carreira, J.: Efficient visual pretraining with contrastive detection. In:
Proceedings of the IEEE/CVF International Conference on Computer Vision. pp.
10086–10096 (2021)



      
[11]

Jean, N., Wang, S., Samar, A., Azzari, G., Lobell, D., Ermon, S.: Tile2vec:
Unsupervised representation learning for spatially distributed data. In:
Proceedings of the AAAI Conference on Artificial Intelligence. vol. 33, pp.
3967–3974 (2019)



      
[12]

Kang, J., Fernandez-Beltran, R., Duan, P., Liu, S., Plaza, A.J.: Deep
unsupervised embedding for remotely sensed images based on spatially
augmented momentum contrast. IEEE Transactions on Geoscience and Remote
Sensing 59(3), 2598–2610 (2021). https://doi.org/10.1109/TGRS.2020.3007029



      
[13]

Lin, T.Y., Dollár, P., Girshick, R., He, K., Hariharan, B., Belongie, S.:
Feature pyramid networks for object detection. In: Proceedings of the IEEE
conference on computer vision and pattern recognition. pp. 2117–2125 (2017)



      
[14]

Lin, T.Y., Goyal, P., Girshick, R., He, K., Dollár, P.: Focal loss for
dense object detection. In: Proceedings of the IEEE international conference
on computer vision. pp. 2980–2988 (2017)



      
[15]

Mañas, O., Lacoste, A., Giro-i Nieto, X., Vazquez, D., Rodriguez, P.:
Seasonal contrast: Unsupervised pre-training from uncurated remote sensing
data. In: Proceedings of the IEEE/CVF International Conference on Computer
Vision. pp. 9414–9423 (2021)



      
[16]

Neumann, M., Pinto, A.S., Zhai, X., Houlsby, N.: In-domain representation
learning for remote sensing. In: AI for Earth Sciences Workshop at
International Conference on Learning Representations (ICLR). pp. 1–20 (2020)



      
[17]

Oord, A.v.d., Li, Y., Vinyals, O.: Representation learning with contrastive
predictive coding. arXiv preprint arXiv:1807.03748 (2018)



      
[18]

Russakovsky, O., Deng, J., Su, H., Krause, J., Satheesh, S., Ma, S., Huang, Z.,
Karpathy, A., Khosla, A., Bernstein, M., et al.: Imagenet large scale visual
recognition challenge. International journal of computer vision
115(3), 211–252 (2015)



      
[19]

Stojnic, V., Risojevic, V.: Self-supervised learning of remote sensing scene
representations using contrastive multiview coding. In: Proceedings of the
IEEE/CVF Conference on Computer Vision and Pattern Recognition. pp.
1182–1191 (2021)



      
[20]

Swope, A.M., Rudelis, X.H., Story, K.T.: Representation learning for remote
sensing: An unsupervised sensor fusion approach. arXiv preprint
arXiv:2108.05094 (2021)



      
[21]

Tian, Y., Sun, C., Poole, B., Krishnan, D., Schmid, C., Isola, P.: What makes
for good views for contrastive learning? Advances in Neural Information
Processing Systems 33, 6827–6839 (2020)



      
[22]

Wang, X., Zhang, R., Shen, C., Kong, T., Li, L.: Dense contrastive learning for
self-supervised visual pre-training. In: Proceedings of the IEEE/CVF
Conference on Computer Vision and Pattern Recognition. pp. 3024–3033 (2021)



      
[23]

Wu, Z., Xiong, Y., Yu, S.X., Lin, D.: Unsupervised feature learning via
non-parametric instance discrimination. In: Proceedings of the IEEE
conference on computer vision and pattern recognition. pp. 3733–3742 (2018)



      
[24]

Xie, Z., Lin, Y., Zhang, Z., Cao, Y., Lin, S., Hu, H.: Propagate yourself:
Exploring pixel-level consistency for unsupervised visual representation
learning. In: Proceedings of the IEEE/CVF Conference on Computer Vision and
Pattern Recognition. pp. 16684–16693 (2021)



      
[25]

Zheng, X., Kellenberger, B., Gong, R., Hajnsek, I., Tuia, D.: Self-supervised
pretraining and controlled augmentation improve rare wildlife recognition in
uav images. In: Proceedings of the IEEE/CVF International Conference on
Computer Vision. pp. 732–741 (2021)



    




  - rev_ev_fbf7667a892f4143a386cafd · wrk_a99dfbf5560f2cad8246e2f9 · parsed_300d6da1b9d8dd774d416c2f [0, 8000): 
Domain-Specific Self-Supervised Learning for Cuneiform Sign Representation



Asim Niaz

Affiliation: Ludwig-Maximilians-Universität München

Affiliation: Munich Center for Machine Learning (MCML)

  
Morris Alper

Affiliation: University of Miami

  
Shai Gordin

Affiliation: Ariel University

  
Enrique Jiménez

Affiliation: Ludwig-Maximilians-Universität München



Abstract

    
Recognizing cuneiform signs is challenging: sign shapes vary across historical periods, scribal practices, and preservation conditions, while expert annotations are scarce. We study whether domain-specific self-supervised pretraining yields better cuneiform sign representations than generic natural-image pretraining. We pretrain a masked autoencoder, CuneiMAE, on over 900K unlabeled sign crops and compare it with ImageNet-pretrained MAE, CLIP, and DINOv2 on a 218-class sign recognition benchmark. CuneiMAE learns substantially stronger frozen representations (43.7% linear-probe accuracy vs. 25.2% for ImageNet-MAE), with
gains over ImageNet-MAE on cross-period transfer. Under fine-tuning, CuneiMAE outperforms ImageNet-pretrained baselines on our internal benchmark, with the largest gains when labels are scarce (+20.4 pp over ImageNet-MAE with 1% of labels).
On an external benchmark,
CuneiMAE reaches 69.9% top-1 accuracy after fine-tuning, about 8 pp above the ResNet-18 baseline from prior work.
Explicit structural priors, such as edge-guided masking and part bottlenecks, do not improve over standard masked reconstruction.
Overall, domain-specific self-supervision shows strong performance on cuneiform recognition tasks, particularly when labels are limited.

  










1 Introduction



Cuneiform is one of the earliest documented writing systems in human history, preserving over three millennia of historical, administrative, and literary records across more than half a million discovered clay tablets. Automated historical document analysis of these artifacts could accelerate transcription, paleographic comparison, and dating. However, visual recognition remains challenging because individual signs exhibit substantial variation in wedge morphology, orientation, and ductus across centuries, while surface erosion and tablet damage introduce additional physical degradation [3]. These challenges are compounded by the limited availability of consistently annotated sign-level data, as reliable transcription and annotation require specialized expertise in Assyriology [13].




Self-supervised visual representation learning offers a promising route toward data-efficient historical document analysis by enabling encoders to learn useful visual representations from unlabeled imagery prior to downstream supervision [17]. This is particularly attractive for cuneiform, where unlabeled sign images are considerably easier to obtain than expert annotations. However, widely used pretrained visual encoders are typically learned from natural-image datasets such as ImageNet, whose visual statistics differ substantially from impressed wedge patterns on clay, and computational research on cuneiform has largely relied on supervised training or such generic backbones [35, 31, 40, 38]. It therefore remains unclear whether domain-specific self-supervision yields representations better matched to the structural and stylistic variability of cuneiform signs.




We ask: Does domain-specific self-supervision improve the quality of cuneiform representations? How do such advantages depend on the amount of labeled data? Do the learned features transfer across distinct chronological periods and scribal traditions? And do explicit structural priors, such as edge-guided objectives, improve on standard masked reconstruction? These questions are particularly relevant in cultural-heritage settings, where expert labels are limited and target artifacts may differ substantially from the training distribution.




To address these questions, we pretrain a Masked Autoencoder (MAE) with a Vision Transformer backbone (ViT-B/16) from scratch on a curated corpus of 940,602 unlabeled cuneiform sign crops, which we call CuneiMAE. Masked image modeling provides a natural self-supervised objective for cuneiform imagery, requiring the encoder to model relationships among partially observed wedge structures. This mirrors epigraphic practice, in which damaged signs are identified from their surviving wedges.




We evaluate the resulting representations against generic pretrained encoders (ImageNet-MAE, CLIP, and DINOv2) on a 218-class sign recognition benchmark, and on an external CSDD-derived benchmark [13], where we also test a checkpoint initialized from ImageNet-MAE and ProtoSnap’s synthetic training data [27].
The contributions of this work are threefold.





• 

Large-Scale Domain-Specific Pretraining:
We show that MAE pretraining on cuneiform sign crops improves frozen linear probing by 18.45 pp and k-NN accuracy by up to 8.85 pp over ImageNet-MAE, and outperforms it in every cross-period transfer direction.




• 

Label-Efficient and External Evaluation:
We show that domain-specific pretraining provides larger gains under limited supervision, with the advantage narrowing as more labeled data become available. On the external CSDD-derived benchmark, both CuneiMAE checkpoints outperform ResNet-18 after fine-tuning without synthetic data, with the ImageNet-initialized checkpoint achieving the highest accuracy.




• 

Structure-Aware Pretraining Evaluation:
We evaluate edge-constrained masking, edge-weighted reconstruction, dual RGB-edge reconstruction, and a part-bottleneck variant against CuneiMAE, and find that none improves over standard masked reconstruction under controlled 10-epoch pretraining.








To facilitate reproducibility and encourage further work in digital epigraphy, code, pretrained checkpoints, and access instructions to the dataset are publicly available at https://github.com/ElectronicBabylonianLiterature/cuneimae.






2 Related Work



2.1 Computer Vision for Cuneiform



Machine learning has been applied to a range of ancient scripts [33, 14, 2, 19], with cuneiform posing particular challenges due to the visual complexity of impressed wedges on non-uniform, often damaged clay surfaces. Several works model sign structure explicitly, encoding wedge configurations as graphs [23] or localizing individual wedges [34, 16, 27]. Other work applies deep models directly to photographs of tablets for sign detection and recognition [13, 32, 38, 9, 6], including supervised sign classification [36, 40], often supplemented with synthetic training data [31, 35, 4, 27]. We follow the latter approach in classifying sign crops from 2D photographs, but focus on the downstream effect of vision encoder pretraining.




Tablet and sign appearance varies widely across periods, scribes, and digitization conditions [21, 7, 40], and models often transfer poorly across collections [36, 35, 31]. We therefore also evaluate transfer across historical periods.






2.2 Domain-Specific Self-Supervised Learning



Self-supervised methods learn visual representations from unlabeled data using a variety of objectives, including contrastive [8], self-distillation [5, 29], and reconstruction-based [17] approaches; our MAE-based approach falls in the latter category. As foundation vision models are typically pretrained on natural images, self-supervised pretraining has proven effective for adapting to substantially different domains, such as medical imaging [41], remote sensing [10], and, as in our case, visual text [39, 26, 25].




Self-supervision is especially attractive for historical documents, for which annotation is less readily available than for modern texts. Related work on historical document layout analysis has compared in-domain and out-of-domain transfer [12], while an overview reports benefits from document-specific pretraining over ImageNet pretraining and training from scratch [11]. Self-supervision has improv
  - rev_ev_7a736e1c737dc60b0252aefd · wrk_a99dfbf5560f2cad8246e2f9 · parsed_300d6da1b9d8dd774d416c2f [8000, 16000): ed low-resource historical transcription [37], handwritten text recognition with limited labels [22], keyword spotting [20], writer identification [24], and few-shot symbol classification [1]. For cuneiform, ProtoSnap [27] uses fine-tuned diffusion features, but these are dense features used for local correspondence matching rather than global representations for recognition. To our knowledge, domain-specific self-supervised pretraining has not yet been systematically evaluated for cuneiform sign recognition.








3 Method



Our study evaluates whether self-supervised pretraining on cuneiform imagery produces more useful visual representations than generic natural-image pretraining. We use masked autoencoding as the common self-supervised framework and compare an ImageNet-pretrained MAE with a ViT-B/16 MAE pretrained from scratch on unlabeled cuneiform sign crops. Using the same encoder architecture controls for differences in model capacity across the two pretraining regimes. Only on the external CSDD-derived benchmark do we also evaluate CuneiMAE initialized from ImageNet-MAE and further pretrained on cuneiform.




In addition, we evaluate several structure- and part-aware MAE variants. An overview of the pretraining designs and downstream evaluation is shown in Fig. 1.



 Refer to caption 
Figure 1: Overview of the self-supervised pretraining variants for cuneiform sign representation learning. During downstream evaluation, the MAE decoder is discarded and only the pretrained encoder is retained for feature extraction and downstream classification.


3.1 In-Domain Masked Autoencoding for Cuneiform (CuneiMAE)



Let  x\in\mathbb{R}^{H\times W\times C}  denote an input cuneiform sign crop ( H=W=224,C=3 ). The image is partitioned into non-overlapping patches of size  P\times P  ( P=16 ), yielding a sequence of  L=HW/P^{2}=196  patch tokens. Patches are linearly projected into dimension  D=768  and summed with fixed 2D sine-cosine positional embeddings. Following the standard MAE framework, a fixed fraction  \rho=0.75  of patches is randomly masked without replacement. The unmasked visible tokens ( L_{\text{vis}}=(1-\rho)L\approx 49 ) are processed by a standard Vision Transformer encoder (ViT-B/16, 12 blocks, 12 attention heads):




	
 z_{\text{vis}}=\text{Encoder}(x_{\text{vis}}) 	
	
(1)	


The latent tokens  z_{\text{vis}}  are combined with shared, learnable mask tokens  [e_{\text{mask}}]  to restore the full spatial sequence of length  L . A lightweight Transformer decoder (8 blocks, dimension 512, 16 heads) processes the unmasked and mask tokens together with decoder positional embeddings to reconstruct the pixel values of the original patches:







	
 \hat{x}=\text{Decoder}([z_{\text{vis}}\,\|{}\,e_{\text{mask}}]). 	
	
(2)	





The objective minimizes the mean squared error (MSE) evaluated strictly over the masked patch indices  \mathcal{M} :




	
 \mathcal{L}_{\text{pix}}=\frac{1}{|{}\mathcal{M}|{}}\sum_{i\in\mathcal{M}}\|{}x_{i}-\hat{x}_{i}\|{}_{2}^{2}, 	
	
(3)	





where  x_{i}  and  \hat{x}_{i}  denote the normalized pixel targets and reconstructions for patch  i .






3.2 Structure- and Part-Guided Inductive Variants



Sign identity is determined by wedge configuration, while much of each crop is uninformative clay surface. Following prior work that models wedge structure explicitly [23, 34, 16], we test whether biasing pretraining toward edges or compact part-based representations improves the learned features. Each variant modifies a different MAE component and is evaluated as a separate ablation.




3.2.1 Edge-Constrained Masking



We use Sobel-gradient salience to prioritize masking of edge-rich patches. Edge40 masks only the sampled edge-prioritized patches, resulting in an effective masking ratio of 15.8%. Edge75 supplements the same edge-prioritized set with randomly sampled patches to retain the standard 75% masking ratio. Full salience computation and sampling details are provided in the supplementary material.






3.2.2 Edge-Weighted Reconstruction Loss



This variant retains standard 75% random masking but assigns greater reconstruction weight to masked patches with higher edge salience:




	
 \mathcal{L}_{\mathrm{weight}}=\frac{\sum_{i\in\mathcal{M}}w_{i}\lVert x_{i}-\hat{x}_{i}\rVert_{2}^{2}}{\sum_{i\in\mathcal{M}}w_{i}},\qquad w_{i}=1+\lambda_{\mathrm{edge}}\tilde{s}_{i}, 	
	
(4)	


where  \lambda_{\mathrm{edge}}=1.0  and  \tilde{s}_{i}\in[0,1]  is the normalized patch-level edge salience.






3.2.3 Dual RGB-Edge Reconstruction



A shared ViT encoder is paired with separate RGB and edge decoders. Both reconstruct masked patches, and the combined objective is




	
 \mathcal{L}_{\mathrm{dual}}=\mathcal{L}_{\mathrm{pix}}+\lambda_{\mathrm{edge}}\mathcal{L}_{\mathrm{sobel}}. 	
	
(5)	


This tests whether reconstructing wedge-boundary information improves the shared encoder.






3.2.4 Part-Bottleneck MAE



To test whether compact part-based representations are beneficial, we pass visible encoder tokens through a Slot-Attention bottleneck with  K=8  slots and three iterations before decoding. The decoder accesses the slots rather than the original encoder patch tokens, forcing reconstruction information through this compact representation. Full architectural details are provided in the supplementary material.










4 Experimental Setup



4.1 Dataset Curation and Downstream Benchmark



Our annotated dataset consists of 9,877 high-resolution cuneiform tablet images and corresponding expert-annotated sign bounding boxes from the Electronic Babylonian Library (eBL). From these annotations, we extracted 180,759 verified sign crops spanning 15 historical periods. For our classification task, each target class is the identity of a sign (which may have multiple readings). We use this annotated collection to construct the downstream sign-recognition benchmark.




For the downstream benchmark, we retain 218 well-represented sign classes and enforce tablet-disjoint training, validation, and test partitions. The resulting splits contain 105,872 training images from 5,598 tablets, 25,988 validation images from 1,292 tablets, and 39,419 test images from 1,723 tablets.




To avoid self-supervised exposure to evaluation tablets, the CuneiMAE pretraining corpus is restricted to training-tablet data and an additional unlabeled collection that is disjoint from all downstream validation and test tablets. It contains 105,872 annotated crops from the downstream training tablets and 835,693 unlabeled sign crops extracted from a large-scale collection of tablet fragments [6]; details of the crop extraction procedure are provided in the Supplementary Material. This gives an initial total of 941,565 pretraining images. As part of dataset curation, we compared the CSDD crops [13] with these pretraining images and identified 963 overlapping crops. After removing them, 940,602 crops remained, which we split into pretraining training and validation sets. No crop or parent tablet from the downstream validation or test partitions is included in this corpus. Sign-class labels are used only for downstream supervised training and evaluation.






4.2 Evaluation Protocols



4.2.1 Frozen Linear Probing



We first assess the linear separability of the pretrained representations.
The ViT encoder is frozen, and only a newly initialized classification
head is trained on the labeled dataset. Following standard linear-probing
practice, we use the encoder’s [CLS] token by default.
For the Part Bottleneck variant in Table 2, we instead
average the encoder’s patch tokens, excluding [CLS]. The resulting
features pass through a non-affine batch-normalization layer before
entering the linear classifier.






4.2.2 Full and Label-Efficient Fine-Tuning



We next evaluate the pretrained models under end-to-end supervised fine-tuning, where both the encoder and classification head are optimized. To evaluate label efficiency, fine-tuning is r
  - rev_ev_f0c69ea899129594b836ee3e · wrk_a99dfbf5560f2cad8246e2f9 · parsed_300d6da1b9d8dd774d416c2f [16000, 24000): epeated using 1%, 25%, 50%, 75%, and 100% of the available labeled training data. For each supervision level, identical subsets are evaluated across all models. This protocol evaluates how the benefit of domain-specific pretraining changes with increasing supervision.






4.2.3 Frozen k-Nearest-Neighbor Evaluation



To assess the organization of the learned feature space without fitting a classifier, we perform k-nearest-neighbor classification directly on frozen encoder embeddings. All embeddings are L2-normalized, and cosine similarity is used for nearest-neighbor search.




Training embeddings serve as the reference gallery, while test embeddings are used as queries. For each query, the labels of its k nearest neighbors are combined by majority voting to obtain the predicted sign class across  k\in\{1,5,10,15,20\} .






4.2.4 Cross-Period Transfer



A central challenge in cuneiform recognition is the visual evolution of signs across historical periods. We therefore evaluate representation transfer across Old Babylonian (OB), Middle Babylonian (MB), and Neo-Assyrian (NA) periods. Period labels are assigned per tablet from eBL metadata.




For each source-target pair, we retain only sign identities shared by both periods. In frozen linear transfer, the encoder remains fixed while a linear classifier is trained on the source period and evaluated on the target period. We consider four directions: OB \rightarrow MB, MB \rightarrow OB, OB \rightarrow NA, and NA \rightarrow OB.




We additionally perform cross-period  k -NN evaluation, using source-period embeddings as the reference gallery and target-period embeddings as queries, without optimizing any classifier parameters. Because the self-supervised corpus contains unlabeled images from all evaluated periods, these experiments measure cross-period transfer after domain-specific pretraining rather than generalization to a previously unseen historical period.



 Refer to caption 
Figure 2: Qualitative comparison of spatial response maps on held-out cuneiform sign crops. From top to bottom, the rows show input crops, ImageNet-MAE heatmaps, and CuneiMAE heatmaps. Each heatmap is computed from the  \ell_{2}  norms of the final transformer block’s patch tokens. The resulting  14\times 14  grid is bilinearly upsampled to  224\times 224  and min–max normalized separately for each crop and encoder.




4.2.5 CSDD-Derived External Evaluation



We evaluate CuneiMAE on a reconstructed CSDD-derived benchmark [13] containing 187 sign classes, with 3,611 training, 919 validation, and 3,442 held-out test crops. Rare classes are defined as those with fewer than 50 training examples, following ProtoSnap [27]. The reconstructed split uses CSDD’s official tablet-level partition with all currently available tablet images. ProtoSnap’s original 180-class split is documented in its public repository; all experiments reported here use the reconstructed partitions.




Synthetic-data augmentation.



We follow the ProtoSnap-style synthetic augmentation procedure on the reconstructed CSDD-derived benchmark and evaluate its effect for
the ResNet-18 baseline and both CuneiMAE checkpoints
(from-scratch and ImageNet-initialized). Each model is trained on
real CSDD-derived data alone and with additional samples generated
using ProtoSnap’s diffusion-model (SD- [Uncaptioned image] ) and ControlNet
(CN- [Uncaptioned image] ) pipelines. Both augmented settings
use the same staged training procedure.






Full fine-tuning comparison.



We additionally evaluate end-to-end sign classification using
ResNet-18 [18], ViT-B/16 [15],
ImageNet-pretrained MAE [17], and
both CuneiMAE checkpoints. All models
are fine-tuned for 90 epochs without synthetic augmentation.
Model selection is performed on the validation split before evaluation
on the held-out test set.




For all external evaluations, we report overall accuracy, rare-class accuracy, balanced accuracy, and rare-class balanced accuracy.










4.3 Implementation Details



All domain-specific MAE variants use a ViT-B/16 backbone. We pretrain CuneiMAE from scratch for 100 epochs in the main experiments and for 10 epochs in the ablation study, where all structure-aware variants follow the same 10-epoch protocol. These runs use AdamW ( \mathrm{lr}=1.5\times 10^{-4} , weight decay  =0.05 ). For the external CSDD-derived benchmark only, we also evaluate a checkpoint initialized from ImageNet-MAE and further pretrained on cuneiform for 39 epochs. We selected this checkpoint because its validation reconstruction loss was close to that of the 100-epoch checkpoint pretrained from scratch. Standard CuneiMAE uses 75% random masking and normalized-pixel reconstruction. The structure-aware variants modify the objective, masking policy, or architecture as described in Sec. 3. For the 218-class benchmark, frozen linear probes use the [CLS] representation by default with a batch-normalization layer and a linear classifier, trained for 90 epochs using LARS. All internal experiments use direct resizing to  224\times 224 , without random or center cropping. Horizontal flipping is omitted because reflection changes cuneiform sign geometry. Full optimization and preprocessing settings are provided in the supplementary material.








5 Results and Analysis



5.1 Domain-Specific vs. Generic Visual Pretraining



We first evaluate the linear separability of representations learned under generic visual pretraining versus domain-specific pretraining on cuneiform crops. In addition to ImageNet-MAE, we evaluate CLIP (ViT-B/16) [30] and DINOv2 (ViT-B/14) [29] as frozen representation baselines using the same dataset splits and downstream linear-probe protocol. As reported in Table 1, CuneiMAE improves Top-1 accuracy over ImageNet-MAE by 18.45 percentage points (pp; 43.66% vs. 25.21%). Among the generic pretrained baselines, ImageNet-MAE performs best in Top-1 accuracy (25.21%), whereas DINOv2 achieves the highest Top-5 accuracy (50.93%), outperforming ImageNet-MAE (48.45%). CLIP underperforms ImageNet-MAE in both metrics.




Consistent with this result, Fig. 2 shows that the ImageNet-MAE linear probe often produces broader responses across the sign image surface, whereas CuneiMAE tends to produce more localized responses around wedge impressions and sign boundaries. These maps are qualitative visualizations and do not constitute a localization evaluation.




Table 1: Frozen linear probing on the 218-class test set. Best results in bold; second-best underlined.



Pretraining Strategy	
Top-1 (%)	
Top-5 (%)	




Majority-class predictor	
4.08	
–	


ImageNet-MAE	
25.21	
48.45	


CLIP (ViT-B/16)	
20.45	
44.09	


DINOv2 (ViT-B/14)	
24.93	
50.93	


CuneiMAE	
43.66	
66.88	







5.2 Do Explicit Structural Priors Help?



We next compare the five structure-aware variants (Section 3.2) against standard CuneiMAE.




Table 2: Comparison of structure-aware pretraining variants under frozen linear probing on the test split. Best results in bold; second-best underlined. All models in this comparison were pretrained for 10 epochs.



Variant	
Top-1 (%)	
Top-5 (%)	




Edge Loss	
 {{31.32}} 	
 {55.98} 	


Dual Target	
 {{29.72}} 	
 {53.71} 	


Edge40 Masking	
 {21.31} 	
 {44.28} 	


Edge75 Masking	
 \underline{{31.86}} 	
 \underline{{56.62}} 	


Part Bottleneck ( K=8 )	
 {24.56} 	
 {48.84} 	


CuneiMAE-10	
 \mathbf{{34.74}} 	
 \mathbf{{59.06}} 	





As shown in Table 2, Edge Loss and Edge75 Masking remain relatively close to CuneiMAE, while Dual Target performs somewhat lower. Edge75 achieves the highest Top-5 accuracy among the structural variants, although it does not match CuneiMAE. Edge40 and Part Bottleneck substantially reduce linear separability. The Edge40 variant has a much lower effective masking ratio of approximately 15.8%, which leaves considerably more of the image visible. In contrast, Edge75 retains the standard 75% masking ratio but still does not outperform CuneiMAE. Similarly, the Part 
  - rev_ev_8505065fc97e243ff2135464 · wrk_a99dfbf5560f2cad8246e2f9 · parsed_300d6da1b9d8dd774d416c2f [24000, 32000): Bottleneck variant suggests that forcing high-frequency spatial tokens through a  K=8  slot bottleneck may discard fine-grained spatial information required to separate visually similar cuneiform classes.




These results suggest that, under our experimental setting, standard high-ratio masked pixel reconstruction is sufficient to learn useful cuneiform representations, while the evaluated hand-crafted structural constraints provide no additional benefit.






5.3 Label-Efficient Fine-Tuning



In digital epigraphy, obtaining sign annotations from Assyriologists is an expensive bottleneck. To evaluate performance under severe label scarcity, we compare ImageNet-initialized ResNet-18, ImageNet-MAE and CuneiMAE across subsets containing 1%, 25%, 50%, 75%, and 100% of the available training labels.




Table 3: Supervised fine-tuning Top-1 test accuracy (%) across varying train set fractions (%Train; out of 105,872 total images). Reported gains ( \Delta  Gain; in pp) are with respect to ImageNet-MAE (MAE). ResNet-18 is pretrained on ImageNet. Best model results in bold; second-best model underlined.



%Train	
ResNet-18	
MAE	
CuneiMAE	
 \Delta  Gain	




1%	
 15.65 	
 \underline{23.09} 	
 \mathbf{43.53} 	
+20.44	


25%	
 71.94 	
 \underline{75.31} 	
 \mathbf{79.26} 	
+3.95	


50%	
 75.70 	
 \underline{80.01} 	
 \mathbf{82.70} 	
+2.69	


75%	
 77.94 	
 \underline{82.27} 	
 \mathbf{84.45} 	
+2.18	


100%	
 79.63 	
 \underline{83.93} 	
 \mathbf{85.49} 	
+1.56	





The results in Table 3 demonstrate that domain-specific pretraining provides its highest utility in data-starved regimes. At just 1% supervision, CuneiMAE yields a 20.44 pp improvement over ImageNet-MAE and a 27.88 pp improvement over ImageNet-initialized ResNet-18. The gap between CuneiMAE and ImageNet-MAE narrows as supervision increases, to 1.56 pp at 100% supervision. CuneiMAE also consistently outperforms ResNet-18 across all label fractions.






5.4 Neighborhood Structure of Frozen Representations



To evaluate representation quality without optimizing any downstream classification parameters, we examine the local manifold structure using non-parametric  k -nearest-neighbor ( k -NN) classification on frozen,  L_{2} -normalized  [\mathrm{CLS}]  embeddings.




Table 4: Frozen  k -NN classification Top-1 accuracy over varying neighborhoods  k  on the held-out test split (218 classes). Best results in bold.




Backbone	
 k=1 	
 k=5 	
 k=10 	
 k=15 	
 k=20 	




ImageNet-MAE	
6.07	
6.91	
7.79	
8.03	
8.35	


CuneiMAE	
13.74	
14.83	
16.29	
16.88	
16.99	


 \Delta  (pp)	
+7.67	
+7.92	
+8.50	
+8.85	
+8.64	







Across all choices of  k , CuneiMAE embeddings yield substantially higher  k -NN classification accuracy. As shown in Table 4, CuneiMAE achieves 16.29% Top-1 accuracy at  k=10 , more than doubling the 7.79% achieved by ImageNet-MAE, for a gain of 8.50 percentage points. CuneiMAE’s advantage holds across all neighborhood sizes.
To complement the quantitative  k -NN results, qualitative top-3 nearest-neighbor retrieval examples are provided in the supplementary material. These examples include both successes and failures, providing additional insight into the local structure of the frozen embedding spaces.






5.5 Cross-Period Transfer



We evaluate cross-period transfer across OB, MB, and NA using the protocol described in Sec. 4.




As shown in Table 5, domain-specific pretraining consistently outperforms ImageNet-MAE across all evaluated temporal directions by 3.25–10.80 pp.




Table 5: Cross-period transfer Top-1 accuracy (%) under frozen linear probing. Training images are drawn from the source period (left-hand side of “Transfer Split”) and images being evaluated are drawn from the target period (right-hand side). MAE refers to ImageNet-MAE. Best results in bold.



Transfer Split	
MAE	
CuneiMAE	
 \Delta  (pp)	




OB  \rightarrow  MB	
10.25	
21.05	
+10.80	


MB  \rightarrow  OB	
10.71	
17.79	
+7.08	


OB  \rightarrow  NA	
9.10	
14.57	
+5.47	


NA  \rightarrow  OB	
9.72	
12.97	
+3.25	





Cross-period  k -NN evaluation provides complementary evidence from the frozen embedding space.




Table 6: Cross-period non-parametric  k -NN evaluation ( k=10 ) Top-1 accuracy (%). Potential neighbor images are drawn from the source period (left-hand side of “Transfer Split”) and query images being evaluated are drawn from the target period (right-hand side). Majority predicts the most frequent source-period class for all queries. MAE refers to ImageNet-MAE;  \Delta  is relative to MAE. Best results in bold.



Transfer Split	
Majority	
MAE	
CuneiMAE	
 \Delta  (pp)	




OB  \rightarrow  MB	
3.24	
3.70	
6.86	
+3.16	


MB  \rightarrow  OB	
2.21	
3.40	
7.52	
+4.12	


OB  \rightarrow  NA	
4.70	
3.30	
5.04	
+1.74	


NA  \rightarrow  OB	
5.76	
3.97	
6.17	
+2.20	





Table 6 shows that ImageNet-MAE features score above the majority-class baseline in two transfer directions but fall below it in the other two, indicating limited sign-discriminative neighborhood structure across periods. CuneiMAE exceeds this baseline in all four directions, by 3.62 and 5.31 pp for OB/MB transfers and by 0.34 and 0.41 pp for transfers involving NA. Absolute accuracy remains low, consistent with the substantial differences in morphology between OB and NA sign forms which often bear little visual similarity.






5.6 CSDD-Derived External Evaluation



We evaluate ProtoSnap-style staged training and synthetic augmentation on the reconstructed 187-class CSDD-derived benchmark described in Sec. 4.2.5, using direct resizing to  224\times 224  without cropping. A supplementary preprocessing ablation examines the effects of crop-and-flip preprocessing relative to direct resizing and reports additional direct-resizing results for CuneiMAE checkpoints pretrained for 10 and 27 epochs.




Table 7: Sign-classification performance on the reconstructed 187-class
CSDD-derived test split (%) [13] without cropping.
CSDD denotes training on real data only.
SD- [Uncaptioned image]  and CN- [Uncaptioned image]  use synthetic samples from the released
ProtoSnap diffusion and ControlNet models, respectively.
Augmented runs use 8 epochs of training on real and synthetic data,
followed by 10 epochs of fine-tuning on real data.
Bal. denotes balanced accuracy.
Bold marks the best result for each metric within each model block.



Model / Setting	
Acc.	
Rare Acc.	
Bal.	
Rare Bal.	


ResNet-18	


CSDD	
58.72	
46.14	
37.08	
32.90	


+SD- [Uncaptioned image] 	
62.99	
52.66	
40.86	
37.04	


+CN- [Uncaptioned image] 	
63.80	
52.41	
40.54	
36.48	


CuneiMAE (scratch)	


CSDD	
67.49	
57.29	
43.32	
39.27	


+SD- [Uncaptioned image] 	
69.05	
60.47	
48.54	
45.22	


+CN- [Uncaptioned image] 	
67.78	
58.64	
47.67	
44.24	


CuneiMAE (ImageNet init.)	


CSDD	
68.74	
60.63	
50.21	
47.06	


+SD- [Uncaptioned image] 	
70.48	
62.37	
50.55	
47.28	


+CN- [Uncaptioned image] 	
67.93	
59.33	
48.82	
45.66	





Table 8: Sign-classification performance on the reconstructed 187-class
CSDD-derived test split (%) after 90 epochs of end-to-end fine-tuning
without synthetic augmentation. Checkpoints are selected on the
validation split. Bal. denotes balanced accuracy.
For each metric, the best result is in bold and the second-best
is underlined.




Model	
Acc.	
Rare Acc.	
Bal.	
Rare Bal.	




ResNet-18	
61.97	
49.93	
39.30	
35.27	


ViT-B/16 [15]	
58.02	
47.39	
35.16	
31.39	


ImageNet-MAE [17]	
56.54	
44.65	
33.35	
29.19	


CuneiMAE (scratch)	
67.55	
58.44	
47.90	
44.54	


CuneiMAE (ImageNet init.)	
69.87	
60.78	
51.82	
48.60	







Table 7 reports sign-classification
performance for the ImageNet-pretrained ResNet-18 baseline and
both CuneiMAE checkpoints. The real-only ResNet-18 baseline achieves 58.72% accuracy on the reconstructed 187-class split. For reference, ProtoSnap [27] reported 58.43% on its original 180-class split. SD- [Uncaptioned image]  improves all four metrics for ResNet-18 and both CuneiMAE checkpoints. CN- [Uncaptioned image]  improves al
  - rev_ev_b2702891b02f9766be98173d · wrk_46b7c3c3a30413e37e7ad9b2 · parsed_ef18e8fb9e30881723791764 [0, 8000): 
RespCCT and FreqCCT: Compact, Explainable and Cost-Aware Convolutional Transformers for Multi-Class Respiratory Disease Classification



Auntor Chakma

Email: auntorchakma@gmail.com

Affiliation: ELITE Research Lab, New York, NY, USA

Corresponding author: Corresponding author.

  
Mst. Farhana Akter

Email: farhanaaktermst@gmail.com

Affiliation: Department of Computer Science and Engineering, East Delta University, Abdullah Al Noman Road, Noman Society, East Nasirabad, Khulshi, Chattogram, 4209, Bangladesh

  
Abu Henaf Rashid Ahmad Mufti

Email: muftiahmad963@gmail.com

Affiliation: Department of Computer Science and Engineering, United International University, United City, Madani Avenue, Badda, Dhaka, 1212, Bangladesh

  
Asmana Yasmin

Email: asmanayasmin@gmail.com

Affiliation: Department of Computer Science and Engineering, East Delta University, Abdullah Al Noman Road, Noman Society, East Nasirabad, Khulshi, Chattogram, 4209, Bangladesh



Abstract

    
Chest auscultation depends on the listener, and software that classifies lung sounds could give a second reading where trained listeners are scarce. The most accurate published classifiers fine-tune large pretrained networks, and their accuracy is rarely reported with running cost or paired statistics. This study makes three contributions. (i) It proposes RespCCT and FreqCCT, two compact convolutional transformers of 173,187 and 124,999 parameters that learn from random initialization on mel, constant-Q and cepstral images of 5 s frames from three public databases, ICBHI, KAUH and RD@TR, with 1,665 audio files in seven classes. (ii) It compares both models with five ImageNet-pretrained networks and larger distilled variants on one test set, using paired bootstrap intervals. (iii) It measures the cost of every pipeline stage on one CPU thread, tests whether attribution maps depend on the trained weights, and probes whether the learned features reveal the recording source. On the test fold, RespCCT reaches an accuracy of 98.13% and a macro F1 of 0.970, and FreqCCT reaches 97.58% and 0.951. Over five folds, RespCCT with three seeds reaches 97.65% and 0.959, and FreqCCT with one seed reaches 96.95% and 0.941. The two strongest pretrained networks reach a macro F1 of 0.984, whereas RespCCT needs 2.0 to 64.6 times less weight storage. Computing the three input images takes longer than running either model, and a linear probe identifies the source database with 0.958 accuracy. A team can weigh accuracy against storage and time before device testing.

  



Keywords: 

Respiratory sound classification , Digital auscultation , Compact convolutional transformer , Explainable artificial intelligence , Knowledge distillation , Shortcut learning , Computational cost




1 Introduction



Chest auscultation is usually the first examination of a patient with a breathing complaint, and its value depends on who is listening. This matters because chronic respiratory diseases were the third leading cause of death worldwide in 2019, with 4.0 million deaths and 454.6 million prevalent cases, and chronic obstructive pulmonary disease (COPD) accounted for 3.3 million of those deaths GBD 2019 Chronic Respiratory Diseases Collaborators [2023]. In one study, 185 physicians and medical students matched 24 recorded respiratory sounds from children to standard descriptions, and only the pulmonologists scored significantly better than the other groups Hafke-Dys et al. [2019]. A study at four teaching hospitals found the same gradient, with an overall accuracy of 60.3% for medical students, 53.4% for interns, 68.8% for residents and 80.1% for fellows Kim et al. [2021]. Software that classifies a recorded sound could provide a second reading at the point of care, for example on a phone paired with a digital stethoscope or on a small computer in a community clinic Huang et al. [2023].




Published classifiers of lung sounds largely share one design, in which the waveform is converted into an image of its energy over time and frequency and a convolutional network assigns the image to a class. Huang et al. describe this combination as the most common one in the field Huang et al. [2023]. The strongest results on the ICBHI database come from large networks, most of them pretrained on images or audio. On the official split, where each breathing cycle is labeled as normal, crackle, wheeze or both, the ICBHI Score rose from 58.29% for a co-tuned ResNet-50 with ImageNet weights Nguyen and Pernkopf [2022] to 62.37% for an Audio Spectrogram Transformer pretrained on ImageNet and AudioSet Bae et al. [2023], and to 66.55% for a multi-view spectrogram transformer He et al. [2024]. These models were built for accuracy, whereas a screening tool also has to run on inexpensive hardware, and Huang et al. note that the price of electronic stethoscopes already limits their use in low-resource areas Huang et al. [2023]. Compact models for diagnostic labels exist. Roy et al. pooled ICBHI, KAUH and RD@TR for seven classes, reported 98.88% accuracy and ran their network on a Raspberry Pi 4 Roy et al. [2024], and Park et al. ran a 264 K-parameter CNN on a Raspberry Pi 5 with a neural processing unit Park et al. [2025]. Size is only one requirement, because Rudin argues that high-stakes decisions call for models whose reasoning can be checked Rudin [2019].




This progress leaves five questions open for a team that has to choose and deploy a model. First, it is unclear how close a compact transformer can come to pretrained networks when it learns from lung sounds alone. Compact convolutional transformers (CCTs) reach 98% accuracy on CIFAR-10 from scratch with 3.7 M parameters Hassani et al. [2021], but, to our knowledge, they have not been tested on pooled respiratory databases, and the compact respiratory models above were not compared with pretrained networks through paired intervals. Second, accuracy is normally reported without its cost and without paired statistics, so a difference of one or two percent cannot be told from noise (Section 2.1). Third, it has not been tested, to our knowledge, whether knowledge distillation, in which a small student model is trained to match the outputs of teacher models Hinton et al. [2015], Gou et al. [2021], can pass pretrained knowledge to a compact transformer trained on lung sounds. Fourth, attribution maps are usually shown without a check that they depend on the trained model, and the recording source can act as a shortcut that no map reveals Geirhos et al. [2020], which matters here because three of the seven classes come from a single database. Fifth, models are called small because their parameter count is low, while the conversion of sound into images runs on the same device and is left out of the cost, although on a microcontroller the MFCC computation was estimated at 763 ms against 127 ms for the network that reads it Abadade et al. [2024].




The present study answers the five questions within one experimental design. A total of 1,665 audio files from ICBHI, KAUH and RD@TR were pooled into seven diagnostic classes and cut into 5 s frames, and each frame was represented by a mel spectrogram, a constant-Q transform and cepstral coefficients, the same three views that Roy et al. used Roy et al. [2024]. Two CCTs, RespCCT and FreqCCT, were trained on these frames from random initialization, because a convolutional tokenizer allows a transformer to learn from small datasets without pretraining Hassani et al. [2021]. Five ImageNet-pretrained networks, two larger CCT variants and their distilled versions were then scored on the same test frames, and every difference between two models was given a paired bootstrap interval. The same trained models were examined with a randomization test, occlusion and Shapley attributions and a probe for the source database, and each stage of the pipeline was timed on one CPU thread. Because the pooled data tie some classes to one source, the accuracy is reported t
  - rev_ev_258c3fd2b4ed2d6ec2c2d120 · wrk_46b7c3c3a30413e37e7ad9b2 · parsed_ef18e8fb9e30881723791764 [8000, 16000): ogether with the source probe, which measures how much of it could come from the source.




Addressing these questions, this paper makes the following contributions.


1. 

Two compact models. RespCCT with 173,187 parameters and 0.69 MB and FreqCCT with 124,999 parameters and 0.50 MB learn from random initialization on three stacked time–frequency images of each 5 s frame. On seven pooled classes RespCCT reaches an accuracy of 98.13% and a macro F1 of 0.970 on the test fold, and 97.65% and 0.959 over five folds and three seeds.




2. 

A paired comparison. Five ImageNet-pretrained networks, two larger CCT variants and an ensemble are scored on the same 2,359 test frames, and every difference carries a file-level bootstrap interval. MobileViT XXS and EfficientNet-B0 lead RespCCT with accuracies of 99.11% and 99.15%, and ShuffleNetV2, MobileNetV3 Small and ResNet-18 cannot be separated from it.




3. 

A test of knowledge distillation. Two pretrained teachers, MobileViT XXS and MobileNetV3 Small, were distilled into CCT-M with 967,619 parameters, which reaches an accuracy of 98.64% and a macro F1 of 0.975. Its accuracy gain over RespCCT is 0.0051 with a 95% interval of  - 0.0004 to  + 0.011, so it is not reliable, and the distilled runs also change the mixup and label smoothing.




4. 

Checks on the explanations. The class-weighted rollout loses its rank correlation with the original map, from 0.95 to 0.17, when the trained weights are randomized, occlusion and Shapley maps differ between classes with mean profile correlations of 0.29 and 0.28, and a linear probe names the source database from the 64-dimensional embedding with an accuracy of 0.958, against 0.582 for always naming the largest source.




5. 

A cost account of the whole pipeline. Parameters, operations, weight storage, activation memory, per-transform timing, and PyTorch and ONNX Runtime latency are reported together. The three input images take 29.6 ms per frame, of which the constant-Q transform takes 25.0 ms, against 6.43 ms for the RespCCT network.





Neither model is the most accurate in the comparison. MobileViT XXS and EfficientNet-B0 reach accuracies of 99.11% and 99.15% and a macro F1 of 0.984, against 98.13% and 0.970 for RespCCT, and the intervals of these gaps in macro F1 exclude zero. RespCCT and FreqCCT need no pretrained weights, they store 0.69 MB and 0.50 MB, and RespCCT has 5.5 times fewer parameters than MobileViT XXS. On one CPU thread the RespCCT network takes 6.43 ms per 5 s frame without its view gate and the whole pipeline takes 36.0 ms, of which 29.6 ms is spent on the three input images. Their cost is reported for every stage, so that a team with limited hardware can choose a model size with the trade-offs in view.




The remainder of the paper follows the five questions. Section 2 groups earlier work by the problem it leaves open and compares the studies reviewed in Table 1. Section 3 describes the three databases with their class and source mix, the preprocessing and the three input images, the two proposed models, the pretrained baselines, the training and distillation recipe, and the statistical, explanation and cost tests. Section 4 reports the results in the order of the questions, Section 5 discusses the choice of device, the explanation checks and the choice between a compact and a pretrained model, Section 6 gives the limitations and future work, and Section 7 concludes. Figure 1 gives an overview of the study.



 Refer to caption 
Figure 1: Overview of the study, covering data pooling and framing, three time–frequency images per frame, the compact and reference models and the evaluation steps.




2 Related work



2.1 Databases, labels and metrics



Results from different studies can be compared only when it is clear what each database labels and how each score was obtained, and the three collections used here differ on both counts. ICBHI holds 920 annotated recordings, about 5.5 hours, from 126 subjects, and its 6,898 respiratory cycles are labeled for crackles and wheezes, with a diagnosis for each patient Rocha et al. [2019]. KAUH contains chest-wall recordings of 112 subjects, 35 healthy and 77 with conditions such as asthma, heart failure and COPD, each exported with three stethoscope filters Fraiwan et al. [2021b], and RD@TR provides 12-channel recordings labeled by five COPD severities Altan et al. [2020]. Labels at the level of a breathing cycle and at the level of a patient define two different tasks, because a wheeze can occur in asthma, in COPD and in other conditions. A model that finds wheezes therefore does not name the disease, and results for the two tasks cannot be compared. Metrics and splits vary as well. On the official ICBHI split, cycle-level studies report the ICBHI Score, the mean of sensitivity and specificity, and published values rose from 58.29% for a co-tuned ResNet-50 in 2022 Nguyen and Pernkopf [2022] to 66.55% for a multi-view spectrogram transformer in 2024 He et al. [2024]. Diagnostic studies more often report accuracy on random splits, with 99.01% for a dual-channel CNN–LSTM trained on MFCC features of 5,054 augmented ICBHI samples Zhang et al. [2024a], and 99.23% on ICBHI and 98.48% on KAUH with RD@TR for binary COPD detection Dong et al. [2026]. Data quality adds variation, since removing poor recordings raised diagnostic accuracy from 88% to 97% in one interstitial lung disease cohort but not in a second Fava et al. [2024]. None of these studies reports paired intervals between models on a shared test set.






2.2 Pretrained and compact transformers



Whether a transformer can learn from a few thousand lung sound frames depends on how far it relies on pretraining. Vision transformers trained on mid-sized datasets score a few percent below ResNets of comparable size, and they overtake them only after pretraining on 14 M to 300 M images Dosovitskiy et al. [2021]. The Audio Spectrogram Transformer Gong et al. [2021] and its respiratory adaptations start from ImageNet and AudioSet weights Bae et al. [2023], Kim et al. [2024a]. Compact convolutional transformers reduce this dependence with a convolutional tokenizer and sequence pooling, reaching 98% accuracy on CIFAR-10 from scratch with 3.7 M parameters, and variants as small as 0.28 M parameters Hassani et al. [2021]. These results come from images, and the present study tests the CCT design on pooled lung sounds.






2.3 Compact respiratory models and their cost



Interest in small respiratory models is older than the present transformer designs, yet the comparisons that justify them against pretrained networks rarely carry paired statistics or a count of what the input images cost. Acharya and Basu combined a CNN with a recurrent network, reached an ICBHI Score of 66.31% on four classes, and cut memory fourfold by weight quantization without loss of performance Acharya and Basu [2020]. Roy et al. pooled three databases for seven classes and reported 98.88% accuracy in five-fold cross-validation with 0.414 M parameters, above that of fine-tuned ResNet-50, MobileNet and ShuffleNetV2, and their network needed 3.48 s per segment on a Raspberry Pi 4 Roy et al. [2024]. EasyNet uses two convolution layers on 3 s frames and reports accuracies of 0.997 on ICBHI, 1.0 on KAUH and 0.998 on both combined Hassan et al. [2024]. Quantization Jacob et al. [2018] and microcontroller-scale design Lin et al. [2020] shrink such models further, but image cost is seldom separated from network cost. On an Arduino Nano 33 BLE Sense, the MFCC computation of a normal-versus-asthma classifier was estimated at 763 ms, against 127 ms for the CNN that reads it Abadade et al. [2024]. The present study adds paired intervals and times each input image separately.






2.4 Multiple input representations



Studies that treat the time–frequency image as a design variable have compared single representations, patches of one spectrogram and stacks of several views, and each choice i
  - rev_ev_3bb7d6a46be85a0d33707b3d · wrk_46b7c3c3a30413e37e7ad9b2 · parsed_ef18e8fb9e30881723791764 [16000, 24000): mplies a different cost. Pham et al. compared log-mel, gammatone, stacked MFCC and constant-Q spectrograms one at a time and found constant-Q weakest Pham et al. [2021]. MVST fuses patches of several shapes from one mel spectrogram with a gate He et al. [2024], while Park et al. stacked mel, chroma and MFCC images for a 264 K-parameter CNN that reached 89.46% accuracy on a Hailo-8 accelerator attached to a Raspberry Pi 5 Park et al. [2025]. Metadata also help, since text on sex, age, device and body location raised the best ICBHI Score by 1.17% Kim et al. [2024b], and sex and age improved contrastive pretraining Moummad and Farrugia [2023]. Roy et al. fused mel, constant-Q and MFCC views in separate streams and found that networks reading one or two of the views were less accurate than the three-view network Roy et al. [2024]. To our knowledge, none of them reports the computation time of each transform next to the accuracy lost when it is removed, which Section 4.7 measures.






2.5 Knowledge distillation



A small model can inherit pretrained knowledge without carrying the pretrained network, which is the aim of knowledge distillation and the reason it suits devices with limited memory. Hinton et al. compressed the knowledge of an ensemble into a single model that is easier to deploy Hinton et al. [2015], and a survey groups later variants by the knowledge transferred, the training scheme and the teacher–student architecture Gou et al. [2021]. For respiratory sounds, Pham et al. distilled a 4.5 M-parameter teacher into a 0.6 M-parameter student that matched its ICBHI Score of 0.84 on three disease classes Pham et al. [2021], and soft labels from an ensemble raised the ICBHI Score of a single model to 64.39% Toikkanen and Kim [2025]. Both studies used ICBHI alone, whereas here two small pretrained networks teach compact transformers trained from scratch on pooled databases (Section 3.6).






2.6 Explanation checks and shortcut cues



Attribution maps are easy to produce and easy to over-read, and a map that looks plausible to a clinician may not depend on what the model learned. Adebayo et al. found some saliency methods independent of both the model and the data, so their maps barely change when trained weights are randomized Adebayo et al. [2018], and reviews disagree on how far such maps should be trusted in high-stakes use Samek et al. [2021], Rudin [2019]. A second risk lies in the data. Shortcuts are decision rules that score well on standard benchmarks but fail to transfer Geirhos et al. [2020], and for lung sounds the stethoscope and the recording site are such cues. RespireNet fine-tuned an ImageNet-pretrained ResNet-34 separately for each recording device and reached an ICBHI Score of 56.20% Gairola et al. [2021], and stethoscope-guided contrastive training with gradient reversal reached 61.71% Kim et al. [2024a]. Both reduce the device effect in training, but neither measures the source information left in the learned features, which the present study measures alongside a randomization check on the maps.






2.7 Summary of open issues



Taken together, the studies above leave five issues open, and each one matches a question of Section 1. Compact transformers have not been tested on pooled respiratory databases, and compact respiratory models are rarely scored against pretrained networks on one test set. Published results come from different protocols and are reported without paired intervals, so small differences cannot be judged. Distillation into compact transformers trained from random initialization on pooled databases has not been reported. Attribution maps are seldom checked against randomized weights, and the source information in the learned features is not measured. Finally, the cost of the input images is rarely counted next to that of the network, although it can exceed it. Table 1 compares the studies reviewed in this section.




Table 1: Thirteen studies on respiratory sound classification. Results are quoted as reported and are not comparable across class sets, metrics and splits.





Year
	


Study
	


Method
	


Reported result
	


Limitation
	


Addressed here
	






2020
	


Acharya and Basu Acharya and Basu [2020]
	


CNN–RNN, patient-specific tuning, weight quantization
	


ICBHI Score 66.31%, memory cut fourfold
	


No comparison with pretrained networks
	


Same data and metrics for all models
	




2021
	


Gairola et al. Gairola et al. [2021]
	


RespireNet, ResNet34 with ImageNet weights, device-specific fine-tuning
	


ICBHI Score 56.20%
	


Needs ImageNet weights
	


Training from random initialization
	




2022
	


Nguyen and Pernkopf Nguyen and Pernkopf [2022]
	


Fine-tuned ResNets, co-tuning, device correction
	


ICBHI Score 58.29%
	


Needs ImageNet weights, source information not measured
	


Source probe on learned features
	




2023
	


Bae et al. Bae et al. [2023]
	


Pretrained AST, patch-mix contrastive learning
	


ICBHI Score 62.37%
	


Large pretrained model
	


Training from random initialization
	




2024
	


He et al. He et al. [2024]
	


Multi-view patches of one mel spectrogram, gated fusion
	


ICBHI Score 66.55%
	


One transform, cost not reported
	


Three transforms, removed one at a time
	




2024
	


Zhang et al. Zhang et al. [2024a]
	


Dual-channel CNN–LSTM on MFCC
	


Accuracy 99.01% (ICBHI, random split)
	


One input representation
	


Paired comparison on one test set
	




2024
	


Roy et al. Roy et al. [2024]
	


triple-scale self-operational network, seven pooled classes
	


accuracy 98.88% (five-fold), 0.414 M parameters, 0.0055 GFLOPs, 3.48 s per segment on a Raspberry Pi 4
	


compared with fine-tuned ResNet-50, MobileNet and ShuffleNetV2 without paired intervals, transform time not separated
	


paired intervals and per-transform timing
	




2024
	


Kim et al. Kim et al. [2024a]
	


Stethoscope-guided supervised contrastive learning with gradient reversal
	


ICBHI Score 61.71%
	


Device effect reduced in training, not measured in the learned features
	


Source probe on learned features
	




2024
	


Abadade et al. Abadade et al. [2024]
	


TinyML pipeline on an Arduino Nano 33 BLE Sense
	


MFCC estimated at 763 ms against 127 ms for the CNN
	


estimated timing, two classes
	


measured timing of all three images and every model
	




2024
	


Hassan et al. Hassan et al. [2024]
	


two-layer CNN on 3 s frames
	


accuracy 0.997 (ICBHI), 1.0 (KAUH), 0.998 (combined)
	


no comparison with pretrained networks
	


same test set and metrics for all models
	




2024
	


Kim et al. Kim et al. [2024b]
	


text–audio model with metadata
	


ICBHI Score 1.17% above the previous best
	


large pretrained model
	


training from random initialization
	




2025
	


Park et al. Park et al. [2025]
	


mel, chroma and MFCC stacked, 264 K-parameter CNN
	


accuracy 89.46%, Raspberry Pi 5 with Hailo-8
	


compared with five baselines, ResNet50 among them, without paired intervals
	


paired bootstrap intervals on one test set
	




2026
	


Dong et al. Dong et al. [2026]
	


CNN, BiLSTM and vision transformer hybrid, binary COPD detection
	


Accuracy 99.23% (ICBHI), 98.48% (KAUH with RD@TR)
	


Two classes only
	


Seven pooled classes
	









3 Methodology



3.1 Dataset description and class distribution



The data were pooled from three public databases so that the models meet more than one recording device and cohort, namely ICBHI Rocha et al. [2019], KAUH Fraiwan et al. [2021b] and RD@TR Altan et al. [2020]. Seven diagnostic classes were kept, namely COPD, healthy, asthma, pneumonia, upper respiratory tract infection (URTI), bronchiectasis and bronchiolitis. Recordings with any other diagnosis were not used. ICBHI also holds lower respiratory tract infection, but only two recordings, and a class of two recordings cannot be divided between training, validation and test folds Zhang et al. [2024a]. In all, 1,665 audio files from 247 patients gave 11,902 f
  - rev_ev_a00678968e6e7dccebf54b4c · wrk_46b7c3c3a30413e37e7ad9b2 · parsed_ef18e8fb9e30881723791764 [24000, 32000): rames of 5 s (Table 2). The pool is strongly unbalanced, since COPD supplies 9,837 frames (83%), mostly from ICBHI and RD@TR. Class and source are also tied. URTI, bronchiectasis and bronchiolitis come only from ICBHI, 513 of the 520 asthma frames come from KAUH, and RD@TR contributes only COPD. A rule that assigns each source its most frequent class would reach 86.3% accuracy (10,272 of 11,902 frames), and Section 4.9 tests how much of this source information the models absorb. The three rarest classes together have 52 audio files from 27 patients.




Table 2: Composition of the pooled data. Frames are 5 s windows before augmentation, and test frames are those of fold 0.



Class	
Audio files	
Patients	
Frames	
Test frames	
Frames by source	


COPD	
1,324	
115	
9,837	
1,967	
ICBHI 6,055, RD@TR 3,629, KAUH 153	


Healthy	
140	
61	
828	
139	
KAUH 588, ICBHI 240	


Asthma	
97	
33	
520	
101	
KAUH 513, ICBHI 7	


Pneumonia	
52	
11	
355	
70	
ICBHI 259, KAUH 96	


URTI	
23	
14	
159	
35	
ICBHI 159	


Bronchiectasis	
16	
7	
112	
29	
ICBHI 112	


Bronchiolitis	
13	
6	
91	
18	
ICBHI 91	


Total	
1,665	
247	
11,902	
2,359	
	







3.2 Audio preprocessing and data augmentation



Audio files differ in device, length and loudness, so every audio file passed through the same cleaning, which is close to the preprocessing that Roy et al. reported for the same databases Roy et al. [2024]. Each audio file was converted to mono and resampled to 4 kHz, which covers the 0 to 2 kHz band used here. Audio files shorter than 5 s were zero padded. Frames of 5 s (20,000 samples) were cut every 2.5 s, which gives 50% overlap. The mean breathing cycle in ICBHI lasts 2.7 s Nguyen and Pernkopf [2022], so a 5 s frame holds on average 1.9 cycles, enough to contain a full inspiration and expiration while keeping the input image small. The frame length was fixed beforehand and was not compared with other lengths in this study. In each frame the DFT bins from 0 to 1 Hz were set to zero to remove offset and slow drift, and the frame was divided by its largest absolute sample, so that loudness could not decide the class (Table 3).




Balancing was done on the pooled frames before the folds were drawn. Augmented copies of every class other than COPD were generated until each class matched COPD, which gave 9,837 frames per class and 68,859 in all. The five folds were then drawn from this pool, stratified by class, and only the original frames of the test fold were kept for testing (2,359 frames for fold 0). For fold 0, the four training folds held 55,087 frames, of which 5,509, 10%, were drawn at random for validation with the same class proportions and including augmented copies, and 49,578 were used for training. Each copy applied one of four equally likely operations. These were time stretching with a rate from 0.85 to 1.15, pitch shifting by up to  \pm 3 semitones, additive Gaussian noise with amplitude factor 0.001 to 0.01, or all three in sequence. Test frames were never augmented. The only augmentation during training was the time masking of Section 3.6.






3.3 Feature extraction with mel, CQT and MFCC



Each frame is turned into three images of how its energy is distributed over time and frequency, and the stack of three is the network input, much as color planes form a photograph. The three views describe the same frame in different ways. The mel spectrogram gives a perceptually spaced view of the whole 0 to 2 kHz band, the constant-Q transform gives frequency bins of equal ratio that are dense at low frequencies, where the mel filters are coarse, and the cepstral coefficients describe the spectral envelope in 30 numbers per column. The band of 0 to 2 kHz contains the respiratory sound range of about 60 to 2,000 Hz Molaie and Moradi [2015]. Table 3 gives the reason for every setting, and Section 4.7 tests whether all three views are needed. Figure 2 gives the stages, Figure 3 shows one real frame per class, and Table 3 lists the parameters. Features were computed with librosa McFee et al. [2015] (the version preinstalled in Google Colab at the time of the runs), with its default centring, which pads each frame by  N/2  samples at both ends.




The mel spectrogram starts from the short-time Fourier transform. For a padded frame  \tilde{x}[n]  and a Hamming window  w[n]  of length  N=1024  with hop  H  (Eq. (1)),




	
 X[k,t]=\sum_{n=0}^{N-1}w[n]\,\tilde{x}[n+tH]\,e^{-j2\pi kn/N},\qquad k=0,\dots,N/2, 	
	
(1)	


with  t=0,\dots,T-1  and  T=1+\lfloor L/H\rfloor , which gives 39 columns for  H=524  and 40 for  H=512 . The power spectrum is pooled by  M=64  triangular filters  H_{m}[k]  between 0 and 2 kHz on the Slaney mel scale (linear below 1 kHz and logarithmic above), expressed in decibels relative to the maximum and clipped 80 dB below it (Eq. (2)),




	
 \begin{split}P_{m}[t]&=\sum_{k}H_{m}[k]\,|X[k,t]|^{2},\\
S_{\mathrm{mel}}[m,t]&=\max\!\Big(10\log_{10}\frac{P_{m}[t]}{\max_{m^{\prime},t^{\prime}}P_{m^{\prime}}[t^{\prime}]},\,-80\Big).\end{split} 	
	
(2)	


The constant-Q transform (CQT) uses windows whose length shrinks as frequency rises, so that every bin has the same ratio  Q  of center frequency to bandwidth (Eq. (3)),




	
 \begin{split}X_{\mathrm{cq}}[k,t]&=\frac{1}{\sqrt{N_{k}}}\sum_{n=0}^{N_{k}-1}w_{N_{k}}[n]\,\tilde{x}[n+tH_{q}]\,e^{-j2\pi Qn/N_{k}},\\
f_{k}&=f_{\min}2^{k/B},\quad Q=\frac{1}{2^{1/B}-1},\quad N_{k}=\Big\lceil\frac{Qf_{s}}{f_{k}}\Big\rceil,\end{split} 	
	
(3)	


with  k=0,\dots,63 ,  f_{\min}=32.7  Hz,  B=12  bins per octave and  H_{q}=512 . The 64 bins reach about 1.24 kHz and are dense at low frequencies, where the mel filters are coarse. The image is  10\log_{10}|X_{\mathrm{cq}}|^{2}  relative to its maximum and clipped at  -80  dB, as in Eq. (2). The mel frequency cepstral coefficients (MFCC) Davis and Mermelstein [1980] apply an orthonormal discrete cosine transform to the log energies of a 30-band mel filter bank with the same window, hop 512 and 0 to 2 kHz range (Eq. (4)),




	
 c[n,t]=\gamma_{n}\sum_{m=1}^{30}\ell_{m}[t]\cos\!\Big(\frac{\pi n}{30}\big(m-\tfrac{1}{2}\big)\Big),\qquad n=0,\dots,29, 	
	
(4)	


where  \ell_{m}[t]  is the band energy in decibels clipped 80 dB below its maximum,  \gamma_{0}=\sqrt{1/30}  and  \gamma_{n}=\sqrt{2/30}  for  n\geq 1 . All 30 coefficients are kept. Each image  S  is scaled to  [0,1]  by  \tilde{S}=(S-\min S)/(\max S-\min S+10^{-8})  and resized by bilinear interpolation to 64 \times 40, and the three images are stored in half precision. Algorithm 1 summarizes the complete path from an audio file to a class.




Algorithm 1  Inference path from an audio file to class probabilities


              1:
              
              
            audio file  r , trained model  f_{\theta} , either RespCCT or FreqCCT




              2:
              
              
            class probabilities  \hat{p}_{j}\in[0,1]^{7}  for every frame  j  of  r 




              3:
              
              
            convert  r  to mono, resample to  f_{s}=4  kHz, zero pad to at least 5 s  \triangleright  input




              4:
              
              
            cut frames  x_{j}  of  L=20{,}000  samples with a hop of 10,000 samples  \triangleright  framing




              5:
              
              
            for each frame  x_{j}  do




              6:
              
              
              set the DFT bins from 0 to 1 Hz to zero and invert the DFT  \triangleright  cleaning




              7:
              
              
               x_{j}\leftarrow x_{j}/\max_{n}|x_{j}[n]| 




              8:
              
              
               S_{\mathrm{mel}}\leftarrow  Eq. (2)  \triangleright  images




              9:
              
              
               S_{\mathrm{cq}}\leftarrow  Eq. (3)




              10:
              
              
               S_{\mathrm{mfcc}}\leftarrow  Eq. (4)




              11:
              
              
              for  S\in
  - rev_ev_82723e48f581b134f9736fbb · wrk_46b7c3c3a30413e37e7ad9b2 · parsed_ef18e8fb9e30881723791764 [32000, 40000): \{S_{\mathrm{mel}},S_{\mathrm{cq}},S_{\mathrm{mfcc}}\}  do




              12:
              
              
                \tilde{S}\leftarrow(S-\min S)/(\max S-\min S+10^{-8}) , resized to  64\times 40 




              13:
              
              
              end for



              14:
              
              
               X_{j}\leftarrow[\tilde{S}_{\mathrm{mel}};\tilde{S}_{\mathrm{cq}};\tilde{S}_{\mathrm{mfcc}}]\in[0,1]^{3\times 64\times 40} 




              15:
              
              
               \hat{p}_{j}\leftarrow f_{\theta}(X_{j})   \triangleright  Eqs. (5)–(7)




              16:
              
              
            end for



              17:
              
              
            return  \{\hat{p}_{j}\} , and for a file-level label the most frequent  \arg\max_{k}\hat{p}_{j,k} 






 Refer to caption 
Figure 2: Preprocessing and image generation. A cleaned 5 s frame is converted into mel, CQT and MFCC images, which are scaled, resized and stacked.

 Refer to caption 
Figure 3: One real frame per class, with its waveform and the three images before resizing.


Table 3: Preprocessing, augmentation and image parameters, with the reason for each setting.





Stage
	


Item
	


Value
	


Reason
	






Signal
	


Sampling rate, channels
	


4 kHz, mono
	


keeps the 0 to 2 kHz band analyzed here and gives 20,000 samples per 5 s frame
	


	


Frame length, hop
	


5 s (20,000 samples), 2.5 s (10,000 samples)
	


a 5 s frame holds on average 1.9 breathing cycles of ICBHI with a mean cycle of 2.7 s Nguyen and Pernkopf [2022], and 50% overlap doubles the number of frames without new recordings
	


	


Drift removal
	


DFT bins 0 to 1 Hz set to zero
	


removes offset and slow drift below the band of respiratory sounds
	


	


Scaling
	


Division by the maximum absolute value
	


removes loudness differences between devices, so that loudness cannot decide the class
	




Augmentation
	


Stretch, pitch, noise
	


0.85 to 1.15,  \pm 3 semitones, factor 0.001 to 0.01
	


each copy changes tempo, pitch or background noise within these ranges and keeps the label of the frame it was made from
	




Mel view
	


Bands, FFT, hop, window
	


64 (Slaney), 1024 (256 ms), 524 (131 ms), Hamming, 0 to 2000 Hz
	


64 rows match the 64 CQT bins, 1024 points give a resolution of 3.9 Hz, the hop gives 39 columns close to the 40 of the other views, and the band is the full range available at 4 kHz
	


	


Level
	


dB with an 80 dB floor
	


limits the weight of near-silent bins
	




CQT view
	


Bins, per octave, lowest frequency, hop
	


64, 12, 32.7 Hz, 512 (128 ms)
	


one bin per semitone up to about 1.24 kHz, dense at low frequencies where the mel filters are coarse, and 40 columns per frame
	




MFCC view
	


Coefficients, mel bands, FFT, hop
	


30, 30, 1024, 512, orthonormal DCT-II
	


every coefficient of a 30-band bank is kept, so no cepstral detail is discarded, and the hop gives 40 columns
	




Image
	


Scaling, size, storage
	


Min–max to [0, 1] per view, bilinear to 64 \times 40, 3 \times 64 \times 40, float16
	


the same value range for every view, one grid for stacking the three views, and half the storage of 32-bit floats
	







3.4 Proposed model architectures



3.4.1 RespCCT



RespCCT is a compact convolutional transformer Hassani et al. [2021] (Figure 4, Table 4). It replaces the patch cutting of a vision transformer Dosovitskiy et al. [2021] with a small convolutional tokenizer, which suits small datasets, and it was kept small on purpose so that it can run where large pretrained networks cannot.




View gate. The three views are first reweighted, because they are not equally informative. With  \bar{x}\in\mathbb{R}^{3}  the spatial mean of each view,  \sigma  the logistic sigmoid and  \rho  the ReLU (Eq. (5)),




	
 g=2\,\sigma\big(W_{2}\,\rho(W_{1}\bar{x}+b_{1})+b_{2}\big)\in(0,2)^{3},\qquad\hat{X}_{c}=g_{c}X_{c}, 	
	
(5)	


where  W_{1}\in\mathbb{R}^{8\times 3}  and  W_{2}\in\mathbb{R}^{3\times 8} . The factor 2 lets the gate raise a view as well as lower it. The gate has 59 parameters.




Convolutional tokenizer. Two stages of 3 \times 3 convolution (64 channels, with bias), ReLU and 3 \times 3 max pooling with stride 2 reduce the 64 \times 40 plane to 16 \times 10. The map is read row by row into 160 tokens  z_{i}\in\mathbb{R}^{64} . Each token already sees its neighbors through the convolutions, so no positional embedding is added.




Transformer encoder. Four pre-norm blocks follow. For tokens  Z\in\mathbb{R}^{160\times 64} , a block computes (Eq. (6))




	
 \begin{split}Z^{\prime}&=Z+\mathrm{MHA}(\mathrm{LN}(Z)),\\
Z^{\prime\prime}&=Z^{\prime}+W_{4}\,\mathrm{GELU}(W_{3}\,\mathrm{LN}(Z^{\prime})+b_{3})+b_{4},\end{split} 	
	
(6)	


with multi-head attention Vaswani et al. [2017]  \mathrm{MHA}(Y)=[h_{1};\dots;h_{4}]W^{O}  and  h_{i}=\mathrm{softmax}\big(YW_{i}^{Q}(YW_{i}^{K})^{\top}/\sqrt{16}\big)YW_{i}^{V} , that is, four heads of width 16 and a feed-forward width of 128. Stochastic depth randomly skips blocks during training.




Sequence pooling and classifier. A linear layer scores each output token of the fourth block, and a softmax over the 160 scores gives pooling weights. The frame representation and class probabilities are (Eq. (7))




	
 a_{i}=\frac{\exp(u^{\top}z_{i}+b_{u})}{\sum_{j=1}^{160}\exp(u^{\top}z_{j}+b_{u})},\quad r=\sum_{i=1}^{160}a_{i}z_{i},\quad\hat{p}=\mathrm{softmax}(W_{c}r+b_{c}), 	
	
(7)	


with  W_{c}\in\mathbb{R}^{7\times 64} . RespCCT has 173,187 parameters (173,128 without the gate) and needs 124.2 MFLOPs per frame.



 Refer to caption 
Figure 4: RespCCT architecture with the parameter count of each stage, and the lower panel expands one transformer block.


Table 4: RespCCT layers and parameters (input 3 \times 64 \times 40).





Stage
	


Operation and output
	
Parameters	






View gate
	


Linear(3,8), ReLU, Linear(8,3),  2\sigma 
	
59	




Tokenizer
	


2 \times [Conv 3 \times 3 (64), ReLU, MaxPool 3/2/1], 160 \times 64
	
38,720	




Encoder
	


4 blocks of LN, MHA (4 heads), LN, MLP 64, 128, 64
	
4 \times 33,472	




Sequence pooling
	


Linear(64,1), softmax over tokens
	
65	




Classifier
	


Linear(64,7)
	
455	




Total
	
	
173,187	







3.4.2 FreqCCT



FreqCCT is the second model, designed for the smallest budgets. It keeps the tokenizer and encoder of RespCCT with four changes (Figure 5). The second convolution of the tokenizer is depthwise separable, a learned positional embedding is added to the 160 tokens, and the feed-forward width is 64 instead of 128. The head also differs. After a final layer norm the tokens are averaged over the 10 time positions, the 16 frequency rows are kept, and a linear layer maps the resulting  16\times 64=1{,}024  values to the seven classes. Frequency position was kept and time position averaged out because RespCCT changed few predictions under circular shifts in time (Section 4.9). FreqCCT has no view gate, 124,999 parameters and 72.5 MFLOPs per frame, 42% fewer operations than RespCCT.



 Refer to caption 
Figure 5: FreqCCT architecture, in which frequency rows are kept and time is averaged before the classifier.




3.4.3 Larger CCT variants



Two larger variants test whether more capacity, with or without pretrained teachers, closes the gap to the pretrained networks. CCT-M (embedding 128, six blocks, four heads) has 967,619 parameters and 536.8 MFLOPs, and CCT-L (embedding 192, six blocks, six heads) has 2,151,811 parameters and 1,135.5 MFLOPs. Both use a learned positional embedding. An ensemble averages the outputs of CCT-M and CCT-L, each with and without distillation, for 6.2 M parameters and 3,345 MFLOPs. Table 5 lists the size of every model.




Table 5: Size of every model, given as parameters, MFLOPs per 5 s frame and, for the CCT family, embedding width, number of blocks and number of heads. Distilled students have the size of their plain versions, and the teachers are MobileViT 
  - rev_ev_05eaed3b6a4e8ffeaecde4d5 · wrk_46b7c3c3a30413e37e7ad9b2 · parsed_ef18e8fb9e30881723791764 [40000, 48000): XXS and MobileNetV3 Small.



Model	
Group	
Initialization	
Parameters	
MFLOPs	
Width / blocks / heads	




RespCCT	
Proposed	
Random	
173,187	
124.2	
64 / 4 / 4	


FreqCCT	
Proposed	
Random	
124,999	
72.5	
64 / 4 / 4	


CCT-M	
Larger variant	
Random	
967,619	
536.8	
128 / 6 / 4	


CCT-M + KD	
Distilled student	
Random	
967,619	
536.8	
128 / 6 / 4	


CCT-L	
Larger variant	
Random	
2,151,811	
1,135.5	
192 / 6 / 6	


CCT-L + KD	
Distilled student	
Random	
2,151,811	
1,135.5	
192 / 6 / 6	


Ensemble of four CCTs	
Ensemble	
Random	
6.2 M	
3,345	
n/a	


ShuffleNetV2  \times 0.5	
Pretrained baseline	
ImageNet	
348,967	
17.2	
n/a	


MobileNetV3 Small	
Pretrained baseline, teacher	
ImageNet	
931,047	
24.5	
n/a	


MobileViT XXS	
Pretrained baseline, teacher	
ImageNet	
953,271	
109.6	
n/a	


EfficientNet-B0	
Pretrained baseline	
ImageNet	
4,016,515	
168.2	
n/a	


ResNet-18	
Pretrained baseline	
ImageNet	
11,180,103	
773.8	
n/a	









3.5 Pretrained baseline models



Five networks were initialized from ImageNet weights and fine-tuned end to end on the same frames, as the reference against which the compact models are judged, namely ShuffleNetV2  \times 0.5 Ma et al. [2018] (348,967 parameters), MobileNetV3 Small Howard et al. [2019] (931,047), MobileViT XXS Mehta and Rastegari [2022] (953,271), EfficientNet-B0 Tan and Le [2019] (4,016,515) and ResNet-18 He et al. [2016] (11,180,103). ShuffleNetV2 and MobileNetV3 Small are the smallest widely used ImageNet networks, MobileViT XXS combines convolutions with vision transformer blocks (the larger MobileViT reaches 78.4% top-1 accuracy on ImageNet with about 6 M parameters Mehta and Rastegari [2022]), and EfficientNet-B0 and ResNet-18 are common larger references. The input was normalized with ImageNet statistics and enlarged to 128 \times 80 by bilinear interpolation. Data, balancing, label smoothing, schedule, time masking, weight averaging, batch size and stopping rule matched those of RespCCT. For the two smallest networks the learning rate was chosen on the validation split from  \{10^{-4},3\cdot 10^{-4},10^{-3}\} , and for the others it was set to  10^{-3} .






3.6 Training configuration and knowledge distillation



RespCCT and FreqCCT share one recipe, fixed by a search on the validation split of the training folds. It uses AdamW Loshchilov and Hutter [2019] with learning rate 0.002946, weight decay 0, batch size 128, label smoothing  \varepsilon=0.15 , a cosine schedule and gradient-norm clipping at 1.0, with stochastic depth 0.0847, MLP dropout 0.0877 and attention dropout 0.0811. Each training frame receives two time masks Park et al. [2019], each zeroing up to 8 of the 40 columns in all three views. The weights are averaged after every step as  \bar{\theta}\leftarrow\delta_{s}\bar{\theta}+(1-\delta_{s})\theta  with  \delta_{s}=\min\big(0.99,(1+s)/(10+s)\big) , and the averaged weights are the ones validated and reported. Training stops after 100 epochs or after 12 epochs in which the validation loss does not fall by more than  10^{-4} , and the weights at the last such improvement are kept. The objective is cross-entropy with smoothed labels  \tilde{y}_{k}=(1-\varepsilon)\mathbb{1}[k=y]+\varepsilon/7  and no class weights, since the training pool is balanced.




Distillation tests whether pretrained knowledge can reach a model that has none. Two teachers, MobileViT XXS and MobileNetV3 Small, were trained on the same folds, and their softmax outputs are averaged into  \bar{p}_{T} . With  \hat{p}  the student output (Eq. (8)),




	
 \mathcal{L}=(1-\alpha)\,\mathcal{L}_{\mathrm{CE}}+\alpha\,\mathrm{KL}(\bar{p}_{T}\,\|\,\hat{p}),\qquad\alpha=0.8, 	
	
(8)	


at temperature  T=1  Hinton et al. [2015], Gou et al. [2021]. Distilled runs also use mixup Zhang et al. [2018]. The student and both teachers receive  x_{\lambda}=\lambda x_{a}+(1-\lambda)x_{b}  with  \lambda\sim\mathrm{Beta}(0.3,0.3) , and  \mathcal{L}_{\mathrm{CE}}=\lambda\,\mathrm{CE}(\hat{p},y_{a})+(1-\lambda)\,\mathrm{CE}(\hat{p},y_{b})  without label smoothing. Plain runs use label smoothing 0.15 and no mixup, so any distillation effect in Section 4.8 includes these two differences. The larger variants use the settings of Table 6. Algorithm 2 summarizes training and evaluation.




Algorithm 2  Training and paired evaluation of one model on one test fold


              1:
              
              
            real frames with labels, test fold  f , model  f_{\theta} , optional teachers  T_{1},T_{2} 




              2:
              
              
            averaged weights  \bar{\theta} , test scores, bootstrap interval against a reference model




              3:
              
              
            add augmented copies of every class other than COPD until each class has 9,837 frames




              4:
              
              
            draw five class-stratified folds with seed 42, keep the original frames of fold  f  as test set  \mathcal{T} , and hold out 10% of the other frames for validation




              5:
              
              
            for epoch  =1,\dots,100  do




              6:
              
              
              for each batch do




              7:
              
              
               apply two time masks of up to 8 columns to all three views




              8:
              
              
               compute  \mathcal{L} , cross-entropy with  \varepsilon=0.15 , or Eq. (8) with mixup for a distilled student




              9:
              
              
               update  \theta  with AdamW, clip the gradient norm at 1.0, and update  \bar{\theta}  with  \delta_{s} 




              10:
              
              
              end for



              11:
              
              
              compute the validation loss of  \bar{\theta} 




              12:
              
              
              if the validation loss has not fallen by more than  10^{-4}  in 12 epochs then




              13:
              
              
               stop and keep  \bar{\theta}  of the last improvement




              14:
              
              
              end if



              15:
              
              
            end for



              16:
              
              
            score  \bar{\theta}  on  \mathcal{T}  for accuracy, macro F1, MCC, AUC and ECE




              17:
              
              
            for  b=1,\dots,B  do




              18:
              
              
              resample the audio files of  \mathcal{T}  with replacement and re-score both models




              19:
              
              
            end for



              20:
              
              
            return  \bar{\theta} , the scores, and the 2.5th and 97.5th percentiles of the difference








Table 6: Training settings. All runs use the balanced pool, two time masks of up to 8 columns, weight averaging and a cosine schedule, and CCT-M and CCT-L train for up to 150 epochs with a 10-epoch linear warm-up, all other models for up to 100.




Model group	
Learning rate	
Weight decay	
Batch	
Label smoothing	
Mixup	




RespCCT, FreqCCT	
0.002946	
0	
128	
0.15	
0	


Pretrained baselines	
 10^{-3}  (grid for two)	
0	
128	
0.15	
0	


CCT-M plain	
0.001414	
0.03	
256	
0.15	
0	


CCT-M with distillation	
0.001414	
0.03	
256	
0	
0.3	


CCT-L plain	
0.001061	
0.05	
256	
0.15	
0	


CCT-L with distillation	
0.001061	
0.05	
256	
0	
0.3	





Stochastic depth and MLP dropout are 0.085 and 0.088 for RespCCT and FreqCCT, 0.10 and 0.09 for CCT-M and 0.15 and 0.10 for CCT-L (attention dropout 0.08 and 0.10). Baselines use model defaults.







3.7 Five-fold cross-validation and repeated seeds



One split can flatter a model, so the evaluation used folds and seeds. The frames were divided into five folds stratified by class (seed 42). Fold 0 is the test set for every model comparison (2,359 unmodified frames), and th
  - rev_ev_9bd43658f0474d2666f0e1bf · wrk_46b7c3c3a30413e37e7ad9b2 · parsed_ef18e8fb9e30881723791764 [48000, 56000): e other four folds supplied training and validation data. Each fold also served in turn as the test set for the two proposed models, and RespCCT was trained on all five folds with three seeds. Baselines, larger variants and ablations were evaluated on fold 0 with one run each.




The ablation study removes one component at a time while keeping the recipe of Section 3.6. Ten variants were trained once each on fold 0. Four change the views (mel only, mel with CQT, mel with MFCC, and CQT with MFCC), two change the encoder (no transformer blocks, and attention replaced by a wider feed-forward layer with the same parameter count), two change the pooling (mean over tokens, and a class token), one removes the view gate, and one replaces the tuned recipe with a hand-set reference recipe. Each variant is compared with the full model by the paired bootstrap of Section 3.8.






3.8 Evaluation metrics and statistical analysis



The main metric is the macro-averaged F1 score, which gives each of the  K=7  classes the same weight whatever its size, a necessary property when 83% of frames are COPD. With  TP_{c} ,  FP_{c}  and  FN_{c}  the true positives, false positives and false negatives of class  c  (Eq. (9)),




	
 F1_{c}=\frac{2TP_{c}}{2TP_{c}+FP_{c}+FN_{c}},\qquad\text{macro F1}=\frac{1}{K}\sum_{c=1}^{K}F1_{c}. 	
	
(9)	


Accuracy, balanced accuracy (mean recall over classes) and the multiclass Matthews correlation coefficient Gorodkin [2004] are also reported. With the confusion matrix  C , row sums  t_{k} , column sums  p_{k} ,  s=\sum_{ij}C_{ij}  and  c=\sum_{k}C_{kk}  (Eq. (10)),




	
 \mathrm{MCC}=\frac{c\,s-\sum_{k}p_{k}t_{k}}{\sqrt{\big(s^{2}-\sum_{k}p_{k}^{2}\big)\big(s^{2}-\sum_{k}t_{k}^{2}\big)}}. 	
	
(10)	


The macro one-versus-rest area under the ROC curve (AUC) and the expected calibration error Guo et al. [2017] over ten equal-width confidence bins  S_{b}  complete the set (Eq. (11)),




	
 \mathrm{ECE}=\sum_{b=1}^{10}\frac{|S_{b}|}{n}\,\big|\mathrm{acc}(S_{b})-\mathrm{conf}(S_{b})\big|. 	
	
(11)	


A file-level vote assigns each audio file the most frequent class among its frames.




Uncertainty in the macro F1 difference between two models on the same test frames is estimated with a paired bootstrap over audio files. Audio files are resampled with replacement, both models are re-scored on each resample, and the 2.5th and 97.5th percentiles of the difference give a 95% interval. If a rare class is absent from a resample, it is left out of that resample’s macro average. The number of resamples is 500 for the comparisons with pretrained networks, 300 for the ablations and 1,000 for the accuracy differences between larger models. A difference is called reliable when its interval excludes zero. These intervals reflect the sampling of test audio files and not the variation between training runs. For accuracy, the McNemar test McNemar [1947] is applied to the discordant pairs,  b  frames that only model A classifies correctly and  c  frames that only model B classifies correctly, with statistic  (|b-c|-1)^{2}/(b+c)  referred to a chi-square distribution with one degree of freedom. Because McNemar treats frames as independent, the bootstrap is the primary test and McNemar  p  values are given for reference, adjusted by the Holm step-down procedure when several are reported together.






3.9 Explainable AI and model validation



A plausible-looking map can have nothing to do with what the model learned, so the explanations were tested as well as shown. All attribution methods are post hoc and have no effect on training or inference. Two map types were computed for RespCCT on its 16 \times 10 token grid. The contribution map gives each token’s share of the class score, its pooling weight times the dot product of its final embedding with the class weight vector. Class-weighted attention rollout multiplies the head-averaged attention matrices of successive blocks with the identity added for the residual connection,  R=\hat{A}_{4}\cdots\hat{A}_{1} , and weights the result by the token contributions.




A model randomization check tests whether a map depends on what the model learned. Following Adebayo et al. Adebayo et al. [2018], the trained weights were replaced by random ones layer by layer from the classifier toward the input, and the Spearman rank correlation between the original and the partly randomized map was computed at each step. A map that reflects the trained model should lose this correlation, and a correlation below 0.3 after full randomization was counted as a pass, a threshold chosen by us.




Two further methods measure which time–frequency regions matter for each class. Occlusion replaces one 4 \times 4 token region in all three views by the per-pixel median of real training frames and records the drop in the predicted class probability. Shapley values Lundberg and Lee [2017] were estimated with a permutation explainer over 48 groups (three views by 16 frequency bands), filling masked groups from 64 real training frames. For each method, the per-class band profiles were correlated pairwise, and the mean off-diagonal correlation measures class specificity, and values near 1 mean that the method gives the same map for every class.




Finally, a logistic regression on the 64-dimensional embeddings before the classifier was trained to predict the database of origin, with five-fold patient-grouped cross-validation, because a model can score well by recognizing the recording source, which no attribution map reveals.






3.10 Computational cost assessment



A parameter count does not say what a model costs on a device, so five quantities were measured, namely parameters, floating-point operations per 5 s frame, weight storage in 32-bit floats, peak activation memory and latency. In PyTorch, model latency is the median and 90th percentile of 200 single-frame runs after 30 warm-up runs on one thread of a cloud CPU (Colab). RespCCT was timed without the view gate (59 parameters), and each image transform was timed separately on the same CPU. The total in Table 12 adds the median model latency to the 29.6 ms of the three images. It is a sum of separately measured stages, not a measured audio-to-prediction time, and it excludes the enlargement of the images for the pretrained networks. The models were also exported to ONNX and timed with ONNX Runtime 1.31.1 in one Colab session (Intel Xeon 2.20 GHz, one thread, batch size one). The exported graphs reproduced the PyTorch predictions on every test frame.








4 Results



4.1 Overall classification performance



All models were scored on the same 2,359 fold-0 test frames, so differences between them come from the models. RespCCT reaches an accuracy of 0.9813 and a macro F1 of 0.9695 (Table 7), and a majority vote over the frames of each audio file raises accuracy to 0.985. FreqCCT reaches 0.9758 and 0.9514 with 28% fewer parameters. Its macro F1 is 0.018 below that of RespCCT (interval  - 0.036 to  - 0.005), so the saving in size has a measurable price. Of the 44 errors of RespCCT, 38 are COPD frames assigned to another class, which gives COPD a recall of 0.981 and a precision of 0.999 (Table 9). ECE lies between 0.117 and 0.125 for every model. All models were trained with label smoothing of 0.15, which caps the predicted probability near 0.87, so ECE reflects the shared training recipe and is not used to rank the models. The macro AUC of RespCCT is 0.9994 (Table 7).




Table 7: Fold-0 test results ( n=2{,}359  frames).  \Delta F1 is the model’s macro F1 minus that of RespCCT with a 95% paired bootstrap interval, and Vote is file-level majority-vote accuracy. Bold rows are the proposed models.



Model	
Params	
MFLOPs	
Acc.	
F1	
MCC	
Bal. acc.	
AUC	
ECE	
Vote	
 \Delta F1 [95% CI]	




RespCCT	
173,187	
124.2	
.9813	
.9695	
.9410	
.9907	
.9994	
.117	
.985	
	


FreqCCT	
124,999	
72.5	
.9758	
.9514	
.9244	
.9867	
.9992	
.125	
.983	
 - .018 [ - .036,  - .005]	


ShuffleNetV2  \ti
  - rev_ev_17fb300274c84ed793c9b442 · wrk_ab297d5adb74e9454690be96 · parsed_fb9914e3d5ca525244e42b37 [0, 8000): 
Sky Monitor AI: classifying night-sky conditions from an observatory all-sky camera with a CNN ensemble, label-free sky types and exact evidence maps



Muhammad Waqas

Affiliation: Department of Astronomy, Institut Teknologi Bandung, Jl. Ganesha 10, Bandung 40132, Indonesia

Email: mdwaqas767@gmail.com



Abstract

    
Small and remotely operated observatories must decide every night, often without staff on site, whether the sky is clear enough to observe. We present a complete pipeline that classifies frames of the auxiliary all-sky camera of the Higashi-Hiroshima Observatory as clear or cloudy, evaluated on 8 806 frames from 32 nights. A circular sky mask removes a printed date stamp that would otherwise act as a shortcut, and all evaluations use whole held-out nights. Hand-crafted sky statistics reach 77.1 per cent accuracy on six test nights; a small convolutional neural network (CNN) trained from scratch reaches 84.3 per cent, and an ensemble of the small CNN and two ImageNet-pretrained ResNet-18 variants, selected on validation nights, reaches 86.7 per cent (AUC 0.924) with the smallest night-to-night scatter (0.879  \pm  0.086). Ephemeris calculations show that moonlight is the dominant difficulty: across Moon altitude the ensemble’s accuracy varies by 5 percentage points, the hand-crafted model’s by 20. Fine-tuning deeper ResNet layers overfits with  \sim 24 training nights, which underlines the need to match model capacity to the number of independent nights. Following the labels through the night shows that they were assigned in blocks of 1–2 h, and that a large share of the remaining errors are mislabelled or partly cloudy frames. Without labels, Gaussian-mixture clustering of pretrained CNN embeddings recovers the clear/cloudy split with 87 per cent purity and isolates frames with water droplets on the camera dome, a class absent from the labels. Gradient-based maps and a quantitative rim test indicate that the networks rely on sky regions rather than on fixed structures. Finally, we show that for networks ending in global average pooling the decision decomposes exactly into a map of local logits, which yields gradient-free evidence maps and a cloud-cover estimate, and we release an open-source application, Sky Monitor AI, that applies the models to single frames, whole nights and live cameras.

  



Keywords: instrumentation: miscellaneous – site testing – methods: data analysis – techniques: image processing – atmospheric effects




1 Introduction



Clouds are the main reason an optical telescope loses observing time, and the weather that accompanies them (humidity, dew and rain) is a threat to optics and mechanics. Every observatory therefore needs a rule for when to open the dome. At staffed sites an observer makes the call; at small university observatories, and at robotic or remotely operated facilities, the decision must increasingly be taken from instruments. All-sky cameras, inexpensive cameras with fisheye lenses that image the whole sky at regular intervals, are a natural sensor for this task: a human can judge the sky from a single frame at a glance.




Automating that glance has a long history. Shamir and Nemiroff (2005) mapped relative opacity from night-time panoramic images using the visibility of catalogued stars. Mommert (2020) classified sub-regions of all-sky images at Lowell Observatory with gradient-boosted trees on hand-designed features (star density, sky brightness and temporal changes), reaching about 95 per cent accuracy and outperforming a ResNet model in that setting. More recently, Zhoolideh Haghighi et al. (2025) applied deep learning to identify precipitation clouds for observatory safety, and Buntin et al. (2025) detected, tracked and forecast clouds by differencing successive frames. At the Higashi-Hiroshima Observatory itself, the sky-condition model used operationally is described in the appendix of Uemura et al. (2025), in the context of an autonomous follow-up observation framework.




This paper presents a complete study for one camera, the auxiliary all-sky camera of the Higashi-Hiroshima Observatory, on a dataset distributed as a project of the AstroAI Network Summer School (2026). Rather than maximising a single score, we focus on the questions an observatory needs answered before trusting such a system: does the model use the sky or a shortcut; how well does it generalise to nights it has never seen; what limits its accuracy; can the structure of the data be found without labels; and how can the model’s reasoning be shown to an operator? Our contributions are:


1. 

a night-based evaluation of hand-crafted features, a small CNN and ImageNet-pretrained ResNet-18 models, including a validation-selected ensemble (Sections 3–4);




2. 

a quantitative analysis of the effect of moonlight, using the Moon’s altitude computed for every frame, and of label quality, by following labels and predictions through whole nights (Section 4);




3. 

label-free discovery of sky types from pretrained CNN embeddings, including a wet-dome class (Section 5);




4. 

an interpretation study with signed Grad-CAM, a quantitative rim test and blur-based occlusion (Section 6);




5. 

an exact, gradient-free decomposition of the decision of global-average-pooling networks into local logits, used for evidence maps and cloud-cover estimates in an open-source tool (Section 7).










2 Data



2.1 Camera and frames



The camera records  600\times 600  pixel colour frames through a fisheye lens, mapping the visible hemisphere onto a circle with north at the top and east on the left. A caption printed outside the sky circle records the exposure settings (f/3.2, 15 s, ISO 3200, automatic white balance), the observatory name and the date and local time. Two fixed structures intrude into the field of view: a mast on the left and the edge of a building on the right. At night three light sources dominate: stars, which are the most direct evidence of a clear sky; the Moon, whose light scattered by a clear atmosphere makes the sky appear blue in a 15-s exposure; and artificial light from the town, which illuminates the base of low clouds in orange (Fig. 1).



 Refer to caption 
Figure 1: Frames from the dataset. Left: a frame labelled fine, taken in moonlight at 00:46 local time on 2021 November 16; broken cloud is visible despite the label. Centre: a frame labelled cloudy (2021 November 21), a bright overcast sky. Right: the first frame after applying the circular sky mask of radius  0.455\,W , which removes the printed caption, including the date.




2.2 Dataset and labels



The frames were provided pre-sorted into two folders, fine and cloudy. The working set contains 8 806 frames, 4 984 cloudy and 3 822 fine (57 per cent cloudy); the fine folder includes a small number of duplicated files, which share their night and therefore cannot leak between data splits. File names are timestamps (YYMMDDhhmmss) in Japan Standard Time (UTC+9), which we verified against the printed captions. Defining an observing night by shifting each timestamp back by 12 h, the data span 32 nights between 2021 November 15 and December 19. Fine frames come from 12 nights and cloudy frames from 20; four nights contain both classes. The camera takes a frame roughly once per minute, so consecutive frames are nearly identical and the number of effectively independent samples is closer to the number of nights than to the number of frames.




Two properties of the data shape the analysis. First, the classes are partly separated in time: all fine frames were taken before November 30, while cloudy frames continue to December 19. Any date-dependent property (the printed date, the lunar phase) is therefore correlated with the label. Second, the full Moon of 2021 November 19 falls in the middle of a run of clear nights, so bright clear skies in the data are mostly moonlit.






2.3 Sky mask



Because the printed date would allow a network to pred
  - rev_ev_e69d5e6a4a58fbdf50c06fc6 · wrk_ab297d5adb74e9454690be96 · parsed_fb9914e3d5ca525244e42b37 [8000, 16000): ict the label without looking at the sky, a form of shortcut learning (Geirhos et al., 2020), every pixel outside a centred circle of radius  r=0.455\,W  ( \approx 273  pixels) is set to zero in every experiment. The mask removes the captions and margins and keeps the whole sky; the mast and building edge lie inside the circle and remain. The masked fraction of the image is  f=1-\pi\,0.455^{2}\approx 0.35 . A centred circular mask is invariant under rotations and flips, which allows these as augmentations.




The mask has a subtle consequence for image statistics. If a fraction  f  of the pixels is zero and the sky pixels have mean  b  and standard deviation  \sigma_{\rm sky} , the whole-image mean and variance are  m=(1-f)\,b  and  \sigma^{2}=(1-f)\,\sigma_{\rm sky}^{2}+f(1-f)\,b^{2} , so that




	
 \sigma\;\geq\;m\,\sqrt{f/(1-f)}\approx 0.73\,m. 	
	
(1)	


A scatter plot of whole-image standard deviation against mean therefore collapses onto a line of slope  \approx 0.73 , a property of the mask geometry rather than of the sky. All statistics below are computed over sky pixels only.






2.4 Night-based split



All frames of a night are assigned to the same subset (Table 1). Nights were assigned separately per class according to the dominant class of each night, so that every subset contains both classes. The mixed night of November 24 (298 cloudy, 240 fine frames), on which Moon, season and camera settings are identical for both classes, was placed in the test set. The test set was used only for the final evaluation; all model choices were made on the validation nights. Classes were weighted in the loss as  w_{c}=N/(KN_{c})  with  K=2 , giving  w_{\rm cloudy}=0.91  and  w_{\rm fine}=1.12 .





Table 1: Split of the data by observing night.




Subset	
Frames	
Cloudy	
Fine	




Training (21 nights)	
5 705	
3 150	
2 555	


Validation (5 nights)	
1 495	
871	
624	


Test (6 nights)	
1 606	
963	
643	





Validation: 2021 Nov 20, Nov 22, Dec 3, Dec 7, Dec 9. Test: Nov 15, Nov 24, Nov 29, Dec 11, Dec 15, Dec 19.









3 Methods



3.1 Hand-crafted baseline



Four physically motivated features were computed on the grey-scale sky pixels: the mean brightness; the standard deviation (contrast); the mean gradient magnitude after light smoothing (texture); and the number of star-like peaks, defined as pixels that are the maximum of their  5\times 5  neighbourhood and exceed a  9\times 9  local mean by more than 0.06 on a 0–1 scale. On 1 500 random frames the single-feature AUCs are 0.654, 0.741, 0.775 and 0.810, respectively (Fig. 2): brightness is the weakest cue because the Moon brightens clear and cloudy skies alike, and the star count, the astronomer’s own test, is the strongest. A gradient-boosting classifier on the four features reaches 84.5 per cent accuracy (AUC 0.870) in five-fold cross-validation grouped by night, against 82.2 per cent for logistic regression and 56.9 per cent for the majority class. For comparison with the networks, the gradient-boosting model was retrained on 2 000 training frames and evaluated on the test nights.



 Refer to caption 
Figure 2: Sky-only statistics for 1 500 frames. Left: mean sky brightness against contrast. Centre: brightness against the number of star-like peaks (logarithmic axis). Right: brightness distribution per class. Fine frames form continuous tracks (individual clear nights seen minute by minute); cloudy frames scatter. Above a brightness of  \sim 0.8 the star-count bands merge because the bright sky washes out the stars.




3.2 Convolutional networks



Masked frames were resized to  224\times 224  pixels with bilinear interpolation, scaled to  [0,1]  and normalised with the ImageNet channel means and standard deviations. Training used the weighted cross-entropy loss, the AdamW optimiser (Loshchilov and Hutter, 2019) with weight decay  10^{-4} , mini-batches of 32, a cosine learning-rate schedule, and early stopping on the validation loss. Training augmentations were horizontal and vertical flips, rotations by up to  180^{\circ} , and brightness and contrast changes. All models were implemented in PyTorch (Paszke et al., 2019) and trained on a single NVIDIA T4 GPU.




Small CNN.



Four blocks of  3\times 3  convolution, batch normalisation (Ioffe and Szegedy, 2015), ReLU and  2\times 2  max pooling with 32, 64, 128 and 256 filters, followed by global average pooling, dropout (0.3) and a linear layer with two outputs; 389 890 parameters in total. It was trained for at most 25 epochs from a learning rate of  10^{-3}  with patience 5; training stopped after 15 epochs and the epoch with the lowest validation loss (epoch 10) was kept.






ResNet-18.



ResNet-18 (He et al., 2016) pretrained on ImageNet (Deng et al., 2009) (11.2 million parameters), with its classifier replaced by a two-class linear layer. A first run trained the head with the backbone frozen and then fine-tuned all layers at a learning rate of  10^{-4} ; as soon as all layers were unfrozen the training accuracy rose to 0.99 while the validation loss rose from  \approx 0.3 to 0.82–1.55, i.e. the network memorised the training nights. In the second configuration (v2) only the last stage (layer4,  \sim 8.4 million parameters) was unfrozen in stage 2, at a learning rate of  3\times 10^{-5} , with stronger augmentation (brightness  \pm 50 per cent, contrast  \pm 30 per cent), and the best model was kept across both stages. Stage 2 again increased the validation loss (to 0.53–0.82), so the selected v2 model is the stage-1 model: a frozen ImageNet backbone with a trained linear head (validation loss 0.297, accuracy 0.906). The third configuration (v3) added five safeguards: batch-normalisation layers kept in evaluation mode with their ImageNet statistics; an L2-SP penalty (Li et al., 2018)  \alpha\sum_{i\in{\rm layer4}}(w_{i}-w_{i}^{\rm pre})^{2}  with  \alpha=0.01 ; label smoothing (Szegedy et al., 2016) with  \varepsilon=0.1 ; physically motivated augmentation (random gamma 0.6–1.6, Gaussian blur on 30 per cent of images to mimic dew or haze, Gaussian noise of standard deviation 0.02, and random erasing on 30 per cent of images to mimic obstructions); and a learning rate of  10^{-5}  with patience 3. With these safeguards the validation loss remained between 0.31 and 0.35 during fine-tuning, but the best value (0.309, accuracy 0.892) did not improve on v2.








3.3 Ensemble and model selection



The final model averages the fine-class probabilities of the  M=3  networks,  P_{\rm ens}=M^{-1}\sum_{m}P_{m} . If each model’s error has variance  \sigma^{2}  and pairwise correlation  \rho , the variance of the averaged error is  \rho\sigma^{2}+(1-\rho)\sigma^{2}/M , so averaging helps when the models fail on different inputs. The decision to use an ensemble, and the choice among ensembles, were made on the validation nights (Table 2): the three-model ensemble had the highest validation accuracy and was selected before the test results were examined in detail.




Table 2: Validation results used for model selection.



Model	
AUC	
Accuracy	




Small CNN	
0.953	
0.854	


ResNet-18 v2	
0.919	
0.906	


ResNet-18 v3	
0.927	
0.892	


Ensemble: small CNN + v2	
0.959	
0.901	


Ensemble: all three (final)	
0.954	
0.908	







3.4 Moon ephemeris and temporal smoothing



For every frame the Moon’s altitude and illuminated fraction were computed with Astropy (Astropy Collaboration, 2022) from the UTC time and the approximate site coordinates (34.38∘ N, 132.78∘ E,  \sim 500 m), neglecting refraction and approximating the phase angle by the elongation; both simplifications are negligible at the level of binning used here. To exploit the temporal coherence of the sky, we also evaluate a centred rolling median of  P_{\rm ens}  over windows of  n  consecutive frames within a night.








4 Classification results



4.1 Held-out nights



Table 3 summarises the test results. On the same six nights the hand-crafted model drops from its cross-va
  - rev_ev_4d8bd7488e54aa160dbf2829 · wrk_ab297d5adb74e9454690be96 · parsed_fb9914e3d5ca525244e42b37 [16000, 24000): lidated 84.5 per cent to 77.1 per cent, and every network exceeds it by 4–7 percentage points in accuracy and 0.04–0.07 in AUC. The small CNN is the best single model. ResNet-18 v2 reached 0.906 accuracy on the validation nights but 0.812 on the test nights: with five or six nights per subset, which nights fall into which subset matters as much as the choice of model. The two ResNet models have similar accuracy but very different error balance: v3, with frozen normalisation statistics, is conservative (66 cloudy frames called fine, against 183 for v2) but misses many clear frames (230 against 119). For equipment safety this conservative behaviour may be preferable.




Table 3: Results on the six test nights (1 606 frames; decision threshold 0.5). The per-night columns give accuracy on each night.



	
	
	
Accuracy per test night (2021)	
	
	


Model	
AUC	
Accuracy	
Nov 15	
Nov 24	
Nov 29	
Dec 11	
Dec 15	
Dec 19	
Mean  \pm  sd	
Worst	


	
	
	
fine	
mixed	
fine	
cloudy	
cloudy	
cloudy	
	
	


Hand-crafted (grad. boosting)	
0.856	
0.771	
0.372	
0.716	
1.000	
0.931	
1.000	
1.000	
0.836  \pm  0.231	
0.372	


Small CNN	
0.922	
0.843	
0.901	
0.799	
1.000	
0.843	
0.697	
0.812	
0.842  \pm  0.093	
0.697	


ResNet-18 v2	
0.892	
0.812	
0.843	
0.814	
1.000	
0.894	
0.909	
0.420	
0.813  \pm  0.185	
0.420	


ResNet-18 v3	
0.892	
0.816	
0.724	
0.799	
0.509	
0.980	
0.970	
0.762	
0.791  \pm  0.159	
0.509	


Ensemble: small CNN + v2	
–	
–	
0.908	
0.818	
1.000	
0.880	
0.879	
0.707	
0.865  \pm  0.089	
0.707	


Ensemble: all three (final)	
0.924	
0.867	
0.891	
0.816	
1.000	
0.931	
0.909	
0.729	
0.879  \pm  0.086	
0.729	





The per-night breakdown shows that the models fail on different nights. The hand-crafted model behaves essentially as a brightness detector: it is perfect on the cloudy nights and on the dark clear night of November 29, but correct for only 37 per cent of the frames of the moonlit clear night of November 15. ResNet-18 v2 fails in the opposite direction on December 19 (0.420), where about 105 of its 183 cloudy-called-fine errors occur. The final ensemble reaches 86.7 per cent accuracy, 2.4 points above the best single model and 9.6 points above the hand-crafted model on the same nights, with the smallest night-to-night scatter; its worst night is still at 0.73.






4.2 Moonlight



Table 4 groups the test frames by the Moon’s altitude. All models perform best with the Moon below the horizon, but they differ strongly in how much they degrade: the hand-crafted model and ResNet-18 v2 lose about 20 percentage points across Moon conditions, the ensemble only 5. The worst bin is 20–40∘ rather than the zenith. A plausible explanation is that the Moon then lies inside the field but off-centre, creating glare and a brightness gradient that resemble bright cloud on one side of the frame; we regard this as a hypothesis. The only test night on which the Moon never rose (November 29, maximum altitude  -49^{\circ} ) was classified perfectly by all models except the conservative v3, and the hardest night (December 19) was the night of the full Moon, with the Moon reaching  80^{\circ} . With six test nights, altitude bins are partly confounded with individual nights and differ in class balance (29–49 per cent fine), so these trends are strong evidence rather than proof.




Table 4: Test accuracy grouped by the Moon’s altitude.



Moon alt.	
 N 	
Hand-cr.	
CNN	
v2	
Ens.	




 <0^{\circ} 	
523	
0.851	
0.860	
0.901	
0.889	


0–20∘	
201	
0.736	
0.866	
0.771	
0.861	


20–40∘	
362	
0.649	
0.751	
0.715	
0.837	


 >40^{\circ} 	
520	
0.788	
0.881	
0.806	
0.867	


Range	
	
0.20	
0.13	
0.19	
0.05	







4.3 Temporal smoothing and label quality



A centred rolling median of the ensemble probability raises the test accuracy from 0.867 to 0.872, 0.872, 0.877 and 0.878 for windows of 3, 5, 9 and 15 frames. The gain is small and grows slowly with the window, which indicates that the errors come in long runs rather than as isolated frames: they are systematic. Of the ensemble’s 214 errors, 99 occur on November 24, 49 on December 19, 32 on November 15, 31 on December 11 and 3 on December 15.




Inspecting the most confident errors (Fig. 3) and following predictions and labels through whole nights (Fig. 4) explains this pattern. The labels form rectangular blocks 1–2 h long that switch at round-number times: time ranges, not individual frames, were labelled. Where the sky is steady, the model agrees with the labels almost perfectly. On November 24, however, the model assigns  P({\rm clear})\approx 0.05 –0.2 for about an hour (19:00–19:55) inside a block labelled fine; the corresponding frames show an overcast sky lit from below by the town, with the Moon below the horizon, so the label rather than the model appears to be wrong. Within a block labelled cloudy (20:00–21:30) the model alternates between 0.1 and 0.8, consistent with clouds coming and going. The night of December 19 is labelled cloudy as a single block, but the model shows three excursions to 0.8–0.95, including the bright, mostly clear frames under the full Moon in Fig. 3; these look like genuine breaks in the cloud. The measured accuracy therefore probably underestimates the model, and binary labels cannot describe partly cloudy skies, for which intermediate probabilities are the appropriate response.



 Refer to caption 
Figure 3: The twelve most confident errors of the final ensemble. Nine are from 2021 November 24, 19:21–19:46, labelled fine and predicted cloudy with 93–96 per cent confidence, with the Moon below the horizon; the sky is overcast. Three are from December 19 near 21:57, labelled cloudy and predicted clear with 95 per cent confidence under a full Moon at 57∘; most of the sky is clear, with cloud near the horizon.

 Refer to caption 
Figure 4: Ensemble  P({\rm clear})  for every frame (dots) of the nights of 2021 November 24 (top) and December 19 (bottom), with the dataset label (black line; 1 = fine) and the Moon’s altitude (orange, right axis). The labels form blocks 1–2 h long, while the model follows changes on a scale of minutes.






5 Label-free sky types



To test whether the data separate into clear and cloudy skies without labels, 4 000 random frames were described in two ways: by 21 hand-crafted sky statistics (a 16-bin grey-level histogram, mean brightness, contrast, mean gradient, the logarithm of the star-peak count and the spread between the 99th and 50th brightness percentiles), and by the 512-dimensional global-average-pooling embedding of ImageNet-pretrained ResNet-18, which never saw our labels. Features were standardised; embeddings were reduced to 50 principal components. We applied  k -means and Gaussian mixture models (GMMs) with scikit-learn (Pedregosa et al., 2011) and used labels only afterwards, to compute the adjusted Rand index (Hubert and Arabie, 1985, ARI;), normalised mutual information (NMI) and purity; the silhouette score (Rousseeuw, 1987) uses no labels. In this sample the purity of a single cluster is 0.558.




Table 5: Clustering of 4 000 frames. Labels are used only to compute ARI, NMI and purity.



Features	
Method	
Sil.	
ARI	
NMI	
Purity	




Hand-crafted	
 k -means,  k =2	
0.304	
0.005	
0.003	
0.558	


Hand-crafted	
 k -means,  k =5	
0.319	
0.083	
0.118	
0.701	


Hand-crafted	
GMM,  k =2	
–	
0.000	
–	
0.558	


CNN embedding	
 k -means,  k =2	
0.174	
0.488	
0.391	
0.850	


CNN embedding	
 k -means,  k =5	
0.220	
0.284	
0.389	
0.918	


CNN embedding	
GMM,  k =2	
–	
0.548	
–	
0.870	





The two descriptions behave very differently (Table 5). Hand-crafted statistics form well-separated clusters (silhouette  \approx 0.3) that are unrelated to the labels (ARI 0.005 for  k=2 ): the two clusters have mean standardised brightness of  +0.83  and  -0.88 , i.e. they split bright from dark skies, so the dominant variation in simple statistics is moonlight. Pretrained CNN embeddings instead recover the labels: a two-component GMM agrees with fine/cloudy for 87 per cen
  - rev_ev_cd8a130d328580e0ed771adb · wrk_ab297d5adb74e9454690be96 · parsed_fb9914e3d5ca525244e42b37 [24000, 32000): t of the frames (ARI 0.548), comparable to the supervised test accuracy although on a different sample without held-out nights. In a t-SNE projection (van der Maaten and Hinton, 2008) (Fig. 5) fine frames form continuous strands (clear nights evolving smoothly) and cloudy frames scattered clumps, and brightness runs across both classes: in CNN feature space, brightness and cloudiness are largely separate directions.



 Refer to caption 
Figure 5: t-SNE map of the pretrained ResNet-18 embeddings of 4 000 frames, coloured (left to right) by dataset label, by the two GMM clusters (no labels used), by the five  k -means clusters and by mean sky brightness.


With  k=5 ,  k -means yields physically interpretable sky types (Fig. 6): dark clear skies (98 per cent fine; 15 cloudy and 745 fine frames), broken or textured cloud, often lit orange from below (92 per cent cloudy; 920/84), moonlit clear skies from the nights around the full Moon (97 per cent fine; 26/733), bright moonlit overcast and broken cloud (81 per cent cloudy; 876/204), and a cluster of 397 frames, all labelled cloudy, whose frames are covered with small round spots: water droplets on the camera dome, from three rainy or humid nights. The labels merged this class with ordinary cloud, although operationally it calls for closing the dome rather than merely not observing. In practice, an operator could label a new dataset by naming a handful of clusters and reviewing only the ambiguous moonlit-cloud cluster frame by frame.



 Refer to caption 
Figure 6: Six random frames from each of the five  k -means clusters with their composition. Cluster 3 consists of frames with water droplets on the camera dome.




6 Interpretation



Signed Grad-CAM.



Standard Grad-CAM (Selvaraju et al., 2017) keeps only positive evidence for the predicted class; for cloudy frames the small CNN’s maps were blank, suggesting that the network decides “cloudy” when it does not find clear-sky features. We therefore also computed a signed map,  L=\sum_{k}\alpha_{k}A^{k}  with  \alpha_{k}  the spatially averaged gradient of  z_{\rm fine}-z_{\rm cloudy}  with respect to feature map  A^{k} , without the final rectification. In the ResNet-18 maps (Fig. 7) cloud-covered sky pushes towards cloudy, while star fields in dark frames and the blue sky around the Moon push towards clear; the Moon’s glare itself does not. On the full-Moon errors of December 19, the evidence for clear lies on the clear gaps rather than on the glare (Fig. 8), consistent with these frames being partly cloudy.



 Refer to caption 
Figure 7: Signed Grad-CAM of ResNet-18 (red: evidence for clear; blue: evidence for cloudy) for overcast, moonlit-overcast, broken-cloud, dark starry, moonlit clear and mislabelled frames.

 Refer to caption 
Figure 8: Signed Grad-CAM of ResNet-18 for ensemble errors on the full-Moon night of 2021 December 19 (labelled cloudy, predicted clear). The evidence for clear lies on the clear patches of sky, not on the Moon’s glare.




Rim test.



Because heat maps of a few frames suggested a hot spot at the edge of the sky circle, we measured, for 200 random test frames, the share of the signed map’s total absolute value lying in the outer 15 per cent of the sky radius, which covers 28 per cent of the sky area. The share is 0.30 for the small CNN and 0.24 for ResNet-18, i.e. in proportion to or below the area: there is no systematic reliance on the rim, the mask edge or the fixed structures near it.






Occlusion.



Grey occluders resemble cloud on a night sky, so we replaced each  32\times 32  patch (stride 16) by a strongly blurred copy of itself (Gaussian  \sigma=12  pixels), which preserves brightness and colour but removes stars and texture (Zeiler and Fergus, 2014, cf.). Confident predictions are holistic: for frames with  P\approx 0.99 –1.00, blurring any single patch changes  P  by at most  6\times 10^{-4}  to  6\times 10^{-3} . Sensitivity appears only for uncertain frames, up to  \pm 0.35 , and mainly along cloud edges. The strongest responses occur where patches straddle the mask boundary and are artefacts of the method.








7 Exact evidence maps and the Sky Monitor AI application



All three classifiers end with global average pooling followed by one linear layer. Let  \mathbf{A}(x,y)  be the feature vector at position  (x,y)  of the final feature map ( 14\times 14\times 256  for the small CNN,  7\times 7\times 512  for ResNet-18),  N  the number of positions, and  \mathbf{W},\mathbf{b}  the weights and biases of the linear layer. Because averaging and the linear layer commute,




	
 z_{\rm fine}-z_{\rm cloudy}=\frac{1}{N}\sum_{x,y}\Big[\underbrace{\Delta\mathbf{w}\cdot\mathbf{A}(x,y)+\Delta b}_{\ell(x,y)}\Big], 	
	
(2)	


with  \Delta\mathbf{w}=\mathbf{W}_{\rm fine}-\mathbf{W}_{\rm cloudy}  and  \Delta b=b_{\rm fine}-b_{\rm cloudy} . The local logit  \ell(x,y)  is the decision the network would make if the whole image looked like position  (x,y) , and the actual decision is exactly the mean of the local decisions. This is the class activation mapping of Zhou et al. (2016) applied to the logit difference, with the bias distributed over positions; unlike gradient-based maps it requires no gradients and is exact at the final layer. The sigmoid of  \ell  gives a local probability of a clear sky. Upsampling the three maps to  224\times 224  and averaging them gives an ensemble evidence map, and we define the estimated cloud cover as the fraction of sky pixels with local probability below 0.5. In tests the mean of each local-logit map agreed with the model’s logit difference to within  10^{-5} .




Sky Monitor AI is a Streamlit application that runs the three classifiers and the embedding network, exported to ONNX and executed with ONNX Runtime on a CPU; the exported models reproduce the PyTorch outputs to within  4.4\times 10^{-6}  and the test-set probabilities exactly. For each frame it reports  P_{\rm ens} , the evidence map, the cloud cover, the nearest of the five sky types, and an out-of-distribution warning when the embedding lies more than 1.2 times the 99th-percentile within-cluster distance from its nearest centre. A rule-based layer maps these quantities to five operational conditions: clear ( P\geq 0.7  and cover  \leq 0.3 ), overcast ( P\leq 0.3  and cover  \geq 0.7 ), mostly clear or mostly cloudy in between according to  c=\tfrac{1}{2}(1-P)+\tfrac{1}{2}\,{\rm cover} , and wet dome whenever the nearest sky type is the droplet cluster. These intermediate and wet-dome conditions are derived quantities, not separately trained or validated classes. The application analyses single frames, whole nights (with Moon altitude and trailing-window smoothing for real-time use), shared folders, and live cameras (a folder written by camera software, a latest-image URL, or a USB or RTSP stream), and can display a weather forecast and a geostationary satellite image of the site for comparison. Code and documentation are public (see Data availability).






8 Discussion



Task difficulty and model capacity.



All frames come from one camera with fixed settings and one field of view, which makes the classification task comparatively simple and helps explain why every model reached reasonable performance. Even so, the choice of model capacity relative to the available data mattered. The effective sample size is of order the number of nights ( \sim 24 for training), not the number of frames; letting more of ResNet-18 adapt consistently increased the validation loss, and the best ResNet was a linear classifier on frozen features. The 389 890-parameter small CNN was the best single model on the test nights, and several models showed large differences between validation and test performance (e.g. v2: 0.906 versus 0.812 accuracy). These observations do not by themselves establish why the models differ, but they emphasise that generalisation must be measured on nights not used for model selection, and that large overpa
  - rev_ev_b71be216b1a2a3bdf615d513 · wrk_ab297d5adb74e9454690be96 · parsed_fb9914e3d5ca525244e42b37 [32000, 40000): rameterised models, although often successful, do not make capacity irrelevant for generalisation or for computational efficiency. In this respect our results are consistent with Mommert (2020), who found that gradient-boosted trees on informative features outperformed a ResNet on their data; here, with whole-night evaluation, CNN features outperform our hand-crafted features, mainly because they capture spatial structure and are less sensitive to moonlight.






Labels.



The block labelling limits both training and evaluation. A substantial fraction of the remaining errors are mislabelled or partly cloudy frames, so frame-level labels, or a continuous cloud-fraction target, would likely improve both the models and the reliability of the measured accuracy. The wet-dome cluster suggests that a third class, precipitation or condensation on the optics, is operationally more important than a finer subdivision of cloud cover (Zhoolideh Haghighi et al., 2025, cf.).






Limitations.



The data span 32 nights from a single season and camera; the models have not been tested on other cameras, other seasons or in daytime, and the out-of-distribution warning is a simple heuristic. The analysis of Moon altitude rests on six test nights. The tool has not been operated alongside human observers, and should not control equipment unattended. Natural extensions are more nights with varied Moon phases, frame-level relabelling around weather transitions, sequence models that use cloud motion (Buntin et al., 2025, cf.), and comparison with the model used operationally at the observatory (Uemura et al., 2025).








9 Conclusions



We have presented an end-to-end study of night-sky classification for the all-sky camera of the Higashi-Hiroshima Observatory. A sky mask removes a date-stamp shortcut; on six held-out nights a validation-selected ensemble of three CNNs reaches 86.7 per cent accuracy and AUC 0.924 with the smallest night-to-night scatter, compared with 77.1 per cent for hand-crafted sky statistics. Moonlight is the main difficulty, and the ensemble is the least sensitive to it. Fine-tuning deeper layers overfits with  \sim 24 training nights. Many remaining errors reflect block labelling and partly cloudy skies. Pretrained CNN embeddings recover the clear/cloudy split without labels and reveal a wet-dome class, and interpretation maps indicate that the networks base their decisions on sky regions. An exact local-logit decomposition provides evidence maps and cloud-cover estimates in an open-source application that can be used with archived frames and live cameras.






Acknowledgements



The all-sky camera images were acquired at the Higashi-Hiroshima Observatory, Hiroshima University, and were provided by Prof. Makoto Uemura to the AstroAI Network Summer School 2026 (hosted by ASIAA and LeCosPA, National Taiwan University) as a participant project. I thank Prof. Uemura for making the data available and for helpful comments on the work, and the organisers of the summer school. The author is supported by a Kemitraan Negara Berkembang (KNB) scholarship of the Government of Indonesia. This work made use of PyTorch, scikit-learn, Astropy, ONNX Runtime and Streamlit, and of Google Colab computing resources.






Data availability



The code, the application and the trained models are available at https://github.com/waqas6767/Sky-Monitor-AI-for-Remote-Observatory-Operations (models in release v1.0); a live demonstration is available at https://sky-monitor-ai-for-remote-observatory-operations-ybn86wj9z54ze.streamlit.app/. The all-sky camera images are not part of this release; requests should be directed to the Higashi-Hiroshima Observatory, Hiroshima University.






References



Astropy Collaboration (2022)
Astropy Collaboration

The astropy project: sustaining and growing a community-oriented open-source project and the latest major release (v5.0) of the core package.

The Astrophysical Journal 935, pp. 167.

Cited by: §3.4.


Buntin et al. (2025)
S. Buntin, C. M. Copperwheat, and H. E. Jermak

Nighttime cloud detection, tracking and prediction with all-sky cameras.

Note: arXiv e-prints

External Links: 2507.21711

Cited by: §1,
§8.


Deng et al. (2009)
J. Deng, W. Dong, R. Socher, L. Li, K. Li, and L. Fei-Fei

ImageNet: a large-scale hierarchical image database.

In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 248–255.

Cited by: §3.2.


Geirhos et al. (2020)
R. Geirhos, J. Jacobsen, C. Michaelis, R. Zemel, W. Brendel, M. Bethge, and F. A. Wichmann

Shortcut learning in deep neural networks.

Nature Machine Intelligence 2, pp. 665–673.

Cited by: §2.3.


He et al. (2016)
K. He, X. Zhang, S. Ren, and J. Sun

Deep residual learning for image recognition.

In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 770–778.

Cited by: §3.2.


Hubert and Arabie (1985)
L. Hubert and P. Arabie

Comparing partitions.

Journal of Classification 2, pp. 193–218.

Cited by: §5.


Ioffe and Szegedy (2015)
S. Ioffe and C. Szegedy

Batch normalization: accelerating deep network training by reducing internal covariate shift.

In Proceedings of the 32nd International Conference on Machine Learning (ICML),

pp. 448–456.

Cited by: §3.2.


Li et al. (2018)
X. Li, Y. Grandvalet, and F. Davoine

Explicit inductive bias for transfer learning with convolutional networks.

In Proceedings of the 35th International Conference on Machine Learning (ICML),

pp. 2825–2834.

Cited by: §3.2.


Loshchilov and Hutter (2019)
I. Loshchilov and F. Hutter

Decoupled weight decay regularization.

In International Conference on Learning Representations (ICLR),

Cited by: §3.2.


Mommert (2020)
M. Mommert

Cloud identification from all-sky camera data with machine learning.

The Astronomical Journal 159, pp. 178.

External Links: 2003.11109

Cited by: §1,
§8.


Paszke et al. (2019)
A. Paszke, S. Gross, F. Massa, A. Lerer, et al.

PyTorch: an imperative style, high-performance deep learning library.

In Advances in Neural Information Processing Systems 32 (NeurIPS),

Cited by: §3.2.


Pedregosa et al. (2011)
F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, et al.

Scikit-learn: machine learning in Python.

Journal of Machine Learning Research 12, pp. 2825–2830.

Cited by: §5.


Rousseeuw (1987)
P. J. Rousseeuw

Silhouettes: a graphical aid to the interpretation and validation of cluster analysis.

Journal of Computational and Applied Mathematics 20, pp. 53–65.

Cited by: §5.


Selvaraju et al. (2017)
R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh, and D. Batra

Grad-CAM: visual explanations from deep networks via gradient-based localization.

In Proceedings of the IEEE International Conference on Computer Vision (ICCV),

pp. 618–626.

Cited by: §6.


Shamir and Nemiroff (2005)
L. Shamir and R. J. Nemiroff

All-sky relative opacity mapping using night time panoramic images.

Publications of the Astronomical Society of the Pacific 117, pp. 972.

External Links: Document,
astro-ph/0506354

Cited by: §1.


Szegedy et al. (2016)
C. Szegedy, V. Vanhoucke, S. Ioffe, J. Shlens, and Z. Wojna

Rethinking the inception architecture for computer vision.

In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR),

pp. 2818–2826.

Cited by: §3.2.


Uemura et al. (2025)
M. Uemura, Y. Koga, R. Sazaki, T. Yukino, T. Nakaoka, et al.

Smart kanata: a framework for autonomous decision-making in rapid follow-up observations of cataclysmic variables.

Publications of the Astronomical Society of Japan 77, pp. 219.

Cited by: §1,
§8.


van der Maaten and Hinton (2008)
L. van der Maaten and G. Hinton

Visualizing data using t-SNE.

Journal of Machine Learning Research 9, pp. 2579–2605.

Cited by: §5.


Zeiler and Fergus (2014)
M. D. Zeiler and R. Fergus

Visualizing and understanding convolutional networks.

In European Conference on Computer Vision (ECCV),

pp. 8
  - rev_ev_1de8f8ef2170dc501ba2eb2f · wrk_718d211dc8d13861ff7304af · parsed_62c83814a5d9353fccdc2f55 [0, 8000): 

[orcid=0009-0000-0251-5786]




[orcid=0000-0002-2039-1825]




[orcid=0000-0002-4547-7780]




[orcid=0000-0002-7849-6881]




[orcid=0009-0002-8377-0299]




[orcid=0000-0002-4889-4416]




[orcid=0000-0002-2421-8229]



Temporal Pseudo-RGB Encoding for Label-Free Detection of VEEV Infection in Human Brain Endothelial Cells



Zhengjie Zhu

Zhengjie.Zhu@wfusm.edu

  
Stephanie Valdez Trefry

  
Hao Lu

  
Abbas Alili

  
Yongxin Guo

  
Aarthi Narayanan

  
Metin Nafi Gurcan

organization=Wake Forest University School of Medicine,
addressline=Center for Artificial Intelligence Research,
city=Winston-Salem,
state=NC,
postcode=27157,
country=USA

organization=George Mason University,
addressline=Department of Biology,
city=Fairfax,
state=VA,
postcode=22030,
country=USA

organization=George Mason University,
addressline=School of Systems Biology,
city=Manassas,
state=VA,
postcode=20110,
country=USA



Abstract

    
Label-free detection of viral infection is central to antiviral screening and pathogen surveillance. Most deep-learning methods analyze individual frames and do not model temporal progression. We evaluate temporal pseudo-RGB encoding, which stacks three time-offset brightfield frames ( t{-}6  h,  t{-}3  h,  t ) as the red, green, and blue channels of a single image so that morphological change becomes color and an ImageNet-pretrained convolutional neural network (CNN) can be trained on infection trajectories without architectural modification. In human brain microvascular endothelial cells (HBMVEC) infected with Venezuelan equine encephalitis virus (VEEV) TC-83, a multi-task network predicts infected-versus-mock status and time post-infection in one forward pass. Across three experimental runs under leave-one-row-out cross-validation, with all 36 wells scored out of fold, the encoding reaches 91.6% accuracy against 87.4% for the single-frame model (paired difference  +4.2  percentage points, 95% CI  [+2.5,+6.1] ; sign-flip  p=3\times 10^{-5} ; well-level inference, conditional on three runs). At the late-phase endpoint (40–48 h), where floating cells and debris can make conventional brightfield images difficult to interpret, the advantage widens to  +23.9  points (95% CI  [+19.2,+28.9] ). Time post-infection is recovered on the fixed row split with MAE = 1.31 h ( R^{2}=0.975 ). Among the temporal models tested the encoding has the highest mean accuracy, at a fraction of the cost of the recurrent and 3D convolutional alternatives, though only its margin over the single-frame model is resolved; the tested ViT-B/16 backbone showed no corresponding gain, so the finding is limited to convolutional backbones and this virus–cell system.

  


keywords

Deep learning ,Temporal encoding ,Label-free microscopy ,Viral infection ,Multi-task learning ,Infection detection ,Computer vision


††credit: Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review and editing, Visualization††credit: Validation, Investigation, Data curation, Writing – review and editing††credit: Writing – review and editing††credit: Writing – review and editing††credit: Writing – review and editing††credit: Conceptualization, Resources, Supervision, Writing – review and editing††credit: Conceptualization, Resources, Supervision, Project administration, Writing – review and editing††corresponding: Corresponding author

1 Introduction



Automated detection of viral infection from label-free microscopy could support high-throughput antiviral drug screening, vaccine and neutralizing-antibody evaluation, biodefense and emerging-pathogen surveillance, and basic studies of viral kinetics [1, 2, 3].
Brightfield imaging is well suited to these applications: it is non-invasive, compatible with continuous longitudinal imaging at high temporal resolution, and free of the artifacts and endpoint constraints associated with fluorescent labels or destructive viability assays [4, 5].
Here, label-free refers to the imaging: the images are brightfield frames of live, unfixed cultures, and no stain or fluorescent label is imaged or used to derive the training labels.
The models are trained with supervision taken from the experimental design, namely the infection condition of each well and the time elapsed since inoculation, so no annotation of individual cells is required.
Recent deep-learning methods detect cytopathic effects (CPE)—the cell rounding, shrinkage, and detachment that mark productive viral infection—directly from brightfield images [6, 7, 8, 9].
All these methods, however, treat each frame independently and discard the temporal trajectory information inherent in time-lapse imaging.




Because infection unfolds over time, a model trained on isolated snapshots must infer progression from a single static appearance.
This limitation is likely to be most important when the current appearance is ambiguous, such as during very early stages before overt CPE emerges or during late stages when floating cells and debris can obscure monolayer morphology in a single brightfield frame [10, 11, 3].
The importance of analyzing temporal change rather than static appearance has long been recognized in computer-aided medical image analysis, particularly in longitudinal disease assessment [12, 13].
We reasoned that encoding the trajectory of morphological change, rather than the instantaneous state, could make label-free detection more stable across the infection timeline.




To address this, we adopt temporal pseudo-RGB encoding: three time-offset brightfield frames ( t{-}6  h,  t{-}3  h,  t ) are stacked as the red, green, and blue channels of a single temporal pseudo-RGB image, so that regions undergoing morphological change appear as color shifts while static regions appear gray.
Temporal information has been incorporated into imaging models through recurrent networks, 3D convolutions, optical flow, frame differencing, and longitudinal feature analysis [14, 15, 16, 17, 12, 13], and the specific device of writing time-offset frames into the color channels of a 2D network is itself established in computer vision.
Section 2 reviews those methodological precedents and positions the present study relative to them.
The representation allows a standard ImageNet-pretrained CNN to repurpose its learned color-processing features for temporal discrimination, without architectural modification, additional parameters, or purpose-built temporal modules such as 3D convolutions, recurrent networks, or optical-flow estimators.
Combined with a unified multi-task training objective that jointly optimizes four-class condition classification and continuous time post-infection regression, the same forward pass yields a stable binary infected-versus-mock readout, obtained by collapsing the condition predictions, and a continuous time post-infection estimate throughout 48 hours of imaging (Figure 1).



 Refer to caption 
Figure 1: End-to-end overview of temporal pseudo-RGB encoding. HBMVEC cultures infected with VEEV TC-83 at MOI 5, MOI 1, MOI 0.1, or mock are imaged in brightfield every 30 minutes over 48 hours. Three time-offset frames ( t{-}6  h,  t{-}3  h,  t ) become the red, green, and blue channels of one image, so that morphological change appears as color and static regions remain gray. An ImageNet-pretrained ResNet50 with a four-class condition head and a continuous time post-infection regression head is trained on that image; the binary infected-versus-mock readout is derived by collapsing the condition predictions. Panel C names the three prediction tasks; all quantitative results are in the tables and in Figures 2 and 3.


We evaluated this approach on human brain microvascular endothelial cells (HBMVEC), which constitute a critical component of the blood–brain barrier (BBB) [18, 19], infected with Venezuelan equine encephalitis virus (VEEV) TC-83, an attenuated vaccine strain of this positive-sense single-stranded RN
  - rev_ev_e3e17f9f9c496d6a28d915b1 · wrk_718d211dc8d13861ff7304af · parsed_62c83814a5d9353fccdc2f55 [8000, 16000): A alphavirus.
We used TC-83 as a model with rapid replication and overt CPE to develop this methodology. Pathogenic VEEV strains are classified as Category B select agents and can traverse the BBB through infection of brain endothelial cells [20, 21, 22].
This setting provides a biologically relevant test bed for label-free monitoring of infection dynamics in time-lapse brightfield microscopy.




This work makes four contributions.
First, we characterize temporal pseudo-RGB encoding in a regime in which it has not previously been tested: offsets of hours rather than milliseconds, and a slow, non-rigid change of interest rather than rigid motion, with no coherent motion field and no brightness constancy to exploit.
Second, we couple the encoding with a multi-task objective that returns infected-versus-mock status and a continuous time post-infection estimate from a single forward pass; the auxiliary objective lowers the time-estimation error, and we detected no accuracy difference on detection under this protocol.
Third, under leave-one-row-out cross-validation across three experimental runs, with the well as the unit of analysis, the encoding is more accurate than its single-frame counterpart by  +4.2  percentage points over the whole time course and by  +23.9  points in the late phase (40–48 h), where the difference between the two procedures was largest. In matched fixed-split comparisons, the temporal advantage was observed with the three convolutional backbones, whereas the ViT-B/16 comparison showed no corresponding gain.
Fourth, we chart when reliable detection becomes available as a function of the multiplicity of infection (MOI) and time post-infection.
All results were obtained in a single cell preparation, a single virus strain, one imaging platform, and one laboratory, and are stated for that scope.
Because labels are assigned at the well level based on the experimental infection condition, the model should be interpreted as detecting image fields originating from infected versus mock wells, rather than directly measuring the infection status of individual cells.






2 Related work



Two lines of work bear directly on this study: the encoding of temporal information into the color channels of a 2D network, which is where the representation used here comes from, and label-free imaging of infection and cell dynamics, which is the application. Table 1 summarizes the closest methodological and application-specific precedents, and Section 2.3 defines the methodological contribution and scope of the present study.




2.1 Encoding temporal information into image channels



Compact representations of temporal information in a single multi-channel image have been explored in several computer-vision settings; the first group of Table 1 summarizes the closest methodological precedents.




Recent video models use dedicated architectures or pretraining objectives to learn spatio-temporal representations: video transformers attend over space and time jointly or in factorized form [23, 24], and masked-autoencoder pretraining does so by masking a large fraction of the video patches and reconstructing them [25]. Self-supervised [26] and masked-autoencoder [27] pretraining have also been developed for video quality assessment, and for omnidirectional video, frame features adjusted by causal intervention for a projection-related confounder have been combined with temporal modeling across frames [28]. A simpler alternative rearranges several frames into one image for a 2D network, either as a grid of frames on which an image classifier is trained directly [29] or as the color channels of a single image [30].




The representation used in the present study follows the temporal channel-stacking strategy described by Kim et al.: three time-offset grayscale frames stacked as R, G and B and passed to an ImageNet-pretrained 2D CNN. The present study differs primarily in the temporal and biological regime in which that representation is evaluated.






2.2 Label-free detection of infection and cellular dynamics



Deep learning on label-free microscopy is now established for cell segmentation, phenotyping and the prediction of fluorescent labels from transmitted light [31, 32, 33], and has been applied to cytopathic effect (CPE) and to viral infectivity by several groups. Andriasyan et al. predicted virus infection and revealed mechanisms of lytic infection from bright-field images [6]; Petkidis et al. built an automated pipeline quantifying virus infectivity by label-free light microscopy [7]; Chen et al. detected the CPE induced by influenza, parainfluenza and enterovirus with a convolutional network [8]; and Akkutay-Yoldar et al. described a web-based system for label-free virus classification and CPE detection [9]. These systems operate on individual frames. Chen et al. are also the closest precedent for the training objective used here: they trained a ResNet-50 in both single-task and multi-task form and found the multi-task model the more accurate of the two, with the advantage largest when training images for one virus were scarce [8]. Accordingly, the methodological distinction here lies not in multi-task learning itself but in coupling infection classification with continuous time regression. Their auxiliary tasks are all categorical — virus identity across several host cell lines, routed by multiplexer and de-multiplexer layers — whereas the second task here is a continuous regression onto time post-infection. This distinction is functionally important: a second categorical label partitions the same discrete decision, while a continuous target supervises the rate and stage of change, and it is what allows one forward pass to return both a call and an estimate of how far infection has progressed.




Related work on time-resolved biological imaging is summarized in the second group of Table 1. None of those studies uses the channel-stacking representation examined here.




In holographic flow cytometry, another label-free setting, Ciaparrone et al. noted that biases arising from different imaging settings and processing approaches may limit the generalization of learned models, and proposed to overcome them by extracting features with a convolutional autoencoder trained on unlabeled data before single-cell classification [34].






2.3 Methodological contribution and study scope



The contribution can be separated into the representation, the experimental regime, and the empirical finding.




Representation. Temporal channel stacking for an unmodified 2D CNN has previously been described and validated for action recognition [30, 35] and is used in multi-temporal remote sensing [36].




Empirical regime. Those methods operate on human motion at sub-second to second offsets, where the between-channel difference is displacement of a moving subject. Here the offsets are three and six hours and the change of interest is biological progression — cell rounding, shrinkage and detachment in a stationary monolayer, with no coherent motion field and no brightness constancy. Whether a representation designed for the first regime carries over to the second is not settled by the prior work, and testing it is one contribution of this study.




Biological scope. We evaluate this question in primary human brain microvascular endothelial cells, a critical cellular component of the blood–brain barrier, infected with VEEV TC-83, the attenuated vaccine strain of an alphavirus whose virulent forms are Category B select agents and are neuroinvasive [20, 21]. This differs from the influenza, parainfluenza, enterovirus, adenovirus and rhinovirus systems in which label-free CPE detection has been developed [8, 7, 6, 9], and the cytopathic kinetics of an alphavirus in endothelium need not match theirs. The present study therefore evaluates the encoding in a biological setting where it had not been examined.




Observed finding. The benefit of temporal encoding is te
  - rev_ev_3cc7a83f7b2872f27316d5ab · wrk_718d211dc8d13861ff7304af · parsed_62c83814a5d9353fccdc2f55 [16000, 24000): mporally localized rather than uniform: single-frame analysis degrades specifically in the late phase, and the temporal encoding does not. To our knowledge this late-phase divergence has not previously been reported for label-free CPE detection, and it is the difference that makes a trajectory representation preferable to a static one in this setting rather than merely equivalent to it.




Table 1: Prior work bearing on this study, in two groups: compact multi-channel encodings of time, which is where the representation comes from, and time-resolved label-free imaging of cells and pathogens, which is the application. The representation is shared with Kim et al.; the domain, the time scale and the reported phenomenon are not. The second group is listed because it is the nearest prior work on the application, not because it uses this encoding: none of those three does.




Work
	


Temporal encoding
	


Domain
	


Offsets
	


Relation to the present study
	


Compact multi-channel encodings of time	




Bilen et al. [35]
	


Rank pooling of a video into one RGB image
	


Human action recognition
	


 \sim 1 s
	


Derived summary, not raw frames; different domain and time scale
	




Kim et al. [30]
	


Three time-sampled grayscale frames as R, G, B; one ResNet50 backbone, five temporal frameworks
	


Human action recognition
	


 \sim 0.1–1 s
	


Same representation; differs in domain, time scale, and the phenomenon reported
	




Caye Daudt et al. [36]
	


Multi-date composites across channels
	


Remote-sensing change detection
	


Days–years
	


Different domain; change is scene-level, not morphological
	


Time-resolved label-free imaging of cells and pathogens	




Paquin et al. [37]
	


Spatio-temporal features over incubation
	


Bacterial colony ID
	


Hours
	


No channel stacking; bacterial growth, not viral CPE
	




DynaCLR [38]
	


Contrastive learning with temporal regularization
	


Cell and infection dynamics
	


Hours
	


Representation learned by a dedicated objective, not a fixed encoding
	




Liu et al. [39]
	


Spatio-temporal signal from holograms
	


Viral plaque quantification
	


Hours
	


Different imaging modality and endpoint
	








3 Materials and methods



3.1 Materials and reagents



Primary human brain microvascular endothelial cells (HBMVEC) were obtained from Cell
Systems (an AnaBios company; Cat#ACBRI 376, Lot#376.07.05.01.2F) and cultured in EGM-2 Endothelial Cell Growth Medium-2 BulletKit (Lonza, Cat#CC-3162) supplemented with 5% fetal bovine serum and 1% penicillin/streptomycin. Vero cells (African green monkey kidney epithelial, ATCC Cat#CCL-81), used for the plaque assay, were cultured in Dulbecco’s Modified Eagle Medium supplemented with 10% fetal bovine serum and 1% penicillin/streptomycin. All cells were maintained at 37∘C and 5% CO2 in a humidified incubator. The attenuated Venezuelan equine encephalitis virus vaccine strain TC-83 was a
P1 laboratory stock generated from an infectious cDNA clone originally provided by
I. Frolov. Reagents were Dulbecco’s phosphate-buffered saline (Corning,
Cat#21-030-CV), fetal bovine serum (Gibco, Cat#A5256801), Dulbecco’s Modified Eagle
Medium (Quality Biological, Cat#112-014-101CS), 2 \times  Minimum Essential Medium
without phenol red (Quality Biological, Cat#115-073-101), trypsin
(0.25%)–EDTA (0.02%) (Quality Biological, Cat#118-093-721), penicillin/streptomycin (Corning, Cat#30-002-CI), agarose, 10% formalin (Cat#H501128-4L), crystal violet (Cat#405835000) and ethanol (Cat#BP2818-4). Cells were seeded in 12-well plates
(CELLSTAR, Greiner Bio-One, Cat#665180). Imaging used the CELLCYTE X live-cell system
with CELLCYTE Studio (CYTENA GmbH, Freiburg, Germany). Analysis used Python 3.10,
PyTorch 2.0 and torchvision, scikit-learn, OpenCV, and
GraphPad Prism v11.0.0. The analysis pipeline is available at
https://github.com/CAIR-LAB-WFUSM/cell_tempo.






3.2 Experimental model and study participant details



3.2.1 Cell lines



The commercially obtained HBMVEC preparation named in Section 3.1 was cultured at 37∘C and 5% CO2 in the medium named there.
Per the vendor certificate of analysis, the preparation tested negative for HIV, HBV and HCV; was authenticated by short tandem repeat (STR) profiling; passed independent sterility testing for bacterial, fungal and mycoplasma contamination; and was validated as endothelial by immunofluorescence for CD31, von Willebrand Factor / Factor VIII, and cytoplasmic uptake of Di-I-Ac-LDL, each  > 95% positive.
Post-thaw viability and recovery were high, with viability at receipt reported as 92%; the donor was male and pediatric.
Working cell banks were prepared from the parental vial according to the manufacturer’s instructions.
Cells were used only within the manufacturer’s recommended passage range and at  > 85% viability at each passage; the three experimental runs analyzed here were performed at passages 4, 5 and 6, one passage per run.
Viability was confirmed at every passage, but the individual per-passage values were not retained, so per-passage viability cannot be reported here.
No sex-based comparisons were performed in this study, which used a single commercially obtained primary HBMVEC preparation as an in vitro model of the brain endothelium.






3.2.2 Virus strains



The attenuated Venezuelan equine encephalitis virus (VEEV) vaccine strain TC-83 was used for all infection experiments.
Virus inoculum was prepared from P1 laboratory stock generated from an infectious cDNA clone originally provided by I. Frolov [40] and maintained under approved institutional biosafety procedures.
All work involving VEEV TC-83 was conducted under BSL-2 containment under institutional biosafety committee protocol SPROTO202300000019 (22-06).
No human subjects or animals were involved; the HBMVEC preparation was obtained commercially.








3.3 Method details



3.3.1 Viral infection protocol and endpoint titration



HBMVEC were seeded at a density of 45,000 cells per well in 12-well tissue-culture plates to obtain a confluent monolayer suitable for morphological assessment.
VEEV TC-83 was used for infection at three multiplicities of infection: MOI 5, MOI 1, and MOI 0.1. These MOI levels were selected to span a range of CPE kinetics from rapid synchronous infection (MOI 5) to delayed heterogeneous responses (MOI 0.1).
A mock-infected control condition was treated with PBS in parallel.
After viral adsorption, the HBMVEC monolayers were washed with phosphate-buffered saline (PBS), and fresh medium was added (defined as the start of the experiment,  t=0 ).




Terminal supernatants were collected at the end of the 48-hour imaging experiment and stored at  -80^{\circ} C until titration. Infectious titers were determined by plaque assay on Vero monolayers. Vero cells were seeded at 180,000 cells per well in 12-well plates and grown overnight to approximately 90% confluency. Supernatants were serially diluted ten-fold in DMEM with 1% penicillin/streptomycin and added to the monolayers in triplicate, at an inoculum volume of 100  \mu L per well. Plates were incubated for 1 hour at 37∘C and 5% CO2, with rocking approximately every 5 minutes, then overlaid with 1 mL of 0.6% agarose diluted 1:2 in 2 \times  EMEM supplemented with 5% FBS and 1% penicillin/streptomycin, for a final agarose concentration of 0.3%. After a further 48 hours at 37∘C and 5% CO2, plates were fixed with 10% formalin for at least 1 hour, the agarose plugs were removed, and monolayers were stained with 1% crystal violet in 20% ethanol for 15 minutes, then washed with running water, dried, and the plaques counted. Titers are reported as PFU/mL, computed as the mean plaque count per well multiplied by the dilution factor and by ten, which converts the 100  \mu L inoculum to a per-milliliter basis. The limit of detection is one plaque per 100  \mu L inoculum, or 10 PFU/mL. Three technical replicates were run per condition per experimental run; results are shown in Figure S7
  - rev_ev_c6b4501b0abda1937b28a329 · wrk_718d211dc8d13861ff7304af · parsed_62c83814a5d9353fccdc2f55 [24000, 32000): .






3.3.2 Experimental design and unit of analysis



Three independent experimental runs were performed on separate days and are referred to here as Run 1, Run 2, and Run 3 for presentation clarity. They are independent preparations, infections and acquisitions, but all three derive from the same commercially obtained HBMVEC lot rather than from three donors and therefore do not represent three independent biological sources.
Each experimental run used a separate 12-well plate with four conditions (MOI 5, MOI 1, MOI 0.1, and Mock) and three replicate wells per condition (rows A, B, and C).
Each well was imaged at 36 acquisition positions in a 6 \times 6 grid pattern over 96 time points collected every 30 minutes across 48 hours.
The acquisition hierarchy is therefore run  \rightarrow  well  \rightarrow  position  \rightarrow  timepoint  \rightarrow  temporal pseudo-RGB sample (Figure S6): 3 runs, 12 wells per run, 36 positions per well, and 96 frames per position.




The well is the unit of analysis in this study, and the study contains 36 wells.
The 36 positions within a well image the same physical culture under the same treatment and are not spatially independent; the 96 frames acquired at one position are a time series of a single field and are strongly autocorrelated.
The wells are themselves nested within the three runs, 12 to a run, so they are not 36 mutually independent biological units either; the inference below is conditional on these three runs, and Section 4.3 reports the effect separately within each of them.
The frame-level count implied by the acquisition schedule,  3\times 12\times 36\times 96=124{,}416 , is therefore reported as a measure of acquisition volume and not as a number of independent observations.
All partitioning, resampling, and significance testing reported in this study is performed with the well as the unit, and every accuracy quoted for a well is computed over that well’s frames before the well enters any test.






3.3.3 High-frequency live-cell imaging



Imaging was performed using the CELLCYTE X (CYTENA GmbH, Freiburg, Germany) live-cell imaging system located inside a standard incubator.
Images were acquired using a 10 \times  objective in “Enhanced Contour” mode at a spatial resolution of 0.345  \mu m/pixel.
Each field of view was 2448 \times 2048 pixels ( \sim 0.8 \times 0.7 mm), and 36 such fields were acquired per well in a 6 \times 6 grid.
Images were acquired every 30 minutes over 48 hours, producing per-position time series stored as multi-frame TIFF stacks.
The 10 \times  objective was chosen for contrast rather than for coverage: it resolves the cell-shape changes that constitute CPE, at the cost of sampling only part of the well area, which contributes to the between-well spread discussed in Section 5.4.






3.3.4 Cell-culture and image quality control



Quality control comprised four complementary procedures.




First, the vendor certificate of analysis for the cell preparation, summarized in Section 3.2.1.
Second, routine culture practice: working cell banks prepared from the parental vial, use restricted to the manufacturer’s recommended passage range, and  > 85% viability confirmed at each passage, with the limitation on per-passage records noted above.
Third, image-based confluency evaluation, performed at the imaging site on every well of every experimental run and inspected for inter-well variability before analysis.
This measure is intrinsically variable, because the segmentation mask was required to capture cells both as an adherent healthy monolayer and as they rounded up and detached following infection; the same mask must therefore accept two very different appearances, and the resulting confluence values spread accordingly.
Fourth, image-level review before analysis: acquired fields were inspected visually for focus, debris, bubbles, and uneven illumination, and cell numbers were estimated independently with Cellpose [41] as a check that fields contained the expected culture density.
No image, position or well was excluded on the basis of this review, and no automated image-quality filter was applied: every acquired frame from every well enters the analysis.






3.3.5 Temporal pseudo-RGB encoding



To incorporate temporal context, each sample is represented as a three-channel image composed of frames at three time offsets relative to the current time point  t :




	
 I_{\mathrm{pseudo}}(t)=\bigl[\,f(t{-}6\text{h}),\;\;f(t{-}3\text{h}),\;\;f(t)\,\bigr], 	
	
(1)	


where  f(\tau)  denotes the normalized grayscale frame at time  \tau .
Each raw grayscale frame is first rescaled to [0, 1] using per-frame min–max normalization by subtracting the frame minimum and dividing by the resulting dynamic range (equivalently, the post-subtraction maximum), and then quantized to 8-bit; after stacking the three time-offset frames as a pseudo-RGB image, channel-wise standardization is applied with mean  =[0.5,0.5,0.5]  and standard deviation  =[0.25,0.25,0.25]  before the tensor is passed to the backbone.
The three channels share these constants, rather than the per-channel ImageNet statistics, because the channels hold one grayscale modality at three time points rather than three colors: shared constants center the [0, 1] range of each frame on zero and standardize all three frames identically, so that a difference between channels reflects a difference between the normalized frames.
The same per-frame normalization and the same standardization constants are applied identically in both the temporal and single-frame configurations, so any performance difference reflects temporal encoding rather than preprocessing.
The red channel maps to the oldest frame ( t{-}6  h), the green channel to an intermediate frame ( t{-}3  h), and the blue channel to the current frame ( t ).
Regions undergoing morphological change appear as color shifts, while static regions appear gray; Figure S2 shows representative encoded samples.
This allows a standard ImageNet-pretrained CNN to process temporal differences encoded across channels without architectural modification.




For frames near the experiment start where offsets reach before  t=0 , the earliest available frame is used (clamp padding):  f(\tau)=f(\max(0,\tau)) .
As a baseline, the single-frame model replicates the same normalized grayscale frame across all three channels, so the two models differ only in the two earlier frames supplied to the temporal model.




Per-frame normalization has a specific sensitivity that follows from the construction.
Because each channel is scaled by the extrema of its own frame, a transient artifact confined to one offset — debris entering the field, a bubble, a focus excursion — rescales that channel alone and therefore appears as a global color cast across the whole field rather than as a localized change.
This failure mode is specific to the temporal configuration: in the single-frame configuration all three channels are copies of one frame, so any such artifact rescales all three identically and no color cast can arise.
Section 3.3.12 reports a retraining experiment under an alternative percentile-based normalization that bounds the influence of single-frame extrema.




The three offsets ( - 6,  - 3, 0 h) were fixed before any model was trained and were not tuned.
The comparison across alternative offsets reported in Section 4.1 is a post hoc sensitivity analysis on the held-out partition; no configuration reported elsewhere in this paper was selected on the basis of it.






3.3.6 Dataset construction and preprocessing



Data were organized into four conditions based on MOI level.
Each frame was assigned a four-class label based on experimental condition ( y_{\mathrm{cls}}\in\{0,1,2,3\}  for MOI 5, MOI 1, MOI 0.1, and Mock).
Binary labels were derived post-hoc by collapsing classes 0–2 into “Infected.”
A deterministic 5%-per-side center crop was applied to mitigate potential overlap between adjacent acquisit
  - rev_ev_25e5a93dd8fcb8102fe16e71 · wrk_718d211dc8d13861ff7304af · parsed_62c83814a5d9353fccdc2f55 [32000, 40000): ion positions ( \sim 5%), followed by resizing to 512 \times 512 pixels.




Per-frame normalization, crop, and resize are deterministic functions of the raw frame, so this prefix of the pipeline was precomputed once into an 8-bit cache to make the full experimental grid tractable.
The cache was verified against the on-the-fly path over samples drawn from six stacks at three frame indices, including clamp-padded and terminal frames: maximum absolute difference 0 and correlation 1.000000, i.e. bit-exact.
Augmentation remains at training time and is never cached.




Augmentation was applied to training data only and comprised random horizontal and vertical flips together with rotation by a random multiple of 90∘.
Rotation by a multiple of 90∘ on a square field is a lossless permutation of pixels: it requires no interpolation and introduces no boundary padding, and microscopy fields have no canonical orientation.
It was adopted on that ground, and the same augmentation is applied identically in every configuration, backbone and baseline reported here.






3.3.7 Evaluation protocol



Three partitioning schemes are used, and each result in this paper states which applies.
All three separate training from test data at the level of the physical well, so that no model is evaluated on a well it was trained on.




Fixed row split. Rows A and B — two of the three replicate wells per condition within each experimental run — were used for training, and row C was held out for testing.
The held-out partition consists of 12 wells across the three experimental runs and 41,472 frame-level samples.
This is the protocol for the ablation and the temporal-offset sensitivity analysis (Section 4.1), the baseline comparison (Section 4.2), and the backbone comparison (Section 4.4), in all of which the quantity of interest is a difference between arms evaluated on identical data.




Leave-one-row-out cross-validation. Because the study contains only three plates and one row of each is held out, a single split leaves the result dependent on which row that is.
The protocol was therefore repeated as three-fold cross-validation in which each fold holds out one row across all three plates.
Every well is held out exactly once, the train/test proportion is constant across folds, and pooling the out-of-fold predictions yields one prediction per well from a model that never saw that well in training, for all 36 wells.
This is the protocol for the paired significance tests and balanced binary metrics (Section 4.3), as well as the per-fold results (Section 4.6).




Leave-one-run-out cross-validation. As an additional within-study robustness check across experimental runs, the same protocol was repeated with the folds defined by run rather than by row, so that each fold holds out all twelve wells of one run and the model is evaluated on a plate not represented in training. This scheme and the row-out scheme both train on 24 wells and test on 12, so they differ in what is withheld rather than in how much. It is reported in Section 4.6 and is secondary to the leave-one-row-out analysis, which remains the protocol for the headline result.




In all three schemes wells are assigned by a grouping variable fixed in advance — plate row or experimental run — rather than individually, so no reported partition depends on a per-well choice.






3.3.8 Multi-task architecture and training



ResNet50 was selected as the primary backbone because Chen et al. used the same backbone for single-task and multi-task CPE detection [8], providing an architecture-level connection to prior CPE work rather than a direct cross-study performance comparison.
The shared feature encoder is a torchvision ResNet50 [42] initialized with ImageNet [43] weights, with its final fully connected layer replaced by an identity mapping, so that the encoder emits the 2,048-dimensional globally average-pooled feature that follows the final residual stage.
Two task heads consume that feature, each with the structure




	
	
 \displaystyle\mathrm{Dropout}(0.2)\rightarrow\mathrm{Linear}(2048\rightarrow 256)\rightarrow\mathrm{ReLU} 	
	
(2)	


	
	
 \displaystyle\rightarrow\mathrm{Dropout}(0.2)\rightarrow\mathrm{Linear}(256\rightarrow k), 	
	


with  k=4  for the condition-classification head (MOI 5, MOI 1, MOI 0.1, Mock) and  k=1  for the time-regression head.
The primary binary readout is derived from the four-class head by collapsing classes 0–2, and is not a separate output.
All backbone layers are fine-tuned: no layers are frozen, and no discriminative or layer-wise-decayed learning rates are used.
An optional mechanism in the implementation that conditions the regression head on the classification logits was disabled in every run reported here.




The loss function is:




	
 L=\lambda_{\mathrm{cls}}\cdot L_{\mathrm{CE}}+\lambda_{\mathrm{reg}}\cdot L_{\mathrm{SL1}}, 	
	
(3)	


where  L_{\mathrm{CE}}  is cross-entropy loss and  L_{\mathrm{SL1}}  is Smooth L1 (Huber) loss, with  \lambda_{\mathrm{cls}}=\lambda_{\mathrm{reg}}=1.0 .
For single-task ablation experiments, the weight of the excluded task was set to zero. A classification-only model therefore has no regression output, and a regression-only model has no trained classification head at all: the head is instantiated but receives no gradient, so its outputs are not a readout of anything and the corresponding metrics are reported as not applicable rather than as a number. The regression-only runs were launched from the binary configuration, which fixes only which head is instantiated and has no bearing on the model that results.




Every model we trained ourselves uses one frozen training protocol, identical across the arms, the backbones and the internal baselines, though not the published comparator, which keeps its own recipe (Section 3.3.10): 30 epochs, AdamW [44] with learning rate  1\times 10^{-4}  and weight decay  1\times 10^{-4} , cosine annealing [45] with  T_{\max}=30  and  \eta_{\min}=10^{-6} , batch size 96, automatic mixed precision, gradient-norm clipping at 1.0, and 512 \times 512 input.
These values were carried over from prior experience with the same backbone and imaging modality and were not tuned for this study.
No hyperparameter search was performed, over these or any other training parameter; consequently no held-out data was consumed by model selection, and the epoch budget was not tuned.




The held-out partition was evaluated once per run, at the terminal epoch.
Because the number of epochs and the annealing schedule were fixed in advance and the schedule completes at epoch 30, the reported checkpoint is the endpoint of a predetermined schedule rather than a checkpoint chosen by observing test performance.
No early stopping was used and no model, epoch, or configuration was selected on held-out performance.
Learning curves built from the training history alone are reported in the supplement (Figure S8); no held-out quantity appears in them.




Each configuration we trained was run with five random seeds (42–46), and its values are reported as the mean  \pm  the standard deviation across those seeds. The non-deep baselines are deterministic given the split and were run once; the pooled out-of-fold and paired quantities are defined in Section 3.4.2 and are not seed means.






3.3.9 Backbone comparison



To test whether the encoding depends on the specific backbone, the identical protocol was run with and without the temporal encoding on four ImageNet-pretrained architectures: ResNet50 [42], EfficientNet-B0 [46], ConvNeXt-Tiny [47], and ViT-B/16 [48], all taken from torchvision with default pretrained weights and differing only in the encoder.
ViT-B/16 was included because it differs from the other three in how the input channels are first combined: a convolutional network applies many small filters across the channels at every spatial position and at several scales, whereas a vision transformer combines them once, inside a single linear 
  - rev_ev_6b7cf2343c577d7889804dd5 · wrk_718d211dc8d13861ff7304af · parsed_62c83814a5d9353fccdc2f55 [40000, 48000): projection of each  16\times 16  patch. Video architectures address that difference with purpose-built temporal operators, whether a shift along the channel axis of a 2D network [49] or attention factorized over space and time [23], neither of which is available to a plain ImageNet-pretrained ViT given three stacked frames. Whether the difference matters for this encoding is an empirical question, and it is the reason a transformer was included rather than a fourth convolutional network.






3.3.10 Baseline implementations



The learned baselines other than the published comparator were trained under the frozen protocol of Section 3.3.8, on the same split, with the same heads and losses, and differ only in how temporal information reaches the network. The comparator is the exception and is described separately below: reproducing a published method means adopting parts of its training recipe and not only its architecture.




Optical flow. Dense optical flow was computed with the Farnebäck algorithm [50] as implemented in OpenCV. Flow was computed between consecutive 30-minute frames and accumulated across the window, rather than directly across the 3–6 h offsets, because the brightness-constancy and small-displacement assumptions on which flow estimation rests do not hold over hours of morphological change. This baseline therefore observes about 13 consecutive frames per sample and receives more input than the proposed encoding, not the same input; this asymmetry favors the baseline.




Recurrent model. A ResNet50 encoder applied frame-wise to the same three time-offset frames, followed by an LSTM over the resulting sequence of features and the same two heads [14].




3D convolutional network. A torchvision r3d_18 spatiotemporal residual network applied to the same three frames as a short volume [15].




Published comparator. The single-frame architecture of Petkidis et al. [7] was reimplemented from their published description: an EfficientNet-B0 backbone trained from random initialization with their optimizer and augmentation. It therefore differs from our models in four respects at once — architecture, initialization, optimizer and augmentation. Accordingly, this comparison evaluates the published procedure as a whole rather than isolating the effect of architecture. What is held constant is the data, the split, the evaluation and the 30-epoch budget: their procedure selects the epoch with the lowest validation loss and holds out whole plates, whereas we keep our own split and evaluate once at the terminal epoch, so that no part of the comparison depends on their model selection touching our held-out data. Because the network is randomly initialized rather than fine-tuned from pretrained weights, its run-to-run variance is larger than that of the pretrained arms.




Non-deep baselines. Three representations were reduced to scalar summary statistics per sample and classified without any convolution or pretrained weights: absolute frame differences at the 3 h and 6 h offsets, the accumulated Farnebäck flow magnitude, and a confluence estimate with its 3 h and 6 h changes and its local slope. For the flow features here the magnitudes were recomputed in floating point rather than read from the quantized training cache. Each representation was classified at two levels: a single cut-off, with both the threshold and its direction fitted on the training partition rather than assumed, and a logistic regression on the full feature vector. The cut-off form involves no fitted weights beyond the threshold itself; the logistic regression is a shallow learned classifier and is described as such.






3.3.11 Positional control



The condition-to-column mapping was identical on all three plates, so at the level of the well, column is condition and row is the cross-validation fold: no well-level stratification can separate positional effects from condition effects. We therefore evaluate positional variation within each well. The 36 acquisition positions form a 6 \times 6 grid, of which the outer ring of 20 lies nearer the well wall and the inner 16 do not, and within a well the condition, the run and the fold are all held constant by construction, so position is the only thing that varies. For each held-out well we therefore computed accuracy over its edge positions and over its interior positions separately and tested the paired within-well difference over the 36 wells with the same cluster bootstrap used elsewhere. The same comparison restricted to the nine mock wells is also reported, since those contain no infection signal and any structure across position in them must be positional. The outer ring is the same set of 20 positions under row-major, column-major, row-serpentine and column-serpentine numbering, so the analysis does not depend on which of those the acquisition software used.






3.3.12 Normalization sensitivity analysis



To test whether the results depend on the per-frame min–max normalization, both the temporal and the single-frame models were retrained from scratch under an alternative normalization in which each frame is scaled by its 1st and 99th percentiles rather than its extrema, bounding the influence of single-pixel outliers.
Retraining, rather than re-evaluating the existing models on renormalized images, is necessary because the latter measures robustness to an inference-time distribution shift and not the consequence of the normalization choice itself.
The comparison is reported as the paired difference between the temporal and single-frame arms under each pipeline.








3.4 Quantification and statistical analysis



3.4.1 Endpoints and metrics



To avoid ambiguity between the four-class training target and the binary endpoint, we report two related classification outputs: the primary binary infected-versus-mock readout and the auxiliary four-class condition readout.
The condition-classification head predicts four experimental conditions (MOI 5, MOI 1, MOI 0.1, and Mock), and the primary binary infected-versus-mock readout is derived by collapsing the condition-classification predictions.




For the binary endpoint, the positive class is Infected.
Sensitivity, specificity, precision, F1, AUROC, and AUPRC [51, 52] are reported with that convention throughout.
Because three of the four conditions are infected, the binary task carries a 3:1 class ratio and a majority-class accuracy of 75%; that value, not 0.5, is the reference any binary accuracy in this paper must be read against, and it is why balanced metrics are reported alongside accuracy (Section 3).
The four-class task is balanced by design, with equal numbers of wells per condition.
The regression target is the elapsed time since inoculation, defined identically for all four conditions: for the three infected conditions it is time post-infection, and for Mock it is time since the parallel mock treatment, so the target exists for every sample, and Mock is not assigned an infection age it does not have. It was evaluated using mean absolute error (MAE), root mean square error (RMSE), and coefficient of determination ( R^{2} ).
All metrics were additionally computed in 3-hour time bins across the 0–48 h timeline for temporal analysis.






3.4.2 Uncertainty and significance



Two sources of variability are quantified separately, because they answer different questions.
Variability across training runs is quantified by repeating every reported configuration with five random seeds and reporting the mean and the standard deviation across seeds.
Between-well variability within the observed runs is quantified by resampling wells. Because the 36 wells come from one cell lot and are nested in three runs, this resampling does not quantify variability across independent biological material.




For the fixed-split results, bootstrap 95% confidence intervals were computed by resampling the 12 held-out wells with replacement 1,000 times; within each resample all frame-level p
  - rev_ev_e64299683e01e6ab33e0701c · wrk_718d211dc8d13861ff7304af · parsed_62c83814a5d9353fccdc2f55 [48000, 56000): redictions from the selected wells were aggregated and the metric recomputed, and the 2.5th and 97.5th percentiles of the resulting distribution define the interval.




For the paired comparison between the temporal and single-frame models, the unit is the well and all 36 out-of-fold wells contribute exactly once.
Each well’s accuracy was averaged over the five seeds before entering the test, so that the comparison is between two procedures rather than between two particular fitted models.
Three complementary tests are reported on the same 36 paired differences: a cluster bootstrap over wells [53] with 10,000 resamples, giving the interval; a sign-flip permutation test evaluated by Monte Carlo over  10^{5}  sign assignments, so the smallest attainable p-value is  1.0\times 10^{-5} ; and a Wilcoxon signed-rank test [54], which uses the signs and ranks of the absolute nonzero paired differences and, read as a test of location, assumes that the distribution of paired differences is symmetric about zero under the null.




All three tests treat the well as the exchangeable unit. Because wells are nested within three runs, this is conditional inference given those runs and does not propagate run-to-run variability; with three runs a random-effect term for run cannot be estimated with any precision, so we report the effect within each run instead and treat agreement across the three as the evidence that the result is not carried by one plate.




The baseline comparisons of Section 4.2 are on the fixed row split, so their paired tests resample the 12 held-out wells rather than the 36 out-of-fold wells. With 12 wells the sign-flip reference distribution has only  2^{12}=4096  members, so it is enumerated exhaustively rather than sampled and the resulting p-values are exact, with  2/4096=0.0005  the smallest attainable. Five comparisons against the proposed encoding are made at once and are reported with a Holm correction [55]; their power at 12 wells is low by construction. The comparison between joint and regression-only training on the time-estimation endpoint is a separate test on a different quantity, is reported in hours, and is not part of that family of five, so no correction is applied to it.




The late-phase endpoint is the final eight hours of the time course, 40–48 h. This interval was fixed before any of the analyses reported here, as the window in which single-frame appearance becomes ambiguous, and so was chosen independently of the results below; the study was not formally preregistered. The whole-timeline comparison is reported alongside it, under the same leave-one-row-out protocol, over the same 36 out-of-fold wells and with the same paired tests (Table 5).




Frame-level significance testing — for instance McNemar’s test over the roughly  1.2\times 10^{5}  frames — is deliberately not used for inference. Frames within a position are strongly autocorrelated and positions within a well are not independent, so such a test treats correlated observations as independent, understates the standard error, and would return an implausibly small p-value for an effect estimated from 36 wells. Where frame counts appear in this paper they describe acquisition volume only.




Most quantitative result values in this paper appear in the tables, each of which states the protocol and the form of its values in its caption. The text also reports simple differences, ranges, counts and other summaries derived from tabulated values, as well as results from analyses for which no table is provided: the well-level paired results for joint versus regression-only training and for the fixed-split baselines; the run-by-run differences of Section 4.6; the late-phase leave-one-run-out comparison and seed dispersion; and the within-well positional controls. The figures showing per-bin curves, confidence trajectories, confusion matrices and feature embeddings (Figures 2 and 3 and Supplementary Figures S1, S3, S4 and S9) are drawn from a single training run of the reported configuration on the fixed row split and are illustrative; they are not the source of any value quoted in the text.




Software: Python 3.10, PyTorch 2.0 [56], torchvision, scikit-learn [57], OpenCV.
t-SNE visualizations [58] used scikit-learn with perplexity 30 and 1,000 iterations on 2,048-dimensional backbone features.










4 Results



Unless stated otherwise, every value is the mean  \pm  the standard deviation over five independent random initializations of the same frozen protocol, evaluated on the held-out row of each plate. Accuracies are given as percentages throughout, and standard deviations of an accuracy are therefore in percentage points; AUROC and AUPRC are reported on their natural 0–1 scale. Cross-validated and pooled results are reported in Section 4.6.




4.1 Contribution of temporal encoding and of multi-task supervision



Temporal encoding is the dominant contributor to infected-versus-mock detection (Table 2). With a binary head, replacing the single frame with the temporal pseudo-RGB input raises accuracy from  88.75\pm 0.46  to  93.26\pm 0.44  under classification-only training, and from  90.19\pm 0.05  to  93.24\pm 0.28  under multi-task training. The same holds with the four-class head, where the binary readout is derived by collapsing the three infected classes:  85.87\pm 0.64  to  92.60\pm 0.35  without the auxiliary task, and  88.38\pm 2.40  to  93.26\pm 0.11  with it. The encoding contributes between  3.0  and  6.7  percentage points in every one of these four comparisons.




Multi-task supervision behaves differently from the encoding. On the binary task, the present comparisons do not provide evidence that it improves classification: with the temporal input, classification-only ( 93.26\pm 0.44 ) and multi-task ( 93.24\pm 0.28 ) yielded similar mean accuracies across the five initializations. With the four-class head the multi-task arm is 0.66 percentage points ahead ( 92.60\pm 0.35  versus  93.26\pm 0.11 ); that 0.66-point contrast was not tested at the well level and is therefore not interpreted as evidence of improved detection. On the regression the joint objective is ahead of a regression-only model trained on the same input — MAE  =1.20\pm 0.04  h against  1.25\pm 0.06  h, with a higher  R^{2}  ( 0.9852\pm 0.0009  versus  0.9784\pm 0.0105 ). Tested at the well level over the 12 held-out wells, the paired difference is  -0.053  h in favor of joint training (95% CI  [-0.091,-0.020]  h; exact sign-flip  p=0.013 ), with 9 of the 12 wells favoring it. This effect is small and unevenly distributed across the three runs. It amounts to about 3 minutes against a time-estimation error of roughly 75 minutes, with an interval running from 1 to 5 minutes, and the per-run differences are —  -0.131 ,  -0.021  and  -0.007  h — so although the direction is the same in all three, excluding the largest of them leaves the difference unresolved ( p=0.20 ). The well-level analysis therefore resolves a small overall effect, but the present sample does not support resolving how the effect varies across runs. The clearest practical benefit of joint training is efficiency: one forward pass returns both a call and an estimate of how far the process has advanced, and neither readout requires a second model.




Where the four-class readout errs is time-dependent: both models confuse the multiplicities early, and in the last window the single-frame model additionally calls Mock fields infected while the temporal model does not (Figure S3). The configuration used throughout the remainder of the paper is the temporal four-class multi-task model: binary accuracy  93.26\pm 0.11 , four-class accuracy  66.81\pm 0.56 , MAE  =1.31\pm 0.05  h,  R^{2}=0.9750\pm 0.0090 ; its time-post-infection predictions are shown against the true elapsed time in Figure 2.
The temporal advantage is preserved across the evaluated spans: every offset configuration tested between 3 and 12 h exceeds the single-
  - rev_ev_b8a10cdfc9cd9cb13f0b2e7f · wrk_718d211dc8d13861ff7304af · parsed_62c83814a5d9353fccdc2f55 [56000, 64000): frame baseline on all three metrics, and the reported 6 h span has the highest mean on all three (Table 3). Differences among spans were not tested at the well level.




Table 2: Contribution of temporal encoding and of multi-task supervision. All models share one frozen protocol and the same fixed row split, and differ only in the input encoding, the output head, and the training objective. Accuracies are percentages; dashes denote outputs not defined for the corresponding model. Values are mean  \pm  SD across five random initializations.


Encoding	
Classification head	
Objective	
Binary accuracy	
4-class accuracy	
MAE (h)	
 R^{2} 	


Single-frame	
Binary	
Classification only	
 88.75\pm 0.46 	
–	
–	
–	


	
Binary	
Multi-task	
 90.19\pm 0.05 	
–	
 1.43\pm 0.02 	
 0.9791\pm 0.0007 	


	
–	
Regression only	
–	
–	
 1.40\pm 0.02 	
 0.9801\pm 0.0003 	


	
4-class	
Classification only	
 85.87\pm 0.64 	
 54.19\pm 0.51 	
–	
–	


	
4-class	
Multi-task	
 88.38\pm 2.40 	
 59.13\pm 0.67 	
 1.43\pm 0.03 	
 0.9790\pm 0.0008 	


Temporal pseudo-RGB	
Binary	
Classification only	
 93.26\pm 0.44 	
–	
–	
–	


	
Binary	
Multi-task	
 93.24\pm 0.28 	
–	
 1.20\pm 0.04 	
 0.9852\pm 0.0009 	


	
–	
Regression only	
–	
–	
 1.25\pm 0.06 	
 0.9784\pm 0.0105 	


	
4-class	
Classification only	
 92.60\pm 0.35 	
 66.00\pm 0.44 	
–	
–	


	
4-class	
Multi-task	
 93.26\pm 0.11 	
 66.81\pm 0.56 	
 1.31\pm 0.05 	
 0.9750\pm 0.0090 	




Table 3: Sensitivity of the result to the temporal span. The three offsets were fixed before any model was trained; this is a sensitivity analysis on the held-out partition, not a selection procedure. Accuracies are percentages. Values are mean  \pm  SD across five random initializations.


Offset configuration	
Span	
Binary accuracy	
4-class accuracy	
MAE (h)	


Single-frame  [0,\,0,\,0] 	
0 h	
 88.38\pm 2.40 	
 59.13\pm 0.67 	
 1.43\pm 0.03 	


Short  [-3,\,-1.5,\,0] 	
3 h	
 91.94\pm 0.62 	
 63.36\pm 0.80 	
 1.39\pm 0.12 	


Standard  [-6,\,-3,\,0] 	
6 h	
 93.26\pm 0.11 	
 66.81\pm 0.56 	
 1.31\pm 0.05 	


Long  [-12,\,-6,\,0] 	
12 h	
 93.01\pm 0.23 	
 64.30\pm 0.72 	
 1.35\pm 0.09 	



 Refer to caption 
Figure 2: Time post-infection is recovered as a continuous secondary readout. Predicted vs. actual time post-infection for (A) the temporal multi-task model (MAE  =1.31\pm 0.05  h,  R^{2}=0.9750\pm 0.0090 ) and (B) the single-frame multi-task counterpart (MAE  =1.43\pm 0.03  h,  R^{2}=0.9790\pm 0.0008 ). Points are colored by infection condition (MOI 5, MOI 1, MOI 0.1, Mock), and each panel carries its own axes and legend; the dashed diagonal denotes perfect agreement. The points are from a single representative run on the fixed row split; the errors quoted above are the five-seed means of Table 2. The temporal model has the lower mean absolute error and the marginally lower  R^{2} ; neither temporal-versus-single-frame difference shown here was tested at the well level.




4.2 Comparison against temporal baselines



Encoding the three frames into the input channels is competitive with purpose-built temporal architectures at a fraction of their cost, and on this data it is numerically the most accurate of them (Table 4). These are point comparisons under the fixed split, summarized over five seeds. Each was tested at the level of the well, over the 12 wells of the held-out row, using the same paired sign-flip test as the headline comparison, evaluated here by complete enumeration of all  2^{12}=4096  sign assignments, with a Holm correction across the five tests. Only the comparison with the single-frame model remains statistically significant once that correction is applied:  +4.88  percentage points, with all 12 wells favoring the encoding (exact  p=0.0005 , the smallest value 12 wells can attain; Holm-adjusted  p=0.0024 ). The differences from optical flow, the recurrent model, the 3D network and the published comparator are not resolvable with 12 wells, so the ordering among the learned models should be interpreted descriptively rather than as evidence of pairwise performance differences. A ResNet50 with an LSTM over the same three frames reaches  91.20\pm 1.44  and a 3D convolutional network reaches  91.86\pm 0.57 , against  93.26\pm 0.11  for the proposed encoding, which is also the least variable of the three. The single-frame reimplementation of Petkidis et al. reaches  90.64\pm 0.18  [7]. Trained instead under our own frozen protocol from ImageNet initialization, the same EfficientNet-B0 architecture reaches  89.30\pm 0.17  (Section 4.4); the published training recipe is therefore the stronger of the two on this data. The cost difference is large: one training run takes  2.0  h for the proposed encoding against  6.2  h for the recurrent model and  9.6  h for the 3D network, on identical hardware and the same 30-epoch schedule.




The temporal baselines differ in the amount of input information available to them. The recurrent model, the 3D network and the proposed encoding are given exactly the same three time-offset frames, so among those three the comparison isolates how the temporal information is used rather than how much of it is supplied. The single-frame model receives only the current frame of the same sample, replicated across the three channels; that difference in input is what the paper compares. The optical-flow baseline is the exception: it accumulates flow over about 13 consecutive frames and therefore receives more input than the other temporal models and achieves  89.64\pm 0.27 . The non-deep baselines separate into two groups, and accuracy alone does not distinguish them on a  3{:}1  task, which is why Supplementary Table S1 reports balanced accuracy, sensitivity and specificity beside it. Four of the six predict the infected class for a far larger share of samples than the  75\%  prevalence, so their specificities fall to between  0.02  and  23.4\%  and their balanced accuracies to between  49.4  and  55.4\% , at or barely above chance. Three of those four are almost completely degenerate, predicting infected for  98.5  to  99.6\%  of samples; the confluence cut-off is also biased towards the majority label but less extremely, at  84.7\% , which is why it recovers some specificity and has the highest balanced accuracy of the four. Their accuracies sit at or below the majority-class rate of  75.00  for that reason: a classifier that answers with the majority label almost always scores near the majority rate, and below it once it also errs on that majority. The frame-difference and flow logistic regressions are different in kind — balanced accuracies of  78.48  and  72.62  and specificities of  65.45  and  53.63  — so those two do carry class information, and they still reach only  85.00  and  82.11 , below every convolutional model in Table 4 on binary accuracy. These results suggest that the learned representations capture discriminative information not retained by the hand-crafted temporal summaries evaluated here.




Table 4: Comparison against temporal baselines, ordered by binary accuracy within each block. Training time is reported because a purpose-built temporal architecture costs several times more than encoding the same frames into the input channels. Accuracies are percentages; dashes denote outputs these baselines do not produce, and training times are wall-clock hours for one 30-epoch run on one NVIDIA A100. Learned-model values are mean  \pm  SD across five random initializations; the majority-class reference and the non-deep baselines are deterministic given the split and were run once.




Method
	
Binary accuracy	
4-class accuracy	
MAE (h)	
Training time (h)	




Majority class
	
 75.00 	
–	
–	
–	


non-deep baselines	




Confluence — single cut-off
	
 71.39 	
–	
–	
 <0.1 	




Frame differencing — single cut-off
	
 74.06 	
–	
–	
 <0.1 	




Optical flow — single cut-off
	
 74.38 	
–	
–	
 <0.1 	




Confluence — logistic regression
	
 74.90 	
–	
–	
 <0.1 	




Optical flow — logistic regression
	
 
  - rev_ev_3327d8a742dbbd75d6352c09 · wrk_718d211dc8d13861ff7304af · parsed_62c83814a5d9353fccdc2f55 [64000, 72000): 82.11 	
–	
–	
 <0.1 	




Frame differencing — logistic regression
	
 85.00 	
–	
–	
 <0.1 	


learned models	




Single-frame ResNet50
	
 88.38\pm 2.40 	
 59.13\pm 0.67 	
 1.43\pm 0.03 	
 2.1 	




Optical flow (Farnebäck)  \rightarrow  ResNet50
	
 89.64\pm 0.27 	
 57.13\pm 0.20 	
 1.67\pm 0.01 	
 2.0 	




Petkidis et al. 2024 (EfficientNet-B0)
	
 90.64\pm 0.18 	
 55.71\pm 1.49 	
 1.64\pm 0.06 	
 1.8 	




ResNet50 + LSTM
	
 91.20\pm 1.44 	
 64.86\pm 4.44 	
 1.35\pm 0.25 	
 6.2 	




3D CNN (r3d_18)
	
 91.86\pm 0.57 	
 63.57\pm 0.82 	
 1.04\pm 0.04 	
 9.6 	




Temporal pseudo-RGB (this work)
	
 93.26\pm 0.11 	
 66.81\pm 0.56 	
 1.31\pm 0.05 	
 2.0 	






4.3 Well-level statistical analysis and balanced metrics



The unit of analysis is the well and the study contains  36  of them (Section 3.3.7). Each well is scored by the cross-validation fold in which it was held out, so all  36  contribute exactly once and no well is evaluated by a model that saw it in training.




Across the whole time course, the temporal encoding is more accurate than the single-frame model by  +4.23  percentage points (cluster-bootstrap 95% CI  [+2.51,+6.05] ; paired sign-flip permutation  p=3\times 10^{-5} ; Wilcoxon signed-rank  p=3.1\times 10^{-5} ; Table 5), with  31  of  36  wells favoring the temporal model, and the paired difference positive within each of the five seeds at both endpoints. Restricted to the late-phase endpoint — the final eight hours of the time course — the difference is  +23.87  percentage points (95% CI  [+19.16,+28.85] ; sign-flip  p_{\mathrm{MC}}=1.0\times 10^{-5} , the resolution of the reference distribution, none of the  10^{5}  sampled sign assignments being as or more extreme than the observed difference; Wilcoxon  p=2.9\times 10^{-11} ), and every one of the  36  wells favors the temporal model. Figure 3 illustrates, for a single training run on the fixed row split, how the two models separate across the time course in 3-hour bins, with the separation in the final third of the experiment.




Because the 36 wells sit inside only three runs, the tests above are conditional on those runs and cannot determine whether the effect is driven disproportionately by one of them. The observed effect was not confined to a single experimental run: taken run by run, the whole-timeline difference is  +5.33 ,  +4.34  and  +3.04  percentage points, and the late-phase difference is  +29.48 ,  +22.49  and  +19.64  percentage points. The direction is the same in all three runs at both endpoints, and at the late-phase endpoint all 12 wells favor the temporal model within every run. The magnitude varies by about 50% across runs, which is the between-run variability that a well-level test does not itself quantify.




Table 5: Paired comparison of the temporal encoding against the single-frame model, with the well as the unit of analysis. Each well is scored by the cross-validation fold that held it out, so all 36 wells contribute exactly once. Accuracies are percentages, given to three decimals so that they subtract to the difference beside them; the text rounds to two.


Endpoint	
Temporal	
Single-frame	
 \Delta  (pp)	
95% CI (pp)	
p (sign-flip)	
p (Wilcoxon)	


Whole time course	
 91.619 	
 87.385 	
 +4.234 	
 [+2.51,+6.05] 	
 3{\times}10^{-5} 	
 3.05{\times}10^{-5} 	


Last 8 h (late-phase endpoint)	
 99.427 	
 75.556 	
 +23.871 	
 [+19.16,+28.85] 	
 1.0{\times}10^{-5} 	
 2.91{\times}10^{-11} 	




Figure 3: Temporal encoding sustains infected-versus-mock detection across the 48-hour infection timeline. Temporal multi-task model against its single-frame counterpart, in 3-hour bins, from a single representative run on the fixed row split; the corresponding whole-timeline and late-phase values under the leave-one-row-out protocol of the headline comparison are in Table 5.
(A) Infected-versus-mock accuracy: the temporal model (blue) holds above 97% at 40–48 h while the single-frame model (orange, dashed) falls to roughly 75%. Shading marks the early (0–6 h, red) and late (40–48 h, blue) phases.
(B) Four-class condition accuracy over time, shown for context.
(C) Time post-infection MAE over time. The temporal model has the lower error over most of the time course, by the largest absolute margin at 30–37 h. These descriptive temporal-versus-single-frame differences were not tested at the well level.


Balanced binary metrics.




The four conditions comprise three infected and one mock, so the infected-versus-mock task carries a  3{:}1  class ratio and the majority-class rate is  75\% . Reporting accuracy alone would be insufficient, and the balanced metrics show that the advantage is not an artifact of the imbalance (Table 6). Over the whole time course, the temporal model reaches balanced accuracy  88.85\pm 0.25  against  83.06\pm 0.13  for the single-frame model, F1  94.41\pm 0.07  against  91.55\pm 1.71 , AUROC  0.9671\pm 0.0017  against  0.9325\pm 0.0038 , and AUPRC  0.9876\pm 0.0013  against  0.9746\pm 0.0023 . The gain is larger in specificity ( 83.31\pm 0.56  versus  74.42\pm 4.04 ) than in sensitivity ( 94.40\pm 0.13  versus  91.70\pm 4.23 ): the single-frame model’s errors are predominantly mock fields called infected, which is the failure mode the temporal input is intended to remove.




The single-frame arm’s one-sided rates are also the least reproducible numbers in the study, and the pattern of that instability is informative. In the late phase its sensitivity and specificity vary across seeds with standard deviations of  23.6  and  24.1  percentage points, while its balanced accuracy varies by  0.44  and its AUROC by  0.0009 . A model whose separability is stable but whose two one-sided rates trade against each other is one that lands on a different decision threshold at each initialization rather than one that has learned something different. For the single-frame model, therefore, balanced accuracy and AUROC provide the more stable late-phase summary measures, whereas sensitivity or specificity considered individually is highly seed-dependent in this setting. The temporal model shows nothing comparable: every one of its late-phase metrics sits within  0.5  percentage points across seeds.




Table 6: Balanced binary metrics for the infected-versus-mock readout, computed on the pooled out-of-fold predictions across all 36 wells, separately for each of the five seeds. The positive class is infected, and the class ratio is 3:1. Values are mean  \pm  SD across five random initializations.


Metric	
Temporal pseudo-RGB	
Single-frame	


Balanced accuracy	
 88.85\pm 0.25 	
 83.06\pm 0.13 	


Sensitivity	
 94.40\pm 0.13 	
 91.70\pm 4.23 	


Specificity	
 83.31\pm 0.56 	
 74.42\pm 4.04 	


Precision	
 94.42\pm 0.17 	
 91.52\pm 0.92 	


F1	
 94.41\pm 0.07 	
 91.55\pm 1.71 	


AUROC (0–1)	
 0.9671\pm 0.0017 	
 0.9325\pm 0.0038 	


AUPRC (0–1)	
 0.9876\pm 0.0013 	
 0.9746\pm 0.0023 	






4.4 Performance across network backbones



The encoding requires no architectural modification for backbones that accept a three-channel input. Across three convolutional architectures the gain is consistent:  +4.88  percentage points for ResNet50,  +2.94  for EfficientNet-B0 and  +3.21  for ConvNeXt-Tiny (Table 7).




In contrast, ViT-B/16 showed no improvement with temporal encoding. Its temporal arm reaches  88.40\pm 2.26  against  88.74\pm 0.10  for its single-frame arm, a difference of  -0.34  percentage points, and it is the least stable configuration in the study — its standard deviation across seeds is more than 20 times that of the corresponding single-frame arm. Under the present protocol the observed advantage is therefore confined to the three convolutional backbones tested. This comparison does not isolate an architectural cause: the size of the seed-to-seed spread points at optimization rather than representation, and the transformer arm also differs from its pretraining regime in input resolution and hence in the number of patches, which this study do
  - rev_ev_29b9be43ca13f4e67e83dfb4 · wrk_718d211dc8d13861ff7304af · parsed_62c83814a5d9353fccdc2f55 [72000, 80000): es not disentangle.




Table 7: The temporal encoding applied to four ImageNet-pretrained backbones, each trained under the same protocol with and without the encoding. Accuracies are percentages. Values are mean  \pm  SD across five random initializations.


Backbone	
Temporal	
Single-frame	
 \Delta  (pp)	


ResNet50	
 93.26\pm 0.11 	
 88.38\pm 2.40 	
 +4.88 	


EfficientNet-B0	
 92.24\pm 0.38 	
 89.30\pm 0.17 	
 +2.94 	


ConvNeXt-Tiny	
 92.18\pm 0.26 	
 88.97\pm 2.23 	
 +3.21 	


ViT-B/16	
 88.40\pm 2.26 	
 88.74\pm 0.10 	
 -0.34 	






4.5 Positional and normalization controls



Plate-position effects, such as edge evaporation, thermal or stage gradients and illumination non-uniformity, could in principle be confounded with infection, since every plate used the same condition-to-column layout. Within each well, where condition, run and fold are fixed and only physical position varies, we found no detectable edge-to-interior accuracy difference. The paired edge-minus-interior difference is  +0.02  percentage points over the whole time course for the temporal model (95% CI  [-0.74,+0.75] ) and  -0.08  for the single-frame model (CI  [-0.67,+0.49] ); in the late phase it is  -0.09  (CI  [-0.31,+0.12] ) and  -0.04  (CI  [-0.18,+0.10] ). Restricted to the nine mock wells, where no infection signal exists and any positional structure must be positional, the difference is  -1.20  percentage points with a wider interval (CI  [-3.38,+0.83] ) that also contains zero. Every interval in this set straddles zero, and the widest of them,  \pm 3.4  percentage points, is the resolution this design supports.




Normalization sensitivity.




Per-frame min–max normalization is sensitive to single-frame artifacts. We therefore evaluated the sensitivity of the result to the normalization procedure. Both models were retrained from scratch under 1st–99th percentile normalization, which bounds the influence of single-pixel extrema (Table 8). The temporal advantage is present under both pipelines:  +5.66  percentage points under the percentile variant and  +4.88  under the reported pipeline. We retain per-frame min–max as the reported pipeline, since it is the convention in this literature and the comparison shows the conclusion does not rest on the choice.




Table 8: Sensitivity of the temporal advantage to the intensity normalization. Both models were retrained from scratch under each pipeline, because re-evaluating existing models on renormalized images would measure robustness to an inference-time shift rather than the consequence of the normalization choice. Accuracies are percentages. Values are mean  \pm  SD across five random initializations.




Normalization
	
Temporal	
Single-frame	
 \Delta  (pp)	




Per-frame min–max (reported pipeline)
	
 93.26\pm 0.11 	
 88.38\pm 2.40 	
 +4.88 	




1st–99th percentile
	
 93.59\pm 0.28 	
 87.93\pm 2.48 	
 +5.66 	






4.6 Cross-validated performance by fold, dose and phase



Because the study contains only three plates and one row of each is held out, a single split leaves the result dependent on which row that is. Repeating the protocol as leave-one-row-out cross-validation removes that dependence: each fold holds out one row across all three plates, every well is held out exactly once, and the train/test proportion is constant (Table 9). The temporal model reaches  87.69\pm 0.35 ,  93.89\pm 0.12  and  93.26\pm 0.11  on folds A, B and C, against  84.81\pm 2.06 ,  88.92\pm 3.00  and  88.38\pm 2.40  for the single-frame model. The advantage is present in every fold, ranging from  +2.88  to  +4.97  percentage points. Averaging each well’s accuracy over the five seeds and then over the 36 out-of-fold wells gives  91.62  against  87.38 ; this is the quantity the paired tests of Table 5 are computed on, and it is the figure quoted in the abstract.




Two observations are relevant to the interpretation of these results. Absolute accuracy varies more across folds than across seeds — the temporal model spans  87.7  to  93.9  depending on which row is held out, against a seed-to-seed spread of about  0.4  percentage points within a fold — so the choice of split, not optimization noise, is the dominant source of uncertainty in a single-split estimate. And the single-frame model is the more variable of the two arms in every fold, by roughly an order of magnitude.




Table 9: Leave-one-row-out cross-validation. Each fold holds out one row across all three plates, so every well is held out exactly once and the train/test proportion is constant. Accuracies are percentages; the pooled row is given to three decimals so that it subtracts to the difference beside it, and the text rounds to two. Values are mean  \pm  SD across five random initializations.


Fold	
Temporal	
Single-frame	
 \Delta  (pp)	


Fold A	
 87.69\pm 0.35 	
 84.81\pm 2.06 	
 +2.88 	


Fold B	
 93.89\pm 0.12 	
 88.92\pm 3.00 	
 +4.97 	


Fold C	
 93.26\pm 0.11 	
 88.38\pm 2.40 	
 +4.88 	


Pooled out-of-fold	
 91.619 	
 87.385 	
 +4.234 	




Reliability by dose and by phase.




The same 36 out-of-fold wells allow detectability to be read against the two experimentally relevant variables for screening applications: the multiplicity of infection and the point in the time course (Table 10; the binned time course of both models is shown in Figure 3, and per-condition AUROC in 3-hour bins in Figure S9). Each cell of Table 10 summarizes nine wells — three technical replicates on each of three plates — and the bracketed ranges are included to show between-well variability rather than the condition means alone. These are descriptive summaries: the paired tests of Table 5 are computed over all 36 wells together, and no within-condition significance testing was performed, because each condition comprises only nine wells nested within three runs.




Over the whole time course, the temporal model is the more accurate of the two at every condition. The late phase separates them sharply, and it does so unevenly across conditions. On the three infected conditions the single-frame model still reaches roughly  80  in the final eight hours while the temporal model reaches  99.4  or above; on Mock it falls to  59.8 , with its worst well at  30.8 , against  98.5  for the temporal model. The late-phase failure is therefore concentrated on the condition that carries no infection signal at all, which is the well-level counterpart of the specificity gap in Table 6 and of the upward drift of the single-frame model’s Mock confidence trajectory (Figure S1). An endpoint plaque assay of the culture supernatants was positive in all three infected conditions and negative in mock (Figure S7), confirming that the infections were productive.




The bands also locate the instability that motivates our treatment of the low-multiplicity results. Over the whole time course, MOI 0.1 has the widest spread of the three infected conditions,  74.1  to  100.0  across nine wells. That spread persists at this level of replication rather than narrowing, and the low-multiplicity results are reported as exploratory for that reason (Section 5.4). Every well is listed individually in Supplementary Table S2.




As an additional within-study robustness check across experimental runs, we held out one entire run at a time, so that the model was evaluated on a plate not represented in training. Under these folds the temporal encoding is more accurate than the single-frame model by  +5.8  percentage points over the whole time course and by  +28.5  points at the late-phase endpoint, with 35 of 36 and all 36 wells favoring it respectively, and the same direction in each of the three folds (Table 11).




Table 10: Detection reliability by infection condition and by phase of the time course. Each cell is the mean over that condition’s nine wells of the well’s accuracy, with the range across those nine wells in brackets.


	
	
Whole time course	
Late phase 40–48 h	


Condition	
Wells	


Temporal
	


Single-frame
	

  - rev_ev_8b8a5947d221eabef6c587a9 · wrk_08a9595da0a3f5777f774604 · abs_a6596ac249a82cb946ebbd1f [0, 1362): Ensembles of ImageNet-pretrained convolutional networks and Vision Transformers are a common way to improve multi-label chest X-ray classification. We ask whether such an ensemble is still worth its cost when a model pretrained on chest radiographs is available. On the official patient-disjoint split of NIH ChestX-ray14 (25,596 test images, 2,797 patients), we train five ImageNet-pretrained backbones and the EVA-X-S foundation model with validation-only model selection, compare five fusion rules, and estimate every difference with a patient-level paired bootstrap. EVA-X-S alone reached a test macro-AUROC of 0.828; the five-model ensemble reached 0.814 (difference -0.0136, 95% CI -0.0178 to -0.0098) at about 7.8 times the summed backbone latency and ten times the parameters. Averaging the five ImageNet models with EVA-X-S changed AUROC by -0.0056 (-0.0095 to -0.0021). With all five ImageNet backbones trained with the EVA-X-S recipe, their ensemble scored 0.817, still -0.0109 (-0.0142 to -0.0076) below EVA-X-S, and across three seeds EVA-X-S varied by at most 0.001 AUROC. Under the ImageNet models' recipe, however, EVA-X-S fell to 0.798. Our full-stacking configuration never outperformed calibrated averaging. In this setting, the tested ImageNet ensembles did not improve on a single chest X-ray foundation model fine-tuned with its own recipe.

### NP-2 · 比较证据不足，尚不能作出新颖性判断

针对地理空间影像特点采用数据集增强方法，以改善土地利用分类器在未见影像上的泛化表现。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有卡片对两项特征均未形成足以裁定新颖性的完整证据。F1方面，一篇文献确认以 CycleGAN 生成跨域样本并扩充分类训练数据，但未确认该增强是否针对地理空间影像特点设计；其余文献对增强机制的判断为未知，不能据此认定存在或不存在该特征。F2方面，若干文献报告跨区域、跨数据集或跨传感器评估，但现有判断未核实测试影像数据集是否未参与训练；跨域评估本身不足以证明满足这一严格条件。现有材料也未显示同一篇文献披露了两项特征的完整组合，因此无法据此作出点级新颖性裁定。  
**置信度：** 0.94  
**报告摘要：** 已有遥感土地覆盖研究采用尺度感知域适应、领域对抗训练或 CycleGAN 跨域生成等方法，并在跨区域或跨数据集设置中考察分类表现。例如，Scale Aware Adaptation for Land-Cover Classification in Remote Sensing Imagery 以尺度判别器和尺度注意力处理域差异；A Cycle GAN Approach for Heterogeneous Domain Adaptation in Land Use Classification 则将生成的跨域样本及标签用于分类器训练。它们与本查新点在泛化目标上相关，但现有材料未能确认所述增强是否专为地理空间影像特点设计，也未充分核实测试影像数据集是否完全未参与训练。两项特征的完整组合尚无充分证据可供判断，故目前不能作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_c5472c60e15c4d4bc25fc7cf：已读材料包括摘要及论文部分正文，足以确认该文提出尺度感知的对抗域适应框架，并在 Potsdam、Vaihingen、DeepGlobe 等跨数据集分割任务上报告评估结果。正文还明确比较了图像重采样和数据增强作为尺度失配处理基线，但当前已读片段未说明其采用了适用于地理空间影像的数据集增强机制；已读实验可确认跨数据集测试，但未完整核实各项测试数据与训练数据的具体隔离安排。
F1：正文确认该文的核心机制是特征与尺度判别器、尺度注意力及跨域对抗适配；虽提及将数据增强作为尺度失配基线比较，但已读片段没有交代该增强方法的具体机制或其地理空间适配条件，因此不足以判断是否披露所述特征。
F2：作者报告在 Potsdam↔Vaihingen 和 DeepGlobe↔Vaihingen 等跨数据集任务上评估分割表现，且问题设定说明模型从源域适配到仅有影像的目标域；这确认了跨数据集泛化评估的一部分机制，但已读片段未完整核实所有测试影像与训练影像的具体不重叠关系。 (cards: card_21f7be2345c9a3234fe033cb)
  - wrk_0bfcdab388b58b9b1847b539：已读材料足以比较该文的领域适应机制及跨区域测试设置：作者采用 DANN 对源域与目标域特征进行对抗式对齐，并报告在不同区域间训练、测试的分类结果。已读部分未显示该文采用数据集增强；但这不足以推断全文不存在此类方法。
F1：已读方法部分说明该文以特征提取器、标签预测器和域分类器进行对抗训练，缩小源域与目标域的特征差异；这确认的是领域适应机制，而非数据集增强。现有材料不足以判断全文是否另有增强方法，故不能据此认定不符。
F2：实验设置明确说明标准分类器分别在单一区域训练、在其他区域测试；DANN 则按源—目标区域组合训练，并在非源区域测试，直接确认了跨区域、训练未覆盖区域上的分类评估。材料未明确这些区域是否构成独立影像数据集，因此这一更严格的数据集独立性条件仍未确认。 (cards: card_bf6607e673a58bb87f431d64)
  - wrk_f69a755ffe0e790363c3fb2e：已读摘要及正文片段可确认该文作者提出并采用 CycleGAN 异构域适应方法，加入分类损失与度量对齐损失，并在 Google Earth 来源的 NWPU-RESISC45 与 Sentinel-2 来源的 EuroSAT 上进行土地利用分类实验；正文还说明生成跨域图像并将其用于最终分类器训练。已读实验材料报告 EuroSAT 上的分类准确率，但未确认其是否在训练未涉及的独立影像数据集上评估泛化。
F1：正文说明作者以 CycleGAN 在源域与目标域间生成转换图像，并将源图像转换到目标域后连同标签加入最终分类器训练数据，确认了跨域生成样本用于扩充训练数据这一部分机制；但未确认其是否属于针对地理空间影像特点设计的数据集增强方法，故仅为部分披露。
F2：已读实验片段报告在 EuroSAT 上的分类准确率，并描述 NWPU-RESISC45 与 EuroSAT 的数据来源及域适应设置；但未说明评估所用影像数据集完全未参与训练，无法确认该特征。 (cards: card_9558c6eee023fe42666e2abc)
  - wrk_bd10a1d04669ff9147d8ef9d：已读摘要可用于有限比较：确认该文提出 Land-MoE，以低秩 Token 专家和频域滤波处理多光谱土地覆盖分类中的光谱偏移，并报告跨传感器、跨地理条件实验。摘要未说明采用地理空间数据集增强，也未明确评估数据是否为未参与训练的影像数据集；因此相关机制和评估条件仍需正文核实。
F1：摘要确认该文作者提出的 Land-MoE 由低秩 Token 专家和频率感知滤波器构成，但未提及数据集增强机制，故无法确认是否采用适合地理空间数据的增强方法。
F2：摘要报告跨传感器、跨地理条件的实验，但未说明测试影像数据集是否未参与训练；因此虽确认存在跨域评估，仍无法确认其满足未见训练影像数据集这一条件。 (cards: card_5d45409bd8fd83e23932a3f2)

**原文核验证据：**
  - rev_ev_60e719135cb20d8ebeee0680 · wrk_c5472c60e15c4d4bc25fc7cf · parsed_aa6cbb2f2f9d050b128448f6 [0, 8000): 
Scale Aware Adaptation for Land-Cover Classification

in Remote Sensing Imagery



Xueqing Deng

Affiliation: EECS, UC Merced {xdeng7, ytian8, snewsam}@ucmerced.edu

  
Yi Zhu
††thanks: Work was done prior to joining Amazon.
Affiliation: Amazon Web Services {yzaws}@amazon.com

  
Yuxin Tian

Affiliation: EECS, UC Merced {xdeng7, ytian8, snewsam}@ucmerced.edu

  
Shawn Newsam

Affiliation: EECS, UC Merced {xdeng7, ytian8, snewsam}@ucmerced.edu



Abstract

    
Land-cover classification using remote sensing imagery is an important Earth observation task. Recently, land cover classification has benefited from the development of fully connected neural networks for semantic segmentation. The benchmark datasets available for training deep segmentation models in remote sensing imagery tend to be small, however, often consisting of only a handful of images from a single location with a single scale. This limits the models’ ability to generalize to other datasets. Domain adaptation has been proposed to improve the models’ generalization but we find these approaches are not effective for dealing with the scale variation commonly found between remote sensing image collections. We therefore propose a scale aware adversarial learning framework to perform joint cross-location and cross-scale land-cover classification. The framework has a dual discriminator architecture with a standard feature discriminator as well as a novel scale discriminator. We also introduce a scale attention module which produces scale-enhanced features. Experimental results show that the proposed framework outperforms state-of-the-art domain adaptation methods by a large margin. The open-sourced codes are available on Github: https://github.com/xdeng7/scale-aware_da.

  










1 Introduction



High-resolution remote sensing imagery is becoming increasingly available due to the number and revisit rate of traditional satellite and airborne image capture platforms as well as the advent of newer platforms like drones. This imagery provides convenient and large-scale coverage and so is being applied to a number of societally important problems such as land cover segmentation [29], traffic monitoring [34], urban planning [5], vehicle detection [11], building extraction [51], geolocolization[42] etc. While remote sensing (RS) image analysis has benefited from advances in deep learning in the computer vision community, there often remains unique challenges that limit the straightforward application of standard approaches to the RS case.



 Refer to caption 
Figure 1: Object sizes vary both within and between ground-level image datasets such as in the driving scenes at the top. Segmentation models trained on one dataset are already scale-invariant and so standard domain adaptation techniques are not designed to explicitly account for scale variation. In contrast, object sizes usually do not vary within RS image datasets since all the images have the same ground sample distance (GSD). We propose a novel framework that explicitly accounts for scale when adapting between RS image datasets with different scales such as at the bottom.


Another issue that limits the performance of automated RS image analysis, particularly deep learning approaches, is that the availability of the annotated ground truth data needed for training has not kept pace with the imagery (or its diversity). As an example, current semantic segmentation datasets for land cover classification, which are very labor intensive to produce, contain limited labeled samples from only a few locations. The ISPRS Vaihingen dataset [1] contains just  33  labeled tiles with 6 semantic classes. The recent SkyScapes [4] dataset has more classes with 30 but still contains only  16  images. DeepGlobe [15] is the largest collection, containing  1146  images with 7 classes. Deep learning models trained on these (relatively) small datasets have difficulty generalizing to other image sets, i.e. large-scale WorldView imagery. They suffer from the so-called domain shift problem [12, 43]. One of the great benefits of using RS imagery is its fast revisit time and large coverage for Earth observation. However, this scalability is limited by domain shift problems.




Domain shift in RS imagery can happen along a number of dimensions including differences in sensor, spectra, resolution, etc. which have been widely explored [7, 47, 8]. There has been much less work, somewhat surprisingly, on the cross-location domain shift problem in which a model trained on one location that has ground truth data, the source location, is applied to another location without ground truth data, the target location. The work that has been done simply applies standard domain adaptation techniques [7, 50, 16]. However, none of this work explicitly considers the important notion of scale which we believe is often integral to the cross-location problem especially for tasks where there is limited training data like semantic segmentation in RS imagery. We therefore propose a novel scale adaptive framework for improved cross-location domain adaptation. The framework is adversarial and includes separate feature and scale discriminators as well as a scale attention module.




Domain shift caused by location also exists in other datasets such as road scene imagery. However, we found that scale is more important for overhead (RS) than (most) ground-level imagery. A simple visual investigation illustrates why scale is more important. Fig. 1 contains a pair of images from different driving scene datasets and a pair of images from different RS image datasets. (The ground truth segmentation masks are overlaid on the images.) The objects in the road scenes vary in size both within a dataset (even within an image) as well as between datasets. A deep learning model trained on one dataset learns scale-invariant features so is better able to generalize to the other dataset.
However, in the RS imagery, due to the planar nature of the scene and the nadir viewpoint, the size of the objects does not vary (much) within a dataset if all the images have the same resolution or ground sample distance (the physical size of a pixel on the ground typically indicated in meters or similar) which is usually the case. The RS imagery in the source domain in Fig. 1 has a GSD of 9cm so all the cars measure around  17\times 22  pixels assuming  1.5\times 2  meter cars. The GSD of the target domain is just 5cm so all the cars are proportionally larger and measure around  30\times 40  pixels. A model trained on one dataset will not learn the scale-invariant features needed to label the differently sized cars in the other dataset. Data augmentation during training through random scaling is not an effective solution. Additional examples of showing that scale is more important for RS than regular imagery can be found in the supplementary material.




We therefore develop a novel domain adaptation framework that explicitly accounts for scale changes in order to improve generalization in cross-location semantic segmentation for RS imagery.
The proposed framework contains dual adversarial discriminators including a standard feature discriminator and a novel scale discriminator as well as a scale attention module. There are separate discriminators for feature and scale adaptation between the source and target domains. The scale attention module selectively weights concatenated multi-scale features to obtain scale-enhanced features.
Our novel contributions include:


• 

We establish and demonstrate that explicitly accounting for scale variation is integral to RS image domain adaptation yet no existing work does this. We propose an innovative scale adaptive framework for cross-location semantic segmentation which includes a novel scale discriminator and a scale attention module to facilitate training. We demonstrate that scale-aware adaptation results in significant performance gains.




• 

We show our proposed appr
  - rev_ev_e56b2f39f915a1ebdb6e2600 · wrk_c5472c60e15c4d4bc25fc7cf · parsed_aa6cbb2f2f9d050b128448f6 [8000, 16000): oach outperforms state-of-the-art domain adaptation methods on several cross-dataset segmentation tasks such as Potsdam  \leftrightarrow  Vaihingen and DeepGlobe  \leftrightarrow  Vaihingen.










2 Related Work



Semantic segmentation
There is a large body of literature on semantic segmentation[9, 10, 20, 56]. Here, we review only the most related work in terms of handling scale [54, 19, 31, 26]. Fully Convolutional Network (FCN) based methods [33] have made great progress in semantic segmentation. To capture multi-scale information, DeepLab networks [9], PSPNet [54] and CaseNet [26] develop mechanisms to integrate multi-scale features. Benefiting from the above exploration on regular images, a number of works [32, 37, 3, 55, 18, 17] have applied the techniques to pixel-wise land-cover classification in RS imagery. These methods focus on multi-scale analysis but not explicitly on scale adaptation as proposed in this paper.




Domain adaptation
Numerous domain adaptation methods have been developed to improve image classification by aligning the feature distributions between the source and the target domains [45, 22, 39, 2]. Domain adaptation for segmentation has recently started to receive more attention due to the expense of performing pixel-wise annotation. Many approaches have been proposed for road scene segmentation [43, 13, 23, 24, 44, 48, 27, 58, 14]. Since scale is much less significant for road scene images, these studies focus mainly on adapting texture, appearance, etc. There has been some work on using Generative Adversarial Networks (GAN) for domain adaptation in RS image segmentation [6, 50]. However, these approaches just apply standard computer vision methods without considering challenges specific to RS imagery. We instead propose a framework that addresses the importance of scale when adapting between domains.




Attention
Attention was originally proposed to exploit long-range dependencies in machine translation [46]. It has since been adopted in a number of computer vision tasks [53, 49, 52, 57]. Self-attention has been used as a non-local operation to learn positional relations in video classification [49], to learn a better image generator [52], as well as to learn both channel and spatial attention for scene segmentation [21] and land cover segmentation [38]. In order to augment the extraction of multi-scale information, we propose a scale attention module (channel attention) which improves the scale adaptation.






3 Problem Formulation



We formulate our problem as cross-scale and cross-location domain adaptation for semantic segmentation in RS imagery (pixel-wise land-cover classification). We assume the domain shift is caused by different scales and locations between the source and target datasets. We recognize, though, that different locations do not necessarily have different scales. Our framework is unified in that it can deal with domain shift caused by scale or by location or by both.




We denote the different locations as  \mathcal{S}  and  \mathcal{T}  and the different scales as  \theta  and  \sigma . We denote an image  {x}  from source location  \mathcal{S}  with scale  \theta  as  {x}_{\mathcal{S}^{\theta}}\in{X\{location=\mathcal{S},scale=\theta\}}  and its label as  {y}_{\mathcal{S}^{\theta}}\in   {{{Y\{location=\mathcal{S},scale=\theta\}}}} .  X  and  Y  represent all the images and labels in one domain. Our goal is to adapt, in an unsupervised manner, a segmentation model  \mathcal{G}  trained using images  {X}_{\mathcal{S}^{\theta}}  and labels  {Y}_{\mathcal{S}^{\theta}}  from source domain  \mathcal{S}^{\theta}  to perform segmentation in target domain  \mathcal{T}^{\sigma}  which has only images  {X}_{\mathcal{T}^{\sigma}}  to produce predicted segmentation masks  \hat{{Y}_{\mathcal{T}^{\sigma}}} .






4 Methods



In this section, we describe our scale aware domain adaptation framework. We first revisit conventional domain adaptation methods which only have feature discriminators. We then describe our new scale discriminator for addressing the scale variation between domains. Finally, we describe our scale attention module for obtaining scale-enhanced features for improved segmentation.



 Refer to caption 
Figure 2: Our proposed scale aware adaptation framework which contains two adversarial learning components, one for feature adaptation and another for scale adaptation. We use DeepLabV3+ as our segmentation network. ASPP is an Atrous Spatial Pyramid Pooling module. We also propose a scale attention module (SAM) to produce scale-enhanced features. See the text for more details.


4.1 Domain Adaptation Revisited



Recent domain adaptation methods for semantic segmentation are adversarially based [43, 23]. An image from either the source or target domain is input to the segmentation network. The resulting feature maps or segmentation predictions are then fed to a discriminator which tries to determine the domain of the input. The goal of the segmentation network now is to not only produce an accurate segmentation of the source domain image (for which we have labels) but to also fool the discriminator. This forces the internal representations of the model to align between domains so it can better exploit its supervised training in the source domain when it is applied to the target domain.




The segmentation network is now updated using two losses, the segmentation loss when the input is from the source domain and the adversarial loss when the input is from the target domain. Given any segmentation network  \mathcal{G}  (e.g., [54, 10]), source image  {x}_{\mathcal{S}^{\theta}}  will result in prediction  {p}_{\mathcal{S}^{\theta}}=\mathcal{G}({x}_{\mathcal{S}^{\theta}})  and target image  {x}_{\mathcal{T}^{\sigma}}  will result in prediction  {p}_{\mathcal{T}^{\sigma}}=\mathcal{G}({x}_{\mathcal{T}^{\sigma}}) . Note that we choose to use the low-dimensional softmax output predictions instead of the feature maps following [43] since they contain rich spatial information shared between locations which makes it easier for the network to adapt. When the input is from the source domain, the multi-class cross-entropy segmentation loss




	
 \mathcal{L}_{seg}({x}_{\mathcal{S}^{\theta}})=-{y}_{\mathcal{S}^{\theta}}\log({p}_{\mathcal{S}^{\theta}}), 	
	
(1)	


is computed where  {y}_{\mathcal{S}^{\theta}}  is the annotated label.
A segmentation loss cannot be computed for a target image since its label is not available. So, in order to adapt the segmentation network to the target domain, a feature discriminator  \mathcal{D}_{feat}  is added and an adversarial loss is calculated




	
 \mathcal{L}_{adv\_feat}({x}_{\mathcal{T}^{\sigma}})=-\log{(\mathcal{D}_{feat}({p}_{\mathcal{T}^{\sigma}})}). 	
	
(2)	


This is a binary cross-entropy loss, designed to fool the discriminator by forcing the space of target predictions  {p}_{\mathcal{T}^{\sigma}}  to match the space of source predictions  {p}_{\mathcal{S}^{\theta}} . At this point, the overall objective for updating the segmentation network is a combination of  \mathcal{L}_{seg}  and  \mathcal{L}_{adv\_feat} 




	
 \mathcal{L}({x}_{\mathcal{S}^{\theta}},{x}_{\mathcal{T}^{\sigma}})=\mathcal{L}_{seg}+\lambda_{f}\mathcal{L}_{adv\_feat}, 	
	
(3)	


where  \lambda_{f}  is the weight of the adversarial loss.




The feature discriminator  \mathcal{D}_{feat}  is updated using its own adversarial loss




	
 \begin{split}\mathcal{L}_{\mathcal{D}_{feat}}({p})=-{(1-z)}\log(\mathcal{D}_{feat}(p))+z\log(\mathcal{D}_{feat}(p))\end{split} 	
	
(4)	


where  z=0  if the output prediction map  p  is from the target location  \mathcal{T} , and  z=1  if it is from the source location  \mathcal{S} . The segmentation network and the feature discriminator are optimized in an alternating manner. When one is being updated, the other is frozen.






4.2 Scale Discriminator



The standard domain adaption framework above achieves decent results for cross-location segmenta
  - rev_ev_05b0118cc5c5273e58eb97cc · wrk_c5472c60e15c4d4bc25fc7cf · parsed_aa6cbb2f2f9d050b128448f6 [16000, 24000): tion when the
source and target domain have similar scale, i.e.,  {x}_{\mathcal{S}^{\theta}}  and  {x}_{\mathcal{T}^{\theta}} . However, it does not do well when the scale varies, i.e.,  {x}_{\mathcal{S}^{\theta}}  and  {x}_{\mathcal{T}^{\sigma}} . When the scale of target dataset is different from the source, the performance of a model trained with just a feature discriminator decreases by  20\%  in the RS case (details in the supplementary material).




We therefore propose a dual discriminator network which includes the standard feature discriminator as well as a new scale discriminator. We split the adaptation task into two sub-tasks, one that focuses on (cross-location) feature adaptation and another that focuses on scale adaptation. The scale discriminator has the same network structure as the feature discriminator. The framework is shown in Fig.  2.




We now have three kinds of input images instead of two. Besides the source  {x}_{\mathcal{S}^{\theta}}  and target  {x}_{\mathcal{T}^{\sigma}}  images, we derive a resized version of the target image  {x}_{\mathcal{T}^{\theta}}  via bilinear interpolation whose scale matches that of the source. These three types of inputs allow us to create two adversarial flows, one that considers images from the same location but different scales, and another that considers images with the same scale but from different locations. The key to our framework is the new, matched scale image  {x}_{\mathcal{T}^{\theta}} . It allows our network to focus on adapting features between the source and target locations without also having to adapt for scale.




The feature discriminator  \mathcal{D}_{feat}  is now updated using images with the same scale but from different locations using the adversarial loss




	
 \begin{split}\mathcal{L}_{\mathcal{D}_{feat}}({p_{\theta}})=-{(1-z)}\log(\mathcal{D}_{feat}(p_{\theta}))+z\log(\mathcal{D}_{feat}(p_{\theta})).\end{split} 	
	
(5)	


Note that the difference between (4) and (5) is that the output prediction  p  in (5) has the same scale  \theta  no matter whether it is from the source or target location.




The scale discriminator  \mathcal{D}_{scale}  is updated using images from the same location but with different scales using the adversarial loss




	
 \begin{split}\mathcal{L}_{\mathcal{D}_{scale}}({p}_{\mathcal{T}})=-{(1-z)}\log(\mathcal{D}_{scale}({p}_{\mathcal{T}})+z\log(\mathcal{D}_{scale}({p}_{\mathcal{T}})),\end{split} 	
	
(6)	


where  z=0  if  p_{\mathcal{T}}  is has the target scale  \sigma , and  z=1  if it has the source scale  \theta .




We now turn to the update of the segmentation network. Similar to (2), a feature adversarial loss is calculated using the feature discriminator to adapt the segmentation network to the target features




	
 \mathcal{L}_{adv\_feat}({x}_{\mathcal{T}^{\theta}})=-\log{(\mathcal{D}_{feat}({p}_{\mathcal{T}^{\theta}})}). 	
	
(7)	


In order to adapt the segmentation network to the target scale, a scale adversarial loss is computed as




	
 \displaystyle\mathcal{L}_{adv\_scale}({x}_{\mathcal{T}^{\sigma}})=-\log(\mathcal{D}_{scale}({p}_{\mathcal{T}^{\sigma}}). 	
	
(8)	


The overall objective for updating the segmentation network is the sum of the three losses,




	
 \mathcal{L}({x}_{\mathcal{S}^{\theta}},{x}_{\mathcal{T}^{\sigma}})=\mathcal{L}_{seg}+\lambda_{f}\mathcal{L}_{adv\_feat}+\lambda_{s}\mathcal{L}_{adv\_scale}. 	
	
(9)	


Here,  \lambda_{s}  and  \lambda_{f}  are the hyperparameters for loss weights.




Figure 3: Proposed scale attention module (SAM). The input is feature maps from the segmentation network. The output is scale-enhanced features. MatMul: matrix multiplication.


Table 1: Comparing our approach which incorporates scale adaptation to resampling the target imagery with and without standard domain adaptation. Underline indicates the test set is resampled to match the training set. mIoU: higher is better.





Method
	
Training set	
GSD	
Test set	
GSD	
mIoU	






No domain adaptation
	
Potsdam	
5cm	
Vaihingen	
9cm	
32.62	




No domain adaptation
	
5cm	
5cm	
30.85	




No domain adaptation
	
9cm	
9cm	
31.74	




Standard domain adaptation
	
5cm	
9cm	
40.74	




Standard domain adaptation
	
5cm	
5cm	
41.77	




Standard domain adaptation
	
9cm	
9cm	
43.09	




Our approach
	
5cm	
9cm	
47.66	







4.3 Scale Attention Module



The ASPP module in the DeepLab networks has demonstrated its effectiveness at handling multi-scale information for semantic segmentation. However, the input to the ASPP module is the low resolution feature maps which do not contain rich spatial information. We therefore adopt a self-attention mechanism to learn scale-enhanced feature maps for improved domain adaptation.




We develop a scale attention module (SAM) to re-weight the multi-scale concatenated features as shown in Fig. 3. The input to our SAM consists of five feature maps extracted from different layers of an encoder network composed of a DeepLabV3+ model with a ResNet101 backbone. These feature maps are the outputs of each residual group and the final ASPP module. Adaptive pooling is used to transform the maps to the same spatial dimension. They are then concatenated into a single multi-scale feature map for performing self-attention.




The concatenated feature map  {f}\in\mathbb{R}^{H\times W\times C} , where  H,W,C  denote the height, width and number of channels, is first reshaped to  \mathbb{R}^{N\times C} , where  N=H\times W . The scale attention  \mathcal{A}({f})  is then computed as




	
 \mathcal{A}({f})=\text{softmax}(\alpha({f})^{T}\beta({f})). 	
	
(10)	


Here,  \alpha  and  \beta  are two  1\times 1  convolutional layers and  T  indicates the transpose operation. The scale attention measures the impact of each channel based on various scales on all the other channels.




The final re-weighted feature map  \mathcal{O}({f})  is computed using the scale-based attention weights through




	
 \mathcal{O}({f})=\mathcal{A}({f})\gamma({f}), 	
	
(11)	


where  \gamma  is another  1\times 1  convolutional layer to transform the input. Finally, we reshape  \mathcal{O}({f})  back to the original dimension  \mathbb{R}^{H\times W\times C}  and feed it to the segmentation head for the final prediction. Note that we do not use the residual connection in our self-attention module since we only want the scale enhanced feature map.




We emphasize that our proposed SAM computes reweighted features along channels from different scales. The difference between the se-layer in Squeeze-and-Excitation Networks [25] and channel attention [21] is that the former uses only single-scale features while channel attention uses residuals to keep the original features. The goal of SAM is to enhance the features to include different scales in order to help the adversarial training when the scale discriminator is added.








5 Experiments



5.1 Datasets



We evaluate our methods on three semantic segmentation datasets, two from the ISPRS 2D Semantic Labeling Challenge [1] and a third from the DeepGlobe land cover classification challenge [15].




ISPRS 2D Semantic Labeling Challenge This challenge includes two datasets, Vaihingen and Potsdam, both labeled with six classes: impervious surface, building, low vegetation, tree, car and clutter/background. The Vaihingen set contains 33 image tiles with size 2494  \times  2064, of which 16 are fully annotated with class labels. The spatial resolution is 9 cm. We select five images for validation (IDs: 11, 15, 28, 30 and 34) and the remaining 11 for training, following [36, 41].
The Potsdam set contains 38 tiles with size 6000 \times 6000, of which 24 are annotated. The spatial resolution is 5cm. We select seven images for validation (IDs: 2_11, 2_12, 4_10, 5_11, 6_7, 7_8 and 7_10) and the remaining 17 for training, again following [36, 41].




DeepGlobe Land Cover Classification Challenge This challenge introduces the first public dataset offering high-resolution sub-meter satellite 
  - rev_ev_c031be87a9b35b2f98917768 · wrk_c5472c60e15c4d4bc25fc7cf · parsed_aa6cbb2f2f9d050b128448f6 [24000, 32000): imagery focusing on rural areas [15]. It contains 1146 satellite images of size 2448 \times 2448, split into training/validation/test sets with 803/171/172 images. The images are from the DigitalGlobe Vivid+ dataset and have a pixel resolution of 50 cm. The classes include urban, agriculture, rangeland, forest, water, barren and unknown. The DeepGlobe dataset is more challenging due to its large coverage and dense annotations.






5.2 Implementation Details



We implement our framework using the PyTorch toolbox [40] on a Titan V GPU with 12 GB memory.




Segmentation network
We choose the state-of-the-art semantic segmentation network DeepLabV3+ [10] with a ResNet101 backbone as our model architecture. The segmentation network  \mathcal{G}  is trained using a Stochastic Gradient Descent (SGD) optimizer with Nesterov acceleration where the momentum is  0.9  and the weight decay is  10^{-4} . The initial learning rate is set to  2.5\times 10^{-4}  and is decayed using a polynomial decay policy with a power of  0.9 .




Adversarial discriminator
We design our scale and feature discriminators using a fully convolutional network architecture following [43]. The discriminator consists of 5 convolutional layers with  4\times 4  kernels and a stride of 2 as well as a padding of 1. Each convolutional layer is followed by a leaky_ReLU activation unit with a negative slope of  0.2 . The channel number for each layer is set to 64, 128, 256, 512 and 1. The input to both discriminators is the predicted segmentation maps. To train the discriminators, we use the Adam optimizer [28] with an initial learning rate of  10^{-4}  and default momentum. We adopt the same polynomial decay policy as with training the segmentation network. We set the adversarial loss weights,  \lambda_{f}  and  \lambda_{s} , to 0.005.




Evaluation metrics
We use segmentation metrics to evaluate land cover classification performance. In particular, we compute the per class Intersection over Union (IoU) and the mean over all classes (mIoU) as percentages (%) where higher is better. We also compute the IoU gap with a model trained using the labeled target images where lower is better. This model serves as the oracle and can be considered an upper limit on the performance.



 Refer to caption 
Figure 4: Visualization of the feature distributions using t-SNE. From left to right: before adaptation, domain adaptation NOT considering scale, domain adaptation considering scale. Source domain: ISPRS Potsdam, target domain: ISPRS Vaihingen. Our approach results in distributions that are more aligned and distinct. t-SNE hyperparameters are consistent between visualizations. (Zoom in to view details)






6 Experimental analysis



We evaluate the proposed framework as follows. We first compare our approach to standard methods for addressing scale mismatch such as image resampling and data augmentation (details in the supplementary material). This confirms our motivation. We then perform an ablation study to measure the contributions of the components of our framework. Finally, we compare our method to state-of-the-art to domain adaptation approaches.




6.1 General baselines



Scale adaptation (ours) v.s. image resampling A simple yet reasonable approach to address scale mismatch between source and target domains is simply to resize the resolution of one to match the other. We experimented with this using bilinear interpolation. (This assumes that the resolution of each is known which is our case.) It turns out, perhaps surprisingly, that this is not effective if there are other domain shifts such as location. Table 1 compares the results between resampling and our proposed method. The second and third rows show the results of training on 5cm Potsdam imagery and then testing on 9cm and 5cm (resampled) Vaihingen. The fourth through sixth rows incorporate standard non-scale aware domain adaptation, AdaptSegNet [43]. The results show some improvement, but they are still inferior to our method shown on row seven which achieves an mIoU of 47.66% without resampling the target dataset. This confirms that scale and other sources of domain mismatch are not necessarily independent and should be handled jointly. Similar results for Potsdam \rightarrow Vaihingen can be found in the supplementary materials.




Impact of  D_{scale}  We further analyze the proposed  D_{scale}  by visualizing the feature representations using t-SNE [35]. As shown in Fig. 4 (left), given two datasets with different scales, the high-dimensional feature representations from the encoder are not aligned when there is no adaptation. The source-only model shows strong clustering of the source domain, but fails to have similar influence on the target domain. After applying domain adaptation i.e. AdaptSegNet (middle), the feature representations are projected into an overlapping space. This is due to the effectiveness of adversarial learning which forces the two distributions to be aligned. However, the class clusters are barely visible in the target domain and so the model has difficulty identifying the class boundaries. With our adaptation (right), the features are not only aligned but the class clusters are distinct. This further supports our claim that scale and other sources of domain mismatch are not necessarily independent and are best handled together.




Table 2: Ablation study of adapting from Vaihingen scale-1 to Vaihingen scale-1/2.  \mathcal{D}_{feat}  and  \mathcal{D}_{scale}  indicate the feature and scale discriminators. SAM is the scale attention module. w/o DA means no domain adaptation.



Vaihingen scale-1  \rightarrow  scale-1/2	




Method	
 \mathcal{D}_{feat} 	
 \mathcal{D}_{scale} 	
SAM	
mIoU	
IoU gap	


w/o DA	
	
	
	
50.21	
17.43	


	
	
✓	
53.75	
13.89	


w/ DA	
✓	
	
	
52.37	
15.27	


✓	
✓	
	
54.75	
12.90	


✓	
	
✓	
56.02	
11.62	


✓	
✓	
✓	
57.29	
10.35	


scale-1/2	
	
	
	
67.54	
0	





Table 3: Bi-directional domain adaptation: Potsdam  \leftrightarrow  Vaihingen. ∗ indicates our DeepLabV3+ implementation. mIoU: higher is better. IoU gap: lower is better. Target-only serves as the oracle representing an upper limit on the performance.



Potsdam  \rightarrow  Vaihingen	




	
Imp. Sur.	
Build.	
Low vege.	
Tree	
Car	
mIoU	
IoU gap	




Source-only
	
22.85	
52.57	
21.56	
46.72	
19.39	
32.62	
38.41	




ADDA∗
	
42.93	
50.91	
27.02	
30.18	
10.09	
32.23	
38.80	




CyCADA∗
	
49.39	
55.29	
28.03	
32.04	
10.49	
35.05	
35.98	




AdaptSegNet∗
	
53.72	
56.08	
24.74	
39.68	
29.49	
40.74	
30.28	




Ours ( \mathcal{D}_{scale} )
	
55.24	
58.23	
26.64	
50.87	
36.45	
45.49	
25.54	




Ours ( \mathcal{D}_{scale}  + SAM)
	
55.22	
64.46	
31.34	
50.40	
39.86	
47.66	
23.37	




Target-only
	
77.75	
86.32	
59.81	
72.81	
58.44	
71.03	
0.00	


Vaihingen  \rightarrow  Potsdam	




Source-only
	
31.06	
37.35	
44.13	
16.76	
31.29	
32.12	
45.0	




ADDA∗
	
41.33	
44.21	
36.07	
29.81	
15.11	
33.31	
43.81	




CyCADA∗
	
39.02	
42.35	
35.09	
27.89	
10.25	
30.92	
46.20	




AdaptSegNet∗
	
45.81	
41.97	
46.08	
35.35	
37.42	
41.33	
35.79	




Ours ( \mathcal{D}_{scale} )
	
49.36	
47.08	
51.49	
37.17	
39.91	
45.00	
32.12	




Ours ( \mathcal{D}_{scale}  + SAM)
	
49.76	
46.82	
52.93	
40.23	
42.97	
46.54	
30.58	




Target-only
	
79.25	
85.84	
73.21	
68.36	
78.93	
77.12	
0.00	





To show the effectiveness of the proposed approach, we consider a simple scenario where two datasets are from the same location but with different scales. We 1) investigate how well standard domain adaptation can adapt for scale change even in isolation of location change, and 2) perform an ablation study of our framework. To do this, we use bilinear interpolation to resample images from ISPRS Vaihingen at 1/2-scale. The original images Vaihingen scale-1 have a GSD of 9cm and serve as the source dataset. The resampled images Vaihingen scale-1/2 have a GSD of 18cm and serve as the target. Table 2 shows that standard domain adaptation with only a feature discrimin
  - rev_ev_b69247c7068889961227fbb1 · wrk_c5472c60e15c4d4bc25fc7cf · parsed_aa6cbb2f2f9d050b128448f6 [32000, 40000): ator improves by  2.16\%  mIoU over a non-adaptation baseline ( 50.21\%\rightarrow 52.37\% ). Oracle performance, where the model is trained on the resampled images Vaihingen scale-1/2, is  67.54\% . The  15.27\%  IoU gap between standard domain adaptation and the oracle demonstrates the limited ability of standard domain adaptation to handle scale variation. Table 2 also shows the individual contributions of our proposed scale discriminator ( \mathcal{D}_{scale} ) and scale attention module (SAM). Adding the scale discriminator results in an improvement of  2.38\%  ( 52.37\%\rightarrow 54.75\% ). Adding the scale attention module results in an improvement of  3.65\%  ( 52.37\%\rightarrow 56.02\% ). We find that  \mathcal{D}_{scale}  and SAM are complementary. Combining both results in the highest mIoU,  57.29\% . We also observe that our proposed SAM, as a feature enhancement technique, provides benefits even without domain adaptation. Incorporating just SAM into the baseline results in an improvement of  3.54\%  mIoU ( 50.21\%\rightarrow 53.75\% ).




In summary, this set of experiments shows that scale is intricately linked to the features in CNNs and that scale-specific adaptation and enhancement is important and advantageous.






6.2 Comparison Study: Small Domain Gap



We now perform cross-location domain adaptation between Potsdam and Vaihingen. We consider this as a small domain gap scenario since both locations are in Germany and the difference in scale is moderate. We compare our approach to three recent state-of-the-art domain adaptation methods for semantic segmentation, ADDA [45], CyCADA [23] and AdaptSegNet [43]. For fair comparison, we implement our own versions ( * ) with a DeepLabV3+ segmentation network. Table 3 contains the quantitative results and Fig. 5 shows the qualitative results. More qualitative results can be found in the supplementary materials.




Table 4: Bi-directional domain adaptation: DeepGlobe  \leftrightarrow  Vaihingen. ∗ indicates our DeepLabV3+ implementation. mIoU: higher is better. IoU gap: lower is better. Target-only serves as the oracle representing an upper limit on the performance.



	
DeepGlobe  \rightarrow  Vaihingen	
Vaihingen  \rightarrow  DeepGlobe	


	
Urban	
R. land	
Forest	
mIoU	
Urban	
R. land	
Forest	
mIoU	




Source-only	
14.29	
13.60	
0.00	
9.30	
0.17	
1.05	
2.04	
1.09	


ADDA*	
21.77	
19.38	
7.28	
16.14	
25.04	
3.97	
20.99	
16.67	


CyCADA*	
20.38	
20.39	
3.48	
14.75	
24.37	
3.29	
24.30	
17.32	


AdaptSegNet*	
22.28	
17.71	
5.81	
15.27	
26.82	
3.98	
31.04	
20.61	


Ours( D_{scale} )	
26.98	
19.16	
11.29	
19.14	
28.34	
4.74	
39.49	
24.19	


Ours( D_{scale} +SAM)	
27.35	
23.43	
12.94	
21.24	
29.02	
5.42	
41.72	
25.39	


Target-only	
82.04	
59.81	
72.81	
71.55	
68.09	
28.77	
75.06	
57.31	




 Refer to caption 
Figure 5: Visualization of Potsdam  \rightarrow  Vaihingen. The second and third columns are the visualizations of channel feature maps, blue: low value, red: high value. Our class predictions have crisper boundaries and are more similar to the ground truth than standard methods. White: road, blue: building, cyan: low vegetation, green: trees, yellow: cars, red: clutter.


We make several observations from Table 3. First, standard domain adaptation does not work well on the cross-scale, cross-location problem. Take Vaihingen  \rightarrow  Potsdam for example. CyCADA∗ performs even worse than the baseline, which is a model trained using the source dataset only without any domain adaptation. Second, our proposed scale adaptive framework achieves much higher performance in the cross-scale, cross-location scenario. With just our new scale discriminator, we improve over the previous best by  2.81\%  ( 42.19\%\rightarrow 45.00\% ). Adding the scale attention module further boosts our accuracy to  46.54\% , which is  4.45\%  higher than AdaptSegNet∗ and  15.62\%  higher than CyCADA∗.




Visualization of SAM To further show the effectiveness of SAM, we visualize in Fig. 5 the feature maps of the most weighted channel before (column 2) and after (column 3) applying SAM. We observe that SAM emphasizes feature maps at a more appropriate scale/size and results in better boundary estimates.




Visual comparisons Fig. 5 shows visualizations of segmentation prediction maps adapting Potsdam to Vaihingen (columns 4-7). We see that the cross-scale, cross-location segmentation problem is very challenging for RS imagery. The results without adaptation are poor. Most predictions are clutter/background (incorrect). With standard domain adaptation, AdaptSegNet∗ generates improved but coarse predictions. Our framework results in more accurate predictions with crisper boundaries especially with SAM. Additional visualizations can be found in the supplementary materials.






6.3 Comparison Study: Large Domain Gap



We now perform cross-location domain adaptation between DeepGlobe and Vaihingen. We consider this as a large domain gap scenario since the location varies significantly and the difference in scale is large (GSDs of 50cm and 9cm). Also, DeepGlobe is satellite imagery while Potsdam and Vaihingen are aerial imagery which introduces increased sensor and spectrum variation. To align the Vaihingen and DeepGlobe segmentation classes, we merge impervious surface and building as urban, match low vegetation to rangeland, and match trees to forest. The results of bi-directional domain adaptation between DeepGlobe and Vaihingen are shown in Table 4. We make several observations. First, due to the large domain gap, the source-only model performs quite poorly. For example, the DeepGlobe  \rightarrow  Vaihingen mIoU is only  9.30\% . Second, our scale adaptive framework again handles this now even more challenging scenario much better than standard domain adaptation. It achieves  5.97\%  higher mIoU than AdaptSegNet∗ and  6.49\%  higher mIoU than CyCADA∗. Similar improvements can be observed for Vaihingen  \rightarrow  DeepGlobe.






6.4 Discussion



Limitations



One limitation of our approach is that the scale of both the source and target domains must be known (or at least the scale difference). This is usually not a problem in RS image analysis since this information is typically available. We have also investigated methods to automatically estimate the spatial resolution of RS imagery using CNNs [30]. Another issue is that resampling images, using bilinear interpolation for example, is not equivalent to images whose scale varies due to having been acquired at different altitudes, etc. Despite this, our results show improved performance over standard domain adaptation. And, again, our primary goal is to illustrate the importance of scale in domain adaptation in RS segmentation.










7 Conclusion



We establish that scale is a significant factor for domain adaptation in RS image segmentation. We propose a scale adaptive adversarial learning framework to address the challenging cross-scale, cross-location problem. This framework includes a new scale discriminator that explicitly adapts for differences in scale. It also includes a scale attention module to produce scale-enhanced features. Our framework outperforms standard domain adaptation methods, achieving state-of-the-art results for small (Potsdam  \leftrightarrow  Vaihingen) and large (DeepGlobe  \leftrightarrow  Vaihingen) domain gap scenarios.






8 Acknowledgement



This work was funded in part by a National Science Foundation grant, #IIS-1747535. We gratefully acknowledge the support of NVIDIA Corporation through the donation of the GPU card used in this work.






References



      
[1]

ISPRS 2D Semantic Labeling Challenge.


http://www2.isprs.org/commissions/comm3/wg4/semantic-labeling.html.



      
[2]

N. Ammour, L. Bashmal, Y. Bazi, M. M. Al Rahhal, and M. Zuair.


Asymmetric Adaptation of Deep Features for Cross-Domain
Classification in Remote Sensing Imagery.


IEEE Geoscience and Remote Sensing Letters, 2018.



     
  - rev_ev_1c660f79a4e80d212a8a429c · wrk_0bfcdab388b58b9b1847b539 · parsed_17fcf6565bf0bd7b0e157b0a [0, 8000): 
Domain-Adversarial Training of Self-Attention Based Networks for Land Cover Classification using Multi-temporal Sentinel-2 Satellite Imagery



Mauro  Martini

Affiliation: Department of Electronics and Telecommunications

Affiliation: Politecnico di Torino

Affiliation: 10124 Turin, Italy

Email: mauro.martini@polito.it

  
Vittorio  Mazzia

Affiliation: Department of Electronics and Telecommunications

Affiliation: Politecnico di Torino

Affiliation: 10124 Turin, Italy

Email: vittorio.mazzia@polito.it

  
Aleem  Khaliq

Affiliation: Department of Electrical Engineering

Affiliation: International Islamic University

Affiliation: Islamabad 44000, Pakistan

Email: aleem.khaliq@iiu.edu.pk

  
Marcello  Chiaberge

Affiliation: Department of Electronics and Telecommunications

Affiliation: Politecnico di Torino

Affiliation: 10124 Turin, Italy

Email: marcello.chiaberge@polito.it



Abstract

    
The increasing availability of large-scale remote sensing labeled data has prompted researchers to develop increasingly precise and accurate data-driven models for land cover and crop classification (LC&CC). Moreover, with the introduction of self-attention and introspection mechanisms, deep learning approaches have shown promising results in processing long temporal sequences in the multi-spectral domain with a contained computational request. Nevertheless, most practical applications cannot rely on labeled data, and in the field, surveys are a time-consuming solution that pose strict limitations to the number of collected samples. Moreover, atmospheric conditions and specific geographical region characteristics constitute a relevant domain gap that does not allow direct applicability of a trained model on the available dataset to the area of interest. In this paper, we investigate adversarial training of deep neural networks to bridge the domain discrepancy between distinct geographical zones. In particular, we perform a thorough analysis of domain adaptation applied to challenging multi-spectral, multi-temporal data, accurately highlighting the advantages of adapting state-of-the-art self-attention-based models for LC&CC to different target zones where labeled data are not available. Extensive experimentation demonstrated significant performance and generalization gain in applying domain-adversarial training to source and target regions with marked dissimilarities between the distribution of extracted features.

  



     
     
    

A Preprint






	



August 24, 2026



  



Keywords Domain Adaptation   \cdot 
Transformer   \cdot 
Deep Learning   \cdot 
Land Cover Classification




1 Introduction



In the past few decades, the launch of many satellite missions with short revisit time and comparatively high-resolution sensors has offered an extensive repository of remote sensing images. Availability of the open-source data by many Earth-observation satellites has made remote sensing very easy and obtainable [1]. Open-source data sets are available free of cost from several satellite missions such as the Sentinel-2 and Landsat [2]. These satellites are equipped with multi-spectral sensors with short revisit time, and good spatial and spectral resolution, allowing researchers to test modern image analysis techniques to extract more detailed information of the target object. It is quite possible to monitor the dynamic processes on Earth [3, 4]. Additionally, it has become easier to estimate and classify biophysical parameters using several data sources [5, 6, 7]. Overall, the new scenario has led to the opportunity for the land cover monitoring, change detection, image mosaicking, and large-scale processing using multi-temporal and multi-source images [1, 8, 9, 10].




The most essential and critical remote sensing application is land cover and crops classification (LC&CC). It facilitates labeling the cover such as forest, ocean, and agricultural land. Moreover, mapping can also be done manually using satellite images, but the process is quite tedious, costly, and time-consuming. Finally, an exquisite global cover map is not available as yet, but there is a land cover map with the name Corine Land Cover (CLC) [11] which provides land cover information with 100m per pixel resolution. However, the problem with this map is that it only covers the European area and is updated once in six years.
There are several ways to perform land classification automatically. In general, the  classification involves the creation of a training dataset that consists of annotated samples of the corresponding class labels, training a model using the training dataset, and evaluating the resulting predictions. The number and quality of training samples play a pivotal role in defining the performance of the trained model. From a remote sensing prospective, training sample collection requires a ground survey or visual photo-interpretation by an expert [12]. Ground surveying involves GIS expert knowledge, human resource that is not typically economical, while visual interpretation is not appropriate to be used for some applications, such as finding chlorophyll concentration [13] and classification of tree species [14]. Most of the machine learning (ML) algorithms such as random forest, support vector machines, logistic regression performs well in the context of classification of remote sensing images. However, performance of these ML algorithms are not satisfied when learning features from different sources such as active and passive sensors [15]. It was shown in [16, 17] that Convolutional Neural Networks (CNN) are better than traditional land cover classification techniques. In the land segmentation section of the deep globe challenge [18], the Deep Neural networks (DNN) completely dominate the leaderboards. The best examples of land cover classification using Deep Neural Networks are ResNet and DenseNet [19, 20].




Since there is a difference in the land covers of different locations, the model trained in one area cannot be deployed for the other areas. Additionally, the satellite imagery of different satellites is not the same. That phenomenon is due to the difference in their resolution, capture time, and other radiometric parameters. Due to these multiple changing variables, the dataset taken from a satellite covering one region and another satellite dataset covering the same or other regions leads to a domain shift between the datasets. One way to achieve a reliable outcome is possibly to train a model with a huge amount of training samples to generalize its behavior for all classes of all the regions. However, that needs an enormous labeled dataset that is time and labor-intensive.




Another method to deal with the shift between the datasets is termed Domain Adaptation (DA), in which a model is trained on one dataset (source data) and predictions are made on the other dataset (target domain). The distribution shift between the target and source dataset is mainly due to temporal differences in the acquisition, differences in the acquisition sensors, and geographical differences such as variations of objects at the Earth’s surface. The domain shift affects the performance of a model trained on a source dataset and applied on the target dataset. Domain adaptation methods often rely on learning domain-invariant models that keep comparable performances on the two datasets. Existing domain adaptation techniques may be classified as supervised, unsupervised, and semisupervised. In supervised DA methods, it is presumed that labeled data are available for both source and target domains [21]. In a semisupervised domain, the labeled data for the target domain is assumed to be small while an unsupervised method contains labeled data for the source domain only. For example in [22], a semisupervised visual domain adaptation was proposed to address classification of very high-resolution remote sensing images. To deal with the variation in features distribution between the sour
  - rev_ev_be50c672a45eeb70e55ca036 · wrk_0bfcdab388b58b9b1847b539 · parsed_17fcf6565bf0bd7b0e157b0a [8000, 16000): ce and target domains, multiple kernel learning domain adaptation method was employed. Another example [23], in which domain adaptation based on semisupervised transfer component analysis was employed to extract features for knowledge transfer from source image to target image for land cover classification of remotely sensed images.




Tuia et al. divides the domain adaptation methodologies into four different categories: domain-invariant feature selection, adapting data distribution, adapting classifiers, and adaptive classifiers using active learning methods [12]. Many studies discuss the unsupervised domain adaptation in the context of classification and segmentation of the remotely sensed satellite and aerial imagery. For example, In [24], an unsupervised adversarial domain adaptation method was proposed based on boosted domain confusion network (ADA-BDC) which focuses on feature extraction to enhance the transferability of classifier which is trained by source domain images and tested on target domain images. In [25], an unsupervised domain adaptation was used using generative adversarial networks (GANs )for semantic segmentation of aerial images. A multi-source domain adaptation (MDA) for scene classification was proposed to transfer knowledge from the multiple-source domains to the target domain [26]. Most of the studies presented in the literature related to DA-based classification have used single date images of source and target domain. However, in [27], first approach was proposed in the context of DA for classification of multi-temporal satellite images in which Bayesian classifier-based DA was employed with only two images of Landsat-5 satellite.




This work investigates adversarial training of deep neural networks to bridge the domain discrepancy between distinct geographical zones. In particular, we perform a thorough analysis of domain adaptation applied to challenging multi-spectral, multi-temporal data, highlighting the advantages of adapting state-of-the-art self-attention-based models for LC(&)CC to different target zones where labeled data are not available. We choose to experiment our methodology on the BreizhCrops dataset, a large-scale time series benchmark dataset introduced in 2020 by Rußwurm et al., [28], for supervised classification of field crops from satellite data. Figure 1 shows the visual representation of the crop prediction performed on a sub-region of Brittany, highlighting the benefit provided by the proposed methodology.



 Refer to caption 
Figure 1: Visual representation of land crops classification on zone 3 (Ille-et-Vilain) of the BreizhCrops dataset. For each sub-image we show the complete region and a sub-area to facilitate the visualization of the advantage obtained by the proposed methodology. In particular, on the left the crops predictions without our domain adaptation mechanism are shown, while in the center the same predictions performed adopting DANN are proposed. On the right, ground truth labeled crops can be visualized. The improvement in the classification with DANN is evident, especially in the reduction of misclassification of wheat and meadows.


This article is organized as follows. Section 2 covers the related work on domain adaptation and its developments in techniques for LC \& CC. Section 3 describes the dataset. A detailed description of the proposed method is presented in Section 4. The experimental setup, the results and related discussion are reported in Section 5. Finally, Section 6 draws some conclusions and future directions.






2 Related Work



2.1 Land Cover and Crop Classification



LC&CC has been the subject of many studies in the past. A widely used classification method makes use of time series of vegetation indices (VI) derived from remotely sensed imagery to extract temporal features and phenological metrics. There are also some thresholds and simple statistical techniques that help calculate the time of peak VI, Maximum VI, and other vegetation related metrics [29, 30]. Moranduzzo et al. and Hao et al. [31, 32] Illustrate the older image classification methods using handcrafted features for image representation and training classifiers such as support vector machine and random forest. Machine learning methods self-learn how to extract the features from the data with massive datasets available and improved computing devices. Random Forest (RF)-based classifiers is another common approach for remote sensing applications [32], though it should be noted that multiple features need to be derived and fed to the RF classifier for more effective output.




One of the newest and most powerful concepts integrated into mapping is a branch of machine learning known as Deep Learning (DL). DL is a type of machine learning based on artificial neural networks in which multiple layers of processing are used to extract progressively higher-level features from data. DL can be used to solve a wide range of problems such as signal processing, computer vision, image processing, and natural language processing [33]. DL has shown significant contribution in remote sensing image classification due to its ability to represent features and its competence of mechanization for end-to-end learning. Autoencoders are type of artificial neural networks and are often used to represent features of data [34, 35]. In the remote sensing field, object detection and image segmentation have been performed extensively using two-dimensional CNNs [36, 37] to perform spatial feature extraction from high-resolution images. 2D CNN proved better than 1D CNN in crop classification [38].
In remote sensing, two-dimensional CNN can be used effectively for image classification where the correlation between the morphological details and the target classes exists. For example in [39], a 2D-CNN is used to obtain the spatial features of the hyperspectral imagery (HSI), analyzing the continuity of land covers in the spatial domain. Often relation among spectral bands of HSI is not linear, in that case, 2D-CNNs are normally used together with 1D-CNNs to incorporate the spectral and spatial domain of features [40].




Indeed, the classification task becomes quite challenging when dealing with high-dimensional hyperspectral data with few labeled samples. Recently, generative adversarial networks (GANs) have been exploited for sample generation, though it is not easy to acquire high-quality samples with authenticity. In this context, the generative adversarial networks (GANs) aim to generate more labeled samples by mimicking labeled data and provide high-quality realistic data to increase the number of training samples [41]. Generally, GANs are comprised of two adversarial modules: a generator that obtains the original data distribution and a discriminator that differentiates between the generated labeled data and the original ones [42]. For this purpose, an unsupervised 1D GAN was aimed to capture the spectral distribution while increasing the training samples for HSI classification [43]. It was trained on unlabeled samples, which were then transformed as a classifier in a semisupervised setting. Hence, it is difficult to learn class features during the training process. Modified versions of GANs have considered the label information, such as conditional GAN (CGAN) [44], InfoGAN [45], deep convolutional GAN (DCGAN) [46], and categorical GAN (CatGAN) [47].




The aforementioned versions of GANs are susceptible to noises and disregard the relationships between spectral bands. Additionally, the generated samples are usually very different in the spectral domain from the original ones which fail in increasing classification results. This problem has been addressed in [48], authors developed a self-attention generative adversarial adaptation network (SaGAAN) to produce high-quality labeled samples in the spectral domain for hyperspectral image classification.






2.2 Domain Adaptation



The method of domain adaptation a
  - rev_ev_18fd707f806481827327228e · wrk_0bfcdab388b58b9b1847b539 · parsed_17fcf6565bf0bd7b0e157b0a [16000, 24000): ims to reduce the domain shift between source and target datasets. Domain adaptation has three possible approaches according to [49, 50, 51]. The primary approach consists of reducing the difference in the feature space among the target and source data. For this purpose, maximum mean discrepancy (MMD) is often used as a cost function to minimize the distance or to check a consistent feature extraction in both source and target domains [51]. Other investigations focus on feature extraction; however, Nielsen et al. [52] performed change detection by aligning both domains using canonical correlation analysis (CCA). The work is extended with a semisupervised approach, where change detection is performed on multi-scale data obtained from different sensors [53]. In [54], the domain alignment is achieved through an eigenproblem aiming at preserving the mismatch of labels and the geometric structure.
The second approach uses Generative Adversarial Networks (GANs) [42] for an adversarial domain adaptation. The purpose of the GANs is to make both the source and target datasets spectral characteristics similar. Tzeng et al. [55] shows an example where the target dataset is translated to the source dataset using GANs. The translation contains a discriminator that recognizes the two datasets. Most of the studies employ a feature extraction network to generate feature sets for source and target domain [56, 57, 58]. The feature extraction network acts as a generator to reduce the classification loss for the source domain and concurrently maximize the loss of the discriminator. Based on these approaches, Adversarial Discriminative Domain Adaptation (ADDA) was employed to learn feature extraction networks for the source as well as for target domains [55]. In [57], an adversarial feature augmentation method was proposed to achieve DA in which the encoder is trained for the source and target domains. Inspired by the concept used in ADDA, Mesay et al. [59] implemented GAN-based DA for object classification in the remote sensing data. The last approach of domain adaptation creates a shared representation of both domains. In this method, one domain can be translated to another, and both domains can be translated into a common space. The method also provides a transfer function that facilitates the translation of one domain to another and translating back to the original state. CycleGAN provides the third approach and involves two discriminators that are used to translate one domain to another and converse [60].




The general methods of domain adaptations are not well interpreted for semantic segmentation [61]. Thus, adversarial and reconstruction procedures are chosen. Adversarial and constraint-based adaptations are performed at pixel level using architectures that exploit adversarial domain adaptation using GANs to transform source-like images [62]. Then, the images are segmented using a network that has been trained on the source dataset. In [63], Domain-Invariant Structure Extraction (DISE) structure was adopted to transform images into the domain-invariant structure and domain-specific texture representations. The bidirectional method prevents the translational model to reach a point where the discriminator fails to identify the image from the same distribution setup and fails to align correctly [64].








3 Study Area and Data



To promote reproducibility of our experimentation, we rely on BreizhCrops, a large-scale time series benchmark dataset introduced in 2020 by Rußwurm et al., [28], for supervised classification of field crops from satellite data. The dataset comprises multivariate time series examples in the Region of Brittany, France, of the season 2017, from January 1 to December 31. In particular, the authors of the dataset exploited all available Sentinel 2 images from Google Earth Engine, [65], and farmer surveys collected by France National Institute of Forest and Geography Information (IGN) to collect more than 600 k samples divided into 9 classes with 45 temporal steps and 13 spectral bands. Most importantly, as shown in Figure 2, acquired data are equally split into distinct regional areas. Indeed, as regulated by the Nomenclature des unites territoriales statistiques (NUTS), the overall dataset is divided into the four NUTS-3 regions Côes-d’Armor, Finistère, Ille-et-Vilaine, and Morbihan. That, in conjunction with the challenging nature of the dataset, makes BreizhCrops an ideal benchmark to test domain adaptation for multi-spectral and multi-temporal data for LC&CC.



 Refer to caption 
Figure 2: Magnified view of the four NUTS-3 regions of Brittany, located in the northwest of France and covering 27,200 km². The strict division of the supervised BreizhCrops dataset in the four regions allows the performance of a formal and controlled analysis on domain adaptation for LC&CC with multi-spectral and multi-temporal data.


As summarized in Figure 3, even if the authors of the dataset avoided broad categories, due to the nature of agricultural production, which focuses on a few dominant crop types, a class imbalance can be observed in the collected parcels. That constitutes a challenge for every classifier type, but it reflects the strong imbalance in real-world crop-type-mapping datasets. On the other hand, sample classes in the different regions are balanced, making BreizhCrops a perfect bench for testing domain adaptation strategies.
Finally, to disentangle the performed domain adaptation analysis from the influence of the random variation of the atmospheric conditions, we exclusively make use of L2A bottom-of-atmosphere imagery where data acquired over time and space share the same reflectance scale. Adjacent and slope effects are corrected by the MAJA processing chain [66] that employs 60-meter spectral bands to apply atmospheric rectification and detect clouds. Therefore, only ten spectral features are available for each parcel. Table 1 is presented as a summary of the number of samples collected for the domain adaptation experimentation divided into classes and regions. In conclusion, multi-spectral, multi-temporal pixels are individually extracted for each parcel and are constituted by 10 spectral bands and 45 temporal steps each. The class imbalanced highlighted by the number of parcels of Figure 3 is reflected in the number of samples of Table 1 used for all experimentation.




Table 1: Summary of the number of samples per class divide in the four NUTS-3 regions of Brittany. Instances are derived by L2A bottom-of-atmosphere parcels to disentangle our analysis with variation of the atmospheric conditions.



	
Barley	
Wheat	
Rapeseed	
Corn	
Sunflower	
Orchards	
Nuts	



Permanent	


Meadows	

	



Temporary	


Meadows	

	


Zone 1	
13,051	
30,380	
5596	
44,003	
1	
937	
10	
32,641	
52,013	


Zone 2	
10,736	
15,026	
2349	
36,620	
6	
348	
18	
36,536	
39,143	


Zone 3	
7154	
27,202	
3557	
42,011	
10	
1217	
10	
32,524	
52,682	


Zone 4	
5981	
17,009	
3244	
31,361	
2	
552	
11	
26,134	
38,141	




 Refer to caption 
Figure 3: Class frequencies divided in the four NUTS-3 regions of Brittany. The respective number of parcels highlights the strong class imbalance, reflecting the substantial imbalance in real-world crop-type-mapping datasets. However, samples per class in the four regions are equally divided.




4 Methodology



In this work, unsupervised domain adaptation is considered in the field of land cover classification from satellite images. The study aims to tackle the problem of low generalization capability of classifiers only trained on a peculiar geographical region dataset. Moreover, the lack of rich available datasets of labeled satellite images increases the interest towards this challenge. In particular, the proposed methodology is intended to investigate the application of representation learning (RL) techniques for domain adaptation when dealing with multi-temporal data. For this purpose, a Transformer Encoder-based classif
  - rev_ev_eae3a90bd904b621f3cea9bb · wrk_0bfcdab388b58b9b1847b539 · parsed_17fcf6565bf0bd7b0e157b0a [24000, 32000): ier is adapted to a Domain-Adversarial Neural Networks (DANN) architecture and trained accordingly.




In this section, a thorough description of the methodology is provided. First, we frame domain adaptation with the DANN method. Then, we briefly explain the Transformer Encoder structure with self-attention adopted for the multi-temporal crops classification. Finally, we describe the resulting architecture of the attention-based DANN, which is used to train a classifier with improved domain generalization.




4.1 Domain-Adversarial Neural Networks



Classifiers obtained with Deep Neural Networks often suffer from a lack of generalization related to possible variations in the appearance of the same objects. This problem is usually identified as a domain gap. In the land cover classification task, this situation is very recurrent and can be associated with the spectral shift affecting the data collected in different regions at different times. The shift is often related to photogrammetric distortion or visual differences in the appearance of lands. Furthermore, when dealing with satellite images, a dataset usually needs to be created by labeling images for a specific region to train a classification model. Despite this time-expensive procedure, standard training does not guarantee satisfying performance on images of different regions.




Domain-Adversarial Neural Networks (DANN) is a representation learning technique that allows a classifier to generalize better from a source domain to a target domain. This specific domain adaptation method consists of adding a branch to the original feed-forward architecture of the classifier and carry out an adversarial training.
From a generic perspective, it is possible to identify three main components of the DANN: a feature extractor with parameters  \theta_{f} , a label predictor with parameters  \theta_{y} , and a domain classifier with parameters  \theta_{d} . The feature extractor is the first block of the DANN model. It is responsible for learning the function  G_{f}:X\to\mathbb{R}^{d} , which maps the input samples  X  to a d-dimensional vector containing the extracted features. The label predictor function,  G_{y}(G_{f}(X)) , compute the label associated with the predicted class of the sample. The domain discriminator function  G_{d}(G_{f}(X))  distinguishes between source and target domains given the extracted features. The combination of feature extractor and label predictor gives us the complete classifier model. The domain classifier is composed of a secondary branch, similar to the label predictor, which receives the extracted feature vector by the first block of the network.




Given these three main elements, the expression of the total loss used to train DANN is obtained by the following expression, according to the authors [67]:




	
 \mathcal{L}\left(\theta_{f},\theta_{y},\theta_{d}\right)=\frac{1}{n}\sum_{i=1}^{n}\mathcal{L}_{y}^{i}\left(\theta_{f},\theta_{y}\right)-\lambda\left(\frac{1}{n}\sum_{i=1}^{n}\mathcal{L}_{d}^{i}\left(\theta_{f},\theta_{d}\right)+\frac{1}{n^{\prime}}\sum_{i=n+1}^{N}\mathcal{L}_{d}^{i}\left(\theta_{f},\theta_{d}\right)\right) 	
	
(1)	





The first term  \mathcal{L}_{y}  is the label predictor loss, while the second one involves the domain discriminator loss  \mathcal{L}_{d} . The hyper-parameter  \lambda  can be tuned to weigh the contribution of the two learning terms. A more detailed analysis of the choice of  \lambda  is proposed in the experiments section.  n  and  n^{\prime}  are respectively the numbers of samples from the source and the target domains. Totally, we have  N=n+n^{\prime}  samples used in the training. The expression of the total loss function also describes the principal goals of DANN: first, we want to obtain a label predictor with low classification risk. Second, we are adding a regularization term for the domain adaptation. To this extent, we aim to find a set of parameters of the feature extractor  \theta_{f}  that can map a generic input sample from either source or target domain to a new latent space of features, where the domain gap is reduced. On the other hand, the classification performance has not to be affected. For this reason, the extracted features should be discriminative as well as domain-invariant.
According to this goal, the optimal choice of parameters  \theta_{f}  and  \theta_{y}  is represented by the one which minimizes the total loss function, keeping  \hat{\theta_{d}}  unchanged. By contrast, the domain discriminator parameters  \theta_{d}  are updated to maximize the loss while not changing the other ones.




	
 \left(\hat{\theta}_{f},\hat{\theta}_{y}\right)=\underset{\theta_{f},\theta_{y}}{\operatorname{argmin}}\mathcal{L}\left(\theta_{f},\theta_{y},\hat{\theta}_{d}\right) 	
	
(2)	





	
 \hat{\theta}_{d}=\underset{\theta_{d}}{\operatorname{argmax}}\mathcal{L}\left(\hat{\theta}_{f},\hat{\theta}_{y},\theta_{d}\right). 	
	
(3)	





In the original paper of DANN, the parameters of each piece of the neural network model are updated with a classical Stochastic Gradient Descent (SGD) optimizer. Here instead we use Adam (Adaptive momentum estimation), another popular optimization algorithm introduced by [68]. Parameters  \theta_{f} , \theta_{y}  and  \theta_{d}  are updated according to its rules.




	
 \theta_{f}\quad\longleftarrow\quad\theta_{f}-\eta\left(\dfrac{\hat{m}_{f,y}}{\sqrt{\hat{v}_{f,y}}+\epsilon}-\lambda\dfrac{\hat{m}_{f,d}}{\sqrt{\hat{v}_{f,d}}+\epsilon}\right) 	
	
(4)	





	
 \theta_{y}\quad\longleftarrow\quad\theta_{y}-\dfrac{\eta}{\sqrt{\hat{v}_{y}}+\epsilon}\hat{m}_{y} 	
	
(5)	





	
 \theta_{d}\quad\longleftarrow\quad\theta_{d}-\dfrac{\eta}{\sqrt{\hat{v}_{d}}+\epsilon}\hat{m}_{d} 	
	
(6)	





As can be studied more in detail in the Adam original paper, the first (mean) and the second (uncentered variance) moments of Adam  \hat{m}  and  {\hat{v}}  are estimated as exponentially moving averages computed with the gradients obtained from each mini-batch. For the specific case of DANN, gradients used to estimate the Adam moments change for each element  G_{f} ,  G_{y} ,  G_{d}  of DANN structure. For example, the feature extractor gradients
 (\partial\mathcal{L}_{y}^{i}/\partial\theta_{f})  and  (\partial\mathcal{L}_{d}^{i}/\partial\theta_{f})  are used to compute  \hat{m}_{f,y}  and  \hat{m}_{f,d} . Diversely, gradients obtained from label predictor  (\partial\mathcal{L}_{y}^{i}/\partial\theta_{y})  and domain discriminator  (\partial\mathcal{L}_{d}^{i}/\partial\theta_{d})  are only used to update their respective momentum  \hat{m}_{y}  and  \hat{m}_{d} .




The feature extractor and the domain discriminator play adversarial roles during the training process. A satisfying feature extractor can fool the domain discriminator by forwarding a vector of domain-invariant features. The role of the domain discriminator is to improve and evaluate this ability. A key intuition in the DANN method is to carry out the adversarial training with a standard backpropagation of the gradients, thanks to a custom Gradient Reversal Layer between the feature extractor and the domain discriminator. This particular layer does not add other parameters to the model but changes the sign of the upstream gradients. The GRL operation can be formulated with  \mathcal{R}(\textbf{x})  in the following mathematical expressions for the forward and backpropagation step:




	
 \mathcal{R}(\textbf{x})=\textbf{x} 	
	
(7)	





	
 \frac{d\mathcal{R}}{d\mathbf{x}}=-\mathbf{I} 	
	
(8)	


where  \mathbf{I}  is the identity matrix. Hence, by performing optimization steps on the resulting DANN architecture, we can update parameters to reach saddle points of the total loss function reported in (1).






4.2 Classification of Multi-Spectral Time Series Data with Self-Attention



Self-Attention, popularized by the Transformer model in 2017, [69], has provided a considerable boost in machine translation performance while being more paralleli
  - rev_ev_db09e5a59211d691e84cb709 · wrk_0bfcdab388b58b9b1847b539 · parsed_17fcf6565bf0bd7b0e157b0a [32000, 40000): zable and requiring significantly less time to train. Nevertheless, the introspection capability behind the success of Transformers is not limited only to natural language processing, but can be adapted to any time series analysis to filter data and focus on more relevant repressions aspects.




A single sample pixel  i -th of multi-spectral, multi-temporal acquisition can be represented as a matrix  \textbf{{X}}^{(i)}\in\mathbb{R}^{t\times b}  where  t  is the temporal dimension and  b  is given by the number of spectral bands. Therefore, it is a 1D sequence of tokens,  (\textbf{{x}}_{0},...,\textbf{{x}}_{t}) , with  \textbf{{x}}_{t}\in\mathbb{R}^{b} , that can be easily linearly projected to feed a standard Transformer encoder. The encoder can map a temporal input sequence  \textbf{{X}}_{t\times b}  in a continuous representation  \textbf{{X}}^{L}_{t\times d_{model}} , where  L  is the output layer of the Transformer model and  d_{model}  is the constant latent dimension of the projection space.




Self-attention, through local multi-head dot-product self-attention blocks, can easily manipulate the temporal sequence finding correlations between different time-steps and completely avoiding the use of recurrent layers.
The dot-product self-attention operation is composed on a trainable associative memory with key and value vector pairs of dimensions  d . For a sequence of  t  query vectors, arranged in a matrix  Q\in\mathbb{R}^{t\times d} , the self-attention operation is described by the following operation:




	
 \text{Attention}(Q,K,V)=\text{Softmax}(QK^{T}/\sqrt{d})V 	
	
(9)	


where the Softmax function is applied over each row of the input matrix and  K\in\mathbb{R}^{t\times d}  and  V\in\mathbb{R}^{t\times d}  are the key and value vector matrices, respectively. Query, key and values matrices are themselves computed from a sequence of  t  input vectors with dimension  d_{model}  using linear transformations:  Q=XW_{Q},K=XW_{K},V=XW_{V}  where  X\in\mathbb{R}^{t\times d_{model}} . Finally, multi-head dot-product self-attention is defined by considering applying  h  self-attention functions to the input  X . Each head provides a sequence of size  t\times d . These  h  sequences are rearranged into a  t\times dh  sequence that is linearly projected into  t\times d_{model} .




Subsequently, after the transformer encoder, the output representation,  \textbf{{X}}^{L}_{t\times d_{model}} ,can be exploited to perform a classification of the input sequence. Indeed, that can be achieved by further processing the output encoder matrix and feeding a classification head trained to map the hidden representation to one of the  k  classes.




Several approaches have been proposed in the literature to obtain this result; in [70, 71] they pre-append to the input sequence a learnable embedding, whose state at the output of the Transformer encoder serves as a hidden representation of the membership class. Indeed, only that output token is fed to the classification head to obtain the final prediction. On the other hand, the output sequence can be averaged or processed with a max operation on the temporal dimension [72]. Nevertheless, despite the type of processing applied to  \textbf{{X}}^{L} , the encoder will adapt to elaborate the sequence properly and embed the needed information for the classification task. In conclusion, a Transformer encoder can be repurposed to process a multi-spectral input sequence and find valuable correlations between the different time-steps to perform LC&CC with a high level of accuracy.






4.3 DANN for Land Cover and Crop Classification



We employ DANN in conjunction with self-attention-based models to bridge the domain gap between different geographical regions. The overall architecture of the adopted methodology is shown in Figure 4. First, an input sequence  \textbf{{X}}_{t\times b}  is linearly projected to the constant latent dimension of the Transformer model  d_{model} . Moreover, a Transformer encoder does not contain recurrence or convolution to make use of the order of the sequence. Therefore, some positional encoding is injected about the relative or absolute position of the tokens in the sequence. The positional encodings have dimension  d_{model} 
as the projected sequence, so that the two can be summed. Guided by experimentation, as in [71], we adopt a learnable positional encoding instead of the sine and cosine functions with different frequencies of [69]. The resulting pre-processed input sequence  \textbf{{X}}_{t\times d_{model}}^{l_{0}}  feeds the Transformer encoder, parameterized by  \Theta_{f} , that provides as output a continuous representation  \textbf{{X}}^{L}_{t\times d_{model}} . Subsequently, we make use of the max function, over the temporal axis, to extract a token,  \textbf{{x}}^{L}_{d_{model}} , from the output sequence.



 Refer to caption 
Figure 4: Overview of the overall framework to train a Transformer encoder with domain-adversarial training. The multi-spectral temporal sequence  \textbf{{X}}_{t\times b}  is first linearly projected and fused with a position encoding. Subsequently, the self-attention-based model manipulates the input series and, through a max operation applied to the last layer of the encoder, is possible to extract a token  \textbf{{x}}^{L}_{d_{model}}  from the output sequence. Finally, gradients derived by LC&CC and Domain classifiers train the network while keeping close the distribution of source and target domains.


The extracted representation constitutes the input for either the LC&CC and domain multi-layer perceptron classifiers. The first network provides a probability distribution over the  k  different classes,  \hat{\textbf{{y}}}_{k} . On the other hand, the domain classifier outputs the probability,  \hat{\textbf{{d}}}_{2} , that the extracted representation  \textbf{{x}}^{L}_{d_{model}}  belongs to the target or source domain. Using the cross-entropy loss function for both classifiers, it is possible to compute the respective gradients and update the weights,  \Theta_{f}  of the feature extractor. Indeed, inverting the sign of the gradients,  \nabla L_{d}(\Theta_{d}) , derived from the domain classifier, and multiplying them for a scale factor  \lambda , we can increasingly reduce the distance between the latent space of the two domains while training the encoder on the classification task. Overall, the proposed training framework provides an effective solution to transfer the acquired knowledge of a model to a diverse region, exploiting only the original nature of the data.








5 Experiments and Discussion



We experiment with the proposed methodology on the four regions of the multi-temporal satellite BreizhCrops dataset presented in Section 3. As explained in the same section, we indicate this dataset as an optimal choice to train and test new domain adaptation methods exploiting labeled multi-temporal data. The first main objective of the conducted experimentation is to investigate how the classification performance of a state-of-the-art model for LC&CC model is affected by a lack of generalization towards different geographical regions. Then, we clearly highlight how adversarial training can mitigate the domain gap and significantly boost performance for source and target regions with marked distribution distance. It is important to remark that the method relies on the availability of samples of both source and target domains, whereas only source labels are required, not allowing direct applicability of transfer learning techniques. Finally, in the last part of the section, obtained results are discussed and inspected through dimensionality reduction techniques, validating the proposed method for practical use.



 Refer to caption 
Figure 5:  \lambda  scheduling: the value of the domain adaptation parameter  \lambda  is changed during training according to an exponentially growing trend. This allows the feature extractor to learn basic fe
  - rev_ev_c24642306544ac73b0d9865a · wrk_0bfcdab388b58b9b1847b539 · parsed_17fcf6565bf0bd7b0e157b0a [40000, 48000): atures during the initial epochs. Different final  \lambda_{max}  values are tested to study the right level of adaptation required in the different cases: 1, 0.5 and 0.2.  \lambda_{max}=0.2  is the best choice for an overall adaptation improvement of the classifier in the different regions. The parameter  \gamma  influences the slope of the curve and it is kept constant to 10 to let  \lambda  reach the desired value in a suitable number of epochs.


5.1 Experimental Settings



We carried out a complete set of experiments to compare the Transformer encoder classifier performance with and without DANN. The standard classifier is trained separately on each of the single regions of the dataset, then tested on the other ones. By contrast, DANN models are trained on each source-target pair to gain the desired adaptation capability and tested an all the regions except for the source domain. No validation set is used for model selection. Tests are always performed with the model resulting from a fixed number of training epochs.




In the final architecture, the classifier model comprises a transformer encoder feature extractor and a final classification stage. In all experimentation, the transformer encoder receives as input a batch of 256 tensors with  t=45  temporal steps and  b=10  spectral bands in the image samples. Moreover, to linearly project the temporal sequence to the constant latent dimension of the encoder, the input is first passed to a dense layer with 64 units. Therefore,  d_{model}  is equal to 128. On the other hand, the multi-head attention Transformer encoder is defined with several layers and attention heads equal to  n_{layers}=3  and  n_{heads}=2 . Finally, the dimension of internal fully connected layers  d_{inner}=128 . Rectified linear units is the non-linear activation function used for all neurons of the encoder.




The LC&CC classification stage is a simple multi-layer perceptron head composed of a normalization layer, a fully connected layer with 128 units, ReLU as activation function, and a final layer with  k=9  neurons.
On the other hand, for the DANN experimentation, the domain predictor is identical to the multi-layer perceptron head of the LC&CC classifier, with 128 units and a ReLU activation. However, the number of neurons in the final layer is set to  d=2 , since we always perform a single target domain adaptation.




A cross-entropy loss function is chosen to train both the classifiers.
The parameters of both models are updated using Adam optimizer with  \beta_{1}=0.9 ,  \beta_{2}=0.999  and  \epsilon  = 1  \times  10-7
. A fixed number of epochs is always set to 250. The learning rate value is changed during training according to an exponential decay policy from a starting value of 0.001, with a decay scheduled for each epoch equal to  0.99^{epoch} .
A key point in the experimental settings is related to the domain adaptation parameter  \lambda . It acts as a regularization parameter, since it regulates the impact of the domain discriminator gradients on the feature extractor during training. Therefore, it can be considered to be the principal hyper-parameter to tune when using DANN. We always use a scheduling policy for  \lambda , as suggested in the original publication of DANN:




	
 \lambda_{t}=\lambda_{max}\left(\frac{2}{1+e^{-\gamma t}}-1\right) 	
	
(10)	


where  \lambda_{max}  is the plateau value reached. This is the actual value of  \lambda  used for the second half of the training, which affects the final performance of the model in terms of generalization. The parameter  \gamma=10  defines the slope of the curve and it is fixed to such value to let  \lambda_{max}  be reached in a suitable number of epochs.
A scheduled value of  \lambda  allows the feature extractor to learn the basic features for the classification during the first epochs. It then adjusts the mapping function to let the source and target domain feature distributions to overlap at the end of the training process. As shown in Figure 5, different values of  \lambda_{max}  are tested to study the response of the model. To our knowledge,  \lambda_{max}=0.2  is the best value for a robust adaptation improvement of the classifier, at least among the set of tested  \lambda_{max}  values.



 Refer to caption 
Figure 6: Class-wise comparison of classification results on zone 3 (target), selecting zone 2 as source domain. Confusion matrix obtained with Transformer encoder trained on zone 2 and tested on zone 3 is shown in (a) on the left. Figure (b) on the right shows classification results with DANN model tested on zone 3. The effect of DANN clearly mitigate the prediction error, with a particular focus on relevant classes such as Corn, Permanent and Temporary Meadows.


Table 2: Results of crops classification for the Transformer Encoder classifier trained with and without DANN using  \lambda_{max}=0.2 . The two models are trained and tested on all the possible combinations of source/target domains available in BreizhCrops dataset. Accuracy, F1-Accuracy and K-score are the metrics used to compare the classification quality. Training accuracy is also reported for the Transformer encoder classifier. Maximum Mean Discrepancy computed on a subset of extracted features of source and target domain shows the successful reduction of features distance obtained with DANN.




Zone	
Transformer Encoder	
DANN	





Source	


Domain	

	



Target	


Domain	

	



Train	


Accuracy	

	



Test	


Accuracy	

	
F1-Accuracy	
K-Score	
MMD	



Test	


Accuracy	

	
F1-Accuracy	
K-Score	
MMD	




1	
2	
0.8577	
0.7877	
0.5675	
0.7229	
0.1109	
0.7628	
0.5540	
0.6950	
0.0077	


1	
3	
0.8577	
0.7436	
0.5266	
0.6606	
0.1620	
0.7449	
0.5080	
0.6714	
0.0183	


1	
4	
0.8577	
0.7941	
0.5675	
0.7294	
0.0516	
0.7960	
0.5734	
0.7343	
0.0086	


2	
1	
0.8951	
0.7433	
0.5309	
0.6773	
0.1577	
0.7403	
0.5161	
0.6687	
0.0208	


2	
3	
0.8951	
0.4967	
0.3592	
0.3642	
0.6700	
0.6505	
0.4544	
0.5483	
0.0104	


2	
4	
0.8951	
0.6006	
0.4395	
0.4912	
0.2536	
0.7482	
0.4832	
0.6735	
0.0416	


3	
1	
0.8750	
0.7767	
0.5339	
0.7122	
0.1819	
0.8045	
0.5778	
0.7488	
0.0121	


3	
2	
0.8750	
0.6638	
0.4594	
0.5615	
0.6254	
0.7589	
0.5334	
0.6865	
0.0277	


3	
4	
0.8750	
0.7348	
0.5074	
0.6504	
0.1184	
0.7968	
0.5778	
0.7338	
0.0115	


4	
1	
0.8870	
0.7927	
0.5551	
0.7354	
0.0339	
0.8233	
0.5822	
0.7753	
0.0039	


4	
2	
0.8870	
0.7600	
0.5443	
0.6870	
0.0953	
0.8003	
0.5788	
0.7399	
0.0084	


4	
3	
0.8870	
0.7111	
0.4961	
0.6230	
0.0960	
0.7673	
0.5443	
0.6965	
0.0062	







Table 3: Comparison between Transformer Encoder Classifier with and without DANN, in terms of classification metrics reported in Table 2. This run of experiments is conducted with a scheduling of the adaptation parameter  \lambda , with  \lambda_{max}=0.2 .



   Zone   	
   Improvement [%]   	


   


   Source	


   Domain	

   	
   


   Target	


   Domain	

   	
   


   Test	


   Accuracy	

   	
   F1-Accuracy   	
   K-Score   	




   1   	
   2   	
    - 3.1576   	
    - 2.3859   	
    - 3.8508   	


   1   	
   3   	
   0.1762   	
    - 3.5378   	
   1.6395   	


   1   	
   4   	
   0.2296   	
   1.0467   	
   0.6773   	


   2   	
   1   	
    - 0.3996   	
    - 2.7935   	
    - 1.2698   	


   2   	
   3   	
   30.9721   	
   26.4916   	
   50.5414   	


   2   	
   4   	
   24.5690   	
   9.9474   	
   37.1046   	


   3   	
   1   	
   3.5803   	
   8.2152   	
   5.1446   	


   3   	
   2   	
   14.3204   	
   16.1075   	
   22.2539   	


   3   	
   4   	
   8.4475   	
   13.8791   	
   12.8283   	


   4   	
   1   	
   3.8705   	
   4.8817   	
   5.4228   	


   4   	
   2   	
   5.3053   	
   6.3384   	
   7.6922   	


   4   	
   3   	
   7.9018   	
   9.7154   	
   11.8067   	





As already explained at the beginning of the section, the classifiers are trained and tested on all the possible combinations of regions to quantify the existing domain gap.




The classification performance is evaluated 
  - rev_ev_ccc15c5598efed30ef47cb27 · wrk_f69a755ffe0e790363c3fb2e · parsed_443cc6805b78d6592a2d0e9e [0, 8000): 
\threeauthors
Claire Voreiter1, Jean-Christophe Burnel1, Pierre Lassalle2,Marc Spigai3,Romain Hugues3, Nicolas Courty11Université de Bretagne Sud - IRISA, Rue Yves Mainguy, 56000 Vannes - France2CNES, 18 avenue Edouard Belin, 31400 Toulouse Cedex 9 - France3Thales Alenia Space, 26 Avenue Jean François Champollion, 31100 Toulouse - France



A cycle GAN approach for Heterogeneous Domain Adaptation in Land Use classification


Abstract

    
In the field of remote sensing and more specifically in Earth Observation, new data are available every day, coming from different sensors. Leveraging on those data in classification tasks comes at the price of intense labelling tasks that are not realistic in operational settings. While domain adaptation could be useful to counterbalance this problem, most of the usual methods assume that the data to adapt are comparable (they belong to the same metric space), which is not the case when multiple sensors are at stake. Heterogeneous domain adaptation methods are a particular solution to this problem. We present a novel method to deal with such cases, based on a modified cycleGAN version that incorporates classification losses and a metric space alignment term. We demonstrate its power on a land use classification tasks, with images from both Google Earth and Sentinel-2.

  



Index Terms: 
Heterogeneous Domain Adaptation, Cycle GAN, Land Use Classification




1 Introduction



In remote sensing, a lot of data are available but disposing of associated labels is usually hard and time-consuming. Furthermore, related to the sensor from which the data come from, they do not share the same characteristics. While leveraging on one labelled dataset (the source domain) to perform classification on a new dataset (target) with similar characteristics can be cast as a domain adaptation problem, handling data sources from different sensors is more tricky. This problem is known as an heterogeneous domain adaptation task. In this case, the data have different characteristics (that can include spatial or spectral resolutions) and evolve in different domains. Heterogeneous domain adaptation (HDA) is usually divided in two categories : semi-supervised HDA, when a (small) quantity of target labels are available, and unsupervised HDA, when no target labels at all is available.
The difficulty of heterogeneous domain adaptation is to find a sensitive way of linking together the two different domains.




In the state of the art, methods dealing with HDA are mostly shallow methods. EGW and SGW [1] aim to learn an optimal coupling between the two domains through a Gromov-Wasserstein distance. SHFA [2] aims at augmenting source and target samples based on two projection matrices and train simultaneously an SVM classifier on the augmented data. CDLS [3] aims to find representative landmarks to learn a domain-invariant feature subspace and then train a classifier in the learned subspace for target data. DCA [4] aims to jointly obtain a discriminative correlation subspace defined by CCA and then learn a classifier in this subspace. Those methods are not directly amenable to deep learning and the related import quantity of data.




Our new approach for HDA, that is well suited in a deep learning context, is based on the concept of CycleGAN [5, 6, 7]. This method is based on the notion of Generative Advsersarial Networks (GAN) [8] which consists in putting two networks in competition: a generator network that produces data and a discriminator network which tries to distinguish the generated sample from a true data.
The core idea of CycleGAN is to find an invertible mapping between two domains where examples are provided. Contrary to GANs, no source of noise is considered, two generators (functions that implement mappings to and from the domains are considered, and two discriminators for both domains. We cast the HDA in this framework, but since we want to perform a classification task we need to preserve labels during the image generation. Our contribution focuses on this issue. With the help of this new labeled images, we achieve a classification task on the target domain. A few set of labeled data are used from the target domain and we aim to reduce as much as possible the number of available target labels.






2 Proposed method



Two sets of data are used, source data  X_{s}=\{x_{i}^{s}\}_{i=1}^{N_{s}}  with  \mathbb{P}_{s}  the data distribution, in the domain  S\in\mathbb{R}^{m\times n\times d} , with  y_{s}=\{y_{i}^{s}\}_{i=1}^{N_{s}}  the class labels associated, and, target data  X_{t}=\{x_{i}^{t}\}_{i=1}^{N_{t}}  with  \mathbb{P}_{t}  the data distribution, in the domain  T\in\mathbb{R}^{k\times l\times e} , with  n_{y_{t}}  labels  y_{t}=\{y_{i}^{t}\}_{i=1}^{N_{t}} . Our method is based on the CycleGAN idea and the notion of GAN. We are going to present this two methods before introducing our improvements.




2.1 GAN



The idea of GANs [8] consist in putting in competition two networks. A generator network  G  maps a noise and generate samples, and, a discriminator  D  network tries to distinguish the generated sample from true data samples. The loss function is a minimax game between the generator and the discriminator.
We have  x  the real data,  \mathbb{P}_{r}  the data distribution,  \tilde{x}=G(z)  with  z  the input of the generator, sampled from some a noise distribution and  \mathbb{P}_{G}  the the model distribution.
The loss function  \mathcal{L}_{GAN}  of a GAN, which is minimized over  G  and maximized over  D , reads:




	
 \displaystyle\mathcal{L}_{GAN}(G,D)=\underset{x\sim\mathbb{P}_{r}}{\mathbb{E}}[\log(D(x))]+\underset{\tilde{x}\sim\mathbb{P}_{G}}{\mathbb{E}}[\log(1-D(\tilde{x}))]. 	
	





The CycleGAN method lies in this idea with the addition of a cycle consistency term during the generation.






2.2 Cycle GAN



The Cycle GAN [6] is a method based on GAN used to perform style transfer. The major advantages of this methods are the weakly supervision and the fact that it does not need paired images. The goal of Cycle GAN is to learn mapping function between the two domains  S  and  T . To achieve this, we have two generators,  G_{s2t}:S\rightarrow T  and  G_{t2s}:T\rightarrow S , and two discriminators,  D_{s}  which aims to distinguish source images from images generated by  G_{t2s}  and  D_{t}  which aims to distinguish source images from images generated by  G_{s2t} . The Cycle GAN statement lies in the cycle consistency idea. It is based on the fact that the generated data should be re-transform to their original form:  G_{t2s}(G_{s2t}(x^{s}))\approx x^{s}  and  G_{s2t}(G_{t2s}(x^{t}))\approx x^{t} 
The cycle consistency loss measures the difference between the original
images and the two times generated images. This loss can be written as :




	
 \displaystyle\displaystyle\mathcal{L}_{cycle}(G_{s2t},G_{t2s})=\mathbb{E}_{x^{s}\sim\mathbb{P}_{s}}||x^{s}-G_{t2s}(G_{s2t}(x^{s})||+ 	
	


	
 \displaystyle\displaystyle\mathbb{E}_{x^{t}\sim\mathbb{P}_{t}}||x^{t}-G_{s2t}(G_{t2s}(x^{t})||, 	
	


where  ||  .  ||  is a suitable norm. With the cycle consistency loss, an adversarial loss is applied for both discriminators. The global loss is then :




	
 \displaystyle\displaystyle\mathcal{L}_{cycleGAN}(G_{s2t},G_{t2s},D_{s},D_{t})=\mathcal{L}_{GAN}(G_{s2t},D_{t}) 	
	


	
 \displaystyle\displaystyle+\mathcal{L}_{GAN}(G_{t2s},D_{s})+\lambda\mathcal{L}_{cycle}(G_{s2t},G_{t2s}). 	
	







2.3 Proposed architecture



The Cycle GAN method can be apply for our case to generate source images in the target domain or the other way around. However, because we are handling a classification problem, specific cares have to be taken to ensure a correct transfer of the labels.




2.3.1 Metric alignment, classification and total losses



With a Cycle GAN architecture, two samples can be arbitrarily mapped in the target space and it is difficult to ensure that two nearby samples in the target domain will share a correct la
  - rev_ev_c7b190fc31b4057f5dc9649c · wrk_f69a755ffe0e790363c3fb2e · parsed_443cc6805b78d6592a2d0e9e [8000, 16000): bel. Yet, most classifiers are using this regularity to enforce generalization. This issue is linked to the notion of regularity of the mapping  G , which is for example described in [9].
We add a metric alignment loss that will help us to assure that two close samples from the source domain must be close in the target domain after the generation, and the other way around. The corresponding loss simply reads:




	
 \displaystyle\mathcal{L}_{metric}(G)=\mathbb{E}_{(x_{i},x_{j})\sim\mathbb{P}_{s},}(d(x_{i},x_{j})-d(G(x_{i}),G(x_{j})))^{2}, 	
	


where  d  is a distance between the samples in the corresponding domains. We notably simply choose a simple Euclidean distance, but this choice could be improved in the future.




This classification consistency is also ensured by a specific loss based on the output of the classifiers  C :




	
 \displaystyle\mathcal{L}_{classif}(C,G)=\mathbb{E}_{(x,y)}l(C(G(x)),y), 	
	


evaluated over labelled samples from both source and target domains (if any), and where  l(.,.)  is a classification loss (typically cross-entropy in a deep learning setting) that forces the sample coming from the generators to be classified according the true associated labels.




Finally, the global loss of our method is:




	
	
 \displaystyle\displaystyle\mathcal{L}(G_{s2t},G_{t2s},D_{s},D_{t})= 	
	


	
	
 \displaystyle\mathcal{L}_{cycleGAN}(G_{s2t},G_{t2s},D_{s},D_{t})+\mathcal{L}_{classif}(C_{s}) 	
	


	
	
 \displaystyle+\mathcal{L}_{classif}(C_{t})+\mathcal{L}_{metric}(G_{s2t})+\mathcal{L}_{metric}(G_{t2s}). 	
	




 Refer to caption 
Figure 1: Diagram of our architecture showing the different elements of its composition.




2.3.2 Overall architecture



In our architecture (see Fig. 1), we recover the elements of the Cycle GAN plus two classifiers  C_{s}  and  C_{t} .
We pretrain  C_{s}  with the source data and their labels. Then, we use it to test the relevance of the generated images coming from  G_{t2s}  with the help of the available target labels.
In the same way, we pretrain  C_{t}  with the target images and the labels available (when any), and we use it to test the relevance of the generated images coming from  G_{s2t}  with the help of the source labels.
Final classification on the target data is achieved with a third classifier which is trained independently from the architecture of Fig. 1, and discussed subsequently.






2.3.3 Final classification



Once the transformation architecture has been trained, there are three ways of performing classification of the unlabelled target samples. In all cases, we use the labelled target data (if any), and we add: i) source images transferred to the target domain by  G_{s2t}  and their corresponding labels.
In the remainder, we refer to this method as HDAsource; ii) unlabelled target images, associated to the label obtained by transforming them into their source equivalent (via  G_{t2s} ) and associated to a label obtained by  C_{s}  (HDAtarget);
iii) a combination of both approaches to generate learning data (HDAfull). Fig. 3 depicts the three approaches for training the final classifier.










3 Experiments and Results



To assess the qualities of the proposed method, we chose two datasets to make Land Use classification. We selected NWPU-RESISC45 and EuroSAT datasets.




3.1 Datasets



NWPU-RESISC45 [10] contains 31,500 images and cover 45 scene classes. The images come from Google Earth, have a size of 256*256 and are in RGB. The spatial resolution of this dataset varies from about 30 m to 0.2 m per pixel.
EuroSAT [11], [12] contains 27,000 images and cover 10 scene classes. The images come from Sentinel-2 satellite, are composed by 13 spectral bands and have a size of 64*64.
Since EuroSAT dataset contains only 10 classes, we choose to start from this dataset, we look for common classes between the two datasets. We have 9 classes (annual crop, permanent crop, forest, highway, industrial, pasture, residential, river and sea lake) and we choose to merge annual crop and permanent crop into crop because the images were very similar. Then we selected the corresponding one from NWPU-RESISC45 dataset. For each classes, 700 labelled samples are available. We take 650 samples at best to test our architecture and we keep 50 samples to do the validation.






3.2 Results




 Refer to caption 

 Refer to caption 


Figure 2: On the left, we have the original images, in the center, we have the first generated images, and on the right, we have the second generated images which should look like the original images.


We show in Fig. 2 images generated by our method.
We want to analyse the influence of the number  n_{y_{t}}  of target labels available, so we run our tests with different amount of target labels.




For the model we use a similar architecture as SRGAN [13] for the generators, a convNet for the discriminators made up of four convolutional layers, with batch normalisation and ReLU activation function and also a convNet for the two classifiers made up of four convolutional layers with dropout, maxpooling and ReLU activation function. The final classifier trained is also a convNet made up of three convolutional layers with ReLU activation function. We train the model for 300.000 iterations and the final classifier on 30 epochs.






 Refer to caption 



 Refer to caption 



 Refer to caption 




Figure 3: On the left, diagram of the HDAsource method. In the middle, diagram of the HDAtarget method. On the right, diagram of the HDAfull method. This diagrams are showing the origin of the data use for the final classifier. 







#  n_{y_{t}} 
	


baseline
	


HDAsource
	


HDAtarget
	


HDAfull
	




650
	


77.00
	


71.25
	


80.00
	


75.00
	






325
	


70.75
	


70.00
	


77.00
	


72.00
	




130
	


64.00
	


50.75
	


70.00
	


66.50
	




65
	


62.00
	


43.00
	


68.50
	


64.25
	




1
	


19.00
	


32.25
	


66.75
	


62.00
	




0
	


-
	


30.75
	


65.75
	


57.50
	



Table 1: Rate of accuracy scores for classification on EuroSAT dataset


We compare the accuracy scores of 4 methods: baseline, that is the score when only labelled samples in the target are considered, HDAsource, HDAtarget and HDAfull. As one can observe from the results of table 1, our method gives better classification results than with target labeled data only in all cases. Less we have available target labels, more we improve the classification results. Interestingly enough, HDAtarget gives the best score consistently. This can be explained by the following fact: since labels are available in the source domain, the  C_{s}  classifier is very good, and helps in training a performant  G_{t2s}  transformation. A contrario, the transformation from source to target is less performant, and when combined in the HDAfull setting, it only worsen the classification accuracy. Also, the best performance 66% in the fully unsupervised setting is very good (only 11 points behind the golden score (77%), which indicates that our method is capable of transferring knowledge even in the absence of labelled samples in the target domain.








4 Conclusions



In this paper, we presented a novel approach for classification with heterogeneous domain adaptation using a cycle GAN based approach. Our contribution lies in the addition of specific classification and metric alignment losses, that also helps in the generation process. Experimental results on a Land Use classification problem involving very different remote sensing images indicate the power of our method, in both semi-supervised and unsupervised settings. Future works will consider ablation studies to fully undertstand the role of each loss independently, and compare with existing unsupervised or semi-supervised deep HDA methods.






5 Acknowledgement



This work was supported by Centre National d’Études Spatiales (CNES) and Thales Alenia Space.






References



      
[1]

Yuguang Yan, Wen Li, Hanrui Wu, Huaqing Min, Mingkui Tan, and
  - rev_ev_76599bdf63312f4cd330e4e6 · wrk_f69a755ffe0e790363c3fb2e · parsed_443cc6805b78d6592a2d0e9e [16000, 19131):  Qingyao Wu,


“Semi-supervised optimal transport for heterogeneous domain
adaptation.,”


in IJCAI, 2018, pp. 2969–2975.



      
[2]

Wen Li, Lixin Duan, Dong Xu, and Ivor W Tsang,


“Learning with augmented features for supervised and semi-supervised
heterogeneous domain adaptation,”


IEEE transactions on pattern analysis and machine intelligence,
vol. 36, no. 6, pp. 1134–1148, 2013.



      
[3]

Yao-Hung Hubert Tsai, Yi-Ren Yeh, and Yu-Chiang Frank Wang,


“Learning cross-domain landmarks for heterogeneous domain
adaptation,”


in Proceedings of the IEEE conference on computer vision and
pattern recognition, 2016, pp. 5081–5090.



      
[4]

Yuguang Yan, Wen Li, Michael KP Ng, Mingkui Tan, Hanrui Wu, Huaqing Min, and
Qingyao Wu,


“Learning discriminative correlation subspace for heterogeneous
domain adaptation.,”


in IJCAI, 2017, pp. 3252–3258.



      
[5]

Anoop Cherian and Alan Sullivan,


“Sem-gan: Semantically-consistent image-to-image translation,”


in 2019 IEEE Winter Conference on Applications of Computer
Vision (WACV). IEEE, 2019, pp. 1797–1806.



      
[6]

Jun-Yan Zhu, Taesung Park, Phillip Isola, and Alexei A Efros,


“Unpaired image-to-image translation using cycle-consistent
adversarial networks,”


in Proceedings of the IEEE international conference on computer
vision, 2017, pp. 2223–2232.



      
[7]

Paolo Russo, Fabio M Carlucci, Tatiana Tommasi, and Barbara Caputo,


“From source to target and back: symmetric bi-directional adaptive
gan,”


in Proceedings of the IEEE Conference on Computer Vision and
Pattern Recognition, 2018, pp. 8099–8108.



      
[8]

Ian Goodfellow, Jean Pouget-Abadie, Mehdi Mirza, Bing Xu, David Warde-Farley,
Sherjil Ozair, Aaron Courville, and Yoshua Bengio,


“Generative adversarial nets,”


in Advances in neural information processing systems, 2014, pp.
2672–2680.



      
[9]

Emmanuel de Bézenac, Ibrahim Ayed, and Patrick Gallinari,


“Optimal unsupervised domain translation,”


CoRR, vol. abs/1906.01292, 2019.



      
[10]

Gong Cheng, Junwei Han, and Xiaoqiang Lu,


“Remote sensing image scene classification: Benchmark and state of
the art,”


Proceedings of the IEEE, vol. 105, no. 10, pp. 1865–1883,
2017.



      
[11]

Patrick Helber, Benjamin Bischke, Andreas Dengel, and Damian Borth,


“Eurosat: A novel dataset and deep learning benchmark for land use
and land cover classification,”


arXiv preprint arXiv:1709.00029, 2017.



      
[12]

Patrick Helber, Benjamin Bischke, Andreas Dengel, and Damian Borth,


“Introducing eurosat: A novel dataset and deep learning benchmark
for land use and land cover classification,”


in IGARSS 2018-2018 IEEE International Geoscience and Remote
Sensing Symposium. IEEE, 2018, pp. 204–207.



      
[13]

Christian Ledig, Lucas Theis, Ferenc Huszár, Jose Caballero, Andrew
Cunningham, Alejandro Acosta, Andrew Aitken, Alykhan Tejani, Johannes Totz,
Zehan Wang, et al.,


“Photo-realistic single image super-resolution using a generative
adversarial network,”


in Proceedings of the IEEE conference on computer vision and
pattern recognition, 2017, pp. 4681–4690.



    





## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：比较证据不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_f7f74ef139d8897e6d89d748: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 3：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 3：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 4：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 4：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 2 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 3 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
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

- card_f7f74ef139d8897e6d89d748：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 3：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 3：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 4：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 4：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- HyperKD: Distilling Cross-Spectral Knowledge in Masked Autoencoders via Inverse Domain Shift with Spatial-Aware Masking and Specialized Loss：[https://arxiv.org/pdf/2508.09453](https://arxiv.org/pdf/2508.09453)
- Generalizable Multispectral Land Cover Classification via Frequency-Aware Mixture of Low-Rank Token Experts：[https://arxiv.org/pdf/2505.14088](https://arxiv.org/pdf/2505.14088)
- Global High Categorical Resolution Land Cover Mapping via Weak Supervision：[https://arxiv.org/pdf/2406.00891](https://arxiv.org/pdf/2406.00891)
- Enabling Country-Scale Land Cover Mapping with Meter-Resolution Satellite Imagery：[https://arxiv.org/pdf/2209.00727](https://arxiv.org/pdf/2209.00727)
- Domain-Adversarial Training of Self-Attention Based Networks for Land Cover Classification using Multi-temporal Sentinel-2 Satellite Imagery：[https://arxiv.org/pdf/2104.00564](https://arxiv.org/pdf/2104.00564)
- Scale Aware Adaptation for Land-Cover Classification in Remote Sensing Imagery：[https://arxiv.org/pdf/2012.04222](https://arxiv.org/pdf/2012.04222)
- A Cycle GAN Approach for Heterogeneous Domain Adaptation in Land Use Classification：[https://arxiv.org/pdf/2004.11245](https://arxiv.org/pdf/2004.11245)
- Self-Supervised Pretraining on Satellite Imagery: a Case Study on Label-Efficient Vehicle Detection：[https://arxiv.org/pdf/2210.11815](https://arxiv.org/pdf/2210.11815)
- Domain-Specific Self-Supervised Learning for Cuneiform Sign Representation：[https://arxiv.org/pdf/2611.28712](https://arxiv.org/pdf/2611.28712)
- Do we still need ImageNet pre-training in remote sensing scene classification?：[https://arxiv.org/pdf/2111.03690](https://arxiv.org/pdf/2111.03690)
- RespCCT and FreqCCT: Compact, Explainable and Cost-Aware Convolutional Transformers for Multi-Class Respiratory Disease Classification：[https://arxiv.org/pdf/2611.24323](https://arxiv.org/pdf/2611.24323)
- Temporal Pseudo-RGB Encoding for Label-Free Detection of VEEV Infection in Human Brain Endothelial Cells：[https://arxiv.org/pdf/2611.21892](https://arxiv.org/pdf/2611.21892)
- Quantum-inspired orthogonal adapters for certifiably robust medical image classification：[https://arxiv.org/pdf/2611.18775](https://arxiv.org/pdf/2611.18775)
- Sky Monitor AI: classifying night-sky conditions from an observatory all-sky camera with a CNN ensemble, label-free sky types and exact evidence maps：[https://arxiv.org/pdf/2611.14987](https://arxiv.org/pdf/2611.14987)
- Is a CNN-Transformer Ensemble Worth It When a Chest X-Ray Foundation Model Is Available?：[https://arxiv.org/pdf/2611.13014](https://arxiv.org/pdf/2611.13014)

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
