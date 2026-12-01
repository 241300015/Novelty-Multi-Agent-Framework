# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Abstract1. Introduction2. Keyword spotting neural network |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T06:15:17+00:00 |
| 材料所属时间 | 2026-11-30T06:01:32+00:00 至 2026-11-30T06:15:17+00:00 |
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

- 提出一种开放词汇关键词检测架构：以循环层构成的声学编码器提取语音中间特征，由卷积关键词检测器输出关键词置信度，并由关键词编码器根据关键词发音预测检测器顶层卷积核参数，从而可在训练后为任意关键词生成检测器。
- 提出针对部分关键词有专用训练数据时的微调方法，使模型在接近标准语音命令神经网络性能的同时，仍能检测新的词汇外关键词。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s10-r1-01 |
| 输入来源 | mineru |
| 页数 | 5 |
| 参考文献数量 | 0 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出一种开放词汇关键词检测架构：以循环层构成的声学编码器提取语音中间特征，由卷积关键词检测器输出关键词置信度，并由关键词编码器根据关键词发音预测检测器顶层卷积核参数，从而可在训练后为任意关键词生成检测器。 | An open-vocabulary keyword spotting architecture uses an acoustic encoder to extract speech features, a convolutional detector to output keyword confidences, and a keyword encoder to predict the detector’s top-layer convolution-kernel parameters from keyword pronunciations, enabling detectors for arbitrary post-training keywords. |
| NP-2 | 提出针对部分关键词有专用训练数据时的微调方法，使模型在接近标准语音命令神经网络性能的同时，仍能检测新的词汇外关键词。 | A fine-tuning method for keywords with specific training data brings performance close to a standard speech-command neural network while retaining the ability to detect new out-of-vocabulary keywords. |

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
  - `(all:"open-vocabulary keyword spotting" OR all:"zero-shot keyword spotting") AND (all:"phoneme-conditioned" OR all:"keyword-conditioned")`（arxiv；有命中）
  - `(all:"hypernetwork" OR all:"weight generation") AND (all:"convolutional filter" OR all:"convolution kernel")`（arxiv；有命中）
  - `(all:"query-by-example keyword spotting" OR all:"open-vocabulary keyword spotting") AND (all:"acoustic embedding" OR all:"phonetic embedding")`（arxiv；有命中）
- **NP-2**
  - `(all:"keyword spotting" OR all:"speech command recognition") AND (all:"fine-tuning" OR all:"out-of-vocabulary keywords" OR all:"unseen keywords")`（arxiv；部分成功）
  - `all:"keyword spotting" AND (all:"open-set recognition" OR all:"few-shot learning" OR all:"novel class recognition")`（arxiv；部分成功）
  - `(all:"personalized keyword spotting" OR all:"user-defined keywords") AND (all:"zero-shot keyword spotting" OR all:"new keyword detection" OR all:"out-of-vocabulary detection")`（arxiv；有命中）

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

记录 1 轮检索计划，生成 9 张原始证据卡；Validator 通过 7 张，报告采用 7 张，拒绝 2 张。

### 6.2 相关文献

### card_311875a72fe775f493738ed1 · Open-vocabulary Keyword-spotting with Adaptive Instance Normalization

- 查新点：NP-1
- 主要贡献：提出 AdaKWS 开放词汇关键词检测方法：字符级 LSTM 文本编码器为关键词生成条件归一化参数，并通过自适应实例归一化模块调制音频分类器；同时提出困难负例挖掘方法，并在多语言基准上评估其效果。
- 相关性：0.91
- 置信度：0.98
- 来源：
  - Open-vocabulary Keyword-spotting with Adaptive Instance Normalization：https://arxiv.org/pdf/2309.08561
    - 引文：To summarize, we make the following contributions: (1) Propose a novel KWS approach, named AdaKWS, based on adaptive instance normalization layers, (2) Introduce a new technique for mining hard negative keyword examples, (3) Demonstrate the benefits and effectiveness of our approach using a diverse set of multilingual benchmarks, and generalization to unseen languages.
    - 位置：artifact parsed_04457b150efb247285b205d5 chars:4848-5219
  - Open-vocabulary Keyword-spotting with Adaptive Instance Normalization：https://arxiv.org/pdf/2309.08561
    - 引文：To address these issues, we take a different path to the open-vocabulary problem and propose a novel approach for KWS, termed AdaKWS. Instead of embedding textual and auditory information into a joint latent space, we employ a character-based LSTM encoder which maps an input keyword into a set of normalization parameters. These parameters are used to process the audio signal in keyword-adaptive modules (see, Figure 1). The adaptive module is a standard transformer encoder module in which we swap the Layer Normalization layers with an Adaptive Instance Normalization (AdaIN) layers [16], where the adaptive parameters are keyword-conditioned. AdaIN layers have proven highly effective for multiple tasks and domains, including image harmonization, image-to-image translation, and style editing.
    - 位置：artifact parsed_04457b150efb247285b205d5 chars:3540-4339
  - Open-vocabulary Keyword-spotting with Adaptive Instance Normalization：https://arxiv.org/pdf/2309.08561
    - 引文：We first focus on the audio classifier,  f . As the audio encoder, we use a pre-trained Whisper transformer encoder [17]. In our experiments, we keep the audio encoder frozen. The audio is first processed using the audio encoder, and the resulting audio representation is then passed to two sequential keyword-adaptive modules. Each module is a standard transformer encoder block in which we swap the Layer Normalization layers with Adaptive Instance Normalization layers (AdaIN). An AdaIn is a normalization layer of the form,
    - 位置：artifact parsed_04457b150efb247285b205d5 chars:5519-6046
  - Open-vocabulary Keyword-spotting with Adaptive Instance Normalization：https://arxiv.org/pdf/2309.08561
    - 引文：In our case,  z  is the audio representation and  v  is the target keyword. Finally, the keyword-conditioned audio representation is max-pooled and fed into a linear classifier.<br>To map the target keyword to the corresponding normalization parameters, we employ a lightweight text encoder,  h . The text encoder is a 4-layers character-based LSTM with a  256  hidden dimension.
    - 位置：artifact parsed_04457b150efb247285b205d5 chars:6144-6520

### card_b77b93558822e8e3249d5fcf · CTC-aligned Audio-Text Embedding for Streaming Open-vocabulary Keyword Spotting

- 查新点：NP-1
- 主要贡献：提出流式开放词汇关键词检测方法：利用 CTC 在每个音频帧上动态对齐目标关键词文本与语音，并汇聚对齐路径上的声学嵌入，与文本嵌入计算相似度；通过联合训练 CTC 对齐与音频—文本嵌入，实现低计算量的关键词检测。
- 相关性：0.94
- 置信度：0.98
- 来源：
  - CTC-aligned Audio-Text Embedding for Streaming Open-vocabulary Keyword Spotting：10.21437/Interspeech.2024
    - 引文：This paper introduces a novel approach for streaming openvocabulary keyword spotting (KWS) with text-based keyword enrollment. For every input frame, the proposed method finds the optimal alignment ending at the frame using connectionist temporal classification (CTC) and aggregates the frame-level acoustic embedding (AE) to obtain higher-level (i.e., character, word, or phrase) AE that aligns with the text embedding (TE) of the target keyword text. After that, we calculate the similarity of the aggregated AE and the TE. To the best of our knowledge, this is the first attempt to dynamically align the audio and the keyword text on-the-fly to attain the joint audio-text embedding for KWS. Despite operating in a streaming fashion, our approach achieves competitive performance on the
    - 位置：artifact abs_f02c7f5dba89fbd0cb428266 chars:0-789
  - CTC-aligned Audio-Text Embedding for Streaming Open-vocabulary Keyword Spotting：10.21437/Interspeech.2024
    - 引文：Notably, there is no need to re-visit the results from previous time steps, for they are preserved in the final state via dynamic programming. Every time step, all we need is to retrieve the AE from last state of the updated graph and calculate the cosine similarities between the AE and TE of the target keyword:
    - 位置：artifact parsed_d7601c7ef2f4f58d2f338417 chars:15832-16145

### card_4824ea71dba7df9f6bf46b77 · Learning Audio-Text Agreement for Open-vocabulary Keyword Spotting

- 查新点：NP-1
- 主要贡献：提出跨模态对应检测器 CMCD，用音频与文本关键词编码到共同潜在空间，并通过交叉注意力提取两者的时序对应模式，再判别输入语音是否包含文本指定的关键词；同时提出单调匹配与去噪训练损失，并构建 LibriPhrase 短语数据集。
- 相关性：0.94
- 置信度：0.98
- 来源：
  - Learning Audio-Text Agreement for Open-vocabulary Keyword Spotting：https://arxiv.org/pdf/2206.15400
    - 引文：In this paper, we propose a novel end-to-end user-defined keyword spotting method that utilizes linguistically corresponding patterns between speech and text sequences.<br>Unlike previous approaches requiring speech keyword enrollment, our method compares input queries with an enrolled text keyword sequence.<br>To place the audio and text representations within a common latent space, we adopt an attention-based cross-modal matching approach that is trained in an end-to-end manner with monotonic matching loss and keyword classification loss.<br>We also utilize a de-noising loss for the acoustic embedding network to improve robustness in noisy environments.<br>Additionally, we introduce the LibriPhrase dataset, a new short-phrase dataset based on LibriSpeech for efficiently training keyword spotting
    - 位置：artifact parsed_bb4e42be0d1c24d6eb491370 chars:174-970
  - Learning Audio-Text Agreement for Open-vocabulary Keyword Spotting：https://arxiv.org/pdf/2206.15400
    - 引文：Pattern extractor.<br>Motivated by [9], the pattern extractor is based on a cross attention mechanism [10, 11] between acoustic and phonetic representations to obtain temporal correlation patterns.<br>The acoustic embedding  \mathbf{E}_{a}  is fed into the network as a key  K  and a value  V , and the text embedding  \mathbf{E}_{t}  is used as a query  Q  for the cross attention:
    - 位置：artifact parsed_bb4e42be0d1c24d6eb491370 chars:8941-9317
  - Learning Audio-Text Agreement for Open-vocabulary Keyword Spotting：https://arxiv.org/pdf/2206.15400
    - 引文：In this work, we proposed a cross-modal correspondence detector (CMCD), an end-to-end user-defined keyword spotting (UDKWS) system using an agreement between audio and text keyword.<br>CMCD uses a cross attention mechanism to generate and discriminate meaningful patterns between audio and text embeddings.<br>We introduced various training strategies for the effective learning, especially using monotonic matching loss.<br>We also presented LibriPhrase, a new short-phrase dataset for training the KWS systems in real-world settings.<br>Experiments showed that CMCD outperformed or showed competitive performance compared to the conventional methods on various datasets.
    - 位置：artifact parsed_bb4e42be0d1c24d6eb491370 chars:22054-22714

### card_838a530dc2ab99fe5c4b4ab6 · ADWPNAS: Architecture-Driven Weight Prediction for Neural Architecture Search

- 查新点：NP-1
- 主要贡献：提出 Architecture-Driven Weight Prediction（ADWP）方法用于神经架构搜索：训练超网络根据随机编码的架构参数预测搜索空间中架构的卷积核权重，使目标架构无需微调即可被高效评估。
- 相关性：0.78
- 置信度：0.98
- 来源：
  - ADWPNAS: Architecture-Driven Weight Prediction for Neural Architecture Search：https://arxiv.org/pdf/2003.01335
    - 引文：How to discover and evaluate the true strength of models quickly and accurately is one of the key challenges in Neural Architecture Search (NAS). To cope with this problem, we propose an Architecture-Driven Weight Prediction (ADWP) approach for neural architecture search (NAS). In our approach, we first design an architecture-intensive search space and then train a HyperNetwork by inputting stochastic encoding architecture parameters. In the trained HyperNetwork, weights of convolution kernels can be well predicted for neural architectures in the search space. Consequently, the target architectures can be evaluated efficiently without any finetuning, thus enabling us to search fortheoptimalarchitectureinthespaceofgeneralnetworks (macro-search). Through real experiments, we evaluate the
    - 位置：artifact abs_16b2a948b353b6db02285a34 chars:0-796

### card_026e7a556b404ceded31a0a6 · Boosting keyword spotting through on-device learnable user speech characteristics

- 查新点：NP-2
- 主要贡献：提出面向关键词检测的端侧用户适配架构：冻结预训练骨干网络与分类器，通过用户身份嵌入学习目标说话人的语音特征，并在分类前进行后期特征融合；研究显示该方法可在少量样本及仅部分类别可用时改善识别表现，同时降低端侧训练开销。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - Boosting keyword spotting through on-device learnable user speech characteristics：https://arxiv.org/pdf/2403.07802
    - 引文：data, especially in the context of closed-vocabulary KWS.<br>We propose freezing the backbone and learning only the user embeddings to avoid catastrophic forgetting (Sim et al., 2021) in a class-scarce scenario.<br>To reduce the retraining cost, accounting for the operations required for gradient computations and the memory needed to store the intermediate results, we integrate the embeddings through late feature-level fusion, extracting features from input data using the two branches and fusing them before the classifier.
    - 位置：artifact parsed_0727a516cf3e41c25f20a32b chars:7456-7978
  - Boosting keyword spotting through on-device learnable user speech characteristics：https://arxiv.org/pdf/2403.07802
    - 引文：In an on-device adaptation setting, we freeze the backbone and the FC layer to avoid expensive weight updates.<br>For each target speaker, we presume the availability of a minimum of one sample per class in each of the validation and testing sets, with the remaining utterances collected for a speaker used to update the system.<br>Using Cross-Entropy (CE) loss, we determine the error generated by the speech characteristics of a new speaker and use it to update only the embedding layer, thus modifying its projection (i.e., depicted in Figure 1 with a checkered pattern).<br>Notably, the structure of the weight matrix would further enable simultaneous learning of multiple speakers, conditioned by the ability to associate each incoming utterance to a uniquely identifiable speaker.
    - 位置：artifact parsed_0727a516cf3e41c25f20a32b chars:11058-11835
  - Boosting keyword spotting through on-device learnable user speech characteristics：https://arxiv.org/pdf/2403.07802
    - 引文：In Table 2 we show the testing error rate for the GSC 10 and GSC 35 problems.<br>First of all, in each setting, the error rates decrease with the number of training samples available, as more information about the speaker is available for the system.<br>Compared with the pretrained baselines, learning only the user embeddings decreases the error rate in all scenarios, down to 4.34% for GSC 10 and 24.34% for GSC 35, a reduction of up to 19%.<br>If only a subset of classes is available during the learning stage (e.g., 20 for GSC 35), relative improvements of 10% are obtained by learning speech characteristics.
    - 位置：artifact parsed_0727a516cf3e41c25f20a32b chars:17510-18116

### card_b1feb95628d4c2b4818234e2 · PhonMatchNet: Phoneme-Guided Zero-Shot Keyword Spotting for User-Defined Keywords

- 查新点：NP-2
- 主要贡献：提出 PhonMatchNet，一种面向用户自定义关键词的零样本关键词检测模型，利用语音与音素的关系，并结合双流语音编码器、自注意力模式提取器和音素级检测损失，以提升不同发音环境下的检测表现。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - PhonMatchNet: Phoneme-Guided Zero-Shot Keyword Spotting for User-Defined Keywords：10.21437/Interspeech.2023-597
    - 引文：In this paper, we propose a novel zero-shot UDKWS model to address these issues. Our proposed model includes a two-stream speech encoder with a pre-trained speech embedder [6], self-attention-based pattern extractor [7], and phoneme-level detection loss to achieve high performance in various pronunciation environments. We conducted experiments on datasets containing familiar words [8], proper nouns [9], and indistinguishable pronunciations [5] to evaluate the effectiveness of our proposed model. Our proposed model outperforms the baseline model and achieves competitive performance compared with full-shot keyword spotting models. Particularly, our proposed model achieved a significant improvement in the equal error rate (EER) and area under the curve (AUC) across all datasets, with an
    - 位置：artifact parsed_ab2c442c4bb0b32f28b99d00 chars:2742-3536
  - PhonMatchNet: Phoneme-Guided Zero-Shot Keyword Spotting for User-Defined Keywords：10.21437/Interspeech.2023-597
    - 引文：Zero-shot KWS is key to addressing this challenge, enabling a model to detect user-defined keywords with no prior training on those keywords. Most user-defined KWS (UDKWS) models are implemented using the query-by-example (QbyE) approach, which compares an input speech and a pre-registered speech in latent space [2, 3, 4]. Despite the success of the QbyE approach, it is limited in terms of performance and implementation because it compares the input speech with the pre-enrolled speech.
    - 位置：artifact parsed_ab2c442c4bb0b32f28b99d00 chars:1913-2403

### card_93f429696c258e70f00420ff · Versatile On-device Adaptation at the Edge by Unifying Few-shot, Zero-shot, Continual, and In-context Learning

- 查新点：NP-2
- 主要贡献：提出嵌入器中心学习（ECL）框架，以共享嵌入器和场景专用预测头统一少样本、持续、零样本及上下文学习，并展示其在资源受限边缘设备上的实现。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - Versatile On-device Adaptation at the Edge by Unifying Few-shot, Zero-shot, Continual, and In-context Learning：https://arxiv.org/pdf/2607.29353
    - 引文：In this work, we propose the embedder-centric learning (ECL) framework, which unifies few-shot learning (FSL), continual learning (CL), zero-shot learning (ZSL), and in-context learning (ICL) with support for a wide range of sensory modalities (Fig. 1(c)).<br>Our core idea is to frame each learning scenario in an embedder-centric way, splitting it into two components: a strong embedder NN, and a scenario-specific head of one or more fully-connected (FC) layers that processes the resulting embeddings into a prediction.<br>This embedder-centric design is effective for two reasons.<br>First, embeddings represent data in a reduced-dimensional space, keeping the knowledge memory small enough to maintain and reuse on-device across FSL, CL, ZSL, and ICL.<br>Second, an embedder that excels on temporal data,
    - 位置：artifact parsed_415132c8b211f26200bcdd21 chars:6076-6874
  - Versatile On-device Adaptation at the Edge by Unifying Few-shot, Zero-shot, Continual, and In-context Learning：https://arxiv.org/pdf/2607.29353
    - 引文：For CL, we largely follow the same procedure as for FSL.<br>In FSL, however, the equivalent FC layer can be computed instantaneously, as all support data is present at adaptation time.<br>In CL, on the other hand, we assume that new classes appear over time, denoted as  T\geq 1 , after an initial adaptation phase, denoted as  T=0  (Fig. 3(c)).<br>Therefore, instead of calculating the FC parameters once and overwriting the previous ones, we append new entries to the PN’s FC parameters over time for each additional class while keeping the previous FC parameters unchanged, thereby alleviating catastrophic forgetting.
    - 位置：artifact parsed_415132c8b211f26200bcdd21 chars:18091-18703
  - Versatile On-device Adaptation at the Edge by Unifying Few-shot, Zero-shot, Continual, and In-context Learning：https://arxiv.org/pdf/2607.29353
    - 引文：To validate the CL capabilities of our framework, we test it with the keyword FSCIL benchmark from the NeuroBench initiative [38].<br>The dataset consists of 100 spoken keyword classes for pre-training and 100 extra keyword classes for class-incremental CL, all with a duration of 1 s.<br>This high number of classes combined with the temporal sensory modality of the samples makes the keyword FSCIL benchmark an ideal fit for measuring the CL performance of ECL.<br>During CL, we follow the original setting and learn the 100 keywords over ten 10-way 5-shot sessions.<br>To ensure a fair comparison with the baseline models from the original NeuroBench work [38], each  48\text{\,}\mathrm{kHz}  audio sample is pre-processed off-chip into MFCCs.<br>By requiring a pre-trained model to learn new classes while
    - 位置：artifact parsed_415132c8b211f26200bcdd21 chars:30173-30967

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 4 | 有证据 |
| NP-2 | 3 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | partial | 8 |
| NP-2 | T-1 | partial | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 16 | 16 | 22 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 9 |
| Validator 通过卡 | 7 |
| 最终 accepted 卡 | 7 |
| 拒绝记录 | 2 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_a98cbaaab45d7204a4657ba7 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_f36c46da7ce9bbc61ea76b21 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | reviewed | partially_novel | 现有卡片显示，相关文献分别披露了开放词汇关键词检测、音素表示或卷积核权重预测等部分要素，但没有一篇已采用文献被确认披露目标所述的完整组合。尤其是，已读材料中可确认的音素编码与检测流程并未显示由音素序列预测检测器顶层卷积核参数；另有文献虽涉及卷积核权重预测，但其摘要不足以确认与关键词检测相关。另一方面，多张卡片对目标关键机制给出的是 unknown，且部分材料仅为摘要或正文片段，不能据此认定这些机制不存在。因此，现有证据支持该组合具有一定区别性，但不足以确认其相对于相关工作的完整新颖性。 | — | 0 | 11 |
| NP-2 | insufficient_evidence | — | 现有卡片没有确认目标方法的关键组合。相关文献分别涉及说话人适配、零样本新关键词检测，以及通过追加原型分类参数学习关键词类别；这些已有判断均未确认在部分关键词具有专用训练数据时对模型进行微调，并在该微调后保留检测新关键词的能力。尤其是，零样本检测或增量学习不能直接等同于目标所述的微调后泛化。由于关键特征及其组合尚未核实，现有证据不足以作出新颖性裁定；材料未提及也不构成已证实差异。 | semantic_evidence | 0 | 13 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_311875a72fe775f493738ed1 | completed | usable | 已读材料足以确认该文献采用字符级 LSTM 将关键词映射为自适应实例归一化参数，并以预训练 Whisper Transformer 编码音频、经关键词自适应模块处理后进行分类；因此可用于比较其关键词条件化机制及音频处理流程。已读内容未显示循环层量化 ASR 声学编码器、音素序列输入或预测顶层卷积核的机制，也未确认逐时间步卷积检测概率的实现；这些缺口不据此推及未读材料。 |
| card_b77b93558822e8e3249d5fcf | completed | partially_usable | 已读摘要及方法、训练和推理部分，足以有限比较该文的开放词汇关键词检测流程：其文本编码器将关键词字符等 token 编码为文本嵌入，声学编码器采用 MobileNet 卷积块，CTC 对齐后比较声学与文本嵌入，并结合 CTC 与嵌入分数。材料未显示量化 ASR 预训练、由音素序列预测顶层卷积核参数或使用该预测卷积核逐帧计算检测概率；这些特征与该文已读机制的关系可作有限比较，但不能据此推及未读全文。 |
| card_4824ea71dba7df9f6bf46b77 | completed | usable | 已读摘要及正文片段确认该文提出以音频和文本嵌入进行跨模态匹配的用户自定义关键词检测：音频编码器由两层一维卷积和两层 GRU 构成，文本编码器使用预训练 G2P 模型生成音素序列，随后通过交叉注意力提取时序相关模式，并由 GRU 与全连接 sigmoid 层判别。材料可用于比较其编码器和检测机制；但未见量化 ASR 声学模型预训练、关键词编码器预测顶层卷积核参数，或顶层卷积层据此逐时间步计算概率的机制。已读内容为部分正文，不能据此推断未读全文的披露情况。 |
| card_838a530dc2ab99fe5c4b4ab6 | completed | partially_usable | 已读摘要确认该文提出用于神经架构搜索的架构驱动权重预测：超网络以随机编码的架构参数为输入，预测搜索空间中架构的卷积核权重，并用于无需微调的模型评估。这为比较“网络预测卷积核权重”提供有限依据；摘要未说明声学编码器、关键词音素输入、关键词检测器顶层卷积层或逐时间步检测概率等机制，不能据此判断这些细节。 |
| card_026e7a556b404ceded31a0a6 | completed | usable | 已读材料说明该文提出端侧关键词识别的说话人适配：冻结骨干网络和全连接分类层，仅更新用户嵌入，并报告在样本或类别受限时的识别表现。材料可用于比较其适配对象、更新机制及有限类别条件下的效果；但其适配针对说话人语音特征，而非明确针对部分关键词的专用训练数据。已读内容将任务界定为封闭词汇关键词识别，未说明适配后可检测新的词汇外关键词。 |
| card_b1feb95628d4c2b4818234e2 | completed | usable | 已读摘要及正文材料说明该文提出并训练零样本用户自定义关键词检测模型，包含音频与文本编码、模式提取及音素级检测损失，并报告其在未纳入训练的关键词数据集上的评估表现。这些材料可用于比较其零样本检测机制及实验设置；但未确认其在部分关键词有专用训练数据时对模型进行微调，也未说明微调后是否保留对新关键词的检测能力。 |
| card_93f429696c258e70f00420ff | completed | partially_usable | 已读材料可用于有限比较：该文介绍 ECL 的少样本与持续学习机制，并具体说明关键词 FSCIL 中通过为新类别追加原型分类参数、保留既有参数来累积类别知识；实验材料也确认其在关键词数据集上学习额外类别。已读内容未确认针对部分关键词专用训练数据进行模型微调，也未说明微调后对新词汇外关键词的检测能力；因此这些特征仍不能据此判断。 |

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
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| harness.finalize | NP-1；T-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| harness.finalize | NP-2；T-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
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

提出一种开放词汇关键词检测架构：以循环层构成的声学编码器提取语音中间特征，由卷积关键词检测器输出关键词置信度，并由关键词编码器根据关键词发音预测检测器顶层卷积核参数，从而可在训练后为任意关键词生成检测器。

**Reviewer 裁定：** 部分新颖  
**裁定理由：** 现有卡片显示，相关文献分别披露了开放词汇关键词检测、音素表示或卷积核权重预测等部分要素，但没有一篇已采用文献被确认披露目标所述的完整组合。尤其是，已读材料中可确认的音素编码与检测流程并未显示由音素序列预测检测器顶层卷积核参数；另有文献虽涉及卷积核权重预测，但其摘要不足以确认与关键词检测相关。另一方面，多张卡片对目标关键机制给出的是 unknown，且部分材料仅为摘要或正文片段，不能据此认定这些机制不存在。因此，现有证据支持该组合具有一定区别性，但不足以确认其相对于相关工作的完整新颖性。  
**置信度：** 0.58  
**报告摘要：** 已有开放词汇关键词检测研究采用关键词文本条件化音频处理、CTC 对齐音频与文本嵌入，或通过跨模态注意力判别语音与关键词的对应关系；另有神经架构搜索研究涉及卷积核权重预测。与这些方案相比，本查新点将循环层声学编码器、卷积关键词检测器及依据关键词发音预测检测器顶层卷积核参数结合起来，以生成任意新关键词的检测器。现有材料支持其与相关工作在开放词汇检测及关键词条件化机制上的联系，也显示已读文献所述实现存在差别；但尚未确认相关文献是否披露目标的完整机制组合。因此，该组合具有一定区别性，但现有证据不足以确认其完整新颖性。  
**未完成原因：** —  
**高度相关 Work：**
  - wrk_2001e30a23a502a135acbf5f：已读材料足以确认该文献采用字符级 LSTM 将关键词映射为自适应实例归一化参数，并以预训练 Whisper Transformer 编码音频、经关键词自适应模块处理后进行分类；因此可用于比较其关键词条件化机制及音频处理流程。已读内容未显示循环层量化 ASR 声学编码器、音素序列输入或预测顶层卷积核的机制，也未确认逐时间步卷积检测概率的实现；这些缺口不据此推及未读材料。
F1：原文明确称音频编码器为预训练 Whisper Transformer 编码器，音频表示随后进入关键词自适应模块；这与该特征所述循环层声学编码器及中间特征输入卷积检测器的机制不相容。已读材料未说明量化 ASR 预训练或卷积检测器的其他实现细节。
F2：原文确认作者的方法以字符级 LSTM 将输入关键词映射为关键词条件化归一化参数，而非已读到的音素序列输入及顶层卷积核参数预测机制；但材料不足以确认该文是否另有相关机制，故无法判断该特征。
F3：原文说明关键词条件化音频表示经最大池化后输入线性分类器，并展示查询关键词概率随不同时间窗口变化；但未确认顶层卷积层使用预测卷积核逐时间步计算检测概率的机制，因此无法判断该特征。 (cards: card_311875a72fe775f493738ed1)
  - wrk_d857f44d399c622b623bb3e6：已读摘要及方法、训练和推理部分，足以有限比较该文的开放词汇关键词检测流程：其文本编码器将关键词字符等 token 编码为文本嵌入，声学编码器采用 MobileNet 卷积块，CTC 对齐后比较声学与文本嵌入，并结合 CTC 与嵌入分数。材料未显示量化 ASR 预训练、由音素序列预测顶层卷积核参数或使用该预测卷积核逐帧计算检测概率；这些特征与该文已读机制的关系可作有限比较，但不能据此推及未读全文。
F1：实验部分明确称该文声学编码器由 12 个卷积块构成，方法部分也说明采用 MobileNet 块；这与该文所述声学编码器结构不相容于“由循环层构成”的条件。已读材料未确认量化 ASR 预训练或中间特征输入卷积检测器的完整关系。
F2：方法部分说明文本编码器将关键词 token 输入双向 LSTM 以生成文本嵌入，但未说明输入为音素序列，也未说明其预测检测器顶层卷积核参数；因此不足以确认该特征。
F3：已读推理部分描述的是从 CTC 对齐状态取得声学嵌入，与文本嵌入计算余弦相似度，再与 CTC 分数线性组合；未说明顶层卷积层使用预测卷积核逐时间步计算检测概率，故不足以判断该特征。 (cards: card_b77b93558822e8e3249d5fcf)
  - wrk_32db9a930a60508c0fedd114：已读摘要及正文片段确认该文提出以音频和文本嵌入进行跨模态匹配的用户自定义关键词检测：音频编码器由两层一维卷积和两层 GRU 构成，文本编码器使用预训练 G2P 模型生成音素序列，随后通过交叉注意力提取时序相关模式，并由 GRU 与全连接 sigmoid 层判别。材料可用于比较其编码器和检测机制；但未见量化 ASR 声学模型预训练、关键词编码器预测顶层卷积核参数，或顶层卷积层据此逐时间步计算概率的机制。已读内容为部分正文，不能据此推断未读全文的披露情况。
F1：正文明确称本文音频编码器由两层一维卷积和两层 GRU 构成，且输入为梅尔滤波器组系数；这与“声学编码器由循环层构成”的限定不相容。该段未说明量化 ASR 声学模型预训练或中间特征输入卷积关键词检测器。
F2：正文确认文本编码器使用预训练 G2P 模型处理文本并产生音素表示，但未说明其预测关键词检测器顶层卷积核参数；已读材料不足以判断该参数生成机制。
F3：正文描述检测由交叉注意力模式输入单层 GRU，再经全连接层和 sigmoid 函数判别；未说明顶层卷积层使用预测卷积核逐时间步计算检测概率，故该特征无法确认。 (cards: card_4824ea71dba7df9f6bf46b77)
  - wrk_736a0fac17be57e56bcef5c0：已读摘要确认该文提出用于神经架构搜索的架构驱动权重预测：超网络以随机编码的架构参数为输入，预测搜索空间中架构的卷积核权重，并用于无需微调的模型评估。这为比较“网络预测卷积核权重”提供有限依据；摘要未说明声学编码器、关键词音素输入、关键词检测器顶层卷积层或逐时间步检测概率等机制，不能据此判断这些细节。
F1：摘要描述的是神经架构搜索中的超网络权重预测，没有说明循环层声学编码器、量化 ASR 预训练或中间特征输入关键词检测器；这些条件在已读材料中无法确认。
F2：摘要确认该文作者提出的超网络以随机编码的架构参数为输入并预测卷积核权重，但未说明关键词音素序列输入或关键词检测器顶层卷积核参数预测，因此该特征的关键机制无法由已读材料确认。
F3：摘要提到预测卷积核权重用于架构评估，但未说明关键词检测器顶层卷积层如何使用预测核，也未说明逐时间步计算关键词检测概率；该特征关系无法判断。 (cards: card_838a530dc2ab99fe5c4b4ab6)

**原文核验证据：**
  - rev_ev_293e993e83ace0c603848aee · wrk_2001e30a23a502a135acbf5f · parsed_04457b150efb247285b205d5 [0, 8000): 
Open-vocabulary Keyword-spotting with Adaptive Instance Normalization



Aviv Navon

  
Aviv Shamsian

  
Neta Glazer

  
Gill Hetz

  
Joseph Keshet



Abstract

    
Open vocabulary keyword spotting is a crucial and challenging task in automatic speech recognition (ASR) that focuses on detecting user-defined keywords within a spoken utterance. Keyword spotting methods commonly map the audio utterance and keyword into a joint embedding space to obtain some affinity score.
In this work, we propose AdaKWS, a novel method for keyword spotting in which a text encoder is trained to output keyword-conditioned normalization parameters. These parameters are used to process the auditory input. We provide an extensive evaluation using challenging and diverse multi-lingual benchmarks and show significant improvements over recent keyword spotting and ASR baselines. Furthermore, we study the effectiveness of our approach on low-resource languages that were unseen during the training. The results demonstrate a substantial performance improvement compared to baseline methods.

  



Index Terms: 
user-defined keyword spotting, open vocabulary, adaptive instance normalization


††address: aiOla Research

1 Introduction



Keyword spotting (KWS) is a critical component of many speech recognition systems [1]. It involves identifying specific words or phrases within a continuous audio stream. KWS is essential for various applications, from automated transcription to voice-activated assistants [2]. Despite recent advancements, KWS still faces unresolved challenges in adaptability and customization.
Keyword spotting methods are frequently trained to detect a predefined set of target keywords [3, 4, 5]. This requires a large amount of labeled data per keyword and widely restricts the usability of the models. Importantly, adapting to custom target keywords generally requires retraining or finetuning. Recently, few-shot learning and query-by-example approaches have arisen as a more flexible alternative for KWS [6, 7, 8, 9, 10, 11, 12]. However, these works are still limited in performance on novel out-of-vocabulary keywords and require obtaining several auditory examples, which can be restricting and challenging, specifically in low-resource languages or domains.




A fully adaptable keyword-spotting approach that can accurately detect user-defined keywords in multiple languages, with no additional examples or optimization, remains a challenging goal in KWS. Recently, several methods have proposed open-vocabulary KWS systems that can generalize to keywords not seen during training [13, 14, 15].
The methods rely on a text encoder for aligning audio and text information in a joint latent space. While these methods eliminate the need for auditory examples for novel keywords, they face several limitations. First, a misalignment in audio and text representations may arise from using two disjoint encoders [15].  Second, the reliance on a phoneme model can limit the applicability in low-resource languages.
Lastly, these methods are evaluated on English benchmarks, and it is unclear how these approaches generalize to diverse languages and dialects.






 Refer to caption 
(a) 


 Refer to caption 
(b) 



Figure 1: The architecture for AdaKWS: (a)
Overview: A text encoder outputs a set of keyword-conditioned normalization parameters. The audio is processed using the classifier which is conditioned on the keyword through the keyword-adaptive modules. (b) A detailed view of the keyword adaptive module.


To address these issues, we take a different path to the open-vocabulary problem and propose a novel approach for KWS, termed AdaKWS. Instead of embedding textual and auditory information into a joint latent space, we employ a character-based LSTM encoder which maps an input keyword into a set of normalization parameters. These parameters are used to process the audio signal in keyword-adaptive modules (see, Figure 1). The adaptive module is a standard transformer encoder module in which we swap the Layer Normalization layers with an Adaptive Instance Normalization (AdaIN) layers [16], where the adaptive parameters are keyword-conditioned. AdaIN layers have proven highly effective for multiple tasks and domains, including image harmonization, image-to-image translation, and style editing.




To reduce the false detection of acoustically similar keywords and effectively train our model, we introduce a new technique for mining hard negative examples. Importantly, unlike previous recent works [13, 14, 15] which train the KWS model on segmented audio samples containing the keyword alone, we train our model on entire sentences (up to 30 seconds). This eliminates the need for word-level alignment or expensive preprocessing and dramatically increases the amount of available training data.




To summarize, we make the following contributions: (1) Propose a novel KWS approach, named AdaKWS, based on adaptive instance normalization layers, (2) Introduce a new technique for mining hard negative keyword examples, (3) Demonstrate the benefits and effectiveness of our approach using a diverse set of multilingual benchmarks, and generalization to unseen languages.






2 Keyword-spotting using Adaptive Instance normalization



The AdaKWS model is constructed of two main building blocks. A text encoder, and an audio classifier. The audio classifier is in turn construct of two main modules, an audio encoder, and a keyword-adaptive module
(see Figure 1).




We first focus on the audio classifier,  f . As the audio encoder, we use a pre-trained Whisper transformer encoder [17]. In our experiments, we keep the audio encoder frozen. The audio is first processed using the audio encoder, and the resulting audio representation is then passed to two sequential keyword-adaptive modules. Each module is a standard transformer encoder block in which we swap the Layer Normalization layers with Adaptive Instance Normalization layers (AdaIN). An AdaIn is a normalization layer of the form,




	
 \text{AdaIN}(z,v)=\sigma_{v}\left(\frac{z-\mu_{z}}{\sigma_{z}}\right)+\mu_{v}. 	
	
(1)	


In our case,  z  is the audio representation and  v  is the target keyword. Finally, the keyword-conditioned audio representation is max-pooled and fed into a linear classifier.
To map the target keyword to the corresponding normalization parameters, we employ a lightweight text encoder,  h . The text encoder is a 4-layers character-based LSTM with a  256  hidden dimension.




More formally, let  \phi  denote the parameters of the text encoder  h , and let  \theta  denote the collection of parameters in  f  which are shared among keywords (i.e., all parameters that are not in the AdaIN layers). To detect a keyword  v  in an auditory utterance  x , we first process  v  using  h  to obtain the keyword conditioned normalization parameters  h(v;\phi)=\theta_{v} .
Here,  \theta_{v}  denote collection of all normalization parameters  \mu(v),\sigma(v)  from Eq. 1
Then, we determine the existence of  v  in  x  according to  f(x;\theta,\theta_{v}):=P(v|x) .




Note that under the above setup, the trainable parameters are  \phi,\theta . The text encoder parameters can be updated according to the chain rule,




	
 \nabla_{\phi}\mathcal{L}(x,v)=(\nabla_{\phi}\theta_{v})^{T}\nabla_{\theta_{v}}\mathcal{L}(x,v) 	
	
(2)	


where  \mathcal{L}  denotes the classification loss (i.e., cross-entropy) for  (x,v) . We summarize our training procedure in Alg. 1.




Our method, AdaKWS, provides a natural way for sharing information across keywords, through the shared parameters  (\phi,\theta) , while maintaining the flexibility of generating diverse keyword-specific classifiers.




Algorithm 1  AdaKWS


            
          input:  \alpha  — Text encoder learning rate,  \eta  — classifier learning rate,  \theta  — Audio classifier parameters,  \phi  — Text encoder parameters




            
          for  r=1,...,n  do




            
     
  - rev_ev_a0d200554106740420d865e0 · wrk_2001e30a23a502a135acbf5f · parsed_04457b150efb247285b205d5 [8000, 16000):        sample a batch of pos/neg examples  \{(x_{i},v_{i})\}_{i=1}^{B}. 




            
            compute  \theta_{v_{i}}=h(v_{i};\phi) 




            
             \theta=\theta-\eta\frac{1}{B}\sum_{i}\nabla_{\theta}\mathcal{L}(x_{i},v_{i}) 




            
             \phi=\phi-\alpha\frac{1}{B}\sum_{i}(\nabla_{\phi}\theta_{v_{i}})^{T}\nabla_{\theta_{v_{i}}}\mathcal{L}(x_{i},v_{i}) 




            
          return:  \phi,\theta 







Table 1: VoxPopuli: F1 results for the VoxPopuli test dataset.



	
CS	
DE	
EN	
ES	
ET	
FI	
FR	
HR	
HU	
IT	
LT	
NL	
PL	
RO	
SK	
SL	
Overall	
# Params	




Whisper-Tiny	
 48.5 	
 77.0 	
 83.4 	
 85.6 	
 39.5 	
 58.4 	
 78.3 	
 48.6 	
 47.0 	
 72.2 	
 38.4 	
 67.8 	
 74.7 	
 52.0 	
 43.8 	
 46.0 	
 69.3 	
 39 M	


Whisper-Small	
 77.9 	
 89.3 	
 84.1 	
 86.3 	
 55.2 	
 81.5 	
 90.5 	
 72.5 	
 72.5 	
 85.4 	
 62.5 	
 85.8 	
 89.7 	
 77.3 	
 68.8 	
 64.3 	
 83.3 	
 244 M	


Whisper-Large-V2	
 91.0 	
 93.2 	
 80.5 	
 87.8 	
 78.5 	
 89.1 	
 93.2 	
 67.9 	
 87.4 	
 87.7 	
 76.1 	
 \mathbf{92.6} 	
 93.8 	
 87.7 	
 84.0 	
 80.0 	
 88.4 	
 1550 M	


AdaKWS-Tiny	
 91.8 	
 94.4 	
 95.5 	
 95.1 	
 86.2 	
 92.1 	
 94.9 	
 89.3 	
 90.6 	
 90.8 	
 \mathbf{85.6} 	
 91.1 	
 93.0 	
 91.9 	
 91.7 	
 85.6 	
 92.8 	
 15 M	


AdaKWS-Base	
 92.3 	
 95.2 	
 95.9 	
 95.1 	
 85.2 	
 92.2 	
 \mathbf{96.3} 	
 90.4 	
 91.3 	
 92.0 	
 82.1 	
 91.5 	
 94.3 	
 92.9 	
 93.9 	
 88.5 	
 93.7 	
 31 M	


AdaKWS-Small	
 \mathbf{94.4} 	
 \mathbf{95.7} 	
 \mathbf{96.3} 	
 \mathbf{95.6} 	
 \mathbf{91.1} 	
 \mathbf{94.8} 	
 95.9 	
 \mathbf{93.0} 	
 \mathbf{92.7} 	
 \mathbf{92.8} 	
 78.5 	
 92.2 	
 \mathbf{95.5} 	
 \mathbf{94.8} 	
 \mathbf{94.5} 	
 \mathbf{89.9} 	
 \mathbf{94.6} 	
 109 M	







3 Negative Sampling



In this section, we present our negative sampling approach which we employ for creating a diverse set of hard negative examples per batch.




Let  \{(x_{i},\mathbf{v}_{i})\}  for  i=1,...,N  denotes the training data. Here  x  denotes the speech utterance and  \mathbf{v}=(v_{1},...,v_{M})  denotes the corresponding transcripts, with  v_{i}\in\mathcal{V}  for all  i . Here  \mathcal{V}  denotes a set of training keywords. During training, given an example  (x,\mathbf{v}) , we sample a random positive keyword  v^{+}\in\mathbf{v}  to form a positive training example  (x,v^{+}) . In order to generate a negative training example, we consider several alternatives.

Random negative. Here we simply sample a random keyword from  v^{-}\in\mathcal{V}\setminus\mathbf{v} . We empirically found that this simple approach is not sufficient for training a KWS model that can accurately separate acoustic similar words. Intuitively, the random sampled keywords are acoustically far from the keywords in  \mathbf{v} .




To address this issue, we introduce several approaches for constructing hard negative examples.

Character substitution. Here, we alter a positive keyword  v^{+} , by substituting one or more of its characters. The new character can be chosen randomly, or according to an a priori mapping of acoustically similar characters (“s” \to “z”,“p” \to “b”, etc.).

Keyword concatenation. Here we form a negative keyword by concatenating a random keyword  v\in\mathcal{V}\setminus\mathbf{v}  to a positive keyword  v^{+} , i.e.,  v^{-}=v\circ v^{+}  or  v^{-}=v^{+}\circ v , where  \circ  denotes the concatenation operator.

Nearest keyword (NK). To obtain negative keyword  v^{-}  that are acoustically similar to a reference keyword  v^{+} , we sample  v^{-}  according to the text embedding representation  e(v) . Specifically, we use the last hidden layer of  h  to form the embedding representation. To ensure efficiency, we sample negative examples within each training batch, by querying for the keyword with the smallest cosine distance, i.e.,  v^{-}=\arg\min_{v\in\mathcal{V}_{\mathcal{B}}\setminus v^{+}}d(e(v^{+}),e(v)) , where  \mathcal{V}_{\mathcal{B}}  denotes the keywords in batch  \mathcal{B} .



 Refer to caption 
Figure 2: Model predictions. We illustrate the predicted probability of a queried keyword (y-axis) across different time windows. Note that higher probability scores are aligned with the temporal occurrence of the word within the utterance (x-axis).


Table 2: LibriPhrase: AUC and EER results for LibriPhrase hard (LH) and easy (LE) test splits.



	
AUC (%)  \uparrow 	
EER (%)  \downarrow 	


	
LH	
LE	
LH	
LE	


Triplet [12]	
 54.88 	
 63.53 	
 44.36 	
 32.75 	


Attention [11]	
 62.65 	
 78.74 	
 41.95 	
 28.74 	


DONUT [10]	
 54.88 	
 63.53 	
 44.36 	
 32.75 	


CMCD [13]	
 73.58 	
 96.70 	
 32.90 	
 8.42 	


EMKWS [14]	
 84.21 	
 97.83 	
 23.36 	
 7.36 	


CED [15]	
 92.70 	
 \mathbf{99.84} 	
 14.40 	
 1.70 	


AdaKWS-Tiny	
 93.75 	
 99.80 	
 13.47 	
 1.61 	


AdaKWS-Base	
 94.39 	
 99.81 	
 12.60 	
 1.37 	


AdaKWS-Small	
 \mathbf{95.09} 	
 99.82 	
 \mathbf{11.48} 	
 \mathbf{1.21} 	







4 Experiments



Table 3: Multilingual-LibriSpeech: Zero-shot F1 results for the Multilingual-LibriSpeech test dataset.



	
DE	
EN	
ES	
FR	
IT	
NL	
PL	
Overall	
# Params	
Inference Time (MS)  \downarrow 	




Whisper-Tiny	
 77.6 	
 85.8 	
 83.6 	
 73.4 	
 72.4 	
 69.2 	
 76.0 	
 77.9 	
 39 M	
 260 	


Whisper-Small	
 90.8 	
 91.3 	
 92.9 	
 88.2 	
 85.8 	
 86.1 	
 91.5 	
 89.6 	
 244 M	
 621 	


Whisper-Large-V2	
 \mathbf{95.0} 	
 \mathbf{93.8} 	
 \mathbf{95.1} 	
 93.8 	
 91.7 	
 \mathbf{92.3} 	
 \mathbf{95.2} 	
 \mathbf{93.9} 	
 1550 M	
 1836 	


AdaKWS-Tiny	
 92.6 	
 91.4 	
 92.1 	
 91.9 	
 92.3 	
 87.9 	
 92.6 	
 91.3 	
 15 M	
 6 	


AdaKWS-Base	
 93.8 	
 92.6 	
 92.2 	
 92.8 	
 92.7 	
 90.0 	
 92.8 	
 92.4 	
 31 M	
 7 	


AdaKWS-Small	
 94.6 	
 \mathbf{93.8} 	
 94.4 	
 \mathbf{94.1} 	
 \mathbf{94.2} 	
 91.8 	
 94.4 	
 93.8 	
 109 M	
 11 	





In this section, we compare AdaKWS with various KWS approaches on different learning setups and datasets. The experiments show the superiority of AdaKWS over previous KWS methods. 

Datasets. We use several datasets.
VoxPopuli [18]: A large-scale multilingual speech corpus collected from the European parliament, with  \sim 1800  hours of transcribed utterances from  16  languages. LibriPhrase [13]: A recent benchmark for KWS based on the LibriSpeech [19] dataset. It consists of two splits, LibriPhrase Hard (LH) and LibriPhrase Easy (LE). Furthermore, we evaluate our model using two additional datasets, Multilingual LibriSpeech and Fluers [20]. To construct our evaluation set, we first randomly sample positive keywords. Then, we sample random, concat, and swap negatives as described in Section 3, with equal probability. This results in a diverse and challenging open-vocabulary KWS benchmark.

Experimental setup. The AdaKWS models are trained using the VoxPopuli dataset for  25  epochs with batch-size  144  and  1e-4  learning rate. We train three variants with varying audio encoder sizes, Tiny, Base, and Small, corresponding to the frozen Whisper encoder (audio encoder, Figure 1). We report common metrics in the KWS field, namely F1 score, Area Under the Curve (AUC), and Equal Error Rate (ERR). 

Data preprocessing. We follow the data processing procedure from [17]. Each audio instance is resampled to a frequency of 16KHz, then an 80-channel log-magnitude Mel spectrogram representation is generated using 25-millisecond windows and 10-millisecond strides.

Baselines. We compare AdaKWS with recent keyword spotting and ASR works. The compared methods include: (1) Whisper [17] - We transcribe the input audio into text and subsequently conduct a search to ascertain the presence of the desired keyword within the output text. (2) CED [15] - flexible KWS method using audio-compliant text encoder. (3) EMKWS [14] - contrastive learning approach using text-audio embedding matching. (4) CMCD [13] - fusing the text and audio representation to shared latent space using cross-modal attention.
Additional query by example methods (5) DONUT [10], (6) Attention [11], and (7) Triplet [12].




Table 4: Zero-shot performa
  - rev_ev_4bc0dd8c0aaa8d2cb6f2b711 · wrk_2001e30a23a502a135acbf5f · parsed_04457b150efb247285b205d5 [16000, 24000): nce for low resource, novel languages: F1 results for four novel and low resources languages from the Fleurs test dataset.



	
Icelandic	
Maltese	
Swahili	
Uzbek	
Overall	




Whisper-Tiny	
 42.3 	
 37.6 	
 43.9 	
 34.2 	
 37.8 	


Whisper-Small	
 52.0 	
 34.9 	
 55.6 	
 35.4 	
 40.4 	


Whisper-Large-V2	
 69.2 	
 38.6 	
 \mathbf{74.9} 	
 36.6 	
 48.1 	


AdaKWS-Tiny	
 69.2 	
 \mathbf{76.7} 	
 70.1 	
 \mathbf{67.5} 	
 \mathbf{71.9} 	


AdaKWS-Base	
 \mathbf{71.5} 	
 \mathbf{76.7} 	
 71.6 	
 65.7 	
 71.6 	


AdaKWS-Small	
 70.6 	
 76.0 	
 69.4 	
 66.1 	
 70.9 	





4.1 Main Results



We start with evaluating AdaKWS on the VoxPopuli dataset. The results are presented in Table 1. AdaKWS outperforms the Whisper baselines by a notable margin, over  6\%  w.r.t the best performing baseline. Moreover, AdaKWS outperforms the baselines in  15  of  16  languages with  \sim 10\times  fewer parameters.

We follow the protocol from [13, 15, 14] and evaluate AdaKWS on the LibriPhrase dataset. We use AdaKWS pre-trained on VoxPopuli and fine-tune it using  30K  samples from the LibriPhrase training set for an additional  10  epochs. The results are presented in Table  2.
AdaKWS significantly outperforms the current SOTA method on the challenging LibriPhrase Hard benchmark.






4.2 Generalization to Novel Languages and Datasets



We further investigate the generalization ability of AdaKWS in two ways: Adapting to novel, low-resource languages, and generalizing to datasets that are not utilized during training. For both experiments, we use AdaKWS trained on the VoxPopuli dataset from Section 4.1 without fine-tuning.
First, we evaluate the pre-trained AdaKWS on a subset of  4  languages randomly drawn from Fleurs [20], which share the same character set observed during training.
Second, we evaluate how well AdaKWS generalizes to unseen utterances from the multilingual LibriSpeech (MLS) [19] dataset. We also report the inference time for each model estimated using a single V 100  Nvidia GPU, averaged using  1000  random samples.
The results are presented in Tables 4 and 3. For MLS, our AdaKWS-Small model achieves on-par performance with  \sim 160 x faster inference time, w.r.t the Whisper large-v2 baseline.






4.3 Ablation Study



We empirically investigate the effects of distinct negative sampling methods on the performance of our model on the Voxpopuli dataset. The results presented in Table 5 showcase the importance of the proposed negative sampling approach for AdaKWS performance.




Table 5: Negative sampling: Results for the AdaKWS-tiny model, trained using different negative sampling approaches, on the VoxPopuli test dataset.



	
F1  \uparrow 	
AUC  \uparrow 	
EER  \downarrow 	




Random	
 79.37 	
 88.09 	
 19.37 	


Random + NK	
 81.24 	
 88.79 	
 18.80 	


Random + NK + Cat.	
 84.99 	
 91.20 	
 15.91 	


Random + NK + Cat. + Swap	
 \mathbf{92.87} 	
 \mathbf{97.78} 	
 \mathbf{7.16} 	









5 Conclusion



In this paper, we present AdaKWS, a novel approach for keyword spotting. Our model employs a keyword adaptive instance normalization layer which allows the model to adapt to novel keywords during inference.
Along with the introduced negative keyword mining approach, AdaKWS achieves state-of-the-art results in challenging open-vocabulary multilingual setups.
Furthermore, we demonstrate the generalization abilities of AdaKWS to adapt to unseen languages and datasets. The impressive achievements of AdaKWS not only advance the current state-of-the-art but also pave the way for future research in this domain.






References



      
[1]

Iván López-Espejo, Zheng-Hua Tan, John HL Hansen, and Jesper Jensen,


“Deep spoken keyword spotting: An overview,”


IEEE Access, vol. 10, pp. 4169–4199, 2021.



      
[2]

Tzeviya Sylvia Fuchs, Yael Segal, and Joseph Keshet,


“Cnn-based spoken term detection and localization without dynamic
programming,”


in ICASSP 2021-2021 IEEE International Conference on Acoustics,
Speech and Signal Processing (ICASSP). IEEE, 2021, pp. 6853–6857.



      
[3]

Axel Berg, Mark O’Connor, and Miguel Tairum Cruz,


“Keyword transformer: A self-attention model for keyword spotting,”


arXiv preprint arXiv:2104.00769, 2021.



      
[4]

Somshubra Majumdar and Boris Ginsburg,


“Matchboxnet: 1d time-channel separable convolutional neural network
architecture for speech commands recognition,”


arXiv preprint arXiv:2004.08531, 2020.



      
[5]

Kevin Ding, Martin Zong, Jiakui Li, and Baoxiang Li,


“Letr: A lightweight and efficient transformer for keyword
spotting,”


in ICASSP 2022-2022 IEEE International Conference on Acoustics,
Speech and Signal Processing (ICASSP). IEEE, 2022, pp. 7987–7991.



      
[6]

Paul M Reuter, Christian Rollwage, and Bernd T Meyer,


“Multilingual query-by-example keyword spotting with metric learning
and phoneme-to-embedding mapping,”


in ICASSP 2023-2023 IEEE International Conference on Acoustics,
Speech and Signal Processing (ICASSP). IEEE, 2023, pp. 1–5.



      
[7]

Dongjune Lee, Minchan Kim, Sung Hwan Mun, Min Hyun Han, and Nam Soo Kim,


“Fully unsupervised training of few-shot keyword spotting,”


in 2022 IEEE Spoken Language Technology Workshop (SLT). IEEE,
2023, pp. 266–272.



      
[8]

R Kirandevraj, Vinod K Kurmi, Vinay P Namboodiri, and CV Jawahar,


“Generalized keyword spotting using asr embeddings,”


in 23rd Annual Conference of the International Speech
Communication Association, INTERSPEECH 2022. ISCA, 2022, pp. 126–130.



      
[9]

Jaemin Jung, Youkyum Kim, Jihwan Park, Youshin Lim, Byeong-Yeol Kim, Youngjoon
Jang, and Joon Son Chung,


“Metric learning for user-defined keyword spotting,”


in ICASSP 2023-2023 IEEE International Conference on Acoustics,
Speech and Signal Processing (ICASSP). IEEE, 2023, pp. 1–5.



      
[10]

Loren Lugosch, Samuel Myer, and Vikrant Singh Tomar,


“Donut: Ctc-based query-by-example keyword spotting,”


ArXiv, vol. abs/1811.10736, 2018.



      
[11]

Jinmiao Huang, Waseem Gharbieh, Han Suk Shim, and Eugene Kim,


“Query-by-example keyword spotting system using multi-head attention
and soft-triple loss,”


ICASSP 2021 - 2021 IEEE International Conference on Acoustics,
Speech and Signal Processing (ICASSP), pp. 6858–6862, 2021.



      
[12]

Niccolo Sacchi, Alexandre Nanchen, Martin Jaggi, and Milos Cernak,


“Open-vocabulary keyword spotting with audio and text embeddings,”


in INTERSPEECH 2019-IEEE International Conference on Acoustics,
Speech, and Signal Processing, 2019, number CONF.



      
[13]

Hyeon-Kyeong Shin, Hyewon Han, Doyeon Kim, Soo-Whan Chung, and Hong-Goo Kang,


“Learning audio-text agreement for open-vocabulary keyword
spotting,”


arXiv preprint arXiv:2206.15400, 2022.



      
[14]

Kumari Nishu, Minsik Cho, and Devang Naik,


“Matching latent encoding for audio-text based keyword spotting,”


arXiv preprint arXiv:2306.05245, 2023.



      
[15]

Kumari Nishu, Minsik Cho, Paul Dixon, and Devang Naik,


“Flexible keyword spotting based on homogeneous audio-text
embedding,”


arXiv preprint arXiv:2308.06472, 2023.



      
[16]

Xun Huang and Serge J. Belongie,


“Arbitrary style transfer in real-time with adaptive instance
normalization,”


2017 IEEE International Conference on Computer Vision (ICCV),
pp. 1510–1519, 2017.



      
[17]

Alec Radford, Jong Wook Kim, Tao Xu, Greg Brockman, Christine McLeavey, and
Ilya Sutskever,


“Robust speech recognition via large-scale weak supervision,”


ArXiv, vol. abs/2212.04356, 2022.



      
[18]

Changhan Wang, Morgane Rivière, Ann Lee, Anne Wu, Chaitanya Talnikar,
Daniel Haziza, Mary Williamson, Juan Miguel Pino, and Emmanuel Dupoux,


“Voxpopuli: A large-scale multilingual speech corpus for
representation learning, semi-supervised learning and interpretation,”


in Annual Meeting of the Association for Computational
Linguistics, 2021.



      
[19]

Vassil Panayotov, Guoguo Chen, Daniel Povey, and Sanjeev Khudanpur,


“Librispeech: An asr corpus based on
  - rev_ev_24153703f762bd84fe1d8654 · wrk_2001e30a23a502a135acbf5f · parsed_04457b150efb247285b205d5 [24000, 24448):  public domain audio books,”


2015 IEEE International Conference on Acoustics, Speech and
Signal Processing (ICASSP), pp. 5206–5210, 2015.



      
[20]

Alexis Conneau, Min Ma, Simran Khanuja, Yu Zhang, Vera Axelrod, Siddharth
Dalmia, Jason Riesa, Clara Rivera, and Ankur Bapna,


“Fleurs: Few-shot learning evaluation of universal representations
of speech,”


2022 IEEE Spoken Language Technology Workshop (SLT), pp.
798–805, 2022.



    




  - rev_ev_be11ac98292abb208e296bb3 · wrk_d857f44d399c622b623bb3e6 · parsed_d7601c7ef2f4f58d2f338417 [0, 8000): 
CTC-aligned Audio-Text Embedding for Streaming Open-vocabulary Keyword Spotting



Sichen Jin

  
Youngmoon Jung

  
Seungjin Lee

  
Jaeyoung Roh

  
Changwoo Han

  
Hoonyoung Cho



Abstract

    
This paper introduces a novel approach for streaming open-vocabulary keyword spotting (KWS) with text-based keyword enrollment.
For every input frame, the proposed method finds the optimal alignment ending at the frame using connectionist temporal classification (CTC) and aggregates the frame-level acoustic embedding (AE) to obtain higher-level (i.e., character, word, or phrase) AE that aligns with the text embedding (TE) of the target keyword text. After that, we calculate the similarity of the aggregated AE and the TE.
To the best of our knowledge, this is the first attempt to dynamically align the audio and the keyword text on-the-fly to attain the joint audio-text embedding for KWS.
Despite operating in a streaming fashion, our approach achieves competitive performance on the LibriPhrase dataset compared to the non-streaming methods with a mere 155K model parameters and a decoding algorithm with time complexity  O(U) , where  U  is the length of the target keyword at inference time.

  


keywords
streaming keyword spotting, open-vocabulary, audio-text embedding, CTC.

††address: 
Samsung Research, South Korea††email: {sc.ehkim.jin, youngm.jung, sjsr.lee, jyo.roh, cw1105.han, h.y.cho}@samsung.com

1 Introduction



Keyword Spotting (KWS) plays an important role in voice assistants by detecting wake-up words and enabling hands-free activation.
Over the years, KWS has developed from fixed vocabulary [1, 2, 3], where the models are trained with large amount of audio data of the same keywords, to open-vocabulary systems where users are allowed to use customized keywords by going through the enrollment process without re-training the models. Open-vocabulary KWS can be challenging since it requires the system to be flexible and robust to unseen keywords.




There are two possible ways of enrollment for customized keywords. One is named Query-by-Example (QbyE) [4, 5, 6], where several example keyword utterances are provided. The similarities between the input queries and the enrolled examples are detected by aligning the frame-level acoustic embedding (AE) using Dynamic Time warping (DTW) [6] or attention [4]. These methods work well in controlled environments. However, their reliance solely on vocal features makes them susceptible to reduced performance under varying conditions and across diverse user voices.
On the other hand, the enrollment process of speaking the same keyword several times can feel inconvenient and unnatural.




Another way of enrollment can be as simple as inserting keywords in text form. This intuitive method can significantly enhance the user interface for its simplicity.
There has been several approaches to detect the spoken keywords by mapping both text and speech to a shared latent encoding space. To handle the difference in the lengths of the keywords and their spoken form, attention [7, 8] and alignment methods based on dynamic programming [9, 10] were explored to match the corresponding text and audio frames sharing the same syntax. While these methods are showing promising results, they often need computations on the global context, making them hard to run in a streaming manner.




As the front-line user interface of voice assistants, the computations for KWS need to be very small and use least possible information from the past in order for them to be active all the time. Convolutional neural networks (CNN) [11, 12] are often used in small-footprint KWS systems [2, 3] to yield better performance with smaller models. Connectionist temporal classification (CTC) [13, 14] is employed to get phoneme hypotheses for each audio frame for streaming KWS.
Building upon these works, it occurred to us that integrating embedding-based methods could elevate small-footprint online KWS to a new level.




In light of the requirements and the difficulties, we propose a novel structure combining the advantages of CTC and embedding approaches: CTC for instant information retrieval from each audio frame and embedding for comparing the global information of the entire keyword. With CTC-aligned Audio-Text (CTCAT) keyword detector, we provide an end-to-end training strategy to learn the CTC alignment and the joint embedding space simultaneously, together with an inference algorithm with time complexity  O(U)  where  U  is the keyword length.
Experimental results on the LibriPhrase dataset show that the proposed KWS system achieves performance comparable to that of its non-streaming counterparts, despite having a significantly smaller model size (i.e., an acoustic encoder with just 155K parameters) and faster inference times.



 Refer to caption 
Figure 1: The depiction of the entire structure of the CTC-aligned Audio-Text (CTCAT) keyword detector. The acoustic encoder and the text encoder encodes the input audio sequence and the target keyword tokens into acoustic embedding (AE) and text embedding (TE), and the CTC aligner aligns the embedding vectors that share the same tokens.




2 Related Work



In this work, we attempt to merge the strengths of streaming and non-streaming KWS techniques, introducing an innovative approach that leverages both the frame-wise information using CTC and the global context using multi-view loss.
We explain these two methodologies in the following section.




2.1 CTC



CTC [13] is among the earliest attempts in ASR to automatically learn the alignment between the speech frames and the transcript without frame-wise labels. To deal with the length difference between the transcript and the spoken utterance, a new blank token is added to the original vocabulary, making  V^{\prime}=V\cup\{Blank\} . At each time step  t , the output of the neural network  y_{k}^{t}  is interpreted as the probability observing label  k  at time  t .
 V^{\prime T}  is the set of length  T  sequences over the  V^{\prime}  and  \pi  is defined as an element of  V^{\prime T} .
The distribution of one possible path  \pi  of time  T  can be interpreted as the product of the probabilities of each token  \pi_{t}  on the way.







	
 p(\pi|\mathbf{X})=\prod^{T}_{t=1}y^{t}_{\pi_{t}},\forall\pi\in V^{\prime T} 	
	
(1)	





In order to compute the probability of the target labels, a many-to-one map  \mathcal{B}  is defined where all blank tokens and repeated labels from the paths are removed. Finally, the probability of the target label  \mathbf{l}  is defined as the sum of the probabilities of all the paths corresponding to it, as follows:







	
 p(\mathbf{l}|\mathbf{X})=\sum_{\pi\in\mathcal{B}^{-1}(\mathbf{l})}p(\pi|\mathbf{X}). 	
	
(2)	





The forward-backward algorithm is used to efficiently calculate the probability  p(\mathbf{l}|\mathbf{X})  and the loss function is defined as the log probability of the target label:







	
 L_{\textrm{CTC}}=-ln(p(\mathbf{l}|\mathbf{X})). 	
	
(3)	







2.2 Multi-view Loss



Jung et al. [15] extended the multi-view learning method [16] using the asymmetric proxy loss (AsyP) loss by setting the text embedding (TE) as proxies. We refer to the AsyP loss as ‘multi-view loss’ throughout this paper, and we explain the loss using the same notations as in [15].
Let a mini-batch consist of a set of  N  data tuples, which is denoted as  \{(\bm{x}_{i},\bm{t}_{i},c_{i})|i=1,2,\cdots,N\} , where  \bm{x}_{i}  is the AE of the  i -th speech segment,  \bm{t}_{i}  is the TE of the corresponding text, and  c_{i}  is the word label.
The multi-view loss is defined as the sum of the anchor–positive (AP) and anchor–negative (AN) terms, as follows:




	
 \displaystyle\mathcal{L}_{\textrm{multi-view}}=\frac{1}{N}\sum_{i=1}^{N}\bigg(\frac{1}{\alpha}\underset{j\in\mathcal{P}_{i}}{\textrm{ELSE}}\,\alpha(\lambda-S(\bm{t}_{i},\bm{a}_{j})) 	
	


	
 \displaystyle+\underset{k\in\mathcal{N}_{i}}{\textrm{MSP}}\,\beta(S(\bm{a
  - rev_ev_7c4ff3a5f3166be52612a9af · wrk_d857f44d399c622b623bb3e6 · parsed_d7601c7ef2f4f58d2f338417 [8000, 16000): }_{i},\bm{t}_{k})-\lambda)\bigg), 	
	
(4)	


where  \mathcal{P}_{i}=\{j|y_{j}=y_{i}\} ,  \mathcal{N}_{i}=\{k|y_{k}\neq y_{i}\} , and  S(\cdot,\cdot)  are the set of positive indices, the set of negative indices, and the cosine similarity, respectively. ELSE and MSP are the Extended-LogSumExp [17] and Mean-Softplus [18] functions, respectively.
The AP term draws anchor  \bm{t}  and positives  \bm{a}  closer, while the AN term pushes the anchor  \bm{a}  and negatives  \bm{t}  apart.
 \alpha ,  \beta , and  \lambda  are hyper-parameters determining the boundaries in the embedding space or the severity of penalty for violations.








3 Proposed Method



3.1 Architecture



The overall system consists of three main parts: a text encoder, an acoustic encoder and a CTC aligner as shown in Fig. 1.




The text encoder encodes the keyword text to latent vectors.
First, the text is tokenized into smaller units, such as characters, as the CTC training requires. Then, the tokenized keyword  \mathbf{y}=\{y_{u}|1\leq u\leq U\}  are fed into two bi-directional LSTM layers to get the token-level TE  \mathbf{h}^{\mathrm{tokenTE}}_{y_{u}} , where  u  is the index of non-blank tokens and  U  is the total number of non-blank tokens.




The acoustic encoder operates in streaming mode to encode the input audio stream  \mathbf{X}=\{\mathbf{x}_{t}|1\leq t\leq T\}  to latent vectors.
After that, the latent vectors are fed into two projection blocks: CTC and AE projection blocks, resulting in token distributions  P(\mathbf{y}|\mathbf{x}_{t})  and frame-level AE  \mathbf{h}^{\mathrm{frameAE}}_{t}  for each frame  t , respectively.
In this work we stack mobilenet [12] blocks in order to keep the size small.




The structure of the CTC aligner is shown in Fig. 2. The states of the decoding graph  \{s_{l}|1\leq l\leq L\}  each corresponds with the keyword tokens  \mathbf{y}  adding the blank tokens in between  \{y_{1},-,y_{2},-,...,-,y_{U}\} , where  l  is the state index and  L=2U-1 . We will refer to the token corresponding to a state  l  as  st_{l} . Then, we can say that  st_{l}=y_{2u-1}  and  y_{u}=st_{\lceil\frac{l}{2}\rceil}  for each non-blank token  u . The notations will interchange throughout the paper. Each state stores the accumulated CTC score  z^{l,t}_{\textrm{CTC}} , the transition timing information when the previous non-blank states on the path were first visited  \mathbf{t}^{l,t}_{y_{1:U}} , and the accumulated AE for the non-blank tokens  \mathbf{h}^{l,t}_{y_{1:U}} . Note that the graph both starts and ends with non-blank tokens unlike the usual forward-backward algorithm since we are interested only in the portion of the audio where the keyword is pronounced, rather than aligning the entire input audio sequence with the given keyword.




Figure 2: The decoding graph made for the target keyword “cat”. In each state, transition timings and the accumulated AE are stored. The portions colored white in the state means the information is not (half) filled.


In practice, we add padding tokens to the beginning and the end of the keyword tokens when training the CTC aligner.
We found this helps the model converge with lower CTC losses and the extra padding token at the end ensures each non-blank token accumulates its corresponding frame-wise embeddings without any missing.
The blank tokens following a non-blank token are considered as the continuation of the pronunciation of the non-blank token and thus the frame-level AE of the blank tokens is added to the token-level AE of the leading non-blank token.
It is worth mentioning that the padding tokens are only used in algorithms related to CTC alignments, whereas only the non-blank keyword tokens are considered for the comparison of the matching AE and TE.






3.2 CTC Aligner



At every time step  t , the transition probabilities of the decoding graph are updated according to the output distribution over the vocabulary  V^{*}=V\cup\{Padding,Blank\}  calculated from the CTC projection block.
Then we can use the Viterbi algorithm [19] to get the best forced-aligned paths for the target keyword that ends at the current frame.
As the first state  s_{1}  is always set independent of other states, its accumulated score and transition timing information are defined as follows:




	
 \begin{split}z^{1,t}_{\textrm{CTC}}&=p(y_{1}|\mathbf{x}_{t}),\\
t^{1,t}_{y_{1}}&=t.\end{split} 	
	
(5)	





Since the probabilities of the incoming transitions of a state are all defined as the probability of the corresponding token of the state at the time, we can simply compare the scores of the upstream states and decide the source state.




	
 I^{l,t}=\begin{cases}\mathop{arg\,max}\limits_{i\in\{l,l-1\}}z^{i,t-1}_{\textrm{CTC}}&\text{if }l\text{ is even (blank)}\\
\mathop{arg\,max}\limits_{i\in\{l,l-1,l-2\}}z^{i,t-1}_{\textrm{CTC}}&\text{if }l\text{ is odd (non-blank)}\end{cases} 	
	
(6)	





The transition timings and the accumulated AE are inherited from the source state. For states corresponding to the non-blank tokens, the transition timing for the corresponding token  t^{l,t}_{st_{l}}  is updated as the current time  t , and the frame-level AE  \mathbf{h}^{\mathrm{frameAE}}_{t}  is added to the accumulated AE for the corresponding token  \mathbf{h}^{l,t}_{st_{l}} . For states corresponding to blank tokens, the frame-level AE is added to the last non-blank token  \mathbf{h}^{l,t}_{st_{l-1}} . The score of the state is updated as follows:




	
 z^{l,t}_{\textrm{CTC}}=z^{I^{l,t},t-1}_{\textrm{CTC}}+logP(st_{l}|\mathbf{x}_{t}). 	
	
(7)	





The proposed aligner uses dynamic programming and does not require storing and revisiting of the computation histories. For decoding only, the time complexity required for one time step is  O(U)  and the space complexity is  O(U^{2})  where  U  is the length of the keyword.
Since the length of the keyword is much smaller than the length of audio input sequences, the algorithm is much more efficient than the non-streaming algorithms.






3.3 Training Strategy



Without the need of a pre-trained aligner,
we train the model end-to-end from scratch to ensure the acoustic encoder learns both the CTC alignment and the AE at the same time. During training however, the entire audio input sequence of finite length is provided at once unlike the inference time. We skip storing the AE for the storation itself will consume  O(TU^{2})  memory space, and only save the CTC scores and the transition timings of the final state for every time step in the training sample. After the alignment is finished, we choose the aligned keyword path at  t_{optimal}  with the highest CTC score among all the frames. The token-level AE for each non-blank token  y_{u}  is obtained by pooling the frame-level AE between the transition timings stored in the state  t_{y_{u}}=t^{L,t_{optimal}}_{y_{u}} :







	
 \mathbf{h}^{\mathrm{tokenAE}}_{y_{u}}=\dfrac{\sum_{f=t_{y_{u}}}^{t_{y_{u+1}}-1}\mathbf{h}^{\mathrm{frameAE}}_{f}}{t_{y_{u+1}}-t_{y_{u}}}. 	
	
(8)	


The objective function is defined as a combination of the  L_{\textrm{CTC}}  in Eq. (3) and the  \mathcal{L}_{\textrm{multi-view}}  in Eq. (4), which measures the difference between the aligned AE and the TE:




	
 L=L_{\textrm{CTC}}+L_{\textrm{multi-view}}(\mathbf{h}^{tokenAE}_{y_{1:U}},\mathbf{h}^{tokenTE}_{y_{1:U}}). 	
	
(9)	





In this work, we use character as the base tokens. For the Libriphrase [7] dataset, we also try to combine the embedding vectors of multiple characters to form higher level embedding: word and phrase levels. For word level, the frame-level AE and the token-level TE are further accumulated until the space character is encountered. Whereas for phrase level, the embedding vectors of the entire keyword are all pooled to make one keyword embedding vector.






3.4 Inference



Notably, there is no need to re-visit the results from previous time steps, for they are preserved in the final state via dynamic programming. Every time step, all we n
  - rev_ev_9fe6640cc7971310cd22a7cf · wrk_d857f44d399c622b623bb3e6 · parsed_d7601c7ef2f4f58d2f338417 [16000, 24000): eed is to retrieve the AE from last state of the updated graph and calculate the cosine similarities between the AE and TE of the target keyword:







	
 \begin{split}z_{\textrm{CTC}}&=z^{l,t}_{\textrm{CTC}},\\
z_{\textrm{embed}}&=\dfrac{1}{U}\sum_{u=1}^{U}cos(\mathbf{h}^{tokenAE}_{y_{u}},\mathbf{h}^{tokenTE}_{y_{u}}).\\
\end{split} 	
	
(10)	





The final score can then be derived by linearly integrating the two scores:




	
 z=z_{\textrm{CTC}}+\lambda z_{\textrm{embed}}, 	
	
(11)	


where  \lambda  is a hyper-parameter that needs to be tuned on a development set.








4 Experiment Result



We trained our CTCAT keyword detector with an acoustic encoder with only 155K parameters. The detailed structure can be found in Fig. 1, where 12 Convolutional blocks were stacked whose kernel size for the depthwise convolution and the feature map number for the pointwise convolution being 12 and 96.
All the projection blocks consisted of one dense layer followed by a batch normalization layer [20]. For the text encoder, the input tokens were turned into 256-dimension vectors by a trainable look-up table and then fed into two BLSTM layers with hidden size of 256. We used 28 tokens (English alphabets, space, apostrophe) to train the text encoder, and added two more tokens for padding and blank to train the CTC aligner. 80-channel filterbanks were extracted from the input audio stream with a window of 25ms and a stride of 10ms.
For the multi-view loss in Eq. (4), we set  \alpha=2 ,  \beta=50 , and  \lambda=0.1 .
Our mini-batches contained 1024 keywords, each of which was comprised with two examples as the positive pair, and the examples for all other keywords acted as the negative example. Adam optimizer [21] and cosine decay [22] are used until 100 epochs was reached for the Libriphrase training set. It took us two days to train the models on two A100 GPUs [23].




Table 1: EER (%) and AUC (%) on the Libriphrase evaluation set. CTC is trained only with the CTC loss. The aligned embedding vectors are trained in three different levels: character, word, and phrase level. ‘#Params’ denotes the (estimated) number of parameters of models used for inference.



Method	
#Params	
EER (%)	
AUC (%)	


 \mathbf{LP_{E}} 	
 \mathbf{LP_{H}} 	
 \mathbf{LP_{E}} 	
 \mathbf{LP_{H}} 	




Attention [7]	
 \sim 420K	
8.24	
32.90	
96.70	
73.58	


DSP [9]	
3.7M	
7.36	
23.36	
97.83	
84.21	


CTC	
147K	
9.11	
32.37	
96.76	
73.95	


+character	
155K	
8.65	
32.76	
96.99	
73.53	


+word	
155K	
7.05	
31.62	
97.97	
75.12	


+phrase	
155K	
6.06	
29.63	
98.32	
77.10	





The Libriphrase [7] dataset was chosen for evaluation for a fair comparison with other methods. Our system was trained from scratch with the training set from Libriphrase which was generated from train-clean-100 and train-clean-360 with phrases with 1 to 4 words.
To make our model more robust, we convolved the clean speech signals with synthetic room impulse responses (RIRs) from the OpenSLR dataset [24] and added the MUSAN noise dataset [25] at randomly selected signal-to-noise ratios (SNRs) between -3 and 25 dB.
The evaluation set was generated from train-others-500 and the negative examples are divided into two sets, easy ( \mathbf{LP_{E}} ) and hard ( \mathbf{LP_{H}} ), based on Levenstein distances. [26] We used the same evaluation dataset which contains 4391, 2605, 467, and 56 episodes for anchor phrases of each length. Each episode contains 3 positive and 3 negative pairs. The text of the anchors were used for text enrollment and the audio of the comparison examples are used for the evaluation of the keyword detection task.
The  \lambda  in Eq. 11 was decided from 100k example that we randomly held out from the training set. The final results were shown with  \lambda=6 .




We compared our system with the non-streaming open-vocabulary keyword spotting systems which used the cross-attention [7] and a dynamic programming based algorithm called Dynamic Sequence Partitioning (DSP) [9] to align the input audio sequence and the target text. Using the combined scores of CTC and embedding, our system outperformed the non-streaming solutions on  \mathbf{LP_{E}}  set, and showed competitive results on  \mathbf{LP_{H}}  set. This is a very encouraging result considering the extremely small acoustic encoder with 155K parameters and 6.91M FLOPs per time step and the highly efficient inference algorithm with time complexity  O(U) . The detailed result is shown in Table 1.




Four models: trained with only CTC loss, adding joint embedding learnings for token (character), word and phrase levels are all trained from scratch individually. From the experiment results in Table 1, we can confirm that using the embedding score on top of the CTC score enhances the performance by utilizing the global context over the entire keyword. Moreover,
a slight performance drop on  \mathbf{LP_{H}}  was noticed when character-level embedding score was adopted whereas using higher level abstraction resulted in huge performance gain. This indicates that considering more global context help segregate the embedding vectors in the latent space better. Table 2 shows the average number of frame-level AE accumulated to form a single AE in Libriphrase evaluation set.




Table 2: The average number of frame-level acoustic embedding (AE) accumulated to form a single higher level AE.



	
character	
word	
phrase	


average length	
5.6	
31.7	
49.2	





We also visualized the correlations between the embedding vectors and the CTC alignments at the same time to confirm the benefit of our joint training strategy in Fig 3. We chose the model trained with the word-level embedding to see both the correlations between the frame-level AE within the same word and between different words. Higher correlations were found within the aligned paths which indicates that the CTC score and the embedding score can work coherently without interfering with each other.






 Refer to caption 
(a) Audio-text embedding


 Refer to caption 
(b) Acoustic embedding



Figure 3: The correlation map between the audio-text embedding of the positive examples for the target keyword “said the king”. The blue lines denote the aligned result from CTC for the audio sections of  \langle silence\rangle,``said",``the",``king",\langle silence\rangle 




5 Conclusion



We have introduced a novel CTC-aligned Audio-Text (CTCAT) keyword detector to obtain the joint audio-text embedding in streaming KWS.
We achieved dynamic aligning between the target keyword text and the input audio sequence using CTC, and used the acoustic embedding along the paths to obtain the embedding similarities. Experiments on the LibriPhrase dataset showed that our method shows competitive performance compared to non-streaming methods with much smaller model size and time consumption.






References



      
[1]

R. Rose and D. Paul, “A hidden markov model based keyword recognition system,” in Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 1990, pp. 129–132.



      
[2]

T. N. Sainath and C. Parada, “Convolutional neural networks for small-footprint keyword spotting,” in Proc. Interspeech, 2015, pp. 1478–1482.



      
[3]

G. Chen, C. Parada, and G. Heigold, “Small-footprint keyword spotting using deep neural networks,” in Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 2014.



      
[4]

J. Huang, W. Gharbieh, H. S. Shim, and E. Kim, “Query-by-example keyword spotting system using multi-head attention and soft-triple loss,” in Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 2021, pp. 6858–6862.



      
[5]

G. Chen, C. Parada, and T. N. Sainath, “Query-by-example keyword spotting using long short-term memory networks,” in Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 2015, pp. 5236–5240.



      
[6]

L. Lugosch, S. Myer, and V. S. Tomar, “DO
  - rev_ev_00eb36a6aeb928a45d1c81fd · wrk_32db9a930a60508c0fedd114 · parsed_bb4e42be0d1c24d6eb491370 [0, 8000): 
Learning Audio-Text Agreement for Open-vocabulary Keyword Spotting



Hyeon-Kyeong Shin

  
Hyewon Han

  
Doyeon Kim

  
Soo-Whan Chung

  
Hong-Goo Kang



Abstract

    
In this paper, we propose a novel end-to-end user-defined keyword spotting method that utilizes linguistically corresponding patterns between speech and text sequences.
Unlike previous approaches requiring speech keyword enrollment, our method compares input queries with an enrolled text keyword sequence.
To place the audio and text representations within a common latent space, we adopt an attention-based cross-modal matching approach that is trained in an end-to-end manner with monotonic matching loss and keyword classification loss.
We also utilize a de-noising loss for the acoustic embedding network to improve robustness in noisy environments.
Additionally, we introduce the LibriPhrase dataset, a new short-phrase dataset based on LibriSpeech for efficiently training keyword spotting models.
Our proposed method achieves competitive results on various evaluation sets compared to other single-modal and cross-modal baselines.

  

††address: 
1Naver Corporation, South Korea

2Dept. of Electrical and Electronic Engineering, Yonsei University, South Korea
††email: hkshin@dsp.yonsei.ac.kr

Index Terms: user-defined keyword spotting, open-vocabulary, audio-text correspondence detection




1 Introduction



Keyword spotting (KWS) is the task of identifying enrolled keywords within spoken utterances.
It is highly challenging because it involves not only detecting keywords accurately, but also rejecting other words reliably.
KWS systems have significantly improved due to the advent of deep learning algorithms, which have demonstrated superior performance in speech analysis and detection.
There are two major approaches toward deep learning-based KWS: one is a keyword-filler strategy that detects phonetic sequences on input streams [1, 2, 3], and the other is a query-by-example (QbyE) method [4, 5, 6] that matches input queries to enrolled examples.




With increasing demand of user-friendly services in smart speakers and assistants, it has become more important to use user-defined keywords for KWS.
However, detecting user-defined keywords is a more challenging task because it involves dealing with arbitrary phrases which may not have been included in their training data.
Most of user-defined keyword spotting (UDKWS) methods are designed with QbyE approaches, where the methods detect similarities between a given audio query and pre-enrolled audio examples [4, 5, 6].
However, since QbyE approaches require voice keyword enrollment, their performance highly depends on the consistency of the audio recording session.
In general, it is not easy to maintain this consistency, so it is difficult to generalize QbyE approaches for a wide variety of users and environments.
For example, each user has different vocal characteristics.
And they may enroll the keyword in various recording environments, where input speech can easily be distorted by environmental conditions and background noise.




To address this problem, we introduce the idea of cross-modal approaches with text keyword enrollment instead of speech signals.
We propose an end-to-end UDKWS strategy that utilizes matching criteria between text embeddings and audio embedding queries.
The text modality has only linguistic representations, regardless of users’ voices or recording environments.
Therefore, this cross-modal approach can achieve compliant performance results without keyword enrollment issues.
We build a cross-modal correspondence detector (CMCD), using several sub-modules.
We design two-stream networks to reliably embed linguistic representations of speech and text sequences within a common latent space.
Since the audio-text joint latent space places linguistically similar embeddings close to each other [7, 8], it is possible to distinguish keywords from other speech inputs.
Based on these representations, our proposed method decides whether the input speech contains a keyword or not, by using a cross-attention mechanism [9, 10, 11].




We additionally propose a monotonic matching loss and a de-noising loss to serve as training criteria for our approach.
The monotonic matching loss enforces correspondence between modalities on the affinity matrix to build robust embeddings, and the de-noising loss helps induce consistent audio representations even if there is noise within the input speech.
We also replace the commonly used binary classification loss with focal loss [12] for more effective learning in imbalanced training sets.
Finally, we introduce the LibriPhrase dataset, which contains short phrases (at most 4 words) from the LibriSpeech dataset [13].
Since keywords tend to be composed of relatively short sequences of words, LibriPhrase provides more efficient training compared to using a long speech corpus on the open-vocabulary keyword spotting and keyphrase detection tasks.



 Refer to caption 
Figure 1: Overall architecture of the proposed model, CMCD. Red arrows indicate each training loss.




2 User-defined Keyword Spotting



In this section, we explain several baseline models that use single-modal or cross-modal approaches for user-defined keyword spotting (UDKWS).
Most previous works for UDKWS utilize query-by-example (QbyE) methods, which use only audio signals as an input.
QbyE methods enroll reference keyword speech and compare it with new input speech queries.
For example, variable-length audio signals with a fixed-length embedding using an LSTM network is represented in [4].
There have been other similar KWS methods using QbyE approaches [6], but their performance degrades for short phrases or non-word inputs due to their word-level training criteria.
In [14], connectionist temporal classification (CTC) loss, widely used in speech recognition, has been used to overcome the open-vocabulary problem.
An acoustic network trained with the CTC criterion first estimates phonetic sequences, after which a detector determines whether the input speech contains a keyword or not.




Some studies have explored the feasibility of cross-modal approaches that use not only spoken keywords, but also corresponding information from other modalities, e.g., video and text.
In [7], an audio-text keyword spotting approach is proposed by computing both audio and phonetic embeddings independently, then mapping them to word-level representations with triplet loss to extract linguistic information and place them in the same latent space.
Also, [11] showed that the word-level embeddings extracted from the enrolled text query are used to compute the probability by multiplying with the frame-wise audio embedding.




Our approach is different from the aforementioned methods because we consider the similarity of the entire text and audio sequences instead of handling word-level embeddings explicitly.
In [10], an audio-visual keyword spotting approach is proposed, where an audio-text model and a visual-text model are pre-trained and then combined into an integrated audio-visual system during the fine-tuning step.
The audio-visual model computes a similarity map between video and audio embeddings and utilizes the similarity map for the keyword detector.
This approach is similar to ours in the sense that it computes similarity map patterns and utilizes these patterns in the keyword recognition stage.
However, this method is difficult to be used in embedded systems due to the large model size.






3 Proposed Method



In this section, we describe our proposed model, a cross-modal correspondence detector (CMCD).
CMCD consists of three sub-blocks: audio and text encoders, a pattern extraction module, and a pattern discriminator.
The overall architecture is illustrated in Figure 1.




3.1 Architecture



Audio/Text encoders.
Encoders embed audio and text inputs within a joint latent space.
The audio encoder consists of two 1-D convolution layers 
  - rev_ev_b3f9f9e4b629f6ac6911e1f1 · wrk_32db9a930a60508c0fedd114 · parsed_bb4e42be0d1c24d6eb491370 [8000, 16000): with a kernel size of 5 and two gated recurrent units (GRUs).
The input for the audio encoder is 40-dimensional mel-filterbank coefficients, extracted every 10ms with a 25ms frame length.
For computational efficiency, the first convolutional layer reduces the number of frames by skipping consecutive frames with stride 2.
The text encoder consists of a pre-trained grapheme-to-phoneme (G2P) model [15] followed by a fully-connected layer.
It looks up the CMU pronouncing dictionary to cover a large number of English vocabulary words.
In the case of out-of-vocabulary (OOV) words, it estimates the phoneme sequences using a neural network.
We denote audio and text embeddings by  \mathbf{E}_{a}\in\mathbb{R}^{T_{a}\times m}  and  \mathbf{E}_{t}\in\mathbb{R}^{T_{t}\times m} , respectively, where  T_{a} ,  T_{t}  and  m  are the lengths of audio and text embeddings, and the output embedding dimension which is set to 128 in this work.




Pattern extractor.
Motivated by [9], the pattern extractor is based on a cross attention mechanism [10, 11] between acoustic and phonetic representations to obtain temporal correlation patterns.
The acoustic embedding  \mathbf{E}_{a}  is fed into the network as a key  K  and a value  V , and the text embedding  \mathbf{E}_{t}  is used as a query  Q  for the cross attention:




	
 Attn=softmax\bigg(\frac{QK^{\mathsf{T}}}{\sqrt{d_{k}}}\bigg)\times V=A(Q,K)\times V.\vskip-3.0pt 	
	
(1)	


In Equation (1), the affinity matrix  A  represents the temporal correlation between the audio and text embeddings.
If the  Q  and  K  represent the same linguistic content, the  A  displays a monotonic pattern; if they represent different content,  A  displays an obscure pattern.
The output of the pattern extractor is the attention matrix  Attn , which contains information about the audio and text agreement.




Pattern discriminator.
The pattern discriminator decides whether audio and text inputs have the same keyword (positive) or not (negative).
A single GRU layer with  m  dimension takes the attention matrix as an input, and the output of the last frame is fed into a fully-connected layer with a sigmoid function.







 Refer to caption 

(a)





 Refer to caption 

(b)





 Refer to caption 

(c)





 Refer to caption 

(d)





Figure 2: Examples of the targets in the monotonic matching loss when audio keyword is ”Hello world”; i) Positive case: (a) Full matching; ii) Negative case: (b) Non-matching, (c) Partial matching (front), (d) Partial matching (back)




3.2 Training criterion



Our training objective consists of de-noising loss ( \mathcal{L}_{DN} ), monotonic matching loss ( \mathcal{L}_{MM} ), and detection loss ( \mathcal{L}_{D} ):




	
 \mathcal{L}_{total}=\lambda_{1}\mathcal{L}_{DN}+\lambda_{2}\mathcal{L}_{MM}+\mathcal{L}_{D},\vskip-2.0pt 	
	
(2)	


where  \mathbf{\lambda_{1}}  and  \mathbf{\lambda_{2}}  are weighting factors which are set to 0.5, 0.3 in this work.




De-noising loss.
Motivated by [16, 17], we use a de-noising loss to obtain robust performance even for noisy speech queries.
By constructing the acoustic encoder as a Siamese network, we minimize the mean square error (MSE) between clean and noisy embeddings as follows:




	
 \mathcal{L}_{DN}=||E_{A}^{clean}-E_{A}^{noisy}||^{2},\vskip-2.0pt 	
	
(3)	


where  E_{A}^{clean}  and  E_{A}^{noisy}  are the acoustic embeddings of clean and noisy speech, respectively.




Monotonic matching loss.
As noted above, the affinity matrix  A  in the pattern extractor represents the correspondence between audio and text inputs.
We utilize a monotonic matching loss (MML) to strengthen the patterns depicted in  A  by increasing its similarity with manually built patterns.
As illustrated in Figure 2, we provide three different target affinity patterns  M_{i}  depending on the different cases, and minimize the distance between the affinity matrix and a given target pattern during training as shown below:




	
 \mathcal{L}_{MM}=||A-M_{i}||^{2},\quad where\;i\in\{f,n,pf\},\vskip-2.0pt 	
	
(4)	





	
 M_{f}=\frac{\exp\{-(t_{a}/T_{a}-t_{t}/T_{t})^{2})/2g^{2}\}}{\sum},\vskip-2.0pt 	
	
(5)	





	
 M_{n}=\frac{|X|}{\sum},\quad where\;X\sim N(\mu,\sigma^{2}),\vskip-2.0pt 	
	
(6)	





	
 M_{pf}=\cases{M}_{f},&t_{t}\leq K\\
M_{n},t_{t}>K,\vskip-2.0pt 	
	
(7)	


where  T_{a} ,  T_{t}  are the lengths of audio and text embeddings, and  g  is set to 0.2.  K  is a boundary of matching text.
 X  is the normal distributed random noise.
 M_{i}  is normalized into summation  \Sigma , to be matched with the range of affinity matrices.




The full matching case corresponds to when the input audio and text represent the same keyword; i.e. when there is a strong correspondence between the audio and text embeddings.
Here, the pattern on the affinity matrix displays large matching values on the diagonal.
Inspired by [18], we provide an explicit guidance using a Gaussian diagonal pattern  M_{f}  (Equation (5) and Figure 2(a)).
The non-matching case corresponds to when the audio and text represent different keywords;
the target pattern is a scattered matrix using normalized random noise  M_{n}  (Equation (6) and Figure 2(b)).
We also train the affinity matrix on cases where the text is partially matched, the partial matching case.
The target matrix  M_{pf}  consists of both monotonic and random noise components if the front parts of the sequences match (Figure 2(c)).
If only the rear parts match, we consider it as the non-matching case  M_{n}  (Figure 2(d)), because it should be not recognized anymore if the front part is wrong even if the rear part is matched in the keyword spotting.




Detection loss.
The detection loss  \mathcal{L}_{D}  aims to teach the model to detect keywords based on the cross-attention matrix.
Binary cross-entropy (BCE) loss is commonly used for this objective.
We use BCE loss in the early stages of training, and replace it with focal loss [12] in later stages.
Focal loss shows impressive results when the training data are not well structured (e.g. imbalanced dataset [12] or miscalibration [19]).
Since we train our network using a general corpus and the number of positive pairs is much smaller than the number of negative pairs, we find that it is advantageous to use the focal loss for training efficiency.








4 Experiments



4.1 Experimental settings



Table 1: Examples of LibriPhrase


Anchor	
Easy negatives	
Hard negatives	


friend	
guard	
frind	


comfort	
rend	


superior	
trend	


the river	
every morning	
the giver	


town with	
the liver	


not occurred	
the rigor	


i mean to	
and be made	
i seen to	


be a banner	
i mean you	


no less than	
we mean to	




Datasets.
For training and evaluation, we built a new phrase-unit corpus from the LibriSpeech dataset [13].
We call it as LibriPhrase 11
              1
              
              
              
            https://github.com/gusrud1103/LibriPhrase.git, and its creation process is motivated by the data processing in [5].
The training set of LibriPhrase is generated from the train-clean-100 and train-clean-360 datasets of LibriSpeech.
LibriSpeech does not provide alignment annotations for audio and text pairs, so we use the Montreal Forced Aligner [20] to determine word-level time stamps in the audio. Then, we split full-length utterances into shorter phrases between 1 to 4 words long.
The training set contains 200k phrases of each length, for a total of 800k phrases.




For environmental robustness, we add babble noises of the MS-SNSD dataset [21] to audio samples in LibriPhrase during the training, where the SNR is randomly set between 5 to 15dB.
For the evaluation, we generate 4,391 / 2,605 / 467 / 56 episodes of each length consisting of positive and negative audio phrases for enrolled keywords (anchor) using the train-others-500 subset.
Each episode contains 3 positive and 3 negative audio-text pairs.
There are two types of negative sets: easy negatives ( \mathbf{LP_{E}} ) and hard negatives
  - rev_ev_531c102d43bff9322299cda0 · wrk_32db9a930a60508c0fedd114 · parsed_bb4e42be0d1c24d6eb491370 [16000, 24000):  ( \mathbf{LP_{H}} ).
We compute the Levenshtein distances [22] between the anchors and negatives to determine whether a negative sample is easy or hard. Table 1 shows examples of easy and hard negatives in LibriPhrase.




In the evaluation phase, we use two more datasets, as well as LibriPhrase.
From the Google Speech Commands V1 dataset ( \mathbf{G} ) [23], we choose 10 different short words, following the evaluation data setup in [24].
The Qualcomm Keyword Speech dataset ( \mathbf{Q} ) [25] consists of the following 4 commands: ‘Hey android’, ‘Hey snapdragon’, ‘Hi galaxy’, and ‘Hi lumina’.




Table 2: Experimental results of UDKWS methods in various datasets. G: Google Commands V1, Q: Qualcomm Keyword Speech dataset, LP {}_{\textbf{E}} : LibriPhrase-Easy, LP {}_{\textbf{H}} : LibriPhrase-Hard. (I): single-modal approach, (II): cross-modal approach




Method
	
EER (%)	
AUC (%)	


	


G
	


Q
	


LPE
	


LPH
	


G
	


Q
	


LPE
	


LPH
	




(I) CTC [5]
	


31.65
	


18.23
	


14.67
	


35.22
	


66.36
	


89.69
	


92.29
	


69.58
	




(I) Attention [6]
	


14.75
	


49.13
	


28.74
	


41.95
	


92.09
	


50.13
	


78.74
	


62.65
	




(II) Triplet [7]
	


35.60
	


38.72
	


32.75
	


44.36
	


71.48
	


66.44
	


63.53
	


54.88
	




(II) Proposed
	


27.25
	


12.15
	


8.42
	


32.90
	


81.06
	


94.51
	


96.70
	


73.58
	




Table 3: EER(%) results for the ablation study


 \mathcal{L}_{D} 	
 \mathcal{L}_{DN} 	
 \mathcal{L}_{MM} 	
G	
Q	
LPE	
LPH	


\checkmark	
-	
-	
27.75	
13.54	
8.20	
33.80	


\checkmark	
\checkmark	
-	
27.65	
13.02	
8.37	
32.63	


\checkmark	
\checkmark	
\checkmark	
27.25	
12.15	
8.42	
32.90	







 Refer to caption 

(a)

 Refer to caption 

(c)





 Refer to caption 

(b)

 Refer to caption 

(d)





Figure 3: DET curves for (a) Google speech commands V1, (b) Qualcomm, (c) LibriPhrase-easy set, (d) LibriPhrase-hard set





Text: ”i mean to”

 Refer to caption 

(a) full matching





”be a banner”

 Refer to caption 

(b) non-matching





”i mean you”

 Refer to caption 

(c) partial (front)





”we mean to”

 Refer to caption 

(d) partial (back)





Figure 4: Qualitative results of ablation study. Visualization of affinity matrices (x-axis: phoneme sequence, y-axis: acoustic frames) for different text keywords when given audio keyword is ”i mean to”. 1st row:  \mathcal{L}_{D} , 2nd row:  \mathcal{L}_{D}+\mathcal{L}_{DN}+\mathcal{L}_{MM} .




1234 0.5  0.6  0.7  0.8  0.9  1 # of words in a phraseAUC score



1234 0  10  20  30  40  50 # of words in a phraseEER (%)





CTCAttentionTripletProposed



Figure 5: Evaluation results according to the number of words in a LibriPhrase evaluation set. Left: Area under the ROC curve (AUC), Right: Equal-error-rate (EER)




4.2 Experimental results



We compare performances with conventional approaches trained on the same corpus. We also analyze the impact of each training objective by an ablation study under the same settings.




Comparison with baselines.
All the conventional methods [5, 6, 7] are re-implemented for the comparison with the proposed model.
Unlike the end-to-end proposed method, they require the enrollment process with the user-defined keyword using 3 audio utterances in the inference stage.
We summarize the results in terms of equal-error-rate (EER), area under the ROC curve (AUC), and detection-error-tradeoff (DET) curve in Table 2 and Figure 3, respectively.




Our proposed model outperforms the conventional methods in the  \mathbf{LP_{H}}  and Q dataset.
These datasets have negative phrases that include phonetically similar words to the enrolled keywords.
It is difficult to estimate the phonetic information from the Q dataset because it includes the proper noun at the end of the phrase, e.g., ‘snapdragon’ and ‘lumina’, but our method still outperforms the conventional methods.
On the other hand, the attention-based QbyE method shows powerful performance on G dataset, which consists of frequently used words such as ‘on’,‘off’,‘one’ and ‘two’ as keywords.
This method has an advantage when the keyword is included in the training set due to its similarity scoring measurement mechanism.
However, when the keyword is not familiar as in Q and LibriPhrase, it shows degraded performances.
Consequently, our proposed method shows slightly degraded performance compared to the attention-based QbyE method [6] that is able to learn the characteristics of the keywords from a classifier in the training stage.
However, except for the G dataset, our proposed method outperforms the baselines on all the datasets in terms of AUC score and EER.




Ablation study.
We analyze the effectiveness of each training loss described in Section 3.2.
Table 3 summarizes the EER results for all the evaluation datasets.
Compared to the results only using detection loss,  \mathcal{L}_{D} , de-noising loss  \mathcal{L}_{DN}  improves the overall performance for the G dataset which has environmental distortions.
However, it has negative impact to the  \mathbf{LP_{E}}  dataset that consists of relatively clean audio data.
In addition, the monotonic matching loss,  \mathcal{L}_{MM} , improves overall performance to most of the datasets.
In Figure 4, we visualize the affinity matrix to show the impact of monotonic matching loss to various types of matching cases.
It is clear that the monotonic matching loss helps build more coherent patterns in matching areas, but scattered patterns in non-matching areas.




Analysis on the length of keywords.
Figure 5 depicts the detection performance graphs on the LibriPhrase evaluation dataset.
It shows the change in performance according to the number of words included in a keyword phrase.
Our proposed method shows robust detection performance regardless of the length of keywords.
It shows the best scores on most of subsets, while other methods are more vulnerable on shorter keywords.
Especially, the performance of attention-based QbyE method [6] significantly degrades when there is a single word in the keyword.








5 Conclusion



In this work, we proposed a cross-modal correspondence detector (CMCD), an end-to-end user-defined keyword spotting (UDKWS) system using an agreement between audio and text keyword.
CMCD uses a cross attention mechanism to generate and discriminate meaningful patterns between audio and text embeddings.
We introduced various training strategies for the effective learning, especially using monotonic matching loss.
We also presented LibriPhrase, a new short-phrase dataset for training the KWS systems in real-world settings.
Experiments showed that CMCD outperformed or showed competitive performance compared to the conventional methods on various datasets.




Acknowledgements.
This research was sponsored by Naver Corporation.








References



      
[1]

G. Chen, C. Parada, and G. Heigold, “Small-footprint keyword spotting using
deep neural networks,” in Proceedings of the IEEE International
Conference on Acoustics, Speech, and Signal Processing, 2014.



      
[2]

T. N. Sainath and C. Parada, “Convolutional neural networks for
small-footprint keyword spotting,” in INTERSPEECH, 2015.



      
[3]

X. Chen, S. Yin, D. Song, P. Ouyang, L. Liu, and S. Wei, “Small-footprint
keyword spotting with graph convolutional network,” in IEEE Automatic
Speech Recognition and Understanding Workshop, 2019.



      
[4]

G. Chen, C. Parada, and T. N. Sainath, “Query-by-example keyword spotting
using long short-term memory networks,” in Proceedings of the IEEE
International Conference on Acoustics, Speech, and Signal Processing, 2015.



      
[5]

L. Lugosch, S. Myer, and V. S. Tomar, “Donut: Ctc-based query-by-example
keyword spotting,” in NeurIPS Workshop on Interpretability and
Robustness in Audio, Speech, and Language, 2018.



      
[6]

J. Huang, W. Gharbieh, H. S. Shim, and E. Kim, “Query-by-example keyword
spotting system using multi-head attention and softtriple loss,” in
Proceedings of the IEEE International Con
  - rev_ev_d1def72337214035fae417ab · wrk_736a0fac17be57e56bcef5c0 · abs_16b2a948b353b6db02285a34 [0, 1083): How to discover and evaluate the true strength of models quickly and accurately is one of the key challenges in Neural Architecture Search (NAS). To cope with this problem, we propose an Architecture-Driven Weight Prediction (ADWP) approach for neural architecture search (NAS). In our approach, we first design an architecture-intensive search space and then train a HyperNetwork by inputting stochastic encoding architecture parameters. In the trained HyperNetwork, weights of convolution kernels can be well predicted for neural architectures in the search space. Consequently, the target architectures can be evaluated efficiently without any finetuning, thus enabling us to search fortheoptimalarchitectureinthespaceofgeneralnetworks (macro-search). Through real experiments, we evaluate the performance of the models discovered by the proposed AD-WPNAS and results show that one search procedure can be completed in 4.0 GPU hours on CIFAR-10. Moreover, the discovered model obtains a test error of 2.41% with only 1.52M parameters which is superior to the best existing models.

### NP-2 · 比较证据不足，尚不能作出新颖性判断

提出针对部分关键词有专用训练数据时的微调方法，使模型在接近标准语音命令神经网络性能的同时，仍能检测新的词汇外关键词。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有卡片没有确认目标方法的关键组合。相关文献分别涉及说话人适配、零样本新关键词检测，以及通过追加原型分类参数学习关键词类别；这些已有判断均未确认在部分关键词具有专用训练数据时对模型进行微调，并在该微调后保留检测新关键词的能力。尤其是，零样本检测或增量学习不能直接等同于目标所述的微调后泛化。由于关键特征及其组合尚未核实，现有证据不足以作出新颖性裁定；材料未提及也不构成已证实差异。  
**置信度：** 0.94  
**报告摘要：** 已有研究分别涉及少样本条件下的说话人特征适配、无需关键词专用训练数据的零样本检测，以及通过追加类别参数进行关键词持续学习。这些工作与本查新点在模型适配或新关键词识别方面存在关联，但现有材料未确认它们同时采用“部分关键词具有专用训练数据时微调模型”并“微调后仍能检测新词汇外关键词”的方法。零样本检测和增量类别学习不能直接等同于该特征组合；目前证据不足以判断该查新点的新颖性。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_e56829363925c5a1f13dcbc2：已读材料说明该文提出端侧关键词识别的说话人适配：冻结骨干网络和全连接分类层，仅更新用户嵌入，并报告在样本或类别受限时的识别表现。材料可用于比较其适配对象、更新机制及有限类别条件下的效果；但其适配针对说话人语音特征，而非明确针对部分关键词的专用训练数据。已读内容将任务界定为封闭词汇关键词识别，未说明适配后可检测新的词汇外关键词。
F1：原文说明在线适配时冻结骨干网络和全连接层、仅更新用户嵌入，并在仅有部分类别及少量样本时评估效果；这确认了受限类别条件下的适配机制，但更新对象是说话人特征嵌入，未确认以部分关键词的专用训练数据对模型进行微调。
F2：已读材料将关键词识别描述为封闭词汇任务，并报告说话人适配及部分类别学习的结果；这些内容没有说明适配后能够检测新的词汇外关键词，因此不足以判断是否保留该能力，也不能据此认定其不具备该能力。 (cards: card_026e7a556b404ceded31a0a6)
  - wrk_4566f46cd35f6208f700a798：已读摘要及正文材料说明该文提出并训练零样本用户自定义关键词检测模型，包含音频与文本编码、模式提取及音素级检测损失，并报告其在未纳入训练的关键词数据集上的评估表现。这些材料可用于比较其零样本检测机制及实验设置；但未确认其在部分关键词有专用训练数据时对模型进行微调，也未说明微调后是否保留对新关键词的检测能力。
F1：正文将该文方法描述为零样本用户自定义关键词检测，并说明训练准则及模型组件；这些内容未确认在部分关键词有专用数据时进行微调的机制或条件，因此不足以判断该特征。
F2：正文报告模型可检测未纳入训练的关键词，并比较零样本模型与常规全样本模型；但没有说明模型经过针对部分关键词的微调，也未确认这种微调后仍能检测新关键词，故不足以判断该特征。 (cards: card_b1feb95628d4c2b4818234e2)
  - wrk_8e48815d937088bdc8caa11b：已读材料可用于有限比较：该文介绍 ECL 的少样本与持续学习机制，并具体说明关键词 FSCIL 中通过为新类别追加原型分类参数、保留既有参数来累积类别知识；实验材料也确认其在关键词数据集上学习额外类别。已读内容未确认针对部分关键词专用训练数据进行模型微调，也未说明微调后对新词汇外关键词的检测能力；因此这些特征仍不能据此判断。
F1：已读正文说明其持续学习沿用原型网络，并在新类别到来时追加该类的分类参数、保持既有参数不变；这确认的是增量类别参数更新，而非针对部分关键词专用训练数据对模型进行微调，故该特征的微调机制无法确认。
F2：已读材料确认关键词 FSCIL 设置中模型逐步学习额外关键词类别，并以保留既有类别知识为目标；但没有说明经过微调后仍能检测新的词汇外关键词，也未确认此处的类别增量学习等同于该能力，因此不足以判断。 (cards: card_93f429696c258e70f00420ff)

**原文核验证据：**
  - rev_ev_06102730b6f5ceee6cefca34 · wrk_e56829363925c5a1f13dcbc2 · parsed_0727a516cf3e41c25f20a32b [0, 8000): 
Boosting keyword spotting through on-device learnable 

user speech characteristics



Cristian Cioflan

Affiliation: Integrated Systems Laboratory (IIS), 

ETH Zurich

email: cioflanc@iis.ee.ethz.ch

, 
Lukas Cavigelli

Affiliation: Zurich Research Center, 

Huawei Technologies

email: lukas.cavigelli@huawei.com

 and 
Luca Benini

Affiliation: IIS, ETH Zurich

Affiliation: DEI, University of Bologna

email: lbenini@iis.ee.ethz.ch


2024


Abstract.

    
Keyword spotting systems for always-on TinyML-constrained applications require on-site tuning to boost the accuracy of offline trained classifiers when deployed in unseen inference conditions. Adapting to the speech peculiarities of target users requires many in-domain samples, often unavailable in real-world scenarios. Furthermore, current on-device learning techniques rely on computationally intensive and memory-hungry backbone update schemes, unfit for always-on, battery-powered devices. In this work, we propose a novel on-device learning architecture, composed of a pretrained backbone and a user-aware embedding learning the user’s speech characteristics. The so-generated features are fused and used to classify the input utterance. For domain shifts generated by unseen speakers, we measure error rate reductions of up to 19% from 30.1% to 24.3% based on the 35-class problem of the Google Speech Commands dataset, through the inexpensive update of the user projections. We moreover demonstrate the few-shot learning capabilities of our proposed architecture in sample- and class-scarce learning conditions. With  23.7\text{\,}\mathrm{k}  and 1 MFLOP per epoch required for on-device training, our system is feasible for TinyML applications aimed at battery-powered microcontrollers.

  



Keywords: 
Keyword Spotting, Embeddings, User Features, On-Device Learning



1. Introduction



In the last years, the traditional Machine Learning (ML) paradigm "train-once-deploy-everywhere" started to be challenged (Lin et al., 2022; Cioflan et al., 2022), as intelligent systems ought to expand their knowledge domain when exposed to novel, dynamic environments.
Perturbation sources for audio systems are background noises, reverberation, or echo (Indenbom et al., 2023), but also include inconspicuous speech characteristics.
Vocal features (e.g., pitch, intonation) (Guyer et al., 2021) or speech disorders (e.g., stuttering) are intrinsic differences between speakers.
Biases in dataset acquisition, such as gender (Mazumder et al., 2021) or accent (Warden, 2018), may also reflect in the accuracy when underrepresented speakers are utilizing audio systems.
Instead of collecting larger, diverse datasets to pretrain larger, generic models, it is more efficient to adapt an already-deployed network to the particular speech properties of the target user.




On-device training frameworks (Lin et al., 2022; Ren et al., 2021; Nadalini et al., 2023) have recently been addressing the need to refine a pretrained model on the target device.
Often deployed at the extreme edge where available resources are limited, the adaptation must abide by the TinyML constraints (i.e., storage, memory, latency or Floating-Point Operations (FLOPs), power consumption) (Banbury et al., 2021).
Classical memory-hungry, computationally expensive backpropagation learning and its variants are unsuitable in such scenarios.
Furthermore, such strategies often require many labeled samples for reliable fine-tuning, which are unavailable in real-world scenarios.




Keyword Spotting (KWS) has become increasingly popular in the consumer electronics market, making it convenient for users to interact with their devices using natural language and voice commands.
It is widely used in smart speakers, smartphones, and other consumer Internet of Things (IoT) devices (Hoy, 2018).
This work proposes an on-device learning approach for KWS, combining a lightweight, frozen backbone with user embeddings.
Our system can learn particular speech characteristics of the target user, showing improvements in classification error by up to 18% on out-of-domain speakers.
We study the impact of the number of samples per class and classes per speaker available during the online learning stage and demonstrate that effective learning can be achieved with as few as four labeled inputs per class.
We demonstrate that our learning architecture is suitable for ultra-low-power, memory-constrained platforms, requiring storing as few as  4\text{\,}\mathrm{kB}  of intermediate results to update the user features.






2. Related Work


 Refer to caption 
Figure 1. Architecture overview. The backbone uses the audio recording to produce activations, whereas the embedding layer uses the unique ID of the speaker to learn user features. The activations and the user features are fused and employed by a fully connected classifier to classify the input utterance.


2.1. On-Device Keyword Spotting



Keyword spotting, also closed-vocabulary speech recognition, represents the task of recognizing a set of predefined keywords within a stream of user utterances.
 KWS has been successfully employed in always-on, voice-activated virtual assistants (Hoy, 2018) or sound source localization (Manamperi et al., 2022).
Various topologies have been proposed to solve this task, including Convolutional Neural Networks (CNNs) (Zhang et al., 2017), Recurrent Neural Networks (RNNs) (de Andrade et al., 2018), or transformers (Ding et al., 2022), with remarkable results on established KWS datasets (Warden, 2018).
Nonetheless, in the context of battery-powered edge devices performing real-time inference, lightweight Deep Neural Networks (DNNs) are required.
Notably, Depthwise Separable Convolutional Neural Networks (DS-CNNs) have been proved feasible for both inference (Mittermaier et al., 2020; Zhang et al., 2017) and on-device training (Cioflan et al., 2022; Nadalini et al., 2023).






2.2. Speaker-adaptive Audio Systems



Speaker adaptation in Automated Speech Recognition (ASR) end-to-end frameworks has been explored to mitigate the effect of speaker variations.
Vector embeddings (e.g., i-vectors (Saon et al., 2021), x-vectors (Snyder et al., 2018), or s-vectors (Mary et al., 2021)) generated for the target speakers are appended to the input features, thus obtaining a speaker-adaptive ASR model.
Such vectors are the latent representation of DNNs pretrained on speaker recognition tasks (Mary et al., 2021; Wagner et al., 2023), thus obtaining a two-stage ASR system.
Such strategies are unsuitable for edge devices due to their increased latency, which can jeopardize the system’s real-time capabilities.




To minimize the inference latency, alternative solutions propose refining the backbone to the vocal domain of the target speaker, allowing for a one-time adaptation cost.
Nevertheless, this strategy has several shortcomings: firstly, refining complex DNNs requires memory amounts often unavailable on Microcontroller Units (MCUs) (Lin et al., 2022), while the computational cost associated with backpropagation should be avoided in order to prolong the lifetime of the KWS system.
Moreover, between  0.9\text{\,}\min  (Sim et al., 2021) and  30\text{\,}\min  (Neekhara et al., 2021) of labeled user data are used to improve the system’s performance, requiring tedious acquisition and labeling sessions.
Furthermore, when refining the backbone, one must ensure the class balance of the presented data, especially in the context of closed-vocabulary KWS.
We propose freezing the backbone and learning only the user embeddings to avoid catastrophic forgetting (Sim et al., 2021) in a class-scarce scenario.
To reduce the retraining cost, accounting for the operations required for gradient computations and the memory needed to store the intermediate results, we integrate the embeddings through late feature-level fusion, extracting features from input data using the two branches and fusing them before the classifier.








3. User featu
  - rev_ev_8e34f72a0f34a4c2494abd68 · wrk_e56829363925c5a1f13dcbc2 · parsed_0727a516cf3e41c25f20a32b [8000, 16000): re-enhanced keyword spotting



With the aim of enabling on-device user adaptation for KWS, we develop our system around the DS-CNN backbone, suitable for both low-resource inference and learning (Cioflan et al., 2022; Zhang et al., 2017).
The backbone comprises an initial 2D convolutional block with an asymmetrical  10\times 4  kernel, aggregating information over a 220 ms window.
DS-CNN block(s) then extract coarse-grained features, with each block comprising one depthwise convolution and one pointwise convolution, each followed by batch normalization and ReLU layers.
The convolutional features are subsequently used by a Fully Connected (FC) classifier to produce class predictions.
With the aim of increasing the system’s accuracy, we complement the keyword information by capturing and adapting to the speech characteristics of the target user, as shown in Figure 1.




To minimize the cost of generating user features, we employ an embedding layer – a look-up table mapping the speaker identity (i.e., ID) to an  n -dimensional vector.
This is more efficient than traditional strategies of storing one copy of the pretrained model and multiple updated copies, one per target speaker.
Instead, for each novel target speaker, we directly add a new entry to the weight matrix, its value trainable end-to-end with the backbone or independently of it.
The length of each dictionary entry is carefully chosen to match the size of the intermediate activations at the fusion point (i.e., represented as FUSE in Figure 1) in the backbone.




We merge the user features and the backbone’s latent representations before the classifier.
To minimize the computational effort without compromising accuracy, we study in Section 4.1 different fusion operators (i.e., multiplication, addition, concatenation).
With the fusion performed alongside the channel dimension, we discriminate between two concatenation types: first, backbone-compatible (BC) concatenation, where the length of each dictionary entry matches the number of channels in the backbone (e.g., 64 for DS-CNN S (Zhang et al., 2017)).
In this scenario, it becomes necessary to modify the input dimensions of the classifier.
Second, classifier-compatible (CC) concatenation, where the number of user features and the number of channels add up to the number of input neurons in the classifier (e.g., 64 for DS-CNN S (Zhang et al., 2017)).
In this setting, we adapt the number of output channels in the last depthwise separable convolutional layer.




To build a robust KWS system, we start by jointly pretraining the backbone and the embedding layer on the Google Speech Commands (GSC) dataset (Warden, 2018).
The user projections are already present for the pretraining users and fused with the output of the backbone.
Fusing the features along the channel dimension ensures that each channel projection corresponds to a particular speech characteristic.
The model can then be deployed in real-world environments, ready to adapt to each target speaker during the Online Learning (OL) phase.




In an on-device adaptation setting, we freeze the backbone and the FC layer to avoid expensive weight updates.
For each target speaker, we presume the availability of a minimum of one sample per class in each of the validation and testing sets, with the remaining utterances collected for a speaker used to update the system.
Using Cross-Entropy (CE) loss, we determine the error generated by the speech characteristics of a new speaker and use it to update only the embedding layer, thus modifying its projection (i.e., depicted in Figure 1 with a checkered pattern).
Notably, the structure of the weight matrix would further enable simultaneous learning of multiple speakers, conditioned by the ability to associate each incoming utterance to a uniquely identifiable speaker.






4. Results



Table 1. Validation error rate [%] after pretraining, leaving out users given their number of recorded samples per class (i.e., 3, 6, or 9), for different embedding fusions. BC and CC represent backbone- and classifier-compatible concatenation.



	
	
GSC10	
	
GSC35	


Embeddings	
3	
6	
9	
6	




-	
6.37	
4.46	
5.35	
27.66	


Addition	
6.98	
4.31	
4.84	
25.81	


Multiplication	
6.99	
4.26	
4.61	
25.85	


BC Concatenation	
6.77	
4.29	
4.91	
26.54	


CC Concatenation	
7.63	
4.29	
5.35	
26.46	





To measure the decrease in error rate when performing keyword spotting considering previously unseen speakers, we employ the GSC dataset (Warden, 2018).
To analyze the impact of task difficulty on accuracy, we evaluate our methodology on both the 10-class problem and the 35-class problem.
On the latter, we consider the same target classes as (de Andrade et al., 2018; Ding et al., 2022).
On the former, in order to uniquely associate each sample with a speaker, we eliminate the silence class from the 12-class problem (Warden, 2018).
We furthermore eliminate the unknown class such that we can ensure the balance of samples per word per speaker, thus remaining with ten target classes: yes, no, up, down, left, right, on, off, stop, and go.




We pretrain our networks for up to 40 epochs, employing loss-based early stopping with a patience of 10 epochs, using Adam as an optimizer and plateau-based learning rate scheduling starting with a learning rate of  10^{-3} .
We use a batch size of 128.
For OL, we reduce the initial learning rate to  10^{-5}  and the patience to 5 epochs, whereas the batch size we set to 10.
For each new user, we start the learning process from the offline pretrained model, thus avoiding catastrophic forgetting in scenarios involving the update of the weights.




Table 2. Error rate [%] on GSC 10 and GSC 35 considering the number of samples per class and classes per speaker available for training, for different model updates. The pretraining baselines are 5.33% on GSC 10 and 30.08% on GSC 35. Our proposed methodology is highlighted.



# samples	
Problem	
# classes	
Pretrained	
Embedding	
Backbone	
Full	


model	
update only	
update	
training	


= 4	
GSC10	
8	
5.33	
4.87	
4.80	
4.87	


10	
4.60	
4.20	
4.20	


GSC35	
20	
30.08	
27.00	
26.87	
26.80	


30	
25.61	
24.67	
24.94	


	
35	
24.34	
24.40	
24.54	


 \geq 4 	
GSC10	
8	
5.33	
4.41	
3.61	
3.27	


10	
4.34	
2.14	
2.00	


GSC35	
20	
30.08	
26.94	
26.80	
26.54	


30	
25.54	
25.74	
25.41	


	
35	
24.81	
24.07	
24.20	





4.1. User information decreases keyword spotting error



To determine the contribution of the user information, modeled through embeddings generated using the unique identifier of a user, we compare the accuracy of a backbone-only pretrained network with that of the speaker-aware model.
We consider four fusion modalities: addition, multiplication, and concatenation, introduced in Section 3.
The keyword spotting error rate results for GSC 10 and GSC 35 are shown in Table 1.




To assess the impact of available data, we vary the number of speakers available during the pretraining stage.
From a total number of  2618  speakers in the GSC dataset, each with a different number of recordings per class, we consider for the online learning stage only those speakers with a good representation.
Namely, we keep for the OL problem those users with at least three, six, or nine samples per class in the GSC 10 problem — i.e.,  362 ,  6 , or  1  speaker, respectively.
As the OL speakers would not be available during the pretraining stage in a real-world scenario, we perform pretraining on the remaining  2256 ,  2612 , or  2617  speakers, respectively.
Table 1 shows the validation error rates obtained after splitting the pretraining set following a 90:10 training:validation ratio, averaged over five runs.




In the first scenario, the unavailability of almost a fifth of the speaker significantly impacts the error rate, as high as 6.37% for a backbone-only model.
Surprisingly, when comparing the second and the third pretraining scenarios, the classification error rate is larger when excluding the only speake
  - rev_ev_fd9ed99359996f962b0a4f93 · wrk_e56829363925c5a1f13dcbc2 · parsed_0727a516cf3e41c25f20a32b [16000, 24000): r with at least nine samples per class, yet we attribute this to the training noise (e.g., weight initialization), since the speaker overlap is 99.8%.
Nonetheless, in both scenarios, adding user information to the keyword spotting model decreases the error rate to 4.26%, with the multiplicative integration yielding the lowest error.
On the GSC 35 problem, with no speaker meeting the sample per class criterion, we use the pretraining-OL split obtained for GSC 10.
Similarly to the other settings, speaker-aware models show lower error rates, while multiplicative embeddings decrease the error by 6% to 25.85%, moreover yielding the lowest error when averaged over all four aforementioned scenarios.






4.2. Few-shot user adaptation



Given the scarcity of labeled samples in real-world environments, we study the impact of the number of classes per speaker and samples per class available during training, all while keeping the test set fixed.
Following the conclusions drawn in Section 4.1, we consider only six speakers, each with at least six samples per class for the online learning scenario.
Out of the existing samples, one is integrated into the test set, one into the validation set, and the remaining ones (i.e., between 4 and 22) are employed for training.
Each speaker represents an individual learning session, initialized from the offline pretrained backbone.
We perform five differently seeded runs for each session and report the average error rate over the 30 obtained experiments.




In Table 2 we show the testing error rate for the GSC 10 and GSC 35 problems.
First of all, in each setting, the error rates decrease with the number of training samples available, as more information about the speaker is available for the system.
Compared with the pretrained baselines, learning only the user embeddings decreases the error rate in all scenarios, down to 4.34% for GSC 10 and 24.34% for GSC 35, a reduction of up to 19%.
If only a subset of classes is available during the learning stage (e.g., 20 for GSC 35), relative improvements of 10% are obtained by learning speech characteristics.




In Table 2 we furthermore compare our proposed methodology with the results obtained by updating only the backbone or by updating the entire system.

User features become particularly important when fewer classes than initially pretrained with are available during the OL stage, thus creating a domain shift.

In this scenario, while further increasing the number of training samples per class, updating both the embeddings and the backbone generates average error reductions of 9.4% over a backbone-only update when eight out of GSC 10 classes are available for online learning.
Similarly, complete training improves the accuracy by 0.9% when 20 out of GSC 35 classes are present, as employing user information mitigates the overfitting risk.




Table 3. Error rate reduction on GSC 10 over the pretrained baseline and learning cost per epoch for three DS-CNN models, considering four training samples per class per speaker. The one-time inference cost of the frozen backbone does not contribute to the cost per epoch for the embedding- and classifier-only update. The pretrained baseline achieves an error rate of 5.33% on GSC 10.



	
	
	
DS-CNN model	
	


	
	
S	
M	
L	


	
Error decrease [%]	
1.13	
1.20	
1.27	


Full	
FLOPsM	
354	
2 064	
6 252	


training	
Memory [kB]	
1 530	
5 467	
12 998	


	
Energy [ \mu J]	
4 481	
26 126	
79 139	


	
Error decrease [%]	
0.47	
0.73	
0.40	


Classifier	
FLOPsM	
0.07	
0.20	
0.33	


update	
Memory [kB]	
8.1	
21.5	
34.4	


only	
Energy [ \mu J]	
0.98	
2.62	
4.20	


	
Error decrease [%]	
0.73	
0.94	
0.30	


Embedding	
FLOPsM	
1.04	
2.80	
4.50	


update	
Memory [kB]	
3.6	
9.7	
15.5	


only	
Energy [ \mu J]	
13.22	
35.53	
57.01	





Figure 2. Error rate average and standard deviation for GSC 35, comparing learning speech characteristics through embeddings against three update methodologies. All methodologies include loss-based early stopping with a patience of 5 epochs. 




4.3. Model size and on-device learning



To determine the trade-offs between classification error and TinyML-associated constraints, we evaluate our architecture on three incrementally larger backbones, named DS-CNN S(mall), M(edium), and L(arge) (Zhang et al., 2017).
Comprising of  23.7\text{\,} ,  138.1\text{\,} , or  416.7\text{\,}\mathrm{k}  and requiring a number of  2.95\text{\,} ,  17.2\text{\,} , or  52.1\text{\,}\mathrm{M}  to produce an output, such models are compatible with extreme edge requirements.
In the context of on-device learning, in Table 3 we indicate the learning cost of fully refining each system through backpropagation, compared with updating only the classifier and with the modest cost of learning the user features.
Given that the backbone is frozen in the latter two scenarios, generating the activations per sample takes place once before the learning process and does not actively contribute to the learning cost.
We additionally estimate the learning energy cost on the Vega (Rossi et al., 2022), a  50\text{\,}\mathrm{mW}  specialized SoC with  1.6\text{\,}\mathrm{MB}  L2 SRAM and  2\text{\,}\mathrm{MB}  of on-chip L3 memory.
Given its power efficiency of  79\text{\,}\mathrm{G} , Vega was shown to be suitable for on-device learning at the extreme edge (Cioflan et al., 2022).




Remarkably, solely learning the speech characteristics of the target speaker decreases the classification error for each tested model, the improvements representing up to 78% of those obtained by fully training the system, all while requiring 340 \times  fewer FLOPs per sample.
Furthermore, convergence is achieved faster by only learning the user features instead of refining the entire model, as shown in Figure 2.
The energy cost savings are thus twofold, with  13\text{\,}\mathrm{\SIUnitSymbolMicro J}  per epoch required to learn user features through embeddings.
Conversely, although refining the classifier achieves higher energy efficiency than learning user embeddings, the error reduction is 58% larger by directly learning speech characteristics.
Therefore, on-device learning of user embeddings represents an optimal accuracy-energy trade-off.
Through backbone freezing and late feature-level fusion, the (peak) memory requirements do not exceed  16\text{\,}\mathrm{kB}  for our largest model, three orders of magnitude lower than its fully trainable counterpart.
This enables on-device training considering the entire on-chip memory hierarchy, a feature already unattainable for the complete training of DS-CNN M, whose full update requires up to  5.5\text{\,}\mathrm{MB} .








5. Conclusion



This work introduces user feature learning for keyword spotting, enabling audio systems to adapt to the speech characteristics of a target speaker.
Through the multiplicative late fusion of user embeddings into a keyword spotting pipeline, error rate reductions of more than 6 percentage points were measured on both GSC 10 words and 35 words problems.
Our analyses demonstrate that the proposed learning architecture can increase a system’s performance despite not having access to all classes during the online learning stage, while requiring as few as four samples per class.
With the embeddings’ update per sample representing less than 0.3% of the inference cost and memory requirements under  4\text{\,}\mathrm{kB} , our architecture is suitable for battery-powered, memory-constrained platforms, enabling speaker-aware keyword spotting at the extreme edge.




Acknowledgements.

This work was partly supported by the Swiss National Science Foundation under grant No 207913: TinyTrainer: On-chip Training for TinyML devices.






References



      
Banbury et al. (2021)

Colby R Banbury,
Vijay Janapa Reddi, Max Lam,
William Fu, Amin Fazel,
Jeremy Holleman, Xinyuan Huang,
Robert Hurtado, David Kanter,
Anton Lokhmotov, et al.
2021.


Benchmarking tinyml systems: Challenges and
direction.


arXiv abs/200
  - rev_ev_d702c656a3b4cb31766c5933 · wrk_4566f46cd35f6208f700a798 · parsed_ab2c442c4bb0b32f28b99d00 [0, 8000): 

Speech AI Lab., NCSOFT Corporation, South Korea



PhonMatchNet: Phoneme-Guided Zero-Shot Keyword Spotting for User-Defined Keywords



Yong-Hyeok Lee, Namhyun Cho



Abstract

    
This study presents a novel zero-shot user-defined keyword spotting model that utilizes the audio-phoneme relationship of the keyword to improve performance. Unlike the previous approach that estimates at utterance level, we use both utterance and phoneme level information. Our proposed method comprises a two-stream speech encoder architecture, self-attention-based pattern extractor, and phoneme-level detection loss for high performance in various pronunciation environments. Based on experimental results, our proposed model outperforms the baseline model and achieves competitive performance compared with full-shot keyword spotting models. Our proposed model significantly improves the EER and AUC across all datasets, including familiar words, proper nouns, and indistinguishable pronunciations, with an average relative improvement of 67% and 80%, respectively.
The implementation code of our proposed model is available at https://github.com/ncsoft/PhonMatchNet.

  

††address: ††email: {eug92, cnh2769}@ncsoft.com

Index Terms: keyword spotting, user-defined, zero-shot, open-vocabulary




1 Introduction



Keyword spotting (KWS) in speech processing enables the identification of specific keywords in audio signals. Generally, conventional KWS methods require a significant amount of labeled data for training, which is a limitation in scenarios in which target keywords are rare, specialized, or user-defined [1]. Recently, as user-friendly services, such as smart speakers, AI assistants, and personalized digital humans have become widespread, the demand for personalized technology that allows consumers to define their keywords instead of using pre-determined keywords set by manufacturers has increased.




Zero-shot KWS is key to addressing this challenge, enabling a model to detect user-defined keywords with no prior training on those keywords. Most user-defined KWS (UDKWS) models are implemented using the query-by-example (QbyE) approach, which compares an input speech and a pre-registered speech in latent space [2, 3, 4]. Despite the success of the QbyE approach, it is limited in terms of performance and implementation because it compares the input speech with the pre-enrolled speech.




Recently, a cross-modal correspondence detector (CMCD) that compares speech and text and can omit speech registration when adding new keywords has been proposed [5]. However, this method does not properly distinguish pairs of similar pronunciations, as the similarity between speech and text is calculated at the utterance level.




In this paper, we propose a novel zero-shot UDKWS model to address these issues. Our proposed model includes a two-stream speech encoder with a pre-trained speech embedder [6], self-attention-based pattern extractor [7], and phoneme-level detection loss to achieve high performance in various pronunciation environments. We conducted experiments on datasets containing familiar words [8], proper nouns [9], and indistinguishable pronunciations [5] to evaluate the effectiveness of our proposed model. Our proposed model outperforms the baseline model and achieves competitive performance compared with full-shot keyword spotting models. Particularly, our proposed model achieved a significant improvement in the equal error rate (EER) and area under the curve (AUC) across all datasets, with an average relative improvement of 67% and 80%, respectively.






2 Related works



This section examines recent UDKWS methods and related studies for our proposed method. The most recent model [5] showed degraded performance in similar pronunciations that are difficult to distinguish owing to the comparison of speech-text pairs at the utterance level. Furthermore, the audio encoder cannot properly handle uncommon pronunciations in the training dataset because it comprises only fully trainable modules. Thus, we employed a pre-trained speech embedder and phoneme-level detection loss to overcome these limitations.




Recently, various studies on non-semantic representation that allow a single embedder model to be used across various target tasks, not only in speech recognition [10] but also in other areas, such as keyword spotting [6], speaker identification, and language identification [11] have been presented. These studies improve models using techniques, such as self-supervised or unsupervised learning, multi-task learning [12], and knowledge distillation [13]. Our objective is to obtain embeddings that can show high performance in general speech situations; therefore, we selected and froze the embedder model [6] while considering the KWS performance and model size.




In various detection tasks using speech-text [14], visual-text [15], speech-visual [16], and visual-only [17], temporal location information of targets significantly assists in achieving high performance. However, providing the correct labels for every timestamp in sequence data is challenging. Therefore, connectionist temporal classification (CTC) loss [18], which does not require explicit alignment information, is widely used. However, unlike speech recognition in which speech and text labels always match, CTC loss is not appropriate for UDKWS, where speech and text labels may not match. Therefore, we propose a method that uses the sameness of speech and text pronunciation as a label rather than the exact time information.



 Refer to caption 
Figure 1:  Architecture of the proposed model. Boldface and red arrows denote the unmatched phonemes, labels, and BCE losses. “TConv” is the abbreviation of “Transposed Convolution.”




3 Proposed method



Here, we describe our proposed model architecture and training criterion, as shown in Figure 1. Our proposed model comprises three sub-modules: an audio and text encoder with a pre-trained embedder, pattern extractor, and pattern discriminator. We use two loss functions based on the cross-entropy loss in the training criterion, which are computed at the utterance ( \mathcal{L}_{utt} ) and phoneme levels ( \mathcal{L}_{phon} ).




3.1 Model architecture



Audio Encoder. The audio encoder comprises two feature extractors: a pre-trained speech embedder [6] with high performance in representing general pronunciations and a fully trainable feature extractor, which learns representations of special pronunciations, such as proper nouns. The pre-trained speech embedder has  775\text{\,}\mathrm{ms}  windows and computes 96-dimensional feature vectors every  80\text{\,}\mathrm{ms} . We upsample the feature and time dimensions using a 1-D transposed convolution with a kernel size of 5 and stride of 4, along with fully connected layers. The fully trainable feature extractor comprises two 1-D convolutions with a kernel size of 3, batch normalization, and ReLU layers. The first convolution layer has a stride of 2, whereas the others have a stride of 1. The 40-dimensional mel-filterbank coefficients used as input are extracted every  10\text{\,}\mathrm{ms}  with a window of  25\text{\,}\mathrm{ms} . Finally, we compute the 128-dimensional feature vectors extracted every  20\text{\,}\mathrm{ms}  by adding the two feature vectors. We denote audio embeddings as  \mathbf{E}^{a}\in\mathbb{R}^{T_{a}\times 128} , where  T_{a}  and 128 are the lengths of the audio and embedding dimension, respectively.




Text Encoder. The text encoder, similar to [5], includes a pre-trained grapheme-to-phoneme (G2P) model11
              1
              
              
              
            https://github.com/Kyubyong/g2p followed by a fully connected layer and a ReLU activation function. We extract the G2P embedding from the last hidden states of the encoder. We denote text embeddings by  \mathbf{E}^{t}\in\mathbb{R}^{T_{t}\times 128} , which is the same as the audio encoder.




Pattern extracto
  - rev_ev_76a92c1cd86ea6bf930954b0 · wrk_4566f46cd35f6208f700a798 · parsed_ab2c442c4bb0b32f28b99d00 [8000, 16000): r. Considering the characteristics of the KWS task, which requires maintaining fewer model parameters, our pattern extractor is based on a self-attention [7, 15] rather than a cross-attention mechanism [16, 19]. As in [20], during the fusion of multiple modalities, the self-attention method does not require other modules, unlike other attention mechanisms. The matrix of attention outputs for a set of queries  Q  with keys and values packed into matrices  K  and  V  is computed as




	
 \textrm{Attention}(Q,K,V)=\textrm{softmax}\left(\frac{QK^{T}}{\sqrt{d_{k}}}\right)V. 	
	
(1)	


Unimodal embeddings  \mathbf{E}^{a}  and  \mathbf{E}^{t}  are concatenated along the time dimension to prepare the joint embeddings  \mathbf{E}^{j} :




	
 \mathbf{E}^{c}=(\mathbf{E}^{a};\mathbf{E}^{t})\in\mathbb{R}^{(T_{a}+T_{t})\times 128}. 	
	
(2)	


The concatenated embedding  \mathbf{E}^{c}  is calculated as joint embeddings  \mathbf{E}^{j}  using equation 1:




	
 \mathbf{E}^{j}=\textrm{Attention}(\mathbf{E}^{c},\mathbf{E}^{c},\mathbf{E}^{c})\in\mathbb{R}^{(T_{a}+T_{t})\times 128}. 	
	
(3)	


We used a lower triangular matrix as an attention mask to use only causal information of the intra-modality.




Pattern discriminator. Our pattern discriminator determines two probabilities, the match probability of audio and keywords and the audio and phoneme. To detect an utterance-level matching, we use a single GRU layer with 128 dimensions, taking the joint embeddings  \mathbf{E}^{j}  along the time dimension as an input. The output of the last hidden state is fed into a fully connected layer with a sigmoid function:




	
 P_{utt}=\sigma(\mathbf{W}^{u}\cdot\textrm{GRU}(\mathbf{E}^{j})+\mathbf{b}^{u})\in\mathbb{R}^{1\times 1}. 	
	
(4)	


Similarly, we extract only the phoneme sequences from the sequence of joint embeddings  \mathbf{E}^{j}  and feed this into the fully connected layer with a sigmoid function to detect phoneme-level matching:




	
 P_{phon}=\sigma(\mathbf{W}^{p}\cdot\mathbf{E}^{j}_{\mathbf{s}}+\mathbf{b}^{p})\in\mathbb{R}^{T_{t}\times 1}, 	
	
(5)	


where  \mathbf{W} ,  \mathbf{b} ,  \sigma , and  \mathbf{s}  denote the trainable weights and biases of each fully connected layer, the sigmoid function, and the frame index of  (T_{a},T_{a}+T_{t}] , respectively.




Table 1: Performance of the baseline, proposed method, and ablations on various datasets.  \dagger  refers to our implementation of H.-K. Shin et al.  \mathbf{G} ,  \mathbf{Q} ,  \mathbf{LP_{E}} , and  \mathbf{LP_{H}}  refer to our test sets from Section 4.1. w/o Phoneme-level Detection Loss represents the case of training using only utterance-level detection loss. w/o Self-attention-based Pattern Extractor means the pattern extractor is composed of cross-modality attention rather than self-attention. w/o Fully trainable Speech Encoder means the audio encoder comprises only a pre-trained speech embedder without convolution layers. We adjust the model parameters of the ablation studies to be the same as the proposed model.



Method	
Params	
EER (%)  \downarrow 	
AUC (%)  \uparrow 	


 \mathbf{G} 	
 \mathbf{Q} 	
 \mathbf{LP_{E}} 	
 \mathbf{LP_{H}} 	
 \mathbf{G} 	
 \mathbf{Q} 	
 \mathbf{LP_{E}} 	
 \mathbf{LP_{H}} 	


† CMCD [5]	
653K	
31.94	
26.09	
10.48	
29.34	
73.86	
82.42	
95.63	
77.60	


Proposed	
655K	
6.77	
4.75	
2.80	
18.82	
98.11	
98.90	
99.29	
88.52	


   w/o Phoneme-level Detection Loss	
655K	
7.52	
6.05	
3.39	
19.65	
97.45	
98.45	
99.30	
88.04	


    w/o Self-attention-based Pattern Extractor	
11.32	
18.24	
3.47	
20.51	
95.73	
90.14	
99.26	
87.49	


     w/o Fully trainable Speech Encoder	
14.34	
22.90	
5.13	
25.77	
93.91	
84.19	
98.71	
82.53	







3.2 Training criterion



Our training criterion ( \mathcal{L}_{total} ) comprises two binary-cross entropy (BCE) losses: an utterance- ( \mathcal{L}_{utt} ) and a phoneme-level detection losses ( \mathcal{L}_{phon} ),




	
 \mathcal{L}_{total}=\mathcal{L}_{utt}+\mathcal{L}_{phon}. 	
	
(6)	





Utterance-level detection loss. Similar to general KWS methods [21], the utterance-level detection loss is used to train the similarity between speech and keywords within a sample. The sample-level ground truth is used with  P_{utt}  from Equation 4 to calculate the BCE loss.




Phoneme-level detection loss. We propose the phoneme-level detection loss to improve the performance of distinguishing similar pronunciations (e.g., “friend” and “trend”) without using speech and pronunciation alignment information. The phoneme-level ground truth  \mathbf{y}  is defined as 1 if the phoneme sequence of the speech label is the same as that of the keyword label and 0, otherwise.




	
 y_{p}=\begin{cases}1&\text{if $y^{t}_{p}=y^{s}_{p}$}\\
0&\text{otherwise}\end{cases}, 	
	
(7)	


where  y^{s}_{p} ,  y^{t}_{p} , and  p  denote the speech, keyword label, and phoneme index from 1 to  T_{t} . As with  \mathcal{L}_{utt} , the phoneme-level ground truth  \mathbf{y}  and prediction  P_{phon}  are used to calculate the BCE loss.








4 Experiments



Here, we describe the experimental setup, including the datasets, evaluation metrics, and implementation details for training and testing. Although most of our experimental settings are similar to those in [5], we employ different methods to create anchor-negative pairs in certain test sets. An example of this is listed in Table 2 for clarity.




Table 2: Examples of anchor and negatives of each dataset



Dataset	
Anchor	
Negatives	




 \mathbf{G} 	
go	



yes	


no	


up	


down	


left	


right	


on	


off	


stop	

	


 \mathbf{Q} 	
hi galaxy	



hey android	


hey snapdragon	


hi lumina	

	





4.1 Datasets and metrics



We used three datasets: LibriPhrase [5], Google Speech Commands V1 ( \mathbf{G} ) [8], and Qualcomm Keyword Speech dataset ( \mathbf{Q} ) [9], for training and evaluation. In the training phase, we used the training set of LibriPhrase and babble noise from the MS-SNSD dataset [22] for robust detection. Detailed training conditions were similar to that of [5].
During evaluation, we used the datasets  \mathbf{G} ,  \mathbf{Q} , LibriPhrase-easy ( \mathbf{LP_{E}} ), and LibriPhrase-hard ( \mathbf{LP_{H}} ).  \mathbf{LP_{E}}  and  \mathbf{LP_{H}}  are datasets reclassified as easy and difficult to differentiate between anchor and negative pairs in the test sets of LibriPhrase [5]. We evaluated our proposed models by measuring the EER and AUC at the sample level on these datasets. Because the datasets  \mathbf{G}  and  \mathbf{Q}  do not provide negative pairs, we calculated the EER and AUC by considering all keywords except the positive pairs as negative pairs among the candidate keywords for each dataset. Table 2 provides examples of anchor and negatives in  \mathbf{G}  and  \mathbf{Q} .






4.2 Implementation details



Our implementation was based on the TensorFlow library. The training criterion was optimized using the Adam optimizer with the default parameters. The models were trained for 100 epochs with a fixed learning rate of  10^{-3} , and the best model was selected based on performance on the test sets. For training, we used a single V100 with a batch size of 2048 for a day.








5 Results



5.1 Comparison with baseline



We re-implemented the baseline model, CMCD, to compare its performance with that of our proposed model. According to Table 1, our reconstructed CMCD performed similarly in  \mathbf{LP_{E}}  and  \mathbf{LP_{H}}  but showed decreased performance in  \mathbf{G}  and  \mathbf{Q}  datasets compared with the results of the original study [5]. This can be attributed to the difference in the method of generating anchor-negative pairs. Although the method differs from [5], our method can measure the performance of these models with increased accuracy because it computes one anchor and other keywords. Our proposed model outperformed the baseline by a significant margin in all datasets, including familiar words (e.g., “yes” and “no”), proper nouns (e.g., “snapdragon” 
  - rev_ev_d5c8933cd1e99eb2c8e9d641 · wrk_4566f46cd35f6208f700a798 · parsed_ab2c442c4bb0b32f28b99d00 [16000, 24000): and “lumina”), and indistinguishable pronunciations (e.g., “friend” and “frind”). A relative improvement of 67% in EER and 80% in AUC was observed on average across all the datasets.






5.2 Ablation Study



We evaluated the effectiveness of our proposed methods as shown in Table 1: phoneme-level detection loss, self-attention-based modality fusion, and two-stream speech encoder.




Effectiveness of Speech Encoder Components. Our speech encoder comprised fully trainable and pre-trained modules. Comparing the first and last rows of Table 1, we observed a considerable improvement in EER and AUC when using only the pre-trained speech embedder, except for the  \mathbf{Q}  dataset. This could be attributed to the limitation that the embedder model we used was trained on general conversations from YouTube [6]. Therefore, we compensated for this by adding fully trainable modules, which improved the performance on all test sets, including the  \mathbf{Q}  dataset, as shown in the fourth row.




Fusion Strategy for Audio-Text Representations. Comparing the third and fourth rows of Table 1, the performance of cross-modality attention and that of self-attention-based pattern extractor differed. Unlike the aforementioned analysis, we observed performance improvements on all test sets, particularly on the  \mathbf{Q}  dataset.
The keywords of  \mathbf{Q}  comprise proper nouns that are uncommon in typical training datasets. Unlike cross-modality attention-based models, a self-attention-based pattern extractor concatenated bi-modal data to produce outputs that contain all information in speech-to-speech, text-to-speech, and text-to-text modalities. This permitted the attention outputs, which are enhanced with speech information, to help distinguish the pronunciation similarity of rare cases in the training dataset.




Effectiveness of the Phoneme-level Detection Loss. We proposed the phoneme-level detection loss to improve discrimination performance in speech-keyword pairs with duplicate pronunciations. As shown in Table 1 and Figure 2, our proposed loss function outperformed the utterance-level detection loss only, particularly on the  \mathbf{LP_{H}}  dataset and with low normalized Levenshtein distance, indicating the effectiveness of our proposed loss in discriminating speech-keyword pairs with similar pronunciations.




Figure 2: Evaluation results according to the normalized Levenshtein distance in a LibriPhrase test set. The smaller the distance, the more similar the pronunciation.




5.3 Performance analysis via keyword similarity



As shown in Figure 2, we examined the relationship between phonetic similarity and model performance. We defined the similarity between speech-text label pairs using the normalized Levenshtein distance [23] and calculated the mean squared error (MSE) between our model predictions and the labels over the similarity range greater than 0 and less than 1. Comparing our proposed model to the baseline, we observed superior performances across all distances. Notably, the error of the baseline model remained constant for normalized Levenshtein distances below 0.45, whereas our proposed model exhibited a linear improvement. Furthermore, we can attribute the performance improvements in similar pronunciations to the effectiveness of our phoneme-level detection loss.




Table 3: Comparison of conventional KWS models and the proposed model in the test set of Google Speech Commands V1-12.



Model	
Zero-shot	
Accuracy  \uparrow 	




DS-CNN [24]	
✗	
95.4	


Att-RNN [25]	
95.6	


TC-ResNet [26]	
96.6	


MHAtt-RNN [27]	
97.2	


MatchBoxNet [28]	
97.5	


KWT-3 [29]	
97.5	


BC-ResNet-8 [30]	
	
98.0	


Proposed	
✓	
96.8	







5.4 Comparison with Conventional Methods



We compared the performance of our proposed zero-shot KWS model with conventional full-shot KWS models in Table 3. Because our model only calculated the matching probability, we set a threshold of 0.8 to compute the accuracy. Our proposed model outperformed some conventional models and achieved competitive performance compared with the state-of-the-art model. This result is noteworthy considering that we did not include the Google Speech Command dataset when training our model.








6 Conclusions



This study presented a novel user-defined keyword spotting model that leveraged the relationship between audio and phonemes of keywords. We introduced a two-stream speech encoder containing pre-trained embedders, a self-attention-based pattern extractor, and a phoneme-level detection loss to improve the performance of distinguishing similar pronunciations. Our proposed model outperformed the baseline model and achieved competitive performance compared with full-shot KWS models. However, despite our various efforts, relative performance improvements in challenging cases, such as  \mathbf{LP_{H}}  were lower compared with other test sets. Improving the performance of highly similar pronunciations is our future research direction.









References



      
[1]

J. Huang, W. Gharbieh, Q. Wan, H. S. Shim, and H. C. Lee, “QbyE-MLPMixer:
Query-by-Example Open-Vocabulary Keyword Spotting using MLPMixer,” in
Proc. Interspeech 2022, 2022, pp. 5200–5204.



      
[2]

G. Chen, C. Parada, and T. N. Sainath, “Query-by-example keyword spotting
using long short-term memory networks,” in Proc. ICASSP 2015, 2015,
pp. 5236–5240.



      
[3]

L. Lugosch, S. Myer, and V. S. Tomar, “Donut: Ctc-based query-by-example
keyword spotting,” NeurIPS 2018 - Workshop on Interpretability and
Robustness in Audio, Speech, and Language (IRASL), 2018.



      
[4]

J. Huang, W. Gharbieh, H. S. Shim, and E. Kim, “Query-by-example keyword
spotting system using multi-head attention and soft-triple loss,” in
Proc. ICASSP 2021, 2021, pp. 6858–6862.



      
[5]

H.-K. Shin, H. Han, D. Kim, S.-W. Chung, and H.-G. Kang, “Learning Audio-Text
Agreement for Open-vocabulary Keyword Spotting,” in Proc. Interspeech
2022, 2022, pp. 1871–1875.



      
[6]

J. Lin, K. Kilgour, D. Roblek, and M. Sharifi, “Training keyword spotters with
limited and synthesized speech data,” in Proc. ICASSP 2020, 2020, pp.
7474–7478.



      
[7]

L. H. Li, M. Yatskar, D. Yin, C.-J. Hsieh, and K.-W. Chang, “What does bert
with vision look at?” in ACL (short), 2020.



      
[8]

P. Warden, “Speech commands: A dataset for limited-vocabulary speech
recognition,” arXiv preprint arXiv:1804.03209, 2018.



      
[9]

B. Kim, M. Lee, J. Lee, Y. Kim, and K. Hwang, “Query-by-example on-device
keyword spotting,” in 2019 IEEE Automatic Speech Recognition and
Understanding Workshop (ASRU), 2019, pp. 532–538.



      
[10]

A. Baevski, Y. Zhou, A. Mohamed, and M. Auli, “wav2vec 2.0: A framework for
self-supervised learning of speech representations,” Advances in
neural information processing systems, vol. 33, pp. 12 449–12 460, 2020.



      
[11]

J. Shor, A. Jansen, R. Maor, O. Lang, O. Tuval, F. de Chaumont Quitry,
M. Tagliasacchi, I. Shavitt, D. Emanuel, and Y. Haviv, “Towards learning a
universal non-semantic representation of speech,” in Proc. Interspeech
2020, 2020, pp. 140–144.



      
[12]

J. Peplinski, J. Shor, S. Joglekar, J. Garrison, and S. N. Patel, “FRILL:
A non-semantic speech embedding for mobile devices,” in Proc.
Interspeech 2021, 2021, pp. 1204–1208.



      
[13]

J. Shor and S. Venugopalan, “Trillsson: Distilled universal paralinguistic
speech representations,” in Proc. Interspeech 2022, 2022, pp.
356–360.



      
[14]

B. Yusuf, A. Gok, B. Gundogdu, and M. Saraclar, “End-to-end open vocabulary
keyword search,” in Proc. Interspeech 2021, 2021.



      
[15]

K. R. Prajwal, L. Momeni, T. Afouras, and A. Zisserman, “Visual keyword
spotting with attention,” in 32nd British Machine Vision Conference
2021, BMVC 2021, Online, 2021, p. 380.



      
[16]

L. Momeni, T. Afouras, T. Stafylakis, S. Albanie, and A. Zisserman, “Seeing
wake words: Audio-visual keyword spotting,” in 31st British Machine
Vision Conferen
  - rev_ev_c6d44c2d8138140d124723e8 · wrk_4566f46cd35f6208f700a798 · parsed_ab2c442c4bb0b32f28b99d00 [24000, 26917): ce 2020, BMVC 2020, Online, 2020.



      
[17]

K. R. Prajwal, H. Bull, L. Momeni, S. Albanie, G. Varol, and A. Zisserman,
“Weakly-supervised fingerspelling recognition in british sign language
videos,” in British Machine Vision Conference, 2022.



      
[18]

A. Graves, S. Fernández, F. Gomez, and J. Schmidhuber, “Connectionist
temporal classification: labelling unsegmented sequence data with recurrent
neural networks,” in Proceedings of the 23rd international conference
on Machine learning, 2006, pp. 369–376.



      
[19]

J. Lee, S.-W. Chung, S. Kim, H.-G. Kang, and K. Sohn, “Looking into your
speech: Learning cross-modal affinity for audio-visual speech separation,”
in Proceedings of the IEEE/CVF Conference on Computer Vision and
Pattern Recognition, 2021, pp. 1336–1345.



      
[20]

H. Chefer, S. Gur, and L. Wolf, “Generic attention-model explainability for
interpreting bi-modal and encoder-decoder transformers,” in
Proceedings of the IEEE/CVF International Conference on Computer
Vision, 2021, pp. 397–406.



      
[21]

I. López-Espejo, Z.-H. Tan, J. H. Hansen, and J. Jensen, “Deep spoken
keyword spotting: An overview,” IEEE Access, vol. 10, pp. 4169–4199,
2021.



      
[22]

C. K. Reddy, E. Beyrami, J. Pool, R. Cutler, S. Srinivasan, and J. Gehrke, “A
scalable noisy speech dataset and online subjective test framework,”
Proc. Interspeech 2019, pp. 1816–1820, 2019.



      
[23]

V. I. Levenshtein et al., “Binary codes capable of correcting
deletions, insertions, and reversals,” in Soviet physics doklady,
vol. 10, no. 8. Soviet Union, 1966,
pp. 707–710.



      
[24]

S. Mittermaier, L. Kürzinger, B. Waschneck, and G. Rigoll, “Small-footprint
keyword spotting on raw audio data with sinc-convolutions,” in Proc.
ICASSP 2020, 2020, pp. 7454–7458.



      
[25]

D. Seo, H.-S. Oh, and Y. Jung, “Wav2kws: Transfer learning from speech
representations for keyword spotting,” IEEE Access, vol. 9, pp.
80 682–80 691, 2021.



      
[26]

S. Choi, S. Seo, B. Shin, H. Byun, M. Kersner, B. Kim, D. Kim, and S. Ha,
“Temporal convolution for real-time keyword spotting on mobile devices,” in
Proc. Interspeech 2019, 2019, pp. 3372–3376.



      
[27]

O. Rybakov, N. Kononenko, N. Subrahmanya, M. Visontai, and S. Laurenzo,
“Streaming keyword spotting on mobile devices,” in Proc. Interspeech
2020, 2020, pp. 2277–2281.



      
[28]

S. Majumdar and B. Ginsburg, “Matchboxnet: 1d time-channel separable
convolutional neural network architecture for speech commands recognition,”
in Proc. Interspeech 2020, 2020, pp. 3356–3360.



      
[29]

A. Berg, M. O’Connor, and M. T. Cruz, “Keyword transformer: A self-attention
model for keyword spotting,” in Proc. Interspeech 2021, 2021, pp.
4249–4253.



      
[30]

B. Kim, S. Chang, J. Lee, and D. Sung, “Broadcasted residual learning for
efficient keyword spotting,” in Proc. Interspeech 2021, 2021, pp.
4538–4542.



    




  - rev_ev_2cc975cd4fb6c1f86c20edc6 · wrk_8e48815d937088bdc8caa11b · parsed_415132c8b211f26200bcdd21 [0, 8000): 
\AtNextBibliography


Versatile On-device Adaptation at the Edge

by Unifying Few-shot, Zero-shot, Continual, and In-context LearningThanks: This work has been submitted to the IEEE for possible publication. Copyright may be transferred without notice, after which this version may no longer be accessible.
This publication was funded by the Dutch Research Council (NWO) as part of the projects AdaptEdge (file number 20267 in the NWO Talent Programme – Veni) and Transforming the Adaptability of Decentralized AI (file number NGF.1609.242.038 in the NGF - AiNed AiNed XS Europe programme).
Douwe den Blanken, Martin Lefebvre and Charlotte Frenkel are with the Microelectronics Department (EEMCS Faculty), Delft University of Technology, 2628 CD Delft, Netherlands (e-mail: d.m.j.denblanken@tudelft.nl; m.lefebvre@tudelft.nl; c.frenkel@tudelft.nl; Corresponding author: Douwe den Blanken).



Douwe den Blanken

  
Martin Lefebvre

Affiliation: and
Charlotte Frenkel,






Abstract

    
With the ever-increasing pervasiveness of smart edge devices, the demand is growing for applications that can be tailored to users (e.g., custom keyword spotting) or patients (e.g., adaptive health monitoring). Yet, most edge devices rely on fixed inference algorithms and thus cannot learn on-device to personalize predictions.
When they can, devices typically support only a specific learning scenario, such as few-shot learning (FSL):
going beyond this requires resorting either to another specialized device or to cloud-based retraining, which implies significant energy and latency overheads, a lack of real-time capabilities, and privacy concerns.
In this work, we introduce embedder-centric learning (ECL), a framework that unifies four different online learning scenarios:
FSL for on-the-fly customization, continual learning (CL) for knowledge accumulation, zero-shot learning (ZSL) for leveraging semantic data, and in-context learning (ICL) for adapting beyond classification.
We demonstrate in silicon that ECL can be deployed on resource-constrained devices across four real-world use cases representative of the aforementioned learning scenarios.
Our approach establishes a new state-of-the-art performance for FSL character recognition (Omniglot: 96.8% for 5-way 1-shot, 83.3% for 32-way 1-shot), and the first hardware baseline for CL in keyword spotting (NeuroBench keyword FSCIL: 71.8% for 200-way 5-shot). Moreover, we present the first hardware demonstrations of ZSL with semantic data (60.6% for 5-way spoken sentence classification) and ICL (46.2% at the 500th token of RegBench) operating at micro-to-milliwatt power budgets.
Therefore, by unifying multiple learning scenarios, we pave the way for smart and versatile devices that can adapt right at the edge, without reliance on the cloud.

  



I Introduction



In the last decade, the integration of neural networks (NNs) on resource-constrained devices at the edge has become increasingly commonplace.
Example use cases include navigation for drones [1], keyword spotting (KWS) on smart speakers [2, 3, 4, 5], and health monitoring on wearables [6, 7, 8, 9, 10].
However, most of these devices rely on fixed, pre-trained NNs that cannot be adapted post-deployment.
Consequently, these devices cannot locally handle shifting data distributions, emerging features, specific or additional users, or evolving task requirements [11],
such as the sim-to-real gap for drones, new keywords for KWS, and user- or patient-specific tailoring for wearables.




Fig. 1: (a) Overview of current approaches to learning at the edge and their limitations. (b) Learning at the edge requires supporting different learning scenarios, such as few-shot learning (FSL), continual learning (CL), zero-shot learning (ZSL), and in-context learning (ICL), while accommodating for different sensory modalities, forming a fundamental challenge. (c) Outline of the proposed embedder-centric learning (ECL) framework, which splits each learning scenario into a shared embedder and a scenario-specific head. This embedder-centric framing lets ECL support a wide range of sensory modalities while unifying four learning scenarios.


Addressing these needs is challenging, due to the various limitations of existing strategies to adapt (Fig. 1(a)).
We group these strategies into three categories.
The first category, comprising inference accelerators, relies on the cloud for off-device adaptation, which comes at the expense of the energy cost for the cloud link [12, 13], latency penalties that preclude online learning [14, 13], and risks of exposing user private data [14, 13].
The second trains a model from scratch with backpropagation (BP) directly on the device [15, 16, 17] but requires storing all intermediate activations, which is especially prohibitive for long temporal signals [11].
The third aims to alleviate this overhead of BP by implementing specialized learning algorithms in hardware [18, 19, 20, 21], or by exploring algorithms based on local learning rules [22, 11].
However, while multi-layer variants start emerging [23, 24], their hardware implementation remains an open challenge to the best of our knowledge. Furthermore, custom learning-optimized hardware typically trades inference efficiency for learning accuracy [25]. Therefore, enabling on-chip learning at minimal hardware cost remains a challenge.




Beyond efficiently supporting a single learning scenario on-chip, real-world deployment must cope with diverse data dynamics, label availability, and task structures. This demands support for additional learning scenarios, also across sensory modalities, from images to long-timescale audio (Fig. 1(b)).
This breadth forms a fundamental challenge: current accelerators cannot accommodate more than one learning scenario, yet designing a specialized chip for every combination of scenario and sensory modality is impractical.
Therefore, we aim to answer the following question: How can we optimally support different learning scenarios for versatility and efficiency across use cases at the edge?




In this work, we propose the embedder-centric learning (ECL) framework, which unifies few-shot learning (FSL), continual learning (CL), zero-shot learning (ZSL), and in-context learning (ICL) with support for a wide range of sensory modalities (Fig. 1(c)).
Our core idea is to frame each learning scenario in an embedder-centric way, splitting it into two components: a strong embedder NN, and a scenario-specific head of one or more fully-connected (FC) layers that processes the resulting embeddings into a prediction.
This embedder-centric design is effective for two reasons.
First, embeddings represent data in a reduced-dimensional space, keeping the knowledge memory small enough to maintain and reuse on-device across FSL, CL, ZSL, and ICL.
Second, an embedder that excels on temporal data, especially across long temporal dependencies, lets ECL support different sensory modalities efficiently: audio (provided raw or sequentially as Mel-frequency cepstral coefficients (MFCCs) [26] frames), images (provided sequentially as pixels), or, more generally, tokens.




We validate the performance and low cost of the ECL framework for each of the learning scenarios both in software and hardware using our recently introduced Chameleon system-on-chip (SoC) [25].
We surpass state-of-the-art (SotA) FSL accuracies on the Omniglot dataset [27] (96.8% for 5-way 1-shot, 83.3% for 32-way 1-shot),
and we demonstrate for the first time on-device CL on the NeuroBench keyword few-shot class-incremental learning (FSCIL) dataset to classify 200 classes at a  9.5\text{\,}\mathrm{\SIUnitSymbolMicro W}  real-time power.
We also perform ZSL using semantic data for the first time on-device, using only  3.1\text{\,}\mathrm{\SIUnitSymbolMicro J}  to learn five new classes.
In addition, we present the first demonstration of on-device ICL on a formal language, requiring only  16.8\text{\,}\mathrm{\SIUnitSymbolMicro J}  per tok
  - rev_ev_d893801bf674c2dae823ec8c · wrk_8e48815d937088bdc8caa11b · parsed_415132c8b211f26200bcdd21 [8000, 16000): en.
These results establish new baselines across learning scenarios and sensory modalities, and underline our embedder-centric approach as an enabler for learning at the edge.



 Refer to caption 
Fig. 2: (a) Comparison of four different learning use cases, from customizing to new tasks on the fly to adapting beyond classification tasks. (b) To enable each of these use cases, a learning scenario can be adopted: FSL, CL, ZSL, or ICL, each corresponding to a use case.


Fig. 3: Overview of the ECL framework. (a) ECL unifies four online learning scenarios through an embedder-centric formulation: support and query samples are embedded before a scenario-specific head, consisting of one or more FC layers, produces a prediction on the query sample. (b) FSL in ECL uses prototypical networks (PNs) [28]: support embeddings are averaged class-wise into prototypes, and the query sample is assigned to its nearest prototype.
Prototypes are transformed into an equivalent representation in terms of weights and biases (w + b) of an FC layer, to compute the distance between the query sample and the prototypes efficiently.
(c) CL in ECL reuses the same PN-based approach, but appends
the parameters corresponding to a new class (learned at time  T\geq 1 ) to existing FC layers’ parameters (learned during an initial training phase at  T=0 ), instead of overwriting them.
(d) ZSL in ECL uses a relation network (RN) [29] with two embedders, one for the semantic support data and one for the query sample; their embeddings are concatenated and passed to a relation head, here an multi-layer perceptron (MLP), for the final prediction. (e) ICL in ECL concatenates the query and support samples before embedding, and the scenario-specific head feeds the joint embedding to an MLP to perform the prediction.


The remainder of this article is structured as follows. First, Section II introduces the four learning use cases at the edge and the corresponding learning scenarios considered in this work.
Then, Section III presents our proposed ECL framework and details its implementations of the FSL, CL, ZSL, and ICL learning scenarios. Then, Section IV outlines our test setup and presents hardware and software results for each learning scenario, followed by a synopsis of the overall results. Finally, we offer concluding remarks in Section V. To promote reproducibility, reuse, and improvement, all code for this paper is open-source, including the training frameworks, accelerator source code, and the test/simulation setup.11
            1
            
            
            
            
            
            
            
          https://github.com/cogsys-tudelft/ecl






II Background: On-device Learning Use Cases at the Edge



Figs. 2(a) and (b) respectively depict four different use cases for learning at the edge and the learning scenarios that are used to tackle them.
The first highlighted use case is to customize to new data or tasks on the fly.
Examples of this include learning with only a few examples to detect new keywords [30], to classify novel image classes [31], and to detect custom gestures [32].
Few-shot learning (FSL) addresses this problem of recognizing new classes that were not seen during pre-training using only a few labeled samples per class.
The new classes are referred to as ways while the samples per class are referred to as shots [33, 28, 34, 35, 36].
As FSL only requires limited data, it is a particularly good fit for the edge, where the online appearance of new data is often scarce (e.g., examples given by users or rare events not accommodated for during training). FSL, however, requires every new class to be available at once.




When classes instead emerge incrementally, the model must accumulate knowledge over time rather than acquire it in a single step.
Examples include incrementally learning additional image classes [37], such as a growing alphabet of handwritten characters, or learning to detect an expanding set of keywords [38].
To handle this second set of use cases, continual learning (CL) can be applied.
CL allows an NN to gain knowledge of new tasks or data distributions over time, without forgetting the previously acquired knowledge [39]. However, both FSL and CL still depend on labeled data, which the edge cannot always provide.




A third category of use cases instead offers only semantic information from different sensory modalities, such as high-level attributes, audio, or textual descriptions.
Examples of this include animal classification from high-level properties only [40] or spoken-sentence detection from transcriptions alone.
Zero-shot learning (ZSL) enables learning from such semantic information alone, removing the need for labeled test-domain data for each new task [40, 28]. In effect, ZSL learns new tasks using a sensory modality different from that of the test data.




Each scenario so far stops at classification. Yet many edge use cases call for more, for example, forecasting temporal data or few-shot language modeling, forming the fourth and final group of use cases.
Using in-context learning (ICL), use cases such as regression or next-token prediction tasks [41, 42, 43], where the next symbol should be predicted given a vocabulary and labeled input-output pairs, can also be dealt with.
ICL relies purely on the forward pass of a model: learning happens by building memory associations between a sequence of labeled examples combined with a test input inside a context window, without modifying any model parameters [43].
ICL was first observed as an emergent property of the transformer architecture [44] in large-scale language modeling [43]. However, it has recently been shown that it is not exclusive to these models [45].




Supporting these four learning scenarios at the edge conventionally requires a separate specialized system for each. However, this is impractical under the tight compute and memory budgets of edge devices. Hence, how to efficiently support all four within one device remains an open problem.






III The ECL Framework for Versatility at the Edge



In this work, we propose a framework called ECL, that unifies the above four learning scenarios by framing each of them in an embedder-centric way. ECL thus allows splitting each learning scenario into two key components illustrated in Fig. 3(a): (i) an embedder NN and (ii) a scenario-specific head.
First, the NN maps support samples, the labeled data for learning, and a query sample, the input to process after learning, to an embedding, i.e., a feature vector of substantially lower dimensionality than the input.
Together, the embedded support samples represent a compressed form of accumulated knowledge.
Second, the scenario-specific head processes embedded knowledge together with the query embedding using one or several fully-connected (FC) layers, in a way that is dependent on the learning scenarios.
Through this shared structure, ECL efficiently supports versatile adaptation.




While our framework removes the need for designing a specialized implementation per scenario, supporting adaptation across sensory modalities, however, would still require a different NN type for each.
To avoid this, ECL requires an NN that can embed samples containing long temporal dependencies, such as audio consisting of MFCC frames or even raw samples, images converted into pixel streams, or effectively any data type provided as tokens.
We therefore propose to use temporal convolutional networks (TCNs) [46] as the temporal embedder for ECL.
TCNs are NNs that use stacked causal 1D convolutions combined with residuals to capture long-range relationships in sequential data [46].
These NNs can extract high-quality embeddings from long sequences while their memory cost scales only logarithmically with sequence length [25], allowing them to efficiently support a wide range of sensory modalities.
While a new embedder still has to be pre-trained off-chip for each new sensory modality, 
  - rev_ev_363073ccaa8e68c2a838315c · wrk_8e48815d937088bdc8caa11b · parsed_415132c8b211f26200bcdd21 [16000, 24000): the target deployment platform for ECL only needs to support one NN type, simplifying the hardware requirements.




Independent of the chosen embedder, by construction, the embedder-centric stance of ECL itself yields three further advantages for hardware implementation.
First, the target hardware only needs to support regular NN inference, since generating an embedding is equivalent to a forward pass. Second, the knowledge memory that stores embeddings can stay small (a few  \text{\,}\mathrm{kB} ), because embeddings have far lower dimensionality than the input samples. Third, formulating the scenario-specific head as one or more FC layers lets ECL execute within the same NN inference pipeline, requiring only minor control logic to construct the layer. Overall, ECL avoids learning-specific memories and introduces only minor control overhead while relying on standard inference hardware, bringing efficient learning across FSL, CL, ZSL, and ICL to extreme-edge devices.




Furthermore, let us now explain how the ECL framework implements each learning scenario (Fig. 3), by detailing the operation of the embedders and scenario-specific heads.




III-1 FSL Implementation in ECL



For FSL deployment, we use a technique called prototypical networks (PNs) [28].
In PNs, an embedder NN is used to embed the available support samples. A prototype for a new class is then formed by averaging the embeddings from the support samples for that class (Fig. 3(b)).
After embedding, an unknown query sample is then classified as the class of the prototype with the lowest L2 distance to its embedding [28].
To efficiently support PNs in ECL, we employ the equivalent transformation of PNs into weights and biases that parametrize a single FC layer [28]: exact L2-based nearest neighbor classification can then be performed in a single matrix-vector multiplication instead of requiring additional hardware for distance computation, a technique also used in Chameleon [25]. This equivalent FC layer constitutes the scenario-specific head for FSL.






III-2 CL Implementation in ECL



For CL, we largely follow the same procedure as for FSL.
In FSL, however, the equivalent FC layer can be computed instantaneously, as all support data is present at adaptation time.
In CL, on the other hand, we assume that new classes appear over time, denoted as  T\geq 1 , after an initial adaptation phase, denoted as  T=0  (Fig. 3(c)).
Therefore, instead of calculating the FC parameters once and overwriting the previous ones, we append new entries to the PN’s FC parameters over time for each additional class while keeping the previous FC parameters unchanged, thereby alleviating catastrophic forgetting.






III-3 ZSL Implementation in ECL



To perform ZSL in ECL, we use a relation network (RN) [29].
Although PNs also support ZSL [28], we choose an RN since it learns a distance function rather than assuming one (for example, L2 in PNs), which can improve performance for ZSL [29].
Since ZSL uses two data modalities, we require two embedder NNs for the RN (Fig. 3(d)).
The first NN produces support embeddings on a per-class basis to learn from the provided semantic information. This NN can either be a TCN or a multi-layer perceptron (MLP), depending on whether the semantic information is temporal or not. The second NN then produces the embedding for the to-be-classified sample in the target domain.
All embeddings are then concatenated and fed into an MLP, the so-called relation head, for prediction. These last two operations constitute the scenario-specific head for ZSL.
In this way, the two embedder NNs specialize in producing high-quality embeddings in their input domain while the relation head learns to combine this information into a prediction.






III-4 ICL Implementation in ECL



For ICL, the dataflow is slightly different from the previous learning scenarios.
Instead of concatenating support and query samples after the embedding step like in ZSL, we concatenate all samples before processing with the embedder network (Fig. 3(e)). For ZSL, this is not possible as the scenario incorporates two different data types and hence requires two different embedders. For ICL, however, this order reversal has two key implications.
First, it gives the embedder network the ability to directly model relationships between all inputs, instead of the relation head in ZSL. Second, it allows the TCN to produce one output prediction for each input, which is necessary for tasks such as regression or language modeling.
After this joint-embedding step, a single next-output prediction can be calculated using one or more FC layers in an MLP, which forms the scenario-specific head for ICL.








IV Results



This section presents the experimental results from using the ECL framework. First, Section IV-A introduces our hardware test platform. Then, for each learning scenario (Sections IV-B to IV-E), we describe the representative benchmark or dataset used in this work, followed by software results before presenting ECL’s performance when deployed in hardware. Section IV-F finally outlines a synopsis of the obtained results.




IV-A Test Platform



Fig. 4: (a) Simplified architecture overview of Chameleon. The SoC includes a matrix-vector processing element (PE) array which uses 4-bit  \log_{2}  weights for multiplier-free PEs and 4-bit activations. Together with the inference control logic, it forms the SoC’s NN inference data path. (b) Comparison of Chameleon’s configurations per learning scenario, which are implemented by the SoC’s learning controller. (c)-(f) Qualitative illustration of ECL’s execution schedules on Chameleon for FSL, CL, ZSL and ICL respectively. We show per scenario which main module and controller are used over time for the two ECL components. Overall, ECL’s mapping to the SoC can be partitioned in three phases: (i) embedding all support samples for a single way (inner loop), (ii) optionally converting them to prototypical parameters (outer loop), and (iii) using the support embeddings, FC or MLP with the embedded query sample to predict. Dashed brackets indicate inner loop steps, while regular black brackets indicate outer loop steps. Blue brackets indicate the inference phase. Colors in (c)-(f) match the blocks in (a) and components in Fig. 3.


To validate ECL in silicon, we use the Chameleon SoC [25] as our test platform. Chameleon is an NN accelerator optimized for generating and processing dense embeddings from temporal data using TCNs. Fig. 4(a) outlines Chameleon’s architecture. The SoC’s matrix-vector processing element (PE) array uses inference-optimized quantization with 4-bit activations and 4-bit  \log_{2}  weights, to shrink the memory footprint and reduce the multipliers to bit shifters. The NN weights and biases reside in 65 kB and 3.5 kB memories respectively while activations and embeddings share a 2 kB memory. An inference controller manages inference and embedding generation while a separate learning controller handles embedding processing for learning. Fig. 4(b) compares how the latter controller is configured to support each of ECL’s four learning scenarios.




These configurations result in distinct execution schedules. Fig. 4(c)-(f) show how ECL’s two key components map onto Chameleon over time for FSL, CL, ZSL, and ICL respectively.
Additionally, they indicate which main module and controller are used over time.
All schedules execute ECL in three phases, as annotated in Fig. 4(c) for FSL.
First, the TCN embeds a support sample, and the SoC stores the resulting embedding in its activation memory. We call this an inner-loop step, which repeats a number of times dependent on the scenario (see Fig. 4(b)). Second, if the scenario requires it, the stored support embeddings are converted into equivalent prototypical parameters and written to the same weight and bias memories that hold the embedder’s parameters. Together, the first two phases form one outer-loop step, whi
  - rev_ev_b3acd0d7a69318cc2c15ffc5 · wrk_8e48815d937088bdc8caa11b · parsed_415132c8b211f26200bcdd21 [24000, 32000): ch also repeats a a number of times dependent on the scenario. Third, the query sample is embedded and passed to the scenario-specific head, i.e., one or a few FC layers, to make a prediction.
Fig. 4(d) shows these three phases for CL under ECL in a 1-shot use case. At  T=0 , a single-step inner loop and a two-step outer loop learn two ways, enabling inference over those two ways. A single inner and outer loop then learn an additional class, whose weights and bias are appended to the weight and bias memories, enabling inference over three ways.
In contrast, for ZSL (Fig. 4(e)), no parameter conversion is needed, reducing the outer loop to a single step but changing the inner loop step count to the number of ways. After embedding the semantic samples, the semantic embedder is replaced by the query-data embedder. Then, the SoC is ready for inference. For ICL (Fig. 4(f)), all samples are concatenated before processing by the embedder, collapsing both the inner and outer loops to a single step.
These schedules verify a key advantage of our embedder-centric formulation: extensive reuse of the inference data path for both TCN embedding generation and FC-layer computation.
As a result, ECL’s hardware efficiency hinges primarily on how efficiently inference is performed.
Since Chameleon is optimized for processing TCNs, it underpins the learning efficiency results that follow.






IV-B ECL Supports On-the-fly Customization with FSL



We first demonstrate FSL under ECL, where an NN can learn to recognize new classes from only a few labeled examples.




IV-B1 Representative Benchmark



To evaluate the performance of our framework on FSL for classification tasks, we use the popular Omniglot dataset [27].
The dataset consists of a total of 1623 different handwritten characters across a large variety of alphabets, containing 20 sample images per character of  28\times 28  pixels. Since our framework is designed for processing sequential data, we flatten each input image to shape it into a 1D sequence.
We test on Omniglot across the standard evaluation settings of 1, 5-shot and 5, 20-way, as well as 32-way 1-shot.
We choose this dataset as it is widely used across both software and hardware works to measure FSL performance [33, 28, 20, 18].
Hence, Omniglot enables a direct comparison to these previous works.






IV-B2 Software Results



Table Ishows the FSL accuracies across the standard FSL evaluation settings for both the TCN embedder that ECL employs and a commonly used convolutional neural network (CNN) alternative [28, 33].
Compared to the similarly-sized CNN, the TCN incurs a drop of 0.2 to 1.6 accuracy points across all settings.
However, this is acceptable and expected, as neighboring pixels from the original image can be tens of timesteps apart when flattened for the TCN.
Hence, by using a sequential embedder in ECL, we maintain support for learning from image data while we extend support for learning from variable-length sequences across modalities, which we will demonstrate in the remainder of this work.




TABLE I: Accuracy comparison between similarly sized FP32 TCN and CNN across standard evaluation settings for FSL on Omniglot using PNs.



Model	
5-way	
20-way	




	
1-shot	
5-shot	
1-shot	
5-shot	


CNN [28]	
98.8%	
99.7%	
96.0%	
98.9%	


TCN	
97.9%	
99.5%	
94.4%	
98.5%	





Fig. 5: FSL test accuracy comparison on the Omniglot dataset between FSL accelerators that have reported Omniglot results in silicon. We set new accuracy records across all shot-way scenarios, with improvement ranging from 0.5 to 16.6 accuracy points. Missing bars originate from non-reported accuracies. Error bars indicate 95%-confidence intervals for our work. Green annotations indicate accuracy point improvements over the SotA. ∗ indicates the use of an off-chip FP32 embedder.


TABLE II: Comparison to FSL-HDnn [18] on power, latency, model size and FSL area overhead. At iso-frequency, ECL is significantly more efficient, while relaxing latency constraints yields micro-watt level power. Bold indicates best.








FSL-HDnn [18]
This work

Power
 27\text{\,}\mathrm{mW} 
11.6 mW
12.9 µW

Latency
53 ms
0.59 ms
0.54 s

Frequency
100 MHz
100 MHz
100 kHz

Model size
5.5 MB
59 kB

All weights on-chip
✗
✓

FSL logic overhead
25%
0.5%

Total core area
 11.3\text{\,}{\mathrm{mm}}^{2} 
 0.83\text{\,}{\mathrm{mm}}^{2} 










IV-B3 Hardware Demonstration



Fig. 5 compares the FSL accuracies of the ECL framework on Chameleon to those of other silicon designs that perform FSL on Omniglot. These results for FSL were previously reported in [25] and are included here to show the performance of ECL on a representative use case for FSL.
It can be seen that through our framework, we achieve new accuracy records across all shot-way scenarios versus prior works.
When comparing in detail with the FSL-HDnn chip [18] (Table II), which is, to the best of our knowledge, the only other end-to-end work with silicon results on Omniglot, we additionally demonstrate major gains in hardware efficiency.
We find that, at iso-clock-frequency, our framework reduces power by  2.3\times , latency by  90\times , and model size by  93\times .
Furthermore, while FSL-HDnn [18] requires external memory accesses for the NN, we eliminate these in our framework by specifically training a quantized NN that can be stored fully in on-chip SRAM.
In addition, the total silicon area overhead of the hardware required for learning with our framework is only 0.5%, compared to 25% for FSL-HDnn [18]. This stems from FSL-HDnn’s reliance on hyperdimensional computing (HDC) [47], which is significantly more complex than our equivalent FC-layer forward pass and requires dedicated hardware.
By setting new accuracy records while significantly reducing the power, latency, and area, we validate ECL’s ability to efficiently support on-the-fly customization at the edge using FSL.








IV-C ECL Supports Knowledge Accumulation with CL



Second, we demonstrate CL under ECL, where an NN can learn multiple tasks over time without overwriting knowledge of previously learned tasks, unlike with FSL.




IV-C1 Representative Benchmark



To validate the CL capabilities of our framework, we test it with the keyword FSCIL benchmark from the NeuroBench initiative [38].
The dataset consists of 100 spoken keyword classes for pre-training and 100 extra keyword classes for class-incremental CL, all with a duration of 1 s.
This high number of classes combined with the temporal sensory modality of the samples makes the keyword FSCIL benchmark an ideal fit for measuring the CL performance of ECL.
During CL, we follow the original setting and learn the 100 keywords over ten 10-way 5-shot sessions.
To ensure a fair comparison with the baseline models from the original NeuroBench work [38], each  48\text{\,}\mathrm{kHz}  audio sample is pre-processed off-chip into MFCCs.
By requiring a pre-trained model to learn new classes while retaining knowledge of previously learned ones, this benchmark aims to emulate a realistic use case at the edge.






IV-C2 Software Results



Fig. 6: (a) CL accuracy comparison between ECL in software (SW) and in hardware (HW) on Chameleon and the NeuroBench baselines on the keyword FSCIL dataset [38]. While ECL in FP outperforms both baselines after learning 20 new classes, our framework incurs a 4.4 accuracy-point drop compared to the  \sim 96\times  larger M5 baseline after continually learning the full dataset under tight quantization. Shaded areas indicate 95%-confidence intervals. (b) Parameter count, bit width, and total model size comparison between the four models.


Fig. 6shows how the test accuracy varies with an increasing number of classes learned continually compared to two baseline models published in NeuroBench [38]: the M5 CNN [48] and a two-layer recurrent leaky integrate-and-fire (LIF) spiking neural network (SNN).
Compared to the CNN, ECL’s floating-point (FP) NN has a slightly lower accuracy f
  - rev_ev_208a9096027757c8cc0cd604 · wrk_8e48815d937088bdc8caa11b · parsed_415132c8b211f26200bcdd21 [32000, 40000): rom pre-training but starts to outperform it after learning only twenty classes with a final increase of four accuracy points, even though ECL’s NN is  \sim 12\times  smaller.
We postulate that our smaller embedder is forced by its capacity limit to learn more generic, reusable features, leading to a higher accuracy after the novel classes are introduced.
Furthermore, we find that our framework improves significantly over the SNN, even though ECL’s FP NN is  \sim 18.4\times  smaller.
Overall, our framework sets a new standard for CL on the keyword FSCIL dataset at a significant reduction in model size.






IV-C3 Hardware Demonstration



Fig. 6also displays the CL accuracies of the ECL framework when the model is quantized and executed on the Chameleon chip.
The  \sim 8\times  reduced model size of only 58.2 kB, compared to the FP ECL model, results in a drop of 8.4 accuracy points after learning 200 classes. Compared to the  96\times  larger M5 model, our quantized model only incurs a loss of 4.4 accuracy points.
Table III reports the corresponding hardware performance of ECL for CL on this benchmark.
To the best of our knowledge, this is the first work to demonstrate end-to-end fully on-chip CL on the keyword FSCIL dataset from NeuroBench.
The only other end-to-end CL work with silicon results is Clo-HDnn [19]. However, it only supports learning up to 128 classes due to high dimensionality of the used embeddings (1024-8192). Additionally, similar to FSL-HDnn [18], it requires reloading the on-chip weights during inference as it cannot store all weights on-chip, introducing significant additional latency and energy penalties.
ECL addresses both limitations.
First, ECL’s much lower embedding dimension for CL (64) enables  4–32\times  smaller embedding data sizes, so that 200 classes can be stored on-chip using only 6.4 kB.
Second, by compressing ECL’s embedding NN, we can store all model parameters fully on-chip.
Due to being fully end-to-end on-chip, ECL uses only  9.5\text{\,}\mathrm{\SIUnitSymbolMicro W}  on Chameleon for learning and inference while processing the keywords in real time.
By demonstrating the first end-to-end fully on-chip deployment on the NeuroBench keyword FSCIL dataset, we show our framework’s ability to accurately learn 100 new classes with only a few samples and validate how ECL can be used to accumulate knowledge over time at the edge with CL.








IV-D ECL Leverages Semantic Data with ZSL



Third, we demonstrate ZSL under ECL, where an NN learns to recognize new classes from semantic information alone, i.e., without labeled data in the query domain, unlike FSL and CL.




IV-D1 Representative Benchmark



TABLE III: CL performance summary of ECL deployed on Chameleon for the NeuroBench keyword FSCIL dataset.



	
@ 0.73 V,  14.4\text{\,}\mathrm{kHz} 	


Final accuracy (200 classes)	
71.8%	


Latency per sample	
1.0 s (real-time)	


Average power	
 9.5\text{\,}\mathrm{\SIUnitSymbolMicro W} 	


Energy per sample	
 9.5\text{\,}\mathrm{\SIUnitSymbolMicro J} 	


Embedder network size	
58.2 kB	


Total embeddings size (200 classes)	
6.4 kB	





To demonstrate ZSL with our framework, we use the Fluent Speech Commands (FSC) dataset [49]. The FSC dataset consists of 248 unique spoken phrases up to 13 s long, each with a corresponding transcription. Every sentence concerns a single action, object, and location. For example: “Bathroom (location) heat (object) down (action)”. We use 75% of these phrases for training, 10% for validation, and 15% for testing, with no class overlap across splits. To enable ZSL on FSC, we use an MLP to create the semantic transcription embeddings, while a TCN embeds the test audio sample, which is converted to MFCCs beforehand. These embeddings are then combined and passed into the relation head to predict which never-heard-before transcription was spoken. While FSC was originally proposed as a benchmark for spoken language understanding through supervised classification, we adopt it under a zero-shot setting.
In this setup, the semantic zero-shot data are the transcriptions of the to-be-classified sentences.
We opt for this benchmark as there are currently no datasets based on sequential data suitable for zero-shot learning in extreme-edge deployments.






IV-D2 Software Results



Under a 5-way ZSL scenario on FSC, ECL achieves a test accuracy of 80.8% with
FP precision. Since ZSL on FSC is introduced in this paper as a small-scale alternative to existing benchmarks, no direct comparisons currently
exist: Relation Network [29], for instance, demonstrated ZSL using
embedding networks ranging from approximately 10 to 50 million parameters to achieve 84.5% test accuracy on a 10-way task. By
contrast, ECL uses a semantic embedder with only 120k parameters, a test
embedder with 96.7k parameters, and a relation head with 28.6k parameters, making
the total network approximately 40 to  200\times  smaller than those in reference
works.





TABLE IV: ZSL performance of ECL deployed on Chameleon for the FSC dataset. On this dataset, the latency and energy for inference are significantly higher than those for learning. This is due to the large size of the audio sample used for inference compared to the size of the semantic data used for learning.




	
@ 0.73V, 5.8 kHz	


Uses semantic data?	
✓	


5-way accuracy	
60.6%	


Learning power	
 8.2\text{\,}\mathrm{\SIUnitSymbolMicro W} 	


Total learning latency (5 ways)	
383 ms	


Total learning energy (5 ways)	
 3.1\text{\,}\mathrm{\SIUnitSymbolMicro J} 	


Inference power	
 8.0\text{\,}\mathrm{\SIUnitSymbolMicro W} 	


Inference latency (per sample)	
13 s (real-time)1	


Inference energy (per sample)	
 104\text{\,}\mathrm{\SIUnitSymbolMicro J} 	






1 

Processing time matches maximum audio length (13 s); computation averages 16.4 ms/frame, matching one MFCC frame’s duration.











IV-D3 Hardware Demonstration



Table IVreports the performance of ECL for ZSL on the FSC dataset when deployed on Chameleon. To the best of our knowledge, this is the first demonstration of ZSL using semantic data at a  \text{\,}\mathrm{\SIUnitSymbolMicro W}  power budget suitable for the edge. The only other work that performs ZSL in silico with a similar power budget is the work by Liu et al. [50]. In that work, EEG data are used to adapt a seizure-prediction model to unseen patients, enabling learning without requiring seizure recordings from the new patient. However, their approach has three key limitations. First, it does not support semantic data, so it cannot generalize to truly unseen classes: all learned classes were seen during training. Second, it requires replay of data from previous patients, incurring energy-expensive off-chip memory accesses. Third, it relies on backpropagation for learning, requiring 16-bit data widths and incurring a 7% area overhead.
Our proposed ECL framework addresses all of these shortcomings. By leveraging semantic data, ECL enables genuine zero-shot generalization to five previously unseen classes without any replay requirement. In addition, by using an RN as part of ECL for ZSL, we can use inference-level bit widths during learning. Combined, this yields a learning latency of 383 ms to learn five new classes for a total learning energy of  3.1\text{\,}\mathrm{\SIUnitSymbolMicro J} . During inference, we process each sample within its duration to match the audio data rate, by setting the clock frequency to 5.8 kHz, which leads to a real-time inference power of  8.0\text{\,}\mathrm{\SIUnitSymbolMicro W} . While advantageous for tight energy or power constraints, our low-bit-width RN does impact ZSL accuracy, going from 80.8% to 60.6% when quantized.
Two limitations of Chameleon explain this gap: (i) the lack of per-channel scaling support requires both embedder NNs to share a single embedding quantizer (Fig. 7(a)), which leads to a 4.7-point training accuracy drop at 16-bit quantization, and (ii) while 6-bit quantization only loses 5
  - rev_ev_c915a755bdff5da8e97e19a8 · wrk_8e48815d937088bdc8caa11b · parsed_415132c8b211f26200bcdd21 [40000, 48000): .8 points compared to FP32, the 4-bit  \log_{2}  weight format incurs a 19.6-point drop (Fig. 7(b)).
By demonstrating end-to-end ZSL under ECL using semantic data at a  \text{\,}\mathrm{\SIUnitSymbolMicro W}  budget for the first time, we enable learning even when labeled target-domain data are unavailable and add a level of versatility beyond what FSL and CL alone can provide.




Fig. 7: Effect of weight and activation quantization on ZSL accuracy for FSC. (a) Training accuracy at 2k steps. (b) Test accuracy at the checkpoint with the highest validation accuracy. The FP32 bars show the baseline model that initializes all quantized runs. (a) As Chameleon does not support per-channel scaling, both embedder NNs must share a single embedding quantizer. A unique quantizer per NN recovers the FP32 training accuracy at 16 bit, whereas sharing one costs 4.7 accuracy points, although the confidence intervals overlap. (b) Test accuracy increases slightly from 16 to 6 bit but collapses at 4 bit. The 4-bit  \log_{2}  weights supported by Chameleon perform better than standard 4-bit weights, but trail FP32 by 19.6 accuracy points, against 5.8 points for 6-bit quantization. 4-bit  \log_{2}  accuracy here is higher than in Table IV because this ablation uses a larger bias bit width than Chameleon supports. Hyperparameters are identical across runs. Bars show the mean across  n  runs, points individual runs, and error bars 95% confidence intervals.






IV-E ECL Supports Adaptation Beyond Classification with ICL



Fourth, we demonstrate ICL under ECL, where an NN can learn to perform regression or predict the next token in a sequence, going beyond the previous learning scenarios focused only on classification.




IV-E1 Representative Benchmark



To demonstrate ICL under ECL, we use RegBench [51], a dataset designed to assess in-context language learning ability.
The RegBench dataset consists of a collection of problem instances, each represented as a sequence of examples.
All examples within a given instance are sampled from the same probabilistic language [51].
The goal in each example is to predict the next token based on the previous input.
Since, with increasing context length, more examples have been shown, prediction performance should increase.
In this work, we follow the standard setting of the benchmark, with a vocabulary size of twenty tokens and between ten and twenty examples of at most fifty tokens.
This benchmark dataset aims to be simple enough for analysis in small models while still capturing the core characteristics of ICL in large language models.
This makes RegBench a good fit for this work, as we aim to demonstrate our framework’s capabilities at the edge, constrained by limited memory and compute.




Fig. 8: Cumulative ICL test accuracy comparison between ECL in software (SW) and in hardware (HW) on Chameleon and a parameter-matched TF on the RegBench dataset. Accuracy is measured over increasing sequence length for 5k query examples. While our FP model nears the transformer (TF) to within one accuracy point, when quantized, the final accuracy drops by 5.3 points.




IV-E2 Software Results



Fig. 8 shows how the cumulative test accuracy varies with increasing sequence length for both ECL at 133k parameters and a parameter-matched transformer (TF) baseline.
Despite ECL’s TCN model not having direct connections from all to all input tokens, unlike a TF [44], the TCN’s FP accuracy approaches that of the TF within one accuracy point at the 500th token.
This result shows that, at a small scale, ECL achieves near-TF ICL performance while requiring 31 \times  less activation memory storage (9.2 vs. 288 kB) by exploiting the TCN’s dilation-induced sparsity [25].






IV-E3 Hardware Demonstration



Fig. 8shows that the quantized model deployed on Chameleon reduces the cumulative accuracy by
5.3 points compared to ECL in FP at the 500th token.
The quantized network occupies only 66.4 kB, making it suitable for execution on severely memory-constrained
edge devices.
We achieve a latency of 2.15 ms per token and
an average power consumption of 7.83 mW to yield an energy cost of 16.8  \mathrm{\SIUnitSymbolMicro J}  per token at a clock frequency of 100 MHz.
To the best of our knowledge, this is the first demonstration of ICL at a milliwatt power budget.
By showing how ICL can tackle this type of task, we demonstrate how ECL extends beyond plain classification, increasing the framework’s versatility.








IV-F Discussion



Putting together the results in Sections IV-B to IV-E, we identify four common threads. First, while FSL is the only scenario that explicitly requires few labeled samples by definition,
we also demonstrate low-sample regimes for CL (5 samples per class), ZSL (0 samples in the target domain), and ICL (20-sample sequences).
Thus, across all four learning scenarios, ECL remains suitable for edge deployment, where labeled data are inherently scarce [25].
Second, by choosing the TCN as the embedder rather than modality-specific NN architectures, ECL operates across images (FSL on Omniglot), audio (CL and ZSL), and tokens (ICL on RegBench). To the best of our knowledge, no prior work has demonstrated learning across all three modalities on a single device at a micro-to-milliwatt power budget.
Third, since all learning scenarios share the same embedder NN type, and since all scenario-specific embedding processing logic can be incorporated into a single hardware block with only 0.5% area overhead, ECL significantly expands accelerator versatility at minimal added cost.
Fourth, by supporting learning scenarios ranging from FSL to ICL, we support a progression of relaxing assumptions about available data at test time. Namely, FSL and CL assume labeled samples in the target modality while ZSL removes that assumption by substituting these with semantic data. ICL then removes the class structure entirely. This property allows ECL to be matched to the data available in a given use case.




Although above we presented the four learning scenarios as a progression, they are not necessarily mutually exclusive.
For example, combining FSL with CL yields few-shot class-incremental learning (FSCIL) [37], where a model incrementally learns new classes with only a few shots per class. Likewise, combining ZSL with CL gives continual ZSL [52, 53, 54] or lifelong ZSL [55].
More generally, ICL learns next-token prediction tasks, so it is compatible with FSL, CL, and ZSL once they are framed in this format.
One way to do this is to predict a class token given a context of the support embeddings and a query embedding.
However, each of these learning scenarios still requires an embedder network to embed all samples: adding an ICL mechanism on top increases the operation count, latency, and weight storage requirements, an overhead to be considered in light of the target deployment scenario specifications.




Taking a step back, we find that most prior works already rely on a fixed NN embedder for on-chip learning, yet none recognized this commonality explicitly or exploited it for hardware unification. Instead, prior works differentiated themselves by how the embeddings are used and which learning scenario is targeted. For example, SAPIENS [20] and Kim et al. [21] apply L1 distance on top of embeddings for FSL, while FSL-HDnn [18] and Clo-HDnn [19] use HDC [47] on embeddings for FSL and CL respectively. HDC expands embedding dimensionality to encode information, but this requires specialized hardware blocks [18, 19]; by contrast, ECL uses dense embeddings that map directly onto standard matrix-vector PE arrays, removing this overhead. Liu et al. [50] take a different approach and apply BP to update the last two FC layers of a fixed CNN embedder for ZSL.
While each of these choices suit the target scenario well, they prevent the support of additional learning scenarios. Alternatively, Kwon et al. [56] selectively update parts of the full NN with BP, rela

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：比较证据不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_a98cbaaab45d7204a4657ba7: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_f36c46da7ce9bbc61ea76b21: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 3 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 1 次、失败 0 次、未执行 0 项、部分成功 2 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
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

- card_a98cbaaab45d7204a4657ba7：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_f36c46da7ce9bbc61ea76b21：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- Oído: Real-Time Open-Vocabulary Speech Recognition on a $5 Microcontroller without a Neural Accelerator：[https://arxiv.org/pdf/2610.13447](https://arxiv.org/pdf/2610.13447)
- Versatile On-device Adaptation at the Edge by Unifying Few-shot, Zero-shot, Continual, and In-context Learning：[https://arxiv.org/pdf/2607.29353](https://arxiv.org/pdf/2607.29353)
- MALEFA: Multi-grAnularity Learning and Effective False Alarm Suppression for Zero-shot Keyword Spotting：[https://arxiv.org/pdf/2604.03689](https://arxiv.org/pdf/2604.03689)
- GIVE-KWS: Gated Injection of Visual Evidence for Noise-Robust Query-by-Example Keyword Spotting：[https://arxiv.org/pdf/2610.07046](https://arxiv.org/pdf/2610.07046)
- Chameleon: A Multiplier-Free Temporal Convolutional Network Accelerator for End-to-End Few-Shot and Continual Learning from Sequential Data：[https://arxiv.org/pdf/2505.24852](https://arxiv.org/pdf/2505.24852)
- PhonMatchNet: Phoneme-Guided Zero-Shot Keyword Spotting for User-Defined Keywords：[https://arxiv.org/pdf/2308.16511](https://arxiv.org/pdf/2308.16511)
- Discriminative Axis, Not Data Volume: What a Contrastive Corpus Teaches an Audio Embedding：[https://arxiv.org/pdf/2608.01560](https://arxiv.org/pdf/2608.01560)
- Boosting keyword spotting through on-device learnable user speech characteristics：[https://arxiv.org/pdf/2403.07802](https://arxiv.org/pdf/2403.07802)
- Open-vocabulary Keyword-spotting with Adaptive Instance Normalization：[https://arxiv.org/pdf/2309.08561](https://arxiv.org/pdf/2309.08561)
- Adaptive Blind Super-Resolution Network for Spatial-Specific and Spatial-Agnostic Degradations：[https://arxiv.org/pdf/2506.07705](https://arxiv.org/pdf/2506.07705)
- CTC-aligned Audio-Text Embedding for Streaming Open-vocabulary Keyword Spotting：[https://arxiv.org/pdf/2406.07923](https://arxiv.org/pdf/2406.07923)
- RefineStyle: Dynamic Convolution Refinement for StyleGAN：[https://arxiv.org/pdf/2410.06104](https://arxiv.org/pdf/2410.06104)
- Learning Audio-Text Agreement for Open-vocabulary Keyword Spotting：[https://arxiv.org/pdf/2206.15400](https://arxiv.org/pdf/2206.15400)
- ADWPNAS: Architecture-Driven Weight Prediction for Neural Architecture Search：[https://arxiv.org/pdf/2003.01335](https://arxiv.org/pdf/2003.01335)
- Hypernetwork Knowledge Graph Embeddings：[https://arxiv.org/pdf/1808.07018](https://arxiv.org/pdf/1808.07018)
- HyperNetworks with statistical filtering for defending adversarial examples：[https://arxiv.org/pdf/1711.01791](https://arxiv.org/pdf/1711.01791)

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
