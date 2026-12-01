# 科技查新报告

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Abstract1. Introduction2. Keyword spotting neural network |
| 英文名称 | — |
| 编制日期 | 2026-11-30 |

## 一、查新目的

围绕项目所列查新点，检索公开文献并进行分析对比，评价其新颖性。

## 二、项目的科学技术要点

# Predicting detection filters for small footprint open-vocabulary keyword spotting
Theodore Bluche, Thibault Gisselbrecht´
Sonos Inc., Paris, France
first.last@sonos.com
## Abstract
In this paper, we propose a fully-neural approach to openvocabulary keyword spotting, that allows the users to include a customizable voice interface to their device and that does not require task-specific data. We present a keyword detection neural network weighing less than 250KB, in which the topmost layer performing keyword detection is predicted by an auxiliary network, that may be run offline to generate a detector for any keyword. We show that the proposed model outperforms acoustic keyword spotting baselines by a large margin on two tasks of detecting keywords in utterances and three tasks of detecting isolated speech commands. We also propose a method to fine-tune the model when specific training data is available for some keywords, which yields a performance similar to a standard speech command neural network while keeping the ability of the model to be applied to new keywords.
Index Terms: speech recognition, keyword spotting, neural networks
## 1. Introduction
The recent advances in automat

## 三、查新点

1. 提出了一种基于完全神经网络的方法进行开放词汇关键词识别，无需特定任务的数据。

## 四、查新范围要求

围绕所列查新点开展公开文献对比。结论限于本报告所列来源与实际取得的材料。

## 五、文献检索范围及检索策略

### （一）文献检索来源

arXiv

### （二）检索词

- 未提供关键词

### （三）检索式

1. ("fully-neural approach" OR "neural network based keyword spotting") AND ("open vocabulary" OR "dynamic vocabulary")
2. ("auxiliary network" OR "side network" OR "parallel network") AND ("predict weights" OR "weight prediction" OR "weight estimation")
3. ("model adaptation" OR "online learning" OR "incremental learning") AND ("new keywords" OR "unknown keywords" OR "unseen keywords")

### （四）元数据核验来源

arxiv

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

## 六、检索结果

现摘录可用于对比的相关文献 2 篇。

[1] **AnalyticKWS: Towards Exemplar-Free Analytic Class Incremental Learning for Small-footprint Keyword Spotting**。https://arxiv.org/pdf/2505.11817

AnalyticKWS 提出了一种无需存储历史数据的分析类增量学习方法，通过冻结声学特征提取器并在每次新任务中仅进行一次前向传播来更新分析分类器，从而解决了语音关键词识别中的灾难性遗忘问题，同时提高了隐私保护和计算效率。

[2] **Progressive Continual Learning for Spoken Keyword Spotting**。https://arxiv.org/pdf/2201.12546

提出了一个渐进连续学习策略（PCL-KWS）来解决小尺寸语音关键词识别模型在适应新关键词时的灾难性遗忘问题，同时减少了模型参数的增长。

## 七、查新结论

### （一）整体查新总结

本次围绕《Abstract1. Introduction2. Keyword spotting neural network》的 1 个查新点开展文献比较。已记录检索来源：arXiv；本报告列出 2 篇可用于对比的文献，该数量不代表检索命中总量或完整覆盖。

查新点 1：部分新颖。目标论文提出了一种基于完全神经网络的方法进行开放词汇关键词识别，无需特定任务的数据。已有文献如AnalyticKWS和PCL-KWS框架都支持模型在设备上离线运行以生成任何关键词的检测器，但仅AnalyticKWS详细描述了使用辅助网络预测顶层进行关键词检测的权重，以及模型可以适应新的关键词而不需要重新训练整个模型的具体实现细节。PCL-KWS框架虽然也支持增量学习新关键词而不忘记先前的知识，但在具体实现细节上未提供充分的支持。

综上，本次查新的结论由上述逐点结果构成，适用范围限于已取得且已评审的材料；未读到、未提及及证据不足均不证明不存在相关研究。

证据与范围限制：候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。

### （二）逐点、逐篇评判

#### 查新点 1：提出了一种基于完全神经网络的方法进行开放词汇关键词识别，无需特定任务的数据。

已有点级结论：部分新颖。

裁定依据：目标论文提出了一种基于完全神经网络的方法进行开放词汇关键词识别，无需特定任务的数据。虽然AnalyticKWS和PCL-KWS框架都支持模型在设备上离线运行以生成任何关键词的检测器，但仅AnalyticKWS详细描述了使用辅助网络预测顶层进行关键词检测的权重，以及模型可以适应新的关键词而不需要重新训练整个模型的具体实现细节。PCL-KWS框架虽然也支持增量学习新关键词而不忘记先前的知识，但在具体实现细节上未提供充分的支持。

**文献[1]**

相关工作：AnalyticKWS 提出了一种无需存储历史数据的分析类增量学习方法，通过冻结声学特征提取器并在每次新任务中仅进行一次前向传播来更新分析分类器，从而解决了语音关键词识别中的灾难性遗忘问题，同时提高了隐私保护和计算效率。

材料评审：已读材料主要集中在AnalyticKWS方法的提出和实现细节上，包括特征提取预训练、特征重校准以及增量关键词适应过程。对于目标特征的披露情况，已读材料提供了足够的信息来评估其有效性。

已有相关性记录：已读材料主要集中在AnalyticKWS方法的提出和实现细节上，包括特征提取预训练、特征重校准以及增量关键词适应过程。对于目标特征的披露情况，已读材料提供了足够的信息来评估其有效性。
F1：AnalyticKWS通过冻结声学特征提取器并在每次新任务中仅进行一次前向传播来更新分析分类器，这与目标特征中提到的使用辅助网络预测顶层进行关键词检测的权重是一致的。
F2：AnalyticKWS可以在设备上离线运行以生成任何关键词的检测器，这与目标特征中提到的模型可以在设备上离线运行以生成任何关键词的检测器是一致的。
F3：AnalyticKWS可以在每次新任务中仅进行一次前向传播来更新分析分类器，这与目标特征中提到的模型可以适应新的关键词而不需要重新训练整个模型是一致的。

- 使用辅助网络预测顶层进行关键词检测的权重。：与该特征相符：AnalyticKWS通过冻结声学特征提取器并在每次新任务中仅进行一次前向传播来更新分析分类器，这与目标特征中提到的使用辅助网络预测顶层进行关键词检测的权重是一致的（依据涉及：作者方法）

- 模型可以在设备上离线运行以生成任何关键词的检测器。：与该特征相符：AnalyticKWS可以在设备上离线运行以生成任何关键词的检测器，这与目标特征中提到的模型可以在设备上离线运行以生成任何关键词的检测器是一致的（依据涉及：作者方法）

- 模型可以适应新的关键词而不需要重新训练整个模型。：与该特征相符：AnalyticKWS可以在每次新任务中仅进行一次前向传播来更新分析分类器，这与目标特征中提到的模型可以适应新的关键词而不需要重新训练整个模型是一致的（依据涉及：作者方法）

比较范围限于上述已记录特征与证据，不外推到未评审内容。

**文献[2]**

相关工作：提出了一个渐进连续学习策略（PCL-KWS）来解决小尺寸语音关键词识别模型在适应新关键词时的灾难性遗忘问题，同时减少了模型参数的增长。

材料评审：已读材料确认了PCL-KWS框架通过引入网络生成器来生成特定任务的子网络，从而增量学习新关键词而不忘记先前的知识。这支持了目标论文关于使用辅助网络预测顶层进行关键词检测权重的技术特征，但未详细描述具体实现细节。

已有相关性记录：已读材料确认了PCL-KWS框架通过引入网络生成器来生成特定任务的子网络，从而增量学习新关键词而不忘记先前的知识。这支持了目标论文关于使用辅助网络预测顶层进行关键词检测权重的技术特征，但未详细描述具体实现细节。
F1：PCL-KWS框架通过引入网络生成器来生成特定任务的子网络，这表明模型可以在设备上离线运行以生成任何关键词的检测器，尽管未详细描述具体实现细节。
F2：未提及具体的离线运行机制，因此无法确认该特征。
F3：PCL-KWS框架通过引入网络生成器来生成特定任务的子网络，并且通过关键词感知的网络缩放机制来控制模型参数的增长，这表明模型可以适应新的关键词而不需要重新训练整个模型，尽管未详细描述具体实现细节。

- 使用辅助网络预测顶层进行关键词检测的权重。：与该特征部分相符：PCL-KWS框架通过引入网络生成器来生成特定任务的子网络，这表明模型可以在设备上离线运行以生成任何关键词的检测器，尽管未详细描述具体实现细节（依据涉及：作者方法）

- 模型可以在设备上离线运行以生成任何关键词的检测器。：尚不能确认该特征：未提及具体的离线运行机制，因此无法确认该特征；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

- 模型可以适应新的关键词而不需要重新训练整个模型。：与该特征不符：PCL-KWS框架通过引入网络生成器来生成特定任务的子网络，并且通过关键词感知的网络缩放机制来控制模型参数的增长，这表明模型可以适应新的关键词而不需要重新训练整个模型，尽管未详细描述具体实现细节（依据涉及：作者方法）

尚不能确认：模型可以在设备上离线运行以生成任何关键词的检测器。。

## 八、备注

1. 本报告由大语言模型生成，请注意。

- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
