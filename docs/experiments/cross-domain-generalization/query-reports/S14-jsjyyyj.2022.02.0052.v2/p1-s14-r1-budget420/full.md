# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | 基于注意力网络的情感分析中的对比句处理  |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T07:33:49+00:00 |
| 材料所属时间 | 2026-11-30T07:21:32+00:00 至 2026-11-30T07:33:49+00:00 |
| 查新范围 | 方面级情感分析、对比句、注意力网络、BERT模型、相对位置编码
中图分类号：TP39
文献标志码：A
文章编号：1001-3695(2022)09-021-2695-06
doi：10．19734／j．issn．10013695．2022．02．005
# Handlingcontrastivesentencesinsentimentanalysisbasedonattentionnetwor
ZhangRong<sup>1、2</sup>、LiuYuan<sup>2</sup>、LiYang
（1．SchoolofInternetofThingsEngineering、JiangsuVocationalCollegeofInformationTechnology、WuxiJiangsu214153、China、2．Schoolo ArtificialIntelligence＆ComputerScience、JiangnanUniversity、WuxiJiangsu214122、China）
Abstract：Aspectlevelsentimentanalysisaimstodeterminethesentimentpolaritytowardsspecificaspectinreviews．Howev er、littleresearchhasbeendoneontheinfluenceofcomplexsentencesonsentimentclassification．Basedonthis、thispape proposedanaspectsentimentclassificationmodelbasedonBERTandselfattentionnetworkwithrelativeposition．Firstly、i usedthedynamicweightedsamplingmethodtobalancetherarecontrastivesentences、sothatthemodelcouldlearnmorecon rastivesentencefeatureinformation．Then、itjointlytrainedthefeaturerepresentationsextractedbydoubleheadselfattentio networkwithrelativepositionandthefeaturerepresentationsobtainedbythepretrainedmodelwithabsoluteposition．Finally、itusedthelabelsmoothingregularizationtechnologytostabilizethemodeltoidentifytheneutralsamples．Thispapertested thismodelonSubTask2inSemEval2014task、andimprovedbothaccuracyandmacroF indicatorsofthetwodatasets．Th experimentalresultsshowthattheeffectivenessoftheproposedmodelforcontrastivesentencesclassification、andalsoyieldim provementsinthewholetestsetoverotherbenchmarkmodels
Keywords： aspectlevelsentimentanalysis、contrastivesentences、attentionnetwork、BERTmodel、relativeposition encodin
## 0 引言
文本情感分析可以帮助企业准确地分析用户对产品各个方面的评价、为企业制定详细产品更新策略、提供有效参考意见。细粒度的情感分析方法、因其在对话系统、在线评论和社交网络等现实场景中的广泛应用而受到学术界和业界的关注和兴趣<sup>［1］</sup>。方面级情感分类（aspectlevelsentimentclassification、ASC）<sup>［2］</sup>是一种细粒度的情感分析任务、它旨在确定一个句子中方面词的情感极性（如积极、消极、中性）。一个句子可能含有多个方面词、且每个方面词的情感极性可能不同、所以需要指定目标方面才能判断相应的情感极性。
近年来、深度学习通过构建神经网络自动进行学习提取特征、在情感分析领域展现出良好的性能<sup>［3］</sup>。基于 BERT<sup>［4］</sup>等的预训练模型（pretrainedmodels、PTM）就是其中最先进的模型之一、已被证明在 GLUE基准测试<sup>［5］</sup>上具有最先进的性能、包括文本分类。BERT是一个在维基百科大型文本语料库中预先训练过的语言模型、它特殊的结构允许对有监督的 ASC等下游任务进行微调。虽然 PTM从大型语料库中获取一般语言知识、本身已经包含了很丰富的语法语义知识、但如何有效地将其知识适应下游任务仍然是一个关键问题<sup>［6］</sup>。由于维基百科文章内容客观陈述的多、而带情感的主观评论少、导致BERT模型对情感方面的内容学习不够、再加上通常用于 ASC分析的数据集都只有少量的训练样本、使得原本就复杂的 ASC任务依然面临着严峻的挑战<sup>［7］</sup>。另外、ASC任务不仅缺乏带有标签的训练数据、还存在复杂句问题（例如对比情绪句、内隐情绪句和具有误导性的中性评论）、如表 1所示。例如评论“airhashigherresolutionbutthefontsaresmall．”、这个句子就存在两个目标方面：“resolution”“fonts”和相互对立的情绪极性、“higher”为积极、“small”为消极、在评论“Thewaiterpourewateronmyhandandwalkedaway．”中并不包含情感词、但面向目标方面“waiter”很明显呈现消极、而评论“Theservicewatypicalshortorder、dinnertype．”表述非常隐晦、面向目标方面“service”情感极性为中性。以上这些复杂句都超出了现有模型的学习能力<sup>［8］</sup>。 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# 基于注意力网络的情感分析中的对比句处理 
张 蓉<sup>1，2</sup>，刘 渊<sup>2</sup>，李 阳<sup>1</sup>
（1．江苏信息职业技术学院 物联网工程学院，江苏 无锡 214153；2．江南大学 人工智能与计算机学院，江苏 无锡 214122）
摘 要：方面级情感分析旨在确定评论中对特定方面的情绪极性，但目前较少研究复杂句对情感分类的影响。基于此，提出了一种基于 BERT和带相对位置自注意力网络的方面级情感分析模型。首先，通过动态加权采样方法平衡对比句稀缺的问题，使模型学习到更多的对比句特征信息；其次，利用双头自注意力网络提取带相对位置的特征表示，与预训练模型得到的带绝对位置的特征表示联合训练；最后，通过标签平衡技术对模型正则化处理，稳定模型对中性样本的辨识。该模型在 SemEval2014Task4SubTask2上进行实验，在两个数据集上的accuracy和 macroF 指标都有所提高。实验结果表明，该模型在对比句分类上是有效的，同时在整个测试集上分类也优于其他基准模型。
关键词：方面级情感分析；对比句；注意力网络；BERT模型；相对位置编码
中图分类号：TP39
文献标志码：A
文章编号：1001-3695(2022)09-021-2695-06
doi：10．19734／j．issn．10013695．2022．02．005
# Handlingcontrastivesentencesinsentimentanalysisbasedonattentionnetwor
ZhangRong<sup>1，2</sup>，LiuYuan<sup>2</sup>，LiYang
（1．SchoolofInternetofThingsEngineering，JiangsuVocationalCollegeofInformationTechnology，WuxiJiangsu214153，China；2．Schoolo ArtificialIntelligence＆ComputerScience，JiangnanUniversity，WuxiJiangsu214122，China）
Abstract：Aspectlevelsentimentanalysisaimstodeterminethesentimentpolaritytowardsspecificaspectinreviews．Howev er，littleresearchhasbeendoneontheinfluenceofcomplexsentencesonsentimentclassification．Basedonthis，thispape proposedanaspectsentimentclassificationmodelbasedonBERTands

---

## 二、项目科学技术要点

- 提出动态加权采样方法，以缓解训练数据中对比句稀缺的问题并增加模型学习对比句特征的机会。
- 提出将双头相对位置自注意力提取的特征表示与BERT提供的绝对位置特征表示联合训练的方面级情感分类机制。
- 在方面级情感分类的训练目标中引入标签平滑正则化，以稳定模型对中性情感样本的辨识。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s14-r1-budget420 |
| 输入来源 | mineru |
| 页数 | 7 |
| 参考文献数量 | 0 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出动态加权采样方法，以缓解训练数据中对比句稀缺的问题并增加模型学习对比句特征的机会。 | A dynamic weighted sampling method is proposed to address the scarcity of contrastive sentences in the training data and increase opportunities for the model to learn their features. |
| NP-2 | 提出将双头相对位置自注意力提取的特征表示与BERT提供的绝对位置特征表示联合训练的方面级情感分类机制。 | An aspect-level sentiment classification mechanism is proposed that jointly trains feature representations extracted by double-head relative-position self-attention with absolute-position representations provided by BERT. |
| NP-3 | 在方面级情感分类的训练目标中引入标签平滑正则化，以稳定模型对中性情感样本的辨识。 | Label smoothing regularization is incorporated into the aspect-level sentiment classification objective to stabilize the model's identification of neutral sentiment samples. |

最终落盘查新点：3 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

---

## 四、查新范围要求

检索范围围绕各查新点的中英文表述及技术特征展开。

---

## 五、文献检索范围及检索策略

### 5.1 文献检索来源

- arXiv

### 5.2 检索词

- 方面级情感分析
- 对比句
- 注意力网络
- BERT模型
- 相对位置编码
中图分类号：TP39
文献标志码：A
文章编号：1001-3695(2022)09-021-2695-06
doi：10．19734／j．issn．10013695．2022．02．005
# Handlingcontrastivesentencesinsentimentanalysisbasedonattentionnetwor
ZhangRong<sup>1
- 2</sup>
- LiuYuan<sup>2</sup>
- LiYang
（1．SchoolofInternetofThingsEngineering
- JiangsuVocationalCollegeofInformationTechnology
- WuxiJiangsu214153
- China
- 2．Schoolo ArtificialIntelligence＆ComputerScience
- JiangnanUniversity
- WuxiJiangsu214122
- China）
Abstract：Aspectlevelsentimentanalysisaimstodeterminethesentimentpolaritytowardsspecificaspectinreviews．Howev er
- littleresearchhasbeendoneontheinfluenceofcomplexsentencesonsentimentclassification．Basedonthis
- thispape proposedanaspectsentimentclassificationmodelbasedonBERTandselfattentionnetworkwithrelativeposition．Firstly
- i usedthedynamicweightedsamplingmethodtobalancetherarecontrastivesentences
- sothatthemodelcouldlearnmorecon rastivesentencefeatureinformation．Then
- itjointlytrainedthefeaturerepresentationsextractedbydoubleheadselfattentio networkwithrelativepositionandthefeaturerepresentationsobtainedbythepretrainedmodelwithabsoluteposition．Finally
- itusedthelabelsmoothingregularizationtechnologytostabilizethemodeltoidentifytheneutralsamples．Thispapertested thismodelonSubTask2inSemEval2014task
- andimprovedbothaccuracyandmacroF indicatorsofthetwodatasets．Th experimentalresultsshowthattheeffectivenessoftheproposedmodelforcontrastivesentencesclassification
- andalsoyieldim provementsinthewholetestsetoverotherbenchmarkmodels
Keywords： aspectlevelsentimentanalysis
- contrastivesentences
- attentionnetwork
- BERTmodel
- relativeposition encodin
## 0 引言
文本情感分析可以帮助企业准确地分析用户对产品各个方面的评价
- 为企业制定详细产品更新策略
- 提供有效参考意见。细粒度的情感分析方法
- 因其在对话系统、在线评论和社交网络等现实场景中的广泛应用而受到学术界和业界的关注和兴趣<sup>［1］</sup>。方面级情感分类（aspectlevelsentimentclassification
- ASC）<sup>［2］</sup>是一种细粒度的情感分析任务
- 它旨在确定一个句子中方面词的情感极性（如积极、消极、中性）。一个句子可能含有多个方面词
- 且每个方面词的情感极性可能不同
- 所以需要指定目标方面才能判断相应的情感极性。
近年来
- 深度学习通过构建神经网络自动进行学习提取特征
- 在情感分析领域展现出良好的性能<sup>［3］</sup>。基于 BERT<sup>［4］</sup>等的预训练模型（pretrainedmodels
- PTM）就是其中最先进的模型之一
- 已被证明在 GLUE基准测试<sup>［5］</sup>上具有最先进的性能
- 包括文本分类。BERT是一个在维基百科大型文本语料库中预先训练过的语言模型
- 它特殊的结构允许对有监督的 ASC等下游任务进行微调。虽然 PTM从大型语料库中获取一般语言知识
- 本身已经包含了很丰富的语法语义知识
- 但如何有效地将其知识适应下游任务仍然是一个关键问题<sup>［6］</sup>。由于维基百科文章内容客观陈述的多
- 而带情感的主观评论少
- 导致BERT模型对情感方面的内容学习不够
- 再加上通常用于 ASC分析的数据集都只有少量的训练样本
- 使得原本就复杂的 ASC任务依然面临着严峻的挑战<sup>［7］</sup>。另外
- ASC任务不仅缺乏带有标签的训练数据
- 还存在复杂句问题（例如对比情绪句、内隐情绪句和具有误导性的中性评论）
- 如表 1所示。例如评论“airhashigherresolutionbutthefontsaresmall．”
- 这个句子就存在两个目标方面：“resolution”“fonts”和相互对立的情绪极性
- “higher”为积极
- “small”为消极
- 在评论“Thewaiterpourewateronmyhandandwalkedaway．”中并不包含情感词
- 但面向目标方面“waiter”很明显呈现消极
- 而评论“Theservicewatypicalshortorder
- dinnertype．”表述非常隐晦
- 面向目标方面“service”情感极性为中性。以上这些复杂句都超出了现有模型的学习能力<sup>［8］</sup>。

### 5.3 检索式

- **NP-1**
  - `(all:"dynamic weighted sampling" OR all:"weighted random sampling") AND (all:"contrastive sentences" OR all:"contrastive learning data")`（arxiv；零命中）
  - `(all:"weighted random sampler" OR all:"weighted random sampling") AND (all:"class imbalance" OR all:"minority class")`（arxiv；有命中）
  - `(all:"minority oversampling" OR all:"random oversampling") AND (all:"class imbalance" OR all:"imbalanced data")`（arxiv；部分成功）
- **NP-2**
  - `(all:"aspect-level sentiment classification" OR all:"aspect-based sentiment analysis") AND (all:"relative position attention" OR all:"BERT")`（arxiv；执行失败）
  - `(all:"relative position self-attention" OR all:"relative positional encoding")`（arxiv；not_run）
  - `(all:"aspect-level sentiment classification" OR all:"aspect-based sentiment analysis") AND (all:"multi-task learning" OR all:"joint learning")`（arxiv；not_run）
- **NP-3**
  - `(all:"aspect-level sentiment classification" OR all:"aspect-based sentiment analysis") AND (all:"label smoothing" OR all:"label smoothing regularization")`（arxiv；执行失败）
  - `(all:"label smoothing" OR all:"confidence penalty") AND (all:"overconfident predictions" OR all:"calibration")`（arxiv；not_run）
  - `(all:"neutral sentiment" OR all:"neutral class") AND (all:"sentiment classification" OR all:"sentiment analysis")`（arxiv；not_run）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |

### 5.5 元数据核验来源

arxiv

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 1 轮检索计划，生成 8 张原始证据卡；Validator 通过 7 张，报告采用 7 张，拒绝 1 张。

### 6.2 相关文献

### card_5d3ccd2ace6d94360e7096ef · Contrastive Representation-Guided Genetic Minority Oversampling for Imbalanced Time-Series Classification

- 查新点：NP-1
- 主要贡献：提出 FreMGP，一种面向不平衡时间序列分类的频域表示引导多树遗传编程过采样方法；通过对比学习构建类别判别表示空间，并引导进化搜索生成具有代表性且多样的少数类合成样本。
- 相关性：0.91
- 置信度：0.98
- 来源：
  - Contrastive Representation-Guided Genetic Minority Oversampling for Imbalanced Time-Series Classification：https://arxiv.org/pdf/2608.22804
    - 引文：classification, where each individual represents a set of synthetic samples for the minority class.<br>A frequency-domain class-discriminative representation module based on contrastive learning is also developed, guiding the evolutionary search toward high-quality synthetic time-series samples. Experiments on imbalanced time-series datasets demonstrate that FreMGP outperforms existing oversampling methods and consistently improves the performance of different classifiers, including both general machine learning and deep learning models.
    - 位置：artifact parsed_5e4dc412c9593191a00017e2 chars:3207-3747
  - Contrastive Representation-Guided Genetic Minority Oversampling for Imbalanced Time-Series Classification：https://arxiv.org/pdf/2608.22804
    - 引文：We develop a representation-guided two-stage fitness evaluation method and corresponding genetic operators. The fitness function evaluates generated samples in the learned representation space and considers both the similarity to existing minority-class samples and the diversity of the generated sample set. This fitness function guides the evolutionary search toward samples that are close to the minority-class region in the learned representation space while ensuring sufficient diversity of the generated samples.
    - 位置：artifact parsed_5e4dc412c9593191a00017e2 chars:8516-9034

### card_6244e97d44eaff9c4589d128 · Mitigating The Effect of Class Imbalance in Data with Hierarchical and Dependable Structure

- 查新点：NP-1
- 主要贡献：提出 Hierarchy-Aware RoBERTa 框架，通过可学习的父类嵌入显式纳入 CWE 层级结构；实验显示该方法无需数据增强即可提升分类表现，并改善少数类表现。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - Mitigating The Effect of Class Imbalance in Data with Hierarchical and Dependable Structure：https://arxiv.org/pdf/2607.11994
    - 引文：Classifying cybersecurity vulnerabilities using the Common Weakness Enumeration (CWE) taxonomy is challenging due to extreme class imbalance and strong hierarchical dependencies among weakness categories. Although oversampling techniques such as Synthetic Minority Oversampling Technique (SMOTE) and Adaptive Synthetic Sampling (ADASYN) are widely adopted to mitigate class imbalance, their effectiveness for hierarchical CWE text classification remains largely unexplored. This paper proposes a Hierarchy-Aware RoBERTa framework that explicitly incorporates CWE structural information through learnable parent-class embeddings, preserving taxonomic consistency. Our experiments demonstrate that synthetic interpolation in high-dimensional embedding spaces violates the inherent parent-child
    - 位置：artifact abs_97684f768be1731f20c6942e chars:0-791
  - Mitigating The Effect of Class Imbalance in Data with Hierarchical and Dependable Structure：https://arxiv.org/pdf/2607.11994
    - 引文：constraints of the CWE hierarchy, offering only marginal benefits for classical ML models while consistently degrading deep learning architectures. Evaluated on a CWE Research Concept dataset, the proposed model achieves a weighted F1-score of 0.76 without data augmentation, outperforming all baselines with notable gains on minority classes, including the Class category whose F1-score improved from 0.40 to 0.60 over the BERT baseline. Our results suggest that hierarchy-aware representation learning is a more principled alternative to oversampling for structured vulnerability classification.
    - 位置：artifact abs_97684f768be1731f20c6942e chars:792-1389

### card_64da19d1dfe63c96e6359324 · ZeroR@CHiPSAL 2026: Two-Stage Vision-Language Adaptation with Contrastive Learning for Nepali Meme Classification

- 查新点：NP-1
- 主要贡献：提出面向尼泊尔语 meme 仇恨言论与情感分类的两阶段视觉语言模型适配方案，结合 LoRA 微调、监督式 InfoNCE 对比微调，并通过少数类过采样、图像增强和 focal loss 处理类别不平衡。
- 相关性：0.82
- 置信度：0.98
- 来源：
  - ZeroR@CHiPSAL 2026: Two-Stage Vision-Language Adaptation with Contrastive Learning for Nepali Meme Classification：https://arxiv.org/pdf/2607.28637
    - 引文：This paper presents our system for the CHiPSAL 2026 shared task on multimodal hate speech and sentiment detection in Nepali memes. We address both subtasks: binary hate speech classification and three-class sentiment analysis. Our approach adapts the Robust Adaptation of Hateful Meme Detection (RA-HMD) framework using Qwen3-VL-8B-Instruct, a state-of-the-art vision-language model with native Devanagari support. We employ a two-stage training pipeline: (1) LoRA fine-tuning with an MLP projection head for generative classification, and (2) contrastive backbone fine-tuning with supervised InfoNCE loss. We handle class imbalance through minority oversampling, image augmentation, and focal loss. At inference, we ensemble Stage 1 token probabilities with Stage 2 classifier scores using
    - 位置：artifact abs_bff833fcf2ed4547632991b3 chars:0-790

### card_4088ffc82ffc5dffb63ef48c · Two-Stage Fine-Tuning of ResNet50 for High-Sensitivity Melanoma Detection on Dermoscopic Images

- 查新点：NP-1
- 主要贡献：提出并评估用于皮肤镜图像二分类黑色素瘤检测的 ResNet50 两阶段微调方法，并在训练集上采用随机过采样处理类别不平衡。
- 相关性：0.88
- 置信度：0.98
- 来源：
  - Two-Stage Fine-Tuning of ResNet50 for High-Sensitivity Melanoma Detection on Dermoscopic Images：https://arxiv.org/pdf/2606.17504
    - 引文：Melanoma is the most dangerous form of skin cancer with five-year survival rates exceeding 99% when detected early but falling sharply once the disease spreads. This paper proposes and evaluates a two-stage fine-tuning approach for ResNet50 applied to binary melanoma classification on dermoscopic images. The core challenges addressed are class imbalance and suboptimal transfer learning from single-stage fine-tuning. After stratified train/validation/test splitting, random oversampling was applied exclusively to the training set to achieve a 1:1 class balance. Stage 1 trained only the classification head with the ResNet50 base frozen, while Stage 2 fine-tuned all layers jointly at a low learning rate of 1e-5 to prevent catastrophic forgetting of learned visual features. On an independent
    - 位置：artifact abs_dae69859528397ddfda4ee03 chars:0-797

### card_16763296426e66e2b8d8559e · Improving IoT Intrusion Detection Through SMOTE-Based Oversampling and Extended Multi-Model Evaluation on Side-Channel Power Data

- 查新点：NP-1
- 主要贡献：针对 IoT 侧信道功耗数据中的严重类别不平衡，使用 SMOTE 对数据集进行过采样，并在平衡数据上评估多种分类算法；结果显示平衡处理有助于可靠检测少数攻击类别。
- 相关性：0.88
- 置信度：0.98
- 来源：
  - Improving IoT Intrusion Detection Through SMOTE-Based Oversampling and Extended Multi-Model Evaluation on Side-Channel Power Data：https://arxiv.org/pdf/2606.00161
    - 引文：The detection of intrusions in IoT-based networks poses challenges that cannot be overcome using traditional machine learning methods. Perhaps the biggest of them is related to the presence of a class imbalance in the side-channel dataset, where the number of samples in the normal class compared to the attacks can reach a ratio of 75,964 to 1. Such an aspect is addressed by Dominguez et al. through the proof of concept of power-based intrusion detection. Unfortunately, neither the authors attempt to cope with the problem of imbalance nor do they assess the classifier performance using a balanced training set. In the current paper, both aspects will be handled at once. First, a Synthetic Minority Oversampling Technique (SMOTE) was performed on all nine possible datasets extracted from the
    - 位置：artifact abs_6233ebc9d7454663aa3a4723 chars:0-798
  - Improving IoT Intrusion Detection Through SMOTE-Based Oversampling and Extended Multi-Model Evaluation on Side-Channel Power Data：https://arxiv.org/pdf/2606.00161
    - 引文：with confusion matrices, F1 heatmaps, and ROC curves show that minority attack classes, especially those with combined M+L infections, are detected reliably only when using SMOTE balance. Feature importance analysis indicates the latest time steps as the most important predictor signals out of 60 steps in a power window.
    - 位置：artifact abs_6233ebc9d7454663aa3a4723 chars:1596-1918

### card_716c9c0945dcb4a4a206b8f2 · Reliability-Aware Ensemble Classification Under Class Imbalance: A Calibration Study on Liquid-Based Cervical Cytology

- 查新点：NP-1
- 主要贡献：本文在真实且类别不平衡的液基宫颈细胞学数据集上，开展结合类别不平衡处理、后验温度校准与小型软投票集成的实证研究，并在原生四分类任务中评估模型可靠性。
- 相关性：0.78
- 置信度：0.99
- 来源：
  - Reliability-Aware Ensemble Classification Under Class Imbalance: A Calibration Study on Liquid-Based Cervical Cytology：https://arxiv.org/pdf/2607.09837
    - 引文：The contribution of this paper is a focused empirical study of two reliability levers, class-imbalance<br>handling via weighted sampling and post-hoc calibration via temperature scaling, on this dataset, together<br>with a comparison of individual models against small soft-voting ensembles (Hybrid-2, Hybrid-3).<br>Consistent with prior work showing that neural networks are often poorly calibrated even when accurate,<br>calibration is evaluated separately from discrimination throughout, using a calibration subset that is held<br>out from both model training and final evaluation to avoid overstating calibration quality.
    - 位置：artifact parsed_29a186d432cbc1a89538e98b chars:4221-4831
  - Reliability-Aware Ensemble Classification Under Class Imbalance: A Calibration Study on Liquid-Based Cervical Cytology：https://arxiv.org/pdf/2607.09837
    - 引文：Class imbalance was addressed during training using a WeightedRandomSampler with inverse class-<br>frequency sampling weights, so that minority classes (particularly SCC) are sampled more frequently per<br>epoch than their raw frequency in the dataset. This changes each sample's sampling probability during<br>training; it does not alter the underlying dataset or its true class distribution, which is reported separately in<br>Table 1 alongside the sampling weights it implies.
    - 位置：artifact parsed_29a186d432cbc1a89538e98b chars:14192-14659

### card_9d4d3a73ceac3fb77dde4ffa · An Extensive Evaluation of Machine Learning and Deep Learning Approaches for Sentiment Analysis: Insights from Amazon Customer Reviews

- 查新点：NP-1
- 主要贡献：比较五种传统机器学习分类器与六种深度学习架构在亚马逊评论三分类情感分析中的表现，并评估原始不平衡数据与随机过采样平衡数据上的结果。
- 相关性：0.78
- 置信度：0.98
- 来源：
  - An Extensive Evaluation of Machine Learning and Deep Learning Approaches for Sentiment Analysis: Insights from Amazon Customer Reviews：https://arxiv.org/pdf/2611.16201
    - 引文：The rapid growth of user-generated text on online platforms creates opportunities for understanding customer opinion and supporting data-driven decisions. This study compares five traditional machine learning classifiers (Random Forest, Logistic Regression, Bernoulli Naive Bayes, Linear Support Vector Classifier, and Multinomial Naive Bayes) and six deep learning architectures (LSTM, Bi-LSTM, GRU, RNN, Attention, and FastText) for three-class sentiment classification of 568,454 Amazon Fine Food Reviews. Machine learning models used Bag-of-Words (BoW) and TF-IDF features limited to 5,000 terms; deep learning models used learned embeddings over a 20,000-word vocabulary. Models were evaluated on the original imbalanced data and on a random-oversampled balanced set of 1,070,469 reviews, using
    - 位置：artifact abs_4d2dbf3e07e0919bbb0e678c chars:0-799

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 7 | 有证据 |
| NP-2 | 0 | 0 Card |
| NP-3 | 0 | 0 Card |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-2 | T-1 | completed | 0 |
| NP-3 | T-1 | completed | 0 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 8 | 8 | 20 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 8 |
| Validator 通过卡 | 7 |
| 最终 accepted 卡 | 7 |
| 拒绝记录 | 1 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_f8bd21c97a7f7d208b2e67bf | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有卡片对相关文献的判断均未能确认目标特征的完整机制。部分材料显示其他研究采用过采样、类别加权损失或类别加权随机采样；其中一篇明确使用类别逆频率权重进行随机抽样，但未确认权重动态更新，也未涉及对比句与非对比句这一类别划分。其余卡片多为 unknown，且依据摘要或局部片段，不能将未提及视为不存在。现有证据既不能证明有单篇文献披露目标特征的完整组合，也不足以据此认定该组合具有新颖性；关键差异仍待核实。 | semantic_evidence | 0 | 24 |
| NP-2 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |
| NP-3 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_5d3ccd2ace6d94360e7096ef | completed | partially_usable | 已读摘要、引言及方法部分可用于有限比较：该文明确描述了面向不平衡时间序列的少数类合成过采样，并详述了对比表示学习、遗传编程生成及适应度引导的演化搜索。已读内容未确认按对比句与非对比句类别分布设置样本权重并进行动态加权随机采样；这些材料也不足以据此判断整篇文献是否涉及该机制。 |
| card_6244e97d44eaff9c4589d128 | completed | partially_usable | 已读摘要及正文片段可用于比较该文对类别不平衡的处理：文中讨论并实验评估 SMOTE、ADASYN 过采样，并提出利用可学习父类嵌入的层级感知分类模型；这些材料未确认按对比句与非对比句类别分布设置样本权重，也未披露据此进行动态加权随机采样的机制。 |
| card_64da19d1dfe63c96e6359324 | completed | partially_usable | 已读摘要及方法部分可确认该文采用少数类过采样、图像增强和 focal loss 处理类别不平衡，并说明 focal loss 使用按类别频率设定的类别权重；对比学习部分则描述按标签抽取正、负样本。已读内容未确认其按对比句与非对比句类别设置样本权重并据此进行动态加权随机采样，因此只能用于有限比较，不能据此推及未读全文。 |
| card_4088ffc82ffc5dffb63ef48c | completed | usable | 已读摘要及正文片段确认该文针对训练集类别不平衡采用随机过采样，并将训练集平衡至1:1；正文还说明先划分数据集、仅对训练集过采样以避免跨集合重复。已读材料可用于比较其类别平衡处理机制，但未见按类别设置样本权重或动态加权随机采样的描述；这些片段不足以判断全文是否另有相关机制。 |
| card_16763296426e66e2b8d8559e | completed | partially_usable | 已读材料明确说明该文针对类别不平衡采用 SMOTE，在训练集生成少数类合成样本并将类别分布平衡；因此可用于比较其处理类别不平衡的机制。已读内容未显示按类别设置样本权重或动态加权随机采样，故不能据此确认这些机制是否存在于全文其他部分。 |
| card_716c9c0945dcb4a4a206b8f2 | completed | usable | 已读材料明确说明该文在训练中使用 WeightedRandomSampler，并按类别逆频率设置权重，使少数类别样本每轮被抽取得更频繁；因此可用于比较类别加权随机采样这一部分机制。材料所述对象是宫颈细胞学类别，未确认其采用动态权重更新，也未涉及对比句与非对比句的类别设置，故不能据此确认完整特征。 |
| card_9d4d3a73ceac3fb77dde4ffa | completed | partially_usable | 已读摘要确认该研究在原始不平衡数据与随机过采样后的平衡数据上评估分类模型，并报告过采样数据集规模；因此可用于有限比较其处理类别不平衡的做法。摘要未说明按类别设置样本权重，也未披露动态加权随机采样机制，不能据此判断全文是否涉及这些机制。 |

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | complete | passed | — |
| NP-2 | unavailable | passed | — |
| NP-3 | unavailable | passed | — |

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
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| provider.request | NP-2；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-2；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-2；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-2；T-1 | execution.unknown | A tool operation failed; successful observations from this task remain available. | incomplete | manual |
| — | NP-2；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| provider.request | NP-3；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-3；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-3；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-3；T-1 | execution.unknown | A tool operation failed; successful observations from this task remain available. | incomplete | manual |
| — | NP-3；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-1 | review.missing_features | stop | not_requested | — | An explicit execution budget denial prevents automatic continuation. |
| 1 | NP-2 | evidence.missing | stop | not_requested | — | Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding. |
| 1 | NP-3 | evidence.missing | stop | not_requested | — | Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 比较证据不足，尚不能作出新颖性判断

提出动态加权采样方法，以缓解训练数据中对比句稀缺的问题并增加模型学习对比句特征的机会。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有卡片对相关文献的判断均未能确认目标特征的完整机制。部分材料显示其他研究采用过采样、类别加权损失或类别加权随机采样；其中一篇明确使用类别逆频率权重进行随机抽样，但未确认权重动态更新，也未涉及对比句与非对比句这一类别划分。其余卡片多为 unknown，且依据摘要或局部片段，不能将未提及视为不存在。现有证据既不能证明有单篇文献披露目标特征的完整组合，也不足以据此认定该组合具有新颖性；关键差异仍待核实。  
**置信度：** 0.91  
**报告摘要：** 已有研究以过采样、类别加权或加权随机抽样等方式应对类别不平衡。例如，相关工作分别采用遗传编程生成少数类时间序列样本、SMOTE/ADASYN合成样本，以及按类别逆频率设置权重进行随机抽样；这些研究的任务对象和具体机制与本查新点并不完全相同。现有材料尚未核实是否有文献针对对比句与非对比句设置样本权重、在训练中动态更新权重并据此随机采样。因此，当前证据不足以判断该完整机制是否已有披露，也不足以作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_c3f4706fc46d8649618d57db：已读摘要、引言及方法部分可用于有限比较：该文明确描述了面向不平衡时间序列的少数类合成过采样，并详述了对比表示学习、遗传编程生成及适应度引导的演化搜索。已读内容未确认按对比句与非对比句类别分布设置样本权重并进行动态加权随机采样；这些材料也不足以据此判断整篇文献是否涉及该机制。
F1：已读方法部分说明该文以遗传编程生成少数类时间序列样本，并通过对比表示空间中的相似度、多样性及演化适应度引导搜索；这些内容没有确认按对比句与非对比句类别分布设定样本权重并据此动态加权随机采样，故该特征关系无法判断。 (cards: card_5d3ccd2ace6d94360e7096ef)
  - wrk_c32c0c0ab0f83d89c0bd3cef：已读摘要及正文片段可用于比较该文对类别不平衡的处理：文中讨论并实验评估 SMOTE、ADASYN 过采样，并提出利用可学习父类嵌入的层级感知分类模型；这些材料未确认按对比句与非对比句类别分布设置样本权重，也未披露据此进行动态加权随机采样的机制。
F1：已读正文说明该文在训练集上采用 SMOTE、ADASYN 生成合成少数类样本，并以可学习父类嵌入纳入层级信息；这些机制没有确认按对比句与非对比句类别分布设定样本权重并进行动态加权随机采样。现有片段不足以判断该文其他部分是否披露该特征。 (cards: card_6244e97d44eaff9c4589d128)
  - wrk_f5feeb812528788c07e401eb：已读摘要及方法部分可确认该文采用少数类过采样、图像增强和 focal loss 处理类别不平衡，并说明 focal loss 使用按类别频率设定的类别权重；对比学习部分则描述按标签抽取正、负样本。已读内容未确认其按对比句与非对比句类别设置样本权重并据此进行动态加权随机采样，因此只能用于有限比较，不能据此推及未读全文。
F1：已读方法部分确认该文通过复制少数类样本平衡类别频数，并在情感任务中使用逆类别频率权重的 focal loss；对比学习部分另按标签抽取正、负样本。材料没有确认这些权重用于动态加权随机采样，也未确认其针对对比句与非对比句类别，因此不足以判断该特征是否披露。 (cards: card_64da19d1dfe63c96e6359324)
  - wrk_a53b1b65d7ec50cc48091c2b：已读摘要及正文片段确认该文针对训练集类别不平衡采用随机过采样，并将训练集平衡至1:1；正文还说明先划分数据集、仅对训练集过采样以避免跨集合重复。已读材料可用于比较其类别平衡处理机制，但未见按类别设置样本权重或动态加权随机采样的描述；这些片段不足以判断全文是否另有相关机制。
F1：摘要及正文片段确认作者在训练集采用随机过采样实现类别平衡，但未确认按类别设置样本权重或据此进行动态加权随机采样的机制；现有材料不足以判断该特征是否披露。 (cards: card_4088ffc82ffc5dffb63ef48c)
  - wrk_4fa175aa1058200f4cab5c20：已读材料明确说明该文针对类别不平衡采用 SMOTE，在训练集生成少数类合成样本并将类别分布平衡；因此可用于比较其处理类别不平衡的机制。已读内容未显示按类别设置样本权重或动态加权随机采样，故不能据此确认这些机制是否存在于全文其他部分。
F1：原文说明该文在训练集上以 SMOTE 合成少数类样本并实现类别平衡，确认其采用过采样处理类别不平衡；但已读材料没有说明按类别设置样本权重或据此进行动态加权随机采样，无法判断该特征的关键机制。 (cards: card_16763296426e66e2b8d8559e)
  - wrk_6d5d5151f1e2aeff47429ba2：已读材料明确说明该文在训练中使用 WeightedRandomSampler，并按类别逆频率设置权重，使少数类别样本每轮被抽取得更频繁；因此可用于比较类别加权随机采样这一部分机制。材料所述对象是宫颈细胞学类别，未确认其采用动态权重更新，也未涉及对比句与非对比句的类别设置，故不能据此确认完整特征。
F1：原文明确采用 WeightedRandomSampler，并以类别逆频率权重提高少数类别样本的训练抽样概率，确认了按类别设置权重并随机重采样这一部分机制。已读材料未说明权重是否动态更新，且其类别并非对比句与非对比句，因此这些必要条件仍未确认。 (cards: card_716c9c0945dcb4a4a206b8f2)
  - wrk_dc261912b1c8ffce7d7e73ba：已读摘要确认该研究在原始不平衡数据与随机过采样后的平衡数据上评估分类模型，并报告过采样数据集规模；因此可用于有限比较其处理类别不平衡的做法。摘要未说明按类别设置样本权重，也未披露动态加权随机采样机制，不能据此判断全文是否涉及这些机制。
F1：摘要明确提到对原始不平衡数据进行随机过采样并评估平衡数据集，但未说明按类别设置样本权重或据此进行动态加权随机采样；因此无法确认该特征的关键机制，方法归属也无法由已读材料确定。 (cards: card_9d4d3a73ceac3fb77dde4ffa)

**原文核验证据：**
  - rev_ev_07aaca14d5973ac9410a323f · wrk_c3f4706fc46d8649618d57db · parsed_5e4dc412c9593191a00017e2 [0, 8000): 

Contrastive Representation-Guided Genetic Minority Oversampling for Imbalanced Time-Series Classification



Wenbin Pei

  
Yunrong Hao

  
Zhen Liu

  
Guan Wang

  
Bing Xue

  


  
Yiu-Ming Cheung

  


  


  
Qiang Zhang

  


Thanks: This work was supported in part by the National Key Research and Development Program of China under grant 2024YFA1012700, the National Natural Science Foundation of China under grants 62206041, 12371516 and U21A20491, and the NSFC-Liaoning Province United Foundation under grant U1908214, the 111 Project under grant D23006, the Liaoning Revitalization Talents Program under grant XLYC2008017, and China University Industry-University-Research Innovation Fund under grants 2022IT174, Natural Science Foundation of Liaoning Province under grant 2023-BSBA-030, and an Open Fund of National Engineering Laboratory for Big Data System Computing Technology under grant SZU-BDSC-OF2024-09. (Corresponding author: Zhen Liu.)


Thanks: Wenbin Pei and Yunrong Hao are with the School of Computer Science and Technology, Dalian University of Technology, Dalian 116024, China; Key Laboratory of Social Computing and Cognitive Intelligence (Dalian University of Technology), Ministry of Education, Dalian 116024, China (e-mail: peiwenbin@dlut.edu.cn; haoyunrong@mail.dlut.edu.cn).

Thanks: Zhen Liu is with the College of Computing and Data Science, Nanyang Technological University, Singapore (e-mail: zhen.liu@ntu.edu.sg).

Thanks: Guan Wang is with the School of Mechanics and Aerospace Engineering, Dalian University of Technology, Dalian 116024, China (e-mail: guanwang@dlut.edu.cn).

Thanks: Bing Xue is with the School of Engineering and Computer Science, Victoria University of Wellington, PO Box 600, Wellington 6140, New Zealand (e-mails: bing.xue@ecs.vuw.ac.nz).

Thanks: Yiu-Ming Cheung is with the Department of Computer Science, Hong Kong Baptist University, Hong Kong, SAR, China (e-mail: ymc@comp.hkbu.edu.hk).

Thanks: Qiang Zhang is with the School of Computer Science and Technology,
Dalian University of Technology, Dalian 116024, China;
Key Laboratory of Social Computing and Cognitive Intelligence
(Dalian University of Technology), Ministry of Education, Dalian 116024, China;
and also with the National and Local Joint Engineering Laboratory of Computer Aided Design,
Dalian University, Dalian 116622, China
(e-mail: zhangq@dlut.edu.cn).



Abstract

    
Real-world time-series classification tasks often exhibit class imbalance, which can be extremely severe in some applications. To avoid training biased classifiers on imbalanced data, sampling is one of the most popular data pre-processing techniques because of its classifier-agnostic nature. However, due to the complex temporal dependencies in original time-series data and the scarcity of minority-class samples, existing sampling methods, including interpolation-based oversampling methods and deep learning-based generative models, usually suffer from limited generalization and poor diversity when generating new time-series samples. This paper proposes a Frequency-domain representation-guided Multi-tree Genetic Programming-based oversampling approach (FreMGP) to imbalanced time-series classification, where each individual represents a set of synthetic samples for the minority class.
A frequency-domain class-discriminative representation module based on contrastive learning is also developed, guiding the evolutionary search toward high-quality synthetic time-series samples. Experiments on imbalanced time-series datasets demonstrate that FreMGP outperforms existing oversampling methods and consistently improves the performance of different classifiers, including both general machine learning and deep learning models.

  



Index Terms: 
Imbalanced Time-Series Classification, Sampling, Multi-Tree Strongly-typed Genetic Programming, Representation Learning.




I Introduction



Many real-world applications generate substantial amounts of time-series data. To make sense of such data, time-series classification (TSC) has emerged as an important machine learning task that aims to assign predefined labels to sequential data based on its temporal patterns [40].
To date, numerous classification algorithms, e.g., Hydra [9] and spectral-aware reservoir computing (SARC) [37], have been proposed for TSC, while most of them implicitly assume a balanced data distribution across different classes. However, in many applications, such as fault detection [52], medical diagnosis [31], and economics [35], time-series data is naturally imbalanced, posing a challenge to conventional TSC algorithms. Note that data imbalance can bias classifiers toward the majority class and weaken their ability to recognize minority-class samples that usually are of particular interest [51].




Data sampling [6] is one of the most popular techniques to address the class imbalance issue due to its classifier-agnostic nature. To rebalance data distribution, traditional interpolation-based oversampling methods, such as the synthetic minority over-sampling technique (SMOTE) [4] and its variants [15, 6], generate a number of synthetic samples by interpolating between minority-class samples and their neighbors. However, as these sampling methods were developed for tabular imbalanced data rather than time-series data, they are unable to capture the complex temporal patterns inherent in time series [59]. In the literature, to handle imbalanced time-series data, the temporal-oriented synthetic minority oversampling technique (T-SMOTE) [59] incorporates temporal characteristics during sample generation. Nevertheless, it still depends on local interpolation, which may limit the ability to preserve discriminative local variations [26] and frequency-domain characteristics in time series [53]. Furthermore, deep learning-based generative models, such as generative adversarial networks (GANs) [28], variational autoencoders (VAEs) [11], and diffusion-based models [57], have demonstrated their effectiveness in generating time-series data. Despite their strong data modeling capabilities, these methods typically demand a large number of training samples to accurately learn the complex temporal dependencies in time-series data [18]. Unfortunately, from a practical perspective, this is not always workable because time-series samples in the minority class are usually scarce, resulting in limited generalization and poor diversity when generating new data [18, 21].




Genetic programming (GP) offers a solution for generating data [44, 45]. Unlike black-box generative models, GP individuals are tree-structured, combining function and terminal nodes to form diverse mathematical expressions, each of which can be regarded as a time-series sample. More importantly, GP automatically learns complex transformations from the learned time-series data, allowing it to produce synthetic time-series samples that preserve the intricate temporal dependencies essential for time-series classification. However, it remains challenging for GP to generate high-quality, diverse time-series data when only a limited number of minority-class samples are available in an imbalanced time-series classification (ITSC) task. Therefore, it is necessary to investigate the potential of GP for oversampling time series in ITSC. In this paper, we propose a Frequency-domain representation-guided Multi-tree Genetic Programming-based oversampling approach (FreMGP), which learns a frequency-domain class-discriminative representation space and uses it to guide the evolutionary oversampling process.
Moreover, FreMGP adopts a multi-tree GP representation, where each individual generates a set of synthetic samples for one minority class rather than a single sample.




The main contributions of this paper are summarized as follows:





• 

We design a frequency-domain contrastive representation learning module. It uses prototype-guided contrastive learning to construct a class-discriminativ
  - rev_ev_47f1a6ea646cd214a3364499 · wrk_c3f4706fc46d8649618d57db · parsed_5e4dc412c9593191a00017e2 [8000, 16000): e representation space. This provides a reliable representation space for evaluating the quality of generated synthetic samples.




• 

We design a novel multi-tree GP structure, for which both the terminal set and the function set are specifically designed, to represent frequency-domain time-series samples for oversampling. This enables a set of synthetic minority-class samples to be generated within a single GP individual, making it easy to evaluate the overall diversity of the generated sample set.




• 

We develop a representation-guided two-stage fitness evaluation method and corresponding genetic operators. The fitness function evaluates generated samples in the learned representation space and considers both the similarity to existing minority-class samples and the diversity of the generated sample set. This fitness function guides the evolutionary search toward samples that are close to the minority-class region in the learned representation space while ensuring sufficient diversity of the generated samples.










II Background



II-A Frequency-domain Contrastive Representation Learning



Representation learning aims to transform raw data into an embedding space, where samples can be represented by compact and informative feature vectors [2].
Given  L  as the sequence length, for a time-series sample  \mathbf{x}_{i}\in\mathbb{R}^{L} ,
a representation encoder  f_{\theta}(\cdot)  maps it to a feature vector:




	
 \mathbf{h}_{i}=f_{\theta}(\mathbf{x}_{i}), 	
	
(1)	


where  \mathbf{h}_{i}  is the learned representation of  \mathbf{x}_{i} . For classification tasks, a desirable representation space is expected to preserve class-related information, so that samples from the same class are close to each other while samples from different classes are clearly separated.




Fig. 1: An illustration of supervised contrastive learning in the embedding space. Samples from the same class as the anchor form positive pairs and are pulled closer, while samples from different classes form negative pairs and are pushed apart.


Contrastive learning [5, 23] is a common representation learning paradigm that learns representations by comparing positive and negative sample pairs. Positive pairs are encouraged to be close in the embedding space, while negative pairs are pushed apart. When class labels are available, supervised contrastive learning can use label information to construct positive and negative pairs [30]. As illustrated in Fig. 1, samples from the same class as the anchor are treated as positive pairs, while samples from different classes are treated as negative pairs.
A common supervised contrastive learning objective is defined as [30]:




	
 \mathcal{L}_{\mathrm{com}}=\sum_{i=1}^{B}\frac{-1}{|\mathcal{P}(i)|}\sum_{p\in\mathcal{P}(i)}\log\frac{\exp(\mathbf{z}_{i}^{\top}\mathbf{z}_{p}/\tau)}{\sum_{j=1,\,j\neq i}^{B}\exp(\mathbf{z}_{i}^{\top}\mathbf{z}_{j}/\tau)}, 	
	
(2)	


where  B  denotes the batch size,  i  denotes the index of an anchor sample,  \mathcal{P}(i)  denotes the set of positive sample indices that share the same class label as  \mathbf{x}_{i}  while excluding the anchor itself,  \mathbf{z}_{i}  is the normalized projection of the representation  \mathbf{h}_{i} , and  \tau  is a temperature parameter.




For time-series data, representations can be learned from either the time domain or the frequency domain [12, 54]. Compared with raw time-domain data, frequency-domain features provide a complementary view and help capture global patterns of time series. In particular, magnitude spectra are less sensitive to temporal shifts [43], which is useful for learning stable representations.
Therefore, in this work, contrastive representation learning in the frequency domain is used to construct a representation space. The learned space provides compact feature representations for time-series samples and is later used to evaluate generated samples during evolutionary oversampling.






II-B Multi-Tree and Strongly-Typed Genetic Programming



Inspired by biological evolution, GP is an evolutionary algorithm that automatically evolves executable computer programs, typically represented as tree structures. In standard GP, an individual contains only one tree.




Multi-Tree Genetic Programming (MTGP)



MTGP extends the standard GP by allowing multiple trees within an individual [34]. An individual in MTGP can be represented as  \mathcal{T}=\{T_{1},T_{2},\ldots,T_{M}\} , where  T_{m}  denotes the  m -th tree in the individual, and  M  is the number of trees in this individual.






Strongly-typed Genetic Programming (STGP)



Different from standard GP, STGP enforces data type constraints on functions and terminals to construct strongly-typed trees [41]. In STGP, each terminal is assigned predefined data types, and correspondingly, each function has specified types for its arguments and the returned value. This restriction eliminates invalid trees, thereby reducing the search space.




In this work, MTGP is employed to enable each individual to represent a set of synthetic frequency-domain time-series samples, each of which is represented by a strongly-typed tree adhering to predefined type constraints.








II-C Related Works



Imbalanced Time-Series Classification



ITSC refers to the task of classifying time-series data into categories where the number of samples across different classes is imbalanced. Commonly used traditional classifiers mainly include multilayer perceptron (MLP) [8], Random Forest [17], and distance-based methods such as k-nearest neighbors with dynamic time warping [49]. To date, deep learning has significantly advanced the field [27], with numerous deep models proposed to automatically learn temporal dependencies, including long short-term memory (LSTM) networks [38], temporal convolutional networks (TCNs) [58], and attention-based Transformers [29].




To address the class imbalance issue in ITSC, cost-sensitive learning has been used to improve performance on the minority class by assigning higher costs to the misclassification of minority-class instances [14, 58, 52].
However, these cost-sensitive methods require cost matrices that are often pre-designed by humans.
Sampling[6] is another popular family of techniques to address the class imbalance issue due to its classifier-agnostic nature.
Sampling methods mainly include undersampling and oversampling [59, 18, 45]. Compared with undersampling, oversampling rebalances the class distribution by generating additional minority-class samples while retaining the original training data.






Existing Oversampling Methods



The simplest oversampling is random oversampling (ROS) [1], which simply duplicates some existing minority-class samples at random. Although ROS is simple to implement, it does not introduce new information and frequently results in overfitting. To introduce diversity, SMOTE [4] generates synthetic minority-class samples through linear interpolation between neighboring minority-class instances. Several SMOTE variants have been developed with different sampling and generation strategies, including Borderline-SMOTE [20], adaptive synthetic sampling approach (ADASYN) [22], and grouping-based SMOTE (GB-SMOTE) [46]. However, these methods were primarily designed for tabular imbalanced data and do not explicitly account for the temporal characteristics of time series [59]. For time-series data, T-SMOTE [59] incorporates temporal information into the oversampling process. To oversample imbalanced time-series data in ITSC, T-SMOTE[59] extends SMOTE by incorporating temporal characteristics during sample generation. However, T-SMOTE still depends on linear interpolation, which may limit the ability to preserve discriminative local variations [26] and frequency-domain characteristics in time series [53].




In addition to interpolation-based oversampling, deep learning-based generative methods have also been explored for time-series data a
  - rev_ev_7ab30f59f17ab14ad747434b · wrk_c3f4706fc46d8649618d57db · parsed_5e4dc412c9593191a00017e2 [16000, 24000): ugmentation [53, 26]. These methods aim to learn the underlying data distribution and synthesize new samples from the learned generative model. The boundary-focused generative adversarial network (BFGAN) [32] introduces additional labels to reflect the importance of sample positions in the data space, so that the generator can better consider boundary information and multi-modal structures. The counterfactual augmentation minority generation (CFAMG) [51] generates counterfactual minority-class samples by identifying causal factors related to class differences and intervening on latent representations. ImagenFew [18] further studies how time series can be generated under data-scarce conditions, using a pretrained diffusion framework with dynamic convolutions and dataset-token conditioning for domain-aware generation. Although deep generative models provide a powerful approach to capturing complex time-series distribution, their use for ITSC still faces two major challenges [21, 18]. First, these deep models usually require sufficient training samples to learn reliable generative distributions. However, minority-class samples are often scarce in ITSC [21, 18]. Second, the generation process of deep models is usually implicit, making it difficult to precisely regulate structural properties of generated time series, such as local variations, temporal patterns, and spectral components [53, 26].




The evolutionary time-frequency domain-based synthetic minority oversampling approach (Evo-TFS) [45] is an evolutionary oversampling method for ITSC. It uses GP to synthesize time series from the minority class, and the evolutionary oversampling process is guided by the fitness function incorporating both time-domain and frequency-domain distances [45]. Evo-TFS demonstrates the potential of GP to generate high-quality time-series samples in ITSC. However, Evo-TFS’s fitness function is based on direct time-frequency similarity and finds it hard to fully capture class-discriminative information that is important for classification. Moreover, Evo-TFS requires multiple independent runs to produce the required number of minority-class samples. This makes it difficult to guarantee the overall diversity of the generated samples explicitly.
Therefore, in this work, we further investigate how GP can be used to synthesize a set of minority-class time-series samples and how these samples can be evaluated.










III The Proposed Approach



III-A The Overall Design of FreMGP



Fig. 2: The Overall Design of FreMGP.



The goal of FreMGP is to generate high-quality and diverse minority-class time-series samples to rebalance the training data for ITSC. The overall design of FreMGP is described in Fig. 2.




In general, representations of time-series data can be learned from either the time domain or the frequency domain [12, 54]. Compared with time-domain data, frequency-domain features provide a complementary view and are particularly effective at capturing the global characteristics of time-series data. Moreover, compared to the time-series domain, magnitude spectra are less sensitive to temporal shifts [43], which benefits the learning of stable time-series representations. Therefore, the original training samples are first transformed into the frequency domain by the discrete Fourier transform (DFT) [7], as illustrated in Fig. 2.
Let the training set be denoted as  \mathcal{D}_{\mathrm{train}}=\{(\mathbf{x}_{i},y_{i})\}_{i=1}^{N} , where  \mathbf{x}_{i}\in\mathbb{R}^{L}  is a univariate time-series sample,  L  is the sequence length, and  y_{i}  is the class label. Each time-series sample is transformed from the time domain into the frequency domain using DFT:




	
 X_{i,f}=\sum_{\ell=0}^{L-1}x_{i,\ell}\exp\left(-\varsigma\frac{2\pi f\ell}{L}\right),\quad f=0,1,\ldots,F-1, 	
	
(3)	


where  X_{i,f}  denotes the complex frequency coefficient at frequency index  f ,  x_{i,\ell}  denotes the corresponding time-domain value at time index  \ell ,  \varsigma  is the imaginary unit satisfying  \varsigma^{2}=-1 , and  F  is the number of retained frequency components. For real-valued time series, the one-sided spectrum can be used with  F=\lfloor L/2\rfloor+1 . The transformed frequency-domain sample is denoted as  \mathbf{X}_{i}\in\mathbb{C}^{F} . Based on the frequency-domain data, FreMGP consists of two main modules:




III-A1 Frequency-domain Representation Space Learning



In the first module, an encoder is trained through frequency-domain contrastive representation learning. This module aims to construct a class-discriminative representation space, where samples from the same class are encouraged to be close while samples from different classes are encouraged to be separated. After training, the encoder is fixed and later used in the fitness evaluation of the subsequent oversampling process.






III-A2 MTGP-based Oversampling



In the second module, FreMGP performs evolutionary oversampling based on MTGP, where each individual contains multiple trees to represent a set of synthetic frequency-domain samples. The trained encoder is used to evaluate every individual in the learned representation space through a two-stage evolutionary search. In the first stage, generated samples are evaluated based on their similarity to their corresponding target minority-class samples. In the second stage, both the similarity and diversity are considered. The evolutionary learning process stops when the stopping criterion is satisfied.




After the evolutionary oversampling process, each generated frequency-domain sample  \widehat{\mathbf{X}}\in\mathbb{C}^{F}  is transformed back into the time domain by the inverse discrete Fourier transform (IDFT) as  \widehat{\mathbf{x}}=\mathrm{IDFT}(\widehat{\mathbf{X}}) , where  \widehat{\mathbf{x}}\in\mathbb{R}^{L}  is the corresponding synthetic time-series sample. Afterwards, the synthetic samples are combined with the original training set to form a rebalanced training set for downstream classifiers.
The details of the two modules in FreMGP are introduced below.








III-B Frequency-Domain Representation Space Learning



Directly evaluating generated samples in the original data space may mainly capture similarity at the instance level, often failing to reflect class-discriminative information.
Therefore, in the first module of FreMGP, we use supervised contrastive learning to construct a class-discriminative frequency-domain representation space. The learned space is then used to evaluate generated samples during the subsequent evolutionary search.






1) Supervised Contrastive Loss



Specifically, for a frequency-domain sample  \mathbf{X}_{i}\in\mathbb{C}^{F} , the encoder  E_{\theta}(\cdot)  maps it into a hidden representation:




	
 \mathbf{h}_{i}=E_{\theta}(\mathbf{X}_{i}), 	
	
(4)	


where  \mathbf{h}_{i}\in\mathbb{R}^{d_{h}}  is the learned hidden representation of  \mathbf{X}_{i} .




To learn the representation space, FreMGP follows the common encoder-projector design in contrastive learning [5, 30], where a projector  P_{\phi}(\cdot)  maps  \mathbf{h}_{i}  into a normalized metric embedding:







	
 \mathbf{z}_{i}=\frac{P_{\phi}(\mathbf{h}_{i})}{\|P_{\phi}(\mathbf{h}_{i})\|_{2}}, 	
	
(5)	


where  \mathbf{z}_{i}\in\mathbb{R}^{d_{z}}  and  \|\mathbf{z}_{i}\|_{2}=1 .




Based on the normalized metric embeddings, FreMGP adopts a supervised contrastive loss[30] to learn a class-discriminative embedding space. For each anchor sample  \mathbf{X}_{i} , samples with the same class label in a batch are treated as positive samples. The supervised contrastive loss is defined as follows:




	
 \mathcal{L}_{sup}^{(i)}=\frac{-1}{|\mathcal{P}(i)|}\sum_{p\in\mathcal{P}(i)}\log\frac{\exp(\mathbf{z}_{i}^{T}\mathbf{z}_{p}/\tau)}{\sum_{j\neq i}\exp(\mathbf{z}_{i}^{T}\mathbf{z}_{j}/\tau)}, 	
	
(6)	


where  \mathcal{P}(i)=\{p\mid y_{p}=y_{i},p\neq i\}  is the positive index set of anchor sample  \mathbf{X}_{i} ;  \mathbf{z}_{i} ,  
  - rev_ev_1925687163c07e7308035d4c · wrk_c3f4706fc46d8649618d57db · parsed_5e4dc412c9593191a00017e2 [24000, 32000): \mathbf{z}_{p} , and  \mathbf{z}_{j}  denote the normalized metric embeddings of the anchor sample, a positive sample, and a non-anchor sample in the batch, respectively; and  \tau  is the temperature parameter.






2) Prototype-Guided Loss



Although supervised contrastive learning encourages intra-class compactness and inter-class separation, class imbalance may still bias the learned representation space toward majority classes. This is because minority-class samples typically provide fewer same-class positives within each batch. To alleviate this issue, FreMGP introduces fixed class prototypes as class-level anchors, providing each class with a stable class-level reference beyond sample-to-sample comparisons.




The fixed prototypes are constructed in three steps. First, an initial metric embedding space is trained using the normalized temperature-scaled cross-entropy (NT-Xent) loss [5], from which the normalized embeddings of majority-class samples are extracted. Second, a majority-class reference prototype is optimized on the unit hypersphere by minimizing its average Euclidean distance to these embeddings. Finally, FreMGP constructs a set of simplex equiangular tight frame (ETF) prototypes, where all class prototypes are uniformly separated with equal angular distances[55]. The majority-class simplex prototype is then aligned with the optimized majority-class reference prototype, and the same rotation is applied to all simplex prototypes to preserve their relative separation. These prototypes are kept fixed during representation training.




Based on these fixed prototypes, the prototype-guided loss for sample  \mathbf{X}_{i}  is defined as follows:







	
 \mathcal{L}_{p}^{(i)}=-\log\frac{\exp(\mathbf{z}_{i}^{T}\mathbf{p}_{y_{i}}/\tau)}{\exp(\mathbf{z}_{i}^{T}\mathbf{p}_{y_{i}}/\tau)+\sum_{j\neq i}\exp(\mathbf{z}_{i}^{T}\mathbf{z}_{j}/\tau)}, 	
	
(7)	


where  \mathbf{p}_{y_{i}}  denotes the prototype corresponding to the label  y_{i} .






3) The Overall Loss Function



Inspired by the prototype gating strategy for imbalanced supervised contrastive learning [39], FreMGP uses a prototype gate to decide whether the prototype-guided loss should be applied to each sample. This avoids imposing overly strict constraints on samples that are already close to their class prototypes. Specifically, the gate is defined as follows:




	
 g_{i}=\begin{cases}1,&\mathbf{z}_{i}^{T}\mathbf{p}_{y_{i}}<\gamma,\\
0,&\mathbf{z}_{i}^{T}\mathbf{p}_{y_{i}}\geq\gamma,\end{cases} 	
	
(8)	


where  \gamma  is a similarity threshold. When  g_{i}=1 , the embedding  \mathbf{z}_{i}  is not close enough to its class prototype, and the prototype-guided loss is activated. When  g_{i}=0 , the embedding  \mathbf{z}_{i}  is already close to its class prototype, so the additional prototype constraint is not applied.




Following prior work that selectively applies prototype constraints in supervised contrastive learning for imbalanced data [39], FreMGP uses the supervised contrastive loss as the basic representation learning objective and selectively adds the prototype-guided loss according to the prototype gate. The final representation learning objective is defined as follows:




	
 \mathcal{L}_{rep}=\frac{1}{B}\sum_{i=1}^{B}\left(\mathcal{L}_{sup}^{(i)}+g_{i}\mathcal{L}_{p}^{(i)}\right), 	
	
(9)	


where  B  is the number of embeddings in a batch.




Due to the page limit, other implementation details, including the frequency-domain MLP encoder inspired by frequency-domain MLPs for time-series forecasting (FreTS) [56] and the projector architecture, are provided in Appendix B.1.






III-C Frequency-domain Contrastive Representation-Guided MTGP Oversampling





1) Individual Representation



In FreMGP, each individual contains multiple trees, each of which represents one synthetic frequency-domain time-series sample.
Let  N_{c}  denote the number of training samples in the minority class  c , and let  N_{\max}  denote the number of training samples in the majority class. The number of synthetic samples required for class  c  is then given by  M_{c}=N_{\max}-N_{c} . Therefore, in FreMGP, each individual consists of  M_{c}  strongly-typed trees, denoted as  \mathcal{T}_{c}=\{T_{1},T_{2},\ldots,T_{M_{c}}\} , where each tree represents one synthetic frequency-domain sample. As illustrated in Fig. 3, a tree consists of four layers: Input, Spectral Transform, Spectral Fusion, and Output. The nodes in the Input layer are selected from the terminal set, while the nodes in the Spectral Transform and Spectral Fusion layers are selected from the function set. The Output layer returns the final synthetic frequency-domain sample. The terminal set and function set are introduced as follows:




Fig. 3: Illustration of the STGP tree representation in FreMGP.
(a) Layered structure of an STGP tree.
(b) Example of an STGP tree.


Terminal Set




TABLE I: The terminal set and function set used in FreMGP




Terminal Set	
Function Set	


Name	
Type	
Description    	
Name	
Input Type	
Output Type	


Spectrum terminal	
 \mathsf{S} 	
Segmented training spectrum    	
AS	
 [\mathsf{S},\mathsf{A}] 	
 \mathsf{S} 	


ERC-AS	
 \mathsf{A} 	
Amplitude scaling coefficient    	
PS	
 [\mathsf{S},\mathsf{B}] 	
 \mathsf{S} 	


ERC-PS	
 \mathsf{B} 	
Phase shifting coefficient    	
FW	
 [\mathsf{S},\mathsf{C}] 	
 \mathsf{S} 	


ERC-FW	
 \mathsf{C} 	
Frequency warping coefficient    	
SF	
 [\mathsf{S},\mathsf{S},\mathsf{S}] 	
 \mathsf{O} 	






Note:  \mathsf{S} ,  \mathsf{A} ,  \mathsf{B} ,  \mathsf{C} , and  \mathsf{O}  denote the spectrum type, amplitude scaling coefficient type, phase shifting coefficient type, frequency warping coefficient type, and output type, respectively. ERC-AS, ERC-PS, and ERC-FW are sampled from  (0,2] ,  [-\pi,\pi] , and  [0.5,2.0] , respectively.





The terminal set contains spectrum terminals and ephemeral random constants (ERCs). The terminal set is summarized in Table I. The spectrum terminals are constructed from the frequency-domain samples of the training set.




To construct spectrum terminals, FreMGP decomposes each training spectrum into several frequency-band components. Specifically, each spectrum sample  \mathbf{X}_{i}  is divided into three consecutive frequency segments, corresponding to the low-frequency, mid-frequency, and high-frequency segments. The first two segments have length  \lfloor F/3\rfloor , where  F  denotes the dimension of the frequency-domain data obtained by the DFT in equation (3). The last segment contains the remaining frequency coefficients.
For each spectrum sample  \mathbf{X}_{i} , we construct its  v -th spectrum terminal by retaining only the coefficients in the  v -th frequency segment and setting all coefficients in the other segments to zero. In this way, the original training spectra are decomposed into local spectral components. These components serve as spectrum terminals and can be recombined by GP functions to generate new spectra. Each training spectrum produces three spectrum terminals, and the total number of spectrum terminals is  N\times 3 , where  N  denotes the total number of training samples across all classes. Each spectrum terminal is a complex-valued array of type  \mathsf{S} .




Besides spectrum terminals, FreMGP uses three types of ERCs as scalar parameters for spectral transformations. Specifically, ERC-AS, ERC-PS, and ERC-FW correspond to amplitude scaling, phase shifting, and frequency warping, respectively.






Function Set



FreMGP defines four spectral functions: amplitude scaling (AS), phase shifting (PS), frequency warping (FW), and spectral fusion (SF), summarized in Table I. The AS function adjusts the magnitude of a spectrum, the PS function modifies its phase, the FW function performs a non-linear transformation along the frequency axis, and the SF function fuses multiple transformed spectral branches into the final output spectrum. These functions are defined as follows:




	
 \di
  - rev_ev_487afdd703b5476db7676a0d · wrk_c3f4706fc46d8649618d57db · parsed_5e4dc412c9593191a00017e2 [32000, 40000): splaystyle\mathrm{AS}(\mathbf{S},a) 	
 \displaystyle=a\mathbf{S}, 	
	
(10)	


	
 \displaystyle\mathrm{PS}(\mathbf{S},b) 	
 \displaystyle=\mathbf{S}\odot\exp(\varsigma b), 	
	


	
 \displaystyle\mathrm{FW}(\mathbf{S},c_{w})_{k} 	
 \displaystyle=\mathcal{I}_{\mathbf{S}}(\omega_{k}^{c_{w}}), 	
	


	
 \displaystyle\mathrm{SF}(\mathbf{S}_{1},\mathbf{S}_{2},\mathbf{S}_{3}) 	
 \displaystyle=\sum_{i=1}^{3}\mathbf{S}_{i}, 	
	


where  \mathbf{S}\in\mathbb{C}^{F}  denotes a spectrum,  a\in\mathsf{A}  is an amplitude scaling coefficient,  b\in\mathsf{B}  is a phase shifting coefficient,  c_{w}\in\mathsf{C}  is a frequency warping coefficient,  \varsigma  is the imaginary unit satisfying  \varsigma^{2}=-1 ,  \odot  denotes element-wise multiplication,  \omega_{k}  denotes the normalized frequency location at frequency index  k , and  \mathcal{I}_{\mathbf{S}}(\cdot)  denotes a linear interpolation on  \mathbf{S}  for obtaining the spectral value at the warped frequency location.
In each tree, SF serves as the root node and corresponds to the fusion layer in Fig. 3(a), where different spectral branches are fused. The other functions, including AS, PS, and FW, are used in the transform layer for constructing spectral branches.








2) Target Sample Assignment and Two-Stage Evolutionary Search



Before the evolutionary oversampling process, FreMGP assigns one target sample to each of the  M_{c}  trees in an individual. These target samples are selected from the original samples of the minority class  c . Specifically, the original samples of minority class  c  are first ranked in ascending order of their distances to the class center. These ranked samples are then assigned to the trees until all the  M_{c}  trees in an individual have been assigned their corresponding target samples. Note that this work focuses only on the imbalance case where the imbalance ratio (IR) is greater than 2. In that case,  M_{c}  is greater than  N_{c}  ( N_{c}  is the number of training samples in the minority class  c ), and all the  N_{c}  original minority-class samples must be used at least once. Therefore, the assignment process starts from the beginning of the ranked list and repeats cyclically until all  M_{c}  trees have their own target samples. Each tree then uses its assigned target sample as a reference to generate one synthetic sample. Note that multiple trees in the same individual may share the same target minority-class sample for generation.




In FreMGP, the evolutionary oversampling process consists of two stages. Stage I is called Representation Proximity Search, which aims to drive generated samples toward the target minority-class region in the learned representation space. In this stage, the evolutionary search focuses mainly on improving the representation proximity between generated samples and their corresponding target minority-class samples. Stage II is called Local Distribution Expansion Search. This stage further improves the generated sample set by considering both similarity and diversity. Specifically, generated samples are encouraged to remain close to the target minority-class region while expanding in different directions around the target samples. Therefore, Stage II promotes diversity while keeping generated samples close to the target minority-class region.




FreMGP employs an adaptive criterion to determine when to transition from Stage I to Stage II. Let  \bar{\mathcal{F}}_{\mathrm{I}}^{(e)}  denote the average fitness values of the population at generation  e  in Stage I. The proximity threshold  \delta  is adaptively determined according to the average fitness of the initial population in Stage I, defined as:




	
 \delta=\bar{\mathcal{F}}_{\mathrm{I}}^{(0)}+\lambda\left(1-\bar{\mathcal{F}}_{\mathrm{I}}^{(0)}\right), 	
	
(11)	


where  \bar{\mathcal{F}}_{\mathrm{I}}^{(0)}  is the average fitness
of the initial population in Stage I, and  \lambda  controls how far the threshold moves from the initial fitness level toward the ideal fitness value of 1.




If the average fitness of Stage I remains above the threshold  \delta  for five consecutive generations, the population is considered to have reached a reliable minority-class region in the learned representation space. The search then switches from Stage I to Stage II.






3) Fitness Functions in the Two-Stage Search



After the representation space is learned, the encoder  E_{\theta}(\cdot)  is fixed and used to evaluate generated samples during evolutionary search. For the  m -th generated frequency-domain sample  \widehat{\mathbf{X}}_{c}^{(m)}  of class  c , its representation is computed as:




	
 \widehat{\mathbf{h}}_{c}^{(m)}=E_{\theta}\left(\widehat{\mathbf{X}}_{c}^{(m)}\right). 	
	
(12)	





a) The fitness function in Stage I



This fitness function is designed to drive the Representation Proximity Search, guiding generated samples toward their assigned target samples in the learned representation space. For the  m -th tree in the current individual, its representation proximity score is defined as:




	
 s_{c}^{(m)}=\Phi\left(\left\|\widehat{\mathbf{h}}_{c}^{(m)}-\mathbf{h}_{c}^{(m)}\right\|_{2};\rho\right), 	
	
(13)	


where  \mathbf{h}_{c}^{(m)}  is the original representation of the assigned target sample,  \widehat{\mathbf{h}}_{c}^{(m)}  is the representation of the generated sample produced by this tree,  \rho  is an adaptive scale parameter computed as the median pairwise distance among target minority-class representations, and  \Phi(d;\rho)  is the Gaussian mapping function defined as:







	
 \Phi(d;\rho)=\exp\left(-\frac{d^{2}}{2\rho^{2}}\right) 	
	
(14)	





The major advantage of using Gaussian mapping is that its decay behavior is explicitly controlled by the scale parameter  \rho , instead of using a fixed threshold to judge whether a generated sample is close enough.




Based on the tree-level representation proximity scores, the fitness function for Stage I is defined as:




	
 \mathcal{F}_{\mathrm{I}}=\frac{1}{M_{c}}\sum_{m=1}^{M_{c}}s_{c}^{(m)}. 	
	
(15)	





According to this fitness function, when the representation of a generated sample produced by a tree is close to the representation of its assigned target sample, the obtained score  s_{c}^{(m)}  approaches 1; otherwise, the score decreases as their distance increases. Thus, by averaging the proximity scores over all the  M_{c}  generated samples, a larger  \mathcal{F}_{\mathrm{I}}  score indicates that the samples generated by the trees are closer to their corresponding target minority-class samples in the learned representation space. Therefore,  \mathcal{F}_{\mathrm{I}}  encourages an individual to maintain representation proximity to the target minority-class region.






b) The fitness function in Stage II



Although the fitness function in Stage I encourages generated samples to approach their assigned target samples, considering only the averaged representation proximity fitness may lead to a sample set with low diversity. This is because, based on the target sample assignment method, multiple trees in an individual may share the same target minority-class sample. To address the above issue, we categorize trees (i.e., generated samples) sharing the same target sample into a group, and evaluate the fitness of an individual in a group-wise manner in Stage II. Note that, within the same group, some generated samples may be very close to their target samples in the learned representation space while others remain relatively far away. This can still result in a high average fitness. Therefore, Stage II evaluates groups of generated samples by considering both radial consistency and angular diversity.




The radial consistency score is designed to measure whether generated samples within the same group are close to their shared target sample in the learned representation space while maintaining a stable expansion radius. Specifically, for the  q -th group, we first compute the Euclidean
  - rev_ev_456570a0c43134553bad7945 · wrk_c3f4706fc46d8649618d57db · parsed_5e4dc412c9593191a00017e2 [40000, 48000):  distances between the representations of all generated samples in this group and the representation of their shared target sample. The group-level radial consistency score is defined as:




	
 S_{\mathrm{rad}}^{(q)}=\Phi\left(\bar{\Delta}_{q};\rho\right)\cdot\Phi\left(\sigma_{\Delta,q};\rho\right), 	
	
(16)	


where  \Phi(\cdot;\rho)  is the Gaussian proximity mapping defined in
equation (14), and  \rho  is the adaptive scale parameter defined in Stage I.
 \bar{\Delta}_{q}  and  \sigma_{\Delta,q}  denote the mean and standard deviation of the radial distances between the representations of the generated samples in the  q -th group and the representation of their shared target sample:




	
 \bar{\Delta}_{q}=\frac{1}{K_{q}}\sum_{k=1}^{K_{q}}\left\|\widehat{\mathbf{h}}_{q,k}-\mathbf{h}_{q}\right\|_{2}, 	
	
(17)	





	
 \sigma_{\Delta,q}=\sqrt{\frac{1}{K_{q}}\sum_{k=1}^{K_{q}}\left(\left\|\widehat{\mathbf{h}}_{q,k}-\mathbf{h}_{q}\right\|_{2}-\bar{\Delta}_{q}\right)^{2}}, 	
	
(18)	


where  \widehat{\mathbf{h}}_{q,k}  denotes the representation of the  k -th generated sample in the  q -th group,  \mathbf{h}_{q}  denotes the shared target representation of this group, and  K_{q}  is the number of generated samples in this group.




Fig. 4: Illustration of the stage-specific genetic operators in FreMGP.
(a) Stage-I one-point subtree crossover with trees as the basic operation units.
(b) Stage-I uniform subtree mutation with trees as the basic operation units.
(c) Stage-II group-level repair-style crossover, where higher-scoring groups replace lower-scoring groups at the same group positions.
(d) Stage-II group-level mutation, where participating groups are refined by mutating their priority trees.


This score  S_{\mathrm{rad}}^{(q)}  measures radial consistency directly.
The first factor evaluates the average proximity of generated samples to the shared target sample in the learned representation space, while the second evaluates the consistency of their radial distances. The product in  S_{\mathrm{rad}}^{(q)}  assigns a high score only when both requirements are satisfied.




Although radial consistency encourages generated samples close to the shared target sample in the learned representation space with stable radial distances, it does not explicitly encourage them to move toward different directions. Therefore, FreMGP further introduces an angular diversity score. For each generated sample, we compute its direction of movement by normalizing the vector from the corresponding target representation to the representation of the generated sample:




	
 \bm{\xi}_{q,k}=\frac{\widehat{\mathbf{h}}_{q,k}-\mathbf{h}_{q}}{\left\|\widehat{\mathbf{h}}_{q,k}-\mathbf{h}_{q}\right\|_{2}+\epsilon}, 	
	
(19)	


where  \widehat{\mathbf{h}}_{q,k}  denotes the representation of the  k -th generated sample in the  q -th group,  \mathbf{h}_{q}  denotes the shared target representation of this group, and  \epsilon  is a small constant for numerical stability.




Therefore, the group-level angular diversity score is defined as:




	
 S_{\mathrm{ang}}^{(q)}=\frac{2}{K_{q}(K_{q}-1)}\sum_{1\leq k<s\leq K_{q}}\frac{1-\bm{\xi}_{q,k}^{\top}\bm{\xi}_{q,s}}{2}, 	
	
(20)	


where  K_{q}  is the number of generated samples in the  q -th group. This score averages the pairwise directional differences among generated samples in the same group. A higher  S_{\mathrm{ang}}^{(q)}  indicates that the generated
samples move along more diverse directions around the shared target representation.
Note that if a group contains only one generated sample, there is no pairwise directional difference to compute, and its angular diversity score is set to the radial consistency score.




The total score of group  q  is defined as:




	
 G_{q}=\alpha S_{\mathrm{rad}}^{(q)}+(1-\alpha)S_{\mathrm{ang}}^{(q)}, 	
	
(21)	


where  \alpha  is a weight to balance between radial consistency and angular diversity.




Therefore, the fitness function in Stage II is defined as:




	
 \mathcal{F}_{\mathrm{II}}=\frac{1}{Q}\sum_{q=1}^{Q}G_{q}, 	
	
(22)	


where  Q  is the number of groups.








4) Genetic Operators



We design different genetic operators for evolution in different search stages. Specifically, genetic operations are conducted on individual trees in Stage I, but at the group level in Stage II.




a) The genetic operators in Stage I



To maintain consistency with the per-tree evaluation in Stage I, FreMGP conducts genetic operations at the tree level. Each tree in an individual has its own representation proximity score, calculated by equation (13), which can be used to calculate its participation probability for crossover or mutation. The participation probability of tree  T_{m}  is defined as:







	
 p_{m}=\frac{s_{\max}-s_{c}^{(m)}}{\sum_{j=1}^{M_{c}}\left(s_{\max}-s_{c}^{(j)}\right)}, 	
	
(23)	


where  s_{\max}=\max_{1\leq j\leq M_{c}}s_{c}^{(j)}  is the maximum tree-level representation proximity score within the current individual. According to this equation, lower-scoring trees receive higher probabilities.




Within each parent individual, half of the trees are selected probabilistically according to their participation probabilities to undergo crossover or mutation, while the other half remain unchanged. As shown in Fig. 4(a), the selected trees are then paired according to their participation order, and one-point sub-tree crossover is performed on each pair. As shown in Fig. 4(b), the mutation operator uses the same per-tree participation mechanism and applies uniform sub-tree mutation to breed.






b) The genetic operators in Stage II



In Stage II, each individual is evaluated based on a group of generated samples associated with the same target sample. Therefore, genetic operations at this stage are also performed at the group level.




As shown in Fig. 4(c), the crossover operator adopts a group-level strategy. For the same group position in two parent individuals, the group with the higher score (calculated by equation (21)) in one parent is copied to replace the lower-scoring group at the same position in the other parent. In Stage II, only  25\%  of the group positions are allowed to perform crossover. For two parent individuals, each group position is assigned a crossover participation probability according to the score difference between the two groups at the same position. The participation probability of the  q -th group position is defined as:




	
 p_{q}^{\mathrm{cx}}=\frac{\left|G_{q}^{(1)}-G_{q}^{(2)}\right|}{\sum_{r=1}^{Q}\left|G_{r}^{(1)}-G_{r}^{(2)}\right|}, 	
	
(24)	


where  G_{q}^{(1)}  and  G_{q}^{(2)}  denote the scores of the  q -th group in the two parent individuals, respectively, and  Q  is the total number of groups. This probability is proportional to the score difference between the two parent
groups at the same position. Therefore, group positions with larger quality gaps are more likely to participate in crossover.




As shown in Fig. 4(d), mutation in Stage II is also performed with groups. To give low-quality groups more opportunities for refinement, groups with lower scores are assigned higher mutation participation probabilities. The mutation participation probability of group  q  is defined as:




	
 p_{q}^{\mathrm{mut}}=\frac{G_{\max}-G_{q}}{\sum_{r=1}^{Q}\left(G_{\max}-G_{r}\right)}, 	
	
(25)	


where  G_{q}  denotes the score of the  q -th group,  Q  is the total number of groups, and  G_{\max}=\max_{1\leq r\leq Q}G_{r}  is the maximum group score in the current individual. This probability is inversely related to the group score, so groups with lower  G_{q}  values are more likely to participate in mutation.




The same as the crossover operator in Stage II, only  25\%  of the groups in an individual are allowed to mutate according to their mutation participation probability. Within each mutation group, FreMGP further prioritizes a single tree to be mutated. The priority of the  k -th tree in the  q -th group is computed us
  - rev_ev_3477ba08adb5739a628f9bda · wrk_c3f4706fc46d8649618d57db · parsed_5e4dc412c9593191a00017e2 [48000, 56000): ing a leave-one-out strategy, i.e., a tree is assigned a higher priority if its removal leads to a larger increase in the group score. This is defined as:




	
 \eta_{q,k}=\alpha\left[S_{\mathrm{rad}}^{(q,-k)}-S_{\mathrm{rad}}^{(q)}\right]_{+}+(1-\alpha)\left[S_{\mathrm{ang}}^{(q,-k)}-S_{\mathrm{ang}}^{(q)}\right]_{+}, 	
	
(26)	


where  S_{\mathrm{rad}}^{(q,-k)}  and  S_{\mathrm{ang}}^{(q,-k)}  denote the radial consistency and angular diversity scores after removing the  k -th tree from the  q -th group, and  [\cdot]_{+}  denotes the positive part. Here,  \alpha  is the same weighting parameter as in equation (21). A larger  \eta_{q,k}  indicates that removing this tree improves the group quality more, so this tree is assigned a higher priority.






c) The elitism strategies



To retain high-quality trees, groups, and individuals during evolution, FreMGP uses elitism in both stages. In Stage I, the tree-level elitism is performed. At each tree position index, FreMGP compares the corresponding trees from different individuals and selects the one with the highest representation proximity score (equation (13)). This process continues until every tree position index has identified its best-performing tree. Afterwards, the best-performing trees identified at each tree position index are recombined to form new elite individuals. This tree-level elitism preserves the trees that have already been able to generate high-quality samples in Stage I.




In Stage II, the group-level elitism is performed. At each group index, FreMGP compares scores of groups (calculated by the equation (21)) from different individuals and selects the better-performing group. This process continues until every group position index has identified its best-performing group. Afterwards, the best-performing groups identified at each group index are recombined to form new elite individuals.
In addition, in Stage II, FreMGP also directly retains the individual with the highest fitness value. This allows preserving both locally well-performing groups and globally well-performing individuals.










IV Experimental Design




TABLE II: Datasets in the experiments



Dataset	
No.sample	
Class	
IR	
Length	


MixedShapesSmallTrain	
60	
5	
2.22	
1024	


SonyAIBORobotSurface1	
20	
2	
2.33	
70	


TwoLeadECG	
17	
2	
2.4	
82	


Ham	
71	
2	
4.07	
431	


ECG200	
80	
2	
6.27	
96	


MiddlePhalanxOutlineCorrect	
438	
2	
7.76	
80	


SyntheticControl	
90	
6	
10	
60	


DistalPhalanxOutlineAgeGroup	
377	
3	
10.71	
80	


SmoothSubspace	
68	
3	
12.5	
15	


PowerCons	
97	
2	
12.86	
144	


SwedishLeaf	
140	
15	
14	
128	


Strawberry	
414	
2	
19.7	
235	


StarLightCurves	
612	
3	
40.93	
1024	


Wafer	
917	
2	
64.42	
152	




Note: For multi-class datasets, IR is the ratio of the number of samples in the largest class to the number in the smallest class.





IV-A Datasets



In our experiments, we use 14 time-series datasets from the UCR Archive11
              1
              
              
              
            These datasets are available at:https://www.cs.ucr.edu/~eamonn/time_series_data/. These datasets cover diverse domains, including healthcare, food analysis, industrial monitoring, robotics, and other real-world scenarios. Note that the UCR datasets provide predefined training/test splits. Following [59], we retain the original test sets and perform stratified sampling on the training sets to produce new imbalanced datasets that cover a wider range of IR values.
Table II reports the number of training samples after stratified sampling, the number of classes, the IR, and the time-series length. The IR values range from 2.22 to 64.42.






IV-B Baseline Methods



The baseline methods cover representative oversampling methods, including SMOTE [4], Borderline-SMOTE1 (abbreviated as BL-SMOTE) [20], ADASYN [22], SVM-SMOTE [42], and KMeans-SMOTE (abbreviated as KM-SMOTE) [13]. We also include time-series-specific oversampling methods, including T-SMOTE [59], INOS [3], and OHIT [60]. Furthermore, deep-learning-based generative methods, including CSMOTE [36], BFGAN [32], CFAMG [51], and ImagenFew [18], are included as baseline method. Finally, Evo-TFS [45] is also compared since it is the recent GP-based evolutionary oversampling method. Overall, these baseline methods span a wide range of oversampling strategies, allowing a comprehensive comparison with FreMGP. Detailed descriptions on these baseline methods are provided in Appendix C.




We employ three types of classifiers, namely LSTM networks [24], Transformer [50], and Mamba [19], to evaluate the quality of the generated time-series data. Each classifier is trained on the rebalanced training set generated by FreMGP or a baseline method, and then evaluated on the same original test set.






IV-C Parameter Settings



TABLE III: Parameter settings




Module
	
Parameter	
Value	




 


Representation

learning

	
Encoder output dimension  d_{h} 	
256	


	
Projection output dimension  d_{z} 	
128	


	
Temperature  \tau 	
0.1	


	
Prototype gate threshold  \gamma 	
0.5	




 


Evolutionary

oversampling

	
Initialization method	
Ramped half-and-half	


	
Number of generations	
100	


	
Population size	
128	


	
Tournament size	
3	


	
Crossover rate	
0.8	


	
Mutation rate	
0.2	


	
Maximum tree depth	
10	


	
Stage transition coefficient  \lambda 	
0.7	


	
 \alpha 	
0.5	




Table III presents the parameter configurations of the proposed FreMGP method. Following common practices in contrastive representation learning [5, 30], the encoder output dimension  d_{h}  and the projection dimension  d_{z}  are set to 256 and 128, respectively, to provide a practical balance between representation capacity and computational cost. The temperature parameter  \tau  is set to 0.1, which is a commonly used setting in supervised contrastive learning [30]. In addition, inspired by the prototype-based gating strategy for imbalanced supervised contrastive learning [39], the prototype gate threshold  \gamma  is set to 0.5 to selectively activate the prototype-guided loss. Other implementation details of the representation learning module, such as the optimizer and training epochs, are provided in the Appendix B.2.




TABLE IV: Overall performance comparison of FreMGP and baseline methods under different classifiers and evaluation metrics



Methods	
LSTM	
Transformer	
Mamba	


F1-Score	
G-Mean	
AUC	
F1-Score	
G-Mean	
AUC	
F1-Score	
G-Mean	
AUC	


None	
0.4685	
0.2254	
0.7358	
0.6042	
0.4641	
0.8505	
0.6721	
0.5614	
0.8930	


SMOTE	
0.6899	
0.6739	
0.8231	
0.7163	
0.6882	
0.8666	
0.7540	
0.7243	
0.8952	


BL-SMOTE	
0.6691	
0.6261	
0.8218	
0.7109	
0.6767	
0.8626	
0.7404	
0.7023	
0.8787	


ADASYN	
0.6849	
0.6671	
0.8232	
0.7292	
0.7041	
0.8769	
0.7517	
0.7206	
0.8975	


SVM-SMOTE	
0.6668	
0.6346	
0.8133	
0.7106	
0.6731	
0.8729	
0.7496	
0.7132	
0.8889	


KM-SMOTE	
0.6830	
0.6524	
0.8226	
0.7049	
0.6616	
0.8589	
0.7434	
0.7025	
0.8844	


T-SMOTE	
0.5549	
0.3984	
0.7818	
0.6663	
0.5792	
0.8436	
0.7561	
0.7196	
0.8876	


INOS	
0.6791	
0.6396	
0.8284	
0.7340	
0.7090	
0.8859	
0.7734	
0.7493	
0.9094	


OHIT	
0.7043	
0.6871	
0.8309	
0.7266	
0.6973	
0.8794	
0.7512	
0.7040	
0.9011	


CSMOTE	
0.6696	
0.6506	
0.8278	
0.7101	
0.6802	
0.8811	
0.7389	
0.6938	
0.8998	


BFGAN	
0.5222	
0.3544	
0.7944	
0.6306	
0.4790	
0.8443	
0.6903	
0.5996	
0.8829	


CFAMG	
0.4184	
0.2561	
0.7038	
0.4530	
0.2726	
0.7199	
0.4036	
0.1915	
0.7341	


ImagenFew	
0.5274	
0.3131	
0.7590	
0.6013	
0.4648	
0.8267	
0.6916	
0.5878	
0.8439	


Evo-TFS	
0.6289	
0.5515	
0.7995	
0.6774	
0.5975	
0.8647	
0.7299	
0.6729	
0.8898	


FreMGP	
0.7176	
0.7049	
0.8461	
0.7621	
0.7454	
0.8971	
0.8042	
0.7878	
0.9169	






For the evolutionary oversampling module, the population size is set to 128, and the maximum number of generations is set to 100 to ensure a sufficient number of evaluations. To prevent tree bloating during evolution, the maximum tree depth is set to 10. For the adaptive two-stage search, the stage
  - rev_ev_3d486bea9fe8df0083748829 · wrk_c32c0c0ab0f83d89c0bd3cef · parsed_aa8c0eeb0903f8823300106b [0, 8000): 
Mitigating The Effect of Class Imbalance in Data with Hierarchical and Dependable Structure



Bipin Chhetri1

  
Deepika Giri2

  
Avishek Kadel3

  
Rabin Kumar Karki4

  
Akbar Siami Namin1

Affiliation: Department of Computer Science1,
Texas Tech University1

Affiliation: Cumberland University2,
Yeshiva University3,
University of Cumberlands4

Affiliation: {bipin.chhetri, akbar.namin2}@ttu.edu,
dgiri25@students.cumberland.edu,

Affiliation: akadel@mail.yu.edu,
rkarki34351@ucumberlands.edu



Abstract

    
Classifying cybersecurity vulnerabilities using the Common Weakness Enumeration (CWE) taxonomy is challenging due to extreme class imbalance and strong hierarchical dependencies among weakness categories. Although oversampling techniques such as Synthetic Minority Oversampling Technique (SMOTE) and Adaptive Synthetic Sampling (ADASYN) are widely adopted to mitigate class imbalance, their effectiveness for hierarchical CWE text classification remains largely unexplored. This paper proposes a Hierarchy-Aware RoBERTa framework that explicitly incorporates CWE structural information through learnable parent-class embeddings, preserving taxonomic consistency. Our experiments demonstrate that synthetic interpolation in high-dimensional embedding spaces violates the inherent parent-child constraints of the CWE hierarchy, offering only marginal benefits for classical ML models while consistently degrading deep learning architectures. Evaluated on a CWE Research Concept dataset, the proposed model achieves a weighted F1-score of  0.76  without data augmentation, outperforming all baselines with notable gains on minority classes, including the Class category whose F1-score improves from  0.49  to  0.60  over the BERT baseline. Our results suggest that hierarchy-aware representation learning is a more principled alternative to oversampling for structured vulnerability classification.

  



Index Terms: 
Cybersecurity, Common Weakness Enumeration (CWE), Vulnerability Classification, RoBERTa




I Introduction



Mitigating weaknesses has become increasingly necessary as software systems grow in complexity and adversaries adopt sophisticated attack techniques. Software and hardware weaknesses cataloged in the CWE[15] enable systematic vulnerability assessment, mitigation planning, and security decision making[4]. The CWE taxonomy organizes weaknesses into abstraction levels such as Base, Class, and Pillar, where upper-level nodes capture broad concepts, and lower-level nodes represent specific details. In practice, a small number of weakness types dominate the corpus, while many rare but high-impact categories remain significantly underrepresented.




Transformer-based encoders such as BERT [8] and RoBERTa [14] have become strong baselines for CWE text classification, capturing bidirectional contextual dependencies that outperform earlier Convolutional Neural Network (CNN) [17] and Recurrent Neural Network (RNN) architectures [5]. However, class imbalance remains a fundamental challenge that degrades performance on rare CWE categories, and CWE labels carry explicit parent-child dependencies [11]. For instance, a Variant is always a child of a Base, meaning misclassification at higher abstraction levels cascades downward to finer-grained classes.




Research on hierarchical classification emphasizes that maintaining parent-child relationships is crucial for building reliable prediction models [11]. Traditional approaches, such as random oversampling and undersampling [18], rebalance label distributions but risk overfitting on minority samples or losing valuable information from the majority class. More advanced methods, SMOTE [3] and ADASYN [9], generate synthetic minority samples in feature space. SMOTE interpolates between minority instances to reduce classifier bias toward majority labels, while ADASYN concentrates synthesis on harder boundary regions where misclassifications are likely. The specific contributions of our work are as follows:





1. 

We empirically evaluate ML (RF, SVM), deep learning (CNN, BiGRU), and transformer-based (BERT) models under SMOTE and ADASYN resampling on an imbalanced hierarchical CWE dataset.




2. 

We demonstrate that synthetic interpolation in high-dimensional embedding spaces violates CWE parent-child constraints, marginally helping classical ML models while consistently degrading deep learning models.




3. 

We introduce a Hierarchy-Aware RoBERTa model that injects CWE structural priors through learnable parent-class embeddings for end-to-end joint modeling of semantic content and hierarchical structure.




4. 

Our proposed model achieves a weighted F1-score of  0.76  without augmentation, outperforming all baselines with Class F1 improving from  0.49  to  0.60  over BERT.








This paper is structured into the following sections. Section II presents the related work. Section III presents the technical background of the models. Sections IV and V contain the methodology and experimental setup, respectively.
Section VI presents the results. Section VII presents the discussion and limitations. Section VIII concludes the paper with future work.






II Related Work



II-A CWE-Based Vulnerability Classification



Prior work primarily treats CWE classification as a supervised multiclass problem in data-rich settings. Chhetri et al. [4] showed that BERT outperformed CNN, LSTM, and HAN architectures in predicting the consequences of cyber attacks from the descriptions of CWE, but performance degraded under sparse and imbalanced conditions. VulnBERTa [16], a hierarchical RoBERTa-based classifier trained on reports from the National Vulnerability Database (NVD), achieved strong accuracy on frequent CWE classes but significant degradation on rare labels. Contreras et al. [6] evaluated BI-LSTM and BiGRU models on the Software Assurance Reference Dataset (SARD) and the NVD with strong overall results but struggled to distinguish semantically overlapping CWE classes, highlighting the persistent barrier of long-tail label distributions.






II-B Semantic and Hierarchical Classification



Previous work [13] applied BERT-based cross-encoders with binary chaining to the CWE View-1003 hierarchy, improving accuracy on high-cardinality label sets but remaining limited in tail classes. V2W-BERT [7] demonstrated that label embeddings and textual CWE definitions improve representations for single-label CWE assignment. Classical ML approaches including Random Forests (RF) [2] and Support Vector Machines (SVM) [10] perform well on frequent weaknesses but consistently degrade on rare ones, motivating approaches that explicitly model label structure.






II-C Class Imbalance in Datasets



SMOTE [3] and ADASYN [9] have proven effective for classifiers based on classical ML and CNN, and recent work has incorporated oversampling directly into deep learning training loops [12]. However, the behavior of SMOTE and ADASYN on hierarchically structured CWE text embeddings, where parent-child constraints impose structural dependencies that linear interpolation cannot respect, remains largely unexplored, a gap this paper directly addresses.








III Technical Background



III-A Machine Learning Models



III-A1 Random Forest



(RF)[2] constructs an ensemble of decision trees on bootstrapped subsets of training data, aggregating predictions to reduce variance and overfitting. Each tree recursively selects splits that maximize impurity reduction, performing well on structured feature spaces, but struggling on high-dimensional sparse text representations. Here, the best split is chosen as the feature and threshold that leads to the largest decrease in impurity between the parent and its children.






III-A2 Support Vector Machine



(SVM) [10] learns a maximum-margin hyperplane that separates classes in a high-dimensional feature space. A linear kernel is well suited for sparse text representations, making SVM a strong baseline
  - rev_ev_b8a3a3cf472fbb8105f2a167 · wrk_c32c0c0ab0f83d89c0bd3cef · parsed_aa8c0eeb0903f8823300106b [8000, 16000):  for short-text classification tasks such as CWE descriptions.








III-B Deep Learning Models



III-B1 Convolutional Neural Networks



(CNN) [17] applies 1-D convolutional filters over token embeddings to capture local n-gram patterns, followed by max-pooling to retain the most salient activations. While effective for short range dependencies, CNNs are sensitive to perturbations in embedding space introduced by synthetic oversampling.






III-B2 Bidirectional Gated Recurrent Unit



(BiGRU)[5] processes sequences in both forward and backward directions, concatenating hidden states at each position to capture full contextual dependencies. The gated mechanism controls information flow across time steps, making BiGRU effective for modeling order-sensitive vulnerability descriptions.








III-C Transformers Based Models



III-C1 Bidirectional Encoder Representations from Transformers



(BERT) [8] uses stacked encoder layers with multi-head self-attention, pretrained via masked language modeling. Robustly Optimized Bidirectional Encoder Representations from Transformers (RoBERTa) [14] improves on BERT by removing next sentence prediction, adopting dynamic masking, and training on substantially larger corpora, yielding stronger contextual representations across NLP benchmarks. SecureBERT [1] extends RoBERTa through continuous pretraining on a large cybersecurity corpus and serves as the encoder backbone for our proposed model.










IV Methodology 



IV-A Oversampling



The dataset exhibited severe class imbalance across five classes, i.e., Base (393), Variant (219), Class (83), Compound (8), and Pillar (5). Oversampling was applied exclusively to the training set to prevent data leakage. SMOTE equalized all classes to 393 samples using  k -neighbors =2 , while ADASYN produced near parity counts (Compound 395, Base 393, Pillar 392, Class 387, Variant 362) by concentrating synthesis on harder boundary regions. Figure 1 illustrates the resulting class distributions before and after resampling.



 Refer to caption 
Fig. 1: Class distribution before and after SMOTE and
ADASYN oversampling.




IV-B Model Architectures


 Refer to caption 
Fig. 2: Overview of the Hierarchy-Aware RoBERTa framework.


For classical baselines, RF was set with 100 decision trees ( n -estimators  =100 ) and a fixed random seed (random-state  =42 ). The SVM classifier was configured to use a linear kernel, which is appropriate in high-dimensional, sparse feature representations.




For deep learning, CNN used 128 convolutional filters of kernel sizes [4,6,6] with ReLU activation and adaptive max pooling, while BiGRU used a hidden dimension of 128 with stacked recurrent layers to capture long-range contextual dependencies. Both models mapped tokens to
256-dimensional embeddings trained end-to-end, fusing a 16-dimensional categorical status embedding via a 128-dimensional fusion layer (ReLU, dropout 0.2). BERT-base (uncased) used the [CLS] pooled output fused with a 16-dimensional status embedding, followed by
a 128-dimensional linear layer (ReLU, dropout 0.2). All models were trained with a batch size of 8 for 15 epochs.






IV-C Hierarchy-Aware RoBERTa



We propose a Hierarchy-Aware RoBERTa architecture (Algorithm 1) that explicitly incorporates label hierarchy information into Transformer-based text classification.
A pretrained SecureBERT encoder[1] produces a 768-dimensional
[CLS] representation from the input text. To inject hierarchical knowledge, we introduce a learnable parent-category embedding that captures coarse-grained structural relationships among labels. Both parent categories are projected to a 24-dimensional dense embedding, trained together with the rest of the network.




The BERT pooled representation is then fused with the parent embedding, resulting in a unified feature representation. This represents both semantic content and hierarchical context. This fused representation is regularized using dropout with a rate of 0.3 before being passed to a linear classification head that outputs logits over the target classes.




Algorithm 1  Hierarchy-Aware RoBERTa for Text Classification


              1:
              
              
            Input tokens  X=\{x_{1},\dots,x_{L}\} ,
attention mask  M ,
parent category IDs  P ,
pretrained RoBERTa encoder  \mathcal{B} ,
parent embedding matrix  \mathbf{E}_{p} 




              2:
              
              
            Class logits  \hat{y} 




              3:
              
              
            Encode input sequence using RoBERTa:




              4:
              
              
                 \mathbf{H}\leftarrow\mathcal{B}(X,M) 




              5:
              
              
            Extract pooled representation:




              6:
              
              
                 \mathbf{h}_{cls}\leftarrow\mathbf{H}_{[\text{CLS}]} 




              7:
              
              
            Obtain parent embedding:




              8:
              
              
                 \mathbf{h}_{p}\leftarrow\mathbf{E}_{p}(P) 




              9:
              
              
            Fuse semantic and hierarchical representations:




              10:
              
              
                 \mathbf{h}_{f}\leftarrow[\mathbf{h}_{cls},\mathbf{h}_{p}] 




              11:
              
              
            Apply dropout:




              12:
              
              
                 \tilde{\mathbf{h}}_{f}\leftarrow\text{Dropout}(\mathbf{h}_{f}) 




              13:
              
              
            Compute class logits:




              14:
              
              
                 \hat{y}\leftarrow\mathbf{W}\tilde{\mathbf{h}}_{f}+\mathbf{b} 




              15:
              
              
            Optionally, obtain class probabilities and loss (training):




              16:
              
              
                 \mathbf{p}\leftarrow\text{softmax}(\hat{y}) 




              17:
              
              
                 \mathcal{L}\leftarrow\text{CrossEntropy}(\mathbf{p},y) 




              18:
              
              
            return  \hat{y} 







Figure 2 illustrates the proposed Hierarchy-Aware RoBERTa architecture, which combines semantic representations from a pretrained RoBERTa encoder [1] with learned parent-label embeddings. The textual embedding and hierarchical context are fused via concatenation and passed through a dropout-regularized linear classifier to produce fine-grained child class predictions. This design enables hierarchy-informed classification by jointly leveraging contextual language understanding and structured label information. To ensure consistency across all models, deep learning models (CNN, BiGRU, BERT), and our proposed Hierarchy-Aware RoBERTa were all trained using the same batch size of 8 and 15 epochs.








V Experimental Procedure



V-A Dataset



The dataset used in this study was sourced from an enhanced version of the MITRE Common Weakness Enumeration (CWE) dataset. The CWE repository is continuously updated and maintained to incorporate newly identified software vulnerabilities and attack patterns. The dataset11
              1
              
              
              
            https://cwe.mitre.org/data/slices/1000.html contains 944 data points with 23 columns. For the experiments, we selected three columns (i.e., CWE-ID, Name, Weakness Abstraction, Description). The Weakness Abstraction has five unique values as presented in Figure 3. The dataset includes five classes in “ WeaknessAbstraction ” column, Base sample of 524, Variant sample of 292, Class sample of 111, Pillar sample of 10, and a Compound sample of 7.



 Refer to caption 
Fig. 3: Frequency of Weakness Abstraction Labels.




V-B Data Processing



In this experiment, all five abstraction classes were retained for classification. The Name and Description fields were concatenated 
  - rev_ev_8d6ea5b445b3806b37d0a484 · wrk_c32c0c0ab0f83d89c0bd3cef · parsed_aa8c0eeb0903f8823300106b [16000, 24000): using a [SEP] token after removing noise patterns and trimming whitespace. Figure 4 illustrates a sample of the processed dataset. Labels from Weakness Abstraction were encoded as integers (0–4) and tokenized using BertTokenizer. Data were split 75:25 for training and testing, with all inputs padded or truncated to a maximum sequence length of 128 tokens.



 Refer to caption 
Fig. 4: A sample of CWE dataset after data preprocessing

 Refer to caption 
Fig. 5: Model Accuracy Comparison Across Models






VI Results



VI-A Model Accuracy



Figure 5 compares the performance of various machine learning, deep learning, and transformer-based models in terms of their accuracy as the main metric.
RF achieved a baseline accuracy of 0.65, improving its performance to 0.69 with both SMOTE and ADASYN. SVM performed better than RF with an accuracy of 0.72, while SMOTE and ADASYN demonstrated the same performance, i.e., 0.71 and 0.72, respectively. Such findings suggest that oversampling is weakly helpful with classical models and helps address class imbalance.
Similarly, the vanilla CNN dropped from 0.71 to 0.55 with SMOTE and 0.51 with ADASYN,
while BiGRU fell from 0.70 to 0.53 and 0.44, respectively, confirming that oversampling can introduce noise that adversely impacts sequence-based and convolutional frameworks. BERT achieved an accuracy of 0.74, while the proposed Hierarchy-Aware RoBERTa achieved the highest accuracy of 0.76, demonstrating the advantage of structural priors over synthetic data generation.






VI-B Classification Performance 



TABLE I: Per-Class Performance of Models Across Data Augmentation Methods




Category	
Model	
Class	
BASELINE	
SMOTE	
ADASYN	


Precision	
Recall	
F1	
Precision	
Recall	
F1	
Precision	
Recall	
F1	




ML	
RF	
Base	
0.63	
0.95	
0.76	
0.68	
0.89	
0.77	
0.70	
0.86	
0.77	


Class	
0.50	
0.04	
0.07	
0.60	
0.32	
0.42	
0.67	
0.43	
0.52	


Compound	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	


Pillar	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	


Variant	
0.77	
0.37	
0.50	
0.76	
0.51	
0.61	
0.70	
0.53	
0.60	


	


Weighted

Average
	
0.65	
0.65	
0.58	
0.68	
0.69	
0.67	
0.68	
0.69	
0.68	


SVM	
Base	
0.74	
0.85	
0.79	
0.73	
0.84	
0.78	
0.74	
0.85	
0.79	


Class	
0.50	
0.46	
0.48	
0.50	
0.46	
0.48	
0.50	
0.46	
0.48	


Compound	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	


Pillar	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	


	
Variant	
0.78	
0.63	
0.70	
0.76	
0.62	
0.68	
0.78	
0.63	
0.70	


	
	


Weighted

Average
	
0.71	
0.72	
0.71	
0.70	
0.71	
0.70	
0.71	
0.72	
0.71	


DL	
CNN	
Base	
0.70	
0.92	
0.79	
0.70	
0.70	
0.70	
0.70	
0.66	
0.68	


Class	
0.56	
0.18	
0.27	
0.14	
0.11	
0.12	
0.09	
0.07	
0.08	


Compound	
0.00	
0.00	
0.00	
0.02	
0.50	
0.04	
0.02	
0.50	
0.04	


Pillar	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	


Variant	
0.79	
0.58	
0.67	
0.90	
0.48	
0.62	
0.79	
0.45	
0.57	


	


Weighted

Average
	
0.70	
0.71	
0.68	
0.68	
0.56	
0.60	
0.64	
0.52	
0.56	


BI-GRU	
Base	
0.74	
0.80	
0.77	
0.81	
0.56	
0.67	
0.77	
0.41	
0.54	


Class	
0.50	
0.32	
0.39	
0.19	
0.14	
0.16	
0.22	
0.25	
0.23	


Compound	
0.00	
0.00	
0.00	
0.00	
0.00	
0.00	
0.02	
0.50	
0.04	


Pillar	
0.00	
0.00	
0.00	
0.11	
1.00	
0.20	
0.06	
0.50	
0.11	


Variant	
0.70	
0.73	
0.71	
0.61	
0.63	
0.62	
0.66	
0.58	
0.61	


	


Weighted

Average
	
0.68	
0.71	
0.69	
0.66	
0.53	
0.58	
0.66	
0.44	
0.52	


BERT	
Base	
0.82	
0.75	
0.78	
-	
-	
-	
-	
-	
-	


Class	
0.57	
0.43	
0.49	
-	
-	
-	
-	
-	
-	


Compound	
0.00	
0.00	
0.00	
-	
-	
-	
-	
-	
-	


	
Pillar	
0.00	
0.00	
0.00	
-	
-	
-	
-	
-	
-	


	
Variant	
0.69	
0.89	
0.78	
-	
-	
-	
-	
-	
-	


	
	


Weighted

Average
	
0.74	
0.74	
0.73	
-	
-	
-	
-	
-	
-	


Ours	
Hierarchy-Aware RoBERTa	
Base	
0.78	
0.85	
0.81	
-	
-	
-	
-	
-	
-	


Class	
0.56	
0.64	
0.60	
-	
-	
-	
-	
-	
-	


Compound	
0.00	
0.00	
0.00	
-	
-	
-	
-	
-	
-	


Pillar	
0.00	
0.00	
0.00	
-	
-	
-	
-	
-	
-	


Variant	
0.84	
0.76	
0.76	
-	
-	
-	
-	
-	
-	


	


Weighted

Average
	
0.76	
0.76	
0.76	
-	
-	
-	
-	
-	
-	







Table I reports the precision, recall, and F1-score per-class across all models and augmentation conditions.
The improvement was primarily observed in minority classes. For example, the Class F1-score
increased from 0.07 to 0.42 with SMOTE and 0.52 with ADASYN for RF. However, Compound and Pillar remained at 0.00 F1 across all settings. SVM showed stronger overall performance with a weighted F1 of 0.71, maintaining stable scores of 0.70-0.71 under both oversampling methods,
indicating robustness on well-represented classes.




For deep learning models, CNN achieved a baseline weighted F1 of 0.68, with strong performance on Base (F1 =0.79 ) and Variant (F1 =0.67 ). However, applying SMOTE and ADASYN reduced the performance to 0.60 and 0.56, respectively, with Class F1 dropping to as
low as 0.08 under ADASYN. BiGRU achieved a baseline weighted F1 of 0.69, dropping to 0.58 with SMOTE and 0.52 with ADASYN, with substantial degradation in minority classes, highlighting the sensitivity of sequence-based models to oversampling-induced noise.




Transformer-based BERT achieved a strong baseline weighted F1 of 0.73, driven by high performance on Base (F1 =0.78 ) and Variant (F1 =0.78 ). No augmentation was applied for BERT, as its contextual embeddings were sufficient without synthetic oversampling. Our Hierarchy-Aware RoBERTa further improved performance, achieving the highest weighted F1 of 0.76,
consistently outperforming all models across Base (F1 =0.81 ), Class (F1 =0.60 ), and Variant (F1 =0.76 ). In particular, Compound and Pillar remain at 0.00 F1 in all models, reflecting the persistent challenge of supervised learning under extreme
data sparsity.








VII Discussion



Although data augmentation techniques such as SMOTE and ADASYN are widely used to address class imbalance in classical machine learning, they are not well suited for transformer-based models. BERT does not use fixed, low-dimensional feature vectors, but learns contextualized, high-dimensional semantic representations directly from raw text, meaning that synthetic interpolation produces samples that lack linguistic coherence and add noise rather than signal.
For CNN and BiGRU models, small perturbations in embedding space correspond to large taxonomic shifts, causing models to overfit to synthetic artifacts and degrading generalization
performance on minority and hierarchical classes.




Furthermore, SMOTE and ADASYN do not conserve the hierarchical relationship that exists within the data. Classes such as Variant are semantically dependent on their parent classes (e.g., Base). Synthetic oversampling does not respect such constraints and can produce samples that are inconsistent with their underlying class structure and confuse the model during training.
In the CWE taxonomy, each entry links to a Related Weakness via an explicit parent-child chain, meaning errors at higher abstraction levels cascade downward to finer-grained classes, a structural dependency that oversampling methods ignore entirely by treating each sample
as an independent entity in a flat feature space. CWEs are not isolated texts but are organized as a tree structured graph where more abstract weaknesses act as semantic parents to narrower ones, and interpolating between embeddings from different parent nodes produces representations of
non-existent or indistinct weaknesses, giving statistically balanced but structurally invalid embeddings.




Our Hierarchy-Aware RoBERTa model explicitly incorporates structural knowledge by introducing a learnable parent embedding. In the CWE taxonomy, weakness abstractions are strictly hierarchical. For instance, a "Variant" class is semantically and structurally dependent on its corresponding "Base" parent. To model this dependency, we formulate the classification task not as an independent prediction  P(Y_{child}|X_{text}) , but as a conditional probability problem  P(Y_{child}|X_{text},Y_{parent}) . We utilize "
  - rev_ev_d846e0fdac6ecf102ec99627 · wrk_c32c0c0ab0f83d89c0bd3cef · parsed_aa8c0eeb0903f8823300106b [24000, 32000): Parent ID" as a structural prior to guide the model to learn that if the parent is a Base type, the child is likely a Variant. We define two input vectors: Text Vector ( V_{text} ): The output from BERT (768 dimensions). Parent Vector ( V_{graph} ): A learnable embedding for the parent ID (24 dimensions). The model fuses them via concatenation: V_{final}=\text{Concat}(V_{text},V_{graph}) ,  V_{final}\in\mathbb{R}^{768+24} . The classifier then predicts based on this combined knowledge:  y_{pred}=\text{Softmax}(W\cdot V_{final}+b) .




VII-A Limitations of the Hierarchy-Aware RoBERTa Model



Despite its improved performance, the proposed Hierarchy-Aware RoBERTa model has several limitations.
First, the architecture assumes parent-level metadata availability during inference, though this is consistent with coarse-to-fine vulnerability pipelines where high-level categories are readily identifiable via static analysis tools (SAST) or manual triage. Second, the hierarchy is treated as fixed, and the model may not generalize to new or rearranged nodes without retraining, as the CWE taxonomy is subject to continual updates. Third, only direct parent information is captured,
disregarding multi-hop ancestors, sibling relationships, and tree depth, which may limit discrimination among deeply nested classes such as Compound and Pillar. When training data is virtually absent, hierarchy awareness alone is insufficient, suggesting that weak supervision or external knowledge may be necessary. Finally, the learnable parent embeddings add
modest parameter overhead that could hinder scaling to large taxonomies, and the approach has been evaluated only within the CWE domain, leaving generalizability to other hierarchical tasks empirically unvalidated.








VIII Conclusion



This study examined the effectiveness of oversampling techniques and hierarchy-aware modeling to address class imbalance in CWE vulnerability classification. Through extensive experimentation, we demonstrated that commonly used oversampling methods, such as SMOTE and ADASYN, provide limited benefits for machine learning models (i.e., RF and SVM) and consistently degrade performance for deep learning models (i.e., CNN and BiGRU). These methods generate synthetic samples through linear interpolation in embedding space, an assumption that does not hold for contextualized text representations and often disrupts the semantic and hierarchical integrity of CWE labels.




To overcome these limitations, we proposed a Hierarchy-Aware RoBERTa model that explicitly integrates parent–child relationships from the CWE taxonomy into the classification process. By incorporating learnable parent embeddings alongside contextual language representations, the model enforces structural consistency and improves discrimination among minority and semantically dependent classes. The proposed model achieves a weighted F1-score of  0.76  without data augmentation, outperforming all baselines, including BERT, which achieved  0.74 , demonstrating that structural priors are more effective than synthetic data generation in hierarchical imbalanced cybersecurity datasets.




Despite these gains, extremely sparse categories such as Compound and Pillar remain difficult to predict, highlighting the inherent limitations of supervised learning when training data is severely limited. Future research may extend the hierarchy-aware framework to incorporate multi-hop ancestry and graph neural networks over the full CWE hierarchy, explore weak supervision and
label propagation for extremely sparse classes, and evaluate the proposed approach across other hierarchical cybersecurity datasets to establish its generalizability beyond the CWE domain.






Acknowledgment



This research is partially supported by the U.S. National Science Foundation (Award #: 2319802).






References



[1]
E. Aghaei, X. Niu, W. Shadid, and E. Al-Shaer (2022)

Securebert: a domain-specific language model for cybersecurity.

In International Conference on Security and Privacy in Communication Systems,

pp. 39–56.

Cited by: §III-C1,
§IV-C,
§IV-C.


[2]
L. Breiman (2001)

Random forests.

Machine learning 45 (1), pp. 5–32.

Cited by: §II-B,
§III-A1.


[3]
N. V. Chawla, K. W. Bowyer, L. O. Hall, and W. P. Kegelmeyer (2002)

SMOTE: synthetic minority over-sampling technique.

Journal of Artificial Intelligence Research 16, pp. 321–357.

External Links: Link

Cited by: §I,
§II-C.


[4]
B. Chhetri and A. S. Namin (2025)

The application of transformer-based models for predicting consequences of cyber attacks.

In 2025 IEEE 49th Annual Computers, Software, and Applications Conference (COMPSAC),

pp. 523–532.

Cited by: §I,
§II-A.


[5]
J. Chung, C. Gulcehre, K. Cho, and Y. Bengio (2014)

Empirical evaluation of gated recurrent neural networks on sequence modeling.

arXiv preprint arXiv:1412.3555.

Cited by: §I,
§III-B2.


[6]
C. Contreras, H. Dokic, Z. Huang, D. Stan Raicu, J. Furst, and R. Tchoua (2023)

Multiclass classification of software vulnerabilities with deep learning.

In Proceedings of the 2023 15th International Conference on Machine Learning and Computing,

pp. 134–140.

Cited by: §II-A.


[7]
S. S. Das, E. Serra, M. Halappanavar, A. Pothen, and E. Al-Shaer (2021)

V2w-bert: a framework for effective hierarchical multiclass classification of software vulnerabilities.

In 2021 IEEE 8th International Conference on Data Science and Advanced Analytics (DSAA),

pp. 1–12.

Cited by: §II-B.


[8]
J. Devlin, M. Chang, K. Lee, and K. Toutanova (2019)

Bert: pre-training of deep bidirectional transformers for language understanding.

In Proceedings of the 2019 conference of the North American chapter of the association for computational linguistics: human language technologies, volume 1 (long and short papers),

pp. 4171–4186.

Cited by: §I,
§III-C1.


[9]
H. He, Y. Bai, E. A. Garcia, and S. Li (2008)

ADASYN: adaptive synthetic sampling approach for imbalanced learning.

In IEEE International Joint Conference on Neural Networks (IJCNN),

pp. 1322–1328.

External Links: Link

Cited by: §I,
§II-C.


[10]
M. A. Hearst, S. T. Dumais, E. Osuna, J. Platt, and B. Scholkopf (1998)

Support vector machines.

IEEE Intelligent Systems and their applications 13 (4), pp. 18–28.

Cited by: §II-B,
§III-A2.


[11]
R. Jiang, M. Liu, H. Liu, and Y. Yu (2025)

Hierarchy-consistent learning and adaptive loss balancing for hierarchical multi-label classification.

In Proceedings of the 34th ACM International Conference on Information and Knowledge Management,

pp. 1190–1199.

Cited by: §I,
§I.


[12]
S. Kishanthan and A. Hevapathige (2025)

Deep learning meets oversampling: a learning framework to handle imbalanced classification.

International Journal of Information Technology, pp. 1–13.

Cited by: §II-C.


[13]
K. Kota A. Manjunatha et al. (2024)

CWE prediction using cve description-the semantic similarity approach.

Procedia Computer Science 235, pp. 1167–1178.

External Links: Document

Cited by: §II-B.


[14]
Y. Liu, M. Ott, N. Goyal, J. Du, M. Joshi, D. Chen, O. Levy, M. Lewis, L. Zettlemoyer, and V. Stoyanov (2019)

Roberta: a robustly optimized bert pretraining approach.

arXiv preprint arXiv:1907.11692.

Cited by: §I,
§III-C1.


[15]
MITRE (2025)

CWE- home.

Note: https://cwe.mitre.org/about/indexAccessed: Dec. 14, 2025

Cited by: §I.


[16]
H. Turtiainen and A. Costin (2024)

VulnBERTa: on automating CWE weakness assignment and improving the quality of cybersecurity CVE vulnerabilities through ml/nlp.

In 2024 IEEE European Symposium on Security and Privacy Workshops (EuroS&PW),

pp. 618–625.

External Links: Document

Cited by: §II-A.


[17]
R. Yamashita, M. Nishio, R. K. G. Do, and K. Togashi (2018)

Convolutional neural networks: an overview and application in radiology.

Insights into imaging 9 (4), pp. 611–629.

Cited by: §I,
§III-B1.


[18]
C. Yang, E. A. Fridgeirsson, J. A. Kors, J. M. Reps, and P. R. Rijnbeek (2024)

Impact of random oversampling and rando
  - rev_ev_53b42dcad55b8339aae14b3f · wrk_f5feeb812528788c07e401eb · parsed_af035951ac6d23687c07987c [0, 8000): 
ZeroR@CHiPSAL 2026: Two-Stage Vision-Language Adaptation with Contrastive Learning for Nepali Meme Classification


Abstract

    
This paper presents our system for the CHiPSAL 2026 shared task on multimodal hate speech and sentiment detection in Nepali memes. We address both subtasks: binary hate speech classification and three-class sentiment analysis. Our approach adapts the Robust Adaptation of Hateful Meme Detection (RA-HMD) framework using Qwen3-VL-8B-Instruct, a state-of-the-art vision-language model with native Devanagari support. We employ a two-stage training pipeline: (1) LoRA fine-tuning with an MLP projection head for generative classification, and (2) contrastive backbone fine-tuning with supervised InfoNCE loss. We handle class imbalance through minority oversampling, image augmentation, and focal loss. At inference, we ensemble Stage 1 token probabilities with Stage 2 classifier scores using validation-tuned weights. Our end-to-end approach eliminates error propagation from separate OCR and translation pipelines by leveraging the model’s native Devanagari understanding. Our system achieved 2nd place on hate speech detection (F1: 0.797) and 4th place on sentiment analysis (F1: 0.518). We provide detailed ablations, error analysis, and insights into adapting large vision-language models for low-resource South Asian languages.





Keywords: hate speech detection, sentiment analysis, vision-language models, Nepali, multimodal, contrastive learning, low-resource languages

  












    




Nitiz Khanal	


Pulchowk Campus, Institute of Engineering, Tribhuvan University	


Lalitpur, Nepal	


khanalnitij20@gmail.com	



Abstract content



  



1.  Introduction



The proliferation of memes on social media platforms has created new challenges for content moderation systems. Unlike traditional text or image classification, memes require understanding the complex interplay between visual and textual elements, where meaning often emerges from their combination rather than either modality alone (Kiela et al., 2020). A seemingly innocuous image paired with specific text can convey hate, while aggressive text on a humorous image might be entirely benign. This multimodal reasoning challenge is further compounded for low-resource languages, where annotated datasets are scarce and pre-trained models have limited exposure to the language and its cultural context (Parihar et al., 2021).




Nepali, spoken by approximately 32 million people, presents unique challenges for automated content moderation. The language uses Devanagari script, which is embedded directly into meme images rather than appearing as separate text. Cultural references, humor styles, and implicit meanings rooted in Nepali society add layers of complexity that general-purpose models may not capture. Furthermore, the code-mixing of Nepali with English, common in social media, creates additional processing challenges.




The Second Workshop on Challenges in Processing South Asian Languages (CHiPSAL 2026), co-located with LREC-COLING 2026, addresses these challenges through shared tasks focused on South Asian language processing (Sarveswaran et al., 2026). We participated in the multimodal hate and sentiment detection task (Thapa et al., 2026), which provides carefully curated Nepali meme datasets collected from social media platforms (Thapa et al., 2025b; Thapa et al., 2025c; Bhandari et al., 2023). The shared task comprises two subtasks:





• 

Subtask A – Hate Speech Detection: Binary classification of memes as hateful (content targeting groups based on ethnicity, religion, gender, or caste, or promoting violence/discrimination) or safe.




• 

Subtask B – Sentiment Analysis: Three-class classification of memes into negative, neutral, or positive sentiment categories.








Our approach leverages recent advances in vision-language models (VLMs), specifically adapting the Robust Adaptation of Large Multimodal Models (RA-HMD) framework (Mei et al., 2025) for low-resource Nepali content. Rather than constructing complex pipelines involving OCR extraction, machine translation, and separate text/image encoders, we leverage Qwen3-VL-8B-Instruct (Wang et al., 2024), a state-of-the-art VLM with native support for multiple scripts including Devanagari. This end-to-end approach eliminates error propagation that would occur in pipeline-based systems.




Our key contributions are:


1. 

A two-stage training framework combining generative fine-tuning with contrastive learning, adapted from RA-HMD for low-resource multimodal classification.




2. 

Task-specific configurations addressing the distinct challenges of binary hate speech detection versus three-class sentiment analysis.








Our system achieved 2nd place on hate speech detection (F1: 0.797) and 4th place on sentiment analysis (F1: 0.518), demonstrating the effectiveness of adapting modern VLMs for low-resource multimodal tasks.






2.  Related Work



2.1.  Multimodal Hate Speech Detection



The challenge of detecting hate speech in multimodal content gained significant attention with the Facebook Hateful Memes Challenge (Kiela et al., 2020), which demonstrated that simple fusion of unimodal representations is insufficient. The challenge showed that even state-of-the-art vision and language models struggled when hate was conveyed through subtle interactions between image and text.




Subsequent work has explored various fusion strategies, from early fusion approaches that concatenate features to more sophisticated cross-modal attention mechanisms. Pramanick et al. (2021) introduced methods for detecting harmful memes and identifying their targets, while Bhandari et al. (2023) extended multimodal hate speech analysis to crisis contexts with the CrisisHateMM dataset, providing annotation schemas for directed and undirected hate.




More recently, Mei et al. (2024) proposed retrieval-guided contrastive learning for hateful meme detection, using similar training samples to guide representation learning. This work was extended by Mei et al. (2025) with the RA-HMD framework, which combines LoRA fine-tuning with rationale-aware contrastive learning, achieving state-of-the-art results on multiple English hateful meme datasets including HatefulMemes, MAMI, and PrideMM. Our work adapts this framework for low-resource Nepali content.






2.2.  Vision-Language Models



The emergence of large vision-language models has transformed multimodal understanding. Early approaches like CLIP (Radford et al., 2021) learned joint image-text representations through contrastive learning on web-scale data. More recent instruction-tuned models like LLaVA (Liu et al., 2024) and the Qwen-VL family (Wang et al., 2024) can follow complex multimodal instructions and generate detailed responses.




Qwen3-VL-8B-Instruct, which we use as our backbone, represents a significant advancement in multimodal understanding. The model supports dynamic image resolution, multiple languages including those using non-Latin scripts, and demonstrates strong performance across diverse vision-language benchmarks. Critically for our application, it has native support for Devanagari script, enabling end-to-end processing of Nepali text embedded in images without requiring separate OCR.






2.3.  Parameter-Efficient Fine-Tuning



Fine-tuning large models on downstream tasks is computationally expensive and can lead to catastrophic forgetting. Low-Rank Adaptation (LoRA) (Hu et al., 2022) addresses this by freezing pre-trained weights and injecting trainable rank decomposition matrices into transformer layers. This approach reduces trainable parameters by orders of magnitude while maintaining competitive performance.




For vision-language models, LoRA has proven particularly effective, allowing adaptation to new tasks and domains without the computational cost of full fine-tuning. We apply LoRA to all linear projections in Qwen3-VL, enabling efficient adap
  - rev_ev_bdd2f19ed9d83e2543ddc448 · wrk_f5feeb812528788c07e401eb · parsed_af035951ac6d23687c07987c [8000, 16000): tation to Nepali meme classification.






2.4.  Contrastive Learning for Classification



Supervised contrastive learning (Khosla et al., 2020) extends the self-supervised contrastive paradigm by leveraging label information. The objective pulls together representations of samples from the same class while pushing apart representations from different classes. The InfoNCE loss (van den Oord et al., 2018) provides a principled framework for this objective.




For content moderation tasks, contrastive learning helps learn discriminative representations that capture subtle differences between classes. Mei et al. (2024) and Mei et al. (2025) demonstrated its effectiveness for hateful meme detection, and we adapt this approach for Nepali content.






2.5.  Low-Resource Language Processing



Processing low-resource languages presents unique challenges due to limited training data, fewer pre-trained resources, and distinct linguistic characteristics. Large language models have shown promise for such languages through cross-lingual transfer (Thapa et al., 2025a), but multimodal tasks in low-resource settings remain underexplored.




The CHiPSAL workshop series (Sarveswaran et al., 2026) aims to address these gaps for South Asian languages. Prior work on Nepali NLP has focused primarily on text classification and named entity recognition, with multimodal analysis receiving limited attention. Our work contributes to this emerging area by demonstrating effective adaptation of state-of-the-art VLMs for Nepali multimodal content.








3.  Dataset and Task Description



3.1.  Dataset Overview



The shared task provides Nepali meme datasets collected from various social media platforms (Thapa et al., 2025b; Thapa et al., 2025c). The memes contain Devanagari text embedded in images, often with code-mixing between Nepali and English. The annotation follows established protocols for multimodal hate speech (Bhandari et al., 2023).






3.2.  Subtask A: Hate Speech Detection



The hate speech dataset contains approximately 1,068 memes with binary labels:


• 

Hate (1): Content that attacks, demeans, or incites hatred against individuals or groups based on protected characteristics including ethnicity, religion, gender, caste, nationality, or disability. This also includes content promoting violence or discrimination.




• 

Safe (0): Content that does not contain hate speech, including neutral information, positive messages, and humor that does not target protected groups.








The dataset exhibits class imbalance, with safe memes being more frequent than hateful ones. This imbalance reflects the natural distribution of content on social media but poses challenges for classification.






3.3.  Subtask B: Sentiment Analysis



The sentiment dataset contains memes labeled with three categories:


• 

Negative (0): Content expressing criticism, mockery, sadness, anger, frustration, disappointment, or pessimism.




• 

Neutral (1): Factual information, observations, or content without clear emotional valence.




• 

Positive (2): Content expressing joy, humor, encouragement, celebration, love, hope, or optimism.








The neutral class dominates the distribution, creating a significant class imbalance challenge. Additionally, the boundary between categories can be subjective, particularly for humorous content that may express negativity in a playful manner.






3.4.  Evaluation Metric



Both subtasks use macro F1-score as the primary evaluation metric:




	
 \text{Macro F1}=\frac{1}{C}\sum_{c=1}^{C}\text{F1}_{c} 	
	
(1)	


where  C  is the number of classes and  \text{F1}_{c}  is the F1-score for class  c . This metric gives equal weight to each class regardless of frequency, making it particularly appropriate for imbalanced datasets.






3.5.  Data Preparation



We create an 85/15 stratified train/validation split (random seed 42) to tune hyperparameters and ensemble weights. Stratification ensures that class proportions are preserved in both splits. All images are converted to RGB format for consistency. We do not use any external data or pre-training beyond the provided training set and the base Qwen3-VL model.








4.  Methodology



Our system follows a two-stage training pipeline adapted from the RA-HMD framework (Mei et al., 2025). Figure 1 illustrates the overall architecture.



Input: Meme + textQwen3-VL + LoRA \mathbf{h}\in\mathbb{R}^{4096} LM HeadStage 1 p^{(1)} MLP \,{\to}\,\mathbf{z} Stage 2 \mathcal{L}_{\mathrm{con}} Clf  \to p^{(2)}  w\cdot p^{(1)}+(1{-}w)\cdot p^{(2)} Ensemble \hat{y}=\arg\max Output
Figure 1: Architecture overview. Stage 1 uses the LM head for token
probabilities. Stage 2 adds an MLP projection with contrastive loss
( \mathcal{L}_{\mathrm{con}} ) and a classifier. Outputs are ensembled
and the final prediction is made via argmax.


4.1.  Base Model Selection



We select Qwen3-VL-8B-Instruct as our backbone for several reasons:


• 

Native Devanagari support: The model can read and understand text in Devanagari script directly from images, eliminating the need for separate OCR.




• 

Strong multilingual capabilities: Pre-training on diverse multilingual data enables transfer to low-resource languages like Nepali.




• 

Dynamic resolution: The model handles images of varying sizes (min:  256\times 28^{2} , max:  512\times 28^{2}  pixels) without fixed resizing.




• 

Instruction following: The model can follow complex task instructions, enabling prompt-based classification.










4.2.  Stage 1: Generative Fine-Tuning with LoRA



In Stage 1, we fine-tune the model to generate class labels directly from meme images. This generative approach leverages the model’s pre-trained language understanding capabilities.




4.2.1.  Low-Rank Adaptation (LoRA)



Rather than fine-tuning all parameters, we apply LoRA (Hu et al., 2022) to inject trainable low-rank matrices into the model. For a pre-trained weight matrix  W_{0}\in\mathbb{R}^{d\times k} , LoRA adds:




	
 W=W_{0}+\Delta W=W_{0}+BA 	
	
(2)	


where  B\in\mathbb{R}^{d\times r} ,  A\in\mathbb{R}^{r\times k} , and  r\ll\min(d,k)  is the rank. The scaling factor  \alpha/r  modulates the contribution of the adaptation.
Table 1 shows task-specific LoRA configurations.







Parameter	
Hate Speech	
Sentiment	


Rank ( r )	
64	
32	


Alpha ( \alpha )	
128	
64	


Scaling ( \alpha/r )	
2.0	
2.0	


Dropout	
0.05	
0.1	


Trainable params	
 \sim 0.5%	
 \sim 0.25%	



Table 1: LoRA configurations. Sentiment uses smaller rank and higher dropout to prevent overfitting on the three-class problem.




4.2.2.  Task-Specific Prompts



We design prompts that establish the model’s role and provide clear classification criteria.




Hate Speech Detection Prompts:




System prompt: “You are an expert at detecting hate speech in Nepali memes. Analyze both the visual content and any Nepali/Devanagari text in the image. Consider cultural context, targeted groups (ethnicity, religion, gender, caste), and implicit meanings.”




User prompt: “Is this Nepali meme hateful?”




Categories:


• 

Hate: Content that targets or attacks groups based on ethnicity, religion, gender, caste, or promotes violence/discrimination




• 

Safe: Non-hateful content (neutral, positive, jokes without targeting groups)








Answer with one word only: Hate or Safe.




Answer:




Sentiment Analysis Prompts:




System prompt: “You are an expert at analyzing sentiment in Nepali memes and social media content. You understand Nepali culture, humor, sarcasm, and emotional expression. Analyze both the visual elements (images, facial expressions, symbols) and Devanagari/English text. Pay attention to cultural references, meme templates, and contextual meaning.”




User prompt: “Analyze the overall sentiment of this Nepali meme.”




Categories:


• 

Negative: Expresses criticism, mockery, sadness, anger, frustration, disappointment, or pessimism




• 

Neutral: Factual information, obse
  - rev_ev_b3d07459e8b0d4e778021a4f · wrk_f5feeb812528788c07e401eb · parsed_af035951ac6d23687c07987c [16000, 24000): rvations, or content without clear emotional valence




• 

Positive: Expresses joy, humor, encouragement, celebration, love, hope, or optimism








Consider: (1) Visual content and facial expressions, (2) Text meaning (literal and contextual), (3) Cultural context and references, (4) Overall emotional tone.




Respond with ONLY one word: Negative, Neutral, or Positive.




Answer:






4.2.3.  MLP Projection Head



Alongside LoRA, we train an MLP projection head that maps the model’s last hidden state to a lower-dimensional embedding space:




	
 \displaystyle\mathbf{h}_{1} 	
 \displaystyle=\text{GELU}(W_{1}\mathbf{h}+b_{1}) 	
	
(3)	


	
 \displaystyle\mathbf{h}_{2} 	
 \displaystyle=\text{LayerNorm}(\mathbf{h}_{1}) 	
	
(4)	


	
 \displaystyle\mathbf{z} 	
 \displaystyle=W_{2}\mathbf{h}_{2}+b_{2} 	
	
(5)	


where  \mathbf{h}\in\mathbb{R}^{4096}  is the last hidden state,  W_{1}\in\mathbb{R}^{2048\times 4096} ,  W_{2}\in\mathbb{R}^{512\times 2048} , and  \mathbf{z}\in\mathbb{R}^{512}  is the projected embedding.




This projection head serves two purposes: (1) dimensionality reduction for efficient contrastive learning in Stage 2, and (2) learning task-specific representations beyond what the language model head captures.






4.2.4.  Training Objective



The Stage 1 training objective is the standard language modeling loss, but computed only over the target tokens. Given a prompt  x  and target label  y  (e.g., “Hate” or “Safe”), we minimize:




	
 \mathcal{L}_{\text{LM}}=-\log P(y|x,\text{image}) 	
	
(6)	





We mask the prompt tokens (set labels to -100) so that gradients flow only through the answer tokens. This focuses learning on the classification decision.






4.2.5.  Class Imbalance Handling



Both datasets exhibit significant class imbalance. We employ three complementary strategies:




Minority Class Oversampling:



We duplicate minority class samples to achieve balanced class frequencies. For hate speech, we target a 1:1 ratio (hate:safe). For sentiment, we target 1:1:1 (negative:neutral:positive). The majority class is not downsampled to preserve all available information.






Image Augmentation:



Oversampled (duplicated) images undergo random transformations to increase diversity and prevent the model from memorizing specific samples. With 80% probability, we apply:


• 

Horizontal flip: 50% probability




• 

Rotation: uniform in  [-15\degree,+15\degree] 




• 

Brightness adjustment: factor in  [0.8,1.2] 




• 

Contrast adjustment: factor in  [0.8,1.2] 




• 

Saturation adjustment: factor in  [0.8,1.2] 





Each transformation is applied independently with 50% probability, creating diverse augmented versions.






Focal Loss (Sentiment Only):



For the three-class sentiment task, we additionally use focal loss (Lin et al., 2017):




	
 \mathcal{L}_{\text{focal}}=-\alpha_{t}(1-p_{t})^{\gamma}\log(p_{t}) 	
	
(7)	


with focusing parameter  \gamma=2.0 . The modulating factor  (1-p_{t})^{\gamma}  reduces the loss contribution from easy examples, focusing training on hard cases. Class weights  \alpha_{t}  are set to inverse class frequencies.








4.2.6.  Training Configuration








Parameter
	
Hate Speech	
Sentiment	




Learning rate
	
 5\times 10^{-5} 	
 1\times 10^{-4} 	




Batch size
	
2	
2	




Gradient accum.
	
8	
12	




Effective batch
	
16	
24	




Epochs
	
5	
5	




Optimizer
	
AdamW ( \beta_{1} =0.9,  \beta_{2} =0.999)	




Weight decay
	
0.01	




Epsilon
	
 10^{-8} 	




LR scheduler
	
Cosine, 10% warmup	




Grad. clipping
	
1.0	




Precision
	
bfloat16 mixed	



Table 2: Stage 1 training configurations.


The sentiment task uses a higher learning rate and larger effective batch size. We found this necessary for the more complex three-class decision boundary.








4.3.  Stage 2: Contrastive Backbone Fine-Tuning



Stage 2 continues training the LoRA layers and MLP with a joint classification and contrastive objective. The goal is to learn embeddings where same-class samples cluster together while different-class samples are pushed apart.




4.3.1.  Linear Classifier



We add a linear classifier on the projected embeddings:




	
 \mathbf{y}=W_{c}\mathbf{z}+b_{c} 	
	
(8)	


where  W_{c}\in\mathbb{R}^{C\times 512} ,  b_{c}\in\mathbb{R}^{C} , and  C  is the number of classes (2 for hate speech, 3 for sentiment).






4.3.2.  Supervised Contrastive Loss



We use a supervised variant of InfoNCE loss (van den Oord et al., 2018; Khosla et al., 2020). For each anchor embedding  \mathbf{z}_{i}  with label  y_{i} , we sample  k^{+}  positive embeddings (same label) and  k^{-}  negative embeddings (different labels) from the training set.




The contrastive loss is:




	
 \mathcal{L}_{\text{con}}=-\frac{1}{k^{+}}\sum_{j=1}^{k^{+}}\log\frac{\exp(s_{ij}^{+}/\tau)}{D_{i}} 	
	
(9)	


where  s_{ij}^{+}=\text{sim}(\mathbf{z}_{i},\mathbf{z}_{j}^{+})  is the cosine similarity between anchor  i  and positive  j , and the denominator is:




	
 D_{i}=\sum_{p=1}^{k^{+}}\exp(s_{ip}^{+}/\tau)+\sum_{n=1}^{k^{-}}\exp(s_{in}^{-}/\tau) 	
	
(10)	





where  \text{sim}(\mathbf{a},\mathbf{b})=\mathbf{a}^{\top}\mathbf{b}/(\|\mathbf{a}\|\|\mathbf{b}\|)  is cosine similarity and  \tau=0.07  is the temperature parameter. All embeddings are L2-normalized before computing similarity.




The temperature  \tau  controls the concentration of the distribution. Lower temperatures make the model more sensitive to hard negatives but can lead to training instability. We use  \tau=0.07  following prior work (Khosla et al., 2020).






4.3.3.  Joint Training Objective



The Stage 2 loss combines classification and contrastive terms:




	
 \mathcal{L}=\lambda_{\text{cls}}\mathcal{L}_{\text{cls}}+\lambda_{\text{con}}\mathcal{L}_{\text{con}} 	
	
(11)	





For hate speech:  \lambda_{\text{cls}}=1.0 ,  \lambda_{\text{con}}=0.3 . The classification loss uses label smoothing of 0.05 to prevent overconfident predictions.




For sentiment:  \lambda_{\text{cls}}=1.0 ,  \lambda_{\text{con}}=0.4 . The classification loss uses inverse-frequency class weights to handle imbalance.






4.3.4.  Stage 2 Training Configuration



Table 3 shows Stage 2 hyperparameters. A key difference from Stage 1 is the much lower backbone learning rate and stronger regularization, especially for sentiment.









Parameter
	
Hate Speech	
Sentiment	




Backbone LR
	
 2\times 10^{-5} 	
 5\times 10^{-6} 	




Classifier LR
	
 1\times 10^{-4} 	
 2\times 10^{-5} 	




Batch size
	
2	
2	




Gradient accum.
	
8	
12	




Epochs
	
5	
3	




Weight decay
	
0.01	
0.1	




Early stopping
	
–	
2	




Positives ( k^{+} )
	
3	
4	




Negatives ( k^{-} )
	
5	
6	




Temperature ( \tau )
	
0.07	
0.07	




 \lambda_{\text{con}} 
	
0.3	
0.4	




Label smoothing
	
0.05	
–	




Class weights
	
–	
Inverse freq.	



Table 3: Stage 2 training configurations. Sentiment uses aggressive regularization to prevent overfitting.


The sentiment task required substantially different settings:


• 

4 \times  lower backbone learning rate ( 5\times 10^{-6}  vs  2\times 10^{-5} )




• 

10 \times  higher weight decay (0.1 vs 0.01)




• 

Fewer epochs (3 vs 5) with early stopping








These aggressive regularization choices were necessary because the three-class sentiment task has a smaller effective training set per class and showed signs of overfitting early in our experiments.








4.4.  Inference and Ensemble



At inference time, we combine predictions from both stages to leverage their complementary strengths.




4.4.1.  Stage 1 Predictions



We extract token-level probabilities from the language model head. For hate speech:




	
 p_{\text{hate}}^{(1)}=\frac{\exp(l_{\text{Hate}})}{\exp(l_{\text{Hate}})+\exp(l_{\text{Safe}})} 	
	
(12)	


where  l_{\text{Hate}}  and  l_{\text{Safe}}  are logits for the respective tokens at the first generated position.




For sentiment, we similarly compute:




	
 p_{c}^{(1)}=\frac{\exp(l_{c})}{\sum_{c^{\prime}}\exp(l_{c^{\prim
  - rev_ev_5d6ebe9fc3e7aa2b9ef3216e · wrk_a53b1b65d7ec50cc48091c2b · parsed_031fb42dfd6d1bcf9759940c [0, 8000): Two-Stage Fine-Tuning of ResNet50 for High-Sensitivity Melanoma
                Detection on Dermoscopic Images

                              Aryan Bhagat
           MS Computer Science, Florida Atlantic University, Boca Raton, FL
                     bhagata2025@fau.edu | ORCID: 0009-0006-0508-791X
                                Preprint DOI: 10.5281/zenodo.20530235

                                      Abstract
Melanoma is the most dangerous form of skin cancer with five-year survival rates exceeding 99%
when detected early but falling sharply once the disease spreads. This paper proposes and evaluates
a two-stage fine-tuning approach for ResNet50 applied to binary melanoma classification on
dermoscopic images. The core challenges addressed are class imbalance and suboptimal transfer
learning from single-stage fine-tuning. After  stratified train/validation/test  splitting, random
oversampling was applied exclusively to the training set to achieve a 1:1 class balance. Stage 1
trained only the classification head with the ResNet50 base frozen, while Stage 2 fine-tuned all
layers jointly at a low learning rate of 1e-5 to prevent catastrophic forgetting of learned visual
features. On an independent test set of 3,826 images, the model achieved an AUC-ROC of 0.9559,
accuracy of 88.34%, sensitivity of 87.56%, specificity of 89.13%, and F1-score of 88.29%. An
ablation study confirms the two-stage protocol significantly outperforms single-stage fine-tuning,
with  sensitivity  gains  of over 4%. Grad-CAM  visualizations demonstrate  correct  lesion
localization. A fully deployable Streamlit detection application is provided alongside all training
code.


Keywords: Deep Learning, Melanoma Detection, ResNet50, Transfer Learning, Two-Stage Fine-
Tuning, HAM10000, Dermoscopy, Computer-Aided Diagnosis, Grad-CAM, Ablation Study, Skin
Cancer Classification



1. Introduction

Melanoma accounts for approximately 75% of all skin cancer deaths despite representing a small
fraction of cases. When detected at stage I the five-year survival rate exceeds 99%. Once the cancer
reaches stage IV that figure drops below 30% [1]. This survival gradient makes early automated
detection one of the most clinically impactful problems in medical image analysis.


Manual dermoscopic examination is subject to significant inter-observer variability even among
experienced dermatologists  [3]. Convolutional Neural Networks have demonstrated strong
performance on dermoscopic datasets but two recurring challenges limit clinical utility. First, class
imbalance causes models to be biased toward benign predictions which is dangerous for cancer




                                                   1screening. Second, standard single-stage fine-tuning often fails to fully adapt pretrained ImageNet
features to dermoscopic imaging patterns leading to suboptimal sensitivity.


This paper addresses both challenges  directly. A two-stage  training protocol ensures the
classification head stabilizes before the full network is fine-tuned at a low learning rate, preventing
catastrophic forgetting. The primary contributions are:

    •  A two-stage fine-tuning protocol validated through ablation study showing over 4%
        sensitivity gain versus single-stage fine-tuning on HAM10000.
    •   Rigorous evaluation on an independent test set of 3,826 images reporting AUC-ROC,
       accuracy, sensitivity, specificity, precision, and F1-score.
    •  Grad-CAM visualizations confirming correct dermoscopic lesion localization.
    •  A fully deployable Streamlit detection application with correct preprocessing alignment
      between training and inference.
    •  A fully reproducible experimental setup with all hyperparameters documented and code
       publicly available at https://github.com/Aryanbhagat23/melanoma-detection.


2. Related Work

Deep learning for skin lesion classification has advanced considerably since Esteva et al. [3]
demonstrated dermatologist-level performance using a fine-tuned Inception architecture on a large
proprietary dataset. Transfer learning from ImageNet has become the standard starting point for
dermoscopic classification.


Tschandl et al. [1] released the HAM10000 dataset which has become the primary benchmark for
melanoma detection research. The ISIC challenge series [4, 5] standardized evaluation protocols
enabling  direct  comparison  between  approaches. Among  ResNet-based  approaches  on
HAM10000  published AUC-ROC  scores  typically  range from  0.88  to  0.94  for  binary
classification.


Liu et al. [13] proposed an Adaptive Spatial Feature Fusion (ASFF) mechanism integrated into
ResNet50 that dynamically combines intermediate and high-level features via learnable spatial
weights, achieving 93.18% accuracy and AUC of 0.9717 on a balanced subset of ISIC 2020. Their
work demonstrates that architectural modifications to ResNet50 can improve performance beyond
standard fine-tuning. The present work investigates whether a carefully designed training protocol
alone, without architectural modification, can meaningfully improve performance. This training-
strategy  perspective   is  complementary  to  architectural  innovations  and  offers  lower
implementation complexity.





                                                   2Gessert et al. [6] showed ensemble methods using EfficientNet with metadata achieve strong
results but at the cost of multi-modal inputs. Adegun and Viriri [8] combined YOLOv5 and
ResNet50 for 98.8% accuracy but with substantially greater architectural complexity. Yosinski et
al. [9] demonstrated that feature transferability varies across network depth, which provides
theoretical motivation for staged training as a strategy to preserve useful low-level features while
adapting higher-level representations to the target domain.


A frequently overlooked source of performance degradation is preprocessing mismatch between
training and inference. Many published implementations train with ResNet50 preprocess_input
but use simple pixel division by 255 at inference time, introducing a systematic input distribution
mismatch that degrades real-world performance without affecting reported training metrics. The
present work explicitly addresses this by using identical preprocessing at both stages.



3. Materials and Methods

3.1 Dataset
The HAM10000 dataset from the ISIC archive [1] was used for all experiments. It contains 10,015
dermoscopic images across seven skin lesion categories collected from multiple clinical sites. The
classification task was binary: Melanoma (label 1) versus Benign (label 0). The ISIC 2025 version
with histopathologically confirmed labels was used.


3.2 Class Balancing and Data Pipeline
The original dataset is heavily imbalanced with benign lesions comprising approximately 82% of
samples. Random oversampling of the minority class achieved a 1:1 ratio yielding a balanced
dataset. The dataset was split into train, validation, and test sets prior to any oversampling. Random
oversampling was applied exclusively to the training set to prevent duplicate images from
appearing across splits. Figure 1 illustrates the complete dataset preparation pipeline.





                                                   3Figure 1. Dataset preparation and class balancing pipeline. The dataset is first split into train, validation,
 and test sets. Random oversampling is then applied to the training set only to achieve 1:1 class balance.


3.3 Data Splitting
Stratified sampling maintained the 1:1 class ratio across all subsets: 64% training (12,241 images),
16% validation (3,061 images), and 20% test (3,826 images). The test set was held out entirely
throughout training and hyperparameter selection.


3.4 Preprocessing and Augmentation
All images were resized to 224 x 224 pixels and preprocessed using ResNet50 preprocess_input
from TensorFlow, which subtracts ImageNet channel means. Using identical preprocessing during
both training and inferen
  - rev_ev_4f3d4e2075fcaaf98b749af2 · wrk_a53b1b65d7ec50cc48091c2b · parsed_031fb42dfd6d1bcf9759940c [8000, 16000): ce is critical. On-the-fly augmentation during training included random
horizontal flipping, random brightness adjustment with a maximum delta of 0.2, and random
saturation adjustment between 0.8 and 1.2. No augmentation was applied during validation or test
evaluation.





                                                   43.5 Model Architecture
ResNet50 pretrained on ImageNet was used as the feature extraction backbone with the original
classification head removed. A custom head was attached: GlobalAveragePooling2D to reduce
spatial dimensions, a Dense layer with 1,024 units and ReLU activation, and an output Dense layer
with 1 unit and Sigmoid activation for binary classification. Total parameters: 25,686,913. The
Sigmoid output directly produces the probability of malignancy enabling threshold adjustment at
inference time.


3.6 Two-Stage Training Protocol
Stage 1 froze all ResNet50 base layers and trained only the classification head for 15 epochs using
Adam at 1e-3 with ReduceLROnPlateau (factor 0.5, patience 3). This stabilizes the randomly
initialized head before any gradients reach the pretrained base, preventing early gradient instability
from corrupting the ImageNet features.


Stage 2 unfroze all layers and trained jointly at 1e-5 for up to 30 epochs. The low learning rate
prevents catastrophic forgetting where aggressive gradient updates overwrite learned visual
features. EarlyStopping (patience 10) and ModelCheckpoint saving best validation loss weights
were applied. Figure 2 illustrates the complete training protocol.


                        Table 1. Training Hyperparameters

 Parameter                                   Value

 Input image size                               224 x 224 pixels

 Batch size                                   32

 Stage 1 learning rate                               1e-3

 Stage 2 learning rate                               1e-5

 Stage 1 epochs                                15

 Stage 2 max epochs                            30

 Early stopping patience                         10

 ReduceLROnPlateau factor                          0.5

 ReduceLROnPlateau patience                    3

 Optimizer                             Adam

 Loss function                                    Binary cross-entropy

 Random seed                                 42




                                                   53.7 Ablation Study Design
To validate the two-stage protocol a single-stage baseline was trained by skipping Stage 1 entirely
and fine-tuning all layers from the start at 1e-5 for up to 45 epochs with identical callbacks, data
splits, preprocessing, and augmentation. The single-stage model exhibited severe overfitting
reaching 99.67% training accuracy while validation accuracy plateaued at 87.42% with a 12%
train/validation gap. By contrast the two-stage protocol achieved a much smaller generalization
gap confirming that Stage 1 head stabilization is essential for preventing overfitting.


3.8 Grad-CAM Implementation
Gradient-weighted Class Activation Mapping (Grad-CAM) [14] was implemented to visualize
which regions of the dermoscopic image most influenced predictions. Gradients of the predicted
class score with respect to the final convolutional layer feature maps were computed and weighted
to produce a heatmap overlaid on the input image. This provides qualitative evidence that the
model attends to lesion regions rather than background artifacts such as hair or rulers.


3.9 Evaluation Metrics
Final evaluation used best saved Stage 2 weights on the held-out test set. Metrics: AUC-ROC
(primary), accuracy, sensitivity (TP divided by TP plus FN), specificity (TN divided by TN plus
FP), precision (TP divided by TP plus FP), and F1-score (harmonic mean of precision and
sensitivity).



4. Results

4.1 Main Performance Metrics
Table 2 reports final performance on the independent test set of 3,826 images using best Stage 2
weights.





                                                   6          Table 2. Diagnostic Performance on Independent Test Set (N=3,826)

 Metric                                      Score

 AUC-ROC                                    0.9559

 Accuracy                                      0.8834 (88.34%)

 Sensitivity (Melanoma Recall)                    0.8756 (87.56%)

 Specificity (Benign Recall)                      0.8913 (89.13%)

 Precision                                      0.8903 (89.03%)

 F1-Score                                      0.8829 (88.29%)

The AUC-ROC of 0.9559 confirms strong discriminatory ability. Notably specificity of 89.13%
exceeds that reported by Liu et al. [13] of 85.42% demonstrating that the two-stage protocol is
particularly effective at reducing false positives.


4.2 Ablation Study
Table 3 presents the controlled comparison between single-stage and two-stage fine-tuning under
identical conditions. The two-stage approach outperforms single-stage fine-tuning across all
metrics, most significantly in sensitivity where the gain of over 4% represents approximately 161
additional melanoma cases correctly identified per 3,826 patients screened.


            Table 3. Ablation Study: Single-Stage vs Two-Stage Fine-Tuning

 Method                   Accuracy        Sensitivity       Specificity    AUC

 Single-Stage Fine-Tuning     86.41%        83.35%        86.18%         0.9201

 Two-Stage (Ours)           88.34%        87.56%        89.13%         0.9559

 Improvement               +1.93%        +4.21%        +2.95%         +0.0358


4.3 Confusion Matrix
The confusion matrix on the test set breaks down as: True Positives (TP) = 1,675 correctly
identified melanoma cases; True Negatives (TN) = 1,705 correctly identified benign cases; False
Positives (FP) = 208 benign cases incorrectly flagged; False Negatives (FN) = 238 melanoma cases
missed. The false negative count of 238 represents the primary area for future improvement.





                                                   7 Figure 2. Confusion matrix for melanoma detection on the independent test set (N=3,826). TP=1,675 |
                             TN=1,705 | FP=208 | FN=238.

4.4 ROC Curve
The ROC curve confirms strong discriminatory ability across all classification thresholds with
AUC-ROC of 0.9559. The operating point at threshold 0.5 corresponds to sensitivity 87.56% and
specificity 89.13% demonstrating a well-calibrated balance for clinical screening.





 Figure 3. ROC curve for the two-stage fine-tuned ResNet50 on the independent test set (N=3,826). AUC-
            ROC = 0.9559. Red dot marks the operating point at threshold 0.5.




                                                   84.5 Grad-CAM Visualizations
Grad-CAM heatmaps confirm the model correctly attends to dermoscopic lesion regions. For
malignant cases heatmaps concentrate on irregular borders and color variation characteristic of
melanoma. For benign cases activation is appropriately diffuse. Figure 4 shows representative
examples for both classes.





  Figure 4a. Grad-CAM for malignant case. Left: original dermoscopy image. Right: heatmap showing
                        model attention concentrated on lesion region.





    Figure 4b. Grad-CAM for benign case. Left: original dermoscopy image. Right: diffuse activation
                    indicating lower confidence appropriate for benign classification.





                                                   9   Figure 4c. Combined Grad-CAM overview showing all six cases (top row: malignant, bottom row:
                               benign) with prediction probabilities.


5. Discussion

5.1 Clinical Utility
The combination of 87.56% sensitivity and 89.13% specificity represents a clinically meaningful
balance. High sensitivity ensures patients with melanoma are not missed while high specificity
limits unnecessary biopsies. Achieving both above 87% simultaneously on a large balanced test
set without architectural modification demonstrates that the training strategy its
  - rev_ev_f0d044bade778381c43e1fc1 · wrk_4fa175aa1058200f4cab5c20 · parsed_4a1d839538d6891181a85ec7 [0, 8000): 
Improving IoT Intrusion Detection Through SMOTE-Based
Oversampling and Extended Multi-Model Evaluation on
Side-Channel Power Data



M Khuram Shahzad

  
Haseeb Khan

  
Muhammad Masood Khan

  
Mubashra Bibi

organization=School of Electrical Engineering and Computer Science (SEECS), NUST,
addressline=H-12 Campus,
city=Islamabad,
country=Pakistan,
postcode=44000




Abstract

    
The detection of intrusions in IoT-based networks poses challenges that cannot be overcome using traditional machine learning methods. Perhaps the biggest of them is related to the presence of a class imbalance in the side-channel dataset, where the number of samples in the normal class compared to the attacks can reach a ratio of 75,964 to 1. Such an aspect is addressed by Dominguez et al. [1] through the proof of concept of power-based intrusion detection. Unfortunately, neither the authors attempt to cope with the problem of imbalance nor do they assess the classifier performance using a balanced training set. In the current paper, both aspects will be handled at once. First, a Synthetic Minority Oversampling Technique (SMOTE) was performed on all nine possible datasets extracted from the initial one, providing an exact imbalance ratio of 1.0 \times  for each. Then, eight algorithms i.e. Random Forest, HistGradientBoosting, LightGBM, Extra Trees, XGBoost, k-Nearest Neighbors, Multi-Layer Perceptron, and Decision Tree were trained under identical conditions for the SMOTE balanced 6-hour dataset. Random Forest reached a micro-averaged F1 score of 0.9989 and macro F1 of 0.9794, thus outperforming the previously best micro-F1 result obtained by Time Series Forest algorithm from the base paper of 0.9983. Extra Trees provided the same performance as well, but at  10\times  faster. The introduction of a macro-F1 metric explicitly in contrast to the base paper assessment reveals important class-level information missed with aggregate performance metrics. Recall rates per-class calculated with confusion matrices, F1 heatmaps, and ROC curves show that minority attack classes, especially those with combined M + L infections, are detected reliably only when using SMOTE balance. Feature importance analysis indicates the latest time steps as the most important predictor signals out of 60 steps in a power window. All code and results are publicly available at
https://github.com/Masoodkhan5933/IOT-Intrusion-Detection.

  


keywords

IoT security ,intrusion detection ,side-channel analysis ,SMOTE ,class imbalance ,Random Forest ,XGBoost ,LightGBM ,power consumption monitoring


††credit: Methodology, Review & Editing††credit: Software, Writing – Original Draft††credit: Data Curation, Validation, Writing – Review & Editing††credit: Conceptualization, Formal Analysis, Supervision

1 Introduction



However, IoT has moved beyond its initial niche scope and become an infrastructural layer on a planetary scale. Billions of embedded systems are now watching industrial sensors, controlling residential automation, acting in the healthcare industry, and coordinating logistics chains. Such a transition significantly increased the attack surface of cybersecurity issues. IoT embedded devices are designed to perform their functions with minimum computational resources, which is why it is not possible to apply heavy cryptographic protocols and signature-based intrusion detection systems working efficiently on desktop-class computing devices [2].




On the other hand, side-channel analysis can be an interesting option. Rather than analyzing network packets and system calls, intrusion detection in the IoT context via side-channel attacks involves monitoring physical signals generated by devices in the course of their regular operation, namely power consumption. Each malicious routine, cryptomining script, or denial-of-service flooding command affects the power draw of the device, imposing distinctive patterns. The continuous monitoring of this signal, as well as classification of its intervals of readings, gives researchers indirect access to the internal operations of the target device [1]. Importantly, the monitoring framework is externalized relative to the attacked device, making it impervious to any evasion attempt by malware.




There is also another application of side-channel analysis in IoT security, specifically detection of distributed denial-of-service attacks, based on anomaly detection in power and network signals [11, 12, 13].




A thorough empirical validation of this principle is offered by Dominguez et al.  [1]. They collected power traces of Raspberry Pi devices using five different attack setups for nine dataset settings and tested five different classifiers: k-Nearest Neighbours (KNN), Random Forest (RF), Extreme Boosting Trees (XBT), Time Series Forest (TSF), and Feature Summary (FS). The highest micro-averaged F1 score achieved by TSF for the 6h dataset setting is around 0.9983, suggesting that power-based IDS is potentially practical. Yet, there are two important methodological considerations that require further investigation.




The first issue concerns the presence of significant class imbalance in each dataset. The total number of raw data points in the 6h dataset amounts to 323,553, where 299,353 represent normal traffic labeled by the model. In case of windowing, the smallest attack class (M + L) includes only 143 training examples, while the largest class represents 59,914 samples. An unmodified classifier may achieve excellent results by guessing the majority class, but it will demonstrate poor performance on the minority attack classes that matter to cybersecurity.




Second, comparing classifiers’ performances involved testing five different algorithms but did not account for balanced training samples, making inter-method generalization difficult. Moreover, the base paper presented only micro-averaged F1 scores for each model, which is heavily influenced by the majority class and conceals individual errors.




This study addresses both gaps. SMOTE oversampling was applied to all
nine datasets before training, and eight classifiers were evaluated
under identical conditions. Three specific objectives guided the work:
(i) quantify the severity of class imbalance across all nine datasets
and demonstrate that SMOTE reduces those ratios to 1.0 \times  without
data leakage; (ii) compare the performance of eight classifiers on
SMOTE-balanced data from the 6h partition; (iii) characterise model
behaviour through per-class metrics, feature importance, and learning
curve analysis, and explicitly compare results against the base paper.




The full implementation is available at
https://github.com/Masoodkhan5933/IOT-Intrusion-Detection.






2 Background and Related Work



Power side-channel analysis has a long history of application in hardware security, having been initially applied for extracting cryptographic keys from the embedded processor  [3]. Its underlying principle is based on the observation that power consumption during execution depends on operations performed. If implemented defensively, then the above-mentioned feature can be utilized to identify the execution pattern anomalies resulting from the attack.




Early methods viewed power analysis as an approach to detecting code injection attacks via recognition of abnormal power signals during firmware execution  [4]. Later developments expanded the scope of applicability to network-based attacks by demonstrating that such attacks as Mirai botnet attacks or denial-of-service floods produce repeatable power signals using single-board computers, such as Raspberry Pi.




2.1 The Base Study: Dominguez et al. (2024)



According to Dominguez et al.  [1], a framework collected power consumption information from actual IoT gadgets across six experimental settings: 6 hours (6h), 12 hours (12h), lite mining, pass-the-hash attack (pass), multiple devices, and running models. The five machine learning models showed
  - rev_ev_95d2b9fa6910d3cc082d4842 · wrk_4fa175aa1058200f4cab5c20 · parsed_4a1d839538d6891181a85ec7 [8000, 16000):  optimal performance across nine datasets. The TSF model achieved the highest accuracy with a micro-averaged F1 score of about 0.9983  \approx   on the 6h dataset. The approach relied on sliding windows of adjustable size applied to segmented power consumption values. It is important to note that no oversampling or undersampling took place, and there were no reports on macro-averaged F1 scores.




Table 1 summarizes the key results from the base paper for the 6h case (ga = 5, ng = 60 configuration) as stated in Table 11 of the original article, hence providing a point of direct reference with which the results in this paper will be compared.




Table 1: Results from the base paper [1] for the
6h dataset (ga = 5, ng = 60), reproduced from Table 11 of the
original study. F1 is micro-averaged. No macro F1 was
reported. TPi = incorrect true positives, FP = false positives,
FN = false negatives.


Model	
Rank	
F1 (Micro)	
TPi	
FP	
FN	


TSF 5 60	
2	
0.9978	
2	
14	
12	


RF 10 50	
7	
0.9966	
10	
4	
8	


XBT 5 60	
13	
0.9957	
30	
9	
16	


KNN 5 60	
28	
0.9907	
60	
25	
35	






2.2 Dataset Imbalance in Intrusion Detection



Class imbalance is one of the most important issues in intrusion detection. With an imbalance of classes in the training set of a classifier, there is a bias towards prediction of the majority class. Conventional accuracy measures do not take into account such bias. SMOTE, suggested by Chawla et al. [5], creates artificial samples of the minority class based on linear interpolation between each sample from the minority class and its k closest neighbors in the feature space. including evaluations on UNSW-NB15 [6] and
CICIDS2018 [7].






2.3 Machine Learning Classifiers for IoT Security



Methods like Random Forest and XGBoost have continually
proved their dominance in the area of intrusion detection in tabular
format [8], providing high resistance to changes in the
scale of data as well as reducing the risk of overfitting. Recent advancements
in gradient boosting algorithms, including LightGBM and HistGradientBoosting,
bring new capabilities to the family, like fast training based on histogram splits
and leaves optimization. Finally, several deep learning approaches have been
tested in detecting attacks in IoT, where both architecture-based
approaches [11] and transfer-learning schemes have proved their
effectiveness [12].
Decision Trees offer explainable
baselines, whose failure modes on a per-class basis can be diagnostic.
KNN acts as the nonparametric baseline. The Time Series Forest model [9]
is an algorithm designed to classify temporal data, but is unavailable
in the conventional scikit-learn suite, hence the emphasis on the
eight classifiers used in this paper. IoT DDoS classification machine
learning models have been tested in various attacks in restricted
environments [13].






2.4 Gaps Addressed by This Work



Three specific gaps motivated this study. No prior work has applied
SMOTE to the full nine-dataset corpus from Dominguez et
al. [1] and reported the resulting imbalance reduction
systematically. The base study’s classifier comparison was limited to
five models, did not include modern gradient-boosting variants or
neural network classifiers, did not control for balanced training
conditions, and reported only micro-averaged F1 without per-class
breakdown. Finally, feature-level analysis of the sliding window
representation, identifying which time-steps carry the most predictive
signal, has not been reported for this dataset family.








3 Identified Limitations and Proposed Improvements



3.1 Limitation 1: Severely Imbalanced Dataset



Upon examining the imbalance ratio among the raw class distributions of all the nine datasets,
it became clear that it was much higher than suggested by the story of the base study.
For example, there was a ratio of 8,804.5 \times  between the most common
class, None (92.52%), and the least common class, L + E (0.01%). Following the
sliding window technique, the resulting post-split training set had only 143 instances of the class
M + L. The multi-device split had the highest ratio of 75,964.7 \times .




Proposed improvement: Apply SMOTE oversampling to the training
set of each dataset partition, targeting a balanced class distribution
(1.0 \times ) while preserving the original test set distribution to
ensure evaluation reflects real-world conditions.






3.2 Limitation 2: Narrow Classifier Comparison and Aggregate
Metrics Only



Base study involved evaluating the performance of five classifiers out of which three classifiers namely TSF, FS, and KNN with their particular implementation can be considered specialized or unconventional classifiers. Expansion of the experiment scope to evaluate eight classifiers using the standard scikit-learn, XGBoost, and LightGBM frameworks allows for reproducibility and a more balanced comparison across models with the same data preparation approach. In addition, base study provided only micro-averaged F1 score that heavily relies on the majority class ( normal traffic).




Proposed improvement: Train and compare eight machine learning classifiers:
Random Forest, HistGradientBoosting, LightGBM, ExtraTrees, XGBoost, KNN, MLP,
and Decision Trees, under the same conditions on the 6h dataset that
has been balanced by SMOTE, and calculate both micro and macro F1
scores.






3.3 Deferred Limitations



Two other limitations were acknowledged but not addressed in this work.
The reliance on simulated attacks means the dataset does not capture
real malware behavioural fingerprints. The devices in the experimental
setup performed simple, stable tasks, which may not reflect the dynamic
workloads of production IoT deployments. These remain directions for
future work.








4 Methodology



4.1 Dataset



The data was extracted from the GitHub data repository belonging
to Dominguez et al. [1]. The dataset was partitioned
into nine parts under six scenario directories: 6h, 12h, lite-mining,
pass, multi-device, and running-model. The dataset for each CSV file
was organized into three fields: Unix time stamp, current power
consumption (milli-amperes), and bitmask of attacks (normal = 0;
bitmask: Mirai (M), LIIS (L), EternalBlue (E), PassTheHash (P),
and LiME (LM)).






4.2 Preprocessing Pipeline



Averaging of every five consecutive samples led to obtaining groups of the measurements (GROUP_AMOUNT = 5). While reducing the temporal resolution of the input, this step smoothed out some noise and resulted in more stable input data. For the 6h dataset, there were 323,553 raw samples and 64,710 averaged samples after grouping.




Then, sliding windows of size NUM_GROUPS = 60 were created, thus creating 64,651 windows. Each such window represents a 60-dimensional feature vector with values being grouped power consumption samples. Class labels for each window are chosen according to the dominant type of attack among 60 grouped samples in that window. Thus, all preprocessing procedures completely follow ga = 5 and ng = 60 parameter values used in the original research.




The split between train and test sets was conducted in the same way using 80/20 split and RANDOM_STATE = 42 for reproducibility. In addition, the feature scaling step was conducted on the training data only in order to avoid data leakage while applying it to test data.






4.3 SMOTE Oversampling



SMOTE was applied exclusively to the training set with  k  = 5 nearest
neighbours, targeting full class balance. For the 6h training set, this
expanded the sample count from 51,720 to 335,517, adding 283,797
synthetic samples. Table 2 details the per-class
sample counts before and after oversampling for the 6h dataset. The
test set was never modified, ensuring evaluation remained on the
original distribution.




Table 2: Per-class sample counts before and after SMOTE for the 6h
training set. All classes were balanced to 47,931 samples.


Class	
Before SMOTE	
After SMOTE	
Synthetic Added	

  - rev_ev_649d2b60a33028f8736b7bfe · wrk_4fa175aa1058200f4cab5c20 · parsed_4a1d839538d6891181a85ec7 [16000, 24000): 

None	
47,931	
47,931	
0	


M	
1,236	
47,931	
46,695	


L	
762	
47,931	
47,169	


M + L	
115	
47,931	
47,816	


E	
1,180	
47,931	
46,751	


M + E	
358	
47,931	
47,573	


M + L + E	
136	
47,931	
47,795	


Total	
51,720	
335,517	
283,797	






4.4 Classifiers



Eight classifiers were trained and evaluated on the 6h dataset:


• 

Random Forest (RF): n_estimators = 50,
max_depth = 20, n_jobs = -1.




• 

HistGradientBoosting (HistGB):
max_iter = 100, max_depth = 8,
learning_rate = 0.15.




• 

LightGBM: n_estimators = 100,
max_depth = 8, learning_rate = 0.15,
num_leaves = 63.




• 

Extra Trees (ET): n_estimators = 50,
max_depth = 20, n_jobs = -1.




• 

XGBoost: n_estimators = 50,
max_depth = 6, learning_rate = 0.2.




• 

KNN:  k  = 5, algorithm = ball_tree.




• 

MLP: hidden layers (64, 32), relu activation,
adam solver, early stopping enabled.




• 

Decision Tree (DT): max_depth = 20.





All experiments used RANDOM_STATE = 42.






4.5 Evaluation Metrics and Figures



Performance was assessed using micro-averaged accuracy, F1 score,
precision, and recall, with macro-averaged F1 and per-class recall also
reported to expose class-level behaviour absent from the base study.
Eleven figures were produced covering SMOTE impact, model comparison,
confusion matrices, per-class F1 heatmap, ROC curves, feature
importance, learning curves, and macro-F1 comparison. Confusion
matrices are presented as normalised heatmap images.
The complete codebase, datasets, and all generated figures are
available at
https://github.com/Masoodkhan5933/IOT-Intrusion-Detection.








5 Results and Discussion



5.1 Class Imbalance Across Datasets



Table 3 summarises the class distributions across all
nine datasets before preprocessing. Imbalance severity varied
considerably, from 5.0 \times  in the lite-mining and pass scenarios to
75,964.7 \times  in multi-device. SMOTE reduced all applicable ratios
to 1.0 \times .



 Refer to caption 
Figure 1: Class distribution before (left) and after (right) SMOTE
balancing on the 6h training set. The 419 \times  imbalance
(92.7% majority class) is eliminated. Source:
Fig0_before_vs_after_smote.png


Table 3: Raw class distribution summary across all nine datasets prior
to any preprocessing.


Dataset	
Rows	
Classes	
Normal%	
Imbalance	


6h	
323,553	
8	
92.5%	
8,804 \times 	


12h	
645,867	
8	
92.3%	
829 \times 	


lite-mining	
53,928	
2	
83.3%	
5 \times 	


pass	
53,916	
2	
83.3%	
5 \times 	


multi-device	
537,935	
16	
84.7%	
75,964 \times 	


running-fs	
107,834	
8	
84.0%	
1,812 \times 	


running-rf	
107,851	
8	
84.0%	
1,812 \times 	


running-tsf-5-60	
107,848	
8	
83.9%	
1,811 \times 	


running-tsf-10-50	
107,849	
8	
84.0%	
1,811 \times 	




The F1 gain for the 6h dataset was  + 0.26 pp, from 0.9963 on the
unbalanced baseline to 0.9989 after SMOTE. The more revealing story is
in per-class behaviour: the M + L class went from 115 training samples
to 47,931 after oversampling, enabling classifiers to learn its
decision boundary rather than absorbing it into majority-class
predictions.



 Refer to caption 
Figure 2: Imbalance ratios before and after SMOTE across all nine
datasets. All bars reach exactly 1.0 \times  after oversampling.
Source: Fig8_imbalance_ratio.png




5.2 Model Performance on the 6h Dataset



Table 4 presents the full metrics for all eight
classifiers trained on the SMOTE-balanced 6h dataset. All models
exceeded 0.98 in micro-averaged F1. Random Forest achieved the highest
micro-F1 of 0.9989, followed by HistGradientBoosting at 0.9988 and
LightGBM at 0.9984. Macro-F1 scores are more diagnostic: Random Forest
scored 0.9794 versus Decision Tree at 0.8299, a gap of nearly 15 pp
that aggregate metrics conceal.



 Refer to caption 
Figure 3: Multi-metric comparison (Accuracy, F1 Micro, Precision,
Recall) across all eight classifiers on the SMOTE-balanced 6h
dataset. Source: Fig1_model_comparison_bar.png


Table 4: Full model performance on the 6h SMOTE-balanced dataset.
Sorted by F1 Micro (descending). Training times measured on a
Colab T4 instance; Time (s) includes fitting and prediction.


Model	
F1 Micro	
F1 Macro	
Accuracy	
Time (s)	


Random Forest	
0.9989	
0.9794	
0.9989	
159.8	


HistGradientBoosting	
0.9988	
—	
0.9988	
76.9	


LightGBM	
0.9984	
—	
0.9984	
76.8	


Extra Trees	
0.9983	
—	
0.9983	
17.3	


XGBoost	
0.9981	
0.9627	
0.9981	
39.4	


KNN	
0.9954	
0.9280	
0.9954	
83.8	


MLP	
0.9904	
—	
0.9904	
64.3	


Decision Tree	
0.9893	
0.8299	
0.9893	
56.8	




Random Forest’s dominance is consistent with findings in the broader
intrusion detection literature [8]. Its ensemble of trees
with randomised feature selection provides strong resistance to
overfitting on imbalanced synthetic samples. HistGradientBoosting
achieves within 0.01% of RF accuracy at half the training time through
histogram-based feature binning, making it the preferred choice for
deployment scenarios requiring periodic retraining. Extra Trees at
0.9983 trains in only 17.3 seconds, offering the fastest path to
the paper’s best-reported accuracy level.






5.3 Comparison with the Base Paper



Table 5 provides a direct numerical comparison
between the results of this study and those reported in the base
paper [1] for the ga = 5, ng = 60 configuration on
the 6h dataset, the only configuration for which both studies share
identical preprocessing hyperparameters.




Table 5: Direct comparison between this study (SMOTE-balanced) and
the base paper [1] (no SMOTE) on the 6h dataset,
ga = 5, ng = 60. The base paper did not report macro F1. TSF and FS
classifiers from the base paper are not implemented in this study.
Higher is better for all metrics.


Source	
Model	
F1 Micro	
F1 Macro	
SMOTE	
Notes	


Base paper [1]	
TSF 5 60	
0.9978	
—	
No	
Best result in base paper	


Base paper [1]	
RF 10 50	
0.9966	
—	
No	
RF in base paper (best variant)	


Base paper [1]	
XBT 5 60	
0.9957	
—	
No	
	


Base paper [1]	
KNN 5 60	
0.9907	
—	
No	
	


This study	
RF	
0.9989	
0.9794	
Yes	
Exceeds base-paper TSF; macro added	


This study	
HistGB	
0.9988	
—	
Yes	
New; 2 \times  faster than RF	


This study	
LightGBM	
0.9984	
—	
Yes	
New; fast retraining	


This study	
Extra Trees	
0.9983	
—	
Yes	
Matches base-paper best; 10 \times  faster	


This study	
XGBoost	
0.9981	
0.9627	
Yes	
	


This study	
KNN	
0.9954	
0.9280	
Yes	
+0.47 pp vs. base-paper KNN	


This study	
MLP	
0.9904	
—	
Yes	
New; non-tree model family	


This study	
DT	
0.9893	
0.8299	
Yes	
Macro exposes compound-class failure	




There are several key observations to be made from the findings reported in Table 5. First, the model using Random Forest with data balanced by SMOTE has demonstrated an outstanding F1 Micro score of 0.9989, significantly outperforming the best result of the TSF classifier reported in the original paper (0.9978). Such improvement by 0.11% is quite remarkable for a classifier which came fourth place in the original paper.
Secondly, the classifier using Extra Trees has demonstrated an F1 Micro score of 0.9983, tying for the highest Micro F1 score, albeit with the significantly reduced training time – only 17.3 seconds. The superiority of such a classifier to the one reported in the base paper becomes evident when comparing the much higher runtime needed for the TSF model.
Thirdly, the improvement in the KNN model deserves special attention. In the base paper, KNN 5 60 scored 0.9907 F1 Micro score without SMOTE balancing. Conversely, in this experiment, the KNN classifier reached 0.9954, achieving the difference of 0.47 percentage points.
Finally, the original paper does not report any Macro F1 scores. The macro-level metrics presented in Table 4 indicate that very high F1 Micro scores do not necessarily guarantee good performance on a class-by-class level. The example of the Decision Tree classifier proves this point: despite its high F1 Micro score of 0.9893, the low Macro F1 score of 0.8299 shows the problems encountered when detecting compound attack classe
  - rev_ev_f5982c53b8bc1406a0e1b9b0 · wrk_4fa175aa1058200f4cab5c20 · parsed_4a1d839538d6891181a85ec7 [24000, 32000): s.



 Refer to caption 
Figure 4: Macro-F1 comparison across all eight models. Unlike
micro-F1, macro-F1 weights every attack class equally, exposing
the 15 pp gap between Random Forest (0.9794) and Decision Tree
(0.8299) that aggregate metrics conceal. Source:
Fig_macro_f1_bar.png




5.4 Per-Class Analysis via Confusion Matrices



The analysis of the confusion matrix is carried out in terms of normalized heatmaps. In this case, the cell shows the percentage of instances belonging to one true class that were classified to another class. Because each row is normalized, the sum of numbers in each row equals 1.0. The value 1.00 on the main diagonal means that the classification of the corresponding attack was performed with a perfect level of accuracy.
To identify attacks, we employ a bitmask encoding approach. In other words, we use the following set of classes: 0 = None, 1 = M, 2 = L, 3 = M + L, 4 = E, 5 = M + E, and 6 = M + L + E.






5.5 Per-Class F1 and Recall Analysis



Per-class F1 heatmap shown in Fig. 5 gives the highest level of granularity regarding classifier behavior. None class (clean traffic)
and M class (Mirai only) were correctly classified almost flawlessly by all classifiers. M + L class (mixed) was the hardest to classify for all
classifiers: for Random Forest, the F1 value was 0.963; for XGBoost, 0.893; for KNN, 0.767; for Decision Tree, 0.553. From such results, one
can deduce that complex attack classes, which demand detecting two concurrent attacks in power trace, are more difficult to classify.



 Refer to caption 
Figure 5: Per-class F1 heatmap across all original four classifiers.
Darker cells indicate higher F1. The M + L column exposes the
compound-class detection gradient: RF 0.963, XGB 0.893,
KNN 0.767, DT 0.553. Source:
Fig3_perclass_f1_heatmap.png


Per-class recall is also shown by heat maps in Fig. 6 for all eight models,
comparing how the four new models (HistGB, LightGBM, Extra Trees, MLP) perform on minority-class detection.
Tree ensembles (RF, HistGB, LightGBM, Extra Trees) sustain recall greater than 0.85 for all classes, but MLP
and Decision Tree have much more minority class recall drop-off.



 Refer to caption 
Figure 6: Per-class recall heatmap across all eight classifiers,
ordered by macro-F1 (best left). Models are ordered best to
worst by macro-F1. Tree ensembles maintain recall  \geq 0.85
across all attack classes. MLP and Decision Tree show sharper
drops on compound classes M + L and M + L + E. This is the
primary evidence that SMOTE + ensemble methods together improve
minority-class detection. Source:
Fig_perclass_recall.png


The ROC curves in Fig. 7 corroborate this picture. Random
Forest and XGBoost achieve macro AUC of 1.0000 and 0.9999
respectively, while KNN scores 0.9638 and Decision Tree 0.9105. The
Decision Tree’s AUC drop is concentrated in classes M + L and
M + L + E, confirming that the per-class F1 failures are not artefacts
of threshold selection but reflect genuine boundary deficiency.



 Refer to caption 
Figure 7: One-vs-rest ROC curves for the top-four classifiers.
RF and XGBoost achieve macro AUC  \approx  1.0; Decision Tree
drops to 0.9105 on compound classes. Source:
Fig4_ROC_curves.png




5.6 Feature Importance and Learning Dynamics



Feature importance scores for top-20 features from the Random Forest and Decision Trees are shown. Both algorithms give an unusually high score to time steps with low indices, meaning that the latest time-steps from each window of size 60 receive too much weight. It can be concluded that the attack generates immediate changes in power signatures and not any slow shift that would need many past examples to be detected.




The learning curves of both Random Forest and XGBoost depicted in
Fig. 8 demonstrate F1-score on training set size. Both curves
converge to around 150,000 training samples, while the training and
cross-validation curves coincide, indicating no overfitting problem.



 Refer to caption 
Figure 8: Learning curves for Random Forest and XGBoost. Both models
converge by  \approx 150,000 SMOTE-balanced training samples with
minimal train-validation gap, confirming that overfitting is not
present. Source: Fig6_learning_curves.png




5.7 SMOTE Impact Across All Datasets



Fig. 9summarizes the SMOTE F1 effect for all nine datasets.
The most imbalanced dataset was the 6h dataset, which had an imbalance of 8,804.5 \times , resulting in an increase in F1 of  + 0.26 pp.
For the pass dataset, there was a slight negative change of  - 0.28 pp.
This is a known effect of SMOTE on mildly imbalanced and small datasets.



 Refer to caption 
Figure 9: SMOTE F1 impact (change in micro-F1, percentage points)
across all nine datasets. The 6h dataset gains the most
(+0.26 pp) owing to its extreme 419 \times  post-windowing
imbalance. The pass dataset shows a small decrease ( - 0.28 pp),
consistent with known SMOTE noise effects on mildly imbalanced
small datasets. Source:
Fig7_SMOTE_impact_all_datasets.png




5.8 Summary Dashboard



Fig. 10 presents the summary dashboard containing the key evaluation artifacts for the
dataset of 6 hours. This dashboard proves that Random Forest is the leading classifier in all the evaluation criteria and highlights the agreement between class-based confusion matrix, ROC AUC, and class-based F1 score.



 Refer to caption 
Figure 10: Summary dashboard (2 \times 2) for the 6h dataset: model
ranking by F1 (top-left), best-model normalised confusion matrix
(top-right), per-class precision/recall/F1 for Random Forest
(bottom-left), and synthetic samples added per dataset
(bottom-right). Source: Fig9_summary_dashboard.png




5.9 Limitations



There are three aspects that should be considered explicitly.
Firstly, all the attacks used in the dataset were simulated,
therefore, the power consumption of attacks does not necessarily
correspond to the real power consumption in case of attacks by
malware in actual conditions. Secondly, the tasks being solved on the
experimental devices were quite simple and consistent, thus, the
false positive rate is likely to be lower than in actual production.
Thirdly, only one 6h partition was analyzed for multi-model
comparison, while evaluating other eight partitions would be highly
beneficial for assessing the cross-scenario generalization ability.








6 Conclusion



The following study focused on two major drawbacks of the previously
developed IoT intrusion detection scheme based on the principle of
power, described by Dominguez et al. [1]. They
were class imbalance on all nine datasets and a limited five classifier comparison lacking per-class results. Applying oversampling by
SMOTE helped to achieve balance ratios of exactly 1.0 \times  in all
data partitions, where the highest ratio reduction occurred in case
of multi-device dataset (75,964 \times ). On the 6h dataset balanced
by SMOTE, an eight classifier comparison proved that Random Forest
reaches F1 Micro 0.9989 and macro-F1 0.9794 while Extra Trees
achieves the score of 0.9983, obtained by them.
A direct comparison of the results to the base paper demonstrates that the
models generated through the use of SMOTE balancing either equal or outperform the
original results for each model shared by both papers. For example, RF’s accuracy rises
from 0.9966 to 0.9989 (+0.23% pp), and KNN’s accuracy is improved from 0.9907 to
0.9954 (+0.47% pp). The macro-F1 measures, which were not considered in the base
paper’s analysis, indicate significant variability between classes: for instance, Decision
Tree’s macro F1 score of 0.8299 compared to Random Forest’s 0.9794 demonstrates
that single-tree classifiers struggle disproportionately with the compound attacks
classifications, which signify more complex cyber-attacks.




The delayed limitations are obvious: synthetic attacks and simplistic
device behavior limit the generalizability of the current results.
The next logical step would be to apply SMOTE-balanced classifiers to
detecti
  - rev_ev_3bd1fd510e9e22b3def4c819 · wrk_6d5d5151f1e2aeff47429ba2 · parsed_29a186d432cbc1a89538e98b [0, 8000):      Reliability-Aware Ensemble Classification Under Class Imbalance: A
            Calibration Study on Liquid-Based Cervical Cytology

                                  Nisreen Albzour, Sarah S. Lam

    School of Systems Science and Industrial Engineering, Binghamton University, Binghamton, NY 13902, USA

                          * Corresponding author: nalbzour@binghamton.edu

                        ORCID: https://orcid.org/0009-0000-9317-340X

Abstract

Cervical cytology classification models are typically evaluated on curated, class-balanced benchmarks, but
real-world liquid-based cytology (LBC) collections are often small and class-imbalanced. This paper
presents a class-imbalance-aware and calibration-aware ensemble classification study on the Mendeley
LBC dataset, using its native four-class Bethesda taxonomy (NILM, LSIL, HSIL, SCC) rather than a
collapsed binary formulation. Three lightweight architectures (Swin-Tiny, TinyViT-5M, DenseNet121) are
trained directly on Mendeley LBC using weighted random sampling to counteract class imbalance, and
compared against two soft-voting ensembles (Hybrid-2, Hybrid-3). Post-hoc temperature scaling is fit on a
held-out calibration subset carved out of the training portion of each cross-validation fold, distinct from
both the training data used to fit model weights and the evaluation fold used for final metrics, avoiding the
optimistic calibration estimates that result when the same data is used for both purposes. Calibration
substantially reduces expected calibration error, Brier score, and negative log-likelihood for every model
and ensemble configuration tested, while discrimination metrics (accuracy, macro-F1, macro-AUROC)
remain essentially unchanged. Ensemble size shows no consistent additional reliability benefit over the best
individual model once  all configurations are properly calibrated. Confusion matrices show that  all
classification errors, across every configuration, are confined to the boundary between high-grade lesions
(HSIL) and carcinoma (SCC); no errors involve the negative (NILM) or low-grade (LSIL) categories. These
results suggest that, for this dataset, calibration is the dominant lever for reliability, not ensemble size,
though this conclusion should be read in light of the dataset's modest size.

1. Introduction

Automated classification of cervical cytology images has been studied extensively on curated benchmarks
such as SIPaKMeD, where class representation is close to balanced by design. Real-world liquid-based
cytology (LBC) collections rarely share this property: class frequencies reflect actual screening populations,
in which high-grade and malignant findings are, by definition, rarer than negative findings. In one reported
LBC screening program, for example, the negative (NILM) category accounted for roughly 89% of 1,293
samples while high-grade lesions accounted for well under one percent [1]. Models evaluated only on
balanced benchmarks provide limited evidence about how they will behave when trained and deployed on
this kind of skewed, real-world data.

This paper studies the Mendeley LBC dataset directly, rather than as an external validation target for models
trained elsewhere. Two aspects of this dataset motivate the specific focus of this study. First, its class
distribution is naturally imbalanced, dominated by the negative (NILM) category, which requires explicit
imbalance handling during training rather than accuracy-only evaluation. Second, prior work evaluating
models on Mendeley LBC as an external-validation set has typically collapsed its native four-class Bethesda
taxonomy into a binary Normal-versus-Abnormal task to reconcile it with a differently-labeled training
source. Binary formulations are common in LBC deep learning more generally; whole-slide LBC screening
models, for instance, are frequently trained to separate neoplastic from non-neoplastic specimens ratherthan to grade lesion severity [2]. That collapse discards clinically relevant distinctions between LSIL, HSIL,
and SCC. Here, the native four-class taxonomy is retained throughout, and all models are trained directly
on Mendeley LBC rather than transferred from a different dataset.

The contribution of this paper is a focused empirical study of two reliability levers, class-imbalance
handling via weighted sampling and post-hoc calibration via temperature scaling, on this dataset, together
with a comparison of individual models against small soft-voting ensembles (Hybrid-2, Hybrid-3).
Consistent with prior work showing that neural networks are often poorly calibrated even when accurate,
calibration is evaluated separately from discrimination throughout, using a calibration subset that is held
out from both model training and final evaluation to avoid overstating calibration quality.

2. Related Work

This section reviews the four bodies of work that bear on the study: the Mendeley LBC dataset and deep
learning for cervical cytology classification (Section 2.1), ensemble methods applied to this domain
(Section 2.2), calibration and uncertainty estimation in medical imaging (Section 2.3), and class-imbalance
handling (Section 2.4). Each has been studied largely in isolation. Cytology classification and ensemble
work report discrimination metrics and rarely examine whether predicted probabilities are trustworthy; the
calibration literature is developed mostly on other imaging modalities; and imbalance handling is treated
as a training-time concern separate from the reliability of the resulting probabilities. The gap this paper
addresses lies at their intersection.

2.1 Dataset and Cervical Cytology Classification

The Mendeley LBC dataset was introduced as a liquid-based cytology resource annotated under the four-
class Bethesda taxonomy (NILM, LSIL, HSIL, SCC) that this paper retains [3]. The present study uses the
962 images obtained after preprocessing and loading, as reported in Section 3.1. It sits within a broader set
of cervical cytology benchmarks: DCCL provides a substantially larger Bethesda-labeled resource,
comprising 14,432 patches drawn from 1,167 whole-slide images [4], which illustrates the difference in
scale between whole-slide collections and the smaller image-level datasets on which most published
classification results are reported. Deep transfer learning is the standard approach to classification on such
data. Wong et al. report Bethesda-class grading of liquid-based Pap smear images using ResNet50V2 and
ResNet101V2 backbones, with high reported precision on the HSIL and SCC categories [5]. More recently,
Coskun et al. combine three public repositories with a proprietary multi-center whole-slide cohort to study
scanner-induced domain shift in cell-level LBC classification, harmonizing labels into four Bethesda
categories (NILM, ASC-US, LSIL, HSIL) [6]; their taxonomy differs from the one used here in that it
includes ASC-US in place of SCC, so their results are not directly comparable to ours, but their finding that
single-source training limits robustness is relevant context for a study, such as this one, trained on one
public source. None of these studies report calibration metrics. Our own earlier segmentation-plus-
classification pipeline for Pap smear images [7] shares this limitation; it was evaluated on a different public
benchmark and reported discrimination only, and is cited here as a related methodological example rather
than as evidence about Mendeley LBC.

2.2 Ensemble Learning in Cervical Cytology

Ensemble methods, most commonly implemented via soft voting over independently trained models, have
been applied to cervical cytology classification primarily as an accuracy-boosting strategy. Deep-learning
ensembles have been proposed to assist cytopathologists in Pap test image classification [8], and fuzzy-
rank and uncertainty-aware ensembling schemes have both been developed specifically for Pap smear
classification [9], [10]. All three are evaluated on accu
  - rev_ev_56b0171bccb63a97c5327a51 · wrk_6d5d5151f1e2aeff47429ba2 · parsed_29a186d432cbc1a89538e98b [8000, 16000): racy and F1 rather than on calibration quality.
Comparatively little attention has been paid to how ensemble size interacts with calibration specifically,
which is the focus of this paper.2.3 Calibration and Uncertainty in Medical Imaging

Confidence calibration is widely studied as an axis of model quality distinct from discrimination accuracy,
with temperature scaling established as a simple and effective post-hoc correction that rescales predicted
confidence without altering predicted class rankings [11]. Within medical imaging specifically, Carse et al.
compare temperature scaling against alternative calibration objectives on dermatology and histopathology
datasets, providing direct empirical support for post-hoc temperature scaling on medical images [12]. Penso
et al. further show that calibration remains workable under label noise by incorporating estimated label-
noise structure into the calibration procedure [13], which is relevant given that cytology annotations are
subject to inter-observer variability. Neither study addresses cervical cytology, and neither examines the
interaction between calibration and ensemble size. Related work has since examined whether calibration holds
under cross-cohort distribution shift: post-hoc calibration methods have been compared under external validation
across the SEER and METABRIC breast cancer cohorts [14], and the transferability of calibration has been found to
decouple from  that of  feature-level explanations under such  shift  [15].  Efforts  to automate medical-image
classification pipelines end-to-end, as in leukemia detection, similarly motivate reliability-aware evaluation rather
than accuracy-only reporting [16].

2.4 Class Imbalance Handling

Class imbalance is a long-studied and general challenge in machine learning, with synthetic oversampling
[17] and weighted resampling [18] among the most widely used mitigations. This paper applies weighted
random sampling specifically because  it requires no synthetic image generation, a relevant practical
consideration for a dataset of this size. Notably, the cervical cytology studies surveyed above are evaluated
on curated collections in which class representation is close to balanced by design, or on collapsed binary
tasks; the combination of native four-class imbalance, explicit imbalance handling, and calibration
evaluation is not, to our knowledge, treated together in prior work on this dataset. This paper combines
these three considerations, class imbalance handling, calibration, and ensemble size, within a single
controlled comparison on one real-world LBC dataset trained directly, rather than studying any one of them
in isolation or evaluating it only as an external-validation afterthought.

3. Methodology

All experiments were conducted directly on the Mendeley LBC dataset. No models or checkpoints were
transferred from other cervical cytology datasets; every model reported here was trained from ImageNet-
pretrained weights directly on Mendeley LBC. Figure 1 summarizes the full experimental pipeline; the
remainder of this section describes each stage in turn.  Figure 1. Overview of the experimental pipeline: data and cross-validation design, the three candidate models
  and shared training setup, the calibration and reliability evaluation stage, Hybrid-K ensemble construction by
     soft voting, and the final comparison of the best calibrated single model against Hybrid-2 and Hybrid-3.

3.1 Dataset

Mendeley LBC comprises 962 liquid-based cytology images labeled under the four-class Bethesda System:
Negative for Intraepithelial Malignancy (NILM), Low-grade Squamous Intraepithelial Lesion (LSIL),
High-grade Squamous Intraepithelial Lesion (HSIL), and Squamous Cell Carcinoma (SCC). Table 1 reports
the class distribution and the corresponding inverse-frequency sampling weights used to counteract this
imbalance during training (Section 3.4), which is naturally skewed toward the negative category. Figure 2
shows one representative image from each of the four classes.



Table 1. Class distribution and sampling weights.

                Class                        Count                    Sampling Weight

           NILM                          612                           0.00163

              LSIL                          113                           0.00885

             HSIL                          163                           0.00613

            SCC                           74                            0.01351  Figure 2. Representative Mendeley LBC images for the four Bethesda classes, shown left to right in order of
  increasing severity: NILM, LSIL, HSIL, and SCC. One image is shown per class; each panel is a full field of
                          view as provided in the dataset, downsampled for display.

3.2 Class Formulation

The native four-class Bethesda taxonomy is used throughout; no classes are merged or collapsed to a binary
task. This preserves the clinical distinctions between low-grade, high-grade, and malignant findings that a
binary Normal/Abnormal formulation would discard.

3.3 Candidate Models and Ensembles

Three lightweight architectures were selected as a small, focused candidate pool: Swin-Tiny, TinyViT-5M,
and DenseNet121. Transfer learning from ImageNet-pretrained backbones is the established approach for
cervical cytology classification at this data scale [5], and lightweight transformer variants have been
reported to remain competitive with heavier convolutional baselines while reducing deployment cost [19].
A reproducible benchmark of ViT-Tiny against CNN baselines on cervical cell images supports this choice
of candidate pool [20]; both of those studies addressed discrimination and efficiency only, were evaluated
on benchmarks other than Mendeley LBC, and did not report calibration, so they motivate the architecture
selection rather than any reliability claim made here. Each model was fine-tuned directly on Mendeley LBC
from ImageNet-pretrained weights. Two soft-voting ensembles were then constructed from the ranked
candidates: Hybrid-2 (the two highest-ranked models) and Hybrid-3 (all three models).

3.4 Class-Imbalance Handling

Class imbalance was addressed during training using a WeightedRandomSampler with inverse class-
frequency sampling weights, so that minority classes (particularly SCC) are sampled more frequently per
epoch than their raw frequency in the dataset. This changes each sample's sampling probability during
training; it does not alter the underlying dataset or its true class distribution, which is reported separately in
Table 1 alongside the sampling weights it implies.

3.5 Calibration Protocol

Post-hoc temperature scaling was applied to calibrate each model's predicted probabilities. To avoid the
optimistic calibration estimates that result when the same data is used both to fit a temperature and to
evaluate it, each cross-validation fold's training portion was further split into a model-training subset (85%)
and a calibration subset (15%, stratified by class), with the calibration subset held out from model training
entirely. The temperature was fit by minimizing negative log-likelihood on the calibration subset only. Final
metrics, both before and after calibration, are computed exclusively on the fold's held-out test partition,
which is never used for either training or calibration.

As a specific leakage check: within every cross-validation fold, the temperature-scaling parameter is fit
exclusively on the calibration subset described above, and every accuracy, F1, AUROC, ECE, Brier, and
NLL value reported in this paper is computed exclusively on that fold's held-out test partition. No sampleused to fit a temperature is ever also used to evaluate it, and no sample used for either training or calibration
is ever included in a reported test metric. This partitioning discipline is consistent with leakage-aware
benchmarking protocols used in related medical-imaging classification wo
  - rev_ev_672b3c90e45c73c608fed292 · wrk_6d5d5151f1e2aeff47429ba2 · parsed_29a186d432cbc1a89538e98b [16000, 24000): rk [21]; the underlying concern,
that overlapping partitions inflate reported reliability, is domain-independent, though the classification task
there is unrelated to cervical cytology.

3.6 Cross-Validation and Evaluation Metrics

Stratified five-fold cross-validation was used, with training, calibration, and test partitions constructed as
described above within each fold. Six metrics were computed on the held-out test partition of every fold:
accuracy, macro-averaged F1, macro-averaged AUROC (one-vs-rest), expected calibration error (ECE),
Brier score, and negative log-likelihood (NLL). Each metric is reported both before calibration (raw
softmax outputs) and after calibration (temperature-scaled outputs), to isolate the effect of calibration from
the effect of model or ensemble choice.

4. Results

Table 2 reports before- and after-calibration metrics for the best individual model (Swin-Tiny) and the two
ensembles (Hybrid-2, Hybrid-3), averaged across the five cross-validation folds.

Table 2. Best single model (Swin-Tiny) and Hybrid-K ensembles, before and after temperature-scaling
calibration, averaged across 5 cross-validation folds. All metrics computed on held-out test partitions only.

     Config      Acc. (before)   Acc. (after)    Macro-F1    Macro-F1   AUROC    AUROC
                                                     (before)         (after)        (before)         (after)

    Swin-Tiny        0.9969        0.9969        0.9928        0.9928        0.9969        0.9968

     Hybrid-2         0.9948        0.9948        0.9883        0.9883        0.9997        0.9998

     Hybrid-3         0.9948        0.9969        0.9879        0.9928        0.9993        0.9994


Table 3. Reliability metrics, before and after calibration (same configurations as Table 2).

     Config       ECE    ECE (after)      Brier      Brier (after)    NLL    NLL (after)
                      (before)                       (before)                       (before)

    Swin-Tiny        0.0726        0.0037        0.0131        0.0062        0.0848        0.0306

     Hybrid-2         0.0804        0.0041        0.0167        0.0086        0.0950        0.0294

     Hybrid-3         0.0840        0.0082        0.0186        0.0083        0.0989        0.0278


Discrimination metrics were already high before calibration and changed little afterward, as expected since
temperature scaling rescales confidence without altering the ranking of predicted classes. Accuracy ranged
from 0.9948 to 0.9969 and macro-F1 from 0.9879 to 0.9928 across all three configurations, both before and
after calibration. Macro-AUROC was uniformly above 0.996 in all cases, with Hybrid-2 achieving the
highest value (0.9998 after calibration).

Calibration had a substantial and consistent effect on all three reliability metrics. Expected calibration error
fell from a pre-calibration range of 0.0726–0.0840 to a post-calibration range of 0.0037–0.0082, a reduction
of roughly 88–95% depending on configuration. Brier score fell from 0.0131–0.0186 before calibration to
0.0062–0.0086 after, and negative log-likelihood fell from 0.0848–0.0989 before calibration to 0.0278–
0.0306 after. These reductions were observed for every configuration tested, including the best individualmodel, indicating that the calibration benefit is not specific to ensembling. Figure 3 visualizes these
reductions for all three configurations.





  Figure 3. Effect of post-hoc temperature scaling on reliability metrics for the best single model and Hybrid-K
  ensembles. Calibration substantially reduces ECE, Brier score, and NLL across all configurations, while the
relative benefit of increasing ensemble size is less consistent. Values are those reported in Table 3; note that each
                                 panel uses an independent vertical scale.

Comparing configurations after calibration, no single configuration dominated across all three reliability
metrics. Swin-Tiny alone achieved the lowest ECE (0.0037) and lowest Brier score (0.0062) of the three
configurations; Hybrid-2 achieved the highest macro-AUROC (0.9998); and Hybrid-3 achieved the lowest
NLL (0.0278) and tied Swin-Tiny for the highest accuracy and macro-F1. No configuration was uniformly
worse than the others once calibrated. This indicates that, for this dataset and this candidate pool,
ensembling did not provide a consistent additional reliability benefit beyond what calibration alone already
provided to the best individual model.





    Figure 4. Pooled confusion matrices across all 5 test folds (962 predictions) for Swin-Tiny, Hybrid-2, and
                                                Hybrid-3.

Figure 4 shows pooled confusion matrices across all five test folds (962 predictions total) for Swin-Tiny,
Hybrid-2, and Hybrid-3. All three configurations classify every NILM and LSIL sample correctly; the only
errors observed, for any configuration, occur at the boundary between HSIL and SCC. Swin-Tiny and
Hybrid-3 each misclassify 2 HSIL samples as SCC and 1 SCC sample as HSIL (3 errors total, 959/962
correct); Hybrid-2 misclassifies 4 HSIL samples as SCC and 1 SCC sample as HSIL (5 errors total, 957/962
correct). No configuration confuses a negative or low-grade finding with a high-grade or malignant one, or
vice versa; every observed error is a confusion between the two most severe categories in the taxonomy.     Figure 5. Reliability diagrams (15 bins), before and after calibration, for Swin-Tiny, TinyViT-5M, and
                        DenseNet121. The dashed line denotes perfect calibration.

Figure 5 shows reliability diagrams for all three individual models, before and after calibration, using 15
confidence bins on the pooled held-out test predictions. The bin-level curves are visibly noisy for all three
models, including several bins that swing to 0% or 100% accuracy; this is expected given that HSIL and
SCC together comprise under a quarter of the dataset, so individual confidence bins can contain very few
test samples and are correspondingly volatile. This bin-level noise should not be read as contradicting the
strong aggregate ECE improvement reported in Table 3: ECE is a sample-weighted average across bins, so
the large, well-populated bins (dominated by NILM and LSIL predictions, which are classified with near-
certain confidence and are essentially always correct) drive most of the aggregate metric, while the volatile
small-sample bins visible in Figure 5 contribute comparatively little to the overall ECE value despite their
visual prominence in the diagram.

The accuracy and macro-F1 values reported here are very high, exceeding 0.99 in most configurations. This
should be interpreted in the context of the dataset's size (962 images) and the stratified five-fold cross-
validation protocol used: with four classes of substantially different size, a small number of held-out
samples in the minority classes (HSIL, SCC) can produce large swings in per-fold metrics, and the near-
ceiling performance observed here may not generalize to a larger or differently-composed LBC cohort
without further validation. The consistency of the calibration effect across all three individually-varying
models and both ensemble sizes  is, for the same reason, a more robust finding than the absolute
discrimination values themselves.

Table 4 disaggregates the calibration effect across the three individual architectures, reporting the fold-
averaged fitted temperature alongside the three probabilistic-quality metrics before and after temperature
scaling. The pattern reported for the best individual model in Table 2 holds for every architecture
independently. Expected calibration error falls from 0.0726 to 0.0037 for Swin-Tiny (a 94.9% reduction),
from 0.0852 to 0.0084 for TinyViT-5M (90.2%), and from 0.0830 to 0.0127 for DenseNet121 (84.7%).
Brier score improves by 34.7% to 53.1% and negative log-likelihood by 38.6% to 63.9% across the same
three models. Accur
  - rev_ev_da690f4223f96dfbf8291e57 · wrk_dc261912b1c8ffce7d7e73ba · abs_4d2dbf3e07e0919bbb0e678c [0, 1758): The rapid growth of user-generated text on online platforms creates opportunities for understanding customer opinion and supporting data-driven decisions. This study compares five traditional machine learning classifiers (Random Forest, Logistic Regression, Bernoulli Naive Bayes, Linear Support Vector Classifier, and Multinomial Naive Bayes) and six deep learning architectures (LSTM, Bi-LSTM, GRU, RNN, Attention, and FastText) for three-class sentiment classification of 568,454 Amazon Fine Food Reviews. Machine learning models used Bag-of-Words (BoW) and TF-IDF features limited to 5,000 terms; deep learning models used learned embeddings over a 20,000-word vocabulary. Models were evaluated on the original imbalanced data and on a random-oversampled balanced set of 1,070,469 reviews, using accuracy, macro and per-class precision, recall, and F1-score, and training time. On the balanced set, Random Forest with BoW achieved 99\% accuracy and the Attention model achieved 98.7\%. Linear SVC reached 89\% accuracy in 1 min 15 s, and Logistic Regression reached 90\% in 3 min 37 s. On the imbalanced set, the Attention model achieved 97.8\% accuracy, and FastText achieved 95.3\% in 3 min 26 s, while the RNN reached 91.9\% with a neutral-class F1-score of 0.08. Deep learning models were more stable across class distributions, whereas the best classical model depended on balancing. We also report a user-facing application that applies the trained Random Forest and Attention models to new review text. Because the labels are derived from star ratings, the results measure agreement with rating-derived sentiment classes rather than annotated sentiment; the dataset is a single source, and the findings should be read with that limitation in mind.

### NP-2 · 评审所需材料不足，尚不能作出新颖性判断

提出将双头相对位置自注意力提取的特征表示与BERT提供的绝对位置特征表示联合训练的方面级情感分类机制。

**Reviewer 裁定：** 评审所需材料不足，尚不能作出新颖性判断  
**裁定理由：** —  
**置信度：** —  
**报告摘要：** 本次查新未得到有效证据。  
**未完成原因：** 评审所需材料不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - 无

**原文核验证据：**
  - 无

### NP-3 · 评审所需材料不足，尚不能作出新颖性判断

在方面级情感分类的训练目标中引入标签平滑正则化，以稳定模型对中性情感样本的辨识。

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
- NP-2：评审所需材料不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-3：评审所需材料不足，尚不能作出新颖性判断。
- NP-3：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_f8bd21c97a7f7d208b2e67bf: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 2 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 0 次、失败 1 次、未执行 2 项。存在检索执行失败，且未获得可供核验的绑定材料；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-3：已记录检索执行：arxiv 成功 0 次、失败 1 次、未执行 2 项。存在检索执行失败，且未获得可供核验的绑定材料；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- NP-1 恢复停止：An explicit execution budget denial prevents automatic continuation.
- NP-2 恢复停止：Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding.
- NP-3 恢复停止：Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding.

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

- card_f8bd21c97a7f7d208b2e67bf：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- Reliability-Aware Ensemble Classification Under Class Imbalance: A Calibration Study on Liquid-Based Cervical Cytology：[https://arxiv.org/pdf/2607.09837](https://arxiv.org/pdf/2607.09837)
- An Extensive Evaluation of Machine Learning and Deep Learning Approaches for Sentiment Analysis: Insights from Amazon Customer Reviews：[https://arxiv.org/pdf/2611.16201](https://arxiv.org/pdf/2611.16201)
- CapsoNet: A CNN-Transformer Ensemble for Multi-Class Abnormality Detection in Video Capsule Endoscopy：[https://arxiv.org/pdf/2410.18879](https://arxiv.org/pdf/2410.18879)
- Contrastive Representation-Guided Genetic Minority Oversampling for Imbalanced Time-Series Classification：[https://arxiv.org/pdf/2608.22804](https://arxiv.org/pdf/2608.22804)
- ZeroR@CHiPSAL 2026: Two-Stage Vision-Language Adaptation with Contrastive Learning for Nepali Meme Classification：[https://arxiv.org/pdf/2607.28637](https://arxiv.org/pdf/2607.28637)
- Mitigating The Effect of Class Imbalance in Data with Hierarchical and Dependable Structure：[https://arxiv.org/pdf/2607.11994](https://arxiv.org/pdf/2607.11994)
- Two-Stage Fine-Tuning of ResNet50 for High-Sensitivity Melanoma Detection on Dermoscopic Images：[https://arxiv.org/pdf/2606.17504](https://arxiv.org/pdf/2606.17504)
- Improving IoT Intrusion Detection Through SMOTE-Based Oversampling and Extended Multi-Model Evaluation on Side-Channel Power Data：[https://arxiv.org/pdf/2606.00161](https://arxiv.org/pdf/2606.00161)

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

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
