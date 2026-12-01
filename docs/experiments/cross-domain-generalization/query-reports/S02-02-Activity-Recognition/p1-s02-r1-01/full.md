# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Understanding and Improving Deep Neural Network for Activity |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T05:31:08+00:00 |
| 材料所属时间 | 2026-11-30T05:17:30+00:00 至 2026-11-30T05:31:08+00:00 |
| 查新范围 | human activity recognition、DNN、feature extraction、data feature visualization
## 1 Introduction
With the development of the Internet of Things and big data、human activity recognition (HAR) has attracted much attention as a branch of pervasive computing. Recently、many academic researchers have focused on work that proposes various kinds of new methods to improve recognition performance [1][2][3][4]. HAR can also be seen as a branch of pattern recognition. Moreover、industry professionals have put significant effort into developing friendly sensors and equipment for human use. HAR is studied to solve practical problems、improve the safety and comfort of people’s lives in their homes and in their daily common activities、and when combined with many professional fields such as medicine [5][6]、health [7][8]、and sports [9][10] is an inevitable trend. Of course、these achievements get approval.
In the field of activity recognition、convolution neural network (CNN) as the most basic model of deep learning technology shows excellent performance. In [11]、they propose an approach to automatically extract discriminative features for activity recognition. Specifically、CNN-based methods can capture local dependence and a signal’s scale invariance. Chen、Y.、& Xue、Y constructed a CNN model and modified the convolution kernel to adapt the characteristics of tri-axial acceleration signals [12]. Nine types of sensor information are used to synthesize a signal image for 2D image recognition in [13]. The work in [14] and [15] combines sensor data and time information into a two-dimensional matrix form、similar to single-axis picture information、which preserves sensor correlations and time series information. Human activity data based on sensors has high dimension characteristics and data features are difficult to extract using traditional statistical methods. CNN is suitable for extracting high dimensional data、and the automatic extraction of data features is more suitable for the situation in which the data features of a sensor are not obvious in the activity recognition. Another reason why CNN can extract complex activity recognition data features mainly depends on three important features: local connection、weight sharing、and translation invariance [16]. Therefore、this paper uses CNN to extract high-level data features.
Although CNN performs well、it has some problems: 1) It is hard to understand the internal mechanism of neural network. How neural networks recognize activity based on sensor data? What is the relationship between sensor data and activities? What is the impact of features extracted from the neural network on classification accuracy or recognition results of activities? How to improve the classification accuracy? [17]、[18]、[19]、[20]、[21]. 2) In some datasets、the accuracy of classifying activity applied neural networks are not high enough and there is room for improvement、but the accuracy cannot be improved by the conventional methods such as tuning. At the same time、in some datasets、the classification accuracy of different activities is imbalanced[22][23][24]. Moreover、the accuracy of classifying some activities is relatively high、however、the accuracy on other activities is relatively low. These activities of low-accuracy classification becomes a factor that restricts the improvement of accuracy on the whole datasets[25][26]. So how to improve the recognition accuracy of low-accuracy activities? |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# Understanding and Improving Deep Neural Network for Activity
Recognition
Li Xue, Si Xiandong<sup>†</sup>, Nie Lanshun, Li Jiazhen, Ding Renjie, Zhan Dechen, Chu Dianhui {lixuecs@hit.edu.cn, 15776633420@163.com, rhine.nie@gmail.com }
School of Computer Science and Technology, Harbin Institute of Technology
Abstract. Activity recognition has become a popular research branch in the field of pervasive computing in recent years. A large number of experiments can be obtained that activity sensor-based data’s characteristic in activity recognition is variety, volume, and velocity. Deep learning technology, together with its various models, is one of the most effective ways of working on activity data. Nevertheless, there is no clear understanding of why it performs so well or how to make it more effective. In order to solve this problem, first, we applied convolution neural network on Human Activity Recognition Using Smart phones Data Set. Second, we realized the visualization of the sensor-based activity’s data features extracted from the neural network. Then we had in-depth analysis of the visualization of features, explored the relationship between activity and features, and analyzed

---

## 二、项目科学技术要点

- 提出面向传感器活动识别的CNN特征可视化与分析方法，通过逐层展示卷积网络提取的特征图，并结合活动场景分析及遮挡实验，识别各类活动对应的显著传感器特征及其与分类结果的关系。
- 提出基于显著特征与全特征的DNN融合分类机制：分别以全部传感器数据、与难区分活动相关的特征列子集训练三个同构模型，并通过投票融合分类结果；当三个模型结果不一致时采用全特征模型的结果。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s02-r1-01 |
| 输入来源 | mineru |
| 页数 | 10 |
| 参考文献数量 | 29 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出面向传感器活动识别的CNN特征可视化与分析方法，通过逐层展示卷积网络提取的特征图，并结合活动场景分析及遮挡实验，识别各类活动对应的显著传感器特征及其与分类结果的关系。 | A CNN feature visualization and analysis method for sensor-based activity recognition identifies activity-specific salient sensor features and their relationship to classification results through layer-wise feature maps, activity-context analysis, and occlusion experiments. |
| NP-2 | 提出基于显著特征与全特征的DNN融合分类机制：分别以全部传感器数据、与难区分活动相关的特征列子集训练三个同构模型，并通过投票融合分类结果；当三个模型结果不一致时采用全特征模型的结果。 | A DNN fusion classification mechanism trains three structurally identical models on all sensor data and subsets of salient feature columns associated with difficult-to-distinguish activities, then fuses their predictions by voting and uses the all-feature model's prediction when all three disagree. |

最终落盘查新点：2 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

---

## 四、查新范围要求

检索范围围绕各查新点的中英文表述及技术特征展开。

---

## 五、文献检索范围及检索策略

### 5.1 文献检索来源

- arXiv

### 5.2 检索词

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

### 5.3 检索式

- **NP-1**
  - `(all:"human activity recognition" OR all:"activity recognition") AND (all:"CNN feature visualization" OR all:"feature map visualization" OR all:"convolutional feature maps")`（arxiv；零命中）
  - `(all:"occlusion sensitivity" OR all:"occlusion analysis" OR all:"feature ablation") AND (all:"time series classification" OR all:"sensor data classification")`（arxiv；有命中）
  - `(all:"human activity recognition" OR all:"activity recognition") AND (all:"SHAP" OR all:"feature attribution" OR all:"permutation importance")`（arxiv；部分成功）
- **NP-2**
  - `(all:"human activity recognition" OR all:"activity recognition") AND (all:"CNN-LSTM" OR all:"ensemble learning" OR all:"majority voting")`（arxiv；部分成功）
  - `(all:"feature selection" OR all:"feature subset selection") AND (all:"sensor data" OR all:"time series classification")`（arxiv；部分成功）
  - `(all:"classifier disagreement" OR all:"ensemble learning") AND (all:"human activity recognition" OR all:"activity recognition")`（arxiv；部分成功）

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

记录 1 轮检索计划，生成 14 张原始证据卡；Validator 通过 11 张，报告采用 11 张，拒绝 3 张。

### 6.2 相关文献

### card_7a00e49d395d8d8d26caed6d · Improving the Evaluation and Actionability of Explanation Methods for Multivariate Time Series Classification

- 查新点：NP-1
- 主要贡献：分析多变量时间序列分类中归因方法的评估方法 InterpretTime，指出其不足并提出改进准确性与效率的思路；进一步将排名靠前的解释方法用于通道选择，展示其在减少数据规模和提升分类器准确率方面的可操作性。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - Improving the Evaluation and Actionability of Explanation Methods for Multivariate Time Series Classification：https://arxiv.org/pdf/2406.12507
    - 引文：Explanation for Multivariate Time Series Classification (MTSC) is an important topic that is under explored. There are very few quantitative evaluation methodologies and even fewer examples of actionable explanation, where the explanation methods are shown to objectively improve specific computational tasks on time series data. In this paper we focus on analyzing InterpretTime, a recent evaluation methodology for attribution methods applied to MTSC. We showcase some significant weaknesses of the original methodology and propose ideas to improve both its accuracy and efficiency. Unlike related work, we go beyond evaluation and also showcase the actionability of the produced explainer ranking, by using the best attribution methods for the task of channel selection in MTSC. We find that
    - 位置：artifact abs_96c8614761fc5c61b67596ae chars:0-794
  - Improving the Evaluation and Actionability of Explanation Methods for Multivariate Time Series Classification：https://arxiv.org/pdf/2406.12507
    - 引文：perturbation-based methods such as SHAP and Feature Ablation work well across a set of datasets, classifiers and tasks and outperform gradient-based methods. We apply the best ranked explainers to channel selection for MTSC and show significant data size reduction and improved classifier accuracy.
    - 位置：artifact abs_96c8614761fc5c61b67596ae chars:795-1093

### card_16739d4ccf06236da2587f24 · Explainable Fall Detection for Elderly Monitoring via Temporally Stable SHAP in Skeleton-Based Human Activity Recognition

- 查新点：NP-1
- 主要贡献：提出用于骨架人体活动识别中老年人跌倒检测的轻量框架，将LSTM与时间稳定化归因方法T-SHAP结合；该方法把逐帧SHAP归因视为时间信号并进行平滑，以降低归因波动、提取稳定的时间模式。
- 相关性：0.87
- 置信度：0.97
- 来源：
  - Explainable Fall Detection for Elderly Monitoring via Temporally Stable SHAP in Skeleton-Based Human Activity Recognition：https://arxiv.org/pdf/2604.13279
    - 引文：Reliable fall detection in elderly care requires monitoring systems that are not only accurate but also capable of producing stable, interpretable explanations of motion dynamics, a requirement that existing post hoc explainability methods rarely satisfy when applied to sequential biosignals. This study introduces a lightweight framework for skeleton-based fall detection that combines a Long Short-Term Memory (LSTM) model with a temporally stabilized attribution mechanism. We propose Temporal SHAP (T-SHAP), which treats frame-wise SHAP attributions as a temporal signal and applies a linear smoothing operator to reduce high-frequency variance. From a signal processing perspective, this operation is analogous to low-pass filtering, enabling the extraction of consistent temporal patterns
    - 位置：artifact abs_d24f15e12192bc01925dde0b chars:0-795
  - Explainable Fall Detection for Elderly Monitoring via Temporally Stable SHAP in Skeleton-Based Human Activity Recognition：https://arxiv.org/pdf/2604.13279
    - 引文：while preserving the theoretical properties of Shapley-based attributions. Experiments conducted on the NTU RGB+D dataset demonstrate that the proposed approach achieves 94.3% classification accuracy with an end-to-end latency below 25 ms, supporting real-time applicability. Quantitative evaluation using perturbation-based faithfulness metrics shows that T-SHAP improves attribution reliability compared to standard SHAP (AUP: 0.91 vs. 0.89) and Grad-CAM (0.82), while also reducing temporal variance in the attribution signals. The resulting explanations highlight biomechanically relevant motion patterns, such as lower-limb instability and changes in trunk posture, which are consistent with known characteristics of fall events. The resulting framework is computationally lightweight, requires
    - 位置：artifact abs_d24f15e12192bc01925dde0b chars:796-1595

### card_012f12ed6dc13ebd0b546309 · GroupSegment-SHAP: Shapley Value Explanations with Group-Segment Players for Multivariate Time Series

- 查新点：NP-1
- 主要贡献：提出 GS-SHAP，将跨变量依赖与时间分布变化结合起来构造 group-segment 解释单元，并用 Shapley 归因量化这些单元对多变量时间序列模型预测的贡献。
- 相关性：0.88
- 置信度：0.98
- 来源：
  - GroupSegment-SHAP: Shapley Value Explanations with Group-Segment Players for Multivariate Time Series：https://arxiv.org/pdf/2601.06114
    - 引文：Multivariate time-series models achieve strong predictive performance in healthcare, industry, energy, and finance, but how they combine cross-variable interactions with temporal dynamics remains unclear. SHapley Additive exPlanations (SHAP) are widely used for interpretation. However, existing time-series variants typically treat the feature and time axes independently, fragmenting structural signals formed jointly by multiple variables over specific intervals. We propose GroupSegment SHAP (GS-SHAP), which constructs explanatory units as group-segment players based on cross-variable dependence and distribution shifts over time, and then quantifies each unit's contribution via Shapley attribution. We evaluate GS-SHAP across four real-world domains: human activity recognition, power-system
    - 位置：artifact abs_f577663d14d0558e7f4dc4eb chars:0-799
  - GroupSegment-SHAP: Shapley Value Explanations with Group-Segment Players for Multivariate Time Series：https://arxiv.org/pdf/2601.06114
    - 引文：forecasting, medical signal analysis, and financial time series, and compare it with KernelSHAP, TimeSHAP, SequenceSHAP, WindowSHAP, and TSHAP. GS-SHAP improves deletion-based faithfulness (DeltaAUC) by about 1.7x on average over time-series SHAP baselines, while reducing wall-clock runtime by about 40 percent on average under matched perturbation budgets. A financial case study shows that GS-SHAP identifies interpretable multivariate-temporal interactions among key market variables during high-volatility regimes.
    - 位置：artifact abs_f577663d14d0558e7f4dc4eb chars:800-1319

### card_2cb936a423ba20262263923a · WISE-HAR: A Generalizable Ensemble Deep Learning Framework for WiFi-Based Human Activity Recognition

- 查新点：NP-2
- 主要贡献：提出面向WiFi人体活动识别的集成深度学习框架，结合五种不同CNN架构的软投票、数据增强以及跨场景和跨天线评估，以应对模型性能波动、小数据集和跨条件泛化问题。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - WISE-HAR: A Generalizable Ensemble Deep Learning Framework for WiFi-Based Human Activity Recognition：https://arxiv.org/pdf/2606.02974
    - 引文：Improvement 1 - Ensemble Methods to Reduce Variance: Instead of relying on a single model, we train five different CNN architectures with complementary strengths. We combine their predictions through soft voting (averaging probability scores). This ensemble approach reduces variance because different models make different errors. When one model misclassifies, other models often classify correctly, leading to more robust and reliable predictions.
    - 位置：artifact parsed_cfc403f804314e254b50012f chars:9107-9556
  - WISE-HAR: A Generalizable Ensemble Deep Learning Framework for WiFi-Based Human Activity Recognition：https://arxiv.org/pdf/2606.02974
    - 引文：Improvement 2 - Data Augmentation to Address Small Dataset Size: We apply aggressive data augmentation techniques that generate realistic variations of existing training samples. These include time-warping (simulating different walking speeds by rotating and shifting spectrograms), frequency masking (simulating signal interference by shifting frequency content), and noise addition (simulating real-world environmental noise, interference from other devices, and hardware imperfections). Each original image generates 5-10 augmented versions, effectively increasing the training dataset from approximately 400 samples to 2000-4000 samples.
    - 位置：artifact parsed_cfc403f804314e254b50012f chars:9566-10207
  - WISE-HAR: A Generalizable Ensemble Deep Learning Framework for WiFi-Based Human Activity Recognition：https://arxiv.org/pdf/2606.02974
    - 引文：Improvement 3 - Cross-Scenario Evaluation to Test Generalization: We systematically evaluate our models under three different test conditions: (a) same scenario (LOS→LOS) to establish baseline performance, (b) cross-scenario (LOS→NLOS) to test generalization across different environmental conditions, and (c) cross-antenna (Biquad→PIFA) to test generalization across different hardware configurations. This comprehensive evaluation provides realistic performance estimates for real-world deployment.
    - 位置：artifact parsed_cfc403f804314e254b50012f chars:10217-10717

### card_a8f4b5922bb340663901c949 · Multilevel neural networks with dual-stage feature fusion for human activity recognition

- 查新点：NP-2
- 主要贡献：提出并评估用于人体活动识别的双层网络架构与双阶段特征融合框架：结合第一层网络输出的后期融合，以及整合两层特征的中间融合；比较多种CNN、LSTM和卷积LSTM架构，并在两个公开基准数据集上评估。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - Multilevel neural networks with dual-stage feature fusion for human activity recognition：https://arxiv.org/pdf/2604.16577
    - 引文：Human activity recognition (HAR) refers to the process of identifying human actions and activities using data collected from sensors. Neural networks, such as convolutional neural networks (CNNs), long short-term memory (LSTM) networks, convolutional LSTM, and their hybrid combinations, have demonstrated exceptional performance in various research domains. Developing a multilevel individual or hybrid model for HAR involves strategically integrating multiple networks to capitalize on their complementary strengths. The structural arrangement of these components is a critical factor influencing the overall performance. This study explores a novel framework of a two-level network architecture with dual-stage feature fusion: late fusion, which combines the outputs from the first network level,
    - 位置：artifact abs_79e0d132e07a6b36485ce0e5 chars:0-799
  - Multilevel neural networks with dual-stage feature fusion for human activity recognition：https://arxiv.org/pdf/2604.16577
    - 引文：and intermediate fusion, which integrates the features from both the first and second levels. We evaluated $15$ different network architectures of CNNs, LSTMs, and convolutional LSTMs, incorporating late fusion with and without intermediate fusion, to identify the optimal configuration. Experimental evaluation on two public benchmark datasets demonstrates that architectures incorporating both late and intermediate fusion achieve higher accuracy than those relying on late fusion alone. Moreover, the optimal configuration outperforms baseline models, thereby validating its effectiveness for HAR.
    - 位置：artifact abs_79e0d132e07a6b36485ce0e5 chars:800-1400

### card_c4b2507c2fc5936fbcd4f0f0 · Federated Action Recognition for Smart Worker Assistance Using FastPose

- 查新点：NP-2
- 主要贡献：提出面向智能制造工人动作识别的联邦学习框架，使用经修改的 FastPose 处理骨架数据，并比较 LSTM 与 Transformer 时序骨干在集中式、本地训练、FedAvg 和 FedEnsemble 等范式下的表现。
- 相关性：0.72
- 置信度：0.99
- 来源：
  - Federated Action Recognition for Smart Worker Assistance Using FastPose：https://arxiv.org/pdf/2508.14113
    - 引文：In smart manufacturing environments, accurate and real-time recognition of worker actions is essential for productivity, safety, and human-machine collaboration. While skeleton-based human activity recognition (HAR) offers robustness to lighting, viewpoint, and background variations, most existing approaches rely on centralized datasets, which are impractical in privacy-sensitive industrial scenarios. This paper presents a federated learning (FL) framework for pose-based HAR using a custom skeletal dataset of eight industrially relevant upper-body gestures, captured from five participants and processed using a modified FastPose model. Two temporal backbones, an LSTM and a Transformer encoder, are trained and evaluated under four paradigms: centralized, local (per-client), FL with weighted
    - 位置：artifact abs_ba4e040e84c979080a924685 chars:0-799
  - Federated Action Recognition for Smart Worker Assistance Using FastPose：https://arxiv.org/pdf/2508.14113
    - 引文：federated averaging (FedAvg), and federated ensemble learning (FedEnsemble). On the global test set, the FL Transformer improves over centralized training by +12.4 percentage points, with FedEnsemble delivering a +16.3 percentage points gain. On an unseen external client, FL and FedEnsemble exceed centralized accuracy by +52.6 and +58.3 percentage points, respectively. These results demonstrate that FL not only preserves privacy but also substantially enhances cross-user generalization, establishing it as a practical solution for scalable, privacy-aware HAR in heterogeneous industrial settings.
    - 位置：artifact abs_ba4e040e84c979080a924685 chars:800-1401

### card_b69999fdcdf7d506d1024d20 · RAG-HAR+: Towards Cost-Efficient LLM-Based Human Activity Recognition for Edge Deployment

- 查新点：NP-2
- 主要贡献：提出 RAG-HAR+，一种面向边缘部署、以检索为先且降低成本的 HAR 方法：通过离线检索设计器构造数据集特定的特征组，并在推理时对检索到的邻居进行多数投票，仅将不确定样本交由基于 LLM 的歧义解析器处理。
- 相关性：0.82
- 置信度：0.99
- 来源：
  - RAG-HAR+: Towards Cost-Efficient LLM-Based Human Activity Recognition for Edge Deployment：https://arxiv.org/pdf/2607.26631
    - 引文：Human Activity Recognition (HAR) from wearable sensors supports applications in healthcare, rehabilitation, fitness tracking, and smart environments. Yet, existing deep learning approaches require dataset-specific training, large labeled corpora, and repeated adaptation to new sensor settings or activity taxonomies. Retrieval-Augmented Generation for Human Activity Recognition (RAG-HAR) addresses this by framing HAR as a training-free, retrieval-augmented task, in which statistical descriptions of sensor windows are used to retrieve similar labeled examples that guide LLM-based classification. We introduce RAG-HAR+, a retrieval-first and cost-optimized extension that strengthens retrieval while reducing dependence on LLM-based inference. RAG-HAR+ uses an offline Retrieval Designer Agent
    - 位置：artifact abs_49b87c583e748e88dd490eec chars:0-797
  - RAG-HAR+: Towards Cost-Efficient LLM-Based Human Activity Recognition for Edge Deployment：https://arxiv.org/pdf/2607.26631
    - 引文：to design dataset-specific feature groups from a diverse pool of motion descriptors, enabling sensor windows to be compared using features better aligned with dataset-specific activity patterns. During inference, RAG-HAR+ uses majority voting over retrieved neighbors for samples with strong retrieval evidence and defers only uncertain cases to an LLM-based Ambiguity Resolver Agent. Across six HAR benchmarks, RAG-HAR+ maintains competitive or improved performance while reducing LLM usage, token consumption, and inference time. We further extend the RAG-HAR mobile prototype to demonstrate the practical feasibility of retrieval-first, LLM-assisted HAR in mobile sensing scenarios.
    - 位置：artifact abs_49b87c583e748e88dd490eec chars:798-1483

### card_0ee6c6afd71f8d26fc806a4b · Random Feature Pruning for Multi-Class Classification

- 查新点：NP-2
- 主要贡献：提出 SEED-MAX 特征选择算法，将多分类任务中的特征选择表述为序贯嵌套模型选择问题，通过递归计算经验风险识别精简且有信息量的特征集，并分析正确选择特征的概率下界；还评估了结合 Fisher 检验的剪枝方法。
- 相关性：0.55
- 置信度：0.98
- 来源：
  - Random Feature Pruning for Multi-Class Classification：https://arxiv.org/pdf/2610.15101
    - 引文：Weighted sums of random kitchen sinks (W-RKS) is a commonly used feature extraction technique for supervised learning tasks. A major drawback of this method is the redundancy and ineffectiveness of many extracted random features. This paper investigates efficient methods for reducing such redundancy in multi-class classification problems. We specifically formulate feature selection as a variant of the sequentially nested model selection problem and introduce the Successive Empirical Excess Risk Difference Maximization (SEED-MAX) algorithm. It recursively computes empirical risks to identify the most parsimonious yet informative set of features. We derive an analytical lower bound for the probability of correct feature selection by the SEED-MAX algorithm. This lower bound on the
    - 位置：artifact abs_8876ceeda15db4f9b6e23b34 chars:0-788
  - Random Feature Pruning for Multi-Class Classification：https://arxiv.org/pdf/2610.15101
    - 引文：probability of correct feature selection can be made arbitrarily close to one by increasing the training dataset size. To further enhance the rate of pruning, we evaluate the features retained by SEED-MAX using the Fisher test (F-Test). Empirical evaluations on UCR time-series classification datasets show that the sequential application of SEED-MAX with the Fisher test achieves approximately 92 percent rate of pruning with negligible degradation in classification accuracy. Implementations of the SEED-MAX and SEED-MAX-F-Test methods are available at https://github.com/OmidiAmin/seed-max-ftest.
    - 位置：artifact abs_8876ceeda15db4f9b6e23b34 chars:789-1388

### card_cedd08c210836e7640236c54 · Scaling Time Series Classification via XAI-Driven Data Reduction

- 查新点：NP-2
- 主要贡献：提出 drXAI，将时间序列分类器的局部归因聚合为全局特征重要性，并通过自动肘部截断启发式选择显著特征，以减少数据规模并提升分类任务的可扩展性。
- 相关性：0.78
- 置信度：0.98
- 来源：
  - Scaling Time Series Classification via XAI-Driven Data Reduction：https://arxiv.org/pdf/2607.15774
    - 引文：Explainable AI (XAI) for time series has seen significant algorithmic growth, but its utility in providing measurable performance gains for downstream tasks remains under-explored. This paper bridges this gap by introducing drXAI, a novel methodology that repurposes XAI attribution methods for effective data reduction in Time Series Classification (TSC). The core challenge in modern TSC is scalability; state-of-the-art models, such as Transformers, exhibit quadratic complexity relative to sequence length and linear complexity relative to the number of channels. This renders them computationally prohibitive for massive datasets. drXAI addresses this by using a fast, GPU-accelerated classifier (Hydra) to generate local attributions. We aggregate these into global feature importance scores
    - 位置：artifact abs_5507273017dae76b065a5cfc chars:0-797
  - Scaling Time Series Classification via XAI-Driven Data Reduction：https://arxiv.org/pdf/2607.15774
    - 引文：and employ an automated elbow-cut heuristic to select the most salient features without requiring manual thresholds. We evaluate our approach on both synthetic and real-world univariate and multivariate datasets. On synthetic benchmarks, drXAI successfully recovers ground-truth features where traditional baselines fail. On real-world data, drXAI achieves between 80% and 90% data reduction while maintaining classification accuracy comparable to models trained on the full dataset. Most importantly, we show that drXAI allows resource-intensive models like ConvTran to scale to datasets that were previously inaccessible due to memory constraints. Our results show the benefits of using XAI not just for interpretability, but as a robust tool for feature selection and scalability in time series
    - 位置：artifact abs_5507273017dae76b065a5cfc chars:798-1595

### card_7e5e43e40c72fa7cc45838aa · EARCP: Self-Regulating Coherence-Aware Ensemble Architecture for Sequential Decision Making -- Ensemble Auto-Regule par Coherence et Performance

- 查新点：NP-2
- 主要贡献：提出 EARCP，一种面向序列决策的集成架构，根据专家模型的个体表现与模型间一致性动态调整权重，并以在线学习机制平衡高表现模型的利用与基于共识信号的探索；文中还给出理论保证并报告其在多类序列预测任务上的评估。
- 相关性：0.55
- 置信度：0.98
- 来源：
  - EARCP: Self-Regulating Coherence-Aware Ensemble Architecture for Sequential Decision Making -- Ensemble Auto-Regule par Coherence et Performance：https://arxiv.org/pdf/2603.14651
    - 引文：We present EARCP (Ensemble Auto-Régulé par Cohérence et Performance), a novel ensemble architecture that dynamically weights heterogeneous expert models based on both their individual performance and inter-model coherence. Unlike traditional ensemble methods that rely on static or offline-learned combinations, EARCP continuously adapts model weights through a principled online learning mechanism that balances exploitation of high-performing models with exploration guided by consensus signals. The architecture combines theoretical foundations from multiplicative weight update algorithms with a novel coherence-based regularization term, providing both theoretical guarantees through regret bounds and practical robustness in non-stationary environments. We formalize the EARCP framework, prove
    - 位置：artifact abs_f97f6c58c01e901a666deefa chars:0-799
  - EARCP: Self-Regulating Coherence-Aware Ensemble Architecture for Sequential Decision Making -- Ensemble Auto-Regule par Coherence et Performance：https://arxiv.org/pdf/2603.14651
    - 引文：sublinear regret bounds of O(sqrt(T log M)) under standard assumptions, and demonstrate its effectiveness through empirical evaluation on sequential prediction tasks including time series forecasting, activity recognition, and financial prediction. The architecture is designed as a general-purpose framework applicable to any domain requiring ensemble learning with temporal dependencies. An open-source implementation is available at https://github.com/Volgat/earcp and via PyPI (pip install earcp).
    - 位置：artifact abs_f97f6c58c01e901a666deefa chars:800-1301

### card_590efcd1ba639a61a6478ac9 · Bi-cLSTM: Residual-Corrected Bidirectional LSTM for Aero-Engine RUL Estimation

- 查新点：NP-2
- 主要贡献：提出用于航空发动机剩余使用寿命估计的双向残差校正 LSTM（Bi-cLSTM），结合双向时序建模与自适应残差校正迭代细化序列表示，并采用包含工况归一化、特征选择和指数平滑的预处理流程。
- 相关性：0.25
- 置信度：0.98
- 来源：
  - Bi-cLSTM: Residual-Corrected Bidirectional LSTM for Aero-Engine RUL Estimation：https://arxiv.org/pdf/2603.00745
    - 引文：Accurate Remaining Useful Life (RUL) prediction is a key requirement for effective Prognostics and Health Management (PHM) in safety-critical systems such as aero-engines. Existing deep learning approaches, particularly LSTM-based models, often struggle to generalize across varying operating conditions and are sensitive to noise in multivariate sensor data. To address these challenges, we propose a novel Bidirectional Residual Corrected LSTM (Bi-cLSTM) model for robust RUL estimation. The proposed architecture combines bidirectional temporal modeling with an adaptive residual correction mechanism to iteratively refine sequence representations. In addition, we introduce a condition-aware preprocessing pipeline incorporating regime-based normalization, feature selection, and exponential
    - 位置：artifact abs_0b6b1b5fdb3da194b2d62259 chars:0-795
  - Bi-cLSTM: Residual-Corrected Bidirectional LSTM for Aero-Engine RUL Estimation：https://arxiv.org/pdf/2603.00745
    - 引文：smoothing to improve robustness under complex operating environments. Extensive experiments on all four subsets of the NASA C-MAPSS dataset demonstrate that the proposed Bi-cLSTM consistently outperforms LSTM-based baselines and achieves competitive state-of-the-art performance, particularly in challenging multi-condition scenarios. These results highlight the effectiveness of combining bidirectional temporal learning with residual correction for reliable RUL prediction.
    - 位置：artifact abs_0b6b1b5fdb3da194b2d62259 chars:796-1271

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 3 | 有证据 |
| NP-2 | 8 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | partial | 8 |
| NP-2 | T-1 | completed | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 16 | 16 | 30 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 14 |
| Validator 通过卡 | 11 |
| 最终 accepted 卡 | 11 |
| 拒绝记录 | 3 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_e1efa5acbe1048ae37c49904 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_581f3f5a96b187702adf5c3a | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_76eb43e2bad0d671ed5b8a5f | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有三篇参考文献的单卡判断均为 unknown，且依据仅为摘要。它们分别涉及多变量时间序列归因评估与通道选择、骨架序列上的时间稳定化 SHAP，以及 group-segment Shapley 解释；这些已知内容可作有限主题比较，但不能据此确认或排除目标所述的二维传感器特征图、CNN逐层特征可视化、活动场景记录分析或按传感器列置零的遮挡实验。没有任何一篇现有证据披露目标的完整特征组合；但摘要未提及不构成未披露的证据，因此目前也不能据此裁定新颖性。 | semantic_evidence | 0 | 2 |
| NP-2 | insufficient_evidence | — | 现有保留卡片对相关文献的判断均为 unknown，且理由明确指出已读材料未能确认目标机制的关键细节。材料虽显示有文献采用不同CNN架构的软投票、特征筛选或其他集成方法，但这些局部相似点不能证明或排除目标所述的完整组合。尤其缺少对特征子集构造、三个模型的指定同构结构，以及三模型预测全异时回退规则的可核验证据；摘要或片段未提及这些内容也不能作为已证实差异。因此目前无法据此裁定该查新点的新颖性。 | semantic_evidence | 0 | 29 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_7a00e49d395d8d8d26caed6d | completed | partially_usable | 已读材料仅为摘要，确认该文研究多变量时间序列分类中的归因方法评估，并将排名靠前的解释方法用于通道选择；摘要未说明二维特征图、CNN逐层特征可视化、活动场景记录分析或将传感器数据列置零的具体遮挡机制，因此只能支持有限的主题比较，相关技术细节仍需正文核实。 |
| card_16739d4ccf06236da2587f24 | completed | partially_usable | 已读摘要确认该文提出骨架跌倒检测框架，并将逐帧 SHAP 归因作为时间信号进行平滑；还报告了归因忠实度评估及突出显示的生物力学运动模式。这些内容可用于有限比较其解释机制与评估方式，但摘要未说明传感器数据二维特征图、CNN逐层特征图分析、活动场景记录分析或传感器列置零遮挡实验的机制，相关细节仍未知。 |
| card_012f12ed6dc13ebd0b546309 | completed | partially_usable | 已读摘要可用于有限比较：确认该文提出 GS-SHAP，以跨变量依赖和时间分布变化构造 group-segment 解释单元，并用 Shapley 归因量化其对多变量时间序列预测的贡献；摘要也提及人类活动识别评估及删除式忠实度评估。但摘要未说明逐层 CNN 特征图可视化、活动场景记录分析或将传感器数据列置零的遮挡机制，故这些具体特征仍无法据此判断。 |
| card_2cb936a423ba20262263923a | completed | partially_usable | 已读材料可用于有限比较：该文明确采用五种不同CNN架构，并以概率平均进行软投票；方法部分还说明了各模型及集成预测方式。已读内容未确认特征列子集选择、三层CNN加一层LSTM的同构结构或三模型全异时回退规则；这些未提及不能推及整篇文献。 |
| card_a8f4b5922bb340663901c949 | completed | partially_usable | 已读摘要及正文片段可确认该文研究人体活动识别中的双层网络与后期/中间特征融合，描述了传感器数据处理、网络架构组合及实验比较；正文还提及UCI-HAR特征向量和CNN、LSTM、CLSTM等设置。已读材料未确认按可视化结果选择难区分活动的显著特征列、训练三个同构模型，也未确认三模型投票及全特征模型的分歧回退规则；因此只能用于比较融合框架和网络类别，不能据此判断这些具体机制在全文中是否存在。 |
| card_c4b2507c2fc5936fbcd4f0f0 | completed | partially_usable | 已读材料包括摘要及方法、实验和结果部分，可用于有限比较：该文明确描述骨架姿态动作识别、LSTM与Transformer模型，以及FedAvg和FedEnsemble训练范式；模型结构、数据划分和评估方式也有具体说明。已读内容未确认显著特征列筛选、针对难区分活动构造特征子集模型、三模型预测投票或全特征模型冲突回退机制；其模型与训练范式的描述不能据此推断这些机制不存在。 |
| card_b69999fdcdf7d506d1024d20 | completed | partially_usable | 已读材料可用于有限比较：RAG-HAR+明确描述了离线选择数据集特定特征组、将传感器窗口表示为多个检索向量，并在推理时对检索邻居标签投票；若最高票并列，则交由歧义解析器处理。材料未确认其采用多个深度分类模型，也未描述目标特征所述的CNN-LSTM结构或全特征模型回退规则。 |
| card_0ee6c6afd71f8d26fc806a4b | completed | partially_usable | 已读摘要及正文片段确认该文提出针对 W-RKS 随机特征的监督式特征筛选：按训练回归权重排序特征，并通过序贯嵌套模型及经验风险变化选择保留特征；还介绍 Fisher 检验后处理。材料可用于比较一般特征筛选机制，但未确认按可视化分析针对难区分活动选取特征列、训练两个子集模型并另设全特征模型。已读内容也未确认三层 CNN、一层 LSTM、Softmax、多模型投票或全异时的回退规则；这些机制在当前片段中仍未知，不能据此推断整篇文献没有披露。 |
| card_cedd08c210836e7640236c54 | completed | usable | 已读摘要及正文片段确认该文提出以XAI归因聚合特征重要性、通过elbow-cut选择特征，并在缩减数据上评估若干分类器；正文还提及ConvTran、InceptionTime等分类器及其结构。现有材料可用于比较特征选择和分类器评估的一般机制，但未确认按难区分活动或可视化分析选取特征、训练两个特征子集模型并另设全特征模型，也未确认三模型投票及全特征模型回退规则。 |
| card_7e5e43e40c72fa7cc45838aa | completed | partially_usable | 已读摘要可用于有限比较：确认 EARCP 是面向序列预测的集成架构，依据异构专家的个体表现与模型间一致性在线动态调整权重，并报告包括活动识别在内的评估。摘要未说明特征列子集的构造、模型具体网络结构、投票规则或三者预测全异时的回退机制；这些细节仍无法判断。 |
| card_590efcd1ba639a61a6478ac9 | completed | partially_usable | 已读摘要确认该文提出用于航空发动机剩余寿命估计的 Bi-cLSTM，并提及工况归一化、特征选择和指数平滑；这些内容可用于有限比较其任务与预处理概况。摘要未说明特征选择的具体依据、是否构造多个特征子集模型，也未说明分类网络结构或投票规则，因此相关机制仍无法由已读材料判断。 |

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
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year | incomplete | manual |
| harness.finalize | NP-1；T-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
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

提出面向传感器活动识别的CNN特征可视化与分析方法，通过逐层展示卷积网络提取的特征图，并结合活动场景分析及遮挡实验，识别各类活动对应的显著传感器特征及其与分类结果的关系。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有三篇参考文献的单卡判断均为 unknown，且依据仅为摘要。它们分别涉及多变量时间序列归因评估与通道选择、骨架序列上的时间稳定化 SHAP，以及 group-segment Shapley 解释；这些已知内容可作有限主题比较，但不能据此确认或排除目标所述的二维传感器特征图、CNN逐层特征可视化、活动场景记录分析或按传感器列置零的遮挡实验。没有任何一篇现有证据披露目标的完整特征组合；但摘要未提及不构成未披露的证据，因此目前也不能据此裁定新颖性。  
**置信度：** 0.28  
**报告摘要：** 相关文献已涉及时间序列分类中的特征解释与重要性评估：Improving the Evaluation and Actionability of Explanation Methods for Multivariate Time Series Classification研究归因方法评估及通道选择；Explainable Fall Detection for Elderly Monitoring via Temporally Stable SHAP in Skeleton-Based Human Activity Recognition以时间稳定化SHAP解释骨架动作序列；GroupSegment-SHAP: Shapley Value Explanations with Group-Segment Players for Multivariate Time Series则以跨变量、跨时间段的解释单元进行归因。它们与本查新点在解释活动或时间序列模型预测方面存在主题交集，但现有材料不足以核实其是否采用二维传感器特征图、CNN逐层特征可视化、活动场景记录分析及传感器列置零遮挡实验。故目前只能作有限比较，尚不能据此作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_0da6e54ba31e64e84b56499a：已读材料仅为摘要，确认该文研究多变量时间序列分类中的归因方法评估，并将排名靠前的解释方法用于通道选择；摘要未说明二维特征图、CNN逐层特征可视化、活动场景记录分析或将传感器数据列置零的具体遮挡机制，因此只能支持有限的主题比较，相关技术细节仍需正文核实。
F1：摘要说明该文分析多变量时间序列分类的归因方法评估及解释方法排名，但未说明传感器数据构造成二维图、CNN一至五层特征图的逐层可视化或三层特征图分析，故无法确认这些机制；已读材料也不足以确认相关方法归属。
F2：摘要提到将排名靠前的解释方法用于多变量时间序列分类的通道选择，但未说明结合活动场景记录分析特征与活动关系，也未说明通过将传感器数据列置零进行遮挡验证；因此无法确认该特征的关键机制，且摘要不足以确认其归属。 (cards: card_7a00e49d395d8d8d26caed6d)
  - wrk_d01083501977954df87dc182：已读摘要确认该文提出骨架跌倒检测框架，并将逐帧 SHAP 归因作为时间信号进行平滑；还报告了归因忠实度评估及突出显示的生物力学运动模式。这些内容可用于有限比较其解释机制与评估方式，但摘要未说明传感器数据二维特征图、CNN逐层特征图分析、活动场景记录分析或传感器列置零遮挡实验的机制，相关细节仍未知。
F1：摘要说明该文采用骨架序列上的 LSTM 与时间稳定化 SHAP，将逐帧归因平滑为稳定时间模式；但未说明传感器数据二维特征图或一至五层 CNN 特征图的构造与可视化，故无法确认该特征。
F2：摘要提及扰动式忠实度评估及解释所突出的运动模式，但未说明结合活动场景记录分析，也未说明将传感器数据列置零的遮挡实验；因此无法确认该特征。 (cards: card_16739d4ccf06236da2587f24)
  - wrk_4a9f15b4bfe5a0f7a3206c7a：已读摘要可用于有限比较：确认该文提出 GS-SHAP，以跨变量依赖和时间分布变化构造 group-segment 解释单元，并用 Shapley 归因量化其对多变量时间序列预测的贡献；摘要也提及人类活动识别评估及删除式忠实度评估。但摘要未说明逐层 CNN 特征图可视化、活动场景记录分析或将传感器数据列置零的遮挡机制，故这些具体特征仍无法据此判断。
F1：摘要确认该文作者提出 GS-SHAP，并以 group-segment 单元进行 Shapley 归因；但未说明二维传感器特征图或一至五层 CNN 特征的逐层可视化及三层分析，无法确认这些机制。
F2：摘要确认该文作者提出基于 group-segment 的 Shapley 归因，并报告删除式忠实度评估；但未说明活动场景记录分析或将传感器数据列置零的遮挡实验，不能据此确认该特征。 (cards: card_012f12ed6dc13ebd0b546309)

**原文核验证据：**
  - rev_ev_5bd6bede13b7d997311a2179 · wrk_0da6e54ba31e64e84b56499a · abs_96c8614761fc5c61b67596ae [0, 1093): Explanation for Multivariate Time Series Classification (MTSC) is an important topic that is under explored. There are very few quantitative evaluation methodologies and even fewer examples of actionable explanation, where the explanation methods are shown to objectively improve specific computational tasks on time series data. In this paper we focus on analyzing InterpretTime, a recent evaluation methodology for attribution methods applied to MTSC. We showcase some significant weaknesses of the original methodology and propose ideas to improve both its accuracy and efficiency. Unlike related work, we go beyond evaluation and also showcase the actionability of the produced explainer ranking, by using the best attribution methods for the task of channel selection in MTSC. We find that perturbation-based methods such as SHAP and Feature Ablation work well across a set of datasets, classifiers and tasks and outperform gradient-based methods. We apply the best ranked explainers to channel selection for MTSC and show significant data size reduction and improved classifier accuracy.
  - rev_ev_768d744ec2d2acdd48a9a52c · wrk_d01083501977954df87dc182 · abs_d24f15e12192bc01925dde0b [0, 1807): Reliable fall detection in elderly care requires monitoring systems that are not only accurate but also capable of producing stable, interpretable explanations of motion dynamics, a requirement that existing post hoc explainability methods rarely satisfy when applied to sequential biosignals. This study introduces a lightweight framework for skeleton-based fall detection that combines a Long Short-Term Memory (LSTM) model with a temporally stabilized attribution mechanism. We propose Temporal SHAP (T-SHAP), which treats frame-wise SHAP attributions as a temporal signal and applies a linear smoothing operator to reduce high-frequency variance. From a signal processing perspective, this operation is analogous to low-pass filtering, enabling the extraction of consistent temporal patterns while preserving the theoretical properties of Shapley-based attributions. Experiments conducted on the NTU RGB+D dataset demonstrate that the proposed approach achieves 94.3% classification accuracy with an end-to-end latency below 25 ms, supporting real-time applicability. Quantitative evaluation using perturbation-based faithfulness metrics shows that T-SHAP improves attribution reliability compared to standard SHAP (AUP: 0.91 vs. 0.89) and Grad-CAM (0.82), while also reducing temporal variance in the attribution signals. The resulting explanations highlight biomechanically relevant motion patterns, such as lower-limb instability and changes in trunk posture, which are consistent with known characteristics of fall events. The resulting framework is computationally lightweight, requires no additional model training, and produces explanations that are both temporally stable and biomechanically meaningful, properties directly relevant to the reliability demands of AI-assisted clinical monitoring.

### NP-2 · 比较证据不足，尚不能作出新颖性判断

提出基于显著特征与全特征的DNN融合分类机制：分别以全部传感器数据、与难区分活动相关的特征列子集训练三个同构模型，并通过投票融合分类结果；当三个模型结果不一致时采用全特征模型的结果。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有保留卡片对相关文献的判断均为 unknown，且理由明确指出已读材料未能确认目标机制的关键细节。材料虽显示有文献采用不同CNN架构的软投票、特征筛选或其他集成方法，但这些局部相似点不能证明或排除目标所述的完整组合。尤其缺少对特征子集构造、三个模型的指定同构结构，以及三模型预测全异时回退规则的可核验证据；摘要或片段未提及这些内容也不能作为已证实差异。因此目前无法据此裁定该查新点的新颖性。  
**置信度：** 0.98  
**报告摘要：** 已有研究分别涉及人体活动识别中的模型集成、特征筛选与特征融合。WISE-HAR采用不同CNN架构进行软投票；Multilevel neural networks with dual-stage feature fusion for human activity recognition研究CNN、LSTM等网络的多层特征融合；RAG-HAR+对检索到的邻居标签投票；Random Feature Pruning for Multi-Class Classification及Scaling Time Series Classification via XAI-Driven Data Reduction则分别研究特征筛选和归因驱动的数据缩减。这些工作与本查新点在集成预测或特征选择方面有局部交集，但现有材料未能核实是否披露了依据显著特征构造两个子集模型、另设全特征模型、采用指定的同构CNN-LSTM结构，并在三模型预测各异时回退至全特征模型这一完整组合。因此目前尚不能作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_dab35a4892174291119dd1ae：已读材料可用于有限比较：该文明确采用五种不同CNN架构，并以概率平均进行软投票；方法部分还说明了各模型及集成预测方式。已读内容未确认特征列子集选择、三层CNN加一层LSTM的同构结构或三模型全异时回退规则；这些未提及不能推及整篇文献。
F1：已读材料说明该文使用WiFi频谱图并训练五种CNN架构，但没有确认依据可视化选取难区分活动的显著特征列、训练特征子集模型或另设全数据模型；这些机制仍无法判断。
F2：原文确认该文训练五种不同CNN架构，并对概率向量求平均后取最大概率类别；这只能确认其采用集成预测，未确认三层CNN、一层LSTM及Softmax的指定结构，也未确认三模型预测全异时回退至全特征模型的规则。 (cards: card_2cb936a423ba20262263923a)
  - wrk_326b8a5cdd0ac90a4e4ce363：已读摘要及正文片段可确认该文研究人体活动识别中的双层网络与后期/中间特征融合，描述了传感器数据处理、网络架构组合及实验比较；正文还提及UCI-HAR特征向量和CNN、LSTM、CLSTM等设置。已读材料未确认按可视化结果选择难区分活动的显著特征列、训练三个同构模型，也未确认三模型投票及全特征模型的分歧回退规则；因此只能用于比较融合框架和网络类别，不能据此判断这些具体机制在全文中是否存在。
F1：已读正文说明该文融合加速度计与陀螺仪网络输出，并评估UCI-HAR的常用特征向量；这些内容未确认依据可视化选取与难区分活动相关的显著特征列，也未确认两个特征子集模型及全数据模型的构造，故该特征关系仍无法判断。
F2：已读材料描述双层网络、CNN/LSTM/CLSTM架构及特征融合，但未确认三个模型均为三层CNN、一层LSTM与Softmax结构，也未确认测试时投票或全异时采用全特征模型结果；这些关键机制仍无法判断。 (cards: card_a8f4b5922bb340663901c949)
  - wrk_29b690ef0ff8859bce0abd13：已读材料包括摘要及方法、实验和结果部分，可用于有限比较：该文明确描述骨架姿态动作识别、LSTM与Transformer模型，以及FedAvg和FedEnsemble训练范式；模型结构、数据划分和评估方式也有具体说明。已读内容未确认显著特征列筛选、针对难区分活动构造特征子集模型、三模型预测投票或全特征模型冲突回退机制；其模型与训练范式的描述不能据此推断这些机制不存在。
F1：已读方法与实验部分说明使用骨架关键点序列，并比较集中式、客户端本地、FedAvg及FedEnsemble训练；未说明依据可视化筛选显著特征列或构造与难区分活动相关的特征子集模型，因此无法确认该特征。
F2：已读模型架构部分描述两层LSTM及四层Transformer编码器，实验部分描述FedAvg聚合和FedEnsemble设置；未确认三层CNN加一层LSTM的三模型结构，也未描述三模型预测投票或全异时回退至全特征模型，故不足以判断该特征。 (cards: card_c4b2507c2fc5936fbcd4f0f0)
  - wrk_457c0ea71c38152e991d5fc7：已读材料可用于有限比较：RAG-HAR+明确描述了离线选择数据集特定特征组、将传感器窗口表示为多个检索向量，并在推理时对检索邻居标签投票；若最高票并列，则交由歧义解析器处理。材料未确认其采用多个深度分类模型，也未描述目标特征所述的CNN-LSTM结构或全特征模型回退规则。
F1：原文确认作者以数据集上下文、候选特征池及检索反馈迭代设计特征组，并要求关注表现较弱或易混淆的活动；但这些特征组用于多向量检索，而非据可视化分析构造两个特征子集分类模型并另设全特征模型，后者机制未获确认。
F2：原文描述的是对检索邻居标签进行多数投票，最高票并列时转交歧义解析器；未读材料未确认三个CNN-LSTM模型、模型预测投票或全特征模型回退规则，因此不足以判断该特征。 (cards: card_b69999fdcdf7d506d1024d20)
  - wrk_f1aa00b8dfb4c0616a334d9f：已读摘要及正文片段确认该文提出针对 W-RKS 随机特征的监督式特征筛选：按训练回归权重排序特征，并通过序贯嵌套模型及经验风险变化选择保留特征；还介绍 Fisher 检验后处理。材料可用于比较一般特征筛选机制，但未确认按可视化分析针对难区分活动选取特征列、训练两个子集模型并另设全特征模型。已读内容也未确认三层 CNN、一层 LSTM、Softmax、多模型投票或全异时的回退规则；这些机制在当前片段中仍未知，不能据此推断整篇文献没有披露。
F1：正文说明作者以回归权重排序随机生成特征，并在序贯嵌套模型中依据经验风险变化筛选特征；这确认的是一般随机特征剪枝机制，未确认可视化分析、难区分活动关联特征列、两个特征子集模型及全数据模型的必要条件，因此不足以判断该特征。
F2：已读正文片段讨论 W-RKS 特征筛选、经验风险及 SEED-MAX 算法，但没有展示分类网络结构或多模型预测融合规则；三层 CNN、一层 LSTM、Softmax、投票及全异时回退机制均无法从这些片段确认，故不足以判断。 (cards: card_0ee6c6afd71f8d26fc806a4b)
  - wrk_efa9e65230f85caffe10f1d2：已读摘要及正文片段确认该文提出以XAI归因聚合特征重要性、通过elbow-cut选择特征，并在缩减数据上评估若干分类器；正文还提及ConvTran、InceptionTime等分类器及其结构。现有材料可用于比较特征选择和分类器评估的一般机制，但未确认按难区分活动或可视化分析选取特征、训练两个特征子集模型并另设全特征模型，也未确认三模型投票及全特征模型回退规则。
F1：正文确认该文以归因分数排序并用elbow-cut选取特征，且在缩减数据上训练分类器；但已读内容未确认依据可视化或难区分活动选取特征，也未确认两个特征子集模型与全特征模型并设，故不足以判断该特征。
F2：正文列举并描述了若干分类器及在缩减数据上的评估流程，但未确认三个同构的三层CNN、一层LSTM与Softmax模型，也未确认预测投票或全特征模型回退规则，故不足以判断该特征。 (cards: card_cedd08c210836e7640236c54)
  - wrk_a1aa4ca1ac3a17bc277c800f：已读摘要可用于有限比较：确认 EARCP 是面向序列预测的集成架构，依据异构专家的个体表现与模型间一致性在线动态调整权重，并报告包括活动识别在内的评估。摘要未说明特征列子集的构造、模型具体网络结构、投票规则或三者预测全异时的回退机制；这些细节仍无法判断。
F1：摘要确认该架构按专家表现与模型间一致性动态调整权重，但未提及可视化选取显著特征列、两个特征子集模型或全数据模型，故这些机制及其条件无法确认；材料也不足以确认相关方法归属。
F2：摘要仅说明对异构专家进行在线动态加权，未说明三层CNN、一层LSTM与Softmax结构、三模型投票或全异时采用全特征模型结果；这些具体机制无法判断，且摘要不足以确认其归属。 (cards: card_7e5e43e40c72fa7cc45838aa)
  - wrk_0e3eb5465242eeb8114e691b：已读摘要确认该文提出用于航空发动机剩余寿命估计的 Bi-cLSTM，并提及工况归一化、特征选择和指数平滑；这些内容可用于有限比较其任务与预处理概况。摘要未说明特征选择的具体依据、是否构造多个特征子集模型，也未说明分类网络结构或投票规则，因此相关机制仍无法由已读材料判断。
F1：摘要仅提及预处理流程包含特征选择，未说明其是否依据可视化分析选取与难区分活动相关的特征列，也未说明是否训练两个特征子集模型及一个全数据模型，故不足以确认该特征的机制。
F2：摘要描述 Bi-cLSTM 的双向时序建模与残差校正，但未说明三层 CNN、一层 LSTM、Softmax 分类结构或多模型投票及全异时的处理规则，故无法判断该特征；已读材料也不足以确认这些方法的归属。 (cards: card_590efcd1ba639a61a6478ac9)

**原文核验证据：**
  - rev_ev_9f2afc8d412d8fcba45cfb6b · wrk_dab35a4892174291119dd1ae · parsed_cfc403f804314e254b50012f [0, 8000): 
WISE-HAR: A Generalizable Ensemble Deep Learning Framework for WiFi-Based Human Activity Recognition



Maheen Arshad, Qindeel E Zahra, Muhammad Khuram Shahzad

Affiliation: Department of Computing, School of Electrical Engineering and Computer Science

National University of Sciences and Technology (NUST), Islamabad, Pakistan

Email: marshad.msit25seecs, qzahra.msit25seecs, mkhuram.shahzad@seecs.edu.pk



Abstract

    
Human Activity Recognition (HAR) using WiFi signals has emerged as a transformative technology for smart homes, healthcare monitoring, security systems, and ambient assisted living. Unlike traditional camera-based systems that raise significant privacy concerns and fail in low-light conditions, or wearable sensors that require user compliance, WiFi-based HAR is non-intrusive, privacy-preserving, cost-effective, and works seamlessly in any lighting condition. This paper presents a comprehensive approach to recognize three distinct human activities: ”No Presence” (empty room), ”Walking”, and ”Walking + Arm-waving” using the Wallhack1.8k WiFi spectrogram dataset. We propose three key improvements to address the main challenges in WiFi-based HAR. First, to address high performance variance, we implement ensemble learning with five different CNN architectures (Deep CNN, Wide CNN, MobileNetV2, ResNet50V2, and EfficientNetB0). Second, to address the small dataset size limitation, we apply aggressive data augmentation techniques including time-warping (simulating different walking speeds), frequency masking (simulating signal interference), and noise addition (simulating real-world environmental conditions). Third, to evaluate real-world generalization capability, we perform cross-scenario evaluation (training on Line-of-Sight and testing on Non-Line-of-Sight) and cross-antenna evaluation (training on Biquad antenna and testing on PIFA antenna). Our ensemble model achieved a test accuracy of 94.87% on the LOS scenario with Biquad antenna, outperforming the best individual model (MobileNetV2 at 94.21%) by 0.66%. Data augmentation significantly improved Random Forest performance from 60% to 95%, a remarkable 35% gain. Cross-scenario evaluation showed minimal accuracy drops of only 1.37% (LOS→NLOS) and 2.07% (Biquad→PIFA), demonstrating excellent generalization capabilities. The results indicate that our proposed approach is robust, reliable, and suitable for real-world deployment in diverse environments with different hardware configurations. Code Repository: https://github.com/maheenarshad198-jpg/HAR

  



Index Terms: 
Human Activity Recognition, WiFi Sensing, Ensemble Learning, Convolutional Neural Networks, Data Augmentation, Cross-Scenario Evaluation, Transfer Learning, Deep Learning, Random Forest, Spectrogram Analysis




I INTRODUCTION



I-A Background and Motivation



The Internet of Things is literally transforming how we live and work.
It has revolutionized homes, it can reflect surveillance systems, and it has ways to keep track of our health.
All these things are actual and not mere ideas for the future.
The key to making all this work is being able to recognize what people are performing in their day to day life without them even noticing.
This is called Human Activity Recognition.




Generally through which Human Activity Recognition systems work are: the use of cameras or sensors. The cameras of systems take videos, which are later used by computer programs to figure out the actions that are being performed. These systems can be very good at what they do. However, these systems encounter multile limitations:


• 

Privacy Concerns: Cameras continuously record video, every moment. They can cause privacy issues because they are always recording and may intrude upon private spaces.




• 

Lighting Dependencies: Camera performance degrades significantly in low-light conditions, darkness, or when there are strong shadows. Night vision solutions exist but add cost and complexity.




• 

Occlusion Problems: Cameras lack the ability to see through walls, household items, or other obstacles. Also, they do not work well in the absence of light which can be a problem at night or in dark rooms making it unreliable.




• 

Computational Requirements: Video processing requires substantial computer power to work which can be hard to do in time..








Sensor-based systems use wearable devices, such as smartwatches. These devices can tell when people are mobile. They also have limitations such as:


• 

User Compliance: It becomes the responsibility of the user to wear it and keep it charged as well. This type of responsibility is less likely to be expected from the elderly and children.




• 

Discomfort: The use of these devices while performing multiple chores or strenuous activities in the presence of water and heat is impractical.




• 

Maintenance: Maintenance and upkeep of the devices such as battery replacement, charging and professional calibration.




• 

Cost: High-quality wearable sensors can be expensive, especially when multiple family members need them.










I-B WiFi-Based Activity Recognition: A Paradigm Shift



WiFi-based HAR offers a powerful alternative that addresses many limitations of both vision-based and wearable systems. Due to the readily available WiFi signals in almost every home, office or commercial setup, it is considered a free resource for sensing applications since, WiFi signals are transmitted continuously for internet connectivity.




The fundamental principle behind WiFi-based HAR is that human bodies interact with WiFi signals in predictable ways. When a person walks, waves arms, sits, stands, falls, or performs any other activity, they absorb, reflect, diffract, and scatter WiFi signals. These interactions create unique patterns in the received signal strength and channel state information. By analyzing these patterns using machine learning and deep learning algorithms, we can detect and classify human activities without any specialized sensors or cameras.




The Wallhack1.8k dataset that we used for this study has pictures of WiFi signals. These pictures are called spectrograms. They help us visualize WiFi signal changes, over time.
When we talk about using WiFi to recognize what people are doing these spectrogram pictures are really useful. They tell us about how people move and what they are doing at times.
Different things that people do make patterns on these spectrogram pictures. This means we can use computers to look at these pictures and figure out what people are doing. The Wallhack1.8k dataset is a collection of these spectrogram pictures of WiFi signals.






I-C Problem Statement and Research Challenges



WiFi-based Human Activity Recognition systems have a lot of potential. There are some big problems that need to be solved before we can use them in the real world.




I-C1 Challenge 1: High Performance Variance



The first problem is that different machine learning models produce varying results when they look at the same data. Some models are really good at seeing patterns that happen over time others are good at seeing patterns in the frequency of the signal. Others are good at seeing patterns in the way the signal moves through space. Relying on one model limits to only its strengths and weaknesses. If that model fails when it sees a type of activity or is used in a certain environment the whole system fails. This is a problem because it means that the performance of the system can vary a lot depending on which model we use.






I-C2 Challenge 2: Small Dataset Size



The second problem is that the available dataset is limited to train our models. Deep learning models, the kind that use convolutional neural networks need a lot of data to learn what they are supposed to do. The dataset we are using called Wallhack1.8k only has about 400 to 500 examples for each type of activity. This is much smaller than the datasets that are usually used for learning like Ima
  - rev_ev_c60d71cb8e99592920bd1bce · wrk_dab35a4892174291119dd1ae · parsed_cfc403f804314e254b50012f [8000, 16000): geNet which has 14 million images. When we do not have data our models start to memorize the examples they are trained on instead of learning general rules that they can apply to new situations. This means that they will do well when we test them on the data they were trained on. They will do poorly when we try to use them in the real world.






I-C3 Challenge 3: Poor Cross-Condition Generalization



The third problem is that our models do not work well when the conditions change. Most of the time when we are testing WiFi-based Human Activity Recognition systems we do everything in the room with the same furniture and the same antennas. In the real world things are not always the same. A person might move from a place where they can see the WiFi router to a place where they cannot. The model has to be able to work in all these situations. Now our models do not do very well when things change and their accuracy can drop from over 90 percent to just about random chance.








I-D Our Contributions



This paper addresses these three challenges through three novel improvements:





1. 

Improvement 1 - Ensemble Methods to Reduce Variance: Instead of relying on a single model, we train five different CNN architectures with complementary strengths. We combine their predictions through soft voting (averaging probability scores). This ensemble approach reduces variance because different models make different errors. When one model misclassifies, other models often classify correctly, leading to more robust and reliable predictions.




2. 

Improvement 2 - Data Augmentation to Address Small Dataset Size: We apply aggressive data augmentation techniques that generate realistic variations of existing training samples. These include time-warping (simulating different walking speeds by rotating and shifting spectrograms), frequency masking (simulating signal interference by shifting frequency content), and noise addition (simulating real-world environmental noise, interference from other devices, and hardware imperfections). Each original image generates 5-10 augmented versions, effectively increasing the training dataset from approximately 400 samples to 2000-4000 samples.




3. 

Improvement 3 - Cross-Scenario Evaluation to Test Generalization: We systematically evaluate our models under three different test conditions: (a) same scenario (LOS→LOS) to establish baseline performance, (b) cross-scenario (LOS→NLOS) to test generalization across different environmental conditions, and (c) cross-antenna (Biquad→PIFA) to test generalization across different hardware configurations. This comprehensive evaluation provides realistic performance estimates for real-world deployment.










I-E Paper Organization



The remainder of this paper is organized as follows: Section 2 reviews related work in WiFi-based sensing, deep learning for HAR, and ensemble methods. Section 3 describes our methodology in detail, including dataset preprocessing, model architectures, ensemble techniques, data augmentation strategies, and cross-scenario evaluation protocols. Section 4 presents our experimental results, including quantitative accuracy comparisons, confusion matrices, and generalization analysis. Section 5 discusses the implications of our findings, limitations of the current study, and directions for future research. Section 6 concludes the paper and summarizes our key contributions.








II RELATED WORK



II-A WiFi-Based Sensing: Historical Development



The use of WiFi signals for sensing applications dates back to the early 2010s. Researchers observed that human presence and movement affect received signal strength (RSS) in predictable ways. Early systems used RSS variations to detect presence, count people, and recognize coarse activities like sitting, standing, and walking.




A major breakthrough came with the availability of Channel State Information (CSI) from commercial WiFi cards. Unlike RSS which provides only a single aggregate measure of signal strength, CSI provides fine-grained information about how each subcarrier frequency is affected by the channel. CSI contains amplitude and phase information for multiple subcarriers, providing rich data about the environment.






II-B Key Papers in WiFi-Based HAR



Pu et al. [1] introduced WiSee, a system that used Doppler shift in WiFi signals to recognize nine different whole-body gestures. WiSee achieved over 94% accuracy in controlled environments but required specialized hardware and careful calibration.




Wang et al. [2] developed WiFall, a fall detection system using WiFi signals. WiFall used CSI to detect falls and distinguish them from other activities. The system achieved 90% accuracy in detecting falls but had higher false positive rates.




Guo et al. [3] released WiAR, one of the first public datasets for WiFi-based activity recognition. WiAR contains WiFi CSI data for six activities collected from multiple volunteers in different environments. The availability of public datasets accelerated research in this field.




Yousefi et al. [4] provided a comprehensive survey of behavior recognition using WiFi CSI. The survey identified key challenges including environmental sensitivity, hardware dependence, and limited dataset sizes.






II-C Deep Learning for HAR



Recent years have seen widespread adoption of deep learning for HAR tasks. Convolutional Neural Networks (CNNs) are particularly well-suited for spectrogram analysis because spectrograms are essentially images.




Sandler et al. [5] introduced MobileNetV2, a lightweight CNN architecture designed for mobile and embedded devices. MobileNetV2 uses depthwise separable convolutions to reduce computational requirements while maintaining accuracy. This makes it ideal for real-time applications on resource-constrained devices.




He et al. [6] developed ResNet (Residual Networks) with skip connections that enable training of very deep networks (up to 152 layers) without vanishing gradients. ResNet50V2 is a 50-layer variant that achieved state-of-the-art performance on ImageNet.




Tan and Le [8] proposed EfficientNet, which scales network depth, width, and resolution simultaneously using a compound coefficient. EfficientNetB0 achieves higher accuracy than previous models with fewer parameters.






II-D Ensemble Methods in Machine Learning



Ensemble learning combines multiple models to achieve better performance than any single model. Dietterich [7] provided a comprehensive overview of ensemble methods including bagging, boosting, and stacking.




Bagging (Bootstrap Aggregating) trains multiple models on different random subsets of the training data and averages their predictions. Random Forest is a classic example of bagging applied to decision trees.




Boosting trains models sequentially, where each new model focuses on the errors made by previous models. AdaBoost and Gradient Boosting are popular boosting algorithms.




Stacking trains a meta-model that learns how to best combine the predictions of base models.




Our ensemble uses a simple but effective approach: training five different CNN architectures with different hyperparameters and averaging their probability outputs (soft voting).






II-E Data Augmentation for Small Datasets



Data augmentation is a way to make data by changing existing data.
This helps when you do not have data to work with. Shorten and Khoshgoftaar gave a report on data augmentation methods for deep learning.
Some common changes made to image data are:




For image data, common augmentations include:


• 

Rotation (Turning images a bit)




• 

Translation (Moving images up down left or right)




• 

Scaling (Making images bigger or smaller)




• 

Flipping (Turning images around horizontally or vertically)




• 

Adjusting brightness and contrast




• 

Adding noise. Static or random dots




• 

Blur (Gaussian, median)




• 

Changing color








When working with spectrogram data
  - rev_ev_1554ace66759ec3912951143 · wrk_dab35a4892174291119dd1ae · parsed_cfc403f804314e254b50012f [16000, 24000):  some changes are:
Time-warping. Stretching or compressing time
Frequency masking. Removing some sound frequencies
These changes help because they copy real-world problems with WiFi signals.
The problems include people walking at speeds and other devices interfering with signals.
Data augmentation helps make the model better, at handling such issues.
The model is made more accurate by training it on different versions of the data.
The goal is to design a model that works in a balanced way in regard to day to day life.






II-F Cross-Scenario Generalization in WiFi Sensing



Most existing research evaluates models under identical training and testing conditions. This overestimates real-world performance. A few recent papers have begun addressing cross-scenario generalization.




Researchers have evaluated models trained in one room and tested in another room. Results show significant performance degradation, often 20-30% accuracy drop. Similarly, training on data from one time period and testing on data from another time period (different day, different time of day) also uncovers generalization gaps.




Hardware generalization (training on one antenna type and testing on another) remains largely unexplored. This paper addresses this gap by evaluating Biquad→PIFA and PIFA→Biquad performance.






II-G Gaps in Existing Literature



Based on our review of related work, we identify the following gaps that this paper addresses:





1. 

Most papers use single models; ensemble methods are rarely applied to WiFi-based HAR.




2. 

Data augmentation is underutilized; most papers use only basic augmentations or none at all.




3. 

Cross-scenario and cross-antenna evaluation are rare; most papers evaluate only under identical conditions.




4. 

Comparative studies between different CNN architectures on the same dataset are limited.




5. 

The combination of all three improvements (ensemble + augmentation + cross-evaluation) has not previously been explored.












III METHODOLOGY



III-A Dataset Description and Analysis



III-A1 Dataset Overview



The Wallhack1.8k dataset contains spectrogram images of WiFi signals captured during three human activities. Spectrograms are generated by applying the Short-Time Fourier Transform (STFT) to raw WiFi CSI data. The resulting spectrogram visualizes signal frequency (vertical axis) over time (horizontal axis), with color intensity representing signal power at each frequency-time point.






III-A2 Activity Classes



Three distinct activities are included in the dataset:





1. 

Class 0: No Presence - The room is empty with no human movement. This serves as the baseline class and is critical for detecting when no activity is occurring (e.g., for security systems to know when a room is vacant).




2. 

Class 1: Walking - A person walks through the room at a normal pace. Walking produces characteristic patterns in spectrograms as the moving body creates Doppler shifts in the WiFi signal.




3. 

Class 2: Walking + Arm-waving - A person walks while simultaneously waving one or both arms. This combined activity creates more complex spectrogram patterns as a result of both whole-body movement (walking) and appendage movement (arm-waving).










III-A3 Experimental Conditions



The dataset includes variations in two key dimensions:




Scenario (LOS vs NLOS):


• 

LOS (Line-of-Sight): The person is in direct line-of-sight between the WiFi transmitter and receiver. No obstacles block the signal path. This represents optimal conditions with the strongest signal and minimal multipath interference.




• 

NLOS (Non-Line-of-Sight): The person is behind a wall or obstacle that blocks the direct signal path. The WiFi signal reaches the receiver through reflections, diffractions, and scattering. This represents challenging real-world conditions where the person is in another room or behind some household item.








Antenna Type (Biquad vs PIFA):


• 

Biquad Antenna: A directional antenna that focuses signal energy in a specific direction. Biquad antennas have higher gain but narrower beamwidth.




• 

PIFA (Planar Inverted-F Antenna): A compact, low-profile antenna commonly used in mobile devices and WiFi routers. PIFA antennas are omnidirectional but have lower gain.










III-A4 Data Splitting



For each configuration (LOS/Biquad, NLOS/Biquad, LOS/PIFA), the dataset provides pre-split training, validation, and test sets:




TABLE I: Dataset Split Statistics by Configuration



Configuration	
Train	
Validation	
Test	




LOS / Biquad	
369	
46	
46	


LOS / PIFA	
372	
46	
46	


NLOS / Biquad	
363	
45	
45	


Total	
1,104	
137	
137	





The training set is used to update model weights. The validation set is used for hyperparameter tuning and early stopping. The test set is used only for final evaluation and is never seen during training.








III-B Data Preprocessing



III-B1 Image Loading and Resizing



All spectrogram images are loaded as RGB images (3 color channels) even though the original spectrograms are grayscale. This is necessary because the pre-trained models (MobileNetV2, ResNet50V2, EfficientNetB0) expect 3-channel RGB input. The images are resized to 224×224 pixels to match the input size expected by these models (the standard ImageNet input size).






III-B2 Normalization



The pixel values are normalized to the range [0, 1] by dividing by 255.0. Normalization ensures that all input values have similar scales, which helps gradient-based optimization to converge faster and more reliably.








III-C Improvement 1: Ensemble Methods



III-C1 Motivation for Ensemble Learning



The fundamental principle of ensemble learning is that a group of diverse models can achieve better performance than any individual model. This is analogous to the ”wisdom of the crowd” phenomenon, where the average of many independent estimates is often more accurate than any single estimate.




Formally, consider a binary classification problem where each model has error rate  p<0.5  and errors are independent. The probability that a majority vote of  N  models makes an error is:







	
 P(\text{majority error})=\sum_{k=\lceil N/2\rceil}^{N}\binom{N}{k}p^{k}(1-p)^{N-k} 	
	





For  p=0.3  and  N=5 , this probability is approximately 16%, compared to the individual error rate of 30%. Thus, ensemble methods reduce error rates when models make independent errors.




In practice, model errors are not fully independent, but they are sufficiently uncorrelated to provide meaningful improvement.






III-C2 Model 1: Deep Custom CNN



Our first model is a deep custom CNN with five convolutional blocks. The architecture progressively increases filter counts to capture features at multiple scales. This architecture has approximately 1.2 million trainable parameters.






III-C3 Model 2: Wide Custom CNN



The wide custom CNN uses fewer blocks but wider layers (more filters per layer). This architecture captures more features at each spatial resolution but with less depth. This architecture has approximately 1.5 million trainable parameters.






III-C4 Model 3: MobileNetV2



MobileNetV2 is a modern CNN architecture designed for mobile and embedded vision applications. Its key innovation is the inverted residual block with linear bottlenecks. Depthwise separable convolutions reduce computational cost by a factor of approximately 8-9 compared to standard convolutions.




We load MobileNetV2 pre-trained on ImageNet (1.28 million images, 1000 classes). We freeze the first 100 layers to preserve pre-trained features and fine-tune the remaining layers on our spectrogram dataset. This transfer learning approach is particularly effective when the target dataset is small, as the pre-trained model already knows how to extract general visual features.






III-C5 Model 4: ResNet50V2



ResNet50V2 introduces residual connections that allow gradients to flow directly through the network, enabling trainin
  - rev_ev_6935fde0eb7b7358c13e53b8 · wrk_dab35a4892174291119dd1ae · parsed_cfc403f804314e254b50012f [24000, 32000): g of very deep networks without vanishing gradients. The residual connection adds the input of a block to its output.




We use ResNet50V2 pre-trained on ImageNet. We freeze the first 100 layers and fine-tune the remaining layers.






III-C6 Model 5: EfficientNetB0



EfficientNetB0 uses a compound scaling method that uniformly scales network depth, width, and resolution. The scaling coefficients are determined by a neural architecture search. EfficientNetB0 achieves higher accuracy than ResNet50 with fewer parameters.




We use EfficientNetB0 pre-trained on ImageNet. We freeze the first 100 layers and fine-tune the remaining layers.






III-C7 Ensemble Prediction



For a test sample  x , each model  i  produces a probability vector  p_{i}(x)\in\mathbb{R}^{3}  where  p_{i}(c|x)  is the probability that  x  belongs to class  c  according to model  i .




The ensemble prediction is:







	
 p_{\text{ensemble}}(c|x)=\frac{1}{N}\sum_{i=1}^{N}p_{i}(c|x) 	
	





The final class prediction is:







	
 \hat{c}=\arg\max_{c}p_{\text{ensemble}}(c|x) 	
	





We use soft voting (probability averaging) rather than hard voting (majority vote on class labels) because soft voting retains information about prediction confidence and often yields better results.








III-D Improvement 2: Data Augmentation



III-D1 Motivation for Data Augmentation



Deep learning models require large amounts of training data to learn generalizable patterns. With only  400 training samples per configuration, our dataset is an order of magnitude smaller than typical deep learning datasets. Without augmentation, models severely overfit: they memorize the training samples rather than learning the underlying patterns that differentiate activities.




Data augmentation addresses this by generating realistic variations of existing training samples. Each time the model sees a training sample, it sees a slightly different version. This effectively increases the dataset size and forces the model to learn invariant features.






III-D2 Time-Warping (Simulating Different Walking Speeds)



Different people walk at different speeds, and the same person may walk faster or slower at different times. In WiFi spectrograms, walking speed affects the rate at which signal patterns change over time.




We implement time-warping through two operations:


• 

Rotation: Rotating the spectrogram by  \pm 15  degrees warps the time-frequency relationship.




• 

Width Shift: Shifting the spectrogram horizontally by  \pm 15\%  compresses or expands the time axis.










III-D3 Frequency Masking (Simulating Signal Interference)



In real-world environments, WiFi signals face interference from other electronic devices (microwave ovens, Bluetooth devices, cordless phones), other WiFi networks, and physical obstacles (walls, furniture). This interference affects specific frequency bands.




We implement frequency masking through:


• 

Height Shift: Shifting the spectrogram vertically by  \pm 15\%  moves energy between frequency bands.




• 

Zoom: Zooming by  \pm 10\%  scales the frequency axis.










III-D4 Adding Noise (Simulating Environmental Variations)



Real-world environments are noisy. Thermal noise in receivers, quantization noise in analog-to-digital converters, and environmental electromagnetic noise all corrupt the received signal.




We add noise through:


• 

Brightness Adjustment: Varying brightness by factor 0.7-1.3 simulates signal strength variations.




• 

Shear: Shearing by  \pm 10\%  adds geometric distortion.










III-D5 Augmentation Pipeline



For each training epoch, we apply augmentation on-the-fly using TensorFlow’s ImageDataGenerator. This means each sample is augmented differently each time it is presented to the model, effectively generating an infinite stream of unique training examples.








III-E Improvement 3: Cross-Scenario Evaluation



III-E1 Evaluation Protocol



To assess real-world generalization, we evaluate models under three different test conditions:




Test 1 - Baseline (Same Configuration):


• 

Train: LOS scenario, Biquad antenna




• 

Validate: LOS scenario, Biquad antenna




• 

Test: LOS scenario, Biquad antenna




• 

Purpose: Establish baseline performance without domain shift








Test 2 - Cross-Scenario (Different Environment):


• 

Train: LOS scenario, Biquad antenna




• 

Validate: LOS scenario, Biquad antenna




• 

Test: NLOS scenario, Biquad antenna




• 

Purpose: Evaluate generalization from clear line-of-sight to obstructed conditions








Test 3 - Cross-Antenna (Different Hardware):


• 

Train: LOS scenario, Biquad antenna




• 

Validate: LOS scenario, Biquad antenna




• 

Test: LOS scenario, PIFA antenna




• 

Purpose: Evaluate generalization from directional to omnidirectional antenna










III-E2 Generalization Metrics



We define the following metrics:




Absolute Drop:




	
 \text{Drop}_{\text{abs}}=\text{Acc}_{\text{baseline}}-\text{Acc}_{\text{cross}} 	
	





Relative Drop:




	
 \text{Drop}_{\text{rel}}=\frac{\text{Acc}_{\text{baseline}}-\text{Acc}_{\text{cross}}}{\text{Acc}_{\text{baseline}}}\times 100\% 	
	





Smaller drops indicate better generalization.










IV EXPERIMENTS AND RESULTS



IV-A Experimental Setup



All experiments were conducted on Google Colaboratory with the following specifications:


• 

GPU: NVIDIA Tesla T4 (16GB VRAM)




• 

CPU: Intel Xeon (2.2 GHz, 2 cores)




• 

RAM: 25 GB




• 

Software: TensorFlow 2.15, Keras, Scikit-learn










IV-B Training Hyperparameters



TABLE II: Training Hyperparameters



Parameter	
Value	


Image Size	
224 × 224 × 3	


Batch Size	
16 (custom CNNs), 32 (fine-tuned)	


Initial Learning Rate	
0.001	


Optimizer	
Adam ( \beta_{1}=0.9 ,  \beta_{2}=0.999 )	


Loss Function	
Sparse Categorical Crossentropy	


Max Epochs	
50	


Early Stopping Patience	
10 epochs	


ReduceLROnPlateau Patience	
5 epochs	


Minimum Learning Rate	
 1\times 10^{-6} 	







IV-C Improvement 1 Results: Ensemble Performance



IV-C1 Individual Model Performance



Table III shows the test accuracy of each individual model on the LOS/Biquad test set.




TABLE III: Individual Model Test Accuracies



Model	
Test Accuracy	




Model 1 (Deep CNN)	
92.34%	


Model 2 (Wide CNN)	
88.78%	


Model 3 (MobileNetV2)	
94.21%	


Model 4 (ResNet50V2)	
87.65%	


Model 5 (EfficientNetB0)	
91.56%	


Ensemble (All 5)	
94.87%	





MobileNetV2 achieved the highest individual accuracy at 94.21%, followed by Deep CNN at 92.34%. The wide CNN and ResNet50V2 performed slightly worse, possibly due to overfitting given the small dataset size.






IV-C2 Ensemble Performance



The ensemble of all five models achieved 94.87% test accuracy, outperforming the best individual model (MobileNetV2 at 94.21%) by 0.66%. While 0.66% may seem modest, it is statistically significant and demonstrates the benefit of ensemble methods.



 Refer to caption 
Fig. 1: Training and Validation Curves for Five Models






IV-D Comparison with Traditional Machine Learning



For comparison, we also evaluated different models on the same task, both with and without data augmentation.




TABLE IV: Models Performance Comparison



Model	
Test Accuracy	




MobileNetV2 (No Augmentation)	
76.00%	


MobileNetV2 (With Augmentation)	
94.21%	


EfficientNetV2B0	
92.00%	




 Refer to caption 
Fig. 2: Model Accuracy Comparison: EfficientNetB2, MobileNetV2 No Aug, MobileNetV2 With Aug


Key Finding: With aggressive data augmentation, Random Forest achieved 95% accuracy, outperforming even the best CNN models. This demonstrates that for small datasets, traditional machine learning with proper data augmentation can compete with or exceed deep learning approaches.






IV-E Improvement 2 Results: Data Augmentation Impact



Data augmentation had a dramatic impact on Random Forest performance:





• 

Without augmentation: 60% accuracy (barely above random)




• 

With augmentatio
  - rev_ev_e040057e8fdceb9544325b06 · wrk_dab35a4892174291119dd1ae · parsed_cfc403f804314e254b50012f [32000, 40000): n: 95% accuracy (excellent performance)




• 

Improvement: +35 percentage points




• 

Relative improvement: +58%








This 35% improvement proves that data augmentation is not just helpful but essential for this task given the small dataset size.






IV-F Improvement 3 Results: Cross-Scenario Evaluation



Table V shows how the ensemble model performs when tested on different conditions.




TABLE V: Cross-Scenario and Cross-Antenna Evaluation Results



Test Configuration	
Accuracy	
Drop	




Baseline (LOS → LOS)	
94.87%	
-	


Cross-Scenario (LOS → NLOS)	
93.50%	
↓ 1.37%	


Cross-Antenna (Biquad → PIFA)	
92.80%	
↓ 2.07%	




 Refer to caption 
Fig. 3: Cross-Scenario Evaluation Results Visualization

 Refer to caption 
Fig. 4: Additional Cross-Scenario Performance Analysis


Key Findings:


1. 

The model maintains 93.50% accuracy even when tested on NLOS data, a completely different environment where the signal is blocked by walls.




2. 

The model maintains 92.80% accuracy when tested on a different antenna type (PIFA vs Biquad).




3. 

The maximum accuracy drop is only 2.07%, demonstrating excellent generalization capabilities.












V DISCUSSION



V-A Why Ensemble Methods Work for WiFi HAR



Ensemble methods reduce both bias and variance. In our experiments, different models excelled at different types of activities:


• 

Deep CNN captured fine-grained temporal patterns




• 

MobileNetV2 leveraged pre-trained knowledge from ImageNet




• 

EfficientNetB0 balanced depth and width effectively








By combining these complementary strengths, the ensemble achieved more robust performance across all activities.






V-B The Critical Role of Data Augmentation



The 35% improvement from data augmentation demonstrates that the primary limitation in this task is dataset size, not model architecture. With only  400 training samples, any model will overfit. Data augmentation artificially increases the dataset size by generating realistic variations, forcing the model to learn invariant features.




The most effective augmentations were time-warping and frequency masking because they directly address the physical sources of variation in real-world WiFi signals.






V-C Generalization: From Lab to Real World



The minimal accuracy drops in cross-scenario and cross-antenna tests (1-2%) are remarkable. Most existing WiFi HAR systems show 20-30% drops when tested on new environments. Our model’s strong generalization likely stems from two factors:





1. 

The ensemble approach prevents overfitting to environment-specific patterns




2. 

Data augmentation exposes the model to diverse conditions during training










V-D Limitations of This Study



Despite promising results, this study has several limitations:





1. 

Small Absolute Dataset Size: Even with augmentation, the underlying dataset has only  400 unique samples. A larger dataset with more subjects, more environments, and more activities would be beneficial.




2. 

Limited Activity Set: Only three activities were recognized. Real-world applications require recognition of 10-20 different activities (sitting, standing, lying down, falling, etc.).




3. 

Single-Subject Evaluation: The dataset likely comes from a limited number of subjects. Performance on new subjects not seen during training may differ.




4. 

Offline Evaluation: All evaluations were performed offline on pre-collected data. Real-time performance (latency, throughput) was not evaluated.




5. 

No Ablation Studies: While we evaluated each improvement individually, we did not perform systematic ablation studies to quantify the contribution of each component.










V-E Future Work Directions



Based on these limitations, future work should focus on:





1. 

Larger Dataset Collection: Collect WiFi CSI data from multiple subjects in multiple environments over extended time periods.




2. 

Expanded Activity Set: Include more activities (falling, sitting, standing, lying, exercising) and transitions between activities.




3. 

Real-Time Deployment: Implement the ensemble model on embedded devices (Raspberry Pi, NVIDIA Jetson) and evaluate real-time performance.




4. 

Online Learning: Develop methods for models to adapt to new environments without complete retraining.




5. 

Privacy Preservation: Study the privacy implications of WiFi-based sensing and develop privacy-preserving techniques.




6. 

Multi-Modal Fusion: Combine WiFi sensing with other modalities (sound, vibration, thermal) for improved accuracy.












VI CONCLUSION



This paper proposed three main improvements for recognizing human activities using WiFi, specifically with the Wall-hack1.8k dataset.




First Improvement - Ensemble Methods: We trained five different CNN models (Deep CNN, Wide CNN, MobileNetV2, ResNet50V2, EfficientNetB0) and combined their results through soft voting. The ensemble achieved 94.87% test accuracy, showing superior results to the rest (MobileNetV2 at 94.21%) by 0.66%. Thus, establishing that ensemble learning effectively reduces performance variance in WiFi-based HAR.




Second Improvement - Data Augmentation: We applied aggressive data augmentation including time-warping (simulating different walking speeds), frequency masking (simulating signal interference), and noise addition (simulating environmental variations). Data augmentation significantly improved Random Forest performance from 60% to 95%, a remarkable 35% gain. This shows that data augmentation is essential for small datasets and can make traditional ML competitive with deep learning.




Third Improvement - Cross-Scenario Evaluation: We systematically evaluated the generalization of the model under three conditions: baseline (LOS→LOS), cross-scenario (LOS→NLOS), and cross-antenna (Biquad→PIFA). The model showed excellent generalization with minimal accuracy drops of only 1.37% for cross-scenario and 2.07% for cross-antenna. This exhibits that our proposed approach is substantial to environmental changes and hardware variations.




Overall, our contributions advanced the state-of-the-art in WiFi-based HAR by providing a practical, generalizable solution that addresses three key challenges facing real-world implementation. The strong performance of ensemble model under different conditions suggests that WiFi-based HAR is ready for pilot deployment in smart homes, healthcare facilities, and security systems.




Future work will focus on larger datasets, more activities, real-time deployment, and continuous learning to adapt to individual users and changing environments.






Acknowledgment



The authors express honest gratitude to Dr. Muhammad Khurram Shahzad for his invaluable guidance, mentorship, and support throughout this project. His expertise in machine learning and IoT systems was instrumental in shaping this research.




We also thank the National University of Sciences and Technology (NUST), Islamabad, and the School of Electrical Engineering and Computer Science (SEECS) for providing the research facilities, computational resources, and academic environment that made this work possible.




Finally, we acknowledge the creators of the Wallhack1.8k dataset for making their data publicly available, enabling reproducible research in WiFi-based sensing.






References



      
[1]
 Q. Pu, S. Gupta, S. Gollakota, and S. Patel, ”Whole-home gesture recognition using wireless signals,” in Proc. ACM MobiCom, 2013, pp. 27-38.



      
[2]
 Y. Wang, K. Wu, and L. M. Ni, ”WiFall: Device-free fall detection by wireless networks,” in Proc. IEEE INFOCOM, 2014, pp. 271-279.



      
[3]
 L. Guo, L. Wang, C. Lin, J. Liu, and B. Lu, ”WiAR: A public dataset for WiFi-based activity recognition,” IEEE Access, vol. 7, pp. 154935-154945, 2019.



      
[4]
 S. Yousefi, H. Narui, S. Dayal, S. Ermon, and S. Valaee, ”A survey on behavior recognition using WiFi channel state information,” IEEE Communications Surveys & Tutori
  - rev_ev_96c832736b03720967584007 · wrk_dab35a4892174291119dd1ae · parsed_cfc403f804314e254b50012f [40000, 42186): als, vol. 19, no. 2, pp. 1322-1350, 2017.



      
[5]
 M. Sandler, A. Howard, M. Zhu, A. Zhmoginov, and L. C. Chen, ”MobileNetV2: Inverted residuals and linear bottlenecks,” in Proc. IEEE CVPR, 2018, pp. 4510-4520.



      
[6]
 T. G. Dietterich, ”Ensemble methods in machine learning,” in Proc. International Workshop on Multiple Classifier Systems, 2000, pp. 1-15.



      
[7]
 K. He, X. Zhang, S. Ren, and J. Sun, ”Deep residual learning for image recognition,” in Proc. IEEE CVPR, 2016, pp. 770-778.



      
[8]
 M. Tan and Q. Le, ”EfficientNet: Rethinking model scaling for convolutional neural networks,” in Proc. ICML, 2019, pp. 6105-6114.



      
[9]
 L. Breiman, ”Random forests,” Machine Learning, vol. 45, no. 1, pp. 5-32, 2001.



      
[10]
 C. Shorten and T. M. Khoshgoftaar, ”A survey on image data augmentation for deep learning,” Journal of Big Data, vol. 6, no. 1, pp. 1-48, 2019.



      
[11]
 F. Adib, C. Hsu, H. Mao, D. Katabi, and F. Durand, ”Capturing the human figure through a wall,” ACM Transactions on Graphics, vol. 34, no. 6, pp. 1-13, 2015.



      
[12]
 D. Zhang, J. Huang, Y. Wang, Y. Zhang, and Y. Wang, ”A survey on WiFi sensing for human activity recognition,” IEEE Internet of Things Journal, vol. 7, no. 8, pp. 6732-6752, 2020.



      
[13]

M. Khuram Shahzad, L. Nkenyereye, and S. M. Riazul Islam,
“A Fuzzy System based Approach to Extend Network Lifetime for En-Route Filtering Schemes in WSNs,”
in Proc. International Conference on Computer and Applications Engineering (ICCAE), 2019, pp. 118–121.



      
[14]

M. Khuram Shahzad, D. T. Nguyen, V. V. Zalyubovskiy, and H. Choo,
“LNDIR: A Lightweight Non-Increasing Delivery-Latency Interval-Based Routing for Duty-Cycled Sensor Networks,”
International Journal of Distributed Sensor Networks,
vol. 14, no. 4, 2018.
@inproceedingsshahzad2019fuzzy,
author = Muhammad Khuram Shahzad and Lewis Nkenyereye and S. M. Riazul Islam,
title = A Fuzzy System based Approach to Extend Network Lifetime for En-Route Filtering Schemes in WSNs,
booktitle = Proceedings of the International Conference on Computer and Applications Engineering (ICCAE),
year = 2019,
pages = 118–121




    




  - rev_ev_80480a3e3c153aff6cc99135 · wrk_326b8a5cdd0ac90a4e4ce363 · parsed_0862a83aea3f68136ffc5ed8 [0, 8000): 
\corraddr
Email: abeer_brery@aswu.edu.eg, mahmoud.fakhry@ufv.es.



\editor
Xuesong Zhai



Multilevel neural networks with dual-stage feature fusion for human activity recognition



Abeer FathAllah Brery\corrauth

Affiliation: 1,

  
Ascensión Gallardo-Antolín

  
Israel Gonzalez-Carrasco and Mahmoud Fakhry\corrauth

Affiliation: 3,

Address: \addr\affilnum1Departamento de Informática, Universidad Carlos III de Madrid, Avenida de la Universidad, 30, Leganés, Madrid, 28911, Spain
\addr\affilnum2Departamento de Teoría de la Señal y Comunicaciones, Universidad Carlos III de Madrid, Avenida de la Universidad, 30, Leganés, Madrid, 28911, Spain
\addr\affilnum3CEIEC, Universidad Francisco de Vitoria, Ctra.M-515 Pozuelo-Majadahonda Km.1, 800, Pozuelo de Alarcón, Madrid, 28223, Spain



Abstract

    
Human activity recognition (HAR) refers to the process of identifying human actions and activities using data collected from sensors. Neural networks, such as convolutional neural networks (CNNs), long short-term memory (LSTM) networks, convolutional LSTM, and their hybrid combinations, have demonstrated exceptional performance in various research domains. Developing a multilevel individual or hybrid model for HAR involves strategically integrating multiple networks to capitalize on their complementary strengths. The structural arrangement of these components is a critical factor influencing the overall performance. This study explores a novel framework of a two-level network architecture with dual-stage feature fusion: late fusion, which combines the outputs from the first network level, and intermediate fusion, which integrates the features from both the first and second levels. We evaluated  15  different network architectures of CNNs, LSTMs, and convolutional LSTMs, incorporating late fusion with and without intermediate fusion, to identify the optimal configuration. Experimental evaluation on two public benchmark datasets demonstrates that architectures incorporating both late and intermediate fusion achieve higher accuracy than those relying on late fusion alone. Moreover, the optimal configuration outperforms baseline models, thereby validating its effectiveness for HAR.

  


keywords
human activity recognition; HAR; CNN; LSTM; convolutional LSTM; USC-HAD dataset; UCI-HAR dataset



1 Introduction



Human activity recognition (HAR) plays a crucial role in numerous domains, including healthcare monitoring, security systems, intelligent environments, and surveillance applications, where accurate interpretation of human movements is critical [1, 2]. In recent years, deep learning models have significantly advanced the field by eliminating the need for manual feature engineering and achieving high classification performance through the automatic extraction of complex, discriminative features from raw sensor data. Despite the proliferation of various deep learning architectures for HAR, a systematic and comprehensive evaluation of their comparative performance is often lacking [3, 4]. Such assessments are crucial for understanding the strengths and limitations of each model and their generalizability, scalability, and applicability to different types of sensor data, activity categories, and deployment environments in the real world. A thorough comparative analysis can guide researchers and practitioners in selecting the most suitable models for specific HAR scenarios, ultimately contributing to the advancement and practical implementation of robust systems.




Among deep learning models, convolutional neural network (CNN) and long short-term memory (LSTM) architectures are the most widely used. Hybrid models are often designed to outperform individual models by offering benefits such as reduced computation time and the capability to leverage data from various sensor positions [5]. The ability of CNN-LSTM hybrid models to capture both spatial and temporal dependencies is typically achieved by using CNN layers for feature extraction from the input data, followed by LSTM layers for sequence modeling. The process of merging features from different layers or modalities, known as feature fusion, has been explored in recent models and is commonly implemented using operations such as addition or concatenation [6].




A comprehensive review of deep learning models used in smartphone and wearable sensor-based recognition systems was provided in [5]. These include models such as CNNs, LSTMs, and various hybrid architectures, each of which is discussed in terms of its unique characteristics, strengths, and limitations. In [7], a heterogeneous convolution approach divides the kernels in a CNN into two groups: one that recalibrates the other group. Dynamic CNN introduces dynamic kernels with attention that adapt weights [8], and deep convolution constructs an ensemble stream employing late fusion [9]. In [10], the authors introduced multiscale hierarchical CNNs that incorporate adaptive feature fusion and dynamic channel selection based on LSTM. Hybrid CNN-LSTM models, as proposed in [11, 12], are designed to capture spatio-temporal dynamics across multiple sensors. These models can identify key feature embeddings by incorporating self-attention mechanisms into their architecture.




The hierarchical deep LSTM (H-LSTM) model introduced in [13] uses the characteristics of the time-frequency domain for HAR. A multi-head CNN architecture was proposed in [14], where three parallel CNNs processed data from different sensors. The outputs were concatenated and passed through the LSTM and dense layers of the model. In [15], CNN and LSTM models were evaluated for HAR applications. The raw signals were preprocessed using a Butterworth filter, and nine features were extracted per 128-sample window. The study in [16] proposed a CNN combined with LSTM to extract features and capture temporal dependencies from accelerometer and gyroscope data. Finally, in [17], a multilevel feature fusion strategy was introduced for multidimensional HAR. This approach employs a multi-head CNN for visual input and a CNN-LSTM combination to extract temporal features from multisensor time-series data. The architecture incorporates three CNN branches with a channel attention module to enhance the representation of the channel and spatial characteristics.




This study investigates two-level network architectures that employ a feature fusion strategy to integrate features from the same or different network levels for HAR. The experiments explore different combinations of CNN, LSTM, and convolutional LSTM (CLSTM) [18]. CLSTM differs from conventional CNN-LSTM architectures by integrating convolutional operations directly into the recurrent structure, thereby forming a unified spatio-temporal architecture. This study is the first to apply CLSTM in individual and hybrid configurations for HAR applications.






2 Datasets



The rapid growth of wearable technology has allowed the development of various HAR datasets; however, challenges in standardization, sharing, and accessibility often limit their reusability and reproducibility [19]. Choosing an appropriate dataset for a given HAR task involves considering multiple factors, such as the number of participants, the variety of activities, sensor modalities, and the recording environment. To evaluate the performance of the different models and ensure broad applicability and benchmark performance, we selected two well-established and widely used datasets: the USC-HAD dataset [20] and the UCI-HAR dataset [21]. These datasets encompass daily living activities and offer diverse activity labels and robust sensor configurations that are suitable for evaluating deep models.




2.1 USC-HAD



The University of Southern California Human Activity Dataset (USC-HAD) is a resource for research on human activity in the ubiquitous computing community [20]. This dataset includes  14  subjects and  12  daily activities, with sensor hardware attached to the right fron
  - rev_ev_e475db35df91af6cb4aaa28f · wrk_326b8a5cdd0ac90a4e4ce363 · parsed_0862a83aea3f68136ffc5ed8 [8000, 16000): t hip of the subjects. Sensor recordings are the most basic and common human activities, including walking, running, jumping, sitting, sleeping, and using an elevator. To capture variations in activity, each subject was asked to perform  5  trials for each activity on different days at various indoor and outdoor locations. They used the so-called MotionNode to capture activity signals and build a dataset, which is a multimodal sensor that integrates a three-axis accelerometer, three-axis gyroscope, and three-axis magnetometer at a sampling rate of  100  Hz. The USC-HAD dataset provides a controlled yet diverse representation of real-world activities, making it a valuable benchmark for evaluating HAR model performance.






2.2 UCI-HAR



The University of California Irvine (UCI-HAR) collected this dataset from recordings of  30  subjects performing  6  activities while carrying a smartphone mounted with embedded inertial sensors [21]. Each participant was instructed to follow an activity protocol while wearing a Samsung Galaxy S II smartphone mounted on their waists. The six selected activities were standing, sitting, lying down, walking, walking downstairs, and walking upstairs. They collected triaxial linear acceleration and angular velocity signals using a phone accelerometer and gyroscope at a sampling rate of  50  Hz. The time signals were sampled in sliding windows with a fixed width of  2.56  s and  50\%  overlap. A feature vector consists of the mean, correlation, signal magnitude area, autoregression coefficients, energy of different frequency bands, frequency skewness, and the angles between vectors. A total of  561  features were extracted to describe each activity. Due to its structured design and rich feature set, the UCI-HAR dataset has become a widely used benchmark for evaluating the effectiveness of machine learning and deep learning models in HAR research.








3 Proposed methodology



The block diagram presented in Figure 1 depicts the architecture of the proposed model, which incorporates a feature fusion approach and preprocessing frequency filter. Initially, raw sensor data undergo filtering and normalization to ensure that the model processes low-frequency signals with a zero mean and unit norm. The normalized accelerometer signals, which consisted of three channels, were fed into the first neural network. In parallel, the three-channel normalized gyroscope signals follow a separate but identical processing path to feed another network. The outputs from these two networks are then merged through concatenation to generate either a one- or two-dimensional multichannel feature map. This fusion strategy enables the model to learn high-level representations by integrating complementary information from both accelerometer and gyroscope data.



 Refer to caption 
Figure 1: Block diagram of the proposed network architecture.


Subsequently, the feature maps are processed by a second neural network, which introduces an additional abstraction layer into the learned features. To further refine the extracted features, global average pooling is applied to the outputs of both the first and second networks. This operation produces compact yet informative representations by summarizing spatial information. The resulting pooled features are then combined in a concatenation layer to form a unified one-dimensional feature vector that integrates information from both network stages. Finally, the feature vector is processed by a dense layer, followed by a classification softmax layer, to enable effective and nuanced activity recognition.




To optimize the architecture selection, we systematically evaluated multiple configurations for both the first and second networks, selected from the CNN, LSTM, and convolutional LSTM architectures, each implemented in one- and two-dimensional forms. In addition, we investigated the impact of internal feature fusion strategies by comparing models that employed single- or dual-stage fusion mechanisms. This comprehensive evaluation was designed to identify the most effective neural network configuration for optimizing feature integration and improving the ability of the model to accurately recognize HAR based on raw sensor data.




Deep neural networks have emerged as powerful models for learning representations from complex data. Each architecture exhibits unique characteristics tailored to specific tasks, from foundational feedforward networks to more sophisticated CNNs and RNNs, such as LSTM. CNNs excel at extracting spatial hierarchies from images, whereas LSTMs capture the temporal dependencies in sequential data. In addition, novel architectures have pushed the boundaries of representation learning to structured and relational data. The design of each architecture, including the layer types, activation functions, and connectivity patterns, profoundly affects its expressivity and computational efficiency.




3.1 Convolutional neural networks (CNNs)



Despite challenges such as limited data on group activities, high computational resource demands, data privacy concerns, and edge computing limitations, CNN-based models remain suitable for accurate and efficient HAR system applications [22]. CNNs can learn highly abstracted object features and are suitable for image analysis and recognition [23]. However, the CNN model also has a layer that can learn the features of sequential data with multiple variables. A typical CNN model comprises a convolutional layer followed by a smoothing rectified linear unit (ReLU), pooling, and batch normalization layers. The convolutional layer is the main component of the CNN, which operates on the principle of sliding windows to reduce computational complexity. In this layer, a kernel filter is used to extract features from the input data. For a given 2D single-channel input matrix  Y  and 2D convolutional filter  H , the output of the convolution operation at position  (i,j)  is




	
 Z(i,j)=\sum_{m=0}^{H_{f}-1}\sum_{n=0}^{W_{f}-1}Y(i+m,j+n)H(m,n)+b, 	
	
(1)	


where  Y(i,j)  denotes the input feature map,  H(m,n)  is the convolutional filter, and  b  is the bias. For an input  Y  of size  H_{\text{in}}\times W_{\text{in}}\times C_{\text{in}}  and a filter  H  of size  H_{\text{f}}\times W_{\text{f}}\times C_{\text{f}}  with stride  S_{H}\times S_{W}  and padding  P , the output  Z  is of size given by




	
 H_{\text{out}}=\frac{H_{\text{in}}-H_{\text{f}}+2P}{S_{H}}+1,W_{\text{out}}=\frac{W_{\text{in}}-W_{\text{f}}+2P}{S_{W}}+1,~and~C_{\text{out}}=C_{\text{f}}. 	
	
(2)	





The next layer is the pooling layer, which is designed to reduce the size of the feature map and extract dominant features for efficient model training. Several types of pooling operations exist, including max-pooling and average pooling. The batch normalization layers apply a transformation that maintains the output mean close to  0  and a standard deviation close to  1 .






3.2 Long short-term memory (LSTM) network



LSTM is a special type of RNN that was developed to overcome the weakness of RNN, which cannot learn long-term dependence [24]. LSTM consists of memory blocks called cells, which have two states: cell and hidden states. Cells in LSTM are used to make decisions by storing or ignoring information regarding the forget, input, and output gates of the model. The LSTM operates in three stages: In the first stage, the network works with the forget gate to determine the information that must be ignored or stored in the cell states. The calculation starts by considering the input at the current time step  X_{t}  and the previous value of the hidden state  H_{t-1}  using the sigmoid function  \sigma , such as




	
 f_{t}=\sigma(W_{f}[X_{t},H_{t-1}]+b_{f}), 	
	
(3)	


where  W_{f}  and  b_{f}  denote the weight and bias of the forget gate, respectively. In the second phase, the network converts the old cell state  C_{t-1}  into the new cell state  C_{t} . This process selects new inform
  - rev_ev_5bfed5831f414f84f26f5f00 · wrk_326b8a5cdd0ac90a4e4ce363 · parsed_0862a83aea3f68136ffc5ed8 [16000, 24000): ation in the long-term memory (cell state). To obtain the new cell state value, the calculation process considers the reference values from the forget, input, and cell update gates, as follows:




	
 i_{t}=\sigma(W_{i}[X_{t},H_{t-1}]+b_{i}) 	
	
(4)	





	
 C_{t}=f_{t}\circ C_{t-1}+i_{t}\circ\text{tanh}(W_{c}[X_{t},H_{t-1}]+b_{c}) 	
	
(5)	


where  i_{t} ,  W_{i} , and  b_{i}  denote the output, weight, and bias of the input gate, respectively.  W_{c}  and  b_{c}  denote the weights and biases of the cell states, respectively. The symbol  \circ  denotes a point product operation. Once the cell status update is completed, the final step is to determine the value of the hidden state  H_{t} . This process aims for the hidden state to act as a memory, containing information about previous data, and to be used for making predictions. To determine the value of the hidden state, the calculation must have the reference value of the new cell state  C_{t}  and the output gate  o_{t}  in terms of the weights  W_{o}  and the bias  b_{o}  of the output gate, such as




	
 o_{t}=\sigma(W_{o}[X_{t},H_{t-1}]+b_{o}), 	
	
(6)	





	
 H_{t}=o_{t}\circ\text{tanh}(C_{t}). 	
	
(7)	







3.3 Convolutional LSTM (CLSTM)



Building upon the recurrent framework of LSTM, convolutional LSTM (CLSTM) distinguishes itself by employing convolution operations instead of internal matrix multiplications [18]. This architectural shift enables the CLSTM to process data while preserving its spatial dimensions (as illustrated in Figure 2), avoiding the reduction to a flat feature vector that is characteristic of the standard LSTM. This spatial retention is particularly advantageous for tasks involving grid-like data, such as images and video frames. Formally,




	
	
 \displaystyle f_{t}=\sigma(W_{f}*[X_{t},H_{t-1}]+b_{f}), 	
	
(8)	


	
	
 \displaystyle i_{t}=\sigma(W_{i}*[X_{t},H_{t-1}]+b_{i}), 	
	
(9)	


	
	
 \displaystyle C_{t}=f_{t}\circ C_{t-1}+i_{t}\circ\text{tanh}(W_{c}*[X_{t},H_{t-1}]+b_{c}), 	
	
(10)	


	
	
 \displaystyle o_{t}=\sigma(W_{o}*[X_{t},H_{t-1}]+b_{o}), 	
	
(11)	


	
	
 \displaystyle H_{t}=o_{t}\circ\text{tanh}(C_{t}), 	
	
(12)	


where * denotes the convolution operator. Integrating convolutional operations within the memory cell and gate computations in a neural network is a significant advancement in its ability to autonomously capture spatial hierarchies and patterns in the input data. This architectural enhancement enables the network to learn local patterns and correlations within the data, thereby fostering a nuanced understanding of spatial context. Convolutional operations within a memory cell facilitate the extraction of spatial features at different scales, thereby allowing the model to discern both fine- and coarse-grained spatial hierarchies. Additionally, the use of convolutional structures in gate computations helps the model selectively focus on relevant spatial information, promoting more effective and context-aware learning.



 Refer to caption 
Figure 2: Block diagram of convolutional LSTM network.




3.4 Global average pooling



Global Average Pooling (GAP) is a pooling operation used in convolutional neural networks (CNNs) that reduces the spatial dimensions of feature maps to a single value per channel. Unlike traditional pooling methods, such as max or average pooling, which partially reduce dimensionality, global average pooling collapses each feature map into a single number by taking the average of all elements in the feature map. Suppose we have a feature map tensor of shape  (H_{in},W_{in},C) , where  H_{in}  is the height of the input feature map,  W_{in}  is the width of the input feature map, and  C  is the number of channels. For each channel  c\in\{1,2,...,C\} , the GAP computes the average value across the spatial dimensions  H_{in}\times W_{in} . The output for each channel is given by




	
 y_{c}=\frac{1}{H_{in}\cdot W_{in}}\sum_{i=1}^{H_{in}}\sum_{j=1}^{W_{in}}x(i,j,c), 	
	
(13)	


where  x(i,j,c)  is the value at the position  (i,j)  in channel  c ,  y_{c}  is the resulting average scalar for channel  c . After applying the GAP, the spatial dimensions are reduced to  1\times 1 , and the output tensor has the shape  (1,1,C) , which can be interpreted as a vector of size  C . This operation typically aggregates spatial information to reduce the number of model parameters and prevent overfitting.








4 Experimental setup



The primary objective of this experimental analysis is to conduct a comprehensive ablation study to identify the optimal configurations for the initial and secondary networks. This evaluation is performed under late feature fusion settings, with and without the incorporation of intermediate feature fusion. The investigation involves exhaustively evaluating various architectural combinations, including CNN, LSTM, and CLSTM, while effectively ablating two key design choices: core architectural components and fusion strategies. Concurrently, training hyperparameters must be carefully tuned, as both architectural and parametric choices substantially influence classification performance. To provide a robust evaluation, the performance is assessed using metrics such as accuracy, enabling a comprehensive understanding of how different configurations behave under various conditions and datasets. Finally, the optimal model derived from this ablation study is benchmarked against state-of-the-art methods to validate its effectiveness.




4.1 Network implementation



Table 1 lists the key parameters governing the configuration of each network, providing essential insights into the critical choices required for effective optimization. These parameters directly influence the training dynamics and final model performance. Specifically, the table lists the optimization algorithm (ADAM), which controls how weights are updated during learning; the loss function (categorical cross-entropy), which is essential for quantifying the error between the predicted and true labels in classification tasks; and the batch size, which determines the number of samples processed before each internal model update. Understanding these settings is fundamental for reproducing and interpreting network behavior.




Table 1: Network implementation.



Parameter	
Value	




Raw sensor readings for USC-HAD	
 2\quad 1024\times 3 	


Raw sensor readings for UCI-HAR	
 2\quad 128\times 3 	


Input feature vector for UCI-HAR	
 1\quad 561\times 1 	


1D CNN & 1D CLSTM:	
	


no. filters	
 128 	


Filter length	
 16 	


Filter stride	
 8 	


Activation	
RelU	


2D CNN & 2D CLSTM:	
	


no. filters	
 128 	


Filter length	
 2\times 8 	


Filter stride	
 2\times 4 	


Activation	
RelU	


LSTM:	
	


no. units	
 128 	


Training:	
	


Optimizer	
ADAM	


Loss	
categorical crossentropy	


Batch size	
no. training examples/32	


no. epochs	
 500 	







4.2 Evaluation metrics



Two types of errors can arise: false negatives (FN), when activities belonging to a specific class are incorrectly classified as belonging to other classes, and false positives (FP), when activities from other classes are incorrectly identified as belonging to a specific class. True positives (TP) are activities correctly identified as belonging to the intended class, whereas true negatives (TN) are activities correctly classified as not belonging to that class. These values are crucial for calculating various classification metrics such as the accuracy [25], i.e.,




	
 \textbf{Accuracy}=\frac{TP+TN}{TP+TN+FP+FN}\%. 	
	
(14)	









5 Experiments and results



We used a  5 -fold data split, a widely adopted approach that balances computational efficiency with reliable performance estimates. The USC-HAD dataset was partitioned into five subsets, and the model was trained and evaluated five times, each time using a different subset as the test set and the remaining four as the training sets. With  14  subjects and  12  activities, this splitting produced  672  ( 80\% ) data re
  - rev_ev_dfb672db661e0100b85f8587 · wrk_326b8a5cdd0ac90a4e4ce363 · parsed_0862a83aea3f68136ffc5ed8 [24000, 32000): cordings for model training and  168  ( 20\% ) for testing. Each data recording comprised three vectors representing the measurements from the three-axis accelerometer and three vectors from the three-axis gyroscopes. The vector length is standardized to  1024  samples, which is achieved by truncating long vectors or replicating samples for shorter vectors. Figures 3 and 4 depict the average accuracy achieved by different network combinations evaluated with and without the intermediate feature fusion strategy.




Figure 3: Accuracy of different architectures on the raw sensor readings of the dataset USC-HAD with late feature fusion.


Figure 4: Accuracy of different architectures on the raw sensor readings of the dataset USC-HAD with late and intermediate feature fusion.


We conducted experiments using either raw sensor readings or commonly used feature vectors from the UCI-HAR dataset to characterize individual activities. The dataset, which contained six distinct activity classes, was partitioned into training and testing sets, resulting in  7352  data samples (either raw sensor readings or feature vectors) used for training the model and  2947  samples reserved for testing. Figures 5 and 6 present the test accuracy obtained using raw sensor readings across various combinations of network architectures evaluated using the two fusion strategies. They provide a visual comparison of how the integration of information at different processing stages affects overall classification performance. Table 2 summarizes the detailed accuracy results for each network combination on commonly used feature vectors, allowing for a more granular analysis of the configurations that yield the best recognition rates for the UCI-HAR dataset.




Figure 5: Accuracy of different architectures on the raw sensor readings of the dataset UCI-HAR with late feature fusion.


Figure 6: Accuracy of different architectures on the raw sensor readings of the dataset UCI-HAR with late and intermediate feature fusion.


Table 2: Accuracy ( \% ) on features of the dataset UCI-HAR.



First Net	
Second Net	
No intermediate	
With intermediate	




1D CNN	
1D CNN	
96.30	
96.75	


1D CNN	
LSTM	
94.52	
94.65	


1D CNN	
1D CLSTM	
95.76	
95.81	


LSTM	
LSTM	
89.40	
87.36	


LSTM	
1D CNN	
92.45	
92.00	


LSTM	
1D CLSTM	
93.80	
92.90	


1D CLSTM	
1D CLSTM	
95.75	
95.54	


1D CLSTM	
1D CNN	
95.33	
95.15	


1D CLSTM	
LSTM	
93.61	
92.91	





5.1 Discussion



Figures 3 and 4 show the accuracy of various architectures on the raw sensor readings of the USC-HAD dataset, highlighting the effectiveness of two-stage individual or hybrid networks with or without intermediate feature fusion. In general, fusion improves the accuracy for most network stage pairings; however, some combinations show only marginal improvements or even slight decreases in accuracy when fusion is applied. The highest accuracy of  94.40\%  is attained when both the first and second network stages are composed of 1D CNNs with intermediate fusion. The second and third-highest accuracies are achieved by architectures using individual 1D CLSTMs or a hybrid combination of LSTM and 1D CNN, both with fusion. Comparable accuracy is observed for models based on individual 1D CNNs, as well as hybrid combinations of 1D and 2D CNNs or LSTM with 2D CNN with no fusion.




Notably, architectures based on 1D operations (1D CNN, 1D CLSTM) consistently outperformed their 2D counterparts. This indicates that for the inertial measurement unit (IMU) data used in this study, which is fundamentally a one-dimensional temporal signal, 1D convolutions are more effective at extracting discriminative features. Although 2D architectures can learn intersensor correlations, they introduce additional complexity without a commensurate performance gain. This trade-off underscores the advantages of 1D models, which provide superior efficiency and accuracy for the target task.




Figures 5 and 6 show the accuracy of various models on the raw sensor readings of the UCI-HAR dataset, comparing the models with and without intermediate fusion. The results indicate that network architectures without fusion achieve accuracies ranging from  83\%  to  89\% , with the highest performance observed for a hybrid combination of LSTM and 2D CNN. Models that incorporate intermediate fusion generally exhibit enhanced accuracy compared to their non-fused counterparts, underscoring the advantages of combining complementary features extracted by different networks. The top-performing models achieve accuracies of  88.90\%  and  88.50\% , realized through the integration of LSTM with 2D CNN and 1D CNN with 2D CNN, respectively, using intermediate fusion.




Table 2 presents the accuracies of the different network architectures on the feature vectors of the UCI-HAR dataset. The highest overall accuracy of  96.75\%  is achieved when using a 1D CNN, followed by another 1D CNN with the intermediate layer enabled. In general, configurations involving 1D CNNs tend to outperform those involving LSTM or 1D CLSTM as the second stage, suggesting that the convolutional layers are more effective in capturing spatial features in this context. Additionally, the use of intermediate fusion slightly improves the accuracy across most configurations, except in cases involving LSTM as the second network, where it often leads to a reduced improvement. These results highlight the importance of network architecture and feature fusion in achieving optimal accuracy.






5.2 Comparison with state-of-the-art methods



To benchmark the performance of the proposed dual-stage fusion architecture, we compared it with several established and recent state-of-the-art (SOTA) methods from the literature on the two benchmark datasets. This comparison is crucial for validating the effectiveness and competitiveness of the proposed approach. Table 3 presents the classification accuracies of the different deep models.




The table includes performance results from a heterogeneous CNN (CNN+HC) that uses grouped kernels for recalibration [7], a hierarchical LSTM (H-LSTM) designed for time-frequency characteristics [13], and standard CNN-LSTM models that combine spatial and temporal feature extractors [12, 15, 11]. Furthermore, we compare against a more complex multi-head CNN-LSTM variant [14], which uses parallel CNNs for different sensors before temporal modeling, representing a strong and sophisticated baseline.




On the USC-HAD dataset, our proposed approach (a dual-stage 1D CNN with intermediate fusion) achieves the highest reported accuracy of  94.40\% , outperforming all existing methods, including the complex CNN+HC and various CNN-LSTM implementations. Similarly, for the UCI-HAR dataset, our model reaches an impressive accuracy of  96.75\% , surpassing not only H-LSTM and standard CNN-LSTM architectures but also the more advanced multi-head CNN-LSTM variant.




Notably, many of the compared methods only report results on one of the two datasets, whereas our model demonstrates consistent and superior performance across both. This underscores its strong generalization capability and robustness, validating the effectiveness of the proposed dual-stage feature fusion architecture against a range of SOTA benchmarks.




Table 3: Accuracy ( \% ) comparison.



Method	
USC-HAD	
UCI-HAR	




CNN+HC[7]	
90.67	
-	


H-LSTM[13]	
-	
91.65	


CNN-LSTM	
[12] 90.88	
[15] 92.83	


	
[11] 90.91	
[14] 95.76	


Proposed	
94.40	
96.75	









6 Conclusions and future work



This study systematically explored a human activity recognition (HAR) system that employs late and intermediate feature fusion within individual and hybrid deep neural network models. Through a comprehensive ablation study, we evaluated the impact of architectural components (CNN, LSTM, CLSTM) and fusion strategies across  15  different network configurations. By integrating multimodal data from multiple sensors and combining features across different netw
  - rev_ev_3463de9f2b63f94511da0e2e · wrk_326b8a5cdd0ac90a4e4ce363 · parsed_0862a83aea3f68136ffc5ed8 [32000, 40000): ork levels, the proposed methodology investigates the structures of various architectures. The experimental results on the two benchmark HAR datasets demonstrated the superiority of convolutional modeling using CNNs and convolutional LSTMs over linear modeling using LSTMs. Moreover, our comprehensive evaluation revealed that 1D architectural components (1D CNN and 1D CLSTM) were consistently more effective than 2D components for processing the inherent temporal structure of IMU sensor data, achieving the highest accuracy with greater parameter efficiency. Furthermore, the ablation study conclusively demonstrated that fusing features at an intermediate stage consistently enhanced the classification accuracy over using late fusion alone. Finally, benchmarking against state-of-the-art methods confirmed that our optimal model (dual 1D CNNs with intermediate fusion) achieved superior performance on both datasets, highlighting its effectiveness and generalizability.




This study established a strong baseline using concatenation for its simplicity and effectiveness in our architectural investigation. Future research will explore more sophisticated, adaptive feature fusion mechanisms, such as attention-based fusion, to dynamically weight the contributions from different sensors and network levels, potentially further boosting performance and robustness. Furthermore, although the proposed dual-stage architecture demonstrates high accuracy, its computational complexity presents a challenge for deployment on low-power edge computing devices. Therefore, future work will focus on optimizing this framework using techniques such as model pruning, quantization, and neural architecture search to reduce its memory footprint and latency, facilitating its application in real-time HAR systems.






Use of AI tools declaration



The authors declare that they have not used Artificial Intelligence (AI) tools in the creation of this article.






Conflict of interest



The authors declare there is no conflicts of interest.






References



      
[1]

S. G. Dhekane, T. Ploetz, Transfer learning in human activity recognition:
a survey, arXiv: 2401.10185. \doilinkhttps://doi.org/10.48550/arXiv.2401.10185



      
[2]

V. Soni, S. Jaiswal, V. B. Semwal, B. Roy, D. K. Choubey, D. K. Mallick,
An enhanced deep learning approach for smartphone-based human activity
recognition in ioht, In Machine learning, image processing, network
security and data sciences: select proceedings of 3rd international
conference on MIND 2021, Singapore: Springer, 2023, 505–516. \doilinkhttps://doi.org/10.1007/978-981-19-5868-7_37



      
[3]

S. Saini, A. Juneja, A. Shrivastava, Human activity recognition using
deep learning: past, present and future, Proceedings of 1st International Conference on Intelligent Computing and Research Trends (ICRT), 2023, 1–6. \doilinkhttps://doi.org/10.1109/ICRT57042.2023.10146621



      
[4]

S. Mekruksavanich, A. Jitpattanakul, The deep learning-based
human activity recognition using smart wearable sensors: a tutorial, ReBICTE,
8 (2022), 1. \doilinkhttps://doi.org/10.22667/ReBiCTE.2022.02.28.001



      
[5]

E. Ramanujam, T. Perumal, S. Padmavathi, Human activity recognition with
smartphone and wearable sensors using deep learning techniques: a review,
IEEE Sens. J., 21 (2021), 13029–13040. \doilinkhttps://doi.org/10.1109/JSEN.2021.3069927



      
[6]

K. He, X. Zhang, S. Ren, J. Sun, Deep residual learning for image
recognition, Proceedings of IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2015, 770–778. \doilinkhttps://doi.org/10.1109/CVPR.2016.90



      
[7]

C. Han, L. Zhang, Y. Tang, W. Huang, F. Min, J. He, Human activity
recognition using wearable sensors by heterogeneous convolutional neural
networks, Expert Syst. Appl., vol. 198 (2022), 116764. \doilinkhttps://doi.org/10.1016/j.eswa.2022.116764



      
[8]

Y. Li, J. Wu, W. Li, A. Fang, W. Dong, Temporal-spatial dynamic
convolutional neural network for human activity recognition using wearable
sensors, IEEE Trans. Instrum. Meas., 72 (2023), 2516912. \doilinkhttps://doi.org/10.1109/TIM.2023.3279908



      
[9]

J. Sena, J. Barreto, C. Caetano, G. Cramer, W. R. Schwartz, Human
activity recognition based on smartphone and wearable sensors using
multiscale dcnn ensemble, Neurocomputing, 444 (2021), 226–243. \doilinkhttps://doi.org/10.1016/j.neucom.2020.04.151



      
[10]

Q. Huang, W. Xie, C. Li, Y. Wang, Y. Liu, Human action recognition based
on hierarchical multi-scale adaptive conv-long short-term memory network,
Appl. Sci., 13 (2023), 10560. \doilinkhttps://doi.org/10.3390/app131910560



      
[11]

M. Sethi, M. Yadav, M. Singh, P. G. Shambharkar, Attnhar: human activity
recognition using data collected from wearable sensors, Proceedings of 6th
International Conference on Information Systems and Computer Networks
(ISCON), 2023, 1–6. \doilinkhttps://doi.org/10.1109/ISCON57294.2023.10112183



      
[12]

S. P. Singh, M. K. Sharma, A. Lay-Ekuakille, D. Gangwar, S. Gupta, Deep
convlstm with self-attention for human activity decoding using wearable
sensors, IEEE Sens. J., 21 (2021), 8575–8582. \doilinkhttps://doi.org/10.1109/JSEN.2020.3045135



      
[13]

L. Wang, R. Liu, Human activity recognition based on wearable sensor using
hierarchical deep lstm networks, Circuits Syst. Signal
Process., 39 (2020), 837–856. \doilinkhttps://doi.org/10.1007/s00034-019-01116-y



      
[14]

W. Ahmad, M. Kazmi, H. Ali, Human activity recognition using multi-head
cnn followed by lstm, Proceedings of 15th International Conference on Emerging
Technologies (ICET), 2019, 1–6. \doilinkhttps://doi.org/10.1109/ICET48972.2019.8994412



      
[15]

R. Kolkar, V. Geetha, Human activity recognition in smart home using deep
learning techniques, Proceedings of 13th International conference on
information & communication technology and system (ICTS), 2021, 230–234. \doilinkhttps://doi.org/10.1109/ICTS52701.2021.9609044



      
[16]

J. X. Goh, K. M. Lim, C. P. Lee, 1d convolutional neural network with
long short-term memory for human activity recognition, Proceedings of IEEE
International Conference on Artificial Intelligence in Engineering and
Technology (IICAIET), 2021, 1–6. \doilinkhttps://doi.org/10.1109/IICAIET51634.2021.9573979



      
[17]

M. M. Islam, S. Nooruddin, F. Karray, G. Muhammad, Multi-level feature
fusion for multimodal human activity recognition in internet of healthcare
things, Inform. Fusion, 94 (2023), 17–31. \doilinkhttps://doi.org/10.1016/j.inffus.2023.01.015



      
[18]

X. Shi, Z. Chen, H. Wang, D. Y. Yeung, W.-K. Wong, W. chun Woo,
Convolutional lstm network: a machine learning approach for precipitation
nowcasting, Proceedings of 29th Annual Conference on Neural Information Processing Systems, 2015, 802-810.



      
[19]

G. Alam, I. McChesney, P. Nicholl, J. Rafferty, Open data sets in human
activity recognition research-issues and challenges: a review, IEEE
Sens. J., 23 (2023), 26952–26980. \doilinkhttps://doi.org/10.1109/JSEN.2023.3317645



      
[20]

M. Zhang, A. A. Sawchuk, Usc-had: a daily activity dataset for ubiquitous
activity recognition using wearable sensors, Proceedings of the 2012 ACM Conference on Ubiquitous Computing, 2012, 1036–1043. \doilinkhttps://doi.org/10.1145/2370216.2370438



      
[21]

D. Anguita, A. Ghio, L. Oneto, X. Parra, J. L. Reyes-Ortiz, A public
domain dataset for human activity recognition using smartphones, Proceedings of European Symposium on Artificial Neural Networks, Computational Intelligenceand Machine Learning, 2013, 437–442.



      
[22]

M. M. Islam, S. Nooruddin, F. Karray, G. Muhammad, Human activity
recognition using tools of convolutional neural networks: A state of the art
review, data sets, challenges, and future prospects, Comput.
Biol. Med., 149 (2022), 106060. \doilinkhttps://doi.org/10.1016/j.compbiomed.2022.106060



      
[23]

A. Ghosh, A. Sufian, F. Sultana, A. Chakrabarti, D. De, Fu
  - rev_ev_579fbd54555aefd7a9b29277 · wrk_29b690ef0ff8859bce0abd13 · parsed_74bfd7a5f7e3b68831145c03 [0, 8000): 
Federated Action Recognition for Smart Worker Assistance Using FastPose


Thanks: This work was funded by the Carl Zeiss Stiftung, Germany under the Sustainable Embedded AI project (P2021-02-009).



Vinit Hegiste

Affiliation: Chair of Machine Tools and Control Systems

RPTU Kaiserslautern-Landau

Kaiserslautern, Germany 

0000-0001-6944-1988

  
Vidit Goyal

Affiliation: Chair of Machine Tools and Control Systems

RPTU Kaiserslautern-Landau

Kaiserslautern, Germany 

0009-0007-8447-4666

  
Tatjana Legler

Affiliation: Chair of Machine Tools and Control Systems

RPTU Kaiserslautern-Landau

Kaiserslautern, Germany 

0000-0002-7297-0845

  
Martin Ruskowski

Affiliation: Innovative Factory Systems (IFS)

German Research Center for Artificial Intelligence (DFKI)

Kaiserslautern, Germany 

0000-0002-6534-9057



Abstract

    
In smart manufacturing environments, accurate and real-time recognition of worker actions is essential for productivity, safety, and human–machine collaboration. While skeleton-based human activity recognition (HAR) offers robustness to lighting, viewpoint, and background variations, most existing approaches rely on centralized datasets, which are impractical in privacy-sensitive industrial scenarios. This paper presents a federated learning (FL) framework for pose-based HAR using a custom skeletal dataset of eight industrially relevant upper-body gestures, captured from five participants and processed using a modified FastPose model. Two temporal backbones, an LSTM and a Transformer encoder, are trained and evaluated under four paradigms: centralized, local (per-client), FL with weighted federated averaging (FedAvg), and federated ensemble learning (FedEnsemble). On the global test set, the FL Transformer improves over centralized training by +12.4 percentage points, with FedEnsemble delivering a +16.3 percentage points gain. On an unseen external client, FL and FedEnsemble exceed centralized accuracy by +52.6 and +58.3 percentage points, respectively. These results demonstrate that FL not only preserves privacy but also substantially enhances cross-user generalization, establishing it as a practical solution for scalable, privacy-aware HAR in heterogeneous industrial settings.

  



Index Terms: 
Federated learning, smart manufacturing, skeleton-based human activity recognition, federated action recognition, federated ensemble learning




I Introduction



In smart industrial environments, real-time recognition of worker actions plays a crucial role in enhancing productivity, ensuring safety, and enabling intelligent assistance systems. Skeleton-based action recognition has proved to be a robust alternative to RGB-based methods due to its invariance to lighting conditions, viewpoint changes, and background clutter [1, 2]. Using skeletal keypoints for human activity recognition (HAR) is well established, reducing input dimensionality and focusing on motion dynamics. Recent models often extract 2D pose sequences via OpenPose [3], YOLOv8-Pose [4], FastPose [5], or BlazePose [6], and feed them into temporal architectures such as long short-term memory (LSTM) networks and vision transformers (ViTs) [7, 2].




LSTM networks have shown strong performance in modeling temporal dependencies in joint sequences [8, 9], while transformer-based architectures have gained popularity for their ability to model long-range interactions without recurrence [7]. However, training such models typically assumes access to large, centralized datasets. In industrial settings, action data is often collected from multiple sites or workers, each with potentially sensitive information. Centralizing such data not only poses logistical challenges but also raises significant privacy concerns, especially in safety-critical applications.




Federated learning (FL) addresses these challenges by enabling decentralized model training without transferring raw data [10]. Instead, clients train local models on their private data and share only model updates with a central aggregator. This paradigm is particularly suitable for smart worker assistance systems, where data is inherently distributed and heterogeneous, and privacy-preserving solutions are crucial for deployment [11].
Although several studies have explored FL for action recognition, most rely on simulated environments and public datasets. For example, Guo et al. [12] introduced FSAR, which combines adaptive topology learning with knowledge distillation to enhance FL performance on skeleton-based action recognition. Tu et al. [13] proposed FedFSLAR, focusing on few-shot federated action recognition using 3D-CNNs. However, these approaches neither utilize custom industrial datasets nor simulate realistic client distributions representative of worker-specific variability in manufacturing environments.



 Refer to caption 
Fig. 1: Overview of federated learning for skeleton-based human action recognition in smart manufacturing environments.


This work addresses these gaps by introducing a custom skeleton-based dataset of eight industrially relevant upper-body gestures, captured from five participants. Pose data is extracted using a modified FastPose model, and models are trained using both LSTM and vision transformer architectures over sliding windows of 20 frames. Each participant’s data is treated as a distinct client dataset, enabling realistic FL evaluation under client heterogeneity.




The key contributions of this paper are as follows:


1. 

We present a novel federated action recognition use case using a custom skeletal dataset tailored for smart worker assistance in industrial settings.




2. 

We implement and evaluate two temporal models, LSTM and vision transformers under centralized, client local training, FL and FedEnsemble learning paradigms.




3. 

We assess all models on a unified global test set compiled from held-out data of all participants, enabling a fair evaluation of generalization performance under client data heterogeneity.




4. 

We also test all models on an unseen external participant to evaluate their generalization ability under domain shift, providing practical insight into deployment feasibility.








Our objective is to develop a federated global model that generalizes across all participating clients and retains strong performance on heterogeneous, client-specific data, all while respecting privacy constraints and realistic industrial deployment conditions.






II Related Work



Skeleton-based human action recognition (HAR) has emerged as a robust alternative to RGB-based approaches, offering compact and interpretable pose representations that are resilient to variations in lighting, background, and viewpoint [1, 2]. This modality is particularly valuable in privacy-sensitive domains such as smart manufacturing, where visual data cannot be easily shared. HAR pipelines typically begin with pose estimation, extracting 2D or 3D joint coordinates from video frames. Classical methods like OpenPose [3] introduced part affinity fields for multi-person keypoint detection, while later models such as FastPose [5] and BlazePose [6] improved efficiency for edge deployment. Recent solutions like YOLOv8-Pose [4] unify object detection and pose estimation for real-time applications.




II-A Skeleton-Based Action Recognition



Earlier approaches to skeleton-based HAR relied on handcrafted features such as joint angles and motion trajectories [2], but these lacked robustness across subjects and viewpoints. Deep learning methods, particularly recurrent neural networks (RNNs) and long short-term memory (LSTM) models, advanced the field by modeling temporal dynamics directly from raw keypoints. Du et al. [8] proposed a hierarchical RNN to learn part-wise motion patterns, while Liu et al. [9] introduced GCA-LSTM with attention mechanisms to emphasize salient joints. Graph convolutional networks (GCNs) further improved performance by modeling the human skeleton as a spatio-tem
  - rev_ev_781ec51f3d5d9c68e1b1c635 · wrk_29b690ef0ff8859bce0abd13 · parsed_74bfd7a5f7e3b68831145c03 [8000, 16000): poral graph, enabling structured reasoning across joints. Although not the focus of this work, GCNs remain a popular alternative to sequential models.




Recently, transformer-based models have gained traction due to their ability to capture long-range dependencies in a parallelized manner. Plizzari et al. [7] introduced a spatio-temporal transformer for joint and motion encoding, Aksan et al. [14] developed SLRFormer for sign language recognition, and Mehmood et al. [15] proposed ST-RTR to model relative joint movements. These architectures show promise for industrial HAR due to their scalability and expressive power.






II-B Federated Learning for Action Recognition



FL enables collaborative model training across distributed data silos without sharing raw data, addressing privacy and compliance concerns in industrial settings [10]. FL has seen success in image classification and object detection for quality inspection [16, 17, 18], as well as in language modeling [19, 20]. However, its application to HAR, particularly using skeletal data, remains underexplored.




Most FL-HAR studies focus on sensor or RGB modalities [21], overlooking skeletal representations that offer both compactness and privacy advantages [2]. Furthermore, many rely on synthetic client splits from public datasets without considering real-world factors such as user heterogeneity, domain shifts, or unseen subjects. Guo et al. [12] proposed FSAR, an early FL framework for skeleton-based HAR that leverages adaptive graph topology and multi-grain knowledge distillation, but did not assess generalization to new users. Tu et al. [13] introduced FedFSLAR for few-shot video-based HAR using 3D CNNs on RGB inputs, without exploiting the advantages of skeletal data. FedCLAR [21] explored personalization via clustering for sensor data, yet relied heavily on public datasets such as NTU RGB+D and OPPORTUNITY, limiting practical transferability.




Existing FL-HAR approaches commonly assume idealized client distributions, lack evaluation under external test conditions, and rarely incorporate modern temporal backbones like transformers. To address these gaps, we develop a custom dataset simulating worker actions in smart manufacturing. Pose keypoints are extracted using FastPose, and clients are partitioned by subject to model realistic non-IID distributions. We evaluate both LSTM and transformer-based models under centralized, local, and federated settings, and assess generalization on an unseen user. This work contributes a realistic experimental framework and benchmark for federated skeleton-based HAR in industrial environments, highlighting the interaction between model architecture, data distribution, and deployment robustness.








III Methodology



The objective of this work is to evaluate FL-HAR using a custom dataset collected in an industrial context. Each participant is treated as an independent client in the FL setup, enabling training of a global model without sharing raw data. The performance of this global model is compared against locally trained per-client models and a centralized model trained on pooled data. This comparison demonstrates the benefits of collaborative learning over isolated training and serves as a motivator for potential industrial partners. Additionally, we assess model robustness using data from an external participant not involved in training.




III-A Dataset and Preprocessing



We collected a custom pose-based HAR dataset comprising eight upper-body gestures: down, grab, left, nothing, right, stop, ungrab, and up (as shown in Fig.2) . Recordings were performed with five volunteer participants, each acting as a separate client in the FL setup. RGB-D video data was processed using a modified FastPose [5] pose estimation model, selected for its open-source availability, compact VGG-based architecture, and real-time CPU performance. FastPose is approximately 46% smaller and 47% faster than OpenPose [3], exceeding 50 FPS on a 2.7 GHz Core i5 CPU, and sustaining 29–30 FPS in our deployment environment.



 Refer to caption 
Fig. 2: Snapshot of 8 Actions with FastPose Skeletal Points

 Refer to caption 
Fig. 3: 13 skeletal points used for Action Recognition


In the original COCO-trained pipeline, 17 keypoints are estimated, including separate left/right eyes and ears [22]. We simplify this by merging the four facial landmarks into a single head point, yielding 13 joints in total (nose, head, shoulders, elbows, wrists, hips, knees, ankles) as shown in Fig. 3. This reduces input dimensionality, mitigates noise from occluded keypoints, and improves downstream processing efficiency without sacrificing recognition accuracy. Each frame is represented as a 26-dimensional vector (13 joints  \times  2 coordinates).



 Refer to caption 
Fig. 4: Class Distribution per Client.


The dataset contains 29,963 annotated frames across all gestures and clients. For each client, frames are stratified by gesture and split into training (88%), validation (6%), and test (6%) subsets. Temporal dynamics are captured using a fixed-length sliding window of 20 consecutive frames, producing samples of shape  26\times 20 . Each sample inherits the action label and the client ID. On average, each client has  \sim 6,000 samples, though counts vary with gesture frequency and recording duration. This setup produces a realistic non-IID distribution, with differences in gesture proportions and motion styles between clients and can be referred in Fig.4. Both per-client datasets (for FL and local training) and a pooled dataset (for centralized training) are prepared. A summary of the workflow is shown in Fig. 5. The final processed dataset of each client are also uploaded to hugging face for public access11
              1
              
              
            https://huggingface.co/datasets/WSKL/FederatedHAR/tree/main.



 Refer to caption 
Fig. 5: Federated action recognition pipeline with five clients. Each client trains locally on segmented pose sequences before model aggregation at the server.




III-B Model Architectures and Training



We designed two simple and small temporal sequence models for classifying the 20-frame pose windows: a recurrent LSTM and a Transformer encoder. The LSTM consists of two stacked recurrent layers (hidden size 128) followed by a fully connected softmax output layer. The Transformer comprises four self-attention encoder layers (model dimension 128, four heads), operating on the sequence of pose vectors after positional encoding. Both models are implemented in PyTorch Lightning, trained with the Adam optimizer (learning rate  2\times 10^{-4} , batch size 64), and use standard weight initialization. No pre-training or data augmentation beyond pose estimation was applied. Models are trained on CPU-only hardware to simulate edge deployment constraints, with early stopping (patience 15 epochs) and check pointing enabled. The idea behind this was to have more emphasis on the FL part than the model architecture it self.






III-C Federated Learning Setup



In the FL setup, each participant corresponds to one client, resulting in a five-client configuration. At each communication round  t , clients train locally for a fixed number of epochs and send updated model weights  w_{i}^{(t)}  to the server. The server aggregates these using the weighted Federated Averaging (FedAvg) rule:




	
 w^{(t+1)}=\sum_{i=1}^{K}\frac{n_{i}}{N}\,w_{i}^{(t)}, 	
	
(1)	


where  n_{i}  is the number of samples at client  i  and  N=\sum_{i=1}^{K}n_{i} . This ensures that clients with more data have proportionally greater influence on the global update. Both the FL setup and the FedEnsemble models use this aggregation rule, differing only in the initial data partitioning across clients. All the 5 clients participate in each communication round due to low number of clients.






III-D Experimental Setup



To evaluate the impact of different training strategies on mode
  - rev_ev_bdd7ecca3ec0ae148a41bc42 · wrk_29b690ef0ff8859bce0abd13 · parsed_74bfd7a5f7e3b68831145c03 [16000, 24000): l generalization, we compared four paradigms: FL, local (per-client) training, centralized learning, and FedEnsemble learning using a unified global test set. The global test set was compiled by combining the held-out test data from all five clients, ensuring identical evaluation conditions across paradigms. Each setup was designed to maintain a comparable computational budget, where the total number of training epochs is calculated as:




	
 \text{Total rounds}=\text{Local epochs}\times\text{Communication rounds}. 	
	


This ensured that differences in performance could be attributed solely to the training strategy rather than unequal training time or parameter tuning.




III-D1 Federated Learning



In the standard FL setup, each of the five clients trained locally on its own dataset for 25 epochs per communication round. After each round, the locally updated model weights were sent to the central server, where they were aggregated using the weighted FedAvg rule from Eq. (1). This process was repeated for 20 communication rounds, giving an equivalent of  20\times 25=500  total local epochs per client, matching the training budget of the centralized baseline. Only model weights and the number of samples per client were shared; no raw data or class distribution statistics were exchanged, preserving data privacy. The final global model obtained after the last communication round was evaluated on the unified global test set.






III-D2 Local (Per-Client) Training



For the local baseline, separate LSTM and Transformer models were trained independently on each client’s training and validation sets for up to 500 epochs, using early stopping with a patience of 15 epochs to prevent overfitting as the clients on their own had much smaller dataset. This produced five distinct models, one per client without any collaboration or parameter sharing. Each model was then evaluated on all five client test sets and for generalizability the models were also tested with the global test dataset.






III-D3 Centralized Training



In the centralized baseline, the training data from all five clients was pooled into a single dataset, removing any client-specific data separation. Both LSTM and Transformer architectures were trained on this combined dataset for 500 epochs, ensuring the same total training budget as in FL. The trained model was then evaluated on the unified global test set. This scenario represents the idealized case without privacy constraints, where all training data is available to a single learning process.






III-D4 Federated Ensemble Learning



The FedEnsemble configuration was inspired by prior ensemble-based FL approaches [23, 18]. In this setup, the centralized dataset was uniformly partitioned into five client datasets of equal size, each containing a mix of data from at least three original participants. This created an IID distribution across clients while ensuring identical overall data coverage to the centralized baseline. Training was performed using the FedAvg protocol for 20 communication rounds with 25 local epochs per round, mirroring the FL setup. Since privacy is not a factor in this configuration, the purpose of this experiment was to isolate and assess the benefits of FL as an ensemble learning method, particularly for small datasets as often encountered in manufacturing.




All experiments used identical model architectures, optimizer configuration, batch sizes, and total training budgets ( 500  total rounds) as mentioned in III-B. No data augmentation was applied beyond the preprocessing provided by the pose estimation pipeline. All models were trained and evaluated on CPU-only hardware to simulate deployment in resource-constrained edge environments.










IV Results and Discussion



TABLE I: Comparative Accuracy of Learning Paradigms on the Global Test Set





Training Paradigm
Model Architecture
 


Global Test

Accuracy (%)

 


Performance

Delta vs. Centralized


Local (Per‑Client)
LSTM
 \sim 50\%  (own),  <20\%  (other)
N/A

Transformer
 \sim 50\%  (own),  <20\%  (other)
N/A

Centralized
LSTM
50.0
Baseline

Transformer
57.1
Baseline

Federated (FedAvg)
LSTM
59.9
+9.9

Transformer
69.5
+12.4

Ensemble Federated
LSTM
61.6
+11.6

Transformer
73.4
+16.3





Global test accuracy of LSTM vs. Transformer models under different training paradigms is summarized in Table I. The results of all algorithms on global test dataset are explain in more details in further subsections.




IV-A Federated Learning



Remarkably, FL outperformed centralized training despite never sharing raw data. The federated Transformer attained 69.5% test accuracy (+12.4%pp over centralized), and the federated LSTM reached 59.9% (+9.9%). We attribute this boost to a regularization‐like effect: aggregating diverse local updates prevents overfitting to any single client’s bias. By structuring training as 20 rounds of 25 local epochs (totaling 500 total rounds), FedAvg matched the centralized training budget while harnessing complementary knowledge from each client. This demonstrates FL’s potential to leverage distributed heterogeneity for improved generalization.






IV-B Local (Per‑Client) Training



Each client’s model achieved below par accuracy on its own held‑out data, and also failed to generalize to other users. Off‑diagonal entries in the  5\times 5  accuracy matrix frequently dropped below 20%, with some as low as 0% (e.g., a model trained on Client 1 scored 0% on Client2 Test set). This severe degradation highlights overfitting to personal motion patterns and confirms that collaborative training is necessary for robust cross‑user HAR models. The Transformer slightly outperformed the LSTM locally, but both suffered from poor cross‑client transfer, indicating that rather than model capacity, insufficient data was the root issue.



 Refer to caption 
Fig. 6: Results of Cross-Client Validation with Local and Global Test set




IV-C Centralized Training



Training on the pooled dataset yielded better generalization: the centralized Transformer achieved 57.1% accuracy on the global test set, while the centralized LSTM reached around 50%. The Transformer’s superior performance aligns with its ability to capture global temporal patterns more effectively than recurrent networks. Nevertheless, 57.1% leaves substantial room for improvement, suggesting that simple pooling did not fully resolve data diversity issues. Underrepresented clients may have been dominated by more frequent patterns, leading to biased predictions.






IV-D Federated Ensemble Learning



In the FedEnsemble scenario, the federated Transformer achieved 73.4% accuracy and the federated LSTM 61.6%. This setup used the exact same training dataset as centralized learning, which was uniformly partitioned among clients, meaning privacy preservation was not a factor. The results show that applying FL as an ensemble learning method yields higher accuracy than centralized learning, an improvement of +16.3% for the Transformer and +11.6% for the LSTM over their centralized counterparts. This indicates that the ensemble effect of bagging and boosting by combining multiple independently trained client models, which can extract more robust representations than a single centralized model, particularly when working with small datasets, which is common in manufacturing scenarios. Such a strategy could be adopted as a standard practice when data volume is limited.






IV-E External Client Evaluation



To assess real-world generalization, all centralized, FL and FedEnsemble with Transformer models were evaluated on an external client test set corresponding to an unseen subject, whose data was excluded from training in all paradigms. Here we only selected Transformer architecture models as it performed better compared to the LSTM models. As shown in Table II, both federated approaches substantially outperformed centralized training. The FL Transformer achieved 64.29% accuracy, a +
  - rev_ev_a9ca8f5552834cb997f54713 · wrk_29b690ef0ff8859bce0abd13 · parsed_74bfd7a5f7e3b68831145c03 [24000, 32000): 52.58% point gain over its centralized counterpart, while the FedEnsemble Transformer further improved to 69.98%, a +58.27% point gain. The centralized model just predicted ‘Stop’ label for most of the actions, resulting in very poor performance.
The snapshots from the results from few of actions as shown in Fig. 7. It can be seen that both FedEnsemble and FL models perform well and also predict the actions with high confidence score.
This demonstrates that FL not only preserves privacy but also yields models that transfer better to new users, likely due to the diversity of local updates acting as a regularizer.




TABLE II: Performance on External Client Test Set (Unseen Subject) for Transformer





Training Paradigm
Accuracy

FedEnsemble Learning
69.98%

Federated Learning
64.29%

Centralized
11.71%




 Refer to caption 
Fig. 7: Results of FL, FedEnsemble and Centralized Transformer on Unseen External Client Actions




IV-F Summary of Results



Overall, the experiments confirm that FL is highly effective for pose-based HAR in heterogeneous industrial settings, consistently outperforming both centralized training and local models. On the global test set, FL with Transformer achieved a +12.4% gain over centralized learning, while FedEnsemble pushed this to +16.3%, demonstrating the added benefit of combining independently trained models. The external client evaluation further validated these trends, with FL improving accuracy by over 50 percentage points and FedEnsemble by nearly 60 percentage points compared to centralized training. These gains highlight FL’s dual advantage: preserving privacy while producing models that generalize better to unseen users. The results also establish FedEnsemble as a viable strategy for boosting performance even in non-privacy scenarios, making it especially valuable when data is scarce or distributed across isolated sources. Together, these findings position FL and FedEnsemble as strong candidates for scalable, privacy-aware HAR solutions in real-world manufacturing environments.








V Conclusion



This paper investigated FL for pose-based HAR in industrial contexts, introducing a custom dataset of eight upper-body gestures recorded from five participants, each acting as an independent client. The pipeline combined RGB-D video capture, 2D skeletal keypoint extraction via a modified FastPose with a compact 13-joint representation, and segmentation into 20-frame windows to emulate realistic non-IID client data. Two temporal architectures, LSTM and Transformer encoders, were trained under four paradigms: centralized learning, local per-client training, FL with weighted FedAvg, and FedEnsemble learning. Models were evaluated on a unified global test set as well as an unseen external participant to measure generalization under domain shift.




Across all evaluations, FL consistently outperformed centralized learning while preserving data privacy. On the global test set, the FL Transformer achieved 69.5% accuracy (+12.4% over centralized), and the FL LSTM reached 59.9% (+9.9%). FedEnsemble learning, using the exact same dataset as centralized training but uniformly partitioned into IID client splits, further improved results to 73.4% (Transformer) and 61.6% (LSTM), highlighting the benefit of model aggregation as an ensemble mechanism even when privacy is not a factor.




External client testing reinforced these trends: the FL Transformer reached 64.29% accuracy and the FedEnsemble Transformer achieved 69.98%, compared to only 11.71% for centralized training. This substantial improvement demonstrates that FL not only supports privacy-preserving collaboration but also yields models that transfer better to unseen users, likely due to the diversity of local updates acting as a regularizer.




Overall, the results establish FL as both a privacy-preserving and performance-enhancing paradigm for cross-user HAR in heterogeneous industrial environments. The observed ensemble effect in FedEnsemble suggests that, even without privacy constraints, FL can be exploited as a robust training strategy for small, distributed datasets common in manufacturing. Future work will scale this framework to larger client populations, incorporate advanced aggregation and personalization methods, and integrate multi-sensor fusion to further improve robustness and real-world deployability.






VI Limitations and Outlook



The present study has several limitations that provide avenues for future research. First, the dataset size constrained the number of simulated clients to five, limiting both the diversity of motion patterns and the degree of domain heterogeneity that can be modeled. Expanding the dataset to include between 10 and 15 clients with varying anthropometric characteristics, gesture speeds, and environmental conditions would enable a more representative evaluation of real-world deployments. Second, only the weighted FedAvg aggregation strategy was employed. While it demonstrated strong performance, exploring advanced federated optimization methods such as FedProx, FedAdam, FedBN, and personalized FL approaches may further improve robustness under non-IID and imbalanced client data distributions. Third, the study relied exclusively on RGB-D based skeletal pose estimation, which may be affected by occlusion, lighting variations, or sensor noise. Incorporating multi-sensor fusion (e.g., IMUs or depth-only processing) could enhance robustness in challenging industrial environments.




Building on these findings, our ongoing research focuses on deploying the federated pose-based HAR system in a robotics application. Specifically, we are integrating the trained models into a ROS 2 pipeline to control a robotic arm based on recognized human gestures. The system will stream RGB-D camera data to perform real-time pose estimation via the modified FastPose, followed by on-device classification, and will translate predicted actions (e.g., grab, left, stop, up) into corresponding arm control commands. This deployment targets assistive technology scenarios where the robot responds promptly to user gestures, ensuring low-latency inference and robust closed-loop performance. ROS 2 will be leveraged for efficient sensor data handling, real-time processing, and seamless integration between the machine learning module and the robot motion controllers.




Outlook: Beyond robotics, the proposed FL-HAR framework can be extended to collaborative manufacturing cells, remote training environments, and safety monitoring systems, where privacy-preserving, real-time human action recognition is critical. Integrating adaptive client weighting, federated domain adaptation, and lightweight on-device inference models will be key to enabling large-scale, heterogeneous deployments. In the long term, this line of research can contribute to establishing standardized FL benchmarks for industrial HAR, enabling reproducible evaluation and accelerating adoption across industries.






Acknowledgment



This work was funded by the Carl Zeiss Stiftung, Germany under the Sustainable Embedded AI project (P2021-02-009).






References



      
[1]

A. Shahroudy, J. Liu, T.-T. Ng, and G. Wang, “Ntu rgb+d: A large scale dataset for 3d human activity analysis,” in Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016, pp. 1010–1019.



      
[2]

B. Ren, M. Liu, R. Ding, and H. Liu, “A survey on 3d skeleton-based action recognition using learning methods,” Cyborg and Bionic Systems, 2024.



      
[3]

Z. Cao, G. Hidalgo, T. Simon, S.-E. Wei, and Y. Sheikh, “Openpose: Realtime multi-person 2d pose estimation using part affinity fields,” in Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2018, pp. 7291–7299.



      
[4]

G. Jocher, A. Chaurasia, J. Qiu et al., “Yolov8-pose: Real-time multi-person keypoint detection,” https://github.com/ultralytics/ultralytics, 2023, https://github.com/ul
  - rev_ev_e7599e77e3705909a5d2d1e0 · wrk_457c0ea71c38152e991d5fc7 · parsed_d1f2d08105e8f7930d74f53e [0, 8000): 
RAG-HAR+: Towards Cost-Efficient LLM-Based Human Activity Recognition for Edge Deployment 



Hansi Karunarathna

  
Nirhoshan Sivaroopan

  
Chamara Madarasingha

  
Anura Jayasumana

  
Kanchana Thilakarathna
††thanks: Hansi Karunarathna and Nirhoshan Sivaroopan contributed equally to this work.††thanks: Hansi Karunarathna, Nirhoshan Sivaroopan and Kanchana Thilakarathna are with the University of Sydney, Australia.††thanks: Chamara Madarasingha is with Curtin University, Australia.††thanks: Anura Jayasumana is with Colorado State University, USA.


Abstract

    
Human Activity Recognition (HAR) from wearable sensors supports applications in healthcare, rehabilitation, fitness tracking, and smart environments. Yet, existing deep learning approaches require dataset-specific training, large labeled corpora, and repeated adaptation to new sensor settings or activity taxonomies. Retrieval-Augmented Generation for Human Activity Recognition (RAG-HAR) addresses this by framing HAR as a training-free, retrieval-augmented task, in which statistical descriptions of sensor windows are used to retrieve similar labeled examples that guide LLM-based classification. We introduce RAG-HAR+, a retrieval-first and cost-optimized extension that strengthens retrieval while reducing dependence on LLM-based inference. RAG-HAR+ uses an offline Retrieval Designer Agent to design dataset-specific feature groups from a diverse pool of motion descriptors, enabling sensor windows to be compared using features better aligned with dataset-specific activity patterns. During inference, RAG-HAR+ uses majority voting over retrieved neighbors for samples with strong retrieval evidence and defers only uncertain cases to an LLM-based Ambiguity Resolver Agent. Across six HAR benchmarks, RAG-HAR+ maintains competitive or improved performance while reducing LLM usage, token consumption, and inference time. We further extend the RAG-HAR mobile prototype to demonstrate the practical feasibility of retrieval-first, LLM-assisted HAR in mobile sensing scenarios.

  



Index Terms: 
Human Activity Recognition, Retrieval-Augmented Generation, Large Language Models, Cost Optimization, Wearable Sensors




I Introduction



Human Activity Recognition (HAR) from wearable and mobile sensor data underpins continuous monitoring, anomaly detection, and personalized intervention across healthcare, rehabilitation, fitness tracking, and industrial workflow monitoring [1, 2, 3]. Because these applications run continuously on resource-constrained wearables, smartphones, and edge gateways, the practical value of a HAR system depends not only on recognition accuracy but also on per-inference computational cost, latency, and connectivity requirements.




Deep learning (DL) has become the dominant paradigm for HAR, with convolutional, recurrent, and attention-based models achieving strong benchmark performance [4, 5, 6]. However, DL-based HAR depends on dataset-specific training pipelines and hyperparameter tuning, degrades under domain shift across subjects, placements, and devices, and requires large labeled corpora that are costly to collect and annotate. As a result, HAR still lacks a solution that is simultaneously training-free, generalizable, and scalable. Large Language Models (LLMs) offer a different path for learning. Pretrained on broad corpora, they bring semantic knowledge of human activities, strong pattern matching that may support cross-domain generalization, and reasoning over context-dependent tasks. However, raw sensor streams cannot be supplied to an LLM directly because they are continuous, multi-channel time series, whereas LLMs operate over tokenized text and long windows of time series quickly exhaust the context budget. LLMs also lack grounding in activity-specific knowledge (sensor placement, activity definitions, and examples of easily confused motions) that is needed for accurate prediction. Retrieval-Augmented Generation (RAG) addresses both issues by grounding the model in concrete labeled evidence.




Our prior work, RAG-HAR [7] applies this idea to HAR: it describes each sensor window with multi-segment-view statistics, indexes these descriptions in a vector database, retrieves semantically similar labeled examples, and uses the retrieved context to guide LLM-based classification, recognizing activities without training or fine-tuning a dataset-specific model. This retrieval-augmented formulation is attractive for training-free, scalable HAR, but its current realization of time-series analysis carries two limitations that become acute under continuous edge deployment. First, the retrieval representation is fixed: predefined temporal views are always described with the same basic statistics (mean, max, min, std, p25, p75, median) assuming one segment-level representation suffices across all activities and datasets. In practice, different motions call for different retrieval cues (i.e,. locomotion is better characterized by periodicity and frequency content, postures by signal magnitude and orientation, and short industrial gestures by intensity, shape, or local motion change) so a fixed temporal-view, basic-statistics descriptor may miss the most discriminative evidence. Second, the LLM is invoked for every test sample. In a typical deployment, sensing runs on a wearable or phone while the LLM is hosted and reached over the network, so each prediction incurs a network round-trip and a latency that grows with prompt length, and the retrieval-augmented prompt is already large, carrying the query description together with multiple retrieved exemplars and their summaries. The result is recurring token cost, variable latency, and a hard dependence on connectivity, paid even for windows whose retrieved neighbors already agree on a confident answer. For inference that repeats indefinitely over streaming data, this per-sample reliance on an online LLM, rather than accuracy, becomes the dominant barrier to deployment.




This paper presents RAG-HAR+, a retrieval-centric and cost-optimized framework for efficient edge HAR. Its central idea is to change when and where the LLM is used. Rather than acting as an online classifier invoked for every sample, the LLM is moved upstream in the pipeline into a one-time offline stage that designs a stronger retrieval representation and is retained online only as the Ambiguity Resolver Agent for the small fraction of ambiguous windows. Offline, given dataset context, candidate feature descriptions, and retrieval feedback, the offline Retrieval Designer Agent selects compact feature groups from a broad pool of statistical, temporal, spectral, and signal-shape descriptors; these groups are indexed as separate vector fields for multi-vector search, letting the retrieval representation adapt to the motion characteristics of each dataset. The benefit of the offline retrieval-design stage is reflected during online inference. By producing retrieved contexts that are more informative and better aligned with the query activity, the system can classify most windows directly through majority voting over the retrieved neighbors. The Ambiguity Resolver Agent is therefore invoked only when the retrieved evidence is ambiguous. Online computational cost therefore scales with prediction difficulty rather than with the number of test samples. The offline design cost is incurred once per dataset and amortized across all later inference, preserving the training-free nature of the framework while substantially lowering deployment cost and latency.




The main contributions of this paper are as follows:





• 

We reframe LLM usage in retrieval-augmented HAR as a two-stage process: a one-time offline retrieval-refinement stage, where the LLM designs dataset-specific feature groups, and an online Ambiguity Resolver Agent, where the LLM is invoked only when retrieved neighbors do not provide a clear majority-vote prediction. Thus, online inference cost scales with 
  - rev_ev_6bf6543a35515343462c47de · wrk_457c0ea71c38152e991d5fc7 · parsed_d1f2d08105e8f7930d74f53e [8000, 16000): prediction ambiguity rather than the number of test samples.




• 

We propose an iterative, LLM-guided Retrieval Designer Agent that uses dataset context and retrieval feedback to construct compact multi-vector retrieval groups from statistical, temporal, spectral, and signal-shape features, replacing fixed segment-level statistical groups.




• 

We implement a smartphone-based prototype that embeds RAG-HAR+ as an activity-recognition widget in a mobile fitness application, demonstrating on-device latency and the practical deployability of retrieval-first, LLM-assisted HAR in a mobile edge setting.




• 

We provide an extended evaluation across six HAR benchmarks, with ablations isolating the different component of Retrieval Designer Agent and Ambuiguity Resolver Agent. RAG-HAR+ improves performance on four datasets, remains competitive on the other two, and substantially reduces online LLM usage by 89.3–99.9%, quantifying the accuracy–cost–latency trade-off.










II Related Work



II-A Large Language Models for HAR



LLMs have recently been explored for time-series analysis and sensor-based reasoning [8, 9, 10], making them attractive for HAR, where low-level sensor patterns must be mapped to high-level activities. Recent methods connect sensor data and LLMs through different forms of adaptation: SensorLLM uses channel-specific tokens and task-aware tuning [11], LLM4HAR combines sensor adaptation and efficiency modules [12], and PH-LLM fine-tunes an LLM on expert case studies and wearable data for personalized coaching [13]. Other works pair learned sensor encoders with LLM reasoning, such as SimCLR-based representations for comparing test and reference samples [14], and extend LLMs to related sensing tasks including user recognition and activity-event description [15, 16]. While these studies show the promise of LLMs for sensor reasoning, they require fine-tuning, task-specific adaptation, or learned encoders, reducing the training-free advantage and limiting adaptability to new sensor configurations or activity taxonomies. Direct prompting methods such as HARGPT avoid training but degrade on fine-grained activities and higher-dimensional sensor inputs [17]. These limitations motivate grounding LLM-based HAR in relevant labeled examples from the target sensing context.






II-B Retrieval-Augmented HAR



RAG grounds LLM reasoning in external evidence by retrieving relevant examples or documents and providing them as context for prediction. In HAR, this allows a query sensor window to be compared with similar labeled activity windows from the target dataset, giving the LLM concrete examples of the motion patterns it must distinguish. Our prior work, RAG-HAR [7], introduced a training-free retrieval-augmented framework that computes lightweight statistical descriptors from sensor windows, retrieves similar labeled samples from a vector database, and uses the retrieved context for LLM-based activity classification. However, RAG-HAR relies on fixed segment-level statistical views for retrieval and invokes the LLM for every test sample. RAG-HAR+ extends this line of work by improving retrieval and reducing online LLM usage. Instead of fixed temporal segment views and the same basic statistics across datasets, it uses LLM-guided feature-group selection to build adaptive retrieval representations from a broader feature pool. It then uses retrieval confidence to classify clear samples directly through neighbor voting and routes only ambiguous samples to the Ambiguity Resolver Agent. Thus, the LLM shifts from being a mandatory per-sample classifier to serving as an offline Retrieval Designer Agent and an online fallback for ambiguous cases.








III Methodology


 Refer to caption 
Fig. 1: Overview of RAG-HAR+.
(a) Offline Retrieval Designer Agent for selecting dataset-specific feature groups.
(b) Feature indexing and inference pipeline, where training samples are indexed for retrieval and test samples are classified using majority voting or the Ambiguity Resolver Agent.


III-A RAG-HAR+ Overview



RAG-HAR+ extends RAG-HAR by introducing an adaptive retrieval representation and a cost-optimized inference strategy. The proposed
framework is training-free. In this work, training-free means
that RAG-HAR+ does not train or fine-tune a dataset-specific deep
learning model for activity classification. The framework still uses
labeled training samples to construct the retrieval index and a
validation split to select feature groups and retrieval weights, but
these steps configure the retrieval pipeline rather than train a
dataset-specific classifier or fine-tune the LLM.




RAG-HAR+ represents HAR windows using lightweight numerical feature vectors for retrieval and converts selected windows into structured feature descriptions only when LLM fallback is required for classification. Unlike RAG-HAR, which uses the same fixed set of statistical descriptors over predefined temporal segments and invokes the LLM for every test sample, RAG-HAR+ uses the LLM in two distinct roles. First, the Retrieval Designer Agent uses the LLM offline to select dataset-specific feature groups for retrieval. Second, the Ambiguity Resolver Agent uses the LLM online to resolve only the ambiguous test samples.




Fig. 1 summarizes the overall RAG-HAR+ workflow. As shown in Fig. 1(a), the LLM is first used offline by the Retrieval Designer Agent to select dataset-specific feature groups. Starting from an initial prompt, the agent proposes three candidate feature groups, which are used to build an indexing database and are evaluated on a validation set. The validation feedback is then used to construct an improvement prompt for the next round. After multiple rounds, the best-performing feature groups, denoted as  G_{1}^{*} ,  G_{2}^{*} , and  G_{3}^{*} , are selected as the final feature groups.




Fig. 1(b) shows how the selected feature groups are used during indexing and inference. The pipeline begins with data preprocessing 1, where raw HAR sensor streams are normalized and segmented into fixed-size windows. The selected feature groups from Fig. 1(a) are then computed for each window across all sensor channels 2. The resulting feature-group vectors are normalized and stored in the vector database together with their activity labels 3. During the test phase 4, the same preprocessing and feature-group computation steps are applied to the query window. RAG-HAR+ then performs multi-vector search, re-ranks the retrieved samples, selects the Top- q  neighbors, and applies majority voting over their labels, corresponding to steps 4.1–4.3. If a single activity label obtains the highest vote count, the activity is predicted directly from retrieval 4.4. If two or more labels share the highest vote count, the sample is treated as ambiguous and routed to the Ambiguity Resolver Agent 4.5. This selective fallback mechanism reduces unnecessary online LLM calls while retaining LLM reasoning for difficult cases.






III-B Offline Feature-Group Design



III-B1 Candidate Feature Pool Generation



RAG-HAR+ defines a candidate feature pool as the search space for constructing feature groups. The pool contains feature descriptors spanning statistical, temporal, spectral, motion-intensity, and signal-shape categories [18]. Statistical features capture distributional properties of each channel, temporal features describe local signal changes and movement dynamics, spectral features capture frequency-domain behavior, and shape-based features describe waveform morphology. The pool is provided to the Retrieval Designer Agent as a flat list of feature names and short descriptions, from which the agent selects the feature groups.






III-B2 Retrieval Designer Agent



RAG-HAR+ uses the LLM offline as a Retrieval Designer Agent to construct compact, dataset-specific feature groups. This is a one-time process performed on each dataset before test-time inference. Given the candidate feature 
  - rev_ev_0135d342ac37d3f5d52a4fc9 · wrk_457c0ea71c38152e991d5fc7 · parsed_d1f2d08105e8f7930d74f53e [16000, 24000): pool, the agent proposes three feature groups at iteration  i , denoted as  \mathcal{G}^{(i)}=\{G_{1}^{(i)},G_{2}^{(i)},G_{3}^{(i)}\} . Each group contains a subset of features from the pool and forms one vector field in the multi-vector retrieval index. The choice of three groups is motivated by the ablation results in Section IV-E1, where three groups achieve the best retrieval performance.




The selected groups are not restricted to a single feature category. Instead, each group may combine statistical, temporal, spectral, motion-intensity, and signal-shape descriptors to provide complementary representations of the same sensor window. This allows retrieval to compare activity windows from multiple perspectives rather than relying on a single fixed descriptor set. Each selected feature is assigned to only one group to reduce redundancy across feature groups and keep the retrieval representation compact.




As shown in Fig. 1(a), the feature-group design process is performed iteratively using an initial prompt followed by improvement prompts. The structure of these prompts is illustrated in Fig. 2. The initial prompt in Fig. 2(a) provides the Retrieval Designer Agent with the task overview, dataset context, system constraints, candidate feature pool, and expected output format. The dataset context includes information such as the dataset name, sensor setup, sensor locations, activity classes, and known confusing activity pairs. The system constraints specify that the agent should assign features to three compact groups, avoid assigning the same feature to multiple groups, and reduce redundant or subject-dependent features.




At iteration  i , the proposed configuration  \mathcal{G}^{(i)}  is used to build a temporary multi-vector retrieval index on the training data and is evaluated on a validation split. The validation stage uses two metrics: retrieval F1 score and RAG hit rate. The retrieval F1 score measures the classification performance obtained by applying majority voting over the retrieved neighbors and comparing the predicted activity label with the ground-truth label. RAG hit rate measures whether the correct activity label appears among the retrieved candidates. Thus, retrieval F1 score evaluates whether retrieval alone is sufficient for direct classification, while RAG hit rate evaluates whether the retrieved neighbors contain at least one correct-label example that can support the Ambiguity Resolver Agent when fallback is needed.




After each round, an improvement prompt is constructed using the validation feedback, as illustrated in Fig. 2(b). This prompt includes the best-performing configuration so far, overall retrieval F1 score, RAG hit rate, weak activity classes, per-class retrieval behavior, recent feature-group selection history, and stagnation warnings when the selections do not improve across rounds. It also instructs the agent to focus on poorly performing classes, choose features that better distinguish confusing activities, avoid redundant descriptors, and explore alternative grouping strategies when needed. This allows the LLM to adjust the feature groups based on observed retrieval errors, for example by adding features that better distinguish confusing activities or removing redundant features that do not improve retrieval. After multiple refinement rounds, the configuration with the strongest validation Retrieval F1 score is selected as the final retrieval representation, denoted as  \mathcal{G}^{*}=\{G_{1}^{*},G_{2}^{*},G_{3}^{*}\} .




Table I summarizes the final feature groups selected by the Retrieval Designer Agent for all six datasets. The table shows that the agent does not simply reuse a fixed descriptor set across datasets. Instead, it consistently preserves some generally useful descriptors, such as standard deviation, interquartile range, and autocorrelation, while adapting the remaining descriptors and their group assignments to the sensing setup and activity classes of each dataset. This supports the intended role of the agent: to design compact, non-overlapping, and dataset-specific feature groups that provide complementary retrieval representations.








III-C Indexing and Inference Pipeline



III-C1 Data Preprocessing



Given raw HAR sensor streams, RAG-HAR+ first applies dataset-specific preprocessing to generate fixed-size windows. Each dataset contains multiple sensor channels, such as accelerometer or gyroscope axes, collected from one or more body locations or devices. Let  C=\{C_{1},C_{2},\ldots,C_{m}\}  denote the set of sensor channels. As shown in Fig. 1(b), Step 1, data preprocessing consists of two main steps. i) Normalization: All raw sensor channels are standardized using Z-score normalization. For each channel, the mean and standard deviation are estimated exclusively from the training split and applied unchanged to the test splits. ii) Sliding window-based segmentation: Following the protocols used in prior HAR studies [19, 20, 21, 22], the normalized time-series data are partitioned into fixed-size windows using a sliding window with a predefined window size and step size. We denote the resulting labeled window set as
 \mathcal{D}=\{(S_{i},y_{i})\}_{i=1}^{N} , where  S_{i}  denotes the  i -th sensor window and  y_{i}  denotes its activity label. This process captures short-term temporal context and produces fixed-size units for feature computation in Step 2 of Fig. 1(b).






III-C2 Feature-Group Computation and Vector Database Indexing



Fig. 2: Prompt structure used by the Retrieval Designer Agent.
(a) Initial prompt used to generate the first feature-group configuration.
(b) Improvement prompt used in subsequent rounds to refine feature groups based on retrieval feedback.


After the final feature-group configuration is selected, RAG-HAR+ computes feature-group vectors for the labeled training windows and stores them in the vector database. Let the labeled indexing set be denoted as
 \mathcal{D}^{\mathrm{tr}}=\{(S_{i},y_{i})\}_{i=1}^{N_{\mathrm{tr}}} ,
where  S_{i}  is the  i -th training window,  y_{i}  is its activity label, and  i  indexes the training windows. Let the final selected feature-group configuration be
 \mathcal{G}^{*}=\{G_{1}^{*},G_{2}^{*},G_{3}^{*}\} ,
where  k\in\{1,2,3\}  indexes the selected feature groups.




For each training window  S_{i} , RAG-HAR+ computes one feature vector from each selected group  G_{k}^{*} . The features in  G_{k}^{*}  are computed across all sensor channels. If  G_{k}^{*}  contains  d_{k}  features and the dataset has  m  sensor channels, the resulting vector for group  k  has  d_{k}\times m  dimensions. Each feature-group vector is then normalized using the per-dimension mean and standard deviation computed from the indexing split.




Thus, each indexed window  S_{i}  is represented by three normalized feature-group vectors:




	
 \mathbf{V}_{i}^{\mathrm{tr}}=\left\{\mathbf{v}_{i,1}^{\mathrm{tr}},\mathbf{v}_{i,2}^{\mathrm{tr}},\mathbf{v}_{i,3}^{\mathrm{tr}}\right\}, 	
	
(1)	


where  \mathbf{v}_{i,k}^{\mathrm{tr}}  denotes the normalized vector generated from window  S_{i}  using feature group  G_{k}^{*} .




RAG-HAR+ then builds a multi-vector index using these feature-group vectors. Here, indexing refers to storing each labeled training window as a retrievable reference item in the vector database. Unlike a single-vector index, RAG-HAR+ stores each window as one database record with three separate vector fields, one for each selected feature group:




	
 r_{i}=\left(\mathbf{v}_{i,1}^{\mathrm{tr}},\mathbf{v}_{i,2}^{\mathrm{tr}},\mathbf{v}_{i,3}^{\mathrm{tr}},y_{i}\right), 	
	
(2)	


where  r_{i}  is the indexed database record for window  S_{i} . Therefore, each activity window has a single label but can be retrieved through three complementary feature groups.




During inference, the same feature groups and normalization statistics are applied to the query window to generate three query vectors. Each query vecto
  - rev_ev_83f8e1ede76569058ceef7ad · wrk_457c0ea71c38152e991d5fc7 · parsed_d1f2d08105e8f7930d74f53e [24000, 32000): r is searched against the corresponding vector field in the database, and the retrieved results are combined during weighted multi-vector retrieval.






III-C3 Weighted Multi-Vector Search



For an unseen test window  S_{x} , RAG-HAR+ applies the same preprocessing, feature-group computation, and normalization steps used during indexing. This produces three query vectors:




	
 \mathbf{V}_{x}=\{\mathbf{v}_{x,1}^{\mathrm{te}},\mathbf{v}_{x,2}^{\mathrm{te}},\mathbf{v}_{x,3}^{\mathrm{te}}\}. 	
	
(3)	





Approximate nearest-neighbor search is performed separately for each feature-group vector. For each selected feature group  G_{k}^{*} , the corresponding query vector  \mathbf{v}_{x,k}^{\mathrm{te}}  is used to retrieve the Top- p  candidate windows from the indexed vectors of the same feature group. We denote the candidate set retrieved from feature group  k  as  D_{x,k}^{(p)} . The candidates from the three feature groups are then merged and re-ranked to select the final Top- q  neighbors. Let  s_{i,k}  denote the similarity between the query window  S_{x}  and an indexed window  S_{i}  under feature group  k .







	
 \rho_{i}=\sum_{k=1}^{3}w_{k}^{*}s_{i,k}, 	
	
(4)	


where  w_{k}^{*}  is the optimized weight assigned to feature group  k ,  w_{k}^{*}\geq 0 , and  \sum_{k=1}^{3}w_{k}^{*}=1 .




The weights  \{w_{1}^{*},w_{2}^{*},w_{3}^{*}\}  are selected through a validation-set grid search over candidate weight combinations as described in Section IV-E1. The validation set is constructed only from the training split, and the weight configuration that gives the best validation retrieval objective is fixed for final test-set inference. The merged candidates are re-ranked using  \rho_{i} , and the Top- q  samples are selected as the final retrieved neighbor set:




	
 D_{x}^{(q)}=\{(S_{j},y_{j},\rho_{j})\}_{j=1}^{q}. 	
	
(5)	







III-C4 Retrieval-Based Classification



After Top- q  retrieval, RAG-HAR+ decides whether the retrieved evidence alone is sufficient to classify the query or whether the query should be deferred to the Ambiguity Resolver Agent. This decision is based on the agreement among the labels of the retrieved neighbors. Note that in  D_{x}^{(q)}  the score  \rho_{j}  is used only to select and order the Top- q  neighbors during retrieval; in the voting stage, it plays no further role, and each retained neighbor contributes a single, equally weighted vote.
For each activity class  c\in\mathcal{Y} , the vote count over the retrieved neighbor set is computed using an indicator function. Here,  \mathbb{I}(y_{j}=c)  is defined as:




	
 \mathbb{I}(y_{j}=c)=\begin{cases}1,&\text{if }y_{j}=c,\\
0,&\text{otherwise}.\end{cases} 	
	
(6)	





The vote count for class  c  is then:




	
 V(c)=\sum_{(S_{j},y_{j},\rho_{j})\in D_{x}^{(q)}}\mathbb{I}(y_{j}=c). 	
	
(7)	





The retrieval-based prediction is:




	
 \hat{y}_{\mathrm{ret}}=\arg\max_{c\in\mathcal{Y}}V(c). 	
	
(8)	





RAG-HAR+ then applies a deterministic routing rule. If one activity label obtains a unique highest vote count, the retrieved neighbors are in clear agreement and the query is classified directly from retrieval,  \hat{y}=\hat{y}_{\mathrm{ret}} . If two or more labels share the highest vote count,
majority voting is undecided, and the query is routed to the Ambiguity Resolver Agent.




We deliberately adopt parameter-free majority voting as the routing rule.
Because the database contains many close samples, we empirically observed that the similarity scores among the top retrieved neighbors often do not have a large margin. Majority voting avoids additional hyperparameters, requires no calibration data, and keeps the routing rule deterministic and training-free.






III-C5 Ambiguity Resolver Agent



For queries routed to the Ambiguity Resolver Agent, RAG-HAR+ constructs a structured prompt using the query window, the retrieved examples, their activity labels, and the dataset-specific activity definitions. Although adaptive feature groups are used for retrieval, these high-dimensional vectors are not directly exposed to the LLM. This is because LLMs reason more effectively over structured textual descriptions with semantically meaningful fields than over dense numerical vectors optimized for similarity search.




Instead, we use the segment-wise statistical prompt format from RAG-HAR, where each window is described using basic descriptors computed over the full window and the Start, Mid, and End sub-segments. This introduces only a small additional computational cost because these descriptors are lightweight and are computed only for the query and the Top- q  retrieved examples when fallback is triggered. The separation allows RAG-HAR+ to use adaptive feature groups for retrieving stronger labeled neighbors, while presenting the Ambiguity Resolver Agent with a compact and temporally ordered representation suitable for comparison and reasoning.




The LLM then selects the most likely activity label from the valid label set,  \hat{y}=\hat{y}_{\mathrm{LLM}} . This selective fallback mechanism preserves LLM reasoning for ambiguous cases while avoiding unnecessary LLM calls when the retrieved neighbors already provide sufficient evidence.




TABLE I: Selected feature groups for each dataset by the Retrieval Designer Agent.
Orange features are common to all six datasets but appear in different feature groups across datasets. Purple italicized features are not shared by all six datasets.





Dataset
	


 G_{1}^{*} 
	


 G_{2}^{*} 
	


 G_{3}^{*} 
	






USC-HAD
	


mid-frequency bandpower, high-frequency bandpower, dominant frequency, dominant-frequency ratio, autocorrelation at lag 10, peak count, peak-frequency ratio, skewness, positive ratio, mean second difference, spectral centroid
	


sample entropy, count above mean, standard deviation, mean absolute change, very-low-frequency bandpower, low-frequency bandpower, low–high bandpower ratio, spectral flatness, mean-crossing rate, spectral entropy
	


RMS, total power, crest factor, impulse factor, waveform length, turning-points ratio, autocorrelation at lag 1, autocorrelation at lag 5, autocorrelation at lag 2, interquartile range
	




Skoda
	


standard deviation, signal energy, ratio beyond one standard deviation, count above mean, interquartile range, mean absolute change, crest factor, autocorrelation at lag 1, zero-crossing rate
	


skewness, kurtosis, sample entropy, Hjorth complexity, waveform length, turning-points ratio, mean-crossing rate, coefficient of variation, spectral entropy
	


autocorrelation at lag 2, dominant frequency, dominant-frequency ratio, low-frequency bandpower, mid-frequency bandpower, spectral centroid, spectral spread, linear trend slope, start–end difference
	




GOTOV
	


standard deviation, interquartile range, coefficient of variation, kurtosis, ratio beyond one standard deviation, sample entropy, spectral flatness, spectral entropy, very-low-frequency bandpower, spectral slope
	


skewness, mean change, positive ratio, linear trend slope, start–end difference, autocorrelation at lag 1, mean absolute change, mean second difference, turning-points ratio, waveform length
	


dominant frequency, dominant-frequency ratio, peak-frequency ratio, autocorrelation at lag 5, autocorrelation at lag 10, zero-crossing rate, mean-crossing rate, low-frequency bandpower, mid-frequency bandpower, high-frequency bandpower
	




MHEALTH
	


standard deviation, RMS, dominant frequency, dominant-frequency ratio, peak-frequency ratio, mid-frequency bandpower, high-frequency bandpower, low-frequency bandpower, low–high bandpower ratio, total power, autocorrelation at lag 10, peak count
	


ratio beyond one standard deviation, sample entropy, spectral flatness, mean second difference, count above mean, positive ratio, median, interquartile mean, spectral centroid, spectral spread, mean-crossing rate, very-low-frequency bandpower
	


mean absolute change, Hjorth mobility, skewness, kurtosis
  - rev_ev_3320e0ee8cd22cfffa2e9f05 · wrk_457c0ea71c38152e991d5fc7 · parsed_d1f2d08105e8f7930d74f53e [32000, 40000): , linear trend slope, start–end difference, impulse factor, clearance factor, turning-points ratio, waveform length, crest factor
	




HHAR
	


dominant frequency, dominant-frequency ratio, peak-frequency ratio, autocorrelation at lag 1, zero-crossing rate, mid-frequency bandpower, low–high bandpower ratio
	


linear trend slope, start–end difference, first-half–second-half difference, mean second difference, mean change, crest factor, impulse factor, skewness
	


ratio beyond one standard deviation, sample entropy, count above mean, spectral flatness, mean absolute change, turning-points ratio, interquartile mean, trimmed mean (10%)
	




PAMAP2
	


signal energy, mean absolute change, autocorrelation at lag 1, mid-frequency bandpower, high-frequency bandpower, low-frequency bandpower, low–high bandpower ratio, dominant frequency, dominant-frequency ratio, mean-crossing rate
	


ratio beyond one standard deviation, sample entropy, spectral flatness, mean second difference, spectral entropy, zero-crossing rate, standard deviation, interquartile range, crest factor, impulse factor
	


linear trend slope, start–end difference, first-half–second-half difference, autocorrelation at lag 10, peak count, peak-frequency ratio, waveform length, turning-points ratio, second dominant frequency, spectral centroid
	











IV Evaluation



We evaluate RAG-HAR+ on six public HAR benchmark datasets used in the original RAG-HAR study: USC-HAD [23], PAMAP2 [24], MHEALTH [25], GOTOV [26], HHAR [27], and Skoda [3]. These datasets cover diverse sensing conditions, including single-IMU setups, multi-location body-worn sensors, smartwatch-based sensing, and high-dimensional industrial sensor arrays. They also include a wide range of activity categories, from locomotion and postural activities to daily living activities and assembly-line gestures. We follow the same preprocessing, windowing, indexing, and testing protocols used in RAG-HAR[7] to ensure a fair comparison with the original method. 11
            1
            
            
          Complete details of the dataset, protocols, LLM model, database, features and hyper-parameters can be found in the Supplementary material.




To analyze retrieval quality, we report the retrieval F1 score and RAG hit rate. Retrieval F1 score (RF1) measures the classification performance obtained by applying majority voting over the retrieved neighbors and comparing the predicted activity label with the ground-truth label. RAG hit rate (RHR) measures whether the ground-truth label appears among the Top- q  retrieved neighbors.




IV-A Benchmarking RAG-HAR+



Table 4 compares the RAG-HAR+ pipeline with the RAG-HAR and the strongest prior HAR baselines reported for each dataset. We mention only the best non-LLM and LLM baselines in the table. Additional baselines for RAG-HAR benchmarking are reported in [7]. Overall, RAG-HAR+ achieves competitive performance across all six datasets while reducing the reliance on LLM-based inference. RAG-HAR+ achieves higher performance than RAG-HAR on four datasets: USC-HAD, MHEALTH, HHAR, and Skoda, demonstrating that the adaptive feature-group representation improves retrieval quality and contributes to stronger classification outcomes. Compared with prior deep learning baselines, the results further show that RAG-HAR+ remains highly competitive while preserving the training-free retrieval-augmented design of RAG-HAR.




Although the performance gains over RAG-HAR are modest on some datasets, they are noteworthy because RAG-HAR+ achieves these results with substantially lower online LLM inference. As shown in Fig. 4, RAG-HAR+ substantially reduces per-sample token usage and inference latency compared with RAG-HAR. Unlike RAG-HAR, which invokes the LLM for every sample, RAG-HAR+ first relies on retrieval-based classification and uses the LLM only for ambiguous cases. RAG-HAR+ therefore provides a more efficient operating point by maintaining competitive recognition performance while reducing token usage, API cost, and inference latency. This makes the proposed pipeline more suitable for resource-constrained mobile environments where continuous sensor streams can otherwise lead to repeated and costly LLM invocations.







TABLE II: End-to-end benchmark comparison with the SOTA non-LLM and LLM HAR baselines.




Dataset	
Method	
Acc.	
F1	


USC-HAD	
Triplet LSTM (HTL-SB) [19]	
–	
62.80	


Transformer-like architecture  [19]	
–	
55.00	


DeepConvLSTM  [19]	
–	
46.00	


Sensor-LLM [11]	
62.60	
61.20	


RAG-HAR	
57.20	
58.63	


RAG-HAR+	
60.62	
60.12	


PAMAP2	
Triplet LSTM (OTL) [19]	
–	
90.40	


b-LSTM-S  [19]	
–	
86.80	


ADFE  [20]	
85.69	
77.84	


HARGPT [17]	
32.11	
31.57	


LLM as Virtual Annotators  [28]	
56.70	
53.80	


RAG-HAR	
91.60	
91.12	


RAG-HAR+	
90.35	
90.60	


MHEALTH	
ADFE [20]	
96.72	
96.47	


METIER  [20]	
94.42	
94.09	


MC-CNN  [20]	
89.69	
87.42	


RAG-HAR	
96.91	
96.74	


RAG-HAR+	
98.35	
98.19	


GOTOV	
ALAE-TAE-CutMix+ [21]	
–	
79.40	


Attend and Discriminate  [21]	
-	
76.20	


Att. Model  [21]	
-	
70.70	


RAG-HAR	
81.55	
79.92	


RAG-HAR+	
76.51	
75.97	


HHAR	
Enhanced CPC [22]	
–	
59.25	


CPC  [22]	
-	
59.17	


SimCLR  [22]	
-	
52.84	


RAG-HAR	
58.61	
59.86	


RAG-HAR+	
62.70	
61.02	


Skoda	
ALAE-TAE-CutMix+ [21]	
–	
94.80	


Attend and Discriminate  [21]	
-	
92.80	


b-LSTM-S  [21]	
-	
92.10	


RAG-HAR	
96.04	
95.21	


RAG-HAR+	
97.73	
97.74	












Fig. 3: 
(a) Average online LLM token usage.
(b) Average inference latency



Fig. 4: Comparison of RAG-HAR and RAG-HAR+. For RAG-HAR, the blue bars indicate retrieval F1, while the red bars show the final F1 after LLM classification. For RAG-HAR+, the blue bars show the F1 achieved through retrieved-neighbor majority voting, and the stacked red segments indicate the additional gain contributed by the Ambiguity Resolver Agent.







IV-B LLM Cost Analysis



This subsection analyzes the LLM usage and cost of RAG-HAR+. We report offline and online costs separately because they occur at different stages of the pipeline. The offline cost corresponds to the Retrieval Designer Agent, which is executed once for each dataset configuration. After this step, the selected feature groups and weights are fixed and reused during inference. Therefore, for the offline stage, we report the total token usage per dataset in Table III. Since absolute dollar estimates may vary with changes in API pricing, we use token counts and relative reductions as more stable measures of cost efficiency.




For online inference, we compare RAG-HAR+ with RAG-HAR in terms of token usage. In RAG-HAR, every test sample is sent to the LLM after retrieval, so the online cost grows directly with the number of test samples. In contrast, RAG-HAR+ invokes the Ambiguity Resolver Agent only when majority voting over the retrieved neighbors is undecided. To make the comparison clear, we report both the total token usage over the full test set and the average token usage per test sample. Total token usage reflects the actual cost of evaluating each dataset, while per-sample token usage normalizes for differences in test-set size. These results are summarized in Table IV and Fig. 4(a). The per-sample prompt size generally increases with the number of sensor channels, since more channel-wise descriptors must be included in the prompt. For example, the Skoda dataset has 60 channels, resulting in approximately 132.9K tokens (per sample), which fits comfortably within the 400k-token context window of gpt-5-mini [29].




TABLE III: Offline LLM token usage by Retrieval Designer Agent in RAG-HAR+. This one-time cost is incurred once per dataset configuration.



Dataset	
Input	
Output	
Total	




USC-HAD	
17,929	
3,996	
21,925	


PAMAP2	
18,011	
3,536	
21,547	


MHEALTH	
18,985	
4,044	
23,029	


GOTOV	
18,546	
5,095	
23,641	


HHAR	
16,712	
3,427	
20,139	


Skoda	
18,084	
3,811	
21,895	


Total	
108,267	
23,909	
132,176	





TABLE IV: Online LLM token usa
  - rev_ev_bc67b6bbcaa3a40b8f447410 · wrk_f1aa00b8dfb4c0616a334d9f · parsed_2c3d86fad015b32eefaf1a6c [0, 8000): 
Random Feature Pruning for Multi-Class Classification

Journal: Pattern Recogintion


Mohammad Amin Omidi

Email: mamin.omidi@shahed.ac.ir

Affiliation: Information Theoretic Learning Systems Laboratory (ITLSL), Department of Electrical Engineering, Shahed University, Tehran, Iran

  
Babak Seyfe

Email: seyfe@shahed.ac.ir

Affiliation: Information Theoretic Learning Systems Laboratory (ITLSL), Department of Electrical Engineering, Shahed University, Tehran, Iran

Corresponding author: Corresponding author

  
Shahrokh Valaee

Email: valaee@ece.utoronto.ca

Affiliation: Department of Electrical and Computer Engineering, University of Toronto, Toronto, Canada



Abstract

    
Weighted sums of random kitchen sinks (W-RKS) is a commonly used feature extraction technique for supervised learning tasks. A major drawback of this method is the redundancy and ineffectiveness of many extracted random features. This paper investigates efficient methods for reducing such redundancy in multi-class classification problems. We specifically formulate feature selection as a variant of the sequentially nested model selection problem and introduce the Successive Empirical Excess Risk Difference Maximization (SEED-MAX) algorithm. It recursively computes empirical risks to identify the most parsimonious yet informative set of features. We derive an analytical lower bound for the probability of correct feature selection by the SEED-MAX algorithm. This lower bound on the probability of correct feature selection can be made arbitrarily close to one by increasing the training dataset size.
To further enhance the rate of pruning, we evaluate the features retained by SEED-MAX using the Fisher test (F-Test). Empirical evaluations on UCR time-series classification datasets show that the sequential application of SEED-MAX with the Fisher test achieves approximately 92 percent rate of pruning with negligible degradation in classification accuracy. Implementations of the SEED-MAX and SEED-MAX-F-Test methods are available at https://github.com/OmidiAmin/seed-max-ftest.

  



Keywords: 

Weighted sums of random kitchen sinks (W-RKS), time-series classification, supervised feature selection, sequentially nested model selection, Fisher test




1 Introduction



A trending feature extraction technique for supervised learning tasks is weighted sums of random kitchen sinks (W-RKS) [1], which is a generalization to random Fourier features (RFF) [2] and a successor to extreme learning machine (ELM) [3; 4; 5]. This method has led to the creation of many practical algorithms [6; 7; 8; 9; 10; 11; 12; 13; 14].




Instead of extracting features through an optimization process, one can generate a large number of features by random sampling (from an appropriately specified distribution). Then, the regression weights for these randomly generated features are estimated from the training data, and the weighted sum of these random features is used for the label prediction. By deploying a sufficiently large number of random samples, it has been demonstrated both theoretically [1; 2; 6; 7; 15; 16; 17; 18; 19; 20; 21; 22; 23; 24] and empirically [1; 2; 8; 9; 10] that the effectiveness of feature extraction using random sampling is comparable to that achieved through training with a particular infinite-dimensional feature map within a reproducing kernel Hilbert space (RKHS). Moreover, since randomization is computationally cheaper than optimization, W-RKS has low computational complexity in its training phase [1]. As a result, learning with W-RKS is a kind of approximation to learning with kernel methods [25].




Although W-RKS simplifies learning via random sampling, its sampling distribution is decoupled from the data distribution, which can lead to many redundant random features that do not contribute to label prediction. This limitation has been highlighted in recent studies [7; 26; 27; 28; 29; 30; 31].




A way to reduce the redundancy of random sampling is to employ importance sampling [6; 7]. However, a key limitation of this approach is that the importance sampling distribution is computed solely from the input samples in the training data, without leveraging the relationship between inputs and labels.




One can implement a supervised feature selection method to address the above issue, which retains only the features that significantly contribute to label prediction
[27; 28; 29; 30; 31].




In this regard, in [27] a fast feature selection method is introduced, termed enhanced ROCKET (E-ROCKET), to reduce the computational complexity of learning with random convolutional kernel transform (ROCKET) [8; 9] features while empirically preserving the probability of correct time-series classification. More recently, Keshavarzian and Valaee [29] applied Fisher test [32; 33] as a post-processing step to E-ROCKET, achieving approximately a threefold improvement in the rate of pruning. They referred to their method as hierarchical variable selection (HIERVAR) [29].
Other supervised feature selection methods for pruning random features have also been proposed in [28; 30; 31], which rely on heuristic sparse optimization techniques to remove redundant features. Among these, pruning ROCKET (POCKET) [30] is an efficient implementation of a widely used sparse learning optimization algorithm known as the alternating direction method of multipliers (ADMM), originally introduced in [34] and later applied to deep neural network compression in [35]. Detach-ROCKET [31] is another state-of-the-art method based on the backward elimination technique [36], which is a simple and widely adopted sparse optimization approach.




All the aforementioned methods have empirically investigated feature selection to reduce the redundancy of random features, yet they lack a learning guarantee. Additionally, a critical question remains unanswered in the literature: To what extent can random features be pruned in a multi-class classification task, particularly when the number of classes is large, while still ensuring accurate label prediction?




We have addressed the above question in the following way: First, we have formulated feature selection as a problem of selecting a model from a sequence of nested models. Subsequently, we have proposed a method for estimating the most parsimonious model that utilizes the smallest number of features while achieving the minimum error. Our feature selection method approximates the most parsimonious model by identifying the change point in the trend of empirical risk minima for the nested sequence of models. We demonstrate, both empirically and theoretically, that the proposed method retains the subset of informative features with high probability.




In summary, the main contributions of this paper are as follows:





1. 

We formulate feature selection as a special case of model selection over a sequence of nested models. By ranking the randomly generated features according to the norms of the trained regression weight vectors, the feature selection process is significantly simplified, and the search space is reduced to a discrete interval whose length is equal to the total number of random features.




2. 

We propose a new consistent feature selection method (see (19) and Algorithm 1) for W-RKS, called successive empirical excess risk difference maximization (SEED-MAX), that estimates the smallest possible number of features (over sorted features) needed to guarantee non-significant degradation in the prediction performance of the labels. We establish a lower bound on the probability of correctly estimating the minimum number of random features required to achieve the global minimum risk over sequentially nested models (Theorem 2).




3. 

Empirical feature sorting based on trained regression weights can retain redundant collinear features. To address this, we introduce a post-processing step in SEED-MAX that employs the Fisher test. The resulting combined method, SEED-MAX-F-Te
  - rev_ev_546032f0bc47a17003ea2c9b · wrk_f1aa00b8dfb4c0616a334d9f · parsed_2c3d86fad015b32eefaf1a6c [8000, 16000): st, effectively reduces feature sorting errors and yields a more refined feature set.




4. 

Our experimental results on real data (Table 1, Fig. 3, Fig. 4, and Fig. 5) and synthetic data (Fig. 6 on page 6 of the Supplementary Materials) demonstrate that, in scenarios with a large number of classes, our proposed methods achieve the highest pruning rates among state-of-the-art approaches, without significant degradation in the probability of correct classification. Moreover, through a synthetic experiment (see Fig. 2), we compare the lower bound in (20) from Theorem 2 with the exact probability of correctly detecting the true underlying pruned model. This figure shows that the derived lower bound closely tracks the exact probability of identifying the true underlying pruned model and exhibits very low sensitivity to variations in the training dataset size.








The remainder of this paper is organized as follows: Section 2 provides a concise overview of the W-RKS method and its primary challenges. Section 3 formulates the feature selection problem as a special case of sequentially nested model selection. In Section 4, we introduce SEED-MAX, our consistent and practical feature selection method. Section 5 presents the theoretical analysis of the SEED-MAX algorithm. In Section 6, we introduce the use of the Fisher test as a post-processing step for the SEED-MAX algorithm, resulting in a variant referred to as the SEED-MAX-F-Test. Sections 7 and 8 are dedicated to empirical studies and conclusions, respectively.
A detailed proof of our main analytical result concerning SEED-MAX (Theorem 2) is provided in A.
A detailed explanation of multi-class classification using random sampling, along with additional evaluations of SEED-MAX on a synthetic dataset, are provided in Supplementary Materials.




1.1 Notations



We use bold italic lowercase letters to represent vectors and bold italic uppercase letters for matrices. For a real matrix  \boldsymbol{W}\in\mathbb{R}^{J\times K} , where  J  and  K  are natural numbers,  \boldsymbol{w}_{k}  denote the vector corresponding to the  k -th column of the matrix  \boldsymbol{W} , respectively. The symbol  [K]  represents the set  \{1,\dots,K\} , where  K  is a natural number.
Calligraphic letters (e.g.,  \mathcal{F} ,  \mathcal{G} , and  \mathcal{J} ) are used to represent the sets or families of functions.
The symbol  \lVert\boldsymbol{W}\rVert_{F}  denotes the Frobenious norm of the matrix  \boldsymbol{W} . The set of non-negative real numbers is denoted by  \mathbb{R}^{+} .
The  l_{p}  norm (or semi-norm) of  \boldsymbol{w}\in\mathbb{R}^{K}  is defined as  \lVert\boldsymbol{w}\rVert_{p}=\left(\sum_{k=1}^{K}|w_{k}|^{p}\right)^{\frac{1}{p}} , where  p>0 . The symbol  \lfloor\cdot\rfloor  denotes the floor operation, defined as  \lfloor x\rfloor:=\max\{m\in\mathbb{Z}|m\leq x\} , where  \mathbb{Z}  represents the set of all integers.








2 Weighted Sums of Random Kitchen Sinks



At first, we review W-RKS as one of the generalized methods for learning with random features. Let us define the training dataset  \mathcal{D}=\{(\boldsymbol{x}_{n},\boldsymbol{y}_{n})\}_{n=1}^{N} , where each  M -dimensional input vector  \boldsymbol{x}_{n}\in\mathcal{X} ,  n=1,\dots,N , is sampled from the input domain  \mathcal{X}\subseteq\mathbb{R}^{M}  and paired with a  J -dimensional vector-valued label11
            1
            
            
            
          For multi-class classification problems, vector-valued labels can be constructed using one-hot encoding. A more detailed discussion on the treatment of multi-class classification, including how the main analytical result in [1] for binary classification can be extended to the multi-class setting, is provided in Section 1 of Supplementary Materials.  \boldsymbol{y}_{n}\in\mathcal{Y} , where  \mathcal{Y}\subseteq\mathbb{R}^{J} .




We assume that every input-label pair  (\boldsymbol{x},\boldsymbol{y})  in the training data is drawn independently from an unknown and fixed distribution  P(\boldsymbol{x},\boldsymbol{y}) . Our goal is to create a mapping from inputs to labels using a hypothesis function  \boldsymbol{f}:\mathcal{X}\rightarrow\mathcal{Y}  that accurately predicts the labels. To accomplish this, the W-RKS method initially samples  K  random  I -dimensional parameter vectors, denoted as  \boldsymbol{\theta}_{1},\dots,\boldsymbol{\theta}_{K}\in\mathbb{T} , where  \mathbb{T}\subseteq\mathbb{R}^{I} . These vectors are drawn independently and identically from a specified distribution  Q(\boldsymbol{\theta}) . For simplicity, these sampled parameters are collectively represented as  \boldsymbol{S}:=[\boldsymbol{\theta}_{1},\dots,\boldsymbol{\theta}_{K}] . Subsequently, using a feature function  \phi(\cdot,\cdot):\mathcal{X}\times\mathbb{T}\rightarrow[-1,1] , the hypothesis function  \boldsymbol{f}  is defined as  \boldsymbol{f}(\boldsymbol{x})=\boldsymbol{W}\boldsymbol{\phi}(\boldsymbol{x},\boldsymbol{S}) , for all  \boldsymbol{x}\in\mathcal{X} , where  \boldsymbol{W}\in\mathbb{R}^{J\times K}  is the weight matrix associated with  \boldsymbol{f} , and




	
 \boldsymbol{\phi}(\boldsymbol{x},\boldsymbol{S}):=[\phi(\boldsymbol{x},\boldsymbol{\theta}_{1}),\dots,\phi(\boldsymbol{x},\boldsymbol{\theta}_{K})]^{T}. 	
	
(1)	


We define the family of hypothesis functions  \mathcal{F}_{k} ,  k\in[K] , as follows




	
 \displaystyle\mathcal{F}_{k}:=\bigg\{\boldsymbol{f}\bigg|~\boldsymbol{f}(\boldsymbol{x})=\sum_{i=1}^{k}\boldsymbol{w}_{i}\phi(\boldsymbol{x},\boldsymbol{\theta}_{u_{i}}),~\boldsymbol{x}\in\mathcal{X},\boldsymbol{w}_{i}\in\mathbb{R}^{J},u_{i}\in[K],i\in[k]\bigg\}. 	
	
(2)	


Based on the definition in (2),  \mathcal{F}_{k}  contains all functions with less than or equal to  k  randomly generated features.
The risk minimizer function  \boldsymbol{f}^{*}_{k}(\boldsymbol{x})  over the W-RKS family  \mathcal{F}_{k}  is defined as follows [1; 6; 7]




	
 \boldsymbol{f}^{*}_{k}=\operatorname*{argmin}_{\boldsymbol{f}\in\mathcal{F}_{k}}R[\boldsymbol{f}], 	
	
(3)	


where




	
 R[\boldsymbol{f}]=\int_{\mathcal{X}\times\mathcal{Y}}l(\boldsymbol{f}(\boldsymbol{x}),\boldsymbol{y})\text{d}P(\boldsymbol{x},\boldsymbol{y}), 	
	
(4)	


is the risk functional,  l:\mathcal{X}\times\mathcal{Y}\rightarrow\mathbb{R}^{+}  is the loss function, and  P(\boldsymbol{x},\boldsymbol{y})  represents the fixed but unknown distribution of the input and label vector pairs, respectively.
Since the data distribution  P(\boldsymbol{x},\boldsymbol{y})  is unknown, the risk functional  R[\boldsymbol{f}]  in (3) is generally not accessible. However, it can be approximated by the empirical risk functional  \hat{R}[\boldsymbol{f}] , defined as follows [1; 6; 7]




	
 \hat{R}[\boldsymbol{f}]:=\frac{1}{N}\sum_{n=1}^{N}l(\boldsymbol{f}(\boldsymbol{x}_{n}),\boldsymbol{y}_{n}). 	
	
(5)	





By replacing the risk functional  R[\boldsymbol{f}]  in (3) with the empirical risk functional  \hat{R}[\boldsymbol{f}] , and introducing a regularization term alongside the loss function to control computational complexity, we obtain [1; 6; 7]




	
 \hat{\boldsymbol{f}}_{k}=\operatorname*{argmin}_{\boldsymbol{f}\in\mathcal{F}_{k}}\left\{\hat{R}[\boldsymbol{f}]+\frac{\lambda}{N}\lVert\boldsymbol{W}\rVert_{F}^{2}\right\}, 	
	
(6)	


where  \lambda>0  is the regularization constant and  \boldsymbol{f}(\boldsymbol{x})=\boldsymbol{W}\boldsymbol{\phi}(\boldsymbol{x},\boldsymbol{S}) . For inference tasks, it is reasonable to expect that the empirical risk minimizer  \hat{\boldsymbol{f}}_{k}  in (6) provides a close approximation to the true risk minimizer  \boldsymbol{f}^{*}_{k}  in (3). For this to hold, it is necessary that the empirical risk  \hat{R}[\boldsymbol{f}]  be a close approximation of the risk  R[\boldsymbol{f}] , for every  \boldsymbol{f}\in\mathcal{F} . The following definition introduces a class of loss functions for which this property holds as the training dataset size increases.




Definition 
  - rev_ev_0061fd7d90bf97dd85577ad7 · wrk_f1aa00b8dfb4c0616a334d9f · parsed_2c3d86fad015b32eefaf1a6c [16000, 24000): 1 (Glivenko-Cantelli (GC) Class of Loss Functions [37; 38]).


The class of loss functions  \mathcal{L}=\left\{l(\boldsymbol{f}(\cdot),\cdot)\middle|\boldsymbol{f}\in\mathcal{F}\right\}  over the domain  \mathcal{X}\times\mathcal{Y}  with a given distribution  P(\boldsymbol{x},\boldsymbol{y})  is said to be Glivenko-Cantelli class if for every  \epsilon>0  the following holds




	
 \lim_{N\rightarrow\infty}\mathbb{P}\left[\sup_{\boldsymbol{f}\in\mathcal{F}}\left|\frac{1}{N}\sum_{n=1}^{N}l(\boldsymbol{f}(\boldsymbol{x}_{n}),\boldsymbol{y}_{n})-R[\boldsymbol{f}]\right|>\epsilon\right]=0. 	
	
(7)	







For every bounded loss function (e.g., the squared error loss with bounded inputs), Hoeffding’s inequality (see Lemma 4.5 in [39]) holds, which is a specific case of the Glivenko–Cantelli condition in Definition 1.




The condition in (7) can be expressed as an equivalent  \epsilon - \delta  definition of the limit [38]. For every  \delta\in(0,1] , there exists an upper bound  \epsilon(N,\delta)  of the order  o(1)  and a positive integer  N_{1}  such that for all  N\geq N_{1} , the following inequality holds




	
 \displaystyle\mathbb{P}\left[\sup_{\boldsymbol{f}\in\mathcal{F}}\left|\hat{R}[\boldsymbol{f}]-R[\boldsymbol{f}]\right|>\epsilon(N,\delta)\right]\leq\delta. 	
	
(8)	





Due to the lower computational complexity of randomization than optimization, W-RKS is a fast method [1], and from learning guarantees in [1; 6; 7], with a sufficiently large number of random samples  K  and dataset size  N , the solution in (6) will be close to the risk minimizer in (3).




Since the features in (1) are generated randomly, it is likely that many of these  K  random features do not significantly contribute to the label prediction. Thus, we can safely eliminate these redundant features without notably affecting performance. Given  K  random features, we investigate how we can reduce the number of these features to  \hat{k}<K  such that  \hat{k}  is the minimum possible value that preserves the label prediction performance.
This problem can be cast as a special case of nested model selection [37] which has some practically and theoretically useful properties.






3 Feature Selection Through Sequentially Nested Model Selection



This section presents the feature selection problem for W-RKS as a specific instance of nested model selection.
Before proceeding, it is essential to review certain definitions and theorems from [37].




Definition 2 (Nested Models [37]).


Consider two families of hypothesis functions  \mathcal{F}_{1}  and  \mathcal{F}_{2}  with the input domain  \mathcal{X} , whose learnable parameters are from domains  \Omega_{1}  and  \Omega_{2} , respectively. The family  \mathcal{F}_{1}  is said to be nested in  \mathcal{F}_{2} , denoted by  \mathcal{F}_{1}\subseteq\mathcal{F}_{2} , if and only if for every  \boldsymbol{f}_{1}\in\mathcal{F}_{1}  with the associated learnable parameter  \boldsymbol{W}_{1}\in\Omega_{1} , there is a function  \boldsymbol{f}_{2}\in\mathcal{F}_{2}  with the associated learnable parameter  \boldsymbol{W}_{2}\in\Omega_{2}  such that for all  \boldsymbol{x}\in\mathcal{X} ,  \boldsymbol{f}_{1}(\boldsymbol{x})=\boldsymbol{f}_{2}(\boldsymbol{x}) . Moreover, a model class  \{\mathcal{F}_{k}\}_{k=1}^{K}  is said to be sequentially nested class, denoted by  \mathcal{F}_{1}\subseteq\mathcal{F}_{2}\subseteq\dots\subseteq\mathcal{F}_{K} , if for  K>2 , every  i,j\in[K] , with  i\leq j ,  \mathcal{F}_{i}  is nested in  \mathcal{F}_{j} .






Based on the definition of the sequentially nested class, the following useful property holds.




Theorem 1 (From [37]).


For the sequentially nested model class  \{\mathcal{F}_{k}\}_{k=1}^{K}  with respective risk minimizers  \{\boldsymbol{f}^{*}_{k}\}_{k=1}^{K} , there is a model index  k^{*}\in[K]  with the following property




	
 R[\boldsymbol{f}^{*}_{1}]\geq\dots\geq R[\boldsymbol{f}^{*}_{k^{*}-1}]>R[\boldsymbol{f}^{*}_{k^{*}}]=\dots=R[\boldsymbol{f}^{*}_{K}]. 	
	
(9)	







Proof.


See the proof of Corollaray 3 in [37].
∎






Let us define the global minimum risk  R^{*}  as follows




	
 \displaystyle R^{*}:=\min_{k\in[K]}R[\boldsymbol{f}^{*}_{k}]. 	
	
(10)	


According to (9),  k^{*}  denotes the index of the most parsimonious family22
            2
            
            
            
          The most parsimonious family refers to the family of functions that includes the global risk minimizer while having the minimum number of learnable parameters (see page 100 of [40]). of functions where the global minimum risk  R^{*}  is achievable. Our goal is to create a method for estimating the model index  k^{*}  based on the provided training data.
In practice, the true risk values are not accessible. Instead, we can use the sequence of empirical risks  \{\hat{R}[\hat{\boldsymbol{f}}_{k}]\}_{k=1}^{K}  to estimate the model index  k^{*} . As stated in Lemma 1 of [37], the sequence of empirical risks for sequentially nested classes is non-increasing. Consequently, the following relationships hold




	
 \displaystyle\hat{R}[\hat{\boldsymbol{f}}_{1}]\geq\hat{R}[\hat{\boldsymbol{f}}_{2}]\dots\geq\hat{R}[\hat{\boldsymbol{f}}_{K}]. 	
	
(11)	


From the sequence of empirical risks in (11), we aim to obtain a reliable estimate  \hat{k}  of  k^{*} , the most parsimonious model index. To this end, we exploit the properties of nested models. Before proceeding, we demonstrate how nested model selection applies to the feature selection problem.




Based on Definition 2, the families of functions constructed according to (2) are sequentially nested. However,
there is a major challenge in feature selection over the families  \{\mathcal{F}_{k}\}_{k=1}^{K} , which is the necessity of evaluating each of the  \binom{K}{k}  possible combinations of  k  features during empirical risk minimization. This requirement leads to an exponential growth in computational complexity, rendering feature selection over the families  \{\mathcal{F}_{k}\}_{k=1}^{K}  computationally infeasible.
To address this challenge, we start by ranking the features in order of their importance, from the most to the least significant. We then construct a sequentially nested model class using this ranking to enable efficient feature selection. In the following, we elaborate on the method used for ranking the features.




Consider the hypothesis function  \hat{\boldsymbol{f}}(\boldsymbol{x})=\hat{\boldsymbol{W}}\boldsymbol{\phi}(\boldsymbol{x},\boldsymbol{S}) , which is derived from the empirical risk minimization in (6) over the family  \mathcal{F}_{K} . We denote  \boldsymbol{r}=[r_{1},\dots,r_{K}]^{T}  to be an ordering over the set  [K]  in a way that the following property holds




	
 \left\lVert\hat{\boldsymbol{w}}_{r_{1}}\right\rVert_{p}\geq\left\lVert\hat{\boldsymbol{w}}_{r_{2}}\right\rVert_{p}\geq\dots\geq\left\lVert\hat{\boldsymbol{w}}_{r_{K}}\right\rVert_{p}, 	
	
(12)	


where  \hat{\boldsymbol{w}}_{r_{k}} ,  k\in[K]  denotes the  r_{k} -th column of  \hat{\boldsymbol{W}} , which is assigned to the rank  k  according to the ordering in (12).
According to this ordering, the feature  \boldsymbol{\phi}(\cdot,\boldsymbol{\theta}_{r_{1}})  is deemed to be the most significant, whereas  \boldsymbol{\phi}(\cdot,\boldsymbol{\theta}_{r_{K}})  is viewed as the least significant.
Based on the vector  \boldsymbol{r} , we define the family  \mathcal{G}_{k}  as follows




	
 \displaystyle\mathcal{G}_{k}:=\bigg\{\boldsymbol{g}\bigg|\boldsymbol{g}(\boldsymbol{x})=\sum_{i=1}^{k}\boldsymbol{w}_{i}\phi(\boldsymbol{x},\boldsymbol{\theta}_{r_{i}}),~\boldsymbol{x}\in\mathcal{X},~\boldsymbol{w}_{i}\in\mathbb{R}^{J},i\in[k]\bigg\}. 	
	
(13)	


It immediately follows from the above definition that the class  \{\mathcal{G}_{k}\}_{k=1}^{K}  is sequentially nested.
Thanks to (3) and (6), for each  k\in[K] , we define  \boldsymbol{g}^{*}_{k}  and  \hat{\boldsymbol{g}}_{k}  as the risk minimizer and (regularized) empirical risk minimizer 
  - rev_ev_6bbac7e63dbb6887b301ab0d · wrk_f1aa00b8dfb4c0616a334d9f · parsed_2c3d86fad015b32eefaf1a6c [24000, 32000): solutions over the families  \{\mathcal{G}_{k}\}_{k=1}^{K} , respectively.
Considering that  \{\mathcal{G}_{k}\}_{k=1}^{K}  is a sequentially nested family of functions, the relationships in equations (9) and (11) also hold true for this family.




In what follows, we demonstrate that some subsets of  \{\mathcal{G}_{k}\}_{k=1}^{K}  are also can be sequentially nested. This property, which is established in Proposition 1, will be effectively leveraged in the subsequent section to simplify the feature selection process.




Proposition 1 (Nestedness over Sub-classes).


Consider the sequentially nested class  \{\mathcal{G}_{k}\}_{k=1}^{K} , where  \mathcal{G}_{k}  is defined in (13) based on the ordering  \boldsymbol{r}:=[r_{1},\dots,r_{K}]^{T}  that satisfies the property in (12). Let  \boldsymbol{u}:=[u_{1},\dots,u_{\tilde{K}}]^{T} , where  \tilde{K}\leq K  is a fixed positive integer, and  u_{k}\in[K]  such that  u_{1}<u_{2}<\dots<u_{\tilde{K}}  holds. It then follows that the subsampled class  \{\mathcal{G}_{u_{k}}\}_{k=1}^{\tilde{K}}  also retains the sequentially nested property.






Proof.


From the definition in (13), the assumption that the sequence  (u_{k})_{k=1}^{\tilde{K}}  is ascending, and the transitivity of the nesting operation (i.e., for every  k\in[K-2] ,  \mathcal{G}_{k}\subseteq\mathcal{G}_{k+1}  and  \mathcal{G}_{k+1}\subseteq\mathcal{G}_{k+2}  imply  \mathcal{G}_{k}\subseteq\mathcal{G}_{k+2} ), it immediately follows that
 \mathcal{G}_{u_{1}}\subseteq\dots\subseteq\mathcal{G}_{u_{\tilde{K}}} . As a result,  \{\mathcal{G}_{u_{k}}\}_{k=1}^{\tilde{K}} 
forms a sequentially nested class.
∎






In the following sections, we demonstrate that the first-order and second-order differences of empirical risk sequences, which are defined below, are useful for estimating the number of informative features based on vector  \boldsymbol{r} .




Definition 3 (Successive Empirical Excess Risk (SEER) Sequence [37]).


We refer to the sequence  \{\Delta\hat{R}_{k}\}_{k=1}^{K-1}  as the successive empirical excess risk (SEER) sequence, where each  \Delta\hat{R}_{k}  is defined as follows




	
 \displaystyle\Delta\hat{R}_{k}:=\hat{R}[\hat{\boldsymbol{g}}_{k}]-\hat{R}[\hat{\boldsymbol{g}}_{k+1}]. 	
	
(14)	







It will be demonstrated in the subsequent sections that the successive differences of SEER, defined below, play a crucial role in estimation of  k^{*} .




Definition 4 (Successive Empirical Excess Risk Difference Sequences (SEEDS)).


We refer to the sequence  \{\Delta^{2}\hat{R}_{k}\}_{k=2}^{K-1}  as the Successive Empirical Excess Risk Difference Sequence (SEEDS), where each  \Delta^{2}\hat{R}_{k}  is defined as follows




	
 \displaystyle\Delta^{2}\hat{R}_{k}:=\Delta\hat{R}_{k-1}-\Delta\hat{R}_{k}. 	
	
(15)	







Based on the established definitions and properties, we are ready to introduce our feature selection algorithm in the following section.






4 Successive Empirical Excess Risk Difference Maximization



In the previous sections, we discussed feature extraction using W-RKS and illustrated how the feature selection problem can be reformulated as a specific case of sequentially nested model selection. Utilizing the characteristics of nested models and W-RKS features, we now introduce a method to estimate  k^{*}  within  [K] , the index of the most parsimonious family that includes the global risk minimizer.
As previously discussed, we constructed the sequentially nested families  \{\mathcal{G}_{k}\}_{k=1}^{K}  by incrementally adding features in accordance with the ordering established in (12). Based on (9),  k^{*}  can be interpreted as a change point in the trend of the risk sequence  \{R[\boldsymbol{g}^{*}_{k}]\}_{k=1}^{K}  over the sequentially nested class  \{\mathcal{G}_{k}\}_{k=1}^{K} .




Given the model index  k^{*} , the sequence  \small\{R[\boldsymbol{g}^{*}_{k}]\}_{k=1}^{K}  can be divided into two distinct subsequences:  \small\{R[\boldsymbol{g}^{*}_{k}]\}_{k=1}^{k^{*}-1}  and  \small\{R[\boldsymbol{g}^{*}_{k}]\}_{k=k^{*}}^{K} .
In the first subsequence,  \small\{R[\boldsymbol{g}^{*}_{k}]\}_{k=1}^{k^{*}-1} , the risk values are substantially larger than  R^{*}  which is defined in (10), and they exhibit a rapid decline as  k  increases. Conversely, in the second subsequence,  \small\{R[\boldsymbol{g}^{*}_{k}]\}_{k=k^{*}}^{K} , all the terms have converged to their minimum value,  R^{*} . Beyond  k^{*} , no further reduction in the risk values can be observed, reflecting the stabilization of the sequence at its optimal value.
However, the risk values  \small\{R[\boldsymbol{g}^{*}_{k}]\}_{k=1}^{K}  are not available, and we cannot locate  k^{*}  based on the expressed trend over the sequence  \small\{R[\boldsymbol{g}^{*}_{k}]\}_{k=1}^{K} .




Alternatively, we can investigate the trend of the sequence  \{\hat{R}[\hat{\boldsymbol{g}}_{k}]\}_{k=1}^{K}  for estimating  k^{*} . Intuitively, based on the Glivenko-Cantelli property in (7), as the training sample size  N  increases, the empirical risk values  \{\hat{R}[\hat{\boldsymbol{g}}_{k}]\}_{k=1}^{K}  almost surely converge to their corresponding risks, expressed as33
            3
            
            
            
          The intuition behind this will be formally justified in the proof of Theorem 2. In particular, refer to the PAC bound in (52) in A.




	
 \displaystyle\hat{R}[\hat{\boldsymbol{g}}_{k}]\xrightarrow[N\rightarrow\infty]{\text{a.s.}}R[\boldsymbol{g}^{*}_{k}],\quad\forall k\in[K], 	
	
(16)	


where  \xrightarrow[N\rightarrow\infty]{\text{a.s.}}  denotes almost sure convergence as  N  goes to infinity.
Consequently, we can estimate  k^{*}  by analyzing the behavior of the empirical risk sequence  \{\hat{R}[\hat{\boldsymbol{g}}_{k}]\}_{k=1}^{K} .
We aim to identify the model index  \hat{k}  that divides the sequence of empirical risk values  \{\hat{R}[\hat{\boldsymbol{g}}_{k}]\}_{k=1}^{K}  into two distinct subsequences  \{\hat{R}[\hat{\boldsymbol{g}}_{k}]\}_{k=1}^{\hat{k}-1}  and  \{\hat{R}[\hat{\boldsymbol{g}}_{k}]\}_{k=\hat{k}}^{K} , each exhibiting differing trends.




Based on the rate of reduction in the empirical risk, as quantified by  \Delta^{2}\hat{R}_{k}  in (15), we construct the SEEDS sequence  \{\Delta^{2}\hat{R}_{k}\}_{k=2}^{K-1} . The model index corresponding to the maximum value of this sequence is then identified as the change point in the trend of the empirical risk sequence. This criterion is mathematically expressed as follows:




	
 \displaystyle\hat{k}:=\operatorname{argmax}_{k\in[K-1]\setminus\{1\}}\Delta^{2}\hat{R}_{k}, 	
	
(17)	


where it is assumed that the most parsimonious model index  k^{*}  lies within  \{2,3,\dots,K-1\} , aligning with the search space
for the approximation  \hat{k} . While this optimization provides a structured approach to locate the change point  \hat{k} , it poses a significant computational challenge.
From the definition of  \Delta^{2}\hat{R}_{k}  in (15), determining  \hat{k}  requires computing three empirical risk minimization (ERM) solutions, namely  \hat{\boldsymbol{g}}_{k-1} ,  \hat{\boldsymbol{g}}_{k} , and  \hat{\boldsymbol{g}}_{k+1} , corresponding to the sequentially nested model families  \mathcal{G}_{k-1} ,  \mathcal{G}_{k} , and  \mathcal{G}_{k+1} , respectively. Consequently, in the worst-case scenario, calculating the entire sequence  \{\Delta^{2}\hat{R}_{k}\}_{k=2}^{K-1}  requires  K  retrainings to compute the ERM solutions  \{\hat{\boldsymbol{g}}_{k}\}_{k=1}^{K} .




Since  K  often corresponds to a large number in practical applications, this results in a computationally prohibitive runtime, making the direct implementation of this optimization infeasible for large-scale problems.
To address the computational challenge associated with the optimization in (17), we utilize the property described in Proposition 1, establishing that any subsample of sequentially nested families is also sequentially nested. Specifically, rather than comparing families that differ b
  - rev_ev_9fd6ffaa82ebb21aafe86b3e · wrk_f1aa00b8dfb4c0616a334d9f · parsed_2c3d86fad015b32eefaf1a6c [32000, 40000): y only one or two features, we partition the range of model indices  [K]  into (integer)  s  segments. Within this framework, comparisons are restricted to each segment’s starting and ending points.




Limiting the computations to these segment boundaries decreases the number of retraining operations  K  (in the worst case) to  s+1 , where the integer  s>0  and  s\ll K . This reduction significantly reduces the computational burden, making the optimization process feasible for large-scale applications.
Moreover, since the models being compared correspond to feature subsets that differ substantially (i.e., those at the segment boundaries), the differences in empirical risk values are more likely to be meaningful. This approach reduces the risk of erroneously identifying the change point  \hat{k}  due to marginal or negligible fluctuations in empirical risk values.




By leveraging this strategy, we achieve a more efficient and robust estimation of the change point  \hat{k} , addressing the limitations of the original optimization process.
Now, consider the sequentially nested class  \{\mathcal{G}_{k}\}_{k=1}^{K} . Let  k_{1}  and  k_{s+1} , where  k_{1}<k_{s+1} , be two positive integers within the range  [K] . To define the segment boundaries, we select  s-1  linearly spaced points  \{k_{i}\}_{i=2}^{s}  between  k_{1}  and  k_{s+1} , such that




	
 \displaystyle k_{1}<k_{2}<\cdots<k_{s}<k_{s+1}, 	
	
(18)	


where the integer  s>0  is the number of discrete line segments created by the above partitioning.
Based on Proposition 1, the sequence of families  \{\mathcal{G}_{k_{i}}\}_{i=1}^{s+1}  is sequentially nested. Consequently, it possesses a most parsimonious model index  k_{i^{*}}\in\{k_{i}\}_{i=1}^{s+1} , which we aim to identify.




We claim that the following optimization yields a probably approximately correct (PAC) estimate of  k_{i^{*}} . Denoting this estimate by  k_{\hat{i}}  it is defined as follows:




	
 k_{\hat{i}}:=\operatorname{argmax}_{k_{i}\in\{k_{j}\}_{j=1}^{s+1}}\Delta^{2}\hat{R}_{k_{i}}, 	
	
(19)	


where  \Delta^{2}\hat{R}_{k_{i}}:=\Delta\hat{R}_{k_{i-1}}-\Delta\hat{R}_{k_{i}} , and  \Delta\hat{R}_{k_{i}}:=\hat{R}[\hat{\boldsymbol{g}}_{k_{i}}]-\hat{R}[\hat{\boldsymbol{g}}_{k_{i+1}}] . We refer to the optimization described above as Single-Layer Successive Empirical Excess Risk Difference Maximization (SL-SEED-MAX). As previously mentioned, the SL-SEED-MAX method involves at most  s+1  retraining. However, this efficiency comes at a cost that  k_{\hat{i}}  may exceed  \hat{k}  as defined in (17), which may result in retaining a larger number of features. Specifically,  \hat{k}  lies within the (updated) discrete search interval  (k_{\hat{i}-1},k_{\hat{i}}] . For the case where  k_{1}=1  and  k_{s+1}=K , the length of this interval is approximately  \lfloor\frac{K}{s}\rfloor . For large values of  K , this length can be quite substantial, potentially leading to the retention of more redundant features.



 Refer to caption 
Figure 1: A visual illustration of the SEED-MAX algorithm (Algorithm 1).



To address this issue, as illustrated in Fig. 1, the SL-SEED-MAX algorithm can be recursively applied to reduce the length of the feature selection search interval to a desirable small value. Algorithm 1 provides the details of this procedure.
At the first layer of feature selection, applying SL-SEED-MAX to the entire discrete search interval  [1,K]  yields a smaller interval  (k_{\hat{i}-1}^{(1)},k_{\hat{i}}^{(1)}] , which contains  \hat{k}  and has a maximum length of  \lfloor\frac{K}{s}\rfloor . After  t  successive applications of SL-SEED-MAX, the search interval is reduced to  (k_{\hat{i}-1}^{(t)},k_{\hat{i}}^{(t)}] , with a maximum length of  \lfloor\frac{K}{s^{t}}\rfloor .
After  \lfloor\log_{s}K\rfloor  repeats of SL-SEED-MAX, the length of the search interval is reduced to ensure it contains only  \hat{k} .




We refer to this iterative application of SL-SEED-MAX, as described in (19), as the Multi-Layer SEED-MAX (ML-SEED-MAX) algorithm, or simply SEED-MAX for brevity. The detailed implementation of the SEED-MAX algorithm is presented in Algorithm 1.
We will show in the next section that with high probability, the index  k^{*}  of the most parsimonious family over the original class  \{\mathcal{G}_{k}\}_{k=1}^{K}  will reside within the final search interval produced by Algorithm 1. Specifically, with high probability, we have  k^{*}\in(k_{\hat{i}-1}^{(t)},k_{\hat{i}}^{(t)}] .




Algorithm 1  Successive Empirical Excess Risk Difference Maximization (SEED-MAX) Algorithm


            1:
            
            
          Training data  \mathcal{D}=\{(\boldsymbol{x}_{n},\boldsymbol{y}_{n})\}_{n=1}^{N} ;
Feature vector  \boldsymbol{\phi}(\cdot,\boldsymbol{S})  defined in (1), where  \boldsymbol{S}  is a random sample matrix;
Number of segments  s ;
Depth parameter  t .




            2:
            
            
          Number of retained features  k_{\hat{i}}^{(t)} , which serves as a consistent estimate of  k^{*}  based on the sorting  \boldsymbol{r}  in (12);
Lower bound of the search interval after  t  iterations, denoted as  k_{\hat{i}-1}^{(t)} .




            3:
            
            
          Compute the sorting  \boldsymbol{r}  according to (12)




            4:
            
            
           l\leftarrow 1 ,  u\leftarrow K ,  j\leftarrow t 




            5:
            
            
          while  j>0  do




            6:
            
            
            Compute the sequence of indices  \{k_{i}\}_{i=1}^{s+1}  by partitioning the discrete interval  {l,\dots,u}  to  s  almost equal parts in a way that  k_{1}=l<k_{2}<\dots<k_{s+1}=u .




            7:
            
            
            Solve the optimization in (19) for sequentially nested class  \{\mathcal{G}_{k_{i}}\}_{i=1}^{s+1}  to obtain  k_{\hat{i}} .




            8:
            
            
             l\leftarrow k_{\hat{i}-1} 




            9:
            
            
             u\leftarrow k_{\hat{i}} 




            10:
            
            
             j\leftarrow j-1 




            11:
            
            
          end while



            12:
            
            
           k_{\hat{i}}^{(t)}\leftarrow u 




            13:
            
            
           k_{\hat{i}-1}^{(t)}\leftarrow l 




            14:
            
            
          Outputs:  \boldsymbol{r} ,  k_{\hat{i}}^{(t)} , and  k_{\hat{i}-1}^{(t)} .









5 Theoretical Analysis of SEED-MAX



In this section, we derive a lower bound for the probability of correctly estimating  k^{*}  using the SEED-MAX algorithm.




Theorem 2.


Suppose that the classes of loss functions  \mathcal{L}_{k}=\{l(\boldsymbol{g}(\cdot),\cdot)|\boldsymbol{g}\in\mathcal{G}_{k}\} , with  k\in[K] , over the class  \{\mathcal{G}_{k}\}_{k=1}^{K}  are Glivenko-Cantelli, which means for every  \epsilon>0 , the relation (7) holds. Moreover, we assume that  \{(k,\Delta R_{k})\}_{k=1}^{k^{*}-1}  is strictly discrete midpoint concave44
                4
                
                
                
              From [41], for the strictly midpoint concave mappings it follows that  \Delta R_{i}+\Delta R_{j}<2\Delta R_{\lfloor\frac{i+j}{2}\rfloor}  for all  i,j\in[k^{*}-1] .. Then for every  \delta\in(0,\frac{1}{24(s-2)t}] , there exists a positive integer  N_{0}  such that for every  N\geq N_{0}  the following holds for the solution  k_{\hat{i}}^{(t)}  from Algorithm 1




	
 \mathbb{P}\left[k^{*}\in\left(k_{\hat{i}-1}^{(t)},k_{\hat{i}}^{(t)}\right]\right]\geq 1-24(s-2)t\delta, 	
	
(20)	


where  t  and  s  are the depth parameter and number of segments, respectively and  (k_{\hat{i}}^{(t)}-k_{\hat{i}-1}^{(t)})<\frac{K}{s^{t}} .






Proof.


See A.
∎






We define  a:=\frac{K}{s^{t}}  as the resolution parameter, which represents the length of the feature selection search interval after  t  successive applications of the SL-SEED-MAX search, 
  - rev_ev_5766cd257a991d0188a08b01 · wrk_efa9e65230f85caffe10f1d2 · parsed_6dc6e4e54ff27732c39bb04b [0, 8000): 
Scaling Time Series Classification via XAI-Driven Data Reduction



Davide Italo Serramazza ✉

  
Thach Le Nguyen

  
Georgiana Ifrim

E-mail {thach.lenguyen,georgiana.ifrim}@ucd.ie


Affiliation: School of Computer Science, University College Dublin, Ireland 

E-mail davide.serramazza@ucdconnect.ie



Abstract

    
Explainable AI (XAI) for time series has seen significant algorithmic growth, but its utility in providing measurable performance gains for downstream tasks remains under-explored. This paper bridges this gap by introducing drXAI, a novel methodology that repurposes XAI attribution methods for effective data reduction in Time Series Classification (TSC).
The core challenge in modern TSC is scalability; state-of-the-art models, such as Transformers, exhibit quadratic complexity relative to sequence length and linear complexity relative to the number of channels. This renders them computationally prohibitive for massive datasets. drXAI addresses this by using a fast, GPU-accelerated classifier (Hydra) to generate local attributions. We aggregate these into global feature importance scores and employ an automated elbow-cut heuristic to select the most salient features without requiring manual thresholds.
We evaluate our approach on both synthetic and real-world univariate and multivariate datasets. On synthetic benchmarks, drXAI successfully recovers ground-truth features where traditional baselines fail. On real-world data, drXAI achieves 80–90% data reduction while maintaining classification accuracy comparable to models trained on the full dataset. Most importantly, we show that drXAI allows resource-intensive models like ConvTran to scale to datasets that were previously inaccessible due to memory constraints. Our results show the benefits of using XAI not just for interpretability, but as a robust tool for feature selection and scalability in time series analysis. All our code and data are openly available.

  



1 Introduction



The field of Explainable AI (XAI) has experienced significant growth in recent years, particularly within the Time Series Classification (TSC) domain. A major focus of XAI is feature attribution, which quantifies the importance of input features for the model predictions. This area has seen considerable advances in the efficiency and effectiveness of attribution methods for time series data [24].




Despite these algorithmic advancements, the utility of XAI as a tool for achieving measurable performance gains in other computational tasks remains underexplored. Our work offers a paradigm shift: viewing XAI not only as interpreting complex models but also as a practical tool for enhancing model efficiency and scalability. This paper bridges this gap by introducing drXAI (Data Reduction with XAI), a novel attribution-agnostic methodology that repurposes attribution methods for effective feature selection in TSC. For many State-of-the-Art (SOTA) TSC models, the time complexity grows linearly with the number of features or even quadratically with sequence length (e.g., transformers); additionally, these models also require a huge amount of memory. This computational burden is often a limitation for training on massive, high-dimensional datasets. A way to scale these models is to train them on a reduced, yet highly informative, set of features. Our work directly enables this by using XAI to identify the most important features, thus reducing data dimensionality without sacrificing critical information. To our knowledge, this work is the first to use XAI for feature selection to scale time series classification methods.




drXAI is a wrapper feature selection method that operates in two stages: it first trains a TSC model, referred to as the explainer classifier, and then generates explanations for its predictions. In this work, accounting for speed, we use the GPU implementation of Hydra [4] as the explainer classifier, restrict attribution to the explainer set, a subset of the training set, and apply lightweight explainers such as Feature Ablation.




For Multivariate Time Series Classification (MTSC) datasets, we focus on channel selection. We propose a fast approach to compute global channel importance by aggregating the local attribution values, ranking the channels, and selecting a subset. We then retrain SOTA classifiers on the reduced data and measure the accuracy and computational gains. For UTSC datasets, we apply the same algorithm for computing global time point importance, which is then used for data reduction via consecutive time point selection.
This is especially effective for very long time series, where SOTA TSC methods do not scale well due to the requirement of extensive computational resources.




Our main contributions in this paper are:


1. 

We develop drXAI, a general framework that leverages XAI attribution to select features from MTSC and UTSC datasets. The algorithm is attribution-agnostic and is general enough to support both channel and time-point selection.
As part of this, we also investigate the background data used for simulating data missingness in attribution methods and propose Proto, a single-instance background outperforming the standard zeros baseline common in popular attribution methods [10].




2. 

Using synthetic MTSC data, we show that drXAI selects only informative channels, unlike baseline methods. On synthetic UTSC data, it successfully selects over 90% of relevant features, whereas baselines are limited to at most 33%. On real-world datasets, drXAI provides the best trade-off between data reduction and accuracy, most of the time matching the models trained on all features, for both MTSC and UTSC experiments.




3. 

We demonstrate that by using a fast classifier (Hydra) and a fast attribution method (Feature Ablation) for data selection, we can effectively train more accurate but resource-intensive models (e.g., ConvTran, MultiRocket-Hydra [13]). This enables computationally expensive models to train successfully, overcoming the bottleneck in use cases where the model cannot be trained on the entire dataset due to memory limits.




4. 

To encourage further research and reproducibility in this area, we make all our data and code publicly available11
                  1
                  
                  
                  
                https://github.com/mlgig/drXAI.










2 Background



2.1 Problem Definition



We represent a time series dataset  D  as a tensor, of dimensions  n\times d\times L  where  n ,  d , and  L  respectively represent the number of samples, channels, and time points in the data. In the UTS case,  d=1 .




A (trained) classification model  clf  predicts the class  c_{i}  of a time series instance  D_{i}  ( 1\leq i\leq n ). An explainer  exp  explains the  clf  predictions on  D  by producing a set of attribution maps  \mathcal{A} , a tensor of attributions with the same dimensions as  D  ( n\times d\times L ) where  \mathcal{A}_{i,j,k}  indicates the attribution (i.e., relevance) of  D_{i,j,k}  for the prediction of the model  clf  on the instance  D_{i} .




We denote the set of features as  {F}=\{f_{1},f_{2},\dots,f_{m}\}  where  m  is the total number of features. Each feature represents a portion of the time-series data, e.g., data within the same time segment, the same time step, or the same channel. The union of all features is the complete time series. We focus on the task of selecting a subset of features  F_{sel}\subset F .
We informally refer to this new set as selected features, denoting as  D_{F_{sel}}  the new dataset containing only these features.




In this work, we focus on data reduction for TSC, organised into two subtasks: the channel selection problem for MTSC datasets and time points selection for UTSC datasets. For the former, each feature represents a channel ( m=d ) while for the latter, each feature represents a time point ( m=L ). To avoid confusion, we specify which type of features we focu
  - rev_ev_ec53fd774faad37eaf2aafed · wrk_efa9e65230f85caffe10f1d2 · parsed_6dc6e4e54ff27732c39bb04b [8000, 16000): s on when describing specific data reduction tasks.






2.2 Time Series Classification



Recent work in TSC has significantly advanced the availability of extensive TSC benchmarks [2, 5] as well as the accuracy and efficiency of TSC algorithms [7, 4].
While many algorithms achieve top accuracy on benchmarks, they are resource-intensive, especially for large-scale datasets or very long time series [13]. We discuss a few relevant SOTA classifiers, as well as their computational complexity.




Explainer Classifier. Our proposed method, drXAI, is a wrapper method for feature selection and requires a fast classifier to be explained. Hydra is a TS transformation algorithm combining convolution-based and dictionary-based aspects:  g  groups of  k  convolutional kernels slide over the TS, and for each group, the closest-matching kernels are counted at each time-point. Features are then fed to a Ridge Classifier.
The time complexity of Hydra is dominated by the convolution and the competitive counting process.
Since k is usually a fixed constant, the time complexity is effectively linear  O(ndL) . Hydra’s memory complexity is
 O(nk+kd) .
In our experiments, we used the fast Hydra GPU implementation from [4], which scales well to very large datasets.




SOTA Time Series Classifiers. To assess the quality of data selection  F_{sel} , we trained the following 3 SOTA classifiers on the reduced datasets  D_{F_{sel}} .




MultiRocket-Hydra (MRH) [13] uses the Hydra features concatenated with those from MultiRocket [23]. MultiRocket applies kernels also to the first-order difference of the series and extracts features via 4 pooling operators (MPV, MIPV, LSPV, PPV). 

The MultiRocket pipeline is heavier computationally than Hydra. While still linear in the inputs, the constants for MultiRocket are larger, as well as the number of features extracted (by default around 50,000 features), which makes it more expensive both time and memory wise, especially for long time series.
Moreover, since by default each kernel is applied to at most 8 random channels, both algorithms also benefit from selections shorter than 8 channels. Beyond efficiency, restricting the input to informative features can further improve model robustness and accuracy.




ConvTran [7] is a recent transformer model, tailored for MTSC. It extracts features from the raw series using convolutional layers that are then fed into the transformer after tokenization.
ConvTran comes with a significant jump in complexity as compared to Hydra. While Hydra uses random kernels and a linear classifier, ConvTran is a fully trainable Transformer-CNN hybrid that utilizes self-attention.
ConvTran’s complexity is driven by the quadratic nature of the attention mechanism and the parameters of its convolutional embedding layers. Its cost is quadratic w.r.t the series length  O(nL^{2}d_{embedding})  and linear w.r.t the number of channels.
For very long sequences where  L>1000 , this becomes significantly slower than Hydra’s  O(nL) .




InceptionTime [8] is another deep learning classifier, specifically, an ensemble method composed of 5 vanilla Inception networks (CNN). Its complexity is primarily determined by its deep Inception modules, which apply parallel convolutions of varying kernel sizes through bottleneck layers, capturing both local and long-range temporal relationships.
Unlike ConvTran, InceptionTime is linear with respect to sequence length and channels, but since it requires backpropagation, the constant factors and hardware requirements are much higher than those of Hydra.






2.3 XAI Methods for Time Series Classification



Our methodology is attribution-method agnostic, i.e., it requires only an attribution map as input, regardless of which algorithm computed it. In this work, we select two permutation-based attribution methods that were adapted for TS and work efficiently in this domain [21, 25]. These methods require a background set to simulate data missingness when computing the attribution. No gradient-based attribution methods were considered for this study primarily because they can’t work with non-gradient-based algorithms, like Hydra and MultiRocket.
For the rest of this paper, we use explainers to refer to the XAI attribution methods.




Shapley Value Sampling (SVS) is an approximation of the Shapley values as described in the original work [11]. It applies sampling to the SHAP formula, randomly permuting the features to be explained, adding them sequentially to each sample in the background set. The attribution values are the change in the model output resulting from these substitutions.
Although shown to be effective with regard to pointing out important features [19], this method requires a vast amount of computation time, due to the high number of feature permutations. Some adaptations for time series, such as grouping features through TS segmentation, have been shown to drastically reduce computation time, while preserving accuracy [21].




Feature Ablation (FA) [10] is much simpler and faster when compared to SHAP. It sequentially replaces each feature with the corresponding values of the samples found in the background dataset. As for SVS, the attribution values are the differences in the model output after substituting feature values.




We used the implementations provided in [20] for both explainers.






2.4 Feature Selection for TSC



We first discuss recent work on channel selection for MTSC. In [6], the authors propose a supervised algorithm for selecting a subset of channels for MTSC datasets. The algorithm has two variants, ECS and ECP, where the channels are selected based on their discriminative power, estimated using the Euclidean distance between class centroids: a higher distance implies higher discriminative power. According to the original paper, this filter method can reduce, on average, 70% of the data without compromising the accuracy of classifiers. 

Another recent work that directly compares to ECS and ECP is TSelect [15], a wrapper method which trains for each channel a Logistic Regression classifier based on 5 computationally cheap features extracted channel-wise. These models are then used to determine which of the relative channels to retain: various filters based on these model accuracies, redundant predictions, etc., select which channels to discard.




Reduction of time series data can also be performed by projecting the high-dimensional time series to a lower-dimensional latent space [1]. Known methods include Autoencoders, Principal Component Analysis, Singular Value Decomposition, Discrete Fourier/Wavelet Transform, and Down-sampling. However, these are dimensionality reduction techniques that project time series into a different space, losing the original features. For many applications, it is important to keep the data in the original representation to be able to audit important features, for example, medical applications such as monitoring human health. Therefore, these transformation methods are outside the scope of this paper.




For time point selection techniques for UTSC, a simple and effective approach, especially for long time series, is to use Random Forest importance (RFI), using the importance (impurity reduction) of each feature computed during training. Another alternative is the Mutual Information (MI) between each feature and targets for a TSC task [17].








3 Proposed Methodology



In this section, we describe drXAI, our algorithm for time series data reduction using XAI attribution methods to identify and select important features from TSC datasets.




Algorithm 1  drXAI Algorithm to Select a Feature Subset from a Time Series Dataset


            1:
            
            
           clf ,  exp ,  D ,  n_{samp}    \triangleright  explainer classifier, explainer, train set, n. samples per class




            2:
            
            
          Train  clf  on  D 




            3:
            
            
   
  - rev_ev_f11c32f59bebe90c3642ad75 · wrk_efa9e65230f85caffe10f1d2 · parsed_6dc6e4e54ff27732c39bb04b [16000, 24000):         D_{exp}  = sample  n_{samp}  per class




            4:
            
            
           \mathcal{A}=   Explain  clf  classifications for samples in  D_{exp}  using  exp 




            5:
            
            
           {A}=  equation (1) if channel selection else equation (2)  \triangleright   details in Section 3.1 




            6:
            
            
           fr_{avg}=   aggr_avg( {A})   ;   fr_{abs}=   aggr_abs( {A})   \triangleright   details in Section 3.2 




            7:
            
            
           F_{sel\_avg}=elbow\_cut(fr_{avg})   ;   F_{sel\_abs}=elbow\_cut(fr_{abs}) 
 \triangleright   details in Section 3.3 




            8:
            
            
           F_{sel}=F_{sel\_abs}\cap F_{sel\_avg} 




            9:
            
            
          return  F_{sel} 







Our methodology (Algorithm 1) relies on the explanation set  D_{exp} , which is a subset of the training set (assuring there is no information leakage), composed by randomly sampling  n_{samp}  per class, the explanation classifier  clf  i.e., the model which is explained (in this work Hydra) using the explainer  exp . The key functions are:


• 

The aggr_avg and aggr_abs functions, which aggregate the attribution values of different samples based on two complementary strategies.




• 

Elbow cut which selects the top  K  features  F_{sel} .








3.1 Computing Feature Attributions



After training  clf  using the training set  D  and instantiating the explanation set  D_{exp} , the result of applying the explainer  exp  to the classifier  clf  and the explanation set  D_{exp}  are the local attributions  \mathcal{A}\in\mathcal{R}^{n\times d\times L}  where  n=|D_{exp}| . The next step is to calculate the feature attribution of the feature set  F  for each time series in  D_{exp} . The attribution of a feature is simply the average attribution of all data points represented by the feature. In particular, if features represent channels (for channel selection), the attribution of a feature is:







	
 {A}_{i,j}=\frac{1}{L}\sum_{t=1}^{L}\mathcal{A}_{i,j,t} 	
	
(1)	





where  {A}_{i,j}  is the attribution of channel  j  (or feature  F_{j} ) in time series  D_{i} . This is the row aggregation step in Figure 1.




Similarly, if each feature represents a time point (for time point selection), the feature attribution is:







	
 {A}_{i,t}=\frac{1}{d}\sum_{j=1}^{d}\mathcal{A}_{i,j,t} 	
	
(2)	





where  {A}_{i,t}  is the attribution of time point  t  (or feature  F_{t} ) in time series  D_{i} .
Stacking the attributions for each feature and each sample, we obtain the matrix  A .
To be noted that the next steps are executed regardless of the selection type (channel or time points).




Figure 1: drXAI: Channel selection for MTSC using XAI scores computed from time series attributions.


Attribution Background Set.



As mentioned in Section 2.3, both explainers require a background dataset. Since the computational complexity of explaining linearly increases with the cardinality of this set, we study two different single-sample backgrounds  b . 






Zeros background (Zeros). A default choice for most explanation frameworks, i.e., a time series full of zeros. Although this is conceptually very simple, it is an unrealistic sample, potentially leading to unreasonable explanations. Mathematically, this is defined as:




	
 b=\mathbf{0}_{d\times L} 	
	





Class prototypes average (Proto). The background we propose uses the prototype of each class  c :




	
 p_{c}=\frac{1}{|D^{c}|}\sum_{D_{i}\in D^{c}}D_{i} 	
	
(3)	





where  D^{c}\subset D  is the set of all samples in the training set, belonging to class  c . Let  C  be the set of all classes. The proto background is defined as the average of class prototypes:




	
 b=\frac{1}{|C|}\sum_{c\in C}p_{c} 	
	
(4)	









3.2 Aggregating Feature Attribution over Samples



The previous step computes the sample-wise attributions for each feature in the feature set F. The next step is to aggregate these local attributions over the explanation set  D_{exp}  to obtain global attributions. This results in the feature importance scores  \mathbf{fr_{avg}},\mathbf{fr_{abs}}\in\mathcal{R}^{m}_{+} , which can be used for feature selection (e.g., this is the channel scores vector in Figure 1).
We use two complementary approaches for this aggregation which proved effective in our experiments.




aggr_avg: In this scenario, the feature importance score is averaged over all samples first, then the absolute value is computed. This strategy aims to de-emphasize uncertain features, i.e., features that have mixed negative and positive attribution signs (thus roles) across the dataset.




	
 fr_{avg}=|\frac{1}{n}\sum_{i=1}^{n}A_{i}| 	
	
(5)	





where  A_{i}  is the  i -th a row of  A , i.e., attribution vector of the sample  D_{i} . 

aggr_abs: On the other hand, this strategy averages the absolute value of the attributions for each feature:




	
 fr_{abs}=\frac{1}{n}\sum_{i=1}^{n}|A_{i}| 	
	
(6)	





This strategy simply detects the most active features, regardless of the sign. The dimension of these vectors is  m=d  for channel selection and  m=L  for time point selection.






3.3 Feature Selection using Elbow Cut



The elbow cut of a curve is a common heuristic to choose a point where intuitively the diminishing returns are no longer worth the additional cost; e.g., it is often used to select the number of clusters while running k-means algorithms, and in the channel selection context for the ECP and ECS methods as described in [6].




In drXAI, the elbow cut is used after all features are sorted by their computed score, to automatically select the number of top features to retain:  F_{sel\_abs}  and  F_{sel\_avg}  are respectively the results of the elbow cut applications on  fr_{abs}  and  fr_{avg} .
The set of final selected features  F_{sel}  is the intersection of  fr_{abs}  and  fr_{avg}  (Line 7 Algorithm 1). Intuitively, this set contains only features that are both magnitude- and sign-wise important, thereby including only the essential ones.






3.4 Time and Space Complexity for drXAI



The computational efficiency of the drXAI framework is a primary contribution, specifically designed to mitigate the prohibitive costs of training classifiers on high-dimensional time series. The total complexity of the pipeline is the sum of three distinct phases: (i) Explainer Classifier Training, (ii) Attribution Generation, and (iii) Feature Selection.




Explainer Classifier Training.
We use Hydra as the core classifier for its linear-scaling properties. For a dataset  D(n,d,L) , Hydra extracts features using  k  random convolutional kernels Since  k  is a fixed hyperparameter, this phase remains  O(n\cdot d\cdot L) , which is asymptotically optimal for time series processing.




Attribution Generation.
The complexity of this phase is the product of the number of samples to be explained and the cost of the chosen explainer:


• 

Feature Ablation (FA): For each sample, FA requires a forward pass for each feature. For channel selection, this is  O(d\cdot\text{Cost}_{\text{Hydra}}) , and for time-point selection,  O(L\cdot\text{Cost}_{\text{Hydra}}) .




• 

SHAP: SHAP estimates values via sampling. While the number of samples  s  scales with the feature space, Hydra’s GPU-accelerated inference, coupled with TS segmentation, allows SHAP to remain tractable even for  L>1,000 .








Feature Selection. This is a step that has a constant time involving sorting the features by importance and applying the elbow cut.




Space Complexity. The memory footprint is dominated by the storage of attribution maps  O(D_{exp}\cdot d\cdot L) . However, the subsequent elbow-cut selection enables a significant reduction in the memory required for training deep models. As demonstrated in our results (Section 4), this reduction is the critical factor enabling ConvTran to run on datasets w
  - rev_ev_ff187cfa4c01d525bff5d25d · wrk_efa9e65230f85caffe10f1d2 · parsed_6dc6e4e54ff27732c39bb04b [24000, 32000): here it would otherwise trigger Out-of-Memory (OOM) errors.








4 Experiments



In our experiments, we consider 4 configurations of our methods: the combinations of previously listed explainers and backgrounds, SHAP Proto, FA Proto, SHAP zeros, and FA zeros. We hypothesize that the informative Proto background gives a small boost to our method compared to the uninformative zeros. We also hypothesize that, because SHAP is a more complex algorithm, it yields better selection than FA. 

To assess the quality of the selected features, the following pipeline is applied to each SOTA classifier described in Section 2.2, and each dataset described in Sections 4.2 and 4.3.





• 

Hydra is trained on the current dataset. This allows the application of the drXAI algorithm in the 4 configurations previously listed (e.g., drXAI-SHAP-Proto). Specifically, for each of those, we get the selected features  F_{sel} .




• 

Each baseline, along with a random selection method, is evaluated on the dataset to obtain its  F_{sel} .




• 

For each of the  F_{sel} , we trained each SOTA classifier 3 times using the reduced dataset  D_{F_{sel}} , recording the mean accuracy and the mean time for training plus inference. Multiple training rounds (3) were done to account for the stability of the trained classifiers.




• 

Our evaluation of each selection is based on mean accuracy over the 3 runs, and on the percentage of saved data.








Experiments were conducted using a machine with AMD EPYC 9654P CPU (96 cores, 192 threads), NVIDIA GeForce RTX 4090 GPU (24GB VRAM), and 1.5Tb of RAM. Considering the breadth of experiments, the main article reports only the most salient results, while the Appendix provides more details.




4.1 Classifier Training



For MRH, we implemented our version based on MultiRocket and Hydra transformations from the aeon library [12] and the RidgeCV Classifier in sklearn [17]. For Hydra, we used the default hyperparameters, setting the batch size to 256. For ConvTran and InceptionTime training, we used the strategy of [5], i.e., reserving 10% of the training set as a validation set. We allow up to 100 epochs with early stopping, using the validation loss as criterion. We set the batch size to 256.




Finally, for computationally demanding UTSC datasets, we make two adjustments: we reduce the batch size for InceptionTime and ConvTran to fit the GPU memory and switch to an iterative solver for the Ridge Classifier in MultiRocket-Hydra, which is required when its input matrix exceeds a maximum size.






4.2 Channel Selection for MTSC Datasets



The MTSC datasets have fewer samples than the UTSC ones (Appendix). Thus, we set  n_{samp} , the number of sampled instances per class composing  D_{exp} , to 50. We also set the maximum non-improving epochs before early stopping for ConvTran and InceptionTime to 20.
drXAI is compared against three recent baselines, ECP, ECS, and TSelect, as well as a random selection baseline that samples both the number of channels and the exact channels to retain from a uniform distribution.




Synthetic Dataset.







	
drXAI-FA-Proto	
drXAI-SHAP-Proto	
drXAI-FA-zeros	
drXAI-SHAP-zeros	
ECP	
ECS	
TSelect	
random	


n. informative 20	
19	
9	
4	
2	
12	
4	
4	
2	


n. uninformative 20	
0	
0	
0	
0	
17	
2	
6	
5	


mean accuracy	
.735	
.658	
.586	
.555	
.634	
.578	
.555	
0.536	





Table 1: Number of informative/uninformative channels selected for synthetic MTSC data and mean accuracy (across 3 runs of SOTA classifiers).


For the MTSC synthetic dataset, we used the data generator code from [21]. Each channel is composed of a lower frequency sine wave. For each sample, two higher-frequency support waves, shorter than the previous ones and with frequencies varying within a specific range, are injected into two randomly selected informative channels. The binary classification task is whether the sum of these two frequencies exceeds a threshold. 

We generate 5,000 samples for each of the train and validation sets. The series length is set to 1,000 time points; there are 20 informative and 20 uninformative channels (40 total). Using this controlled dataset, we can evaluate how many of the first 20 informative and the last 20 uninformative channels are selected: the ideal selection is all of the informative, none of the uninformative channels. 

Table 1 shows that only our method exclusively selects informative channels; using the Proto baseline, FA selects 19 out of 20 channels, and SHAP selects 9. This results in these two selections achieving the top two accuracies. Specifically, the drXAI-FA-Proto configuration outperforms the best baseline (ECP) by 10 percentage points in mean accuracy.






Real-world Data.



For real-world datasets, we focus on those with a large number of channels and time points, where the benefits of feature selection are more pronounced. In order to test drXAI on large-scale MTSC datasets, we selected Face Detection [16] (144 channels, 62 time points), Arc Loss [26] (96 channels, 1101 time points), Military Press and Rowing (mean-centered datasets, 50 channels and 161 time points each) [22]. 

We summarize the findings using Multi Comparison Matrices (MCM) [9] for mean accuracy and for percentage of data saved, respectively, in Figure 2 and 3.



 Refer to caption 
Figure 2: Mean accuracy of each selection (and All Features) for the 4 MTSC real-world datasets and the 3 SOTA classifiers, yielding 12 results in total.


Figure 2 highlights that channel reduction is an important task, as 3 configurations of our method and 2 baselines have a higher average accuracy than using all features in the dataset.
Our most accurate configuration, drXAI-SHAP-Proto, stands between the best 2 baselines accuracies, i.e., ECP and ECS. Using the faster FA explainer, our proposed background, Proto, is worse than the zero background, mainly due to poor performance when coupled with the MP dataset (see Appendix), although it is better than both ECP and ECS on 3 out of 12 experiments. TSelect has the lowest accuracy among the compared methods. 

Analyzing the percentage of saved data (i.e., how many channels are discarded), Figure 3 shows that each configuration of our method considerably saves more data than ECP and ECS, with at least  80\%  reduction. In this regard, the zero-background achieves a better reduction than Proto. 

Globally, our method is the best trade-off between accuracy and data saved, as different configurations achieve very good performance in both aspects, while ECP and ECS excel only in accuracy and TSelect in data reduction.



 Refer to caption 
Figure 3: Mean percentage of data saved by each selection for the 4 MTSC datasets.






4.3 Time Point Selection on UTSC Datasets



Since UTSC datasets have more samples than the MTSC ones (see Appendix), we empirically set  n_{samp}  to max 100 samples per class, rather than 50.
We also decrease the number of non-improving epochs before early stopping to 10. 

Lastly, since defining each time point as a feature in  F_{sel}  would be extremely expensive for computing attribution, we instead group them in 20 consecutive, equal-length windows as done in [21]. This means that all time points within a window are either all selected or all discarded.




The baselines considered in this section are: the filter method Mutual Information (MI) [17], the wrapper method Random Forest feature importance (RFI), and random selection. Similar to the channel selection procedure, random selection samples both the number and the specific time points from a uniform distribution.
Other possible baselines, such as recursive feature elimination, are not considered due to their high computational cost, especially for datasets with long time series.




Synthetic Dataset.







	
drXAI-FA-Proto	
drXAI-SHAP-Proto	
drXAI-FA-zeros	
drXAI-SHAP-zeros	
RFI	
MI	
random	


n. informative 10k	
9,000	
10,000	
6000	
3000	
3252	
1767	
6,000	


n. uninformative 10k	
0	
0	
0	

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-1：比较证据不足，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：比较证据不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_e1efa5acbe1048ae37c49904: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_581f3f5a96b187702adf5c3a: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_76eb43e2bad0d671ed5b8a5f: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year
- NP-1：已记录检索执行：arxiv 成功 2 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 0 次、失败 0 次、未执行 0 项、部分成功 3 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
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

- card_e1efa5acbe1048ae37c49904：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_581f3f5a96b187702adf5c3a：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_76eb43e2bad0d671ed5b8a5f：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year

### 检索到的文献

- Improving the Evaluation and Actionability of Explanation Methods for Multivariate Time Series Classification：[https://arxiv.org/pdf/2406.12507](https://arxiv.org/pdf/2406.12507)
- Explainable Fall Detection for Elderly Monitoring via Temporally Stable SHAP in Skeleton-Based Human Activity Recognition：[https://arxiv.org/pdf/2604.13279](https://arxiv.org/pdf/2604.13279)
- ConvTimeNet: A Pre-trained Deep Convolutional Neural Network for Time Series Classification：[https://arxiv.org/pdf/1904.12546](https://arxiv.org/pdf/1904.12546)
- Shift-Invariant Feature Attribution in the Application of Wireless Electrocardiograms：[https://arxiv.org/pdf/2603.20462](https://arxiv.org/pdf/2603.20462)
- GroupSegment-SHAP: Shapley Value Explanations with Group-Segment Players for Multivariate Time Series：[https://arxiv.org/pdf/2601.06114](https://arxiv.org/pdf/2601.06114)
- C-SHAP for time series: An approach to high-level temporal explanations：[https://arxiv.org/pdf/2504.11159](https://arxiv.org/pdf/2504.11159)
- Choose Your Explanation: A Comparison of SHAP and GradCAM in Human Activity Recognition：[https://arxiv.org/pdf/2412.16003](https://arxiv.org/pdf/2412.16003)
- Explaining Human Activity Recognition with SHAP: Validating Insights with Perturbation and Quantitative Measures：[https://arxiv.org/pdf/2411.03714](https://arxiv.org/pdf/2411.03714)
- RAG-HAR+: Towards Cost-Efficient LLM-Based Human Activity Recognition for Edge Deployment：[https://arxiv.org/pdf/2607.26631](https://arxiv.org/pdf/2607.26631)
- Random Feature Pruning for Multi-Class Classification：[https://arxiv.org/pdf/2610.15101](https://arxiv.org/pdf/2610.15101)
- WISE-HAR: A Generalizable Ensemble Deep Learning Framework for WiFi-Based Human Activity Recognition：[https://arxiv.org/pdf/2606.02974](https://arxiv.org/pdf/2606.02974)
- Scaling Time Series Classification via XAI-Driven Data Reduction：[https://arxiv.org/pdf/2607.15774](https://arxiv.org/pdf/2607.15774)
- EARCP: Self-Regulating Coherence-Aware Ensemble Architecture for Sequential Decision Making -- Ensemble Auto-Regule par Coherence et Performance：[https://arxiv.org/pdf/2603.14651](https://arxiv.org/pdf/2603.14651)
- Multilevel neural networks with dual-stage feature fusion for human activity recognition：[https://arxiv.org/pdf/2604.16577](https://arxiv.org/pdf/2604.16577)
- Bi-cLSTM: Residual-Corrected Bidirectional LSTM for Aero-Engine RUL Estimation：[https://arxiv.org/pdf/2603.00745](https://arxiv.org/pdf/2603.00745)
- Federated Action Recognition for Smart Worker Assistance Using FastPose：[https://arxiv.org/pdf/2508.14113](https://arxiv.org/pdf/2508.14113)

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
