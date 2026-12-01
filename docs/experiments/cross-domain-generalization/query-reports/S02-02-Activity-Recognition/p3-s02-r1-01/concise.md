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

1. 提出了基于卷积神经网络的人类活动识别方法。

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

1. "human activity recognition, CNN" AND "sensor-based activity data, feature extraction, CNN" AND "real-time activity recognition, CNN"
2. "human activity recognition, feature visualization" AND "sensor-based activity data, feature visualization" AND "activity classification, feature visualization"
3. "human activity recognition, non-CNN methods" AND "sensor-based activity data, alternative methods" AND "activity recognition, deep learning alternatives"
4. "human activity recognition, CNN" AND "sensor-based activity data, feature extraction, CNN" AND "activity classification, CNN"
5. "feature visualization, CNN" AND "sensor-based activity data, feature visualization" AND "activity recognition, feature visualization"
6. "human activity recognition, alternative methods" AND "sensor-based activity data, non-CNN methods" AND "activity recognition, non-CNN methods"
7. "human activity recognition AND CNN" AND "sensor-based activity data AND CNN" AND "convolutional neural network AND activity recognition"
8. "feature visualization AND sensor-based activity data" AND "CNN AND feature visualization"
9. "human activity recognition AND non-CNN methods" AND "alternative methods AND human activity recognition"

### （四）元数据核验来源

未记录实际使用的元数据核验来源。

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

## 六、检索结果

未取得可用于对比的有效文献证据，不能据此认定相关文献不存在。

## 七、查新结论

### （一）整体查新总结

本次围绕《Understanding and Improving Deep Neural Network for Activity》的 1 个查新点开展文献比较。已记录检索来源：arXiv；本报告列出 0 篇可用于对比的文献，该数量不代表检索命中总量或完整覆盖。

查新点 1：评审所需材料不足，尚不能作出新颖性判断。

综上，本次查新的结论由上述逐点结果构成，适用范围限于已取得且已评审的材料；未读到、未提及及证据不足均不证明不存在相关研究。

证据与范围限制：候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。

### （二）逐点、逐篇评判

#### 查新点 1：提出了基于卷积神经网络的人类活动识别方法。

已有点级结论：评审所需材料不足，尚不能作出新颖性判断。

本次查新未得到有效证据。不能据此认定相关文献不存在。

## 八、备注

1. 本报告由大语言模型生成，请注意。

- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
