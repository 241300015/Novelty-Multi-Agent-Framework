# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | MUSIC TRANSFORMER:GENERATING MUSIC WITH LONG-TERM STRUCTURE |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T07:33:52+00:00 |
| 材料所属时间 | 2026-11-30T07:22:03+00:00 至 2026-11-30T07:33:52+00:00 |
| 查新范围 | 论文相关技术领域 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# MUSIC TRANSFORMER:GENERATING MUSIC WITH LONG-TERM STRUCTURE
Cheng-Zhi Anna Huang<sup>∗</sup> Ashish Vaswani Jakob Uszkoreit Noam Shazeer
Ian Simon Curtis Hawthorne Andrew M. Dai Matthew D. Hoffman
Monica Dinculescu Douglas Eck
Google Brain
## ABSTRACT
Music relies heavily on repetition to build structure and meaning. Self-reference occurs on multiple timescales, from motifs to phrases to reusing of entire sections of music, such as in pieces with ABA structure. The Transformer (Vaswani et al., 2017), a sequence model based on self-attention, has achieved compelling results in many generation tasks that require maintaining long-range coherence. This suggests that self-attention might also be well-suited to modeling music. In musical composition and performance, however, relative timing is critically important. Existing approaches for representing relative positional information in the Transformer modulate attention based on pairwise distance (Shaw et al., 2018). This is impractical for long sequences such as musical compositions since their memory complexity for intermediate relative information is quadratic in the sequence length. We propose an algorithm that reduces their interm

---

## 二、项目科学技术要点

- 提出一种内存高效的相对位置自注意力计算方法：先将查询向量与相对位置嵌入直接相乘，再通过 skewing 重排相对距离索引，使其对应到查询—键位置索引，从而避免构造逐查询—键对的相对嵌入中间张量，将中间内存复杂度由 O(L²D) 降至 O(LD)。
- 将相对注意力扩展为利用音乐事件属性之间的成对关系，在序列位置距离之外，为音高等属性学习独立的相对嵌入，并将相对时间与音高关系纳入注意力 logits，以捕捉音乐中的关系信息。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s12-r1-budget420 |
| 输入来源 | mineru |
| 页数 | 14 |
| 参考文献数量 | 1 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出一种内存高效的相对位置自注意力计算方法：先将查询向量与相对位置嵌入直接相乘，再通过 skewing 重排相对距离索引，使其对应到查询—键位置索引，从而避免构造逐查询—键对的相对嵌入中间张量，将中间内存复杂度由 O(L²D) 降至 O(LD)。 | We propose a memory-efficient relative positional self-attention method that directly multiplies queries by relative position embeddings and then uses skewing to map relative-distance indices to query-key position indices, avoiding the intermediate tensor of pairwise relative embeddings and reducing intermediate memory complexity from O(L²D) to O(LD). |
| NP-2 | 将相对注意力扩展为利用音乐事件属性之间的成对关系，在序列位置距离之外，为音高等属性学习独立的相对嵌入，并将相对时间与音高关系纳入注意力 logits，以捕捉音乐中的关系信息。 | We extend relative attention to use pairwise relations between musical-event attributes: in addition to sequence-position distance, separate relative embeddings are learned for attributes such as pitch, and relative timing and pitch relations are incorporated into the attention logits to capture relational information in music. |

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
  - `(all:"relative positional self-attention" OR all:"relative position representations") AND (all:"skewing relative positions" OR all:"relative shift")`（arxiv；执行失败）
  - `(all:"relative shift" OR all:"skewing") AND (all:"relative position attention" OR all:"relative positional encoding")`（arxiv；not_run）
  - `(all:"linear attention" OR all:"memory efficient attention") AND (all:"relative positional encoding" OR all:"positional bias")`（arxiv；not_run）
- **NP-2**
  - `all:"relative attention" AND (all:"music modeling" OR all:"symbolic music")`（arxiv；有命中）
  - `(all:"relative position representations" OR all:"relative position bias") AND (all:"relation-aware attention" OR all:"relational attention")`（arxiv；零命中）
  - `(all:"music modeling" OR all:"symbolic music") AND (all:"pitch interval" OR all:"inter-onset interval" OR all:"relative timing")`（arxiv；有命中）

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

记录 1 轮检索计划，生成 8 张原始证据卡；Validator 通过 7 张，报告采用 7 张，拒绝 1 张。

### 6.2 相关文献

### card_61348f09a88878893d948231 · A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling

- 查新点：NP-2
- 主要贡献：提出面向符号音乐的 Fundamental Music Embedding（FME），以带可训练偏置的正弦编码共同表示音乐事件的绝对属性与相对属性，并显式保留平移不变性等音乐性质；进一步提出 RIPO 注意力，将相对索引、音高和起音关系纳入注意力计算，并结合基于起音与节拍的位置编码。实验报告该模型在单声部旋律补全及下游音乐生成任务中的表现。
- 相关性：0.96
- 置信度：0.99
- 来源：
  - A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling：10.1609/aaai.v37i4.25635
    - 引文：In this paper, we introduce the Fundamental Music Embedding (FME), a domain-knowledge-inspired embedding space within which the embeddings of musical tokens (e.g., pitch) and their relative embeddings (e.g., interval) co-exist and the fundamental music properties are preserved explicitly. Inspired by the distance-aware and easy-to-transpose property of the position encoding (PE) function (Vaswani et al. 2017), we utilize the deterministic sinusoidal encoding (SE) function of the PE as the backbone of the FME and propose to add trainable biases to the SE such that the FME spaces of different types of SMTs (e.g., pitch, duration) and the relative embeddings (e.g., interval and time shift) can be easily distinguished. We further take advantage of the FME and propose a novel attention
    - 位置：artifact parsed_abc5efe973ceaf26134d0330 chars:7585-8376
  - A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling：10.1609/aaai.v37i4.25635
    - 引文：In this section, we formulate a novel attention mechanism calibrated to symbolic music modeling which incorporates explicit relative index, pitch and onset in the attention calculation (RIPO attention). The current proposed architecture supports monophonic music and we aim to extend this to a polyphonic setting in the future. The architecture of the RIPO attention layer is shown in Figure 2. Compared to a multi-head attention layer or relative global attention layer, the RIPO attention layer is improved in 2 ways: 1. To better reflect the nature of the onset-and-beat based symbolic music data, two additional positional encodings (PE) based on onset and beat attribute have been added in addition to the original index-based positional encoding. 2. To better reflect the implicit structure of
    - 位置：artifact parsed_abc5efe973ceaf26134d0330 chars:19985-20784
  - A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling：10.1609/aaai.v37i4.25635
    - 引文：The RIPO attention calculation is defined in Equation 9-11. The relative attention logits:  S_{rel}^{P}  and  S_{rel}^{O}  for pitch and onset are obtained in Equation 9-10.  FMS_{P}  and  FMS_{O}  are two different types of relative embeddings for relative pitch and onset which can be directly inferred from their respective FME space.  \boldsymbol{W^{rp}}  and  \boldsymbol{W^{ro}}  are 2 trainable linear layers and are applied to the relative pitch and onset embeddings respectively. The output of the attention layer is defined in Equation 11 where we inherit the skewing operation to calculate the relative index embedding:  S_{rel}^{i}  from Huang et al. (2019).  D_{h}  represents the number of hidden dimensions per attention head (Vaswani et al. 2017).
    - 位置：artifact parsed_abc5efe973ceaf26134d0330 chars:22718-23481
  - A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling：10.1609/aaai.v37i4.25635
    - 引文：In our extensive experiments, our proposed model: RIPO transformer which utilizes FME and RIPO attention outperforms the state-of-the-art (SOTA) transformers (i.e., music transformer and linear transformer) equipped with various embedding methods in a melody completion task in terms of cross-entropy loss. In a downstream music generation task, our proposed RIPO transformer successfully tackles the notorious degeneration problem. The music generated by the RIPO transformer also outperforms those generated by the baseline models in both subjective and objective evaluations.
    - 位置：artifact parsed_abc5efe973ceaf26134d0330 chars:8505-9083

### card_1eb945faf519f6aff4095d37 · Moonbeam: A MIDI Foundation Model Using Both Absolute and Relative Music Attributes

- 查新点：NP-2
- 主要贡献：提出 Moonbeam，一种面向符号音乐的 MIDI 基础模型，结合可处理多种 MIDI 数据的 tokenization 方法与多维相对注意力（MRA），在多个音乐属性维度编码绝对和相对信息，并用于下游音乐理解与条件生成任务。
- 相关性：0.88
- 置信度：0.96
- 来源：
  - Moonbeam: A MIDI Foundation Model Using Both Absolute and Relative Music Attributes：https://arxiv.org/pdf/2505.15559
    - 引文：To address these, we present Moonbeam, a transformer-based foundational model for symbolic music. It leverages a novel, efficient, and generalizable tokenizer and Multidimensional Relative Attention (MRA), a novel attention mechanism proposed to incorporate music-domain inductive biases. More specifically, our tokenizer is able to tokenize a wide range of MIDI data, including performance and score data, single and multi-instrument data, while maintaining compact sequence lengths. Moreover, MRA encodes both absolute and relative positional information in a multi-dimensional space. In contrast, in RoPE [22], relative positional information is only calculated in a 1-dimensional space (i.e., token indices). In our case, each music token resides in a 5-dimensional space, representing onset
    - 位置：artifact parsed_6a3d2f33ea602b5eea7faa01 chars:3700-4495
  - Moonbeam: A MIDI Foundation Model Using Both Absolute and Relative Music Attributes：https://arxiv.org/pdf/2505.15559
    - 引文：In our proposed MRA, we extend RoPE to encode relative positional information beyond 1-D. We first define the position of an event at position index  t  in the event sequence as  v(t)=(v_{1}(t),...,v_{N}(t)) , where  N  denotes the number of intrinsic dimensions and  v_{g}  represents orthogonal decompostion of the position along the  g -th dimension. In the 1-D case where  N=1  and  v(t)=t , all attention heads are rotated by  t\theta  as in Equation 1 and 2. To extend this into higher dimensions while still preserving relative positional information along each axis, we partition all attention heads into groups and rotate each group using orthogonal decompositions of  v . More specifically, given the input tensor  \mathbf{X}\in\mathbb{R}^{l\times d} , where  l  is the sequence length and
    - 位置：artifact parsed_6a3d2f33ea602b5eea7faa01 chars:17830-18629
  - Moonbeam: A MIDI Foundation Model Using Both Absolute and Relative Music Attributes：https://arxiv.org/pdf/2505.15559
    - 引文：In our specific case for music, each event  x  resides in a 5-dimensional (5-D) space ( N=5 ) with each dimension representing onset, duration, octave, pitch class and velocity, respectively. We set  G=6  (the extra head group comes from the instrument attribute  i ) and we set  v_{g}(t)  as below. With MRA, Moonbeam can encode both absolute and relative music information within the 5-D space for all music attributes. Our approach is inherently different from existing transformer architectures for music [40, 14, 26, 10, 16, 7, 8] where each token’s position is defined by its position index in the input sequence, which lacks clear musical meaning.
    - 位置：artifact parsed_6a3d2f33ea602b5eea7faa01 chars:20911-21565

### card_858aa71e55138d3b92cba705 · PJ-RoPE: A Fourier-Jet-Affine Position Space for Relative Attention

- 查新点：NP-2
- 主要贡献：提出 PJ-RoPE，将注意力中的相对位置机制组织为可学习的 Fourier-Jet-Affine 位置空间，并用该框架分析任务层面的 sector 选择；还区分标量偏置核与精确旋转特征变换，并提出相关诊断与稳定化方法。
- 相关性：0.48
- 置信度：0.91
- 来源：
  - PJ-RoPE: A Fourier-Jet-Affine Position Space for Relative Attention：https://arxiv.org/pdf/2606.05345
    - 引文：We organize relative-position mechanisms in attention as a learnable Fourier-Jet-Affine position space. The starting point is lag-shift dynamics: a relative-position kernel is a response function of the lag \(d=i-j\), and the one-step shift \((Ef)(d)=f(d+1)\) gives a compact classification of finite structured responses through constant-coefficient difference modules. In this view, RoPE supplies simple Fourier roots, Jordan-RoPE thickens these roots into finite Fourier jets, and ALiBi supplies the repeated unit-root affine direction. NTK-aware RoPE scaling fits the same structure as a spectral flow of simple Fourier roots: moving the frequency grid generates first Fourier-jet tangent directions, while higher Taylor directions generate higher jets. PJ-RoPE makes these jet directions
    - 位置：artifact abs_7c4dc8251bd0fb907ae2d5f0 chars:0-792
  - PJ-RoPE: A Fourier-Jet-Affine Position Space for Relative Attention：https://arxiv.org/pdf/2606.05345
    - 引文：explicit and learnable, and uses the resulting space to measure task-level sector selection. The framework separates scalar PJ-bias kernels from exact PJ-rotary feature transforms, introduces sector-gate, effective-mass, functional-energy, and leave-one-order-out diagnostics, and stabilizes high-order coordinates with LC/rapidity compactification. Controlled probes recover designed sectors; synthetic teachers show trainable use; small byte-level language runs favor NTK-aware RoPE plus affine recency; symbolic music-token streams keep LC/affine variants strong with measurable high-order corrections; and LC diagnostics quantify the stability-resolution tradeoff.
    - 位置：artifact abs_7c4dc8251bd0fb907ae2d5f0 chars:793-1461

### card_331c09c0ee8e19338ec4b841 · Evaluating Interval-based Tokenization for Pitch Representation in Symbolic Music Analysis

- 查新点：NP-2
- 主要贡献：提出用于符号音乐分析的通用音程式分词框架，并在三项音乐分析任务上评估，报告该分词方式可提升模型表现并促进可解释性。
- 相关性：0.82
- 置信度：0.96
- 来源：
  - Evaluating Interval-based Tokenization for Pitch Representation in Symbolic Music Analysis：https://arxiv.org/pdf/2501.04630
    - 引文：Symbolic music analysis tasks are often performed by models originally developed for Natural Language Processing, such as Transformers. Such models require the input data to be represented as sequences, which is achieved through a process of tokenization. Tokenization strategies for symbolic music often rely on absolute MIDI values to represent pitch information. However, music research largely promotes the benefit of higher-level representations such as melodic contour and harmonic relations for which pitch intervals turn out to be more expressive than absolute pitches. In this work, we introduce a general framework for building interval-based tokenizations. By evaluating these tokenizations on three music analysis tasks, we show that such interval-based tokenizations improve model
    - 位置：artifact abs_fb0cc46703b5ddf6cbcb94e7 chars:0-793
  - Evaluating Interval-based Tokenization for Pitch Representation in Symbolic Music Analysis：https://arxiv.org/pdf/2501.04630
    - 引文：performances and facilitate their explainability.
    - 位置：artifact abs_fb0cc46703b5ddf6cbcb94e7 chars:794-843

### card_58d56ad2be90641b34257c66 · Event-Based Token Sequences for Audio-Conditioned Music-Game Level Modeling

- 查新点：NP-2
- 主要贡献：提出一种用于音乐游戏关卡生成的事件级 token 序列建模方法，将任务表述为多模态序列到序列问题，并以 Transformer 生成交替的游戏事件与节拍位移 token，显式表示动作及其在节拍空间中的相对时间。
- 相关性：0.78
- 置信度：0.98
- 来源：
  - Event-Based Token Sequences for Audio-Conditioned Music-Game Level Modeling：10.1145/3805622.3810623
    - 引文：Procedural generation of music game levels is an exciting yet challenging problem, as levels must translate musical structure into interactive sequences of timed gameplay events. Most existing approaches formulate this task by frame-based representations, dividing audio into uniform time grids and predicting events at each frame. This makes gameplay events implicit across many frames. As a result, it is hard to describe event-level timing relations and longer-range structure found in human-authored levels. We use procedural generation as a practical setting to study how musical cues map to interactive event sequences. Inspired by event-based symbolic music modeling, we propose a token-level sequence formulation that casts level generation as a multimodal sequence-to-sequence problem.
    - 位置：artifact abs_27512e6f54e5baccb5d6a7bb chars:0-794
  - Event-Based Token Sequences for Audio-Conditioned Music-Game Level Modeling：10.1145/3805622.3810623
    - 引文：Conditioned on an audio excerpt and level metadata, the model generates a token sequence alternating gameplay-event and beat-shift tokens. This explicitly represents actions and their relative timing in beat space. Based on this formulation, we build a Transformer model. It outperforms representative frame-level baselines under event-level evaluation. It also enables systematic analysis of how audio supports rhythm-aligned event prediction beyond metadata conditioning.
    - 位置：artifact abs_27512e6f54e5baccb5d6a7bb chars:795-1268

### card_ce9d54750da69d80f33ce1f7 · ShrutiSense: Microtonal Modeling and Correction in Indian Classical Music

- 查新点：NP-2
- 主要贡献：提出 ShrutiSense，一种面向印度古典音乐的符号音高处理系统，使用 Shruti 感知有限状态转换器进行音高序列校正，并使用受 raga 语法约束的隐马尔可夫模型补全缺失旋律值。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - ShrutiSense: Microtonal Modeling and Correction in Indian Classical Music：https://arxiv.org/pdf/2508.01498
    - 引文：Indian classical music relies on a sophisticated microtonal system of 22 shrutis (pitch intervals), which provides expressive nuance beyond the 12-tone equal temperament system. Existing symbolic music processing tools fail to account for these microtonal distinctions and culturally specific raga grammars that govern melodic movement. We present ShrutiSense, a comprehensive symbolic pitch processing system designed for Indian classical music, addressing two critical tasks: (1) correcting westernized or corrupted pitch sequences, and (2) completing melodic sequences with missing values. Our approach employs complementary models for different tasks: a Shruti-aware finite-state transducer (FST) that performs contextual corrections within the 22-shruti framework and a grammar-constrained
    - 位置：artifact abs_3ede800873c16737c0f75d5c chars:0-794
  - ShrutiSense: Microtonal Modeling and Correction in Indian Classical Music：https://arxiv.org/pdf/2508.01498
    - 引文：Shruti hidden Markov model (GC-SHMM) that incorporates raga-specific transition rules for contextual completions. Comprehensive evaluation on simulated data across five ragas demonstrates that ShrutiSense (FST model) achieves 91.3% shruti classification accuracy for correction tasks, with example sequences showing 86.7-90.0% accuracy at corruption levels of 0.2 to 0.4. The system exhibits robust performance under pitch noise up to +/-50 cents, maintaining consistent accuracy across ragas (90.7-91.8%), thus preserving the cultural authenticity of Indian classical music expression.
    - 位置：artifact abs_3ede800873c16737c0f75d5c chars:795-1381

### card_e1a8ed57f7df799ced749b55 · Improving BERT for Symbolic Music Understanding Using Token Denoising and Pianoroll Prediction

- 查新点：NP-2
- 主要贡献：提出用于符号音乐理解的预训练 BERT 类模型，设计 token correction（对受噪声污染的音符 token 进行去噪）和 pianoroll prediction（从受污染的音符 token 预测小节级及局部 pianoroll 表征）两种预训练目标，并构建涵盖 12 项下游任务的基准。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - Improving BERT for Symbolic Music Understanding Using Token Denoising and Pianoroll Prediction：https://arxiv.org/pdf/2507.04776
    - 引文：We propose a pre-trained BERT-like model for symbolic music understanding that achieves competitive performance across a wide range of downstream tasks. To achieve this target, we design two novel pre-training objectives, namely token correction and pianoroll prediction. First, we sample a portion of note tokens and corrupt them with a limited amount of noise, and then train the model to denoise the corrupted tokens; second, we also train the model to predict bar-level and local pianoroll-derived representations from the corrupted note tokens. We argue that these objectives guide the model to better learn specific musical knowledge such as pitch intervals. For evaluation, we propose a benchmark that incorporates 12 downstream tasks ranging from chord estimation to symbolic genre
    - 位置：artifact abs_b8290905eb325fe196427571 chars:0-789
  - Improving BERT for Symbolic Music Understanding Using Token Denoising and Pianoroll Prediction：https://arxiv.org/pdf/2507.04776
    - 引文：classification. Results confirm the effectiveness of the proposed pre-training objectives on downstream tasks.
    - 位置：artifact abs_b8290905eb325fe196427571 chars:790-900

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 0 | 0 Card |
| NP-2 | 7 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 0 |
| NP-2 | T-1 | completed | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 8 | 8 | 12 |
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
| card_51879e183f5ceb64fde0862f | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |
| NP-2 | reviewed | partially_novel | 现有卡片中，最直接相关的单篇文献《A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling》已披露相对音高与起音关系嵌入，并将其与相对索引项组合用于注意力 logits；因此，利用音乐事件属性关系扩展相对注意力的核心思路并非全无先例。该文对时间关系是否按六分音符间隔编码、以及时间信号是否加入第一层注意力，现有判断均未确认。其余文献分别涉及多维 RoPE、相对位置机制、音程分词或节拍位移等相关方向，但卡片判断对本查新点的具体嵌入与 logits 组合机制多为 unknown，不能据此认定存在或不存在这些特征。现有证据也未显示单篇参考文献披露了目标所述全部特征组合；但关键细节仍未核实，故只能作部分新颖性判断，不能将未提及或材料不足视为已证实差异。 | — | 0 | 11 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_61348f09a88878893d948231 | completed | usable | 已读材料包括摘要、相关工作及方法部分，足以比较该文的 FME/FMS 相对属性表示和 RIPO 注意力机制：文中明确给出音高、起音相对嵌入及其注意力 logits，并将其与相对索引项组合。已读内容未确认起音关系信号是否加入第一层注意力；此外，文中相对时间量以起音差表示，未确认其是否按六分音符数编码。 |
| card_1eb945faf519f6aff4095d37 | completed | usable | 已读摘要、引言及方法部分，足以确认 Moonbeam 的 MRA 将 RoPE 扩展到多维音乐属性空间，按维度分组旋转注意力头，并在注意力计算中编码各维度的相对位置信息；方法还明确列出 onset、duration、octave、pitch class、velocity 等维度。已读材料未确认其采用分别学习的时间间隔与音高区间相对嵌入，也未确认将这些关系项与序列位置相对项相加到 logits；其描述的 MRA 使用预定义旋转常数且不增加可训练参数。已读材料亦未说明额外时间关系信号加入第一层注意力的机制。 |
| card_858aa71e55138d3b92cba705 | completed | partially_usable | 已读材料为该文摘要，确认其将注意力中的相对位置机制组织为可学习的 Fourier-Jet-Affine 位置空间，并提及符号音乐 token 流实验；但摘要未说明是否学习独立的时间间隔与音高区间嵌入、是否将这些关系项与序列位置项组合进相对注意力 logits，也未说明时间关系信号是否加入第一层注意力。因此可用于确认其研究相对位置机制及音乐序列背景，不能据此确认这些具体机制。 |
| card_331c09c0ee8e19338ec4b841 | completed | partially_usable | 已读摘要确认该文提出音程式分词框架，并报告其在三项音乐分析任务中的评估结果；这可用于比较其对音高关系表示的关注。摘要未说明相对时间或音高间隔的独立相对嵌入、注意力 logits 的构成，或时间关系信号是否加入第一层注意力，因此这些机制仍无法由当前已读材料判断。 |
| card_58d56ad2be90641b34257c66 | completed | partially_usable | 已读材料为该文摘要，能够确认其采用交替的游戏事件与节拍位移 token，并以此显式表示动作及其节拍空间中的相对时间；但摘要未说明相对时间或音高间隔的独立嵌入、相对注意力 logits 的构成，也未说明第一层注意力的时间关系信号。可用于有限比较，相关注意力机制仍需正文核实。 |
| card_ce9d54750da69d80f33ce1f7 | completed | partially_usable | 已读摘要可确认 ShrutiSense 处理印度古典音乐的微分音音高序列校正与旋律补全，并采用 Shruti 感知有限状态转换器及受 raga 规则约束的隐马尔可夫模型。摘要未说明相对时间或音高间隔的独立相对嵌入、相对注意力 logits 的构成，或第一层注意力中的时间关系信号；因此只能用于有限的任务与方法概述比较，不能据此判断这些机制在全文中是否存在。 |
| card_e1a8ed57f7df799ced749b55 | completed | partially_usable | 已读摘要说明该文提出 token correction 与 pianoroll prediction 两种预训练目标，并称其有助于学习包括音高区间在内的音乐知识；这可用于有限比较其音乐知识学习目标。摘要未说明相对时间或音高间隔的独立相对嵌入、相对注意力 logits 的构成，或第一层注意力中的时间关系信号，因此这些机制仍需正文材料核实。 |

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | unavailable | passed | — |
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
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 3：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 3：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 3：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 3：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors, year | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 3：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| provider.request | NP-1；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-1；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-1；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-1；T-1 | execution.unknown | A tool operation failed; successful observations from this task remain available. | incomplete | manual |
| — | NP-1；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-1 | evidence.missing | stop | not_requested | — | Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 评审所需材料不足，尚不能作出新颖性判断

提出一种内存高效的相对位置自注意力计算方法：先将查询向量与相对位置嵌入直接相乘，再通过 skewing 重排相对距离索引，使其对应到查询—键位置索引，从而避免构造逐查询—键对的相对嵌入中间张量，将中间内存复杂度由 O(L²D) 降至 O(LD)。

**Reviewer 裁定：** 评审所需材料不足，尚不能作出新颖性判断  
**裁定理由：** —  
**置信度：** —  
**报告摘要：** 本次查新未得到有效证据。  
**未完成原因：** 评审所需材料不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - 无

**原文核验证据：**
  - 无

### NP-2 · 部分新颖

将相对注意力扩展为利用音乐事件属性之间的成对关系，在序列位置距离之外，为音高等属性学习独立的相对嵌入，并将相对时间与音高关系纳入注意力 logits，以捕捉音乐中的关系信息。

**Reviewer 裁定：** 部分新颖  
**裁定理由：** 现有卡片中，最直接相关的单篇文献《A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling》已披露相对音高与起音关系嵌入，并将其与相对索引项组合用于注意力 logits；因此，利用音乐事件属性关系扩展相对注意力的核心思路并非全无先例。该文对时间关系是否按六分音符间隔编码、以及时间信号是否加入第一层注意力，现有判断均未确认。其余文献分别涉及多维 RoPE、相对位置机制、音程分词或节拍位移等相关方向，但卡片判断对本查新点的具体嵌入与 logits 组合机制多为 unknown，不能据此认定存在或不存在这些特征。现有证据也未显示单篇参考文献披露了目标所述全部特征组合；但关键细节仍未核实，故只能作部分新颖性判断，不能将未提及或材料不足视为已证实差异。  
**置信度：** 0.68  
**报告摘要：** 已有研究将音乐事件的相对属性用于注意力建模。《A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling》提出 RIPO attention，将相对音高、起音关系与相对索引项共同用于注意力 logits，已涉及本查新点的核心思路；但现有材料未确认其时间关系是否按六分音符间隔编码，也未确认时间信号是否加入第一层注意力。其他文献还涉及多维音乐属性相对注意力、音程式分词及节拍位移等相关方向，但不足以确认目标所述具体嵌入与 logits 组合。综合而言，该点具有部分新颖性；现有证据未显示单篇文献披露全部特征组合，但关键细节尚未核实。  
**未完成原因：** —  
**高度相关 Work：**
  - wrk_aaad7d804f31f03e627b6df9：已读材料包括摘要、相关工作及方法部分，足以比较该文的 FME/FMS 相对属性表示和 RIPO 注意力机制：文中明确给出音高、起音相对嵌入及其注意力 logits，并将其与相对索引项组合。已读内容未确认起音关系信号是否加入第一层注意力；此外，文中相对时间量以起音差表示，未确认其是否按六分音符数编码。
F1：原文定义 FMS 为相对属性嵌入，并在注意力中使用相对音高与起音差的嵌入；因此确认了音高间隔和时间／起音关系的相对嵌入机制。但已读内容未确认时间关系具体表示相隔的六分音符数，故仅属部分披露。
F2：原文公式将相对索引项、相对音高项和相对起音项相加后用于注意力 logits，明确披露了该组合机制。
F3：已读方法部分说明相对起音嵌入参与注意力计算，但未说明该信号是否加入第一层注意力，因而不足以判断这一层级条件。 (cards: card_61348f09a88878893d948231)
  - wrk_33efe46a522b0be4488cb96d：已读摘要、引言及方法部分，足以确认 Moonbeam 的 MRA 将 RoPE 扩展到多维音乐属性空间，按维度分组旋转注意力头，并在注意力计算中编码各维度的相对位置信息；方法还明确列出 onset、duration、octave、pitch class、velocity 等维度。已读材料未确认其采用分别学习的时间间隔与音高区间相对嵌入，也未确认将这些关系项与序列位置相对项相加到 logits；其描述的 MRA 使用预定义旋转常数且不增加可训练参数。已读材料亦未说明额外时间关系信号加入第一层注意力的机制。
F1：原文说明 MRA 以预定义旋转常数对分组注意力头进行多维 RoPE 旋转，并以 onset、duration、octave、pitch class、velocity 等作为维度；但未确认分别学习表示六分音符间隔和成对音高区间的相对嵌入，故不足以判断该具体机制。
F2：原文确认 MRA 将各维度的位置分解用于查询和键的旋转，并据此计算注意力分数；但没有说明在 logits 中组合序列索引相对项与独立的时间、音高关系项，因此不足以判断所述组合机制。
F3：已读方法描述了多维相对注意力及其用于控制序列的相对 onset 计算，但未说明额外时间关系信号是否加入第一层注意力；相关层级机制仍无法确认。 (cards: card_1eb945faf519f6aff4095d37)
  - wrk_8c45929e820e40f4a3c3a6d5：已读材料为该文摘要，确认其将注意力中的相对位置机制组织为可学习的 Fourier-Jet-Affine 位置空间，并提及符号音乐 token 流实验；但摘要未说明是否学习独立的时间间隔与音高区间嵌入、是否将这些关系项与序列位置项组合进相对注意力 logits，也未说明时间关系信号是否加入第一层注意力。因此可用于确认其研究相对位置机制及音乐序列背景，不能据此确认这些具体机制。
F1：摘要说明其位置空间可学习，并以相对位置核描述 lag，但未确认分别针对时间间隔和音高区间学习嵌入，也未给出六分音符距离或成对音高区间的表示机制；这些必要条件无法判断。
F2：摘要提及相对位置核及 PJ-bias、PJ-rotary 机制，但未说明相对注意力 logits 是否组合序列位置项与时间、音高关系项，故该组合关系无法判断。
F3：摘要未说明额外时间关系信号是否加入第一层注意力，也未描述相应层级配置，故无法判断该特征。 (cards: card_858aa71e55138d3b92cba705)
  - wrk_e31e01cb620170a097a56dec：已读摘要确认该文提出音程式分词框架，并报告其在三项音乐分析任务中的评估结果；这可用于比较其对音高关系表示的关注。摘要未说明相对时间或音高间隔的独立相对嵌入、注意力 logits 的构成，或时间关系信号是否加入第一层注意力，因此这些机制仍无法由当前已读材料判断。
F1：摘要称该文提出音程式分词，并指出音程较绝对音高更能表达旋律轮廓与和声关系；但未说明分别学习相对时间和成对音高区间嵌入，也未确认六分音符间隔等必要表示条件。
F2：摘要仅描述音程式分词及其评估，没有说明相对注意力 logits 是否组合序列位置项与时间、音高关系项，故该机制无法判断。
F3：摘要未提及将额外时间关系信号加入第一层注意力，也未描述相关注意力层机制，因此无法确认该特征。 (cards: card_331c09c0ee8e19338ec4b841)
  - wrk_cd402d78bb2076d71253f2c4：已读材料为该文摘要，能够确认其采用交替的游戏事件与节拍位移 token，并以此显式表示动作及其节拍空间中的相对时间；但摘要未说明相对时间或音高间隔的独立嵌入、相对注意力 logits 的构成，也未说明第一层注意力的时间关系信号。可用于有限比较，相关注意力机制仍需正文核实。
F1：摘要确认 beat-shift tokens 显式表示事件在节拍空间中的相对时间，支持其具有事件时间表示；但未说明为相对时间学习嵌入，也未提及成对音高区间嵌入及六分音符间隔编码，故这些必要机制尚未确认。
F2：摘要仅说明使用 Transformer 及节拍位移 token 表示相对时间，没有描述相对注意力 logits 是否组合序列位置、时间和音高关系项；现有材料不足以判断该机制或其归属。
F3：摘要未说明是否将额外时间关系信号加入第一层注意力，也未给出相关层级机制，因此无法判断该特征或其归属。 (cards: card_58d56ad2be90641b34257c66)
  - wrk_e8c3c3ad6b9e8724245dde50：已读摘要可确认 ShrutiSense 处理印度古典音乐的微分音音高序列校正与旋律补全，并采用 Shruti 感知有限状态转换器及受 raga 规则约束的隐马尔可夫模型。摘要未说明相对时间或音高间隔的独立相对嵌入、相对注意力 logits 的构成，或第一层注意力中的时间关系信号；因此只能用于有限的任务与方法概述比较，不能据此判断这些机制在全文中是否存在。
F1：摘要说明该文采用 Shruti 感知有限状态转换器和受 raga 规则约束的隐马尔可夫模型处理音高校正与补全，但未说明分别学习相对时间和音高间隔嵌入，也未确认其表示条件，故不足以判断该特征。
F2：摘要所述方法是有限状态转换器及语法约束的隐马尔可夫模型，没有交代相对注意力 logits 或其中的位置、时间和音高关系项；摘要材料不足以判断该特征。
F3：摘要未提及注意力层或将时间关系信号加入第一层注意力的机制，因此无法从已读材料判断该特征。 (cards: card_ce9d54750da69d80f33ce1f7)
  - wrk_f533757583e72aed33927bb1：已读摘要说明该文提出 token correction 与 pianoroll prediction 两种预训练目标，并称其有助于学习包括音高区间在内的音乐知识；这可用于有限比较其音乐知识学习目标。摘要未说明相对时间或音高间隔的独立相对嵌入、相对注意力 logits 的构成，或第一层注意力中的时间关系信号，因此这些机制仍需正文材料核实。
F1：摘要称预训练目标帮助模型学习包括音高区间在内的音乐知识，但未说明为时间和音高间隔分别学习相对嵌入，也未确认六分音符距离等表示条件，故不足以判断该特征。
F2：摘要描述的是去噪及 pianoroll 表征预测目标，没有交代相对注意力 logits 是否组合序列位置、时间和音高关系项；相关注意力机制仍无法确认。
F3：摘要未提及时间关系信号是否加入第一层注意力，也未说明注意力层的具体机制，因此不足以判断该特征。 (cards: card_e1a8ed57f7df799ced749b55)

**原文核验证据：**
  - rev_ev_f4bb65cc8b50c60a5321831f · wrk_aaad7d804f31f03e627b6df9 · parsed_abc5efe973ceaf26134d0330 [0, 8000): 
A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling



Zixun Guo
††thanks: This paper is accepted at AAAI 2023.††thanks: This work was supported by Singapore MOE Tier 2 Grant No. MOE2018-T2-2-161.
  
Jaeyong Kang

  
Dorien Herremans



Abstract

    
Following the success of the transformer architecture in the natural language domain, transformer-like architectures have been widely applied to the domain of symbolic music recently. Symbolic music and text, however, are two different modalities. Symbolic music contains multiple attributes, both absolute attributes (e.g., pitch) and relative attributes (e.g., pitch interval). These relative attributes shape human perception of musical motifs. These important relative attributes, however, are mostly ignored in existing symbolic music modeling methods with the main reason being the lack of a musically-meaningful embedding space where both the absolute and relative embeddings of the symbolic music tokens can be efficiently represented. In this paper, we propose the Fundamental Music Embedding (FME) for symbolic music based on a bias-adjusted sinusoidal encoding within which both the absolute and the relative attributes can be embedded and the fundamental musical properties (e.g., translational invariance) are explicitly preserved. Taking advantage of the proposed FME, we further propose a novel attention mechanism based on the relative index, pitch and onset embeddings (RIPO attention) such that the musical domain knowledge can be fully utilized for symbolic music modeling. Experiment results show that our proposed model: RIPO transformer which utilizes FME and RIPO attention outperforms the state-of-the-art transformers (i.e., music transformer, linear transformer) in a melody completion task. Moreover, using the RIPO transformer in a downstream music generation task, we notice that the notorious degeneration phenomenon no longer exists and the music generated by the RIPO transformer outperforms the music generated by state-of-the-art transformer models in both subjective and objective evaluations. The code of the proposed method is available online11
          1
          
          
        github.com/guozixunnicolas/FundamentalMusicEmbedding

  



    

1 Information Systems Technology and Design, Singapore University of Technology and Design, Singapore

{nicolas_guo, jaeyong_kang, dorien_herremans}@sutd.edu.sg



  



1 Introduction



The transformer architecture (Vaswani et al. 2017) has recently achieved remarkable successes in the natural language domain. Since symbolic music and text are both sequential, the transformer architecture, with its ability to handle global structures, has gradually replaced the recurrent neural network (RNN) and its variants (e.g., GRU, LSTM) in sequential modeling (Huang et al. 2019; Hsiao et al. 2021; Huang and Yang 2020; Herremans, Chuan, and Chew 2017; Briot, Hadjeres, and Pachet 2020). Inspired by the language pretraining models such as Word2Vec and BERT (Mikolov et al. 2013; Devlin et al. 2019), several attempts have been made to discover the semantic meaning of the symbolic music tokens (SMTs) (Zhu et al. 2021; Wang and Xia 2021; Liang et al. 2020). Symbolic music and text, however, are different modalities. Simply adapting the transformer-based language modeling or pretraining techniques to the symbolic music domain will lead to the loss of rich inductive biases of music (i.e., music domain information) and does not guarantee that the trained embedding space accurately models the fundamental music properties. We use the first few bars of the jazz standard: “Giant Steps” as an example to better illustrate the difference between symbolic music and text in Figure 6. In the Figure, we include the sheet music and the most basic form of the event-based representation of the sheet music which contains a series of pitch, duration and onset tokens. The index (i.e., ordering) of the tokens is also included. For simplicity, the performance level attributes (e.g., velocity, timbre) are omitted.



 Refer to caption 
Figure 1: Sheet music and the event representation of the jazz standard “Giant Steps”. Rich musical domain information (i.e., motif) is reflected in the relative attributes.


We start by listing three main differences in modeling language versus symbolic music. Firstly, since the transformer is not position-aware, a common practice to indicate the positions of the texts is to use an index-based sinusoidal positional encoding (Vaswani et al. 2017). The index-based positional encoding, however, is not able to fully capture the positioning of the symbolic music since the positioning of SMTs by nature is onset-and-beat-based. For example in Figure 6, describing the position of the first D note as “the note at the 3rd beat of the 1st bar” is more precise than “the 2nd note in the note sequence”. Secondly, a translational invariance property should exist in a musical embedding space which cannot be guaranteed using common language pretraining techniques (Mikolov et al. 2013; Devlin et al. 2019) or end-to-end trainable embeddings. For example, the distance (interval) between any pitch pairs a major second apart (e.g., C4 and D4; F4 and G4) in the embedding space should be unique and identical. Thirdly, it is noteworthy to mention the importance of the relative onset and pitch attributes which shape the human perception of musical motifs. For instance, the core mechanism of the motif-discovering algorithm COSIATEC (Meredith, Lemström, and Wiggins 2002) is based on the relative pitch and onset. A cognitive study (Creel and Tumlin 2012) also came to a similar conclusion that humans perceive music “incrementally” which confirms the importance of the relative attributes of music. For example, the relative attributes of the example music (i.e., relative pitch, onset and index) are
obtained by calculating the self-distance matrices and are shown in Figure 6 a, b and c respectively. The iconic motif is hence revealed in the identical sub-matrices (labelled in green) of the relative onset and pitch attributes. The relative index attribute indicates the relative positions of the SMTs yet provides little domain information of the music as compared to the relative pitch and onset. Using common language modeling techniques where only the absolute attributes (i.e., pitch, duration and onset) are included as input, however, would not reveal this important domain information. For transformers to include this important musical inductive bias, these relative attributes along with the original attributes need to be embedded. Yet, designing or training such musically-meaningful embedding space where the absolute embeddings (e.g., embeddings for pitch) and relative embeddings (e.g., embeddings for intervals) exist concurrently is nontrivial. Hence, existing transformer architectures designed for symbolic music either discard this important inductive bias (Hsiao et al. 2021; Huang and Yang 2020) or apply an end-to-end trainable relative embedding solely on the relative index (Figure 6 c) during relative attention calculation (Huang et al. 2019). Huang et al. (2019), however, did mention the use of the relative pitch and onset embeddings but declared the method “not scalable beyond the J.S. Bach chorale dataset”. Even though additional trainable embeddings of relative pitch and onset can be included and trained end-to-end, the relationship between the relative and the original embedding space remains unexplainable.




In this paper, we introduce the Fundamental Music Embedding (FME), a domain-knowledge-inspired embedding space within which the embeddings of musical tokens (e.g., pitch) and their relative embeddings (e.g., interval) co-exist and the fundamental music properties are preserved explicitly. Inspired by the distance-aware and easy-to-transpose property of the position encoding (PE) function (Vaswani et al. 2017), w
  - rev_ev_9d9b949d574bd7b27a6124f7 · wrk_aaad7d804f31f03e627b6df9 · parsed_abc5efe973ceaf26134d0330 [8000, 16000): e utilize the deterministic sinusoidal encoding (SE) function of the PE as the backbone of the FME and propose to add trainable biases to the SE such that the FME spaces of different types of SMTs (e.g., pitch, duration) and the relative embeddings (e.g., interval and time shift) can be easily distinguished. We further take advantage of the FME and propose a novel attention mechanism that captures the relative index, pitch and onset (RIPO attention) for transformer-based symbolic music modeling.




In our extensive experiments, our proposed model: RIPO transformer which utilizes FME and RIPO attention outperforms the state-of-the-art (SOTA) transformers (i.e., music transformer and linear transformer) equipped with various embedding methods in a melody completion task in terms of cross-entropy loss. In a downstream music generation task, our proposed RIPO transformer successfully tackles the notorious degeneration problem. The music generated by the RIPO transformer also outperforms those generated by the baseline models in both subjective and objective evaluations.






2 Related Work



2.1 Semantically-meaningful music embedding spaces



The spiral array model (Chew 2000) is a tonality model that models the relationship between notes, chords and key centres in a 3-dimensional space. Moving to the deep learning era where symbolic music is often modelled by RNN architectures (Eck and Schmidhuber 2002; Oore et al. 2020; Guo, Makris, and Herremans 2021; Chuan and Herremans 2018), the main approach to embed music tokens is to use one-hot or multi-hot encoding. In one-hot embedding spaces, the embedded vectors are orthogonal to each other. Yet, each one-hot embedded vector is equidistant from all other vectors in the embedding space thus causing ambiguity. Representing the relative embeddings of musical attributes (e.g., pitch interval) in one-hot embedding spaces is non-trivial. To represent the relative embeddings, one has to utilize rotational matrices to distinguish different one-hot vector pairs or use convolutional neural networks to capture the intervals between pitches (Chuan and Herremans 2018). The size of one-hot or multi-hot embeddings, however, will grow with an increasing input vocabulary size and the sparse representation will negatively affect the computational efficiency.




With the advent of language pretraining techniques (Mikolov et al. 2013), similar attempts have been made to discover the semantic meaning of music (Chuan, Agres, and Herremans 2020; Huang 2016; Hirai and Sawada 2019). Variational autoencoders (VAE) have also been utilized to extract latent representations of symbolic music (Wang et al. 2020; Roberts et al. 2018). For example, the shared embedding space between pitch and duration of the PianotreeVAE (Wang et al. 2020) has been analyzed and translational invariance of note duration, as well as regular pitch patterns, are observed which conveys the fundamental music properties. These methods mostly operate on a higher level (i.e., melody, chord). In this paper, however, we aim to discover the semantic representation of symbolic music on a more fundamental level (i.e., note-level).




In recent years, transformer-like architectures have become a game-changer in sequential modeling. The music transformer (Huang et al. 2019) is the very first work that utilizes relative attention (Shaw, Uszkoreit, and Vaswani 2018) for music generation. It utilizes one-hot embeddings to encode the SMTs. Huang et al. (2019) emphasize the importance of the relative attributes of symbolic music and a novel “skewing” operation is proposed to efficiently calculate the relative index embedding (Figure 6c) for symbolic music sequences. In this paper, we aim to further improve the relative attention calculation mechanism by taking into account the relative pitch and onset embedding (Figure 6a, b) which provides more musical domain information and can be directly inferred from our proposed FME without involving additional trainable embedding spaces. The music transformer has been extended to a conditional generation model (Choi et al. 2021). In (Huang and Yang 2020), a novel REMI representation of symbolic music has been proposed and the original transformer architecture has been replaced with transformer-XL (Dai et al. 2019) to deal with the extra-long music sequences. The REMI representation has further been improved (Hsiao et al. 2021) and a linear transformer architecture (Katharopoulos et al. 2020) is utilized to increase computation efficiency. Huang and Yang (2020); Hsiao et al. (2021) utilize end-to-end trainable embeddings for symbolic music tokens and the relative attributes of symbolic music are no longer utilized. By studying the trained embedding spaces, we notice that the translational-invariance property of symbolic music cannot be observed. Several methods have been proposed to use BERT-like architectures to achieve contextualized music representation learning (Liang et al. 2020; Zhu et al. 2021; Wang and Xia 2021). Even though promising results have been achieved in downstream MIR tasks, interpreting the raw embedding spaces and the contextualized embeddings is challenging and the relative embeddings of symbolic music cannot be represented explicitly. Whereas in our proposed FME, the fundamental music properties can be interpreted and the relative embeddings can be directly inferred.






2.2 Sinusoidal encoding



We review the sinusoidal encoding (SE), also known as the positional encoding proposed by Vaswani et al. (2017) on which our Fundamental Musical Embedding (FME) is based. The SE is able to transform an index-based sequence:  I:\{0,...,n-1\}  into a sequence of vectors that conveys the index order in a  d -dimensional space  E_{I}\in\mathcal{R}^{n\times d} . As a result, the transformer becomes position-aware. The SE has the following properties: 1. The L2 distance between token pairs in the embedding space is translational-invariant; 2. Any token in the embedded space can be converted to any other token using a deterministic linear operation; 3. The embedding space is continuous such that SE can be interpolated and extrapolated to other non-integer or negative inputs. We find the first property useful in designing a musically-meaningful embedding space. Since we aim to represent both the absolute and relative embedding in the FME, the second property provides a promising blueprint. Moreover, the third property facilitates the transition from index-based position encoding for text to the proposed onset-and-beat-based positional encoding for symbolic music.








3 Fundamental Music Embedding



A basic symbolic music sequence of length  n  is defined as a series of pitch ( p ), duration ( d ) and onset ( o ) triplets:  \{(p_{1},d_{1},o_{1}),...(p_{n},d_{n},o_{n})\} . This sequence can be regrouped into three subsequences for pitch, duration and onset respectively:  P:\{p_{1},...,p_{n}\} ,  D:\{d_{1},...,d_{n}\} ,  O:\{o_{1},...,o_{n}\} . See Figure 6 for a detailed example. More generally, we define such subsequences as sequences of fundamental music tokens (FMTs)  F:\{f_{1},...,f_{n}\} . The relative attribute of FMT is defined as dFMT:  \Delta F:\{min(F)-max(F),...,max(F)-min(F)\}  which represents all the possible relative differences in  F . We define  P,D,O,F\in\mathcal{R}^{n\times 1}  as the vector representation of their respective token type. The embedding function for FMT:  F  is defined as the Fundamental Music Embedding function (FME)  FME_{F}:\mathcal{R}^{n\times 1}\rightarrow\mathcal{R}^{n\times d} . The embedding function for dFMT is defined as the Fundamental Music Shift (FMS). In other words, FME represents the absolute embedding and FMS represents the relative embedding. The FMTs, FMSes and FMEs should observe the following properties in order to preserve the fundamental musical properties:





1. 

Translational invariance:  |f_{a}-f_{b}|=|f_{c}-f_{d}|\Rightarrow\|FME_{F}(f_{a})-FME_{F}(f_{b
  - rev_ev_ac2c8f16c7a8f50958a9a483 · wrk_aaad7d804f31f03e627b6df9 · parsed_abc5efe973ceaf26134d0330 [16000, 24000): })\|_{2}=\|FME_{F}(f_{c})-FME_{F}(f_{d})\|_{2},\forall f_{a},f_{b},f_{c},f_{d}\in F 




2. 

Transposability:  FME_{F}(f_{a+k})=G(FME_{F}(f_{a}),FMS_{F}(k)) , where  G  is a linear function and  k\in\Delta F  represents the transpose value.  FMS_{F}  should be directly inferrable from the  FME_{F} .




3. 

Separability: in the FME space, different types of embedded FMTs (e.g., embeddings of pitch and duration) and their relative embeddings (e.g., embeddings of interval and time shift) should be well separated.








We use a type of FMT: pitch ( p ) as an example to interpret the properties listed above. Property 1 preserves the interval relationship among any pitch pairs in the embedding space such that any pitch pair with the same interval:  |a-b|  or  |c-d|  will have the same L2 distance in the embedding space. In other words, distance in the FME relates to musical intervals. Property 2 indicates that there exists an explicit representation of relative embeddings (i.e., embeddings of pitch intervals) and these relative embeddings can be utilized to transpose one pitch to another in the embedding space. For instance, a relative pitch embedding of an “ascending major third” can be utilized to transpose each pitch by a major third in the embedding space. As opposed to FMTs, there also exists non-FMTs (e.g., the ‘pad’ token) which do not contain the aforementioned 3 properties. For these non-FMTs, a normal end-to-end trainable embedding will be applied.




We start by formulating our proposed FME. A  d -dimensional Fundamental Music Embedding function  FME_{F}  for FMT  f\in F  is defined in Equation 3. For simplicity,  FME_{F}  is abbreviated as  FME  where  F  represents the type of FMT (e.g., pitch, duration). It consists of a total of  \frac{d}{2}  sub-components  P_{k}(f)  which are defined in Equation 2. The sub-component  P_{k}(f)  consists of a sinusoidal vector: [sin(w_{k}f),cos(w_{k}f)]  where  w_{k}  is an exponentially decreasing function controlled by a base value:  B  defined in Equation 1 and a trainable bias vector:  [b_{sin}k,b_{cos}k] . To obtain multiple types of FME for various types of FMTs (e.g., pitch, duration), a different base value  B  can be chosen for  w_{k} . Due to the nature of the Fourier transform and the exponential function, the sinusoidal vectors for different types of FME in Equation 2 will always be orthogonal to each other, thus fulfilling Property 3 (Separability) in Section 3. The key difference between the positional encoding (Vaswani et al. 2017) and the proposed FME is the usage of trainable bias terms. The purpose of using trainable bias terms is also to ensure Property 3 (Separability) since different types of FMTs will be separable in the embedding space by the biases. A detailed proof for Property 1 (Translational Invariance) in Section 3 is provided in the Appendix.







	
 w_{k}=B^{-\frac{2k}{d}} 	
	
(1)	





	
 P_{k}(f)=[sin(w_{k}f)+b_{sin}k,cos(w_{k}f)+b_{cos}k] 	
	
(2)	





	
 FME(f)=[P_{0}(f),...,P_{k}(f),...P_{\frac{d}{2}-1}(f)] 	
	
(3)	





From the FME space, the relative embeddings FMS for the relative attribute (i.e., transpose value) dFMT  \Delta f\in\Delta F  can be explicitly represented. Similarly, we define a sub-component of FMS:  A_{k}(\Delta f)  in Equation 4. Note that the same exponentially decreasing function  w_{k}  is utilized but the trainable bias vector is not included. The FMS is formed by concatenating its sub-components  A_{k}(\Delta f)  and is defined in Equation 5. The FMS can be utilized to transpose embedded music tokens in the FME space thus fulfilling Property 2 (Transposability) in Section 3. A detailed proof of this is provided in the Appendix.







	
 A_{k}(\Delta f)=[sin(w_{k}\Delta f),cos(w_{k}\Delta f)] 	
	
(4)	





	
 FMS(\Delta f)=[A_{0}(\Delta f),...,A_{k}(\Delta f),...A_{\frac{d}{2}-1}(\Delta f)] 	
	
(5)	







4 RIPO attention: attention mechanism that uses relative index, pitch and onset embeddings



In this section, we formulate a novel attention mechanism calibrated to symbolic music modeling which incorporates explicit relative index, pitch and onset in the attention calculation (RIPO attention). The current proposed architecture supports monophonic music and we aim to extend this to a polyphonic setting in the future. The architecture of the RIPO attention layer is shown in Figure 2. Compared to a multi-head attention layer or relative global attention layer, the RIPO attention layer is improved in 2 ways: 1. To better reflect the nature of the onset-and-beat based symbolic music data, two additional positional encodings (PE) based on onset and beat attribute have been added in addition to the original index-based positional encoding. 2. To better reflect the implicit structure of symbolic music, relative onset and pitch embeddings are integrated during attention calculation in addition to the relative index embedding used in the music transformer (Huang et al. 2019).



 Refer to caption 
Figure 2: RIPO attention layer.


Following the notation from Section 3, we represent a basic symbolic music sequence with length  n  as:  P,D,O  where  P,D,O\in\mathcal{R}^{n\times 1}  represents pitch, duration and onset respectively. The index (i.e., ordering) of the sequence is defined as  I=\{0,...,n-1\} . The calibrated PE for symbolic music is illustrated in Equation 6 where  PE_{i}  is the original index-based positional encoding of the transformer and  i  indicates the PE is applied to the indices. We propose to add two additional  PE_{o} s based on the absolute onset  O  and the musical beat  O\%beat . Here,  beat  represents the number of beats per bar,  o  indicates the PE is applied for onsets. The modulo operation % acts like a ‘metronome’.







	
 PE=PE_{i}(I)+PE_{o}(O)+PE_{o}(O\%beat) 	
	
(6)	





The input to the RIPO transformer is defined in Equation 7 where  FME_{P}  and  FME_{D}  are the proposed FME for pitch and duration respectively. Since we only focus on monophonic music modeling for now, the onset sequence  O  can be ignored as the onsets for monophonic music can be obtained by calculating the cumulative sum of the duration input. We use  \boldsymbol{W_{p}}  and  \boldsymbol{W_{d}}  to represent the two trainable linear layers and  \oplus  is a vector concatenation operation. The  input  is further projected to the query ( Q ), key( K ) and value( V ) vectors using three trainable linear layers:  \boldsymbol{W_{Q}} ,  \boldsymbol{W_{K}} ,  \boldsymbol{W_{V}}  in Equation 8.







	
 input=\boldsymbol{W_{p}}FME_{P}(P)\oplus\boldsymbol{W_{d}}FME_{D}(D)+PE 	
	
(7)	





	
 Q,K,V=\boldsymbol{W_{Q}}input,\boldsymbol{W_{K}}input,\boldsymbol{W_{V}}input 	
	
(8)	





The RIPO attention calculation is defined in Equation 9-11. The relative attention logits:  S_{rel}^{P}  and  S_{rel}^{O}  for pitch and onset are obtained in Equation 9-10.  FMS_{P}  and  FMS_{O}  are two different types of relative embeddings for relative pitch and onset which can be directly inferred from their respective FME space.  \boldsymbol{W^{rp}}  and  \boldsymbol{W^{ro}}  are 2 trainable linear layers and are applied to the relative pitch and onset embeddings respectively. The output of the attention layer is defined in Equation 11 where we inherit the skewing operation to calculate the relative index embedding:  S_{rel}^{i}  from Huang et al. (2019).  D_{h}  represents the number of hidden dimensions per attention head (Vaswani et al. 2017).







	
 S_{rel}^{P}=Q[\boldsymbol{W^{rp}}FMS_{P}(P-P^{T})]^{T} 	
	
(9)	





	
 S_{rel}^{O}=Q[\boldsymbol{W^{ro}}FMS_{O}(O-O^{T})]^{T} 	
	
(10)	





	
 output=softmax(\frac{QK^{T}+S_{rel}^{i}+S_{rel}^{P}+S_{rel}^{O}}{\sqrt{D_{h}}})V 	
	
(11)	







5 Experimental setup



5.1 Dataset and pre-processing



To validate the effectiveness of the proposed RIPO transformer which utilizes FME and RIPO attention for symbolic music modeling, we start from the basics and use monophonic symbolic music datasets for train
  - rev_ev_594c420ebfc7365030ae5188 · wrk_33efe46a522b0be4488cb96d · parsed_6a3d2f33ea602b5eea7faa01 [0, 8000): 
Moonbeam: A MIDI Foundation Model Using Both Absolute and Relative Music Attributes



Zixun Guo

Affiliation: Centre for Digital Music

Affiliation: Queen Mary University of London

Email: zixun.guo@qmul.ac.uk

  
Simon Dixon

Affiliation: Centre for Digital Music

Affiliation: Queen Mary University of London

Email: s.e.dixon@qmul.ac.uk



Abstract

    
Moonbeam is a transformer-based foundation model for symbolic music, pretrained on a large and diverse collection of MIDI data totaling 81.6K hours of music and 18 billion tokens. Moonbeam incorporates music-domain inductive biases by capturing both absolute and relative musical attributes through the introduction of a novel domain-knowledge-inspired tokenization method and Multidimensional Relative Attention (MRA), which captures relative music information without additional trainable parameters. Leveraging the pretrained Moonbeam, we propose 2 finetuning architectures with full anticipatory capabilities, targeting 2 categories of downstream tasks: symbolic music understanding and conditional music generation (including music infilling). Our model outperforms other large-scale pretrained music models in most cases in terms of accuracy and F1 score across 3 downstream music classification tasks on 4 datasets. Moreover, our finetuned conditional music generation model outperforms a strong transformer baseline with a REMI-like tokenizer. We open-source the code, pretrained model, and generated samples on Github.

  



1 Introduction



In recent years, AI foundation models have demonstrated effectiveness in many domains. These models are usually pretrained using a large amount of openly available data and then finetuned for many downstream tasks. In the field of music, there has been progress in symbolic music pretraining, but most models are trained on data in ABC format [1, 2], which represents non-expressive music scores, or using BERT-like [3] architectures [4, 5, 6], which limits their generative capabilities. Since MIDI is able to represent expressively performed music as well as music scores, a large amount of symbolic music is stored in MIDI format, yet remains underutilized in large-scale pretraining.




The main challenge in training large symbolic music models lies in the tokenizer, which converts symbolic music into tokens. Existing tokenizers often focus on tokenizing a specific data type, thus limiting their generalizability and hindering future finetuning. Some tokenizers [7, 8, 4, 5, 6, 1, 2, 9, 10] are only able to tokenize music scores where time is represented in terms of bars and beats, so that they are unable to model expressive music, while others [7, 11, 12, 13] are limited to tokenizing single-instrument data (e.g., piano data) only. Moreover, tokenizing multi-track symbolic music often results in excessively long input sequences, which either require substantial computational resources [14] or rely on techniques such as byte-pair-encoding [15, 16] to reduce computation costs. Meanwhile, relative musical attributes play a crucial role in our perception of music [13, 17, 18, 19]. It is often possible to change absolute attributes (e.g., the dynamics or key) while still maintaining the identity of the music via the relative relationships. Although relative music attributes have proven to be important music domain inductive biases in small-scale models, as including them consistently results in superior model performance [20, 13, 21, 17], more recent large symbolic music models [4, 5, 2, 14] often rely on a standard transformer decoder, discarding these important inductive biases, potentially due to the lack of scalable and effective model architectures.




To address these, we present Moonbeam, a transformer-based foundational model for symbolic music. It leverages a novel, efficient, and generalizable tokenizer and Multidimensional Relative Attention (MRA), a novel attention mechanism proposed to incorporate music-domain inductive biases. More specifically, our tokenizer is able to tokenize a wide range of MIDI data, including performance and score data, single and multi-instrument data, while maintaining compact sequence lengths. Moreover, MRA encodes both absolute and relative positional information in a multi-dimensional space. In contrast, in RoPE [22], relative positional information is only calculated in a 1-dimensional space (i.e., token indices). In our case, each music token resides in a 5-dimensional space, representing onset time, duration, octave, pitch class, and velocity. MRA enables the model to explicitly encode both absolute and relative music information for all 5 attributes separately.




Moonbeam has been pretrained on 81.6K hours (around 18 billion tokens) of freely available MIDI data, spanning across different instruments (e.g., guitar, piano, bass, saxophone, drums, multitrack), formats (e.g., performance and score MIDI), and genres (e.g., jazz, rock, pop, classical). Table 5 in Appendix A lists a summary of the training data used. Moonbeam was trained at two scales: a small model with ~309M parameters, and a medium-sized model with ~839M parameters. To the best of our knowledge, Moonbeam is the first autoregressive transformer-based foundation model that is trained at scale on a large and diverse collection of MIDI data.




Moonbeam can serve as a versatile backbone for downstream tasks, and we demonstrate this by finetuning it on two tasks: symbolic music understanding and controllable music generation (including music infilling). In the music understanding tasks, including player, emotion and composer classification across 4 datasets, our finetuned model outperforms other state-of-the-art (SOTA) large-scale pretrained symbolic music models [5, 6] in most cases. Moreover, we propose a unified finetuning framework that leverages our pretrained model for controllable music generation and music infilling, without using an additional encoder [23] or an interleaved control sequence [14]. Since note onset times are represented using absolute values in our data representation, our proposed method has full anticipatory ability [14], enabling its music infilling capability. Our proposed method outperforms a transformer baseline [24] with a REMI-like [7] tokenizer.




The contributions of the paper are summarized as follows: 1. To the best of our knowledge, Moonbeam is the first large symbolic music model pretrained on a large and diverse corpus of MIDI data; 2. We propose a novel and efficient tokenization method that supports conversion of a wide range of MIDI data, including performance, score, single- and multi-instrument MIDI. Our tokenization method also demonstrates strong generalization capabilities, allowing it to handle previously unseen data during finetuning; 3. We propose Multidimensional Relative Attention (MRA), which encodes relative positional information in more than one dimension. This enables Moonbeam to leverage music-specific inductive biases by incorporating both absolute and relative music information; 4. Leveraging the pretrained Moonbeam, we present two finetuning architectures for downstream tasks, including symbolic music understanding, conditional music generation and music infilling. In most cases, our finetuned models outperform other transformer baselines.






2 Related Work



We provide a brief overview of popular tokenization methods for symbolic music. The MIDI-like tokenizer [12] and the REMI [7] tokenizer focus on tokenizing piano MIDI. In the MIDI-like tokenizer, time is represented using <note_on>, <note_off> and <timeshift> tokens, while REMI uses <bar>, <beat> and <duration> tokens to represent time. In REMI, bar and beat information are derived from external beat and downbeat trackers as they are not directly encoded in performance MIDI. In [16, 25], <bar> and <beat> tokens are replaced by <timeshift> tokens to avoid the use of external beat and downbeat trackers. To tokenize multi-instrument MIDI, REMI+ [26]
  - rev_ev_6072c2b5b5f2867999afa294 · wrk_33efe46a522b0be4488cb96d · parsed_6a3d2f33ea602b5eea7faa01 [8000, 16000):  extends REMI by adding instrument and time signature tokens. This unavoidably increases the sequence length, leading to higher computational costs. To mitigate this, PopMAG [9] groups each triplet of pitch, duration, and velocity events into a single compound token, while [16] employs byte pair encoding (BPE) to learn event groupings dynamically. In parallel, another line of research focuses on combining various attributes of MIDI events into compound tokens. This has proven to effectively reduce the sequence length and, meanwhile, increase the inference efficiency [8, 27, 10, 15]. More recently, we have seen an increasing trend to represent symbolic music in ABC format as text [2, 1], modeled directly with LLMs.




The transformer backbones used in symbolic music modeling can be broadly classified into two categories: the standard transformer decoder [28, 29, 30] and its variants (e.g., Transformer-XL [31] and linear transformer [32]), as used in [7, 8, 14, 26, 10, 16]; and the transformer decoder with relative attention [21, 13, 17, 20].
As computational complexity in the transformer increases quadratically with input sequence length, Transformer-XL [7, 9, 33] and linear transformers [8, 15] have been adopted to increase computational efficiency. Another line of research emphasizes the inclusion of relative music information during the attention calculation. In [20], the use of relative positional embeddings in the transformer model results in more coherent music generation compared to using only absolute positional embeddings. Music Transformer [13] uses relative attention [21] to capture latent relationships between inputs at all timesteps. The RIPO transformer [17] extends this by explicitly incorporating relative index, pitch and onset during the attention calculation.




Several works focus on large-scale pretraining for symbolic music. MusicBERT[6] introduces a bar-level masking technique for BERT-like [3] pretraining. Clamp [4, 5] converts symbolic music into text using direct type casting followed by a novel patching technique to reduce the sequence length. Subsequently, the music encoder in Clamp is pretrained using a bidirectional masked language model. MusicBERT and Clamp both adopt a BERT-like [3] architecture, which limits their generative capabilities. In parallel, MIDI-GPT [34] and Anticipatory Music Transformer [14] are trained on GigaMIDI [35] and LakhMIDI [36] respectively, using autoregressive transformer decoders. More recently, LLMs have been leveraged [1, 2] to conduct pretraining and finetuning using symbolic music in ABC format. However, since ABC data encodes music scores rather than expressive music performances, these models are unable to take advantage of the large quantity of performance data that exists in formats such as MIDI, and that can be generated by automatic transcription from audio.






3 Method


 Refer to caption 
Figure 1: Moonbeam Model Architecture.


The overall model architecture and tokenization procedure are illustrated in Figure 1. Moonbeam models the following distribution:  p_{\theta}(\tilde{x}_{t}|x_{1},...,x_{t-1}) 
using a neural network parametrized by  \theta .  x  is a compound token  (o,d,oct,p,i,v)  that represents the onset, duration, octave, pitch class, instrument and velocity of a musical event. Given the past  t-1  tokens, Moonbeam autoregressively predicts the next event  \tilde{x}=(\Delta{o},d,oct,p,i,v)  at time step  t , where  \Delta{o}  represents delta onset or timeshift. Note that we input absolute onsets  o  instead of timeshifts  \Delta{o}  into the model, as transformer models have been shown to struggle with arithmetic [37], and the model would otherwise need to aggregate all previous timeshifts to compute the next onset time. Directly inputting the absolute onset effectively mitigates this [37]. This also directly benefits our downstream music infilling task, since using absolute onsets facilitates the alignment between the generated and control sequences. We then use a standard cross entropy loss function to model the categorical distribution of each sub-event of  \tilde{x} .




Next, we begin by introducing our tokenization method, followed by our model architecture, which incorporates our proposed Multidimensional Relative Attention (MRA) and a GRU sub-decoder. Finally, we propose two finetuning architectures for two downstream tasks: symbolic music understanding and conditional music generation.




3.1 Tokenization



As a foundation model, Moonbeam is intended for finetuning or adaptation to downstream tasks or new data. Hence, we aim to design a generalizable tokenizer capable of tokenizing a wide range of MIDI data, not limited to a specific type (e.g., single-instrument, score MIDI). Meanwhile, the tokenizer should also incorporate music domain knowledge. To achieve this, we extend the tokenization method introduced in [17], which is limited to monophonic, single-instrument MIDI. We use a mixture of standard embedding and Fundamental Music Embedding (FME) [17], a music-domain-knowledge inspired embedding function, to tokenize and embed each attribute of  x  then concatenate them together. As a result, our tokenizer can handle multi-instrument, polyphonic, and expressive MIDI data. More specifically, among these attributes:  o,d,oct,p,i,v  in  x , only the instrument  i  is well-suited for encoding using standard embeddings, while the other attributes contain relative music information and should be translation-equivariant (or translation-invariant, depending on tasks) in the embedding space. FME is a suitable embedding function as it preserves the relative music information in the embedding space [17, 38]. Following [17], for all non-music tokens (e.g., <start-of-sequence>, <end-of-sequence>, <classification>), we use standard embeddings. The overall tokenization process is illustrated in Figure 1 (below the transformer layers).




There are several advantages of the proposed tokenization method: First, it demonstrates strong generalization and extensibility since it can tokenize a wide range of MIDI data (e.g., multi-track, performance and score MIDI). Moreover, because FME is a continuous sinusoidal embedding function, it can handle interpolated and extrapolated inputs (e.g., microtonal inputs, pitch bends, longer note duration), leaving room for future finetuning without requiring additional trainable parameters. In contrast, standard tokenization methods require the creation of additional entries in the embedding lookup table to process unseen inputs. Second, the proposed tokenizer preserves relative music information in the embedding space, which is an important inductive bias to the model as mentioned in Section 1. Third, note onset times are represented using their absolute value, unlike in other tokenization methods, which typically rely on timeshifts or relative timing aligned to a metrical grid [16, 25]. FME enables the conversion of absolute onsets  o  into meaningful latent representations without significantly increasing the input dictionary size, as would occur with standard embedding lookups. As a result, Moonbeam does not have to spend extra effort learning to add all the timeshifts to represent onsets. More importantly, representing onsets using absolute values facilitates temporal alignment during future finetuning, if other control sequences (e.g., a second MIDI control sequence, sequential data from other modalities such as video) are introduced. Last but not least, the proposed tokenizer requires fewer trainable parameters. Standard embedding lookup tables require  \mathit{dictionary\_size}\times\mathit{hidden\_size}  trainable parameters, whereas the majority of trainable parameters in our proposed tokenization method come from the linear layer in FME [17], totaling approximately  \mathit{hidden\_size}^{2} . Since the dictionary size required is typically much larger than  \mathit{hidden\_size} , our method significantly decreases th
  - rev_ev_e3a314881c5867739f93c670 · wrk_33efe46a522b0be4488cb96d · parsed_6a3d2f33ea602b5eea7faa01 [16000, 24000): e number of trainable parameters in the tokenizer. Nevertheless, it outperforms the standard tokenization method, as will be shown in Section 5.






3.2 Model Architecture



There are two core differences between the transformer used in LLaMa [29] and Moonbeam: 1. We replace the multi-headed group query attention [39] with our proposed Multidimensional Relative Attention(MRA), with which the model can leverage both absolute and relative music information without additional trainable parameters; 2. We add a GRU decoder to sequentially decode each sub-event of the next event  \tilde{x} , from the transformer output, similar to [27].




3.2.1 Multidimensional Relative Attention (MRA)



Our proposed MRA is inspired by the Rotary Position Embedding (RoPE) [22], which encodes relative positional information in a 1-dimensional (1-D) space as shown in Equations 1 to 3. A query vector  \mathbf{Q}^{m}=\mathbf{W}_{q}\mathbf{x}_{m}  at position  m  and a key vector  \mathbf{K}^{n}  at position  n , are rotated by  m\theta  and  n\theta  respectively, where  \theta  is a predefined set of constants, and  \mathbf{W}_{q}  and  \mathbf{W}_{k}  are trainable linear layers for query and key respectively. During the attention calculation, as shown in Equation 3, their relative position  m-n  is encoded without additional trainable parameters, differently from [21].







	
 f_{q}(\mathbf{x}_{m},m)=(\mathbf{W}_{q}\mathbf{x}_{m})e^{im\theta}=\mathbf{Q}^{m}e^{im\theta} 	
	
(1)	





	
 f_{k}(\mathbf{x}_{n},n)=(\mathbf{W}_{k}\mathbf{x}_{n})e^{in\theta}=\mathbf{K}^{n}e^{in\theta} 	
	
(2)	





	
 \langle\mathbf{Q}^{m}e^{im\theta},\mathbf{K}^{n}e^{in\theta}\rangle=\Re\left[(\mathbf{Q}^{m}e^{im\theta})(\mathbf{K}^{n}e^{in\theta})^{*}\right]=\Re\left[\mathbf{Q}^{m}\mathbf{K}^{n^{*}}e^{i(m-n)\theta}\right] 	
	
(3)	





In our proposed MRA, we extend RoPE to encode relative positional information beyond 1-D. We first define the position of an event at position index  t  in the event sequence as  v(t)=(v_{1}(t),...,v_{N}(t)) , where  N  denotes the number of intrinsic dimensions and  v_{g}  represents orthogonal decompostion of the position along the  g -th dimension. In the 1-D case where  N=1  and  v(t)=t , all attention heads are rotated by  t\theta  as in Equation 1 and 2. To extend this into higher dimensions while still preserving relative positional information along each axis, we partition all attention heads into groups and rotate each group using orthogonal decompositions of  v . More specifically, given the input tensor  \mathbf{X}\in\mathbb{R}^{l\times d} , where  l  is the sequence length and  d  is the hidden dimension, we first compute the query  \mathbf{Q}=\mathbf{W}_{q}\mathbf{X}  and key  \mathbf{K}=\mathbf{W}_{k}\mathbf{X}  vectors. Following MHA [28], we partition  \mathbf{Q}  and  \mathbf{K}  along the feature dimension into  H  heads, each with dimensionality  d_{h}=d/H  as follows:  \mathbf{Q}=[\mathbf{Q}_{1},\mathbf{Q}_{2},\dots,\mathbf{Q}_{H}],\mathbf{K}=[\mathbf{K}_{1},\mathbf{K}_{2},\dots,\mathbf{K}_{H}],\mathbf{Q}_{h},\mathbf{K}_{h}\in\mathbb{R}^{l\times d_{h}} . Then, we assign the  H  heads into  G  groups, where  G\geq N  is required to ensure that each intrinsic dimension can be distinctly associated with at least one group of attention heads. We then assign each group  \mathcal{G}_{g}  with its corresponding position decomposition  v_{g}(t)  along each orthogonal direction. Here,  \mathcal{G}_{g}\subseteq\{1,2,\dots,H\}  represent the set of heads in group  g , such that:  \bigcup_{g=1}^{G}\mathcal{G}_{g}=\{1,2,\dots,H\},\mathcal{G}_{g}\cap\mathcal{G}_{g^{\prime}}=\emptyset\text{ for }g\neq g^{\prime}. 




The rotation is applied as:  f_{q}^{g}(\mathbf{Q},t_{q})=\mathbf{Q}_{\mathcal{G}_{g}}e^{iv_{g}(t_{q})\theta_{g}},f_{k}^{g}(\mathbf{K},t_{k})=\mathbf{K}_{\mathcal{G}_{g}}e^{iv_{g}(t_{k})\theta_{g}} 
where  \mathbf{Q_{\mathcal{G}_{g}}}  and  \mathbf{K_{\mathcal{G}_{g}}}  are concatenated query and key vectors for all heads in group  \mathcal{G}_{g} ,  \theta_{g}  is a set of predefined constants for group  g , and  t_{g}  and  t_{k}  are positional indices for query and key vectors. Subsequently, the rotated tensors across all groups are concatenated:  f_{q}(\mathbf{Q},t_{q})=\text{Concat}\left(f_{q}^{1}(\mathbf{Q},t_{q}),\dots,f_{q}^{G}(\mathbf{Q},t_{q})\right) ,  f_{k}(\mathbf{K},t_{k})=\text{Concat}\left(f_{k}^{1}(\mathbf{K},t),\dots,f_{k}^{G}(\mathbf{K},t_{k})\right) . Finally, we follow the standard attention calculation [22] and multiply  f_{q}(\mathbf{Q},t_{q})  and  f_{k}(\mathbf{K},t_{k})  to obtain the final attention score. We provide a full derivation of how relative positional information is encoded in higher dimensions in Appendix F. Compared to other additive relative attention mechanisms [21, 13, 17], MRA is more parameter-efficient, as it does not require additional trainable parameters.




In our specific case for music, each event  x  resides in a 5-dimensional (5-D) space ( N=5 ) with each dimension representing onset, duration, octave, pitch class and velocity, respectively. We set  G=6  (the extra head group comes from the instrument attribute  i ) and we set  v_{g}(t)  as below. With MRA, Moonbeam can encode both absolute and relative music information within the 5-D space for all music attributes. Our approach is inherently different from existing transformer architectures for music [40, 14, 26, 10, 16, 7, 8] where each token’s position is defined by its position index in the input sequence, which lacks clear musical meaning.







	
 v_{g}(t)=\begin{cases}o_{t},&\text{if }g=1\text{ or }g=5,\\
d_{t},&\text{if }g=2,\\
oct_{t},&\text{if }g=3,\\
p_{t},&\text{if }g=4,\\
v_{t},&\text{if }g=6.\end{cases} 	
	







3.2.2 GRU Decoder and the Training Objective



At each time step, the transformer outputs a single tensor, which represents a latent representation for generating the next event at time step  t . To decode all attribute tokens, this tensor is used as the initial hidden state of a GRU, which then sequentially decodes all 6 attributes:  \left(\Delta{o}_{t},d_{t},oct_{t},p_{t},i_{t},v_{t}\right) . The main reason for decoding the tokens sequentially is to model the conditional distribution of subsequent attribute tokens based on previously sampled tokens, as these tokens are correlated. For instance, if a sub-event  p_{t}  with a high pitch is sampled, it is unlikely that the instrument  i_{t}  producing this pitch is a bass. Since only six attribute tokens need to be sampled (sequence length = 6) per timestep, a GRU is sufficient and we choose not to use another transformer due to its complexity. During training, we use a standard cross entropy loss to model the categorical distribution of each sub-event in  \tilde{x} .



 Refer to caption 
Figure 2: Moonbeam Finetuning Architecture.






3.3 Finetuning Moonbeam for Music Classification and Conditional Generation



In the finetuning classification architecture shown in Figure 2, we append one classification token <cls> after each input sequence and replace the GRU decoder with a linear layer for classification. During finetuning, we apply LoRA [41] while keeping the embedding layer for the <cls> token and the linear layer for classification fully trainable. We use a cross-entropy loss to optimize the model.




Conditional music generation is a task in which a model learns to compose music based on specified input conditions. We define  i  input conditions  m_{i}  that have no temporal dimension (e.g., genre, key). One sub-task within this broader definition is music infilling [14, 23], where the model learns to generate the missing parts or “fills”  x , given an incomplete composition  c_{1},...c_{j} , with  j  events.




The proposed unified framework, as illustrated in Figure 2, aims to generate music  x  autoregressively based on both non-temporal conditions  m  and the music infilling condition  c . During training, the input conditions  m  and  c  
  - rev_ev_099f894ac84efbe17b3258a0 · wrk_33efe46a522b0be4488cb96d · parsed_6a3d2f33ea602b5eea7faa01 [24000, 32000): are prepended to the input sequence  x . We separate condition signals from each other and from music events using a <soc> and <eoc> token. We use an additional fully trainable embedding layer to embed  m  and the 2 separation tokens. Since the music infilling condition  c  shares the same format as the music events  x , they can be input directly to Moonbeam’s transformer base. The non-temporal conditions  m  are also added to the GRU decoder of Moonbeam via a feature extractor that consists of a trainable embedding layer and a linear layer. The unified framework has full anticipatory capability [14], since note onsets are in absolute time and due to the use of MRA. When generating the event  x_{t}  at timestep  t , the model can attend to previously generated tokens and the entire control sequence  c , including both past and future control events. Since  x  and  c  are both represented in absolute time, with MRA, the model calculates the relative onsets between  x_{t}  and all events in  c , thereby allowing the model to determine  x_{t} ’s relative position within the control sequence.








4 Experimental Settings



4.1 Pretraining Settings and Ablation Studies



We train Moonbeam at different scales: the model configurations and the data preprocessing pipeline are listed in Table 6 in Appendix D and Appendix E respectively. To increase training efficiency, we adopt LLaMa’s [29] data concatenation technique during data loading. Specifically, we concatenate the input sequence until the fixed sequence length ( L=1024 ) and use a block-diagonal causal attention mask to ensure data from different input samples will not attend to each other during training. We use an Adam optimizer with an initial learning rate of  3\times 10^{-4}  and decay factor of  0.85  per training epoch (due to the large size of our training data, the training does not exceed 9 epochs). We employ the Distributed Data Parallel (DDP) strategy to distribute training across two A100 GPUs 11
              1
              
              
              
            When training Moonbeam (S), we used 2 A100s with 40GB of RAM; and 2 A100s with 80GB RAM when training Moonbeam (M). Additionally, we leverage mixed precision training [42] to improve efficiency and reduce memory usage. Training Moonbeam (S) and Moonbeam (M) takes 54 hours and about 15 days, respectively.




We perform a series of ablation studies using Moonbeam (S) to verify the effectiveness of each module in Moonbeam and compare each model’s test perplexity using one randomly selected 5% test set of the Lakh Dataset [36]. In each baseline model, we replace one module of Moonbeam at a time and monitor the test perplexity. Specifically, we substitute FME [17] with a standard embedding lookup (except for onsets:  o , which would otherwise result in an excessively large dictionary size). We also replace MRA with either a standard multi-head group-query attention mechanism [29], or a variant of MRA. In the variant of MRA, we rotate all attention heads with the sum of all music attribute values. This variant also encodes the overall relative music information (see Appendix G for proof). Finally, we replace the GRU decoder with a 2-layer MLP with a hidden size of 1360 to model the unconditional distribution of each sub-event in  \tilde{x} , as defined in Section 3. We ensure the baseline model with replaced modules has approximately the same number of trainable parameters as the original model.






4.2 Downstream Task Settings



In the first set of music classification tasks, we compare our model with other large-scale pretrained music models: M3 [5], Clamp2 [5], and MusicBERT [6], evaluating them across a broader set of datasets and tasks, including player classification using PiJAMA30 [43] and Pianist8 [11], emotion classification using Emopia [44] and composer classification using a self-constructed dataset: Giant-Piano-MIDI 30 (GPM30) derived from GPM [45] to address the the lack of a high-quality composer classification dataset (see Appendix H for details). We include the full finetuning settings as well as a preliminary test to validate our finetuning architecture in Appendix H. To ensure fairness, we compare different models at the piece-level rather than clip-level, since the data representation varies from model to model. During evaluation, we observe that some baseline models cannot process long inputs, for instance the maximum input length for MusicBERT [6] is 1024. Following [45], for each model, when the input exceeds the maximum sequence length allowed, we use a non-overlapping sliding window to perform inference on different segments of the piece and average the logits to select the most likely output. We use accuracy and F1 score to evaluate these models.




For the conditional music generation and infilling tasks, we utilize the CoMMU dataset [24], composed and performed by professional composers, where each snippet of music  x  has a paired chordal accompaniment  c  (converted from chord symbols provided in the dataset), and 12 metadata conditions  m  (e.g., pitch and velocity range, number of measures, track role). The finetuning settings are provided in Appendix H. To validate our finetuning architecture, we conduct a series of ablation tests where we add (or remove) the condition signals  m  and  c  at the GRU and (or) the transformer and monitor the test perplexity of each model. Since test perplexity alone is not sufficiently informative, we assess some aspects of the model’s condition-following capability (controllability) by computing three metrics, which can be measured objectively. Specifically, we sample music from these models following the condition in the test set, using greedy sampling to minimize the randomness introduced by distribution-based sampling. The objective controllability metrics are described as follows: 1. the ratio of notes within the correct pitch and velocity range, with tolerances up to  \pm 5  bins;
and 2. whether the model could learn when to end a piece given the accompaniment and the duration specified in the metadata. To reflect this, we calculate the differences between the end times of the accompaniment and the generated music and calculate their mean and standard deviation. Note that these objective controllability metrics do not reflect musicality. For example, consider a scenario where a single note is repeatedly played at the correct pitch and velocity for the entire duration of the piece. While this may yield perfect objective scores, the resulting output would be completely non-musical.




After the ablation test, we compare our finetuned model against a strong baseline: a transformer-based model [24] with a REMI-like [7] tokenizer, trained with the same data. Based on manual inspection of the generated music, we used top-p sampling with  p=0.6  and temperature  t=0.7  to balance novelty and coherence for our model, following [14]. For the baseline model, we adopt the optimal sampling configuration reported in [24]. We compare these models based on their controllability and musicality. While some controllability metrics can be measured objectively (i.e., aforementioned pitch and velocity accuracy and end-time prediction), other aspects require subjective evaluation. Since the subjective evaluation involves assessing whether the generated music adheres to the input chord and metadata conditions, the listening test requires expertise and can only be carried out by experts. We recruited 20 music experts to participate in our study, of whom 55% had over 11 years of musical training and 90% had more than 4 years of training. The music experts are instructed to rate 10 randomly-sampled pairs of music generated from the two models, using the same sets of conditions from the test set. We asked the participants to rate the generated music on a 5-point Likert scale, using the following questions: 1. How well does the generated music fit with the chord condition an
  - rev_ev_ce8c2882b41de3080f0ecc14 · wrk_33efe46a522b0be4488cb96d · parsed_6a3d2f33ea602b5eea7faa01 [32000, 40000): d 2. the metadata condition?; 3. Does the generated music develop randomly or coherently?; 4. Overall, how much do you enjoy the generated music?








5 Results



5.1 Ablation Studies on Moonbeam (S)



The results of the ablation studies are shown in Table 1. Our proposed model, Moonbeam, equipped with the proposed tokenizer, MRA, and a GRU decoder, achieves the lowest test perplexity among all models. Notably, replacing the GRU decoder with an MLP results in increased test perplexity, which confirms the interdependencies between each sub-event. Moreover, without incorporating FME or MRA, the two ablated models rely mostly on absolute music information and lack relative context. This also results in higher test perplexity. These findings highlight the importance of incorporating music-domain-specific inductive biases into the transformer architecture, leading to enhanced model performance. Finally, the model with our proposed MRA outperforms its variant, demonstrating the effectiveness of MRA.




Table 1: Ablation study on Moonbeam (S)




Model	
Tokenizer Emb. Func.	
Attn. Type	
Sub-decoder	
Test PPL	




Moonbeam w/o FME	
Standard Emb	
MRA	
GRU	
4.216	


Moonbeam attn. variant	
FME	
MRA rotate all heads	
GRU	
2.512	


Moonbeam standard attn.	
FME	
Standard attention	
GRU	
2.512	


Moonbeam w/o GRU	
FME	
MRA	
MLP	
3.245	


Moonbeam	
FME	
MRA	
GRU	
2.423	









5.2 Downstream Music Classification Results



Table 2 presents the results of downstream music classification tasks. Across most tasks, Moonbeam (M) consistently achieves the highest performance. Despite its smaller size and being pretrained with fewer data, our small model: Moonbeam (S) performs reasonably well and even outperforms all other large models on PiJAMA30. For Pianist8, Moonbeam (M) achieves high accuracy and F1 score, likely due to the dataset featuring pianists from very different genres, making them easily distinguishable. On the Emopia dataset, while M3 achieves the best performance, Moonbeam (M) performs competitively, within about 2% of M3. Finally, on GPM30, Moonbeam (M) again leads on accuracy and F1. These results show the robustness and effectiveness of Moonbeam in various music classification tasks, highlighting its potential for broader applications.




Table 2: Downstream music classification results




Dataset	
PiJAMA30[43]	
Pianist8[11]	
Emopia[44]	
GPM30	


Task	
Pianist Classification	
Pianist Classification	
Emotion Classification	
Composer Classification	


Model	
Acc	
F1 Macro	
Acc	
F1 Macro	
Acc	
F1 Macro	
Acc	
F1 Macro	


Clamp 2 [5]	
0.440	
0.219	
0.892	
0.891	
0.659	
0.652	
0.644	
0.549	


M3 [5]	
0.262	
0.077	
0.784	
0.786	
0.715	
0.688	
0.385	
0.160	


MusicBert [6]	
0.550	
0.452	
0.811	
0.806	
0.682	
0.674	
0.630	
0.575	


Moonbeam (S)	
0.649	
0.596	
0.811	
0.804	
0.636	
0.623	
0.541	
0.470	


Moonbeam (M)	
0.679	
0.638	
0.946	
0.947	
0.693	
0.682	
0.648	
0.635	









5.3 Downstream Conditional Music Generation Ablation Studies and Evaluation



From the results of the ablation studies in Table 3, we observe firstly that the metadata conditioning alone is insufficient for the model to end a piece at the correct time, as indicated by the large mean and standard deviation of timing difference. Moreover, including the metadata condition at the GRU is essential for velocity and pitch accuracy. Second, when we only add the chord condition, the model fails to generate notes in the correct pitch and velocity ranges, as expected. However, it does learn where to end a piece, possibly based on the relative position of generated notes within the overall chord sequence. Third, allowing a tolerance up to  \pm 5  bins greatly improves results, showing that many of the errors are small. These observations validate our finetuning architecture - by incorporating the metadata condition into both the GRU and the Transformer, and applying the chord condition only to the Transformer, the model achieves the lowest test perplexity and learns to generate music with appropriate pitch, dynamics and duration. We also compared these objective metrics with the baseline model and our model slightly underperforms the baseline model in terms of pitch and velocity accuracy. The listening test results in Table 4, however, show that Moonbeam was rated significantly better than the baseline model on all aspects of the evaluation, indicating that it can generate music with greater musicality and better adherence to metadata conditions.




Table 3: Ablation studies and objective evaluation for downstream conditional music generation




Metadata Location	
Chord Location	
Test PPL	
Velocity Accuracy	
Pitch Accuracy	
Timing	


	
	
	
tol=0	
tol=1	
tol=3	
tol=5	
tol=0	
tol=1	
tol=3	
tol=5	
Mean / STD	


GRU	
None	
2.367	
0.879	
0.916	
0.952	
0.971	
0.701	
0.775	
0.844	
0.916	
-0.898 / 6.025	


Transformer	
None	
2.356	
0.358	
0.423	
0.494	
0.531	
0.254	
0.275	
0.342	
0.393	
0.177 / 2.726	


GRU+Transformer	
None	
2.344	
0.872	
0.906	
0.954	
0.964	
0.870	
0.915	
0.941	
0.971	
5.205 / 21.751	


None	
GRU	
2.412	
0.208	
0.232	
0.286	
0.325	
0.157	
0.169	
0.239	
0.250	
-2.177 / 6.687	


None	
Transformer	
2.295	
0.213	
0.269	
0.309	
0.326	
0.105	
0.115	
0.163	
0.225	
-0.151 / 1.367	


None	
GRU+Transformer	
2.301	
0.215	
0.260	
0.290	
0.305	
0.113	
0.121	
0.139	
0.187	
0.102 / 0.601	


GRU+Transformer	
GRU+Transformer	
2.266	
0.811	
0.871	
0.905	
0.958	
0.828	
0.887	
0.940	
0.958	
-0.112 / 1.008	


GRU+Transformer	
Transformer	
2.254	
0.862	
0.895	
0.932	
0.968	
0.851	
0.889	
0.934	
0.952	
0.233 / 3.397	


Baseline [24]	
Baseline [24]	
N/A	
0.997	
0.999	
1.000	
1.000	
0.915	
0.957	
0.988	
0.993	
-0.887 / 1.530	







Table 4:  Human evaluation of paired comparisons of music generated by different systems following the same condition. p-values are reported using a Wilcoxon signed rank test.




Model	
Chord-Generation-Fit	
Metadata-Generation-Fit	
Coherence	
Overall	




Moonbeam	
3.955  \pm  0.968	
3.950  \pm  0.934	
3.940  \pm  0.965	
3.600  \pm  1.047	


Transformer Baseline [24]	
3.210  \pm  1.054	
3.215  \pm  1.129	
3.105  \pm  1.029	
2.885  \pm  1.131	


p-value	
1.424e-14	
1.618e-12	
1.590e-17	
9.678e-12	











6 Conclusion



We present Moonbeam: a transformer-based MIDI foundation model pretrained using a large and diverse collection of MIDI data. Using both absolute and relative music attributes through a novel tokenizer and our Multidimensional Relative Attention, Moonbeam outperforms other baselines on a broad range of tasks and datasets. Our two finetuning architectures for downstream classification and conditional generation tasks were shown to be effective in multiple experiments. We envision Moonbeam to empower a wide range of downstream tasks in the Music Information Retrieval (MIR) field. Our proposed model architecture has potential applications beyond music, in domains involving multi-dimensional data where relative positional information is crucial, such as robotics.






References



      
[1]

R. Yuan, H. Lin, Y. Wang, Z. Tian, S. Wu, T. Shen, G. Zhang, Y. Wu, C. Liu, Z. Zhou, L. Xue, Z. Ma, Q. Liu, T. Zheng, Y. Li, Y. Ma, Y. Liang, X. Chi, R. Liu, Z. Wang, C. Lin, Q. Liu, T. Jiang, W. Huang, W. Chen, J. Fu, E. Benetos, G. Xia, R. B. Dannenberg, W. Xue, S. Kang, and Y. Guo, “Chatmusician: Understanding and generating music intrinsically with LLM,” in Findings of the Association for Computational Linguistics, ACL 2024, Bangkok, Thailand and virtual meeting, August 11-16, 2024. Association for Computational Linguistics, 2024, pp. 6252–6271.



      
[2]

X. Qu, Y. Bai, Y. Ma, Z. Zhou, K. M. Lo, J. Liu, R. Yuan, L. Min, X. Liu, T. Zhang, X. Du, S. Guo, Y. Liang, Y. Li, S. Wu, J. Zhou, T. Zheng, Z. Ma, F. Han, W. Xue, G. Xia, E. Benetos, X. Yue, C. Lin, X. Tan, S. W. Huang, W. Chen, J. Fu, and G. Zhang, “Mupt: A generative symbolic music pretrained transformer,” in The Thirteenth International Conference on Learning Representations, ICLR 2025, Singapore, 
  - rev_ev_5b4c4ab665da35fd69a2670a · wrk_e31e01cb620170a097a56dec · abs_fb0cc46703b5ddf6cbcb94e7 [0, 843): Symbolic music analysis tasks are often performed by models originally developed for Natural Language Processing, such as Transformers. Such models require the input data to be represented as sequences, which is achieved through a process of tokenization. Tokenization strategies for symbolic music often rely on absolute MIDI values to represent pitch information. However, music research largely promotes the benefit of higher-level representations such as melodic contour and harmonic relations for which pitch intervals turn out to be more expressive than absolute pitches. In this work, we introduce a general framework for building interval-based tokenizations. By evaluating these tokenizations on three music analysis tasks, we show that such interval-based tokenizations improve model performances and facilitate their explainability.
  - rev_ev_132d0805b88d8a2719eef699 · wrk_cd402d78bb2076d71253f2c4 · abs_27512e6f54e5baccb5d6a7bb [0, 1268): Procedural generation of music game levels is an exciting yet challenging problem, as levels must translate musical structure into interactive sequences of timed gameplay events. Most existing approaches formulate this task by frame-based representations, dividing audio into uniform time grids and predicting events at each frame. This makes gameplay events implicit across many frames. As a result, it is hard to describe event-level timing relations and longer-range structure found in human-authored levels. We use procedural generation as a practical setting to study how musical cues map to interactive event sequences. Inspired by event-based symbolic music modeling, we propose a token-level sequence formulation that casts level generation as a multimodal sequence-to-sequence problem. Conditioned on an audio excerpt and level metadata, the model generates a token sequence alternating gameplay-event and beat-shift tokens. This explicitly represents actions and their relative timing in beat space. Based on this formulation, we build a Transformer model. It outperforms representative frame-level baselines under event-level evaluation. It also enables systematic analysis of how audio supports rhythm-aligned event prediction beyond metadata conditioning.
  - rev_ev_b692099a7d25db2bdc948da5 · wrk_f533757583e72aed33927bb1 · abs_b8290905eb325fe196427571 [0, 900): We propose a pre-trained BERT-like model for symbolic music understanding that achieves competitive performance across a wide range of downstream tasks. To achieve this target, we design two novel pre-training objectives, namely token correction and pianoroll prediction. First, we sample a portion of note tokens and corrupt them with a limited amount of noise, and then train the model to denoise the corrupted tokens; second, we also train the model to predict bar-level and local pianoroll-derived representations from the corrupted note tokens. We argue that these objectives guide the model to better learn specific musical knowledge such as pitch intervals. For evaluation, we propose a benchmark that incorporates 12 downstream tasks ranging from chord estimation to symbolic genre classification. Results confirm the effectiveness of the proposed pre-training objectives on downstream tasks.

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-1：评审所需材料不足，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_51879e183f5ceb64fde0862f: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 0 次、失败 1 次、未执行 2 项。存在检索执行失败，且未获得可供核验的绑定材料；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 3 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- NP-1 恢复停止：Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding.

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

- card_51879e183f5ceb64fde0862f：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- PJ-RoPE: A Fourier-Jet-Affine Position Space for Relative Attention：[https://arxiv.org/pdf/2606.05345](https://arxiv.org/pdf/2606.05345)
- Event-Based Token Sequences for Audio-Conditioned Music-Game Level Modeling：[https://arxiv.org/pdf/2607.09095](https://arxiv.org/pdf/2607.09095)
- Moonbeam: A MIDI Foundation Model Using Both Absolute and Relative Music Attributes：[https://arxiv.org/pdf/2505.15559](https://arxiv.org/pdf/2505.15559)
- ShrutiSense: Microtonal Modeling and Correction in Indian Classical Music：[https://arxiv.org/pdf/2508.01498](https://arxiv.org/pdf/2508.01498)
- Improving BERT for Symbolic Music Understanding Using Token Denoising and Pianoroll Prediction：[https://arxiv.org/pdf/2507.04776](https://arxiv.org/pdf/2507.04776)
- Evaluating Interval-based Tokenization for Pitch Representation in Symbolic Music Analysis：[https://arxiv.org/pdf/2501.04630](https://arxiv.org/pdf/2501.04630)
- A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling：[https://arxiv.org/pdf/2212.00973](https://arxiv.org/pdf/2212.00973)
- Learning Transposition-Invariant Interval Features from Symbolic Music and Audio：[https://arxiv.org/pdf/1806.08236](https://arxiv.org/pdf/1806.08236)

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
