# 科技查新报告

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Understanding and Improving Deep Neural Network for Activity |
| 英文名称 | — |
| 编制日期 | 2026-11-30 |

## 一、查新目的

围绕项目所列查新点，检索公开文献并进行分析对比，评价其新颖性。

## 二、项目的科学技术要点

# Understanding and Improving Deep Neural Network for Activity
Recognition
Li Xue, Si Xiandong<sup>†</sup>, Nie Lanshun, Li Jiazhen, Ding Renjie, Zhan Dechen, Chu Dianhui {lixuecs@hit.edu.cn, 15776633420@163.com, rhine.nie@gmail.com }
School of Computer Science and Technology, Harbin Institute of Technology
Abstract. Activity recognition has become a popular research branch in the field of pervasive computing in recent years. A large number of experiments can be obtained that activity sensor-based data’s characteristic in activity recognition is variety, volume, and velocity. Deep learning technology, together with its various models, is one of the most effective ways of working on activity data. Nevertheless, there is no clear understanding of why it performs so well or how to make it more effective. In order to solve this problem, first, we applied convolution neural network on Human Activity Recognition Using Smart phones Data Set. Second, we realized the visualization of the sensor-based activity’s data features extracted from the neural network. Then we had in-depth analysis of the visualization of features, explored the relationship between activity and features, and analyzed

## 三、查新点

1. 提出面向传感器活动识别的CNN特征可视化与分析方法，通过逐层展示卷积网络提取的特征图，并结合活动场景分析及遮挡实验，识别各类活动对应的显著传感器特征及其与分类结果的关系。

2. 提出基于显著特征与全特征的DNN融合分类机制：分别以全部传感器数据、与难区分活动相关的特征列子集训练三个同构模型，并通过投票融合分类结果；当三个模型结果不一致时采用全特征模型的结果。

## 四、查新范围要求

围绕所列查新点开展公开文献对比。结论限于本报告所列来源与实际取得的材料。

## 五、文献检索范围及检索策略

### （一）文献检索来源

arXiv

### （二）检索词

- human activity recognition
- DNN
- feature extraction
- data feature visualization
## 1 Introduction
With the development of the Internet of Things and big data
- human activity recognition (HAR) has attracted much attention as a branch of pervasive computing. Recently
- many academic researchers have focused on work that proposes various kinds of new methods to improve recognition performance [1][2][3][4]. HAR can also be seen as a branch of pattern recognition. Moreover
- industry professionals have put significant effort into developing friendly sensors and equipment for human use. HAR is studied to solve practical problems
- improve the safety and comfort of people’s lives in their homes and in their daily common activities
- and when combined with many professional fields such as medicine [5][6]
- health [7][8]
- and sports [9][10] is an inevitable trend. Of course
- these achievements get approval.
In the field of activity recognition
- convolution neural network (CNN) as the most basic model of deep learning technology shows excellent performance. In [11]
- they propose an approach to automatically extract discriminative features for activity recognition. Specifically
- CNN-based methods can capture local dependence and a signal’s scale invariance. Chen
- Y.
- & Xue
- Y constructed a CNN model and modified the convolution kernel to adapt the characteristics of tri-axial acceleration signals [12]. Nine types of sensor information are used to synthesize a signal image for 2D image recognition in [13]. The work in [14] and [15] combines sensor data and time information into a two-dimensional matrix form
- similar to single-axis picture information
- which preserves sensor correlations and time series information. Human activity data based on sensors has high dimension characteristics and data features are difficult to extract using traditional statistical methods. CNN is suitable for extracting high dimensional data
- and the automatic extraction of data features is more suitable for the situation in which the data features of a sensor are not obvious in the activity recognition. Another reason why CNN can extract complex activity recognition data features mainly depends on three important features: local connection
- weight sharing
- and translation invariance [16]. Therefore
- this paper uses CNN to extract high-level data features.
Although CNN performs well
- it has some problems: 1) It is hard to understand the internal mechanism of neural network. How neural networks recognize activity based on sensor data? What is the relationship between sensor data and activities? What is the impact of features extracted from the neural network on classification accuracy or recognition results of activities? How to improve the classification accuracy? [17]
- [18]
- [19]
- [20]
- [21]. 2) In some datasets
- the accuracy of classifying activity applied neural networks are not high enough and there is room for improvement
- but the accuracy cannot be improved by the conventional methods such as tuning. At the same time
- in some datasets
- the classification accuracy of different activities is imbalanced[22][23][24]. Moreover
- the accuracy of classifying some activities is relatively high
- however
- the accuracy on other activities is relatively low. These activities of low-accuracy classification becomes a factor that restricts the improvement of accuracy on the whole datasets[25][26]. So how to improve the recognition accuracy of low-accuracy activities?

### （三）检索式

1. ("human activity recognition" OR "activity recognition") AND ("CNN feature visualization" OR "feature map visualization" OR "convolutional feature maps")
2. ("occlusion sensitivity" OR "occlusion analysis" OR "feature ablation") AND ("time series classification" OR "sensor data classification")
3. ("human activity recognition" OR "activity recognition") AND ("SHAP" OR "feature attribution" OR "permutation importance")
4. ("human activity recognition" OR "activity recognition") AND ("CNN-LSTM" OR "ensemble learning" OR "majority voting")
5. ("feature selection" OR "feature subset selection") AND ("sensor data" OR "time series classification")
6. ("classifier disagreement" OR "ensemble learning") AND ("human activity recognition" OR "activity recognition")

### （四）元数据核验来源

arxiv、Crossref、DataCite、DOI.org

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

## 六、检索结果

现摘录可用于对比的相关文献 11 篇。

[1] **Improving the Evaluation and Actionability of Explanation Methods for Multivariate Time Series Classification**。https://arxiv.org/pdf/2406.12507

分析多变量时间序列分类中归因方法的评估方法 InterpretTime，指出其不足并提出改进准确性与效率的思路；进一步将排名靠前的解释方法用于通道选择，展示其在减少数据规模和提升分类器准确率方面的可操作性。

[2] **Explainable Fall Detection for Elderly Monitoring via Temporally Stable SHAP in Skeleton-Based Human Activity Recognition**。https://arxiv.org/pdf/2604.13279

提出用于骨架人体活动识别中老年人跌倒检测的轻量框架，将LSTM与时间稳定化归因方法T-SHAP结合；该方法把逐帧SHAP归因视为时间信号并进行平滑，以降低归因波动、提取稳定的时间模式。

[3] **GroupSegment-SHAP: Shapley Value Explanations with Group-Segment Players for Multivariate Time Series**。https://arxiv.org/pdf/2601.06114

提出 GS-SHAP，将跨变量依赖与时间分布变化结合起来构造 group-segment 解释单元，并用 Shapley 归因量化这些单元对多变量时间序列模型预测的贡献。

[4] **WISE-HAR: A Generalizable Ensemble Deep Learning Framework for WiFi-Based Human Activity Recognition**。https://arxiv.org/pdf/2606.02974

提出面向WiFi人体活动识别的集成深度学习框架，结合五种不同CNN架构的软投票、数据增强以及跨场景和跨天线评估，以应对模型性能波动、小数据集和跨条件泛化问题。

[5] **Multilevel neural networks with dual-stage feature fusion for human activity recognition**。https://arxiv.org/pdf/2604.16577

提出并评估用于人体活动识别的双层网络架构与双阶段特征融合框架：结合第一层网络输出的后期融合，以及整合两层特征的中间融合；比较多种CNN、LSTM和卷积LSTM架构，并在两个公开基准数据集上评估。

[6] **Federated Action Recognition for Smart Worker Assistance Using FastPose**。https://arxiv.org/pdf/2508.14113

提出面向智能制造工人动作识别的联邦学习框架，使用经修改的 FastPose 处理骨架数据，并比较 LSTM 与 Transformer 时序骨干在集中式、本地训练、FedAvg 和 FedEnsemble 等范式下的表现。

[7] **RAG-HAR+: Towards Cost-Efficient LLM-Based Human Activity Recognition for Edge Deployment**。https://arxiv.org/pdf/2607.26631

提出 RAG-HAR+，一种面向边缘部署、以检索为先且降低成本的 HAR 方法：通过离线检索设计器构造数据集特定的特征组，并在推理时对检索到的邻居进行多数投票，仅将不确定样本交由基于 LLM 的歧义解析器处理。

[8] **Random Feature Pruning for Multi-Class Classification**。https://arxiv.org/pdf/2610.15101

提出 SEED-MAX 特征选择算法，将多分类任务中的特征选择表述为序贯嵌套模型选择问题，通过递归计算经验风险识别精简且有信息量的特征集，并分析正确选择特征的概率下界；还评估了结合 Fisher 检验的剪枝方法。

[9] **Scaling Time Series Classification via XAI-Driven Data Reduction**。https://arxiv.org/pdf/2607.15774

提出 drXAI，将时间序列分类器的局部归因聚合为全局特征重要性，并通过自动肘部截断启发式选择显著特征，以减少数据规模并提升分类任务的可扩展性。

[10] **EARCP: Self-Regulating Coherence-Aware Ensemble Architecture for Sequential Decision Making -- Ensemble Auto-Regule par Coherence et Performance**。https://arxiv.org/pdf/2603.14651

提出 EARCP，一种面向序列决策的集成架构，根据专家模型的个体表现与模型间一致性动态调整权重，并以在线学习机制平衡高表现模型的利用与基于共识信号的探索；文中还给出理论保证并报告其在多类序列预测任务上的评估。

[11] **Bi-cLSTM: Residual-Corrected Bidirectional LSTM for Aero-Engine RUL Estimation**。https://arxiv.org/pdf/2603.00745

提出用于航空发动机剩余使用寿命估计的双向残差校正 LSTM（Bi-cLSTM），结合双向时序建模与自适应残差校正迭代细化序列表示，并采用包含工况归一化、特征选择和指数平滑的预处理流程。

## 七、查新结论

### （一）整体查新总结

本次围绕《Understanding and Improving Deep Neural Network for Activity》的 2 个查新点开展文献比较。已记录检索来源：arXiv；本报告列出 11 篇可用于对比的文献，该数量不代表检索命中总量或完整覆盖。

查新点 1：比较证据不足，尚不能作出新颖性判断。相关文献已涉及时间序列分类中的特征解释与重要性评估：Improving the Evaluation and Actionability of Explanation Methods for Multivariate Time Series Classification研究归因方法评估及通道选择；Explainable Fall Detection for Elderly Monitoring via Temporally Stable SHAP in Skeleton-Based Human Activity Recognition以时间稳定化SHAP解释骨架动作序列；GroupSegment-SHAP: Shapley Value Explanations with Group-Segment Players for Multivariate Time Series则以跨变量、跨时间段的解释单元进行归因。它们与本查新点在解释活动或时间序列模型预测方面存在主题交集，但现有材料不足以核实其是否采用二维传感器特征图、CNN逐层特征可视化、活动场景记录分析及传感器列置零遮挡实验。故目前只能作有限比较，尚不能据此作出新颖性裁定。

查新点 2：比较证据不足，尚不能作出新颖性判断。已有研究分别涉及人体活动识别中的模型集成、特征筛选与特征融合。WISE-HAR采用不同CNN架构进行软投票；Multilevel neural networks with dual-stage feature fusion for human activity recognition研究CNN、LSTM等网络的多层特征融合；RAG-HAR+对检索到的邻居标签投票；Random Feature Pruning for Multi-Class Classification及Scaling Time Series Classification via XAI-Driven Data Reduction则分别研究特征筛选和归因驱动的数据缩减。这些工作与本查新点在集成预测或特征选择方面有局部交集，但现有材料未能核实是否披露了依据显著特征构造两个子集模型、另设全特征模型、采用指定的同构CNN-LSTM结构，并在三模型预测各异时回退至全特征模型这一完整组合。因此目前尚不能作出新颖性裁定。

综上，本次查新的结论由上述逐点结果构成，适用范围限于已取得且已评审的材料；未读到、未提及及证据不足均不证明不存在相关研究。

证据与范围限制：候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。

### （二）逐点、逐篇评判

#### 查新点 1：提出面向传感器活动识别的CNN特征可视化与分析方法，通过逐层展示卷积网络提取的特征图，并结合活动场景分析及遮挡实验，识别各类活动对应的显著传感器特征及其与分类结果的关系。

已有点级结论：比较证据不足，尚不能作出新颖性判断。

**文献[1]**

相关工作：分析多变量时间序列分类中归因方法的评估方法 InterpretTime，指出其不足并提出改进准确性与效率的思路；进一步将排名靠前的解释方法用于通道选择，展示其在减少数据规模和提升分类器准确率方面的可操作性。

材料评审：已读材料仅为摘要，确认该文研究多变量时间序列分类中的归因方法评估，并将排名靠前的解释方法用于通道选择；摘要未说明二维特征图、CNN逐层特征可视化、活动场景记录分析或将传感器数据列置零的具体遮挡机制，因此只能支持有限的主题比较，相关技术细节仍需正文核实。

已有相关性记录：已读材料仅为摘要，确认该文研究多变量时间序列分类中的归因方法评估，并将排名靠前的解释方法用于通道选择；摘要未说明二维特征图、CNN逐层特征可视化、活动场景记录分析或将传感器数据列置零的具体遮挡机制，因此只能支持有限的主题比较，相关技术细节仍需正文核实。
F1：摘要说明该文分析多变量时间序列分类的归因方法评估及解释方法排名，但未说明传感器数据构造成二维图、CNN一至五层特征图的逐层可视化或三层特征图分析，故无法确认这些机制；已读材料也不足以确认相关方法归属。
F2：摘要提到将排名靠前的解释方法用于多变量时间序列分类的通道选择，但未说明结合活动场景记录分析特征与活动关系，也未说明通过将传感器数据列置零进行遮挡验证；因此无法确认该特征的关键机制，且摘要不足以确认其归属。

- 将活动时间窗中的传感器数据构造成二维特征图，逐层可视化一层至五层CNN提取的特征，并重点分析三层CNN特征图。：尚不能确认该特征：摘要说明该文分析多变量时间序列分类的归因方法评估及解释方法排名，但未说明传感器数据构造成二维图、CNN一至五层特征图的逐层可视化或三层特征图分析，故无法确认这些机制；已读材料也不足以确认相关方法归属；未读到或未提及不能作为已证实差异。

- 结合活动场景记录分析特征与活动的关系，并通过将传感器数据列置零的遮挡实验验证各活动的显著特征列。：尚不能确认该特征：摘要提到将排名靠前的解释方法用于多变量时间序列分类的通道选择，但未说明结合活动场景记录分析特征与活动关系，也未说明通过将传感器数据列置零进行遮挡验证；因此无法确认该特征的关键机制，且摘要不足以确认其归属；未读到或未提及不能作为已证实差异。

尚不能确认：将活动时间窗中的传感器数据构造成二维特征图，逐层可视化一层至五层CNN提取的特征，并重点分析三层CNN特征图。；结合活动场景记录分析特征与活动的关系，并通过将传感器数据列置零的遮挡实验验证各活动的显著特征列。。

**文献[2]**

相关工作：提出用于骨架人体活动识别中老年人跌倒检测的轻量框架，将LSTM与时间稳定化归因方法T-SHAP结合；该方法把逐帧SHAP归因视为时间信号并进行平滑，以降低归因波动、提取稳定的时间模式。

材料评审：已读摘要确认该文提出骨架跌倒检测框架，并将逐帧 SHAP 归因作为时间信号进行平滑；还报告了归因忠实度评估及突出显示的生物力学运动模式。这些内容可用于有限比较其解释机制与评估方式，但摘要未说明传感器数据二维特征图、CNN逐层特征图分析、活动场景记录分析或传感器列置零遮挡实验的机制，相关细节仍未知。

已有相关性记录：已读摘要确认该文提出骨架跌倒检测框架，并将逐帧 SHAP 归因作为时间信号进行平滑；还报告了归因忠实度评估及突出显示的生物力学运动模式。这些内容可用于有限比较其解释机制与评估方式，但摘要未说明传感器数据二维特征图、CNN逐层特征图分析、活动场景记录分析或传感器列置零遮挡实验的机制，相关细节仍未知。
F1：摘要说明该文采用骨架序列上的 LSTM 与时间稳定化 SHAP，将逐帧归因平滑为稳定时间模式；但未说明传感器数据二维特征图或一至五层 CNN 特征图的构造与可视化，故无法确认该特征。
F2：摘要提及扰动式忠实度评估及解释所突出的运动模式，但未说明结合活动场景记录分析，也未说明将传感器数据列置零的遮挡实验；因此无法确认该特征。

- 将活动时间窗中的传感器数据构造成二维特征图，逐层可视化一层至五层CNN提取的特征，并重点分析三层CNN特征图。：尚不能确认该特征：摘要说明该文采用骨架序列上的 LSTM 与时间稳定化 SHAP，将逐帧归因平滑为稳定时间模式；但未说明传感器数据二维特征图或一至五层 CNN 特征图的构造与可视化，故无法确认该特征；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

- 结合活动场景记录分析特征与活动的关系，并通过将传感器数据列置零的遮挡实验验证各活动的显著特征列。：尚不能确认该特征：摘要提及扰动式忠实度评估及解释所突出的运动模式，但未说明结合活动场景记录分析，也未说明将传感器数据列置零的遮挡实验；因此无法确认该特征；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

尚不能确认：将活动时间窗中的传感器数据构造成二维特征图，逐层可视化一层至五层CNN提取的特征，并重点分析三层CNN特征图。；结合活动场景记录分析特征与活动的关系，并通过将传感器数据列置零的遮挡实验验证各活动的显著特征列。。

**文献[3]**

相关工作：提出 GS-SHAP，将跨变量依赖与时间分布变化结合起来构造 group-segment 解释单元，并用 Shapley 归因量化这些单元对多变量时间序列模型预测的贡献。

材料评审：已读摘要可用于有限比较：确认该文提出 GS-SHAP，以跨变量依赖和时间分布变化构造 group-segment 解释单元，并用 Shapley 归因量化其对多变量时间序列预测的贡献；摘要也提及人类活动识别评估及删除式忠实度评估。但摘要未说明逐层 CNN 特征图可视化、活动场景记录分析或将传感器数据列置零的遮挡机制，故这些具体特征仍无法据此判断。

已有相关性记录：已读摘要可用于有限比较：确认该文提出 GS-SHAP，以跨变量依赖和时间分布变化构造 group-segment 解释单元，并用 Shapley 归因量化其对多变量时间序列预测的贡献；摘要也提及人类活动识别评估及删除式忠实度评估。但摘要未说明逐层 CNN 特征图可视化、活动场景记录分析或将传感器数据列置零的遮挡机制，故这些具体特征仍无法据此判断。
F1：摘要确认该文作者提出 GS-SHAP，并以 group-segment 单元进行 Shapley 归因；但未说明二维传感器特征图或一至五层 CNN 特征的逐层可视化及三层分析，无法确认这些机制。
F2：摘要确认该文作者提出基于 group-segment 的 Shapley 归因，并报告删除式忠实度评估；但未说明活动场景记录分析或将传感器数据列置零的遮挡实验，不能据此确认该特征。

- 将活动时间窗中的传感器数据构造成二维特征图，逐层可视化一层至五层CNN提取的特征，并重点分析三层CNN特征图。：尚不能确认该特征：摘要确认该文作者提出 GS-SHAP，并以 group-segment 单元进行 Shapley 归因；但未说明二维传感器特征图或一至五层 CNN 特征的逐层可视化及三层分析，无法确认这些机制；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

- 结合活动场景记录分析特征与活动的关系，并通过将传感器数据列置零的遮挡实验验证各活动的显著特征列。：尚不能确认该特征：摘要确认该文作者提出基于 group-segment 的 Shapley 归因，并报告删除式忠实度评估；但未说明活动场景记录分析或将传感器数据列置零的遮挡实验，不能据此确认该特征；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

尚不能确认：将活动时间窗中的传感器数据构造成二维特征图，逐层可视化一层至五层CNN提取的特征，并重点分析三层CNN特征图。；结合活动场景记录分析特征与活动的关系，并通过将传感器数据列置零的遮挡实验验证各活动的显著特征列。。

#### 查新点 2：提出基于显著特征与全特征的DNN融合分类机制：分别以全部传感器数据、与难区分活动相关的特征列子集训练三个同构模型，并通过投票融合分类结果；当三个模型结果不一致时采用全特征模型的结果。

已有点级结论：比较证据不足，尚不能作出新颖性判断。

**文献[4]**

相关工作：提出面向WiFi人体活动识别的集成深度学习框架，结合五种不同CNN架构的软投票、数据增强以及跨场景和跨天线评估，以应对模型性能波动、小数据集和跨条件泛化问题。

材料评审：已读材料可用于有限比较：该文明确采用五种不同CNN架构，并以概率平均进行软投票；方法部分还说明了各模型及集成预测方式。已读内容未确认特征列子集选择、三层CNN加一层LSTM的同构结构或三模型全异时回退规则；这些未提及不能推及整篇文献。

已有相关性记录：已读材料可用于有限比较：该文明确采用五种不同CNN架构，并以概率平均进行软投票；方法部分还说明了各模型及集成预测方式。已读内容未确认特征列子集选择、三层CNN加一层LSTM的同构结构或三模型全异时回退规则；这些未提及不能推及整篇文献。
F1：已读材料说明该文使用WiFi频谱图并训练五种CNN架构，但没有确认依据可视化选取难区分活动的显著特征列、训练特征子集模型或另设全数据模型；这些机制仍无法判断。
F2：原文确认该文训练五种不同CNN架构，并对概率向量求平均后取最大概率类别；这只能确认其采用集成预测，未确认三层CNN、一层LSTM及Softmax的指定结构，也未确认三模型预测全异时回退至全特征模型的规则。

- 依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。：尚不能确认该特征：已读材料说明该文使用WiFi频谱图并训练五种CNN架构，但没有确认依据可视化选取难区分活动的显著特征列、训练特征子集模型或另设全数据模型；这些机制仍无法判断；未读到或未提及不能作为已证实差异。

- 三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。：尚不能确认该特征：原文确认该文训练五种不同CNN架构，并对概率向量求平均后取最大概率类别；这只能确认其采用集成预测，未确认三层CNN、一层LSTM及Softmax的指定结构，也未确认三模型预测全异时回退至全特征模型的规则；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

尚不能确认：依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。；三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。。

**文献[5]**

相关工作：提出并评估用于人体活动识别的双层网络架构与双阶段特征融合框架：结合第一层网络输出的后期融合，以及整合两层特征的中间融合；比较多种CNN、LSTM和卷积LSTM架构，并在两个公开基准数据集上评估。

材料评审：已读摘要及正文片段可确认该文研究人体活动识别中的双层网络与后期/中间特征融合，描述了传感器数据处理、网络架构组合及实验比较；正文还提及UCI-HAR特征向量和CNN、LSTM、CLSTM等设置。已读材料未确认按可视化结果选择难区分活动的显著特征列、训练三个同构模型，也未确认三模型投票及全特征模型的分歧回退规则；因此只能用于比较融合框架和网络类别，不能据此判断这些具体机制在全文中是否存在。

已有相关性记录：已读摘要及正文片段可确认该文研究人体活动识别中的双层网络与后期/中间特征融合，描述了传感器数据处理、网络架构组合及实验比较；正文还提及UCI-HAR特征向量和CNN、LSTM、CLSTM等设置。已读材料未确认按可视化结果选择难区分活动的显著特征列、训练三个同构模型，也未确认三模型投票及全特征模型的分歧回退规则；因此只能用于比较融合框架和网络类别，不能据此判断这些具体机制在全文中是否存在。
F1：已读正文说明该文融合加速度计与陀螺仪网络输出，并评估UCI-HAR的常用特征向量；这些内容未确认依据可视化选取与难区分活动相关的显著特征列，也未确认两个特征子集模型及全数据模型的构造，故该特征关系仍无法判断。
F2：已读材料描述双层网络、CNN/LSTM/CLSTM架构及特征融合，但未确认三个模型均为三层CNN、一层LSTM与Softmax结构，也未确认测试时投票或全异时采用全特征模型结果；这些关键机制仍无法判断。

- 依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。：尚不能确认该特征：已读正文说明该文融合加速度计与陀螺仪网络输出，并评估UCI-HAR的常用特征向量；这些内容未确认依据可视化选取与难区分活动相关的显著特征列，也未确认两个特征子集模型及全数据模型的构造，故该特征关系仍无法判断；未读到或未提及不能作为已证实差异。

- 三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。：尚不能确认该特征：已读材料描述双层网络、CNN/LSTM/CLSTM架构及特征融合，但未确认三个模型均为三层CNN、一层LSTM与Softmax结构，也未确认测试时投票或全异时采用全特征模型结果；这些关键机制仍无法判断；未读到或未提及不能作为已证实差异。

尚不能确认：依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。；三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。。

**文献[6]**

相关工作：提出面向智能制造工人动作识别的联邦学习框架，使用经修改的 FastPose 处理骨架数据，并比较 LSTM 与 Transformer 时序骨干在集中式、本地训练、FedAvg 和 FedEnsemble 等范式下的表现。

材料评审：已读材料包括摘要及方法、实验和结果部分，可用于有限比较：该文明确描述骨架姿态动作识别、LSTM与Transformer模型，以及FedAvg和FedEnsemble训练范式；模型结构、数据划分和评估方式也有具体说明。已读内容未确认显著特征列筛选、针对难区分活动构造特征子集模型、三模型预测投票或全特征模型冲突回退机制；其模型与训练范式的描述不能据此推断这些机制不存在。

已有相关性记录：已读材料包括摘要及方法、实验和结果部分，可用于有限比较：该文明确描述骨架姿态动作识别、LSTM与Transformer模型，以及FedAvg和FedEnsemble训练范式；模型结构、数据划分和评估方式也有具体说明。已读内容未确认显著特征列筛选、针对难区分活动构造特征子集模型、三模型预测投票或全特征模型冲突回退机制；其模型与训练范式的描述不能据此推断这些机制不存在。
F1：已读方法与实验部分说明使用骨架关键点序列，并比较集中式、客户端本地、FedAvg及FedEnsemble训练；未说明依据可视化筛选显著特征列或构造与难区分活动相关的特征子集模型，因此无法确认该特征。
F2：已读模型架构部分描述两层LSTM及四层Transformer编码器，实验部分描述FedAvg聚合和FedEnsemble设置；未确认三层CNN加一层LSTM的三模型结构，也未描述三模型预测投票或全异时回退至全特征模型，故不足以判断该特征。

- 依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。：尚不能确认该特征：已读方法与实验部分说明使用骨架关键点序列，并比较集中式、客户端本地、FedAvg及FedEnsemble训练；未说明依据可视化筛选显著特征列或构造与难区分活动相关的特征子集模型，因此无法确认该特征；未读到或未提及不能作为已证实差异。

- 三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。：尚不能确认该特征：已读模型架构部分描述两层LSTM及四层Transformer编码器，实验部分描述FedAvg聚合和FedEnsemble设置；未确认三层CNN加一层LSTM的三模型结构，也未描述三模型预测投票或全异时回退至全特征模型，故不足以判断该特征；未读到或未提及不能作为已证实差异。

尚不能确认：依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。；三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。。

**文献[7]**

相关工作：提出 RAG-HAR+，一种面向边缘部署、以检索为先且降低成本的 HAR 方法：通过离线检索设计器构造数据集特定的特征组，并在推理时对检索到的邻居进行多数投票，仅将不确定样本交由基于 LLM 的歧义解析器处理。

材料评审：已读材料可用于有限比较：RAG-HAR+明确描述了离线选择数据集特定特征组、将传感器窗口表示为多个检索向量，并在推理时对检索邻居标签投票；若最高票并列，则交由歧义解析器处理。材料未确认其采用多个深度分类模型，也未描述目标特征所述的CNN-LSTM结构或全特征模型回退规则。

已有相关性记录：已读材料可用于有限比较：RAG-HAR+明确描述了离线选择数据集特定特征组、将传感器窗口表示为多个检索向量，并在推理时对检索邻居标签投票；若最高票并列，则交由歧义解析器处理。材料未确认其采用多个深度分类模型，也未描述目标特征所述的CNN-LSTM结构或全特征模型回退规则。
F1：原文确认作者以数据集上下文、候选特征池及检索反馈迭代设计特征组，并要求关注表现较弱或易混淆的活动；但这些特征组用于多向量检索，而非据可视化分析构造两个特征子集分类模型并另设全特征模型，后者机制未获确认。
F2：原文描述的是对检索邻居标签进行多数投票，最高票并列时转交歧义解析器；未读材料未确认三个CNN-LSTM模型、模型预测投票或全特征模型回退规则，因此不足以判断该特征。

- 依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。：尚不能确认该特征：原文确认作者以数据集上下文、候选特征池及检索反馈迭代设计特征组，并要求关注表现较弱或易混淆的活动；但这些特征组用于多向量检索，而非据可视化分析构造两个特征子集分类模型并另设全特征模型，后者机制未获确认；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

- 三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。：尚不能确认该特征：原文描述的是对检索邻居标签进行多数投票，最高票并列时转交歧义解析器；未读材料未确认三个CNN-LSTM模型、模型预测投票或全特征模型回退规则，因此不足以判断该特征；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

尚不能确认：依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。；三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。。

**文献[8]**

相关工作：提出 SEED-MAX 特征选择算法，将多分类任务中的特征选择表述为序贯嵌套模型选择问题，通过递归计算经验风险识别精简且有信息量的特征集，并分析正确选择特征的概率下界；还评估了结合 Fisher 检验的剪枝方法。

材料评审：已读摘要及正文片段确认该文提出针对 W-RKS 随机特征的监督式特征筛选：按训练回归权重排序特征，并通过序贯嵌套模型及经验风险变化选择保留特征；还介绍 Fisher 检验后处理。材料可用于比较一般特征筛选机制，但未确认按可视化分析针对难区分活动选取特征列、训练两个子集模型并另设全特征模型。已读内容也未确认三层 CNN、一层 LSTM、Softmax、多模型投票或全异时的回退规则；这些机制在当前片段中仍未知，不能据此推断整篇文献没有披露。

已有相关性记录：已读摘要及正文片段确认该文提出针对 W-RKS 随机特征的监督式特征筛选：按训练回归权重排序特征，并通过序贯嵌套模型及经验风险变化选择保留特征；还介绍 Fisher 检验后处理。材料可用于比较一般特征筛选机制，但未确认按可视化分析针对难区分活动选取特征列、训练两个子集模型并另设全特征模型。已读内容也未确认三层 CNN、一层 LSTM、Softmax、多模型投票或全异时的回退规则；这些机制在当前片段中仍未知，不能据此推断整篇文献没有披露。
F1：正文说明作者以回归权重排序随机生成特征，并在序贯嵌套模型中依据经验风险变化筛选特征；这确认的是一般随机特征剪枝机制，未确认可视化分析、难区分活动关联特征列、两个特征子集模型及全数据模型的必要条件，因此不足以判断该特征。
F2：已读正文片段讨论 W-RKS 特征筛选、经验风险及 SEED-MAX 算法，但没有展示分类网络结构或多模型预测融合规则；三层 CNN、一层 LSTM、Softmax、投票及全异时回退机制均无法从这些片段确认，故不足以判断。

- 依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。：尚不能确认该特征：正文说明作者以回归权重排序随机生成特征，并在序贯嵌套模型中依据经验风险变化筛选特征；这确认的是一般随机特征剪枝机制，未确认可视化分析、难区分活动关联特征列、两个特征子集模型及全数据模型的必要条件，因此不足以判断该特征；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

- 三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。：尚不能确认该特征：已读正文片段讨论 W-RKS 特征筛选、经验风险及 SEED-MAX 算法，但没有展示分类网络结构或多模型预测融合规则；三层 CNN、一层 LSTM、Softmax、投票及全异时回退机制均无法从这些片段确认，故不足以判断；未读到或未提及不能作为已证实差异。

尚不能确认：依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。；三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。。

**文献[9]**

相关工作：提出 drXAI，将时间序列分类器的局部归因聚合为全局特征重要性，并通过自动肘部截断启发式选择显著特征，以减少数据规模并提升分类任务的可扩展性。

材料评审：已读摘要及正文片段确认该文提出以XAI归因聚合特征重要性、通过elbow-cut选择特征，并在缩减数据上评估若干分类器；正文还提及ConvTran、InceptionTime等分类器及其结构。现有材料可用于比较特征选择和分类器评估的一般机制，但未确认按难区分活动或可视化分析选取特征、训练两个特征子集模型并另设全特征模型，也未确认三模型投票及全特征模型回退规则。

已有相关性记录：已读摘要及正文片段确认该文提出以XAI归因聚合特征重要性、通过elbow-cut选择特征，并在缩减数据上评估若干分类器；正文还提及ConvTran、InceptionTime等分类器及其结构。现有材料可用于比较特征选择和分类器评估的一般机制，但未确认按难区分活动或可视化分析选取特征、训练两个特征子集模型并另设全特征模型，也未确认三模型投票及全特征模型回退规则。
F1：正文确认该文以归因分数排序并用elbow-cut选取特征，且在缩减数据上训练分类器；但已读内容未确认依据可视化或难区分活动选取特征，也未确认两个特征子集模型与全特征模型并设，故不足以判断该特征。
F2：正文列举并描述了若干分类器及在缩减数据上的评估流程，但未确认三个同构的三层CNN、一层LSTM与Softmax模型，也未确认预测投票或全特征模型回退规则，故不足以判断该特征。

- 依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。：尚不能确认该特征：正文确认该文以归因分数排序并用elbow-cut选取特征，且在缩减数据上训练分类器；但已读内容未确认依据可视化或难区分活动选取特征，也未确认两个特征子集模型与全特征模型并设，故不足以判断该特征；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

- 三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。：尚不能确认该特征：正文列举并描述了若干分类器及在缩减数据上的评估流程，但未确认三个同构的三层CNN、一层LSTM与Softmax模型，也未确认预测投票或全特征模型回退规则，故不足以判断该特征；未读到或未提及不能作为已证实差异。（依据涉及：作者方法）

尚不能确认：依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。；三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。。

**文献[10]**

相关工作：提出 EARCP，一种面向序列决策的集成架构，根据专家模型的个体表现与模型间一致性动态调整权重，并以在线学习机制平衡高表现模型的利用与基于共识信号的探索；文中还给出理论保证并报告其在多类序列预测任务上的评估。

材料评审：已读摘要可用于有限比较：确认 EARCP 是面向序列预测的集成架构，依据异构专家的个体表现与模型间一致性在线动态调整权重，并报告包括活动识别在内的评估。摘要未说明特征列子集的构造、模型具体网络结构、投票规则或三者预测全异时的回退机制；这些细节仍无法判断。

已有相关性记录：已读摘要可用于有限比较：确认 EARCP 是面向序列预测的集成架构，依据异构专家的个体表现与模型间一致性在线动态调整权重，并报告包括活动识别在内的评估。摘要未说明特征列子集的构造、模型具体网络结构、投票规则或三者预测全异时的回退机制；这些细节仍无法判断。
F1：摘要确认该架构按专家表现与模型间一致性动态调整权重，但未提及可视化选取显著特征列、两个特征子集模型或全数据模型，故这些机制及其条件无法确认；材料也不足以确认相关方法归属。
F2：摘要仅说明对异构专家进行在线动态加权，未说明三层CNN、一层LSTM与Softmax结构、三模型投票或全异时采用全特征模型结果；这些具体机制无法判断，且摘要不足以确认其归属。

- 依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。：尚不能确认该特征：摘要确认该架构按专家表现与模型间一致性动态调整权重，但未提及可视化选取显著特征列、两个特征子集模型或全数据模型，故这些机制及其条件无法确认；材料也不足以确认相关方法归属；未读到或未提及不能作为已证实差异。

- 三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。：尚不能确认该特征：摘要仅说明对异构专家进行在线动态加权，未说明三层CNN、一层LSTM与Softmax结构、三模型投票或全异时采用全特征模型结果；这些具体机制无法判断，且摘要不足以确认其归属；未读到或未提及不能作为已证实差异。

尚不能确认：依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。；三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。。

**文献[11]**

相关工作：提出用于航空发动机剩余使用寿命估计的双向残差校正 LSTM（Bi-cLSTM），结合双向时序建模与自适应残差校正迭代细化序列表示，并采用包含工况归一化、特征选择和指数平滑的预处理流程。

材料评审：已读摘要确认该文提出用于航空发动机剩余寿命估计的 Bi-cLSTM，并提及工况归一化、特征选择和指数平滑；这些内容可用于有限比较其任务与预处理概况。摘要未说明特征选择的具体依据、是否构造多个特征子集模型，也未说明分类网络结构或投票规则，因此相关机制仍无法由已读材料判断。

已有相关性记录：已读摘要确认该文提出用于航空发动机剩余寿命估计的 Bi-cLSTM，并提及工况归一化、特征选择和指数平滑；这些内容可用于有限比较其任务与预处理概况。摘要未说明特征选择的具体依据、是否构造多个特征子集模型，也未说明分类网络结构或投票规则，因此相关机制仍无法由已读材料判断。
F1：摘要仅提及预处理流程包含特征选择，未说明其是否依据可视化分析选取与难区分活动相关的特征列，也未说明是否训练两个特征子集模型及一个全数据模型，故不足以确认该特征的机制。
F2：摘要描述 Bi-cLSTM 的双向时序建模与残差校正，但未说明三层 CNN、一层 LSTM、Softmax 分类结构或多模型投票及全异时的处理规则，故无法判断该特征；已读材料也不足以确认这些方法的归属。

- 依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。：尚不能确认该特征：摘要仅提及预处理流程包含特征选择，未说明其是否依据可视化分析选取与难区分活动相关的特征列，也未说明是否训练两个特征子集模型及一个全数据模型，故不足以确认该特征的机制；未读到或未提及不能作为已证实差异。

- 三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。：尚不能确认该特征：摘要描述 Bi-cLSTM 的双向时序建模与残差校正，但未说明三层 CNN、一层 LSTM、Softmax 分类结构或多模型投票及全异时的处理规则，故无法判断该特征；已读材料也不足以确认这些方法的归属；未读到或未提及不能作为已证实差异。

尚不能确认：依据可视化分析选取与难区分活动相关的显著特征列，构造两个特征子集模型，并另设一个使用全部数据的模型。；三个模型均采用三层CNN、一层LSTM及Softmax分类结构；测试时对三个模型的分类结果投票，若三者结果均不同则输出全特征模型的结果。。

## 八、备注

1. 本报告由大语言模型生成，请注意。

- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
