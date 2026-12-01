# 科技查新报告

| 项目 | 内容 |
| --- | --- |
| 项目名称 | 基于注意力网络的情感分析中的对比句处理  |
| 英文名称 | — |
| 编制日期 | 2026-11-30 |

## 一、查新目的

围绕项目所列查新点，检索公开文献并进行分析对比，评价其新颖性。

## 二、项目的科学技术要点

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

## 三、查新点

1. 提出动态加权采样方法，以缓解训练数据中对比句稀缺的问题并增加模型学习对比句特征的机会。

2. 提出将双头相对位置自注意力提取的特征表示与BERT提供的绝对位置特征表示联合训练的方面级情感分类机制。

3. 在方面级情感分类的训练目标中引入标签平滑正则化，以稳定模型对中性情感样本的辨识。

## 四、查新范围要求

围绕所列查新点开展公开文献对比。结论限于本报告所列来源与实际取得的材料。

## 五、文献检索范围及检索策略

### （一）文献检索来源

arXiv

### （二）检索词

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

### （三）检索式

1. ("dynamic weighted sampling" OR "weighted random sampling") AND ("contrastive sentences" OR "contrastive learning data")
2. ("weighted random sampler" OR "weighted random sampling") AND ("class imbalance" OR "minority class")
3. ("minority oversampling" OR "random oversampling") AND ("class imbalance" OR "imbalanced data")
4. ("aspect-level sentiment classification" OR "aspect-based sentiment analysis") AND ("relative position attention" OR "BERT")
5. ("relative position self-attention" OR "relative positional encoding")
6. ("aspect-level sentiment classification" OR "aspect-based sentiment analysis") AND ("multi-task learning" OR "joint learning")
7. ("aspect-level sentiment classification" OR "aspect-based sentiment analysis") AND ("label smoothing" OR "label smoothing regularization")
8. ("label smoothing" OR "confidence penalty") AND ("overconfident predictions" OR "calibration")
9. ("neutral sentiment" OR "neutral class") AND ("sentiment classification" OR "sentiment analysis")

### （四）元数据核验来源

arxiv

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

## 六、检索结果

现摘录可用于对比的相关文献 7 篇。

[1] **Contrastive Representation-Guided Genetic Minority Oversampling for Imbalanced Time-Series Classification**。https://arxiv.org/pdf/2608.22804

提出 FreMGP，一种面向不平衡时间序列分类的频域表示引导多树遗传编程过采样方法；通过对比学习构建类别判别表示空间，并引导进化搜索生成具有代表性且多样的少数类合成样本。

[2] **Mitigating The Effect of Class Imbalance in Data with Hierarchical and Dependable Structure**。https://arxiv.org/pdf/2607.11994

提出 Hierarchy-Aware RoBERTa 框架，通过可学习的父类嵌入显式纳入 CWE 层级结构；实验显示该方法无需数据增强即可提升分类表现，并改善少数类表现。

[3] **ZeroR@CHiPSAL 2026: Two-Stage Vision-Language Adaptation with Contrastive Learning for Nepali Meme Classification**。https://arxiv.org/pdf/2607.28637

提出面向尼泊尔语 meme 仇恨言论与情感分类的两阶段视觉语言模型适配方案，结合 LoRA 微调、监督式 InfoNCE 对比微调，并通过少数类过采样、图像增强和 focal loss 处理类别不平衡。

[4] **Two-Stage Fine-Tuning of ResNet50 for High-Sensitivity Melanoma Detection on Dermoscopic Images**。https://arxiv.org/pdf/2606.17504

提出并评估用于皮肤镜图像二分类黑色素瘤检测的 ResNet50 两阶段微调方法，并在训练集上采用随机过采样处理类别不平衡。

[5] **Improving IoT Intrusion Detection Through SMOTE-Based Oversampling and Extended Multi-Model Evaluation on Side-Channel Power Data**。https://arxiv.org/pdf/2606.00161

针对 IoT 侧信道功耗数据中的严重类别不平衡，使用 SMOTE 对数据集进行过采样，并在平衡数据上评估多种分类算法；结果显示平衡处理有助于可靠检测少数攻击类别。

[6] **Reliability-Aware Ensemble Classification Under Class Imbalance: A Calibration Study on Liquid-Based Cervical Cytology**。https://arxiv.org/pdf/2607.09837

本文在真实且类别不平衡的液基宫颈细胞学数据集上，开展结合类别不平衡处理、后验温度校准与小型软投票集成的实证研究，并在原生四分类任务中评估模型可靠性。

[7] **An Extensive Evaluation of Machine Learning and Deep Learning Approaches for Sentiment Analysis: Insights from Amazon Customer Reviews**。https://arxiv.org/pdf/2611.16201

比较五种传统机器学习分类器与六种深度学习架构在亚马逊评论三分类情感分析中的表现，并评估原始不平衡数据与随机过采样平衡数据上的结果。

## 七、查新结论

### （一）整体查新总结

本次围绕《基于注意力网络的情感分析中的对比句处理 》的 3 个查新点开展文献比较。已记录检索来源：arXiv；本报告列出 7 篇可用于对比的文献，该数量不代表检索命中总量或完整覆盖。

查新点 1：比较证据不足，尚不能作出新颖性判断。已有研究以过采样、类别加权或加权随机抽样等方式应对类别不平衡。例如，相关工作分别采用遗传编程生成少数类时间序列样本、SMOTE/ADASYN合成样本，以及按类别逆频率设置权重进行随机抽样；这些研究的任务对象和具体机制与本查新点并不完全相同。现有材料尚未核实是否有文献针对对比句与非对比句设置样本权重、在训练中动态更新权重并据此随机采样。因此，当前证据不足以判断该完整机制是否已有披露，也不足以作出新颖性裁定。

查新点 2：评审所需材料不足，尚不能作出新颖性判断。

查新点 3：评审所需材料不足，尚不能作出新颖性判断。

综上，本次查新的结论由上述逐点结果构成，适用范围限于已取得且已评审的材料；未读到、未提及及证据不足均不证明不存在相关研究。

证据与范围限制：候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。

### （二）逐点、逐篇评判

#### 查新点 1：提出动态加权采样方法，以缓解训练数据中对比句稀缺的问题并增加模型学习对比句特征的机会。

已有点级结论：比较证据不足，尚不能作出新颖性判断。

**文献[1]**

相关工作：提出 FreMGP，一种面向不平衡时间序列分类的频域表示引导多树遗传编程过采样方法；通过对比学习构建类别判别表示空间，并引导进化搜索生成具有代表性且多样的少数类合成样本。

材料评审：已读摘要、引言及方法部分可用于有限比较：该文明确描述了面向不平衡时间序列的少数类合成过采样，并详述了对比表示学习、遗传编程生成及适应度引导的演化搜索。已读内容未确认按对比句与非对比句类别分布设置样本权重并进行动态加权随机采样；这些材料也不足以据此判断整篇文献是否涉及该机制。

已有相关性记录：已读摘要、引言及方法部分可用于有限比较：该文明确描述了面向不平衡时间序列的少数类合成过采样，并详述了对比表示学习、遗传编程生成及适应度引导的演化搜索。已读内容未确认按对比句与非对比句类别分布设置样本权重并进行动态加权随机采样；这些材料也不足以据此判断整篇文献是否涉及该机制。
F1：已读方法部分说明该文以遗传编程生成少数类时间序列样本，并通过对比表示空间中的相似度、多样性及演化适应度引导搜索；这些内容没有确认按对比句与非对比句类别分布设定样本权重并据此动态加权随机采样，故该特征关系无法判断。

- 针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。：尚不能确认该特征：已读方法部分说明该文以遗传编程生成少数类时间序列样本，并通过对比表示空间中的相似度、多样性及演化适应度引导搜索；这些内容没有确认按对比句与非对比句类别分布设定样本权重并据此动态加权随机采样，故该特征关系无法判断；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

尚不能确认：针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。。

**文献[2]**

相关工作：提出 Hierarchy-Aware RoBERTa 框架，通过可学习的父类嵌入显式纳入 CWE 层级结构；实验显示该方法无需数据增强即可提升分类表现，并改善少数类表现。

材料评审：已读摘要及正文片段可用于比较该文对类别不平衡的处理：文中讨论并实验评估 SMOTE、ADASYN 过采样，并提出利用可学习父类嵌入的层级感知分类模型；这些材料未确认按对比句与非对比句类别分布设置样本权重，也未披露据此进行动态加权随机采样的机制。

已有相关性记录：已读摘要及正文片段可用于比较该文对类别不平衡的处理：文中讨论并实验评估 SMOTE、ADASYN 过采样，并提出利用可学习父类嵌入的层级感知分类模型；这些材料未确认按对比句与非对比句类别分布设置样本权重，也未披露据此进行动态加权随机采样的机制。
F1：已读正文说明该文在训练集上采用 SMOTE、ADASYN 生成合成少数类样本，并以可学习父类嵌入纳入层级信息；这些机制没有确认按对比句与非对比句类别分布设定样本权重并进行动态加权随机采样。现有片段不足以判断该文其他部分是否披露该特征。

- 针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。：尚不能确认该特征：已读正文说明该文在训练集上采用 SMOTE、ADASYN 生成合成少数类样本，并以可学习父类嵌入纳入层级信息；这些机制没有确认按对比句与非对比句类别分布设定样本权重并进行动态加权随机采样。现有片段不足以判断该文其他部分是否披露该特征；未读到或未提及不能作为已证实差异。

尚不能确认：针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。。

**文献[3]**

相关工作：提出面向尼泊尔语 meme 仇恨言论与情感分类的两阶段视觉语言模型适配方案，结合 LoRA 微调、监督式 InfoNCE 对比微调，并通过少数类过采样、图像增强和 focal loss 处理类别不平衡。

材料评审：已读摘要及方法部分可确认该文采用少数类过采样、图像增强和 focal loss 处理类别不平衡，并说明 focal loss 使用按类别频率设定的类别权重；对比学习部分则描述按标签抽取正、负样本。已读内容未确认其按对比句与非对比句类别设置样本权重并据此进行动态加权随机采样，因此只能用于有限比较，不能据此推及未读全文。

已有相关性记录：已读摘要及方法部分可确认该文采用少数类过采样、图像增强和 focal loss 处理类别不平衡，并说明 focal loss 使用按类别频率设定的类别权重；对比学习部分则描述按标签抽取正、负样本。已读内容未确认其按对比句与非对比句类别设置样本权重并据此进行动态加权随机采样，因此只能用于有限比较，不能据此推及未读全文。
F1：已读方法部分确认该文通过复制少数类样本平衡类别频数，并在情感任务中使用逆类别频率权重的 focal loss；对比学习部分另按标签抽取正、负样本。材料没有确认这些权重用于动态加权随机采样，也未确认其针对对比句与非对比句类别，因此不足以判断该特征是否披露。

- 针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。：尚不能确认该特征：已读方法部分确认该文通过复制少数类样本平衡类别频数，并在情感任务中使用逆类别频率权重的 focal loss；对比学习部分另按标签抽取正、负样本。材料没有确认这些权重用于动态加权随机采样，也未确认其针对对比句与非对比句类别，因此不足以判断该特征是否披露；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

尚不能确认：针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。。

**文献[4]**

相关工作：提出并评估用于皮肤镜图像二分类黑色素瘤检测的 ResNet50 两阶段微调方法，并在训练集上采用随机过采样处理类别不平衡。

材料评审：已读摘要及正文片段确认该文针对训练集类别不平衡采用随机过采样，并将训练集平衡至1:1；正文还说明先划分数据集、仅对训练集过采样以避免跨集合重复。已读材料可用于比较其类别平衡处理机制，但未见按类别设置样本权重或动态加权随机采样的描述；这些片段不足以判断全文是否另有相关机制。

已有相关性记录：已读摘要及正文片段确认该文针对训练集类别不平衡采用随机过采样，并将训练集平衡至1:1；正文还说明先划分数据集、仅对训练集过采样以避免跨集合重复。已读材料可用于比较其类别平衡处理机制，但未见按类别设置样本权重或动态加权随机采样的描述；这些片段不足以判断全文是否另有相关机制。
F1：摘要及正文片段确认作者在训练集采用随机过采样实现类别平衡，但未确认按类别设置样本权重或据此进行动态加权随机采样的机制；现有材料不足以判断该特征是否披露。

- 针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。：尚不能确认该特征：摘要及正文片段确认作者在训练集采用随机过采样实现类别平衡，但未确认按类别设置样本权重或据此进行动态加权随机采样的机制；现有材料不足以判断该特征是否披露；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

尚不能确认：针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。。

**文献[5]**

相关工作：针对 IoT 侧信道功耗数据中的严重类别不平衡，使用 SMOTE 对数据集进行过采样，并在平衡数据上评估多种分类算法；结果显示平衡处理有助于可靠检测少数攻击类别。

材料评审：已读材料明确说明该文针对类别不平衡采用 SMOTE，在训练集生成少数类合成样本并将类别分布平衡；因此可用于比较其处理类别不平衡的机制。已读内容未显示按类别设置样本权重或动态加权随机采样，故不能据此确认这些机制是否存在于全文其他部分。

已有相关性记录：已读材料明确说明该文针对类别不平衡采用 SMOTE，在训练集生成少数类合成样本并将类别分布平衡；因此可用于比较其处理类别不平衡的机制。已读内容未显示按类别设置样本权重或动态加权随机采样，故不能据此确认这些机制是否存在于全文其他部分。
F1：原文说明该文在训练集上以 SMOTE 合成少数类样本并实现类别平衡，确认其采用过采样处理类别不平衡；但已读材料没有说明按类别设置样本权重或据此进行动态加权随机采样，无法判断该特征的关键机制。

- 针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。：尚不能确认该特征：原文说明该文在训练集上以 SMOTE 合成少数类样本并实现类别平衡，确认其采用过采样处理类别不平衡；但已读材料没有说明按类别设置样本权重或据此进行动态加权随机采样，无法判断该特征的关键机制；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

尚不能确认：针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。。

**文献[6]**

相关工作：本文在真实且类别不平衡的液基宫颈细胞学数据集上，开展结合类别不平衡处理、后验温度校准与小型软投票集成的实证研究，并在原生四分类任务中评估模型可靠性。

材料评审：已读材料明确说明该文在训练中使用 WeightedRandomSampler，并按类别逆频率设置权重，使少数类别样本每轮被抽取得更频繁；因此可用于比较类别加权随机采样这一部分机制。材料所述对象是宫颈细胞学类别，未确认其采用动态权重更新，也未涉及对比句与非对比句的类别设置，故不能据此确认完整特征。

已有相关性记录：已读材料明确说明该文在训练中使用 WeightedRandomSampler，并按类别逆频率设置权重，使少数类别样本每轮被抽取得更频繁；因此可用于比较类别加权随机采样这一部分机制。材料所述对象是宫颈细胞学类别，未确认其采用动态权重更新，也未涉及对比句与非对比句的类别设置，故不能据此确认完整特征。
F1：原文明确采用 WeightedRandomSampler，并以类别逆频率权重提高少数类别样本的训练抽样概率，确认了按类别设置权重并随机重采样这一部分机制。已读材料未说明权重是否动态更新，且其类别并非对比句与非对比句，因此这些必要条件仍未确认。

- 针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。：与该特征部分相符：原文明确采用 WeightedRandomSampler，并以类别逆频率权重提高少数类别样本的训练抽样概率，确认了按类别设置权重并随机重采样这一部分机制。已读材料未说明权重是否动态更新，且其类别并非对比句与非对比句，因此这些必要条件仍未确认（依据涉及：作者方法）

比较范围限于上述已记录特征与证据，不外推到未评审内容。

**文献[7]**

相关工作：比较五种传统机器学习分类器与六种深度学习架构在亚马逊评论三分类情感分析中的表现，并评估原始不平衡数据与随机过采样平衡数据上的结果。

材料评审：已读摘要确认该研究在原始不平衡数据与随机过采样后的平衡数据上评估分类模型，并报告过采样数据集规模；因此可用于有限比较其处理类别不平衡的做法。摘要未说明按类别设置样本权重，也未披露动态加权随机采样机制，不能据此判断全文是否涉及这些机制。

已有相关性记录：已读摘要确认该研究在原始不平衡数据与随机过采样后的平衡数据上评估分类模型，并报告过采样数据集规模；因此可用于有限比较其处理类别不平衡的做法。摘要未说明按类别设置样本权重，也未披露动态加权随机采样机制，不能据此判断全文是否涉及这些机制。
F1：摘要明确提到对原始不平衡数据进行随机过采样并评估平衡数据集，但未说明按类别设置样本权重或据此进行动态加权随机采样；因此无法确认该特征的关键机制，方法归属也无法由已读材料确定。

- 针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。：尚不能确认该特征：摘要明确提到对原始不平衡数据进行随机过采样并评估平衡数据集，但未说明按类别设置样本权重或据此进行动态加权随机采样；因此无法确认该特征的关键机制，方法归属也无法由已读材料确定；未读到或未提及不能作为已证实差异。

尚不能确认：针对对比句与非对比句的类别分布设置样本权重，并据此进行动态加权随机采样。。

#### 查新点 2：提出将双头相对位置自注意力提取的特征表示与BERT提供的绝对位置特征表示联合训练的方面级情感分类机制。

已有点级结论：评审所需材料不足，尚不能作出新颖性判断。

本次查新未得到有效证据。不能据此认定相关文献不存在。

#### 查新点 3：在方面级情感分类的训练目标中引入标签平滑正则化，以稳定模型对中性情感样本的辨识。

已有点级结论：评审所需材料不足，尚不能作出新颖性判断。

本次查新未得到有效证据。不能据此认定相关文献不存在。

## 八、备注

1. 本报告由大语言模型生成，请注意。

- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
