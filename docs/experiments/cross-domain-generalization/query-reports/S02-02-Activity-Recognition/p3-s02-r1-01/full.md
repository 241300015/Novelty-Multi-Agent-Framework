# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Understanding and Improving Deep Neural Network for Activity |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T10:02:39+00:00 |
| 材料所属时间 | 2026-11-30T09:59:45+00:00 至 2026-11-30T10:02:39+00:00 |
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

- 提出了基于卷积神经网络的人类活动识别方法。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p3-s02-r1-01 |
| 输入来源 | mineru |
| 页数 | 10 |
| 参考文献数量 | 29 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出了基于卷积神经网络的人类活动识别方法。 | Proposed a human activity recognition method based on convolutional neural networks. |

最终落盘查新点：1 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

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
  - `all:"human activity recognition, CNN" AND all:"sensor-based activity data, feature extraction, CNN"`（arxiv；零命中）
  - `all:"human activity recognition, feature visualization" AND all:"sensor-based activity data, feature visualization"`（arxiv；零命中）
  - `all:"human activity recognition, non-CNN methods" AND all:"sensor-based activity data, alternative methods"`（arxiv；零命中）
  - `all:"human activity recognition, CNN" AND all:"sensor-based activity data, feature extraction, CNN"`（arxiv；零命中）
  - `all:"feature visualization, CNN" AND all:"sensor-based activity data, feature visualization"`（arxiv；零命中）
  - `all:"human activity recognition, alternative methods" AND all:"sensor-based activity data, non-CNN methods"`（arxiv；零命中）
  - `all:"human activity recognition AND CNN" AND all:"sensor-based activity data AND CNN"`（arxiv；零命中）
  - `all:"feature visualization AND sensor-based activity data" AND all:"CNN AND feature visualization"`（arxiv；零命中）
  - `all:"human activity recognition AND non-CNN methods" AND all:"alternative methods AND human activity recognition"`（arxiv；零命中）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-1 | T-R2-COUNT-1 | research_gap | 2 | 进一步研究基于卷积神经网络的人类活动识别方法，以更好地理解神经网络如何基于传感器数据识别活动，以及提取的特征如何影响分类准确性和识别结果。探索如何改进分类准确性。 |
| NP-1 | T-R2-QUERY-1 | replan_query | 2 | 重新规划查询以涵盖更多关于基于卷积神经网络的人类活动识别方法的研究工作，包括但不限于不同类型的传感器数据和活动特征的组合分析，以及这些方法如何影响分类准确性和识别结果。 |

### 5.5 元数据核验来源

未记录实际使用的元数据核验来源。

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 2 轮检索计划，生成 0 张原始证据卡；Validator 通过 0 张，报告采用 0 张，拒绝 0 张。

### 6.2 相关文献

没有证据卡通过质量校验。

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 0 | 0 Card |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 0 |
| NP-1 | T-R2-COUNT-1 | completed | 0 |
| NP-1 | T-R2-QUERY-1 | completed | 0 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 0 | 0 | 0 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 0 |
| Validator 通过卡 | 0 |
| 最终 accepted 卡 | 0 |
| 拒绝记录 | 0 |

未记录；不能据此认定已执行或已通过。

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |

### 单卡及局部评审

未记录；不能据此认定已执行或已通过。

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | unavailable | passed | — |

### Gate 检查

| Gate | 落盘检查结果 |
| --- | --- |
| Gate A | 通过 |
| Gate B | 通过（仅审计，不阻断） |

---

## 八、现场问题与局部恢复

| 节点 | 查新点／任务 | 错误码 | 原因 | 执行状态 | 建议动作 |
| --- | --- | --- | --- | --- | --- |
| — | NP-1；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-1；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |
| — | NP-1；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-1；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-1 | evidence.missing | research_gap | planned | T-R2-COUNT-1 | 现有证据不足以支持对该查新点的理解，需要进一步的研究来填补这一空白。 |
| 1 | NP-1 | coverage.no_match | replan_query | planned | T-R2-QUERY-1 | 之前的查询未能找到相关文献，需要调整检索方向以获取更多关于基于卷积神经网络的人类活动识别方法的信息。 |
| 2 | NP-1 | evidence.missing；coverage.no_match | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 评审所需材料不足，尚不能作出新颖性判断

提出了基于卷积神经网络的人类活动识别方法。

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

- NP-1：评审所需材料不足，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-1：已记录检索执行：arxiv 成功 9 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- NP-1 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

本节点输入未记录该类条目；不代表已核实为无。

### 检索到的文献

未记录带可用链接的检索文献。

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

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
