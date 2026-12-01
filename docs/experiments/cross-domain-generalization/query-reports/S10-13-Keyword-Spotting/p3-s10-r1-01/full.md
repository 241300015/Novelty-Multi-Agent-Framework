# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Abstract1. Introduction2. Keyword spotting neural network |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T10:13:13+00:00 |
| 材料所属时间 | 2026-11-30T10:08:23+00:00 至 2026-11-30T10:13:13+00:00 |
| 查新范围 | 论文相关技术领域 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# Predicting detection filters for small footprint open-vocabulary keyword spotting
Theodore Bluche, Thibault Gisselbrecht´
Sonos Inc., Paris, France
first.last@sonos.com
## Abstract
In this paper, we propose a fully-neural approach to openvocabulary keyword spotting, that allows the users to include a customizable voice interface to their device and that does not require task-specific data. We present a keyword detection neural network weighing less than 250KB, in which the topmost layer performing keyword detection is predicted by an auxiliary network, that may be run offline to generate a detector for any keyword. We show that the proposed model outperforms acoustic keyword spotting baselines by a large margin on two tasks of detecting keywords in utterances and three tasks of detecting isolated speech commands. We also propose a method to fine-tune the model when specific training data is available for some keywords, which yields a performance similar to a standard speech command neural network while keeping the ability of the model to be applied to new keywords.
Index Terms: speech recognition, keyword spotting, neural networks
## 1. Introduction
The recent advances in automat

---

## 二、项目科学技术要点

- 提出了一种基于完全神经网络的方法进行开放词汇关键词识别，无需特定任务的数据。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p3-s10-r1-01 |
| 输入来源 | mineru |
| 页数 | 5 |
| 参考文献数量 | 0 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出了一种基于完全神经网络的方法进行开放词汇关键词识别，无需特定任务的数据。 | Proposes a fully-neural approach to open vocabulary keyword spotting that does not require task-specific data. |

最终落盘查新点：1 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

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
  - `(all:"fully-neural approach" OR all:"neural network based keyword spotting") AND (all:"open vocabulary" OR all:"dynamic vocabulary")`（arxiv；有命中）
  - `(all:"auxiliary network" OR all:"side network" OR all:"parallel network") AND (all:"predict weights" OR all:"weight prediction" OR all:"weight estimation")`（arxiv；有命中）
  - `(all:"model adaptation" OR all:"online learning" OR all:"incremental learning") AND (all:"new keywords" OR all:"unknown keywords" OR all:"unseen keywords")`（arxiv；有命中）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |

### 5.5 元数据核验来源

arxiv

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 1 轮检索计划，生成 3 张原始证据卡；Validator 通过 2 张，报告采用 2 张，拒绝 1 张。

### 6.2 相关文献

### card_4b43adc65cfcbb3b4d4e6e6e · AnalyticKWS: Towards Exemplar-Free Analytic Class Incremental Learning for Small-footprint Keyword Spotting

- 查新点：NP-1
- 主要贡献：AnalyticKWS 提出了一种无需存储历史数据的分析类增量学习方法，通过冻结声学特征提取器并在每次新任务中仅进行一次前向传播来更新分析分类器，从而解决了语音关键词识别中的灾难性遗忘问题，同时提高了隐私保护和计算效率。
- 相关性：0.85
- 置信度：0.90
- 来源：
  - AnalyticKWS: Towards Exemplar-Free Analytic Class Incremental Learning for Small-footprint Keyword Spotting：https://arxiv.org/pdf/2505.11817
    - 引文：Mitigate Forgetting: AnalyticKWS reduces catastrophic forgetting by preserving the knowledge of past tasks without using historical data. Comprehensive experiments on three datasets with up to 100 keywords are conducted to compare AnalyticKWS with other baselines to project its effectiveness for incremental KWS.
    - 位置：artifact parsed_2d408f3c600b0b684f083ded chars:6813-7126
  - AnalyticKWS: Towards Exemplar-Free Analytic Class Incremental Learning for Small-footprint Keyword Spotting：https://arxiv.org/pdf/2505.11817
    - 引文：Privacy and Memory Efficiency: We propose AnalyticKWS, which adopts a frozen acoustic feature extractor and an analytic classifier without retaining any past data. By eliminating exemplars, this design enhances user privacy and reduces memory usage, making it suitable for devices with limited resources.
    - 位置：artifact parsed_2d408f3c600b0b684f083ded chars:7135-7439

### card_0772690d5cffb7f105d44b6a · Progressive Continual Learning for Spoken Keyword Spotting

- 查新点：NP-1
- 主要贡献：提出了一个渐进连续学习策略（PCL-KWS）来解决小尺寸语音关键词识别模型在适应新关键词时的灾难性遗忘问题，同时减少了模型参数的增长。
- 相关性：0.85
- 置信度：0.95
- 来源：
  - Progressive Continual Learning for Spoken Keyword Spotting：https://arxiv.org/pdf/2201.12546
    - 引文：Catastrophic forgetting is a thorny challenge when updating keyword spotting (KWS) models after deployment. To tackle such challenges, we propose a progressive continual learning strategy for small-footprint spoken keyword spotting (PCL-KWS). Specifically, the proposed PCL-KWS framework introduces a network instantiator to generate the task-specific sub-networks for remembering previously learned keywords. As a result, the PCL-KWS approach incrementally learns new keywords without forgetting prior knowledge. Besides, the keyword-aware network scaling mechanism of PCL-KWS constrains the growth of model parameters while achieving high performance. Experimental results show that after learning five new tasks sequentially, our proposed PCL-KWS approach archives the new state-of-the-art
    - 位置：artifact abs_7ccaf511bb7eda447e30635b chars:0-792

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 2 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 4 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 4 | 4 | 10 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 3 |
| Validator 通过卡 | 2 |
| 最终 accepted 卡 | 2 |
| 拒绝记录 | 1 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_5e7e38c9b435b4dfe2e88e9c | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | reviewed | partially_novel | 目标论文提出了一种基于完全神经网络的方法进行开放词汇关键词识别，无需特定任务的数据。虽然AnalyticKWS和PCL-KWS框架都支持模型在设备上离线运行以生成任何关键词的检测器，但仅AnalyticKWS详细描述了使用辅助网络预测顶层进行关键词检测的权重，以及模型可以适应新的关键词而不需要重新训练整个模型的具体实现细节。PCL-KWS框架虽然也支持增量学习新关键词而不忘记先前的知识，但在具体实现细节上未提供充分的支持。 | — | 0 | 6 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_4b43adc65cfcbb3b4d4e6e6e | completed | needs_verification | 已读材料主要集中在AnalyticKWS方法的提出和实现细节上，包括特征提取预训练、特征重校准以及增量关键词适应过程。对于目标特征的披露情况，已读材料提供了足够的信息来评估其有效性。 |
| card_0772690d5cffb7f105d44b6a | completed | usable | 已读材料确认了PCL-KWS框架通过引入网络生成器来生成特定任务的子网络，从而增量学习新关键词而不忘记先前的知识。这支持了目标论文关于使用辅助网络预测顶层进行关键词检测权重的技术特征，但未详细描述具体实现细节。 |

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | complete | passed | — |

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

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

未记录；不能据此认定已执行或已通过。

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 部分新颖

提出了一种基于完全神经网络的方法进行开放词汇关键词识别，无需特定任务的数据。

**Reviewer 裁定：** 部分新颖  
**裁定理由：** 目标论文提出了一种基于完全神经网络的方法进行开放词汇关键词识别，无需特定任务的数据。虽然AnalyticKWS和PCL-KWS框架都支持模型在设备上离线运行以生成任何关键词的检测器，但仅AnalyticKWS详细描述了使用辅助网络预测顶层进行关键词检测的权重，以及模型可以适应新的关键词而不需要重新训练整个模型的具体实现细节。PCL-KWS框架虽然也支持增量学习新关键词而不忘记先前的知识，但在具体实现细节上未提供充分的支持。  
**置信度：** 0.80  
**报告摘要：** 目标论文提出了一种基于完全神经网络的方法进行开放词汇关键词识别，无需特定任务的数据。已有文献如AnalyticKWS和PCL-KWS框架都支持模型在设备上离线运行以生成任何关键词的检测器，但仅AnalyticKWS详细描述了使用辅助网络预测顶层进行关键词检测的权重，以及模型可以适应新的关键词而不需要重新训练整个模型的具体实现细节。PCL-KWS框架虽然也支持增量学习新关键词而不忘记先前的知识，但在具体实现细节上未提供充分的支持。  
**未完成原因：** —  
**高度相关 Work：**
  - wrk_65acbccc772b3177edf220ae：已读材料主要集中在AnalyticKWS方法的提出和实现细节上，包括特征提取预训练、特征重校准以及增量关键词适应过程。对于目标特征的披露情况，已读材料提供了足够的信息来评估其有效性。
F1：AnalyticKWS通过冻结声学特征提取器并在每次新任务中仅进行一次前向传播来更新分析分类器，这与目标特征中提到的使用辅助网络预测顶层进行关键词检测的权重是一致的。
F2：AnalyticKWS可以在设备上离线运行以生成任何关键词的检测器，这与目标特征中提到的模型可以在设备上离线运行以生成任何关键词的检测器是一致的。
F3：AnalyticKWS可以在每次新任务中仅进行一次前向传播来更新分析分类器，这与目标特征中提到的模型可以适应新的关键词而不需要重新训练整个模型是一致的。 (cards: card_4b43adc65cfcbb3b4d4e6e6e)
  - wrk_b64f306b5ac08365c370897d：已读材料确认了PCL-KWS框架通过引入网络生成器来生成特定任务的子网络，从而增量学习新关键词而不忘记先前的知识。这支持了目标论文关于使用辅助网络预测顶层进行关键词检测权重的技术特征，但未详细描述具体实现细节。
F1：PCL-KWS框架通过引入网络生成器来生成特定任务的子网络，这表明模型可以在设备上离线运行以生成任何关键词的检测器，尽管未详细描述具体实现细节。
F2：未提及具体的离线运行机制，因此无法确认该特征。
F3：PCL-KWS框架通过引入网络生成器来生成特定任务的子网络，并且通过关键词感知的网络缩放机制来控制模型参数的增长，这表明模型可以适应新的关键词而不需要重新训练整个模型，尽管未详细描述具体实现细节。 (cards: card_0772690d5cffb7f105d44b6a)

**原文核验证据：**
  - rev_ev_78ea475d41f52977de16195c · wrk_65acbccc772b3177edf220ae · parsed_2d408f3c600b0b684f083ded [0, 8000): 
AnalyticKWS: Towards Exemplar-Free

Analytic Class Incremental Learning for Small-footprint Keyword Spotting



Yang Xiao

Affiliation: The University of Melbourne

Affiliation: Fortemedia Singapore

  
Tianyi Peng

Affiliation: Nanyang Technological University

  
Rohan Kumar Das

Affiliation: Fortemedia Singapore

  
Yuchen Hu

Affiliation: Nanyang Technological University

  
Huiping Zhuang

Affiliation: yxiao9550@student.unimelb.edu.au

Affiliation: South China University of Technology



Abstract

    
Keyword spotting (KWS) offers a vital mechanism to identify spoken commands in voice-enabled systems, where user demands often shift, requiring models to learn new keywords continually over time. However, a major problem is catastrophic forgetting, where models lose their ability to recognize earlier keywords. Although several continual learning methods have proven their usefulness for reducing forgetting, most existing approaches depend on storing and revisiting old data to combat catastrophic forgetting. Though effective, these methods face two practical challenges: 1) privacy risks from keeping user data and 2) large memory and time consumption that limit deployment on small devices. To address these issues, we propose an exemplar-free Analytic Continual Learning (AnalyticKWS 
 [Uncaptioned image] 
) method that updates model parameters without revisiting earlier data. Inspired by efficient learning principles, AnalyticKWS computes a closed-form analytical solution for model updates and requires only a single epoch of adaptation for incoming keywords. AnalyticKWS demands fewer computational resources by avoiding gradient-based updates and does not store old data. By eliminating the need for back-propagation during incremental learning, the model remains lightweight and efficient. As a result, AnalyticKWS meets the challenges mentioned earlier and suits resource-limited settings well. Extensive experiments on various datasets and settings show that AnalyticKWS consistently outperforms existing continual learning methods.

  








1 Introduction



As a key component of edge intelligence, devices such as robots, autonomous systems, and smart assistants interact naturally with humans through voice (Bello et al., 2018; Zhang et al., 2018; Mandal et al., 2014). Spoken keyword spotting (KWS) (López-Espejo et al., 2021) identifies specific keyword phrases within recorded speech and is essential for edge computing devices. These devices require quick responses, low energy consumption, and high accuracy to meet user demands. Cloud-based solutions may not be ideal in these setups because sending private data to a remote server can violate privacy rules, and real-time updates often require immediate on-device adaptation. Due to the KWS system always being applied in practical real-world scenarios, modern small-footprint KWS systems (Tang and Lin, 2018; Choi et al., 2019; Kim et al., 2021; Ng et al., 2023) based on deep learning often use compact models to balance performance and computational cost. However, these systems face significant challenges as their performance usually drops when encountering new keywords in the target domain.




With the increasing demand for voice as the mode for interaction-oriented tasks in embodied AI, it is important to support more personalized applications (Yang et al., 2022b), such as smart home devices and in-car assistants. These devices must continuously learn new keywords while respecting user privacy and resource limits. However, re-training a KWS model from scratch with new keywords is not only time-consuming, but also resource-intensive. Previous work (Awasthi et al., 2021; Mazumder et al., 2021; Parnami and Lee, 2022) addresses this issue through a few-shot fine-tuning, which adapts a model to target data with minimal samples but suffers from catastrophic forgetting (McCloskey and Cohen, 1989), where previous knowledge deteriorates.




To solve the forgetting issue, continual learning (CL) (Parisi et al., 2019) integrates new data while retaining previous knowledge. Within this framework, class incremental learning (CIL) (Belouadah et al., 2021) focuses on adding new classes to the model sequentially, making it especially relevant for KWS that involve evolving label sets. Recent CIL strategies split into rehearsal-based methods that store past examples for future training and exemplar-free approaches that do not keep old data. For rehearsal-based methods, Xiao et al. (Xiao et al., 2022a) first suggested choosing examples through a diversity-based approach for KWS. Based on that, the latest works of Peng et al. (Peng and Xiao, 2024) further saved model predictions to distill prior knowledge. However, due to the constraints present in real-world, rehearsal-based CIL is often not reliable for KWS. First, storing past examples risks breaching user privacy. Second, it consumes excessive memory, which is not feasible for resource-limited edge devices.




Although exemplar-free class incremental learning (EFCIL) methods avoid storing historical data and thus bypass privacy concerns (Goswami et al., 2024c; Zhuang et al., 2022; Goswami et al., 2024a; Huang et al., 2022), many of these methods still rely on complex optimizers or dynamic network structures. This approach can be unsuitable for edge devices, which lack the computational power for extensive gradient-based updates. Hence, we propose a more efficient method that preserves the benefits of EFCIL but removes the need for complex adaptations, making it more practical for resource-constrained KWS systems.




As we mentioned, the key challenge in incremental KWS is catastrophic forgetting, where new keywords overwrite knowledge of previous ones. Existing solutions address this issue but often store prior data, creating privacy risks and high memory use. To avoid these concerns, we propose AnalyticKWS 
 [Uncaptioned image] 
, an exemplar-free method that mitigates catastrophic forgetting while eliminating the need for using past examples. Drawing on analytic learning (Zhuang et al., 2021), AnalyticKWS uses a recursive least-squares procedure in place of back-propagation, letting it incorporate new knowledge and protect user data. Our core contribution is to maintain previous knowledge without retaining retrospective data, thus resolving catastrophic forgetting in a privacy-preserving and resource-efficient manner. We evaluate the proposed AnalyticKWS for a wide range of incremental KWS task settings to demonstrate its effectiveness. Moreover, by processing new keywords in a single forward pass without gradient updates, AnalyticKWS has the capability to lower the computational overhead making it ideal for edge devices. The primary contributions of this paper can be summarized as follows:





• 

Mitigate Forgetting: AnalyticKWS reduces catastrophic forgetting by preserving the knowledge of past tasks without using historical data. Comprehensive experiments on three datasets with up to 100 keywords are conducted to compare AnalyticKWS with other baselines to project its effectiveness for incremental KWS.




• 

Privacy and Memory Efficiency: We propose AnalyticKWS, which adopts a frozen acoustic feature extractor and an analytic classifier without retaining any past data. By eliminating exemplars, this design enhances user privacy and reduces memory usage, making it suitable for devices with limited resources.




• 

Low Computational Overhead: During CL, our method updates the analytic classifier in a single step without requiring gradient back-propagation. We measure both training time and extra memory to project the capability of AnalyticKWS with fewer resources and adaptation to new keywords within a single epoch, meeting the demands of real-world, resource-constrained environments.










2 Related Work



Small-footprint Keyword Spotting:
With the widespread adoption of voice interfaces in smart consumer electronics, the application of small convolut
  - rev_ev_54c04c0805ef332a40664c11 · wrk_65acbccc772b3177edf220ae · parsed_2d408f3c600b0b684f083ded [8000, 16000): ional neural networks in compact KWS has become increasingly significant. Recent works investigated innovative convolution techniques to improve KWS performance. Chen et al. (Chen et al., 2014) were the first to apply deep neural networks to treat KWS as a classification task. TC-ResNet proposed in (Choi et al., 2019) applies 1D temporal convolution to enhance efficiency and accuracy. The authors of (Kim et al., 2021) introduced broadcasted residual learning in BC-ResNet combining 1D and 2D convolutions. Despite the effectiveness, these methods are typically trained with a limited set to reduce computation and memory usage. However, users need to customize a new set of voice commands to suit their environment. In this work, we investigate the CL to develop a dynamic KWS approach while incrementally learning from unseen keywords. 

Exemplar-Free Class Incremental Learning: 
Exemplar-based methods (Belouadah and Popescu, 2019; Hou et al., 2019; Rebuffi et al., 2017; Chaudhry et al., 2018) store small subsets of data from each task. These exemplars are later replayed with current data during training for new tasks. Although effective, these methods necessitate storing input data from previous tasks, leading to multiple challenges in practical settings such as legal concerns with new regulations (e.g. European GDPR where users can request to delete personal data), and privacy issues when dealing with sensitive data like in medical signals. Recently, the
exemplar-free CIL (Pelosin et al., 2022; Petit et al., 2023; Goswami et al., 2024b) setting has been extensively studied in the image classification domain. ADC (Goswami et al., 2024d) estimates semantic drift and restores old class prototypes in the new feature space. EWC (Kirkpatrick et al., 2017) and some more advanced versions (Ritter et al., 2018) calculate the importance of the parameter by the fisher information matrix then add a quadratic penalty in the loss function that penalizes the variation of each parameter to perform the previous tasks. Despite EFCIL methods are quite suitable for incremental KWS application, the exploration of EFCIL methods in KWS is limited. In addition, most EFCIL methods are only effective when starting with high-quality feature representations and always fall behind the exemplar-based methods. In this work, we propose developing a robust EFCIL method that outperforms exemplar-based approaches for small-footprint KWS applications.


Continual learning for Speech Processing: CL has shown promise in addressing incremental speech processing tasks by enabling systems to adapt to new data while mitigating catastrophic forgetting (Cappellazzo et al., 2023; Yang et al., 2022a; Xiao and Das, 2024a; Xiao et al., 2022b). Chen et al. (Chen et al., 2024) proposed a hyper-gradient-based exemplar strategy for dialogue systems, periodically retraining models using selected exemplars. Xiao et al. (Xiao and Das, 2024b) introduced an unsupervised framework with distillation loss to add new sound classes while maintaining task consistency. CL has also been explored for incremental KWS. RK proposed in (Xiao et al., 2022a) first introduced a diversity-based sample mechanism to select representative exemplars. More recently, DE-KWS (Peng and Xiao, 2024) saved model predictions to distill past knowledge beyond exemplars. However, these methods rely on storing exemplars, which creates challenges for memory- and privacy-constrained on-device applications. To this end, we propose constructing a lifelong KWS system without storing the previous predictions or data in this work. 

Analytic Learning. Analytic learning (AL) uses least squares (LS) to obtain closed-form solutions, providing an efficient alternative to back propagation. Recently, the recursive formulation (e.g., BRMP (Zhuang et al., 2021)) of AL brings inspiration to CL. The BRMP can stream new samples to update the weight without weakening the impact of previous samples. ACIL (Zhuang et al., 2022) was the first to apply AL to CL by reframing training as a recursive LS procedure, achieving accuracy similar to joint training for linear classifiers. However, our work advances AL in the speech domain by proposing the AnalyticKWS method, which adopts an exemplar-free strategy. Through recursive updates, AnalyticKWS preserves knowledge without storing any past data, representing a notable step forward for AL-based CL in speech processing.



 Refer to caption 
Figure 1: An overview of the AnalyticKWS 
 Refer to caption 
method: (a) Train the whole model on the first task for multiple epochs to get a strong feature extractor, then (b) Apply analytic re-alignment for one epoch to increase the pre-classifier feature dimension. Next, proceed to the incremental keywords stage, where the model trains for one epoch per new task, assisted by a correlation matrix AFAM (Eq. (6)) that encodes past knowledge. This process enables the model to learn new tasks while preserving previously acquired information.




3 Our Method



3.1 Problem Formulation



In this work, we examine a KWS system that learns different keyword categories through a sequence of tasks  \left\{\tau_{0},\tau_{1},\dots,\tau_{T}\right\} . We treat this problem as a CIL scenario, where the system must recognize all keywords from each task, even as new tasks are introduced. For each task  \tau_{t} , the input data  (x,y)  follow a distinct distribution  D_{t} . Our goal is to train a model  f(x;\theta)  that adapts to new data while preserving its understanding of earlier tasks. Formally, we aim to minimize the cross-entropy loss across all tasks:




	
 \underset{\theta}{\text{argmin}}\sum_{t=0}^{T}\mathbb{E}_{\left(x,y\right)\sim D_{t}}\left[\mathcal{L}_{\text{CE}}\left(y,f(x;\theta)\right)\right], 	
	
(1)	


However, storing or reusing all past data is impractical due to memory costs and privacy concerns. Simply fine-tuning the model on new data often causes catastrophic forgetting, where the model loses the knowledge it gained from previous tasks.






3.2 Proposed AnalyticKWS Method



This section describes the AnalyticKWS 
 [Uncaptioned image] 
method in detail, including the feature extraction pretraining, the feature recalibration, and the incremental keyword adaptation. Our explanation focuses on small-footprint KWS models, which include a convolutional neural network (CNN) backbone as an acoustic feature extractor and a linear layer as the classifier. Figure 1 provides an overview of the proposed AnalyticKWS method.




3.2.1 Feature Extraction Pretraining



The first stage as shown in Figure 1(a), is known as the feature extraction pretraining. In this step, the network is trained on the dataset  D_{0}  of task 0 for multiple epochs using a back-propagation optimization method (e.g., stochastic gradient descent) as the conventional supervised learning to learn representations of acoustic features. After the feature extraction pretraining stage, we obtain one CNN acoustic feature extractor with weight  \theta_{\text{cnn}}^{(0)}  as well as one classifier with weight  \theta_{\text{cls}}^{(0)} . The pretrained feature extractor is then frozen to ensure consistency during subsequent stages.






3.2.2 Feature Recalibration



The second stage, called feature recalibration (Figure 1(b)), is central to the AnalyticKWS formulation. In this step, we also use the training data  D_{0}  (with inputs  x_{0}  and labels  y_{0} ). Unlike the last stage, we replaced the classifier with an analytic classifier to shift the network’s learning toward an analytic learning style. First, we pass the inputs through the CNN feature extractor (freezed) backbone to obtain the speech feature  \mathbf{S}_{0} .
Next, we perform an acoustic feature expansion (AFE) process by inserting an extra linear layer with weight  \theta_{\text{afe}}  to project  \mathbf{S}_{0}  into a higher-dimensional feature space, resulting in  \mathbf{S}_{0}^{\prime} . To randomly initialize the  \theta_{\text{afe}} , 
  - rev_ev_3a565450482c83df51ec4ac5 · wrk_65acbccc772b3177edf220ae · parsed_2d408f3c600b0b684f083ded [16000, 24000): we draw each element from a normal distribution and keep the  \theta_{\text{afe}}  fixed throughout training. We control the AFE by a chosen “expansion size” larger than the  \mathbf{S}_{0}  size. This AFE approach is very useful for small-footprint KWS because it converts the original feature into a richer representation without greatly increasing computational demands. The  \mathbf{S}_{0}^{\prime}  can keep more subtle distinctions in speech signals, allowing it to preserve complex patterns. Finally, we use linear regression to map the expanded feature  \mathbf{S}_{0}^{\prime}  to the label matrix  y_{0}  as:







	
 \underset{{\theta}_{\text{cls}}^{(0)}}{\text{argmin}}\left|\left|{y}_{0}-{\mathbf{S}}_{0}^{\prime}{\theta}_{\text{cls}}^{(0)}\right|\right|^{2}_{\text{F}}+\gamma\left|\left|{\theta}_{\text{cls}}^{(0)}\right|\right|_{\text{F}}^{2} 	
	
(2)	





where  ||\cdot||_{F}  indicates the Frobenius norm of matrix (Golub and Van Loan, 2013). Here we set  \gamma  as the regularization of Eq. (2) preventing overfitting. The optimal solution to Eq. (2) can be found in:




	
 \widehat{{\theta}}_{\text{cls}}^{(0)}=\left({\mathbf{S}}_{0}^{\prime}{{}^{\top}}{\mathbf{S}}_{0}^{\prime}+\gamma{I}\right)^{-1}{\mathbf{S}}_{0}^{\prime}{{}^{\top}}{y}_{0} 	
	
(3)	





where  \widehat{{\theta}}_{\text{cls}}^{(0)}  indicates the estimated analytic linear layer weight of the final classifier layer before outputting the predictions. After the feature recalibration stage, the KWS model updates the classifier weights in this analytic learning style.






3.2.3 Incremental Keyword Adaptation



With the learning process now recalibrated to analytic learning (see Eq. (3), we can incrementally adapt to new keywords using the analytic learning approach. Suppose we can access all task data  D_{0},D_{1},\dots,D_{t-1} . In this non-continual-learning case, we can extend the learning task defined in Eq. (2) to incorporate all these datasets, ensuring the model can handle multiple tasks jointly.







	
 \underset{{\theta}_{\text{cls}}^{(t-1)}}{\text{argmin}}\left|\left|\text{Y}_{0:t-1}-\underset{0:t-1}{S^{\prime}}{\theta}_{\text{cls}}^{(t-1)}\right|\right|_{\text{F}}^{2}+\gamma\left|\left|{\theta}_{\text{cls}}^{(t-1)}\right|\right|_{\text{F}}^{2} 	
	
(4)	





where  \text{Y}_{0:t-1}  is the block-diagonal matrix whose main diagonal elements are  y_{0},y_{1},\dots,y_{t-1} . And  \underset{0:t-1}{S^{\prime}}  is formed by stacking the expanded feature matrices. The solution to Eq.(4) can be written as:







	
 \widehat{{\theta}}_{\text{cls}}^{(t-1)}=\left(\sum_{i=0}^{t-1}{\mathbf{S}}_{i}^{\prime}{{}^{\top}}{\mathbf{S}}_{i}^{\prime}+\gamma{I}\right)^{-1}\underset{0:t-1}{{\mathbf{S}}^{\prime}{{}^{\top}}}\text{Y}_{0:t-1} 	
	
(5)	





where  \widehat{{\theta}}_{\text{cls}}^{(t-1)}  with a column size proportional to task number  t . The goal of AnalyticKWS is
to calculate the analytical solution that satisfies (4) at task  \tau_{t}  based on  \widehat{{\theta}}_{\text{cls}}^{(t-1)}  given  D_{t} . Specifically, we aim to obtain  \widehat{{\theta}}_{\text{cls}}^{(t)}  recursively based on  \widehat{{\theta}}_{\text{cls}}^{(t-1)} ,  \mathbf{S}_{t}^{\prime} , and label  y_{t}  that are available only at the current task. When the updated weight  \widehat{{\theta}}_{\text{cls}}^{(t)}  satisfy Eq. (4) with all previous task data, AnalyticKWS could reduce forgetting in the sense that the recursive formulation (i.e., incremental learning) gives the same answer with the joint learning. To achieve this, we introduce  \mathbb{A}_{t-1} , the acoustic feature autocorrelation matrix (AFAM) from the task  \tau_{t-1} .







	
 \mathbb{A}_{t-1}=\left(\sum_{i=0}^{t-1}\mathbf{S}_{i}^{\prime}{{}^{\top}}\mathbf{S}_{i}^{\prime}+\gamma I\right)^{-1} 	
	
(6)	





With the the weight  \widehat{\theta}_{\text{cls}}^{(t)}  could obtained by:







	
 \displaystyle\widehat{\theta}_{\text{cls}}^{(t)}=\begin{bmatrix}\widehat{\theta}_{\text{cls}}^{(t-1)}-\mathbb{A}_{t}{\mathbf{S}}_{t}^{\top}\mathbf{S}_{t}^{\prime}\widehat{\theta}_{\text{cls}}^{(t-1)}\ \ \ \mathbb{A}_{t}\mathbf{S}_{t}^{\prime}{{}^{\top}}y_{t}\end{bmatrix} 	
	
(7)	





which is identical to that obtained by (5).
To calculated the weight, the current AFAM  \mathbb{A}_{t}  can also be recursively calculated by:







	
 \Delta=\mathbb{A}_{t-1}\mathbf{S}_{t}^{\prime}{{}^{\top}}(I+\mathbf{S}_{t}^{\prime}\mathbb{A}_{t-1}\mathbf{S}_{t}^{\prime}{{}^{\top}})^{-1}\mathbf{S}_{t}^{\prime}{{}^{\top}}\mathbb{A}_{t-1} 	
	
(8)	





	
 \mathbb{A}_{t}=\mathbb{A}_{t-1}-\Delta 	
	
(9)	





For the full proof please see the appendix.




As a result, the final classifier layer weight can be updated recursively using  \widehat{\theta}_{\text{cls}}^{(t-1)} ,  \mathbf{S}_{t}^{\prime} ,  \mathbb{A}_{t}  and label  y_{t} . This means that even though the KWS model is incremental learning of incoming keywords, the classifier prediction is equal to the outcome of a joint analytic learning solution applied to all tasks.




Algorithm 1 AnalyticKWS 
 [Uncaptioned image] 


























































                    
                    
                   Feature Extraction Pretraining: with  D_{0} . Conventional supervised training for multiple epochs on the task 0.






                    
                    
                   Feature Recalbration: 



                    
                    
                   i) Obtain expanded feature matrix with AFE; 



                    
                    
                   ii) Obtain re-aligned weight  \widehat{\theta}_{\text{cls}}^{(0)}  with (3). 



                    
                    
                   iii) Save feature autocorrelation matrix  \mathbb{A}_{0} .






                    
                    
                   Incremental Keyword Adaptation:




                    
                    
                   for  t=1  to  T  (with  D_{t} ,  \widehat{\theta}_{\text{cls}}^{(t-1)}  and  \mathbb{A}_{t-1} ) do






                    
                    
                    i) Obtain and stack the feature matrix;




                    
                    
                    ii) Update  \mathbb{A}_{t}  with (8) and (9);




                    
                    
                    iii) Update weight matrix  \widehat{\theta}_{\text{cls}}^{(t)}  with (7);




                    
                    
                   end for










We summarize the computational steps of AnalyticKWS in Alg. 1. This algorithm begins with a Feature Extraction Pretraining, where the model first learns from the dataset using conventional back-propagation training. After this training, we freeze the feature extractor. Then we input the data of task 0 again for the Feature Recalibration.
We first utilize the AFE to obtain the speech feature matrix. Then based on the feature matrix, we shift the classifier into analytic learning and save the acoustic feature autocorrelation matrix. Following the recalibration stage, the algorithm moves into class incremental learning. AnalyticKWS uses the newly received utterances for the new keywords in each task, extracts its feature matrix, updates the AFAM, and finally updates the linear classifier weight. This process is repeated for each incoming task, ensuring the model adapts to new keywords while preserving knowledge from all previously learned tasks.




Table 1: Comparison of various CL methods for KWS. Finetune serves as the lower bound, and Joint training acts as the upper bound. We evaluate each method on accuracy (ACC in %) and backward transfer (BWT). “T" is the task number. Bold values indicate the best results, and underlined values denote the second-best. A dash (-) marks unavailable results. An asterisk (*) signifies that the method uses a buffer of size 500 for exemplar storage. The proposed AnalyticKWS methods are highlighted.



Metric	
Method	
GSC-v1	
GSC-v2	
SC-100	


T=6	
T=11	
T=21	
T=6	
T=11	
T=21	
T=11
  - rev_ev_58f28769e07f89108a5ccaea · wrk_65acbccc772b3177edf220ae · parsed_2d408f3c600b0b684f083ded [24000, 32000): 	
T=26	
T=51	


ACC(% \uparrow )	
Joint	
94.93	
94.76	
95.32	


Finetune	
26.84	
17.99	
9.59	
30.07	
16.82	
8.92	
15.07	
6.45	
3.30	


EWC (Kirkpatrick et al., 2017)	
72.28	
71.65	
69.66	
71.55	
68.20	
66.76	
43.90	
40.56	
35.39	


BiC* (Wu et al., 2019)	
80.22	
79.39	
79.19	
75.79	
76.52	
76.92	
-	


iCaRL* (Rebuffi et al., 2017)	
85.24	
81.14	
73.61	
84.72	
79.16	
67.35	
69.3	
46.34	
23.70	


Rwalk* (Chaudhry et al., 2018)	
87.03	
85.38	
84.55	
87.12	
87.27	
86.77	
76.93	
77.21	
76.78	


RK* (Xiao et al., 2022a)	
85.56	
83.19	
80.87	
83.49	
80.52	
78.91	
68.72	
61.62	
59.54	


DE-KWS* (Peng and Xiao, 2024)	
88.82	
85.59	
85.53	
87.78	
85.34	
82.38	
67.71	
59.78	
54.34	


AnalyticKWS-128	
88.95	
84.91	
84.58	
88.88	
88.87	
88.85	
85.77	
85.66	
85.55	


AnalyticKWS-256	
89.51	
85.83	
85.60	
89.48	
89.53	
89.50	
87.99	
87.85	
87.63	


BWT (\uparrow) 	
Joint	
-	
-	
-	


Finetune	
-0.376	
-0.249	
-0.163	
-0.362	
-0.256	
-0.166	
-0.264	
-0.144	
-0.086	


EWC (Kirkpatrick et al., 2017)	
-0.117	
-0.061	
-0.035	
-0.122	
-0.072	
-0.045	
-0.146	
-0.076	
-0.048	


BiC* (Wu et al., 2019)	
-0.084	
-0.045	
-0.025	
-0.095	
-0.053	
-0.028	
-	


iCaRL* (Rebuffi et al., 2017)	
-0.054	
-0.037	
-0.029	
-0.057	
-0.041	
-0.032	
-0.067	
-0.047	
-0.038	


Rwalk* (Chaudhry et al., 2018)	
-0.048	
-0.026	
-0.015	
-0.047	
-0.024	
-0.014	
-0.052	
-0.023	
-0.013	


RK* (Xiao et al., 2022a)	
-0.047	
-0.033	
-0.021	
-0.061	
-0.040	
-0.025	
-0.065	
-0.040	
-0.023	


DE-KWS* (Peng and Xiao, 2024)	
-0.032	
-0.026	
-0.014	
-0.037	
-0.024	
-0.015	
-0.058	
-0.030	
-0.018	


AnalyticKWS-128	
-0.034	
-0.025	
-0.013	
-0.033	
-0.016	
-0.008	
-0.021	
-0.008	
-0.004	


AnalyticKWS-256	
-0.032	
-0.024	
-0.012	
-0.030	
-0.015	
-0.007	
-0.017	
-0.007	
-0.003	












4 Experiment Setting



4.1 Dataset



Unlike previous CL studies on KWS that focus on a single dataset, we evaluate our method on three different datasets to show its robustness. First, we use the widely adopted Google Speech Commands (GSC) v1 dataset, which includes 64,727 short audio clips, each lasting one second, covering 30 distinct keywords. We also use the larger GSC v2 dataset with 105,829 audio clips. This expanded version contains the original 30 keywords plus 5 new words (“Backward", “Forward", “Follow", “Learn", and “Visual"), resulting in a richer variety of speakers and improved data diversity. Following established practices, we split each dataset into training (80%) and validation (20%) sets, with all audio sampled at 16 kHz.




In addition, we evaluate our method on the SC-100 dataset (Song et al., 2024), which consists of 313,951 keyword utterances covering 100 different keywords. The SC-100 dataset is created from the LibriSpeech corpus using the KeywordMiner tool, which identifies words and their timestamps, and a segmenter that extracts individual words from full sentences. This process results in a large, diverse dataset suitable for complex KWS tasks.




Following (Peng and Xiao, 2024; Zhuang et al., 2022), we first train the network (Task 0) on a base dataset. Then, the network learns the remaining classes over  T  tasks, with each phase containing classes disjoint from earlier tasks. For the GSC dataset, we report results for  T=6,11,21 . As an example, when  T=11 , we pre-train TC-ResNet-8 using 10 unique keywords from GSC-v1; the remaining data is divided into 20 tasks, each holding 1 new keyword. For SC-100, we extend  T  to 51, with 50 keywords for the base training phase and 50 follow-up tasks to test large-scale incremental learning. For more details please see the appendix.






4.2 Experimental Setup



We use 40-dimensional MFCC with a 160 hop length as input features and adopt the TC-ResNet-8 model as the backbone following (Peng and Xiao, 2024). TC-ResNet-8 (Choi et al., 2019) is a lightweight CNN developed for KWS on devices with limited computing. It contains three residual blocks, each composed of 1D temporal convolutional layers, batch normalization layers, and ReLU activation functions. Across these layers, the channel sizes are  \left\{16,24,32,48\right\} , including the first convolutional layer. For each task, we train the model for 50 epochs. The suffix "X" in AnalyticKWS-X refers to the dimensionality of the feature space after applying the AFE.






4.3 Metrics



We first use two metrics for performance evaluation: Average Accuracy (ACC), and Backward Transfer (BWT) (Lopez-Paz and Ranzato, 2017). ACC is the average accuracy over all completed tasks that evaluates the overall performance of CIL algorithms:  \text{ACC}=\frac{1}{T+1}{\sum}_{t=0}^{T}\text{A}_{t}  where  \text{A}_{t}  indicates the average test accuracy of the network incrementally trained at task  t  by testing it on  D_{0:t}^{\text{test}} . A higher ACC score is preferred when evaluating CL algorithms. BWT measures how learning new tasks affects previous tasks:  \text{BWT}=\frac{1}{T}\sum_{t=1}^{T}\left(\text{A}_{T}-\text{A}_{t}\right)  where  \text{A}_{T}  represents the final average accuracy after all  T  tasks are learned. A positive BWT suggests that learning new tasks improves performance on earlier tasks, while a negative BWT indicates catastrophic forgetting. We also assess efficiency using task training time (TT) and extra memory. TT is the average time required to train each epoch of all tasks. Extra memory represents the extra memory used to store replay data or model weights.



 Refer to caption 
Figure 2: Task-wise performance comparison of different methods with 500 buffer size.






5 Results and Analysis



5.1 Comparable Study for ACC&BWT



Table 1 compares various CL methods for KWS, using ACC and BWT as key metrics. In these experiments, Finetune represents the lower bound, while Joint training serves as the upper bound. The Finetune method suffers from significant forgetting and achieves low ACC with high negative BWT. EWC and BiC show some improvement, but not very significant. Other exemplar-based methods, such as iCaRL, Rwalk, and RK, maintain better ACC due to storing examples in a buffer (size = 500), but this practice adds extra memory usage. DE-KWS is also an exemplar-based baseline that achieves reasonable accuracy as the most recent baseline, yet it still does not match the best results. In contrast, AnalyticKWS-128 and AnalyticKWS-256 achieve stronger and more consistent ACC across the tasks and datasets. They exhibit minimal forgetting, as shown by their higher BWT scores, often approaching the ideal performance of Joint training. Crucially, these methods do not use exemplars, preserving data privacy and cutting down on memory needs. Overall, the results demonstrate the effectiveness of our AnalyticKWS method for continual KWS. It offers near-Joint accuracy without needing a large exemplar buffer, proving that our approach can mitigate catastrophic forgetting and maintain high performance.






5.2 Comparable Study for TT



Table 2: Average task training times TT (Second) comparison across methods. Each method is evaluated based on the average (Avg.) TT across three settings.



Method	
GSC-v1 Avg.	
GSC-v2 Avg.	
SC-100 Avg.	


Finetune	
262.08	
277.75	
433.29	


EWC	
373.54	
454.10	
827.21	


BiC	
288.67	
372.51	
-	


iCaRL	
353.04	
410.81	
453.33	


Rwalk	
385.13	
538.16	
865.59	


RK	
956.55	
1239.46	
1771.76	


DE-KWS	
270.82	
350.42	
576.85	


AnalyticKWS-128	
5.09	
5.97	
9.31	


AnalyticKWS-256	
5.49	
6.48	
10.47	






Table 2 shows that our proposed AnalyticKWS reduces TT across all datasets, allowing faster learning of new tasks. We calculate the training time per epoch as the TT. All experiments are estimated by the NVIDIA RTX 3090. Methods like EWC, Rwalk, and RK demand more computation because they track extra parameters or buffers. DE-KWS also has a lower TT than some baselines but still cannot match AnalyticKWS. In contrast, AnalyticKWS-128 and AnalyticKWS-256 reach higher efficiency without storing large numbers of examples and only require one epoch to adapt to
  - rev_ev_793187fc5aaf8d3ed18577bf · wrk_b64f306b5ac08365c370897d · parsed_ae08d457b66dc024c1e1d218 [0, 8000): 
Progressive Continual Learning for Spoken Keyword Spotting



Yizheng Huang⋆

  
Nana Hou†

  
Nancy F. Chen⋆



Abstract

    
Catastrophic forgetting is a thorny challenge when updating keyword spotting (KWS) models after deployment. To tackle such challenges, we propose a progressive continual learning strategy for small-footprint spoken keyword spotting (PCL-KWS). Specifically, the proposed PCL-KWS framework introduces a network instantiator to generate the task-specific sub-networks for remembering previously learned keywords. As a result, the PCL-KWS approach incrementally learns new keywords without forgetting prior knowledge. Besides, the proposed keyword-aware network scaling mechanism of PCL-KWS constrains the growth of model parameters while achieving high performance. Experimental results show that after learning five new tasks sequentially, our proposed PCL-KWS approach archives the new state-of-the-art performance of 92.8% average accuracy for all the tasks on Google Speech Command dataset compared with other baselines.

  



Index Terms: 
Continual learning, Incremental learning, Keyword spotting


††address: ⋆Institute for Infocomm Research, A*STAR, Singapore 

†Nanyang Technological University, Singapore

1 Introduction



Spoken keyword spotting (KWS) aims to identify specific keywords in the audio input. It serves as a primary module in many real-word applications, such as Apple Siri and Google Home. Current approaches to keyword spotting are fueled by deep learning models [1, 2, 3, 4], which are usually trained with limited keywords in compact model for lower computation and smaller footprint [3, 5]. Therefore, the performance of the KWS model trained by the source-domain data may degrade significantly when confronted with unseen keywords of the target-domain at run-time.




To alleviate such problem, prior work [6, 7, 8] utilizes few-shot fine-tuning [9] to adapt KWS models with training data from the target-domain for new scenarios. The limitations of such an approach are two-fold. First, performance on data from the source domain after adaptation could be poor, which is also known as catastrophic forgetting problem [10]. Second, the fine-tuning process usually requires a large pre-trained speech embedding model to guarantee the performance, requiring higher memory cost and is undesirable for small-footprint KWS scenarios.




Continual learning (CL) [11, 12, 13] addresses the catastrophic forgetting issue when adapting pre-trained model with target-domain data. Some efforts in continual learning have been applied to speech recognition task [14, 15].
We can categorize existing CL methods based on replay buffer (the requirement of the extra memory to store data/parameters) into two categories: regularization-based methods and replay-based methods. Regularization-based methods protects the parameters learned from previous tasks by loss regularization (e.g., EWC [16], SI [17]). Replay-based methods require a buffer to store 1) historical data as the replay exemplars (e.g., Rehearsal [18, 19], GEM [20]), or 2) model weights to isolate the parameters learned by different tasks [21, 22, 23].




In this paper, we first investigate and analyze the prior four continual learning strategies (EWC, SI, NR, GEM) for the keyword spotting task. Then, we propose a progressive continual learning strategy for small-footprint keyword spotting (PCL-KWS) to alleviate the catastrophic forgetting problem when adapting the model trained by source-domain data with the target-domain data. Specifically, the proposed PCL-KWS includes several task-specific sub-networks to memorize the knowledge of the previous keywords. Then, a keyword-aware network scaling mechanism is introduced to reduce the network parameters. As a result, the proposed PCL-KWS could preserve the high accuracy of the old tasks when learning the new tasks without increasing model parameters significantly. The experimental results show that PCL-KWS achieves state-of-the-art performance with only a few extra parameters and no buffers.






2 PCL-KWS Architecture



This section first describes four continual learning strategies, including regularization-based methods and reply-based methods. The proposed progressive continual learning for keyword spotting (PCL-KWS) are then introduced.




2.1 Continual Learning Workflow



The workflow of conducting continual learning for keyword spotting is to receive  T  landed keyword learning tasks sequentially and optimize performances on all the  T  tasks without catastrophic forgetting. For each task  \tau_{t}  with  t\leq T , we have a training dataset including pairs  (x_{t},y_{t}) , where  x_{t}  are the audio utterances following the distribution  D^{T}  and  y_{t}  are the keyword labels. We aim to minimize the total loss function  \mathcal{L}_{tot} , which sums the sub-losses  \mathcal{L}_{kws}  of all  T  tasks formulated as:




	
 \mathcal{L}_{tot}=\sum_{t=0}^{T}\mathbb{E}_{(x_{t},y_{t})\sim D^{T}}\left[\mathcal{L}_{kws}(F_{t}(x_{t};\theta^{t}),y_{t})\right] 	
	
(1)	


where  \mathcal{L}_{kws}  denotes the cross-entropy loss and  F_{t}(x_{t};\theta^{t})  is the KWS model with parameters  \theta^{t} . During training, we seek the optimal parameters  \theta^{t^{\prime}}  for all the  T  tasks. It is a challenging task since the parameters learned from the previous task  \tau_{t}  are easily overwritten after learning the new task  \tau_{t+1} , incurring catastrophic forgetting.




To robustify performance, we introduce regularization-based methods and replay-based methods for the KWS task.




2.1.1 Regularization-based Methods



The regularization-based methods protect important parameters trained on previous tasks from being overwritten by adding regular terms to the loss function  \mathcal{L}_{kws} . We introduce two commonly-used regularization terms: Elastic Weight Consolidation (EWC) [16] and Synaptic Intelligence (SI) [17], which are explored as baselines in this work.




EWC first calculates the parameter importance  \Omega_{i}^{t}  for  i^{th}  parameter of  \theta^{t}  in each task  \tau_{t} .  \Omega_{i}^{t}  acts as the importance regularization to constrain more important parameters as close to those of previous  t-1  tasks, while updating parameters of less importance with the  t^{th}  new task. The optimized loss function is formulated as:




	
 \mathcal{L}_{kws}^{\prime}=\mathcal{L}_{kws}(F_{t}(x_{t};\theta^{t}),y_{t})+\frac{\lambda}{2}\sum_{i}\Omega_{i}^{t}(\theta_{i}^{t}-\theta_{i}^{t-1})^{2}, 	
	
(2)	


where the importance coefficient  \Omega_{i}^{t}  is determined by the fisher information matrix (FIM):




	
 \Omega_{i}^{t}=\mathbb{E}_{(x_{t},y_{t})\sim D^{T}}\left[\left(\frac{\delta\mathcal{L}_{kws}}{\delta\theta_{i}^{t}}\right)^{2}\right]. 	
	
(3)	





SI is derived from EWC, which assigns the parameter importance  \Omega_{i}^{t}  in a different manner. It utilizes the gradient  \omega^{t}_{i} , calculated from the KWS loss  \mathcal{L}_{kws} , to estimate the  i^{th}  parameter importance at each training step,




	
 \Omega_{i}^{t+1}=\Omega_{i}^{t}+\frac{\omega^{t}_{i}}{\left(\theta_{i}^{t}-\theta_{i}^{t-1}\right)^{2}+\varepsilon} 	
	
(4)	


where the damping parameter  \varepsilon  is used to avoid division by zero, making the training process more stable.






2.1.2 Replay-based Methods



The replay-based methods utilize an in-memory buffer to store the historical training samples to maintain the accuracy of the previous  t-1  tasks. We adopt Naive Rehearsal (NR) [18] and Gradient Episodic Memory (GEM) [20] to demonstrate replay-based methods.




NR stores the randomly selected training samples from previous  t-1  learned task  \left\{\tau_{0},\tau_{1}...\tau_{t-1}\right\}  into replay buffer, and builds the training data  D_{t}^{\prime}  of the task  \tau_{t}  formulated as:




	
 D_{t}^{\prime}=\xi({D_{1},D_{2},...,D_{t-1})}\cup D_{t},\quad 0<\xi\leq 1 	
	
(5)	


where the  \xi\%  denotes the perce
  - rev_ev_dd630033e02269ce711f28c6 · wrk_b64f306b5ac08365c370897d · abs_7ccaf511bb7eda447e30635b [0, 912): Catastrophic forgetting is a thorny challenge when updating keyword spotting (KWS) models after deployment. To tackle such challenges, we propose a progressive continual learning strategy for small-footprint spoken keyword spotting (PCL-KWS). Specifically, the proposed PCL-KWS framework introduces a network instantiator to generate the task-specific sub-networks for remembering previously learned keywords. As a result, the PCL-KWS approach incrementally learns new keywords without forgetting prior knowledge. Besides, the keyword-aware network scaling mechanism of PCL-KWS constrains the growth of model parameters while achieving high performance. Experimental results show that after learning five new tasks sequentially, our proposed PCL-KWS approach archives the new state-of-the-art performance of 92.8% average accuracy for all the tasks on Google Speech Command dataset compared with other baselines.

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- 被拒绝证据：card_5e7e38c9b435b4dfe2e88e9c: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 3 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

- card_5e7e38c9b435b4dfe2e88e9c：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- Predicting detection filters for small footprint open-vocabulary keyword spotting：[https://arxiv.org/pdf/1912.07575](https://arxiv.org/pdf/1912.07575)
- Simultaneous Topology Estimation and Synchronization of Dynamical Networks with Time-varying Topology：[https://arxiv.org/pdf/2409.08404](https://arxiv.org/pdf/2409.08404)
- AnalyticKWS: Towards Exemplar-Free Analytic Class Incremental Learning for Small-footprint Keyword Spotting：[https://arxiv.org/pdf/2505.11817](https://arxiv.org/pdf/2505.11817)
- Progressive Continual Learning for Spoken Keyword Spotting：[https://arxiv.org/pdf/2201.12546](https://arxiv.org/pdf/2201.12546)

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

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
