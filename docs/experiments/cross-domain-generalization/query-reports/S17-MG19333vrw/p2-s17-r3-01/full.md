# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | 面向长序列和音乐结构建模的生成模型研究 |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T09:59:08+00:00 |
| 材料所属时间 | 2026-11-30T09:32:47+00:00 至 2026-11-30T09:59:08+00:00 |
| 查新范围 | Transformer、注意力机制、高效Transformer、稀疏注意力机制、长序
列、音乐生成、音乐结构、attention、efficient Transformer、sparse attention、long sequence、music generation、music structure |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

随着深度学习迅速发展，利用深度神经网络进行艺术的创作已经成为当今
热门研究方向，自动创作音乐是其中的重要组成部分。最近几年，Transformer
及其变体模型被越来越多地应用于音乐生成中，但这样做有两个普遍存在的挑
战：首先，音乐的序列通常很长（超过10000 个token），这使得二次复杂度的
全注意力机制很难胜任；其次，音乐具有独特的重复结构，而现有方法并未针
对这一特点进行建模，在生成具有很好结构的音乐方面有所欠缺。
本文研究针对音乐生成的长序列建模和音乐结构建模的方法，提出
Museformer 模型，这是一种结合细粒度和粗粒度注意力的Transformer 变体模
型。具体来说，通过细粒度注意力机制，每个token 直接关注到与音乐结构最
相关的小节的所有token；通过粗粒度注意力机制，每个token 只关注到其他小
结的总结信息，而不是每一个具体的token，以减少计算成本。本文提出使用相
似度统计的方法以探究音乐的结构，并据此结果来确定结构相关小节，同时利
用区块稀疏等技术做到模型的高效编码实现。Museformer 的优点为：一方面，
细粒度注意力可以重点学习与音乐结构相关的信息，而粗粒度注意力可捕获其
他上下文信息，两者结合使得模型具有良好的效果；另一方面，模型的效率较
高，相较于原始Transformer，具有更低的存储和计算复杂度。
本文开展了全面的实验以探究Museformer 的性能。客观和主观实验的结果
证明Museformer 相比其他模型在生成音乐上具有更高的质量和更好的结构，尤
其是在长距离结构上具有明显优势。与全注意力模型相比，它可以建模超过3
倍长的音乐序列，且具有更快的运行速度。

---

## 二、项目科学技术要点

- 提出结合细粒度与粗粒度注意力的FC-Attention：对结构相关小节直接计算其全部token的细粒度注意力，对其他小节仅关注其总结token，以兼顾音乐结构信息与上下文信息并降低长序列注意力计算成本。
- 提出基于相似度统计分析音乐重复结构并确定结构相关小节，使细粒度注意力能够选择性覆盖与当前生成位置结构相关的小节。
- 在Museformer输入层中，为每个小节插入用于局部信息聚合的总结token，并以小节和节拍信息编码音乐位置，再与token embedding拼接后线性映射为最终表示。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p2-s17-r3-01 |
| 输入来源 | text_layer |
| 页数 | 74 |
| 参考文献数量 | 85 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出结合细粒度与粗粒度注意力的FC-Attention：对结构相关小节直接计算其全部token的细粒度注意力，对其他小节仅关注其总结token，以兼顾音乐结构信息与上下文信息并降低长序列注意力计算成本。 | FC-Attention combines fine- and coarse-grained attention: it directly attends to all tokens in structure-related bars, while attending only to summary tokens of other bars, capturing structural and contextual information while reducing attention cost for long sequences. |
| NP-2 | 提出基于相似度统计分析音乐重复结构并确定结构相关小节，使细粒度注意力能够选择性覆盖与当前生成位置结构相关的小节。 | Similarity statistics are used to analyze musical repetition structures and identify structure-related bars, enabling fine-grained attention to selectively cover bars structurally relevant to the current generation position. |
| NP-3 | 在Museformer输入层中，为每个小节插入用于局部信息聚合的总结token，并以小节和节拍信息编码音乐位置，再与token embedding拼接后线性映射为最终表示。 | Museformer's input layer inserts a summary token for each bar to aggregate local information and encodes musical positions using bar and beat information, concatenating these with token embeddings before a linear projection to the final representation. |

最终落盘查新点：3 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

---

## 四、查新范围要求

检索范围围绕各查新点的中英文表述及技术特征展开。

---

## 五、文献检索范围及检索策略

### 5.1 文献检索来源

- arXiv

### 5.2 检索词

- Transformer
- 注意力机制
- 高效Transformer
- 稀疏注意力机制
- 长序
列
- 音乐生成
- 音乐结构
- attention
- efficient Transformer
- sparse attention
- long sequence
- music generation
- music structure

### 5.3 检索式

- **NP-1**
  - `(all:"hybrid attention" OR all:"multi-granularity attention") AND (all:"summary tokens" OR all:"segment summaries")`（arxiv；零命中）
  - `(all:"local attention" OR all:"blockwise attention") AND (all:"global tokens" OR all:"summary tokens")`（arxiv；有命中）
  - `(all:"local attention" OR all:"blockwise attention") AND (all:"global tokens" OR all:"summary tokens") AND (all:"hierarchical attention" OR all:"long sequence modeling")`（arxiv；零命中）
  - `(all:"efficient attention" OR all:"sparse attention") AND (all:"long sequence modeling" OR all:"linear attention")`（arxiv；执行失败）
- **NP-2**
  - `(all:"music generation" OR all:"symbolic music generation") AND (all:"self-similarity matrix" OR all:"similarity matrix")`（arxiv；零命中）
  - `(all:"music" OR all:"musical structure") AND (all:"self-similarity matrix" OR all:"repetition detection")`（arxiv；有命中）
  - `(all:"music" OR all:"musical structure") AND (all:"self-similarity matrix" OR all:"repetition detection") AND (all:"bar-level similarity" OR all:"musical repetition")`（arxiv；零命中）
  - `(all:"music generation" OR all:"symbolic music generation") AND (all:"long-range dependency" OR all:"long-term structure")`（arxiv；部分成功）
  - `(all:"music generation" OR all:"symbolic music generation") AND (all:"long-range dependency" OR all:"long-term structure") AND (all:"retrieval-augmented generation" OR all:"hierarchical attention" OR all:"memory mechanism")`（arxiv；零命中）
- **NP-3**
  - `(all:"music transformer" OR all:"symbolic music") AND (all:"bar token" OR all:"summary token" OR all:"global token")`（arxiv；零命中）
  - `(all:"bar embedding" OR all:"beat embedding" OR all:"metrical position") AND (all:"music transformer" OR all:"symbolic music")`（arxiv；零命中）
  - `(all:"music transformer" OR all:"symbolic music") AND (all:"relative position encoding" OR all:"metrical encoding" OR all:"rhythmic position")`（arxiv；有命中）
  - `(all:"symbolic music" OR all:"music transformer") AND (all:"bar token" OR all:"measure token" OR all:"summary token")`（arxiv；零命中）
  - `(all:"bar embedding" OR all:"measure embedding") AND (all:"beat embedding" OR all:"metrical position")`（arxiv；零命中）
  - `(all:"positional encoding" OR all:"position embedding") AND all:"token embedding"`（arxiv；有命中）
  - `(all:"positional encoding" OR all:"position embedding") AND all:"token embedding" AND (all:"concatenation" OR all:"linear projection")`（arxiv；部分成功）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-R2-SEMANTIC-1 | feature_supplement | 2 | 因 Reviewer 对 NP-3 的语义证据缺口提出补证需求，针对已识别相关工作的输入表示与token构造方法，核查其是否披露每小节后插入用于局部聚合的总结token、是否同时使用小节与节拍embedding表示音乐位置，以及是否将位置embedding与token embedding拼接并经线性层映射。需要能够逐项确认或说明无法确认的原文方法证据；本任务区别于此前面向音乐生成主题的宽泛文献检索，重点是对这些具体机制及其组合进行特征级核实。 |

### 5.5 元数据核验来源

arxiv、Crossref、DataCite、DOI.org

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 2 轮检索计划，生成 20 张原始证据卡；Validator 通过 18 张，报告采用 17 张，拒绝 2 张。

### 6.2 相关文献

### card_b7c82405bb839c54e7ba858e · ETC: Encoding Long and Structured Inputs in Transformers

- 查新点：NP-1
- 主要贡献：ETC提出全局—局部注意力架构，以全局辅助token与长输入token交互，并将长输入token之间的注意力限制在局部半径内，从而扩展可处理的输入长度；结合相对位置编码和灵活掩码来表示层级及其他结构化输入，并使用CPC预训练任务增强结构信息建模。
- 相关性：0.94
- 置信度：0.98
- 来源：
  - ETC: Encoding Long and Structured Inputs in Transformers：https://arxiv.org/pdf/2004.08483
    - 引文：Global-local attention is a generalization of several of the models presented above. ETC receives two separate input sequences: the global input  x^{g}=(x^{g}_{1},...,x^{g}_{n_{g}})  and the long input  x^{l}=(x^{l}_{1},...,x^{l}_{n_{l}}) . Typically, the long input contains the input a standard Transformer would receive, while the global input contains a much smaller number of auxiliary tokens ( n_{g}\ll n_{l} ). Attention is then split into four separate pieces: global-to-global (g2g), global-to-long (g2l), long-to-global (l2g), and long-to-long (l2l).<br>Attention in the l2l piece (the most computationally expensive piece) is restricted to a fixed radius  r\ll n_{l} . To compensate for this limited attention span, the tokens in the global input have unrestricted attention, and thus long
    - 位置：artifact parsed_2d4e471627cdd4a78432a153 chars:13021-13818
  - ETC: Encoding Long and Structured Inputs in Transformers：https://arxiv.org/pdf/2004.08483
    - 引文：If  r=1  and  n_{g}=1 , we recover exactly the Star Transformer (Section 2). Similarly, placing all the tokens in the global input and setting  n_{l}=0  yields standard Transformer attention. Attention in ETC is  O(n_{g}(n_{g}+n_{l})+n_{l}(n_{g}+2r+1)) . If we assume  n_{g}=O(2r+1) , we see attention is linear in the size of the long input:  O(n_{g}^{2}+n_{g}n_{l}) .
    - 位置：artifact parsed_2d4e471627cdd4a78432a153 chars:14684-15053
  - ETC: Encoding Long and Structured Inputs in Transformers：https://arxiv.org/pdf/2004.08483
    - 引文：ETC is particularly well suited to capture hierarchical structure thanks to three mechanisms. First, as originally conceived, the vocabulary of relative position labels is used to represent token relative positions. However, seeing a Transformer as a graph neural network over a graph  g  (with one vertex per token in  x , and edges representing their relations), we can expand this vocabulary to label some edges with labels for relations such as is-a, part-of, or others. Second, the division between long and global input induces a natural structure where the global input contains summary tokens of sets of tokens in  x  (a 2-level hierarchy). However, we can also have tokens summarizing sets of summary tokens (constructing a 3-level hierarchy, or beyond). Third, if some pairs of tokens
    - 位置：artifact parsed_2d4e471627cdd4a78432a153 chars:19336-20130
  - ETC: Encoding Long and Structured Inputs in Transformers：https://arxiv.org/pdf/2004.08483
    - 引文：Transformer models have advanced the state of the art in many Natural Language Processing (NLP) tasks. In this paper, we present a new Transformer architecture, Extended Transformer Construction (ETC), that addresses two key challenges of standard Transformer architectures, namely scaling input length and encoding structured inputs. To scale attention to longer inputs, we introduce a novel global-local attention mechanism between global tokens and regular input tokens. We also show that combining global-local attention with relative position encodings and a Contrastive Predictive Coding (CPC) pre-training objective allows ETC to encode structured inputs. We achieve state-of-the-art results on four natural language datasets requiring long and/or structured inputs.
    - 位置：artifact abs_df4ab7ed7ca9140cbdfd4433 chars:0-773

### card_7a90fe71f891728fde448c0d · FreqFormer: Hierarchical Frequency-Domain Attention with Adaptive Spectral Routing for Long-Sequence Video Diffusion Transformers

- 查新点：NP-1
- 主要贡献：提出面向长序列视频扩散 Transformer 的频率感知异构注意力框架 FreqFormer：将 token 特征划分为频带，分别采用低频压缩内容上的稠密全局注意力、中频结构化块稀疏注意力和高频滑动窗口局部注意力，并通过轻量频谱路由网络按层统计和扩散时间步分配注意力头；还结合跨频带摘要 token 残差交换与融合 GPU 执行方案。
- 相关性：0.91
- 置信度：0.98
- 来源：
  - FreqFormer: Hierarchical Frequency-Domain Attention with Adaptive Spectral Routing for Long-Sequence Video Diffusion Transformers：https://arxiv.org/pdf/2604.22808
    - 引文：Long-sequence video diffusion transformers hit a quadratic self-attention cost that dominates runtime and memory for very long token sequences. Most efficient attention methods use one approximation everywhere, yet video features are spectrally structured: low frequencies carry global layout and coarse motion; high frequencies carry texture and fine detail. We present FreqFormer, a frequency-aware heterogeneous attention framework. Token features are split into spectral bands with different operators: dense global attention on compressed low-frequency content, structured block-sparse attention on mid frequencies, and sliding-window local attention on high frequencies. A lightweight spectral routing network allocates heads across bands using layer statistics and the diffusion timestep,
    - 位置：artifact abs_173059e9d8b1260552406ecd chars:0-795
  - FreqFormer: Hierarchical Frequency-Domain Attention with Adaptive Spectral Routing for Long-Sequence Video Diffusion Transformers：https://arxiv.org/pdf/2604.22808
    - 引文：shifting compute toward global structure early in denoising and detail later. Cross-band summary tokens provide cheap residual exchange. FreqFormer is paired with a fused GPU execution plan that co-schedules dense, sparse, and local branches to cut kernel launches and memory traffic. We give a consistent complexity model, an orthonormal-decomposition view of approximation, and simulation-based systems numbers (throughput, arithmetic intensity, memory traffic, duration scaling). In simulations from 64K to 1M tokens, FreqFormer substantially reduces estimated attention FLOPs and KV-related memory traffic versus dense attention while keeping a hardware-friendly pattern, supporting spectrally structured heterogeneous attention as a practical direction for long-video diffusion transformers.
    - 位置：artifact abs_173059e9d8b1260552406ecd chars:796-1592

### card_694dd50a241ca1036e619a88 · Beyond Attentive Tokens: Incorporating Token Importance and Diversity for Efficient Vision Transformers

- 查新点：NP-1
- 主要贡献：提出一种面向视觉Transformer的高效token解耦与合并方法，联合考虑token重要性和多样性进行token剪枝。
- 相关性：0.55
- 置信度：0.98
- 来源：
  - Beyond Attentive Tokens: Incorporating Token Importance and Diversity for Efficient Vision Transformers：https://arxiv.org/pdf/2211.11315
    - 引文：Vision transformers have achieved significant improvements on various vision tasks but their quadratic interactions between tokens significantly reduce computational efficiency. Many pruning methods have been proposed to remove redundant tokens for efficient vision transformers recently. However, existing studies mainly focus on the token importance to preserve local attentive tokens but completely ignore the global token diversity. In this paper, we emphasize the cruciality of diverse global semantics and propose an efficient token decoupling and merging method that can jointly consider the token importance and diversity for token pruning. According to the class token attention, we decouple the attentive and inattentive tokens. In addition to preserving the most discriminative local
    - 位置：artifact abs_2e94167eb43762252612d0d5 chars:0-794
  - Beyond Attentive Tokens: Incorporating Token Importance and Diversity for Efficient Vision Transformers：https://arxiv.org/pdf/2211.11315
    - 引文：tokens, we merge similar inattentive tokens and match homogeneous attentive tokens to maximize the token diversity. Despite its simplicity, our method obtains a promising trade-off between model complexity and classification accuracy. On DeiT-S, our method reduces the FLOPs by 35% with only a 0.2% accuracy drop. Notably, benefiting from maintaining the token diversity, our method can even improve the accuracy of DeiT-T by 0.1% after reducing its FLOPs by 40%.
    - 位置：artifact abs_2e94167eb43762252612d0d5 chars:795-1258

### card_34ca52651a4fd437a6b3b102 · Investigating End-to-End ASR Architectures for Long Form Audio Transcription

- 查新点：NP-1
- 主要贡献：本文概述并评估了用于长音频转录的端到端ASR模型，比较卷积、带挤压激励的卷积以及带注意力的卷积三类架构，并在多个长音频基准上评估词错误率、最大音频长度和实时因子。
- 相关性：0.45
- 置信度：0.98
- 来源：
  - Investigating End-to-End ASR Architectures for Long Form Audio Transcription：https://arxiv.org/pdf/2309.09950
    - 引文：This paper presents an overview and evaluation of some of the end-to-end ASR models on long-form audios. We study three categories of Automatic Speech Recognition(ASR) models based on their core architecture: (1) convolutional, (2) convolutional with squeeze-and-excitation and (3) convolutional models with attention. We selected one ASR model from each category and evaluated Word Error Rate, maximum audio length and real-time factor for each model on a variety of long audio benchmarks: Earnings-21 and 22, CORAAL, and TED-LIUM3. The model from the category of self-attention with local attention and global token has the best accuracy comparing to other architectures. We also compared models with CTC and RNNT decoders and showed that CTC-based models are more robust and efficient than RNNT
    - 位置：artifact abs_1616bb168aeeba228cbb982f chars:0-797

### card_a64b3c9c9e834a65a3c37157 · Self-Similarity-Based and Novelty-based loss for music structure analysis

- 查新点：NP-2
- 主要贡献：提出用于音乐结构边界检测的监督式方法，联合优化基于学习特征构造的自相似矩阵损失与从该矩阵估计新颖度分数的损失，并通过自注意力学习相对于曲目上下文的特征。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - Self-Similarity-Based and Novelty-based loss for music structure analysis：https://arxiv.org/pdf/2309.02243
    - 引文：Music Structure Analysis (MSA) is the task aiming at identifying musical segments that compose a music track and possibly label them based on their similarity. In this paper we propose a supervised approach for the task of music boundary detection. In our approach we simultaneously learn features and convolution kernels. For this we jointly optimize -- a loss based on the Self-Similarity-Matrix (SSM) obtained with the learned features, denoted by SSM-loss, and -- a loss based on the novelty score obtained applying the learned kernels to the estimated SSM, denoted by novelty-loss. We also demonstrate that relative feature learning, through self-attention, is beneficial for the task of MSA. Finally, we compare the performances of our approach to previously proposed approaches on the
    - 位置：artifact abs_80e98e78ca28852732d9a1ee chars:0-791
  - Self-Similarity-Based and Novelty-based loss for music structure analysis：https://arxiv.org/pdf/2309.02243
    - 引文：Ground-truth SSM  \mathbf{S}_{ij} .<br>The ground-truth ssm,  \mathbf{S}_{ij} , is constructed using annotated segments (start and end time) and their associated labels.<br>We rely on the homogeneity assumption, i.e. we suppose that all times  t_{i}  that fall within a segment are identical since they share the same label.<br>If we denote by  \text{seg}(t_{i})  the segment  t_{i}  belongs to and by  \text{label}(\text{seg}(t_{i}))  its label, we assign the value  \mathbf{S}_{ij}\!=\!1  if  \text{label}(\text{seg}(t_{i}))=\text{label}(\text{seg}(t_{j}))  and  0  otherwise.<br>Note that we could relax this identity constraint to allow representing similarity between labels (for example using an edit distance between labels).<br>This is for example important for RWC-POP dataset, where labels denotes some
    - 位置：artifact parsed_f81f94af2cdaabec88b31cb3 chars:17630-18427

### card_604ae6f9cc6d41b4164aacd9 · SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss

- 查新点：NP-2
- 主要贡献：提出 SSM-Net，通过训练深度编码器，使其音频特征计算得到的自相似矩阵逼近基于音乐分段标签构造的真实自相似矩阵，从而学习用于音乐结构分析的特征。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：https://arxiv.org/pdf/2211.08141
    - 引文：In this paper, we propose a new paradigm to learn audio features for Music Structure Analysis (MSA). We train a deep encoder to learn features such that the Self-Similarity-Matrix (SSM) resulting from those approximates a ground-truth SSM. This is done by minimizing a loss between both SSMs. Since this loss is differentiable w.r.t. its input features we can train the encoder in a straightforward way. We successfully demonstrate the use of this training paradigm using the Area Under the Curve ROC (AUC) on the RWC-Pop dataset.
    - 位置：artifact abs_0334f96d431e60a26bde8c7c chars:0-530
  - SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：https://arxiv.org/pdf/2211.08141
    - 引文：Generating a ground-truth SSM  \mathbf{S}_{ij} .<br>To generate  \mathbf{S}_{ij} , we rely on the homogeneity assumption, i.e. we suppose that all  t_{i}  that fall within an annotated segment are identical since they share the same label.<br>If we denote by  \text{seg}(t_{i})  the segment  t_{i}  belongs to and by  \text{label}(\text{seg}(t_{i}))  its label, we assign the value  \mathbf{S}_{ij}=1  if  \text{label}(\text{seg}(t_{i}))=\text{label}(\text{seg}(t_{j})) .
    - 位置：artifact parsed_e13394f1dfd01b9eea31b5a1 chars:7222-7687
  - SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：https://arxiv.org/pdf/2211.08141
    - 引文：g  is here a simple cosine-similarity which we scale to  [0,1] :
    - 位置：artifact parsed_e13394f1dfd01b9eea31b5a1 chars:5490-5554

### card_2471089870c1486527847b15 · RPPNet: Perceptually-Grouped Rhythm-Pitch Primitives for Long-Term Structure Melody Generation via Boundary-Aware Modeling

- 查新点：NP-2
- 主要贡献：提出RPPNet两阶段层级旋律生成框架，以由声学线索、听觉惯性和相似性感知驱动的可变长节奏—音高原语替代固定小节边界，并通过自动分组与RPP级结构规划、音符级解码提升长程结构连贯性。
- 相关性：0.76
- 置信度：0.96
- 来源：
  - RPPNet: Perceptually-Grouped Rhythm-Pitch Primitives for Long-Term Structure Melody Generation via Boundary-Aware Modeling：https://arxiv.org/pdf/2607.19776
    - 引文：We propose RPPNet, a two-stage hierarchical framework with a novel perception-driven structural representation. It replaces fixed bar-level boundaries with flexible rhythm-pitch primitives grouped by acoustic cues, auditory inertia, and similarity perception.
    - 位置：artifact parsed_8ae107ef664ca45edcb35d68 chars:4949-5208
  - RPPNet: Perceptually-Grouped Rhythm-Pitch Primitives for Long-Term Structure Melody Generation via Boundary-Aware Modeling：https://arxiv.org/pdf/2607.19776
    - 引文：This work integrates music-psychological principles with music theory to propose RPPNet, a perception-driven structural representation for melody generation that transcends fixed bar-level boundaries through hierarchical decoupled generation. Experiments confirm that this framework significantly outperforms existing baselines in long-term structural coherence and overall musicality.
    - 位置：artifact parsed_8ae107ef664ca45edcb35d68 chars:27485-27870

### card_ed2fa3372a1b6ce228667d88 · Efficient Long-Sequence Diffusion Modeling for Symbolic Music Generation

- 查新点：NP-2
- 主要贡献：提出 SMDIM，用结构化状态空间模型以近线性成本捕捉长程音乐上下文，并通过混合细化方案选择性改进局部音乐细节，以提升长序列符号音乐生成的效率与质量。
- 相关性：0.78
- 置信度：0.94
- 来源：
  - Efficient Long-Sequence Diffusion Modeling for Symbolic Music Generation：https://arxiv.org/pdf/2603.00576
    - 引文：Symbolic music generation is a challenging task in multimedia generation, involving long sequences with hierarchical temporal structures, long-range dependencies, and fine-grained local details. Though recent diffusion-based models produce high quality generations, they tend to suffer from high training and inference costs with long symbolic sequences due to iterative denoising and sequence-length-related costs. To deal with such problem, we put forth a diffusing strategy named SMDIM to combine efficient global structure construction and light local refinement. SMDIM uses structured state space models to capture long range musical context at near linear cost, and selectively refines local musical details via a hybrid refinement scheme. Experiments performed on a wide range of symbolic
    - 位置：artifact abs_ac92ce26671ed1cf90f529aa chars:0-795
  - Efficient Long-Sequence Diffusion Modeling for Symbolic Music Generation：https://arxiv.org/pdf/2603.00576
    - 引文：music datasets which encompass various Western classical music, popular music and traditional folk music show that the SMDIM model outperforms the other state-of-the-art approaches on both the generation quality and the computational efficiency, and it has robust generalization to underexplored musical styles. These results show that SMDIM offers a principled solution for long-sequence symbolic music generation, including associated attributes that accompany the sequences. We provide a project webpage with audio examples and supplementary materials at https://3328702107.github.io/smdim-music/.
    - 位置：artifact abs_ac92ce26671ed1cf90f529aa chars:796-1396

### card_27559747ee833d948fbfd1bc · Generating High-quality Symbolic Music Using Fine-grained Discriminators

- 查新点：NP-3
- 主要贡献：提出用于符号音乐生成的细粒度旋律与节奏判别器，通过旋律—节奏解耦、旋律判别器的音高增强策略，以及节奏判别器的基于小节的相对位置编码，为生成器提供针对性的对抗反馈。
- 相关性：0.86
- 置信度：0.97
- 来源：
  - Generating High-quality Symbolic Music Using Fine-grained Discriminators：https://arxiv.org/pdf/2408.01696
    - 引文：We design a melody-rhythm decoupling module for symbolic music and incorporate pitch enhancement strategies and bar-level relative position encoding to enhance the corresponding fine-grained discriminators, providing elaborate feedback to the generator.
    - 位置：artifact parsed_2fa77a0aaba3367c4bc6a55c chars:5415-5668
  - Generating High-quality Symbolic Music Using Fine-grained Discriminators：https://arxiv.org/pdf/2408.01696
    - 引文：Refer to caption <br>Figure 3: <br>Illustration of the proposed bar-level relative positional encoding (RPE).<br>The relative position accumulates from the previous [Bar] token to the next [Bar] token,<br>implemented by learnable embedding, and then added to the token embedding with the vanilla positional embedding.
    - 位置：artifact parsed_2fa77a0aaba3367c4bc6a55c chars:10095-10400

### card_9804d39a26ac19a5f20b6ccc · Fusion Matters: Length-Aware Analysis of Positional-Encoding Fusion in Transformers

- 查新点：NP-3
- 主要贡献：本文将位置编码与token embedding的融合方式作为独立建模变量，开展跨序列长度的受控比较，并提出局部卷积门控融合；实验显示可学习门控在长文档分类中带来稳定收益。
- 相关性：0.82
- 置信度：0.98
- 来源：
  - Fusion Matters: Length-Aware Analysis of Positional-Encoding Fusion in Transformers：https://arxiv.org/pdf/2601.05807
    - 引文：Token embeddings and positional encodings are concatenated and projected back to the model dimension:
    - 位置：artifact parsed_db092a273475916ef9fd68ac chars:10670-10771
  - Fusion Matters: Length-Aware Analysis of Positional-Encoding Fusion in Transformers：https://arxiv.org/pdf/2601.05807
    - 引文：Where [E;P] denotes concatenation along the feature dimension. This operator allows the model to learn a linear combination of content and positional features.
    - 位置：artifact parsed_db092a273475916ef9fd68ac chars:10861-11020
  - Fusion Matters: Length-Aware Analysis of Positional-Encoding Fusion in Transformers：https://arxiv.org/pdf/2601.05807
    - 引文：We provide the first controlled, cross-dataset study isolating positional-encoding fusion as a modeling variable in Transformers.
    - 位置：artifact parsed_db092a273475916ef9fd68ac chars:6488-6617
  - Fusion Matters: Length-Aware Analysis of Positional-Encoding Fusion in Transformers：https://arxiv.org/pdf/2601.05807
    - 引文：We show that learnable fusion mechanisms yield consistent improvements on long-sequence classification, while offering little benefit on short or medium-length texts.
    - 位置：artifact parsed_db092a273475916ef9fd68ac chars:6626-6792
  - Fusion Matters: Length-Aware Analysis of Positional-Encoding Fusion in Transformers：https://arxiv.org/pdf/2601.05807
    - 引文：We introduce and evaluate a lightweight convolutional gating mechanism that injects local inductive bias at the fusion level without modifying attention.
    - 位置：artifact parsed_db092a273475916ef9fd68ac chars:6801-6954

### card_b2a148dcd3da5af5a210c475 · MDLMPE: Distribution Aware Positional Encoding for Masked Diffusion Language Models

- 查新点：NP-3
- 主要贡献：提出 MDLMPE，为掩码扩散语言模型编码随去噪变化的已揭示/掩码位置分布：以可用性状态构造高斯加权、余弦基投影特征，并分别用于增强 token 表示和调整 RoPE 旋转关系；实验报告其相较常规位置编码的改进。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - MDLMPE: Distribution Aware Positional Encoding for Masked Diffusion Language Models：https://arxiv.org/pdf/2608.03769
    - 引文：Once this topology has been encoded, it must enter the model at the granularity required by each path. Let  \bm{u}_{i}=(u_{i,1},\ldots,u_{i,F})  and  \bm{d}_{i}=(d_{i,1},\ldots,d_{i,F})  denote the token-centered availability numerator and its all-valid reference. Token embeddings use  \bm{z}_{i}=\bm{W}_{p}\bm{u}_{i}+\bm{b}_{p}  and  \widetilde{\bm{e}}_{i}=\bm{e}_{i}+\gamma\bm{z}_{i} , with  \gamma\leq 0.10  initialized to  0.01 . For the pair branch, define  \bm{A}_{i}\equiv\bm{u}_{i}  and  \bm{D}_{i}\equiv\bm{d}_{i} . The symmetric pair feature is
    - 位置：artifact parsed_9d11df7296064285e625607c chars:14212-14767
  - MDLMPE: Distribution Aware Positional Encoding for Masked Diffusion Language Models：https://arxiv.org/pdf/2608.03769
    - 引文：We introduce MDLMPE, a positional encoding for MDLMs that explicitly models the evolving position-distribution structure induced by the revealed/masked token configuration.
    - 位置：artifact parsed_9d11df7296064285e625607c chars:7542-7714

### card_20623f90b8f9169d97fe7474 · Learning to Rotate: Temporal and Semantic Rotary Encoding for Sequential Modeling

- 查新点：NP-3
- 主要贡献：提出 SIREN-RoPE，通过双分支正弦表示网络将连续时间戳、周期性时间模式和类别元数据等异质信号引入 RoPE 的旋转维度，并在生产级新闻推荐数据上验证其效果。
- 相关性：0.58
- 置信度：0.94
- 来源：
  - Learning to Rotate: Temporal and Semantic Rotary Encoding for Sequential Modeling：https://arxiv.org/pdf/2604.24717
    - 引文：of freedom in attention. In this framing, the token embedding encodes the semantic (real) component of a representation -- what a token means -- while the rotation encodes its dynamic (imaginary) component -- how it relates to every other token across time, position, and context. We introduce SIREN-RoPE, a concrete instantiation of this idea, which populates the rotation dimension with heterogeneous signals -- continuous timestamps, cyclical temporal patterns, and categorical metadata -- via a dual-branch Sinusoidal Representation Network (SIREN). As a proof of concept, we evaluate on a production-scale news feed dataset from a major social network using a generative recommender as the ranking model, demonstrating that activating this hidden dimension yields consistent improvements across
    - 位置：artifact abs_c7185cd46a4a8e3aa0bbeca1 chars:800-1599
  - Learning to Rotate: Temporal and Semantic Rotary Encoding for Sequential Modeling：https://arxiv.org/pdf/2604.24717
    - 引文：Every Transformer architecture dedicates enormous capacity to learning rich representations in semantic embedding space -- yet the rotation manifold acted upon by Rotary Positional Embeddings (RoPE) has been treated as a fixed, hand-crafted structure, populated only by discrete ordinal indices. We argue that this rotation space is a largely overlooked second dimension of expressivity in the attention mechanism, one whose systematic exploration may open a new door for attention-based architectures. The analogy to complex numbers is instructive: just as introducing the imaginary axis -- orthogonal to and independent of the real line -- unlocked new algebraic structure once believed impossible, treating the rotation manifold as a learnable, signal-conditioned space opens an orthogonal degree
    - 位置：artifact abs_c7185cd46a4a8e3aa0bbeca1 chars:0-799

### card_2aee78e7d0f78e05a7d2cd85 · Energy-Gated Attention and Wavelet Positional Encoding: Complementary Inductive Biases for Transformer Attention

- 查新点：NP-3
- 主要贡献：提出能量门控注意力（EGA）与Morlet位置编码（MoPE）两种互补归纳偏置：EGA依据学习到的能量估计门控值聚合，MoPE以学习的高斯窗小波编码位置；摘要报告二者组合在TinyShakespeare上的效果优于各自单独使用。
- 相关性：0.58
- 置信度：0.97
- 来源：
  - Energy-Gated Attention and Wavelet Positional Encoding: Complementary Inductive Biases for Transformer Attention：https://arxiv.org/pdf/2605.26355
    - 引文：Standard transformer attention computes pairwise token similarity but treats all tokens as equally salient and all positions as equally local, regardless of the informational structure of the input. We identify two complementary inductive biases that standard attention lacks: energy salience (which tokens concentrate informational energy, learned end-to-end without explicit frequency decomposition) and scale-selective locality (how far positional influence extends at each frequency, implemented via Morlet wavelet encoding). We address both with two simple components. Energy-Gated Attention (EGA) gates value aggregation by a learned energy estimate of key token embeddings, computed via a single linear projection; it selects what to attend to. Morlet Positional Encoding (MoPE) replaces
    - 位置：artifact abs_bcf6931c7aa79d4dbbc307c9 chars:0-794
  - Energy-Gated Attention and Wavelet Positional Encoding: Complementary Inductive Biases for Transformer Attention：https://arxiv.org/pdf/2605.26355
    - 引文：fixed sinusoidal encodings with learned Gaussian-windowed wavelets that adapt the joint position-frequency localization to the corpus; it specifies where attention operates at each scale. On TinyShakespeare, EGA alone achieves +0.092 validation loss improvement over standard attention (+0.103 over Phase 1-3 baseline); MoPE alone is -0.032 (below baseline as a standalone encoding); but their combination achieves +0.119 -- more than the sum of parts. This superadditivity, observed across two independent training runs, is the central empirical finding: salience and locality are complementary inductive biases, each addressing a gap the other cannot fill alone. Ablations confirm that structured spectral priors (Morlet wavelet gates, scale-initialized heads, fixed sinusoidal PE) consistently
    - 位置：artifact abs_bcf6931c7aa79d4dbbc307c9 chars:795-1591

### card_e8aea0b35b03f85afa5ed941 · Position Matters: Feature Inversion Attacks in ViT Split Inference with Token Reduction and Shuffling

- 查新点：NP-3
- 主要贡献：提出针对视觉Transformer分割推理的特征反演攻击SARA，可预测token位置、恢复空间布局、补全缺失嵌入并重建输入图像；同时提出移除位置嵌入并通过知识蒸馏调整边缘侧Transformer的防御方法。
- 相关性：0.35
- 置信度：0.98
- 来源：
  - Position Matters: Feature Inversion Attacks in ViT Split Inference with Token Reduction and Shuffling：https://arxiv.org/pdf/2609.01232
    - 引文：Vision Transformers (ViTs) are increasingly used in split-inference systems, where edge devices transmit intermediate token representations to a remote cloud. In this setting, token reduction lowers computation and communication costs, while token shuffling disrupts the spatial organization of the transmitted tokens, potentially limiting information leakage. However, their privacy benefits remain unclear against feature inversion attacks, which attempt to reconstruct the input from the transmitted embeddings. In this work, we show that, despite disrupting the spatial structure required by conventional reconstruction attacks, transmitted token embeddings retain substantial positional information. Based on this observation, we introduce the Spatially Aligned Reconstruction Attack (SARA), a
    - 位置：artifact abs_756fe2496d84a60793e7c01e chars:0-798
  - Position Matters: Feature Inversion Attacks in ViT Split Inference with Token Reduction and Shuffling：https://arxiv.org/pdf/2609.01232
    - 引文：unified pipeline that predicts token positions, restores their spatial layout, reconstructs missing embeddings using a feature-space masked autoencoder, and recovers the input image. Our results demonstrate that token shuffling provides only apparent privacy, as SARA largely reconstructs the original token organization. Token reduction offers stronger protection, but significant leakage persists when the retained tokens preserve sufficient semantic and positional information. Finally, we introduce a lightweight edge-side defense that removes positional embeddings and progressively adapts the edge-side transformer blocks through knowledge distillation. It substantially reduces attack performance against SARA, while preserving downstream task accuracy and requiring no changes to the
    - 位置：artifact abs_756fe2496d84a60793e7c01e chars:799-1590

### card_6066bc8b535f4a5812838dbd · SpecFormer: Mitigating Embedding and Attention Collapse via Spectral-Aware Transformer for Recommendation

- 查新点：NP-3
- 主要贡献：提出 SpecFormer，通过可学习谱软化模块、谱软化注意力机制和谱残差位置编码，缓解推荐场景中的嵌入与注意力坍塌。
- 相关性：0.42
- 置信度：0.98
- 来源：
  - SpecFormer: Mitigating Embedding and Attention Collapse via Spectral-Aware Transformer for Recommendation：https://arxiv.org/pdf/2607.24025
    - 引文：increased depth. To address these issues, we propose SpecFormer, a novel Spectral-Aware Transformer designed for mitigating embedding and attention collapse in recommendation. Specifically, SpecFormer introduces 1) a Learnable Spectral Softening module to dynamically smooth the singular values distribution of the input token embeddings; 2) a Spectrum-softened Attention mechanism to model feature interaction under a more uniform spectral distribution space; 3) a Spectral Residual Position Encoding via Taylor expansion of singular values, explicitly providing a spectral inductive bias for feature interactions. Extensive experiments on one industrial and two public datasets demonstrate that SpecFormer significantly outperforms state-of-the-art baselines. Notably, SpecFormer has been
    - 位置：artifact abs_f9af95cfb275269756f5609b chars:798-1588

### card_d7bb9cfc580c6b6fa88312ce · One Image, No Tokens: A Controlled Study of Glyph-Based Chinese Language Modeling

- 查新点：NP-3
- 主要贡献：该文通过受控比较研究中文语言建模的输入表示：以单幅字符序列栅格图像和视觉编码器替代基于索引的离散token表示，并在共享解码器等条件下比较两种输入模态的表现。
- 相关性：0.22
- 置信度：0.99
- 来源：
  - One Image, No Tokens: A Controlled Study of Glyph-Based Chinese Language Modeling：https://arxiv.org/pdf/2607.03994
    - 引文：Modern language models generally represent text as sequences of discrete token embeddings, an assumption deeply rooted in current practice but rarely questioned. We challenge this representation, especially for Chinese, by replacing index-based token embeddings entirely with a single rasterized image of the character sequence, processed by a vision encoder composed of a shared ResNet and a shallow Vision Transformer. To isolate the role of input representation, we construct a dual-branch controlled framework in which both a Vision-based model and an index-based baseline share an identical decoder backbone, training objective, optimizer, and data curriculum. Any performance difference is therefore attributable to the input modality only. Across all tested decoder backbones, the
    - 位置：artifact abs_b713c07b104a71edbd1418ff chars:0-787
  - One Image, No Tokens: A Controlled Study of Glyph-Based Chinese Language Modeling：https://arxiv.org/pdf/2607.03994
    - 引文：Vision-based model consistently outperforms the baseline, reaching a peak accuracy of 0.429 versus 0.355 for the index-based baseline---a 21\% relative improvement---while converging in about half the number of training epochs. The advantage emerges especially within the first five epochs (under 21\% of total data) and persists under moderate character corruption: the corrupted Vision model matches the \emph{clean} index-based baseline. Ablation studies reveal that the advantage requires both spatially coherent input and a ViT encoder with 2D positional encodings. A cross-script comparison on English shows the advantage does not transfer directly to alphabetic writing systems, suggesting that the uniform visual density and radical structure of Chinese characters are enabling conditions.
    - 位置：artifact abs_b713c07b104a71edbd1418ff chars:788-1585
  - One Image, No Tokens: A Controlled Study of Glyph-Based Chinese Language Modeling：https://arxiv.org/pdf/2607.03994
    - 引文：These findings suggest that transformers are more modality-agnostic than commonly assumed, and that discrete tokenization is not a fundamental requirement for Chinese language modeling.
    - 位置：artifact abs_b713c07b104a71edbd1418ff chars:1586-1771

### card_2b185b16b9f86c1d433f6387 · SemShareKV: Efficient KVCache Sharing for Semantically Similar Prompts via Token-Level LSH Matching

- 查新点：NP-3
- 主要贡献：提出 SemShareKV，一种面向语义相似但词面不同提示的 KVCache 共享与压缩框架，通过基于 token embedding 的 LSH 模糊匹配及 RoPE 保留位置信息，选择性复用参考提示中的键值对，以减少冗余计算并加速推理。
- 相关性：0.38
- 置信度：0.97
- 来源：
  - SemShareKV: Efficient KVCache Sharing for Semantically Similar Prompts via Token-Level LSH Matching：https://arxiv.org/pdf/2509.24832
    - 引文：As large language models (LLMs) continue to scale, the memory footprint of key-value (KV) caches during inference has become a significant bottleneck. Existing approaches primarily focus on compressing KV caches within a single prompt or reusing shared prefixes or frequently ocurred text segments across prompts. However, such strategies are limited in scenarios where prompts are semantically similar but lexically different, which frequently occurs in tasks such as multi-document summarization and conversational agents. We propose \textit{SemShareKV}, a KV cache sharing and compression framework that accelerates LLM inference by reusing KVCache in semantically similar prompts. Instead of relying on exact token matches, SemShareKV applies fuzzy token matching using locality-sensitive
    - 位置：artifact abs_ee670cda3bdf93b33d3558a7 chars:0-792
  - SemShareKV: Efficient KVCache Sharing for Semantically Similar Prompts via Token-Level LSH Matching：https://arxiv.org/pdf/2509.24832
    - 引文：hashing (LSH) on token embeddings and incorporates Rotary Position Embedding (RoPE) to better preserve positional information. By selectively reusing relevant key-value pairs from a reference prompt's cache, SemShareKV reduces redundant computation while maintaining output quality. Experiments on diverse summarization datasets show up to 6.25$\times$ speedup and 42\% lower GPU memory usage with 5k tokens input, with negligible quality degradation. These results highlight the potential of semantic-aware cache sharing for efficient LLM inference.
    - 位置：artifact abs_ee670cda3bdf93b33d3558a7 chars:793-1343

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 4 | 有证据 |
| NP-2 | 5 | 有证据 |
| NP-3 | 9 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 5 |
| NP-2 | T-1 | partial | 8 |
| NP-3 | T-1 | completed | 1 |
| NP-3 | T-R2-SEMANTIC-1 | completed | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 22 | 22 | 40 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 20 |
| Validator 通过卡 | 18 |
| 最终 accepted 卡 | 18 |
| 拒绝记录 | 2 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_41050e5131630ca2b929ce0c | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors |
| card_68b8b64c4c9abd5977e7a2f4 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有留存判断对ETC、FreqFormer、视觉Transformer剪枝方法及长音频ASR中的局部—全局注意力均未确认目标所述的关键机制。材料分别涉及局部/全局注意力、摘要token、token处理或效率收益，但没有证据表明某一篇文献披露了按音乐结构相关小节选择全量token进行细粒度注意、对其他小节仅访问总结信息，并以该组合兼顾信息保留与降低计算成本。多篇文献分别涉及部分相近概念，不能据此推断完整组合已被披露；同时，摘要或局部材料未提及相关机制也不能证明其不存在。因此目前不足以裁定该查新点的新颖性。 | semantic_evidence | 0 | 5 |
| NP-2 | insufficient_evidence | — | 现有可用判断显示，Self-Similarity-Based and Novelty-based loss for music structure analysis 与 SSM-Net 均以片段相似度或自相似矩阵表征音乐结构，但材料未确认其专门以相似度统计探究重复结构。RPPNet涉及相似性感知分组及层级生成，然而现有判断同样不足以确认其采用所述统计流程；其交叉注意力访问结构记忆也不能证明注意力直接选择由相似度统计确定的相关小节。另一篇长序列生成文献仅能确认一般性注意力机制，不能补足该组合。没有一篇剩余文献的已有判断确认完整特征组合；但多项关键关系为 unknown，且相关材料为局部片段，不能据此认定这些文献未采用该机制或据此裁定新颖性。 | technical_error | 0 | 19 |
| NP-3 | insufficient_evidence | — | 现有剩余卡片未能核实目标输入层组合。关于逐小节插入总结token，相关判断均为 unknown；关于小节与节拍embedding，只有一篇文献支持小节级位置表示的一部分，未确认节拍embedding；关于拼接后线性映射，通用位置编码文献支持拼接投影这一形式，但未确认其位置特征包含小节和节拍信息。其他卡片主要基于摘要或局部材料，未提及目标机制不能视为已证实差异。现有证据也没有显示同一篇参考文献披露了三项特征的完整组合，因此不足以据此作出新颖性裁定。 | semantic_evidence | 0 | 14 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_b7c82405bb839c54e7ba858e | completed | usable | 已读材料包括ETC摘要及正文中关于global-local attention、层级摘要token和注意力复杂度的段落，可用于比较其局部注意力、全局辅助token传递信息及长输入计算成本。正文显示长输入token之间受固定半径限制，而全局token可不受限地与长输入交互；全局输入可包含一组token的摘要。材料未确认按音乐结构相关小节选择全部token进行细粒度注意，也未确认其他小节仅通过摘要token参与注意；ETC的局部窗口与全局辅助token机制不能直接等同于该小节级划分。 |
| card_7a90fe71f891728fde448c0d | completed | partially_usable | 已读摘要可用于有限比较：FreqFormer按频带采用不同注意力算子，并提及跨频带摘要token用于低成本残差交换及降低长序列计算与内存开销。但摘要未说明音乐结构相关小节的全部token注意机制，也未说明其他小节是否仅以总结token参与注意；其摘要token用途与目标特征的具体机制不能直接等同。 |
| card_694dd50a241ca1036e619a88 | completed | partially_usable | 已读摘要确认该文献讨论视觉Transformer的token剪枝，依据类别token注意力区分关注与非关注token，并通过合并相似非关注token、匹配同质关注token来降低计算量；摘要还报告了FLOPs与准确率的权衡。这些内容可用于有限比较其token处理及效率目标，但未说明音乐小节结构、对结构相关小节进行全token注意力、对其他小节仅使用总结token，或细粒度与粗粒度注意力的组合机制。 |
| card_34ca52651a4fd437a6b3b102 | completed | partially_usable | 已读摘要确认该文评估长音频端到端ASR架构，并提及一种结合局部注意力与全局token的自注意力模型；但摘要未说明其注意力如何按音乐结构相关小节划分，也未交代总结token机制及相应计算成本。因此材料可用于确认其研究范围和注意力相关背景，不能据此确认三个目标特征的具体机制。 |
| card_a64b3c9c9e834a65a3c37157 | completed | usable | 已读摘要及正文片段确认该文以音频时间片段的成对相似度构造自相似矩阵，并以标注片段标签生成监督矩阵；还披露了沿矩阵主对角线卷积以估计新颖度分数的机制。材料可用于比较音乐片段相似性与结构分析，但未确认其以相似度统计识别重复结构并选择相关小节供生成时细粒度注意力直接关注。 |
| card_604ae6f9cc6d41b4164aacd9 | completed | partially_usable | 已读摘要及正文片段确认，SSM-Net以余弦相似度计算音频片段嵌入之间的自相似矩阵，并依据标注分段的同标签关系构造真实矩阵，训练编码器使估计矩阵逼近真实矩阵；因此可用于比较相似度关系如何表征音乐结构。已读材料未确认其将相似度统计用于确定生成时的结构相关小节，也未披露细粒度注意力选择或覆盖小节的机制。 |
| card_2471089870c1486527847b15 | completed | partially_usable | 已读材料可用于有限比较：RPPNet明确以声学线索、听觉惯性和相似性感知进行可变长RPP分组，并说明相似性关联动机重复与变奏；其方法部分描述的是基于节奏权重的动态规划分段。已读内容未确认其使用相似度统计分析重复结构，也未见依据统计结果选取相关小节供细粒度注意力直接关注的机制。 |
| card_ed2fa3372a1b6ce228667d88 | completed | usable | 已读摘要及正文片段说明该文提出并采用 SMDIM，以结构化状态空间模型建模长程上下文，并在 MFA 模块中结合 Mamba、前馈层与自注意力进行全局建模和局部细节处理；还描述了扩散流程、模块结构及消融结果。这些材料可用于比较其长序列音乐生成架构和注意力机制，但未确认其使用相似度统计分析重复结构，也未说明据此识别结构相关小节并将其作为注意力对象；正文读取仍为部分内容。 |
| card_27559747ee833d948fbfd1bc | completed | usable | 已读材料包括摘要及方法部分，足以确认该文提出并用于节奏判别器的小节级相对位置编码：位置在每个小节起始处重置，采用可学习嵌入，并与传统正弦/余弦位置编码共同构成位置表示。材料未确认每小节后插入用于局部聚合的总结token，也未披露小节与节拍embedding联合表示，或将这些位置embedding与token embedding拼接后线性映射；已读方法描述不足以判断这些机制是否存在于其他未读部分。 |
| card_9804d39a26ac19a5f20b6ccc | completed | usable | 已读材料包括摘要、引言、相关工作及方法部分，足以有限比较该文对通用文本Transformer位置编码融合的处理：方法明确给出token embedding与正弦位置编码拼接后经线性投影，以及加法和门控融合方案。已读内容未确认小节总结token，也未披露小节与节拍embedding；其位置编码描述针对一般序列位置，不能据此推及音乐结构位置。 |
| card_b2a148dcd3da5af5a210c475 | completed | partially_usable | 已读材料包括该文摘要、引言、相关工作及方法等正文片段，足以确认其提出并采用了基于掩码/已揭示token可用性分布的位置特征：token级特征经线性映射后加到token embedding，另有注意力对特征用于调整RoPE相位。材料可用于比较位置特征注入方式；但未披露音乐小节/节拍表示或每小节总结token，且token级注入是相加而非拼接后投影。 |
| card_20623f90b8f9169d97fe7474 | completed | partially_usable | 已读材料包括该文摘要全文，足以有限比较其总体位置编码思路：文中将连续时间戳、周期性时间模式和类别元数据经双分支 SIREN 引入 RoPE 旋转维度，并区分 token embedding 的语义作用与旋转编码的动态关系作用。但摘要未说明音乐小节总结 token、小节与节拍 embedding 的联合构造，或与 token embedding 拼接后线性投影的输入层机制；这些特征仍无法据此确认。 |
| card_2aee78e7d0f78e05a7d2cd85 | completed | partially_usable | 已读材料为该文摘要，足以确认其提出能量门控注意力，并以学习的高斯窗小波替代固定正弦编码来处理位置与尺度选择性局部性；但摘要未说明音乐小节/节拍表示、逐小节总结token，或输入embedding的拼接与投影流程，因此这些具体机制仍无法由当前材料判断。 |
| card_e8aea0b35b03f85afa5ed941 | completed | partially_usable | 已读材料为该文摘要，确认其讨论视觉Transformer分割推理中的token位置保留、位置预测与空间布局恢复，并提及移除位置嵌入的防御；这些内容可用于有限比较其对位置特征的处理。摘要未说明按小节插入总结token、以小节和节拍embedding联合编码音乐位置，或将这些位置embedding与token embedding拼接后线性映射的输入构造细节，故不能据此确认这些机制是否存在于全文。 |
| card_6066bc8b535f4a5812838dbd | completed | partially_usable | 已读材料包括 SpecFormer 的摘要，确认该文献提出用于推荐场景的可学习谱软化、谱软化注意力及基于奇异值泰勒展开的谱残差位置编码；这些内容可用于有限比较其总体位置编码设计。摘要未说明音乐小节或节拍位置表示、每小节总结token、位置与token embedding的拼接及线性映射，因此不能据此确认这些具体输入机制，也不能推断整篇文献未披露。 |
| card_d7bb9cfc580c6b6fa88312ce | completed | partially_usable | 已读材料为该文摘要，足以确认其研究以字符序列栅格图像替代索引式token embedding，并使用视觉编码器及二维位置编码；可用于有限比较其输入模态与位置编码概况。摘要未说明小节总结token、小节与节拍embedding，或将这些位置embedding与token embedding拼接后线性映射的机制，因此这些特征无法据此判断。 |
| card_2b185b16b9f86c1d433f6387 | completed | partially_usable | 已读材料为 SemShareKV 的摘要，确认其使用 token embedding 上的 LSH 模糊匹配，并结合 RoPE 保留位置信息，以选择性复用参考提示的 KV cache。该摘要可用于比较其 token 匹配与位置处理的概述，但未说明小节总结 token、小节与节拍 embedding 的联合表示，或位置与 token embedding 拼接后线性映射的输入构造细节；这些机制在当前已读材料中仍无法确认。 |

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | complete | passed | — |
| NP-2 | complete | passed | — |
| NP-3 | complete | passed | — |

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
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| provider.request | NP-1；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| harness.finalize | NP-2；T-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | NP-2；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | NP-3；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| reviewer.model | NP-2；— | model.transport | Reviewer execution incomplete | incomplete | restore_checkpoint |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | NP-3；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-1 | review.missing_features | stop | not_requested | — | An explicit execution budget denial prevents automatic continuation. |
| 1 | NP-2 | review.missing_features | stop | not_requested | — | An explicit execution budget denial prevents automatic continuation. |
| 1 | NP-3 | review.missing_features | research_gap | planned | T-R2-SEMANTIC-1 | Reviewer 已明确指出，现有证据对目标输入层机制存在语义缺口：相关卡片仅部分涉及小节相关位置表示，无法确认每小节总结token、小节与节拍embedding的联合表示，以及位置embedding与token embedding拼接后线性映射等特征。应围绕这些未确认特征补充核查参考文献对输入表示和token构造的披露，避免把材料未提及误判为技术差异；这与既有任务侧重检索相关音乐生成文献不同，当前任务聚焦于对已识别相关工作的具体方法披露进行特征级补证。 |
| 2 | NP-1 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-3 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 比较证据不足，尚不能作出新颖性判断

提出结合细粒度与粗粒度注意力的FC-Attention：对结构相关小节直接计算其全部token的细粒度注意力，对其他小节仅关注其总结token，以兼顾音乐结构信息与上下文信息并降低长序列注意力计算成本。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有留存判断对ETC、FreqFormer、视觉Transformer剪枝方法及长音频ASR中的局部—全局注意力均未确认目标所述的关键机制。材料分别涉及局部/全局注意力、摘要token、token处理或效率收益，但没有证据表明某一篇文献披露了按音乐结构相关小节选择全量token进行细粒度注意、对其他小节仅访问总结信息，并以该组合兼顾信息保留与降低计算成本。多篇文献分别涉及部分相近概念，不能据此推断完整组合已被披露；同时，摘要或局部材料未提及相关机制也不能证明其不存在。因此目前不足以裁定该查新点的新颖性。  
**置信度：** 0.94  
**报告摘要：** 已有研究提出多种面向长序列的注意力或信息压缩方案。ETC以固定局部半径限制长输入token之间的注意，并借助可全局交互的辅助token传递信息；FreqFormer按频带采用不同注意力算子及跨频带摘要信息交换；视觉Transformer剪枝方法则通过token筛选、合并降低计算量，长音频ASR研究也涉及局部注意力与全局token。它们与本查新点在异构注意力、摘要信息利用或效率目标上有相近之处，但现有材料未能确认其中任何一篇披露了按音乐结构相关小节对全部token进行细粒度注意、对其他小节仅访问总结信息的完整组合。因此，相关文献可作有限技术参照，现有证据尚不足以裁定该点的新颖性。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_a9a4baa3dff9bff4db50db4f：已读材料包括ETC摘要及正文中关于global-local attention、层级摘要token和注意力复杂度的段落，可用于比较其局部注意力、全局辅助token传递信息及长输入计算成本。正文显示长输入token之间受固定半径限制，而全局token可不受限地与长输入交互；全局输入可包含一组token的摘要。材料未确认按音乐结构相关小节选择全部token进行细粒度注意，也未确认其他小节仅通过摘要token参与注意；ETC的局部窗口与全局辅助token机制不能直接等同于该小节级划分。
F1：正文确认ETC的长输入token仅在固定半径内相互注意，并可通过全局token间接传递信息；但未说明按音乐结构相关小节让token直接关注该小节全部token，故该特征无法确认。
F2：正文确认全局输入可包含代表一组token的summary tokens，且长输入token可与全局token交互；但未确认其他小节的token仅关注其摘要、而不逐一关注其中token，故无法判断是否满足该特征。
F3：正文说明ETC以局部半径限制长输入token间注意力，并给出注意力复杂度及特定条件下随长输入长度线性增长的结论；但其机制是局部窗口与全局token交互，未确认由所述细、粗粒度组合同时保留相应信息并降低成本，故该组合特征无法判断。 (cards: card_b7c82405bb839c54e7ba858e)
  - wrk_cd1e6cebfa94d9ba1efcea55：已读摘要可用于有限比较：FreqFormer按频带采用不同注意力算子，并提及跨频带摘要token用于低成本残差交换及降低长序列计算与内存开销。但摘要未说明音乐结构相关小节的全部token注意机制，也未说明其他小节是否仅以总结token参与注意；其摘要token用途与目标特征的具体机制不能直接等同。
F1：摘要说明其按频带对压缩低频内容使用稠密全局注意力，但没有说明注意力是否覆盖音乐结构相关小节的全部token；该特征的关键对象与覆盖条件无法确认。
F2：摘要提到跨频带摘要token用于低成本残差交换，但未说明token仅关注其他小节的总结信息，也未说明其是否替代对这些小节逐个token的注意，因此无法确认该机制。
F3：摘要确认该文采用异构注意力，并报告相对稠密注意力降低估算计算量和KV内存流量；但未确认这种收益来自结构相关小节细粒度注意与其他小节摘要注意的组合，也未确认相应信息保留条件。 (cards: card_7a90fe71f891728fde448c0d)
  - wrk_1d226f3de697a1fc11238ac0：已读摘要确认该文献讨论视觉Transformer的token剪枝，依据类别token注意力区分关注与非关注token，并通过合并相似非关注token、匹配同质关注token来降低计算量；摘要还报告了FLOPs与准确率的权衡。这些内容可用于有限比较其token处理及效率目标，但未说明音乐小节结构、对结构相关小节进行全token注意力、对其他小节仅使用总结token，或细粒度与粗粒度注意力的组合机制。
F1：摘要说明该文献按类别token注意力区分关注与非关注token，并保留有判别力的局部token；但未说明这些token对应音乐结构相关小节，也未确认对该类小节全部token进行直接注意力计算，故不足以判断该特征。
F2：摘要描述合并相似的非关注token以进行剪枝，但未说明以小节总结token代表其他小节，也未确认token仅关注总结信息而非逐一关注其中token，故不足以判断该特征。
F3：摘要确认该文献通过token解耦与合并降低计算量，并报告FLOPs下降；但未披露细粒度与粗粒度注意力的组合，也未确认其保留结构相关信息及其他上下文信息的机制，故不足以判断该特征。 (cards: card_694dd50a241ca1036e619a88)
  - wrk_b092087b380f1fd2f334f5e2：已读摘要确认该文评估长音频端到端ASR架构，并提及一种结合局部注意力与全局token的自注意力模型；但摘要未说明其注意力如何按音乐结构相关小节划分，也未交代总结token机制及相应计算成本。因此材料可用于确认其研究范围和注意力相关背景，不能据此确认三个目标特征的具体机制。
F1：摘要仅提及局部注意力和全局token模型，未说明token是否直接关注音乐结构相关小节的全部token，也未给出相应结构条件，故无法确认该机制。
F2：摘要提到全局token，但未说明其是否作为其他小节的总结信息，也未说明token仅关注这些总结而非逐一关注其他token，故不足以判断。
F3：摘要报告了长音频ASR模型的评估及局部注意力与全局token模型，但未说明细、粗粒度注意力的组合、信息保留方式或该组合带来的计算成本变化，故无法确认该特征。 (cards: card_34ca52651a4fd437a6b3b102)

**原文核验证据：**
  - rev_ev_654dd3101b80b2db0cb60a5b · wrk_a9a4baa3dff9bff4db50db4f · parsed_2d4e471627cdd4a78432a153 [0, 8000): 
ETC: Encoding Long and Structured Inputs in Transformers



Joshua Ainslie

Affiliation: Zachary Fisher, Philip Pham, Anirudh Ravula, Sumit Sanghai, Qifan Wang, Li Yang

  
Santiago Ontañón

Affiliation: Google Research

  
Chris Alberti

Affiliation: {jainslie, santiontanon, chrisalberti, vcvicek,

  
Vaclav Cvicek

Affiliation: zachfisher, phillypham, braineater, sumitsanghai, wqfcr, lyliyang}@google.com



Abstract

    
Transformer models have advanced the state of the art in many Natural Language Processing (NLP) tasks. In this paper, we present a new Transformer architecture, Extended Transformer Construction (ETC), that addresses two key challenges of standard Transformer architectures, namely scaling input length and encoding structured inputs. To scale attention to longer inputs, we introduce a novel global-local attention mechanism between global tokens and regular input tokens. We also show that combining global-local attention with relative position encodings and a Contrastive Predictive Coding (CPC) pre-training objective allows ETC to encode structured inputs. We achieve state-of-the-art results on four natural language datasets requiring long and/or structured inputs.

  









1 Introduction



Models based on Transformers Vaswani et al. (2017), such as BERT Devlin et al. (2018), or other variants Yang et al. (2019); Lan et al. (2019); Raffel et al. (2019) have yielded state-of-the-art results in many NLP tasks such as language modeling Child et al. (2019); Sukhbaatar et al. (2019); Rae et al. (2019); Kitaev et al. (2020), question answering Lan et al. (2019); Beltagy et al. (2020), and summarization Zhang et al. (2019).
We present the Extended Transformer Construction (ETC) architecture11
            1
            
            
            
          Source code and pre-trained checkpoints for ETC can be found at http://goo.gle/research-etc-model, targeting two limitations of the original models: (1) scaling input length, (2) encoding structured inputs.




The computational and memory complexity of attention in the original Transformer scales quadratically with the input length, typically limiting input length to around 512 tokens. While 512 might be enough for some tasks (e.g., co-reference resolution seems to benefit from even smaller input lengths Joshi et al. (2019)), this is problematic in others. Consider question answering (QA) tasks that require reasoning across multiple documents (e.g., the HotpotQA dataset Yang et al. (2018)) all of which must simultaneously fit in the model input. Other examples are summarization, or QA on long documents. Many approaches have been proposed to address this, like hierarchical processing Zhang et al. (2019), sparse attention Child et al. (2019), and segment-level recurrence Dai et al. (2019).




A second limitation is that few models focus on structured inputs, by which we refer to any underlying graph or hierarchical structure among the input tokens. Although ETC can encode more general graph structure, in this work we focus on representing hierarchical structure in NLP tasks, not usually modeled by Transformer models. For example, text is organized into sentences and paragraphs, and while these have a sequential order, different input documents might not hold any order between them (e.g., the HotpotQA dataset). Additionally, web text contains markup and is laid out using a DOM tree, giving additional structure. We show ETC can represent these and other types of structure, like linking different entity mentions.




To address these challenges, we present a novel attention mechanism called global-local attention, which divides the input into two sequences (which we call the global input and the long input). This mechanism introduces local sparsity to reduce the quadratic scaling of the attention mechanism. When this is coupled with relative position encodings Shaw et al. (2018), it allows for handling structured inputs in a natural way.
Additionally, unlike previous Transformer extensions, ETC can be initialized from existing pre-trained standard BERT models (which together with a GPU/TPU-friendly implementation, allows for efficient model training)22
            2
            
            
            
          An exception to this is Longformer Beltagy et al. (2020), a new model developed concurrently to ETC, which also allows initialization from BERT/RoBERTa.. Our results show that initializing from RoBERTa Liu et al. (2019) significantly improves performance. Finally, we show that by adding a pre-training Contrastive Predictive Coding (CPC) task Oord et al. (2018), performance improves even further for tasks where structure is important, as CPC plays the role of a masked language model (MLM) task, but at a sentence level of granularity.




We report experiments on four datasets: Natural Questions (NQ) Kwiatkowski et al. (2019), HotpotQA Yang et al. (2018), WikiHop Welbl et al. (2018), and OpenKP (part of MS MARCO) Xiong et al. (2019), which have long and/or structured inputs. We set a new state of the art in all of them.




Moreover, although in this paper we strictly focus on ETC, in a related model called BigBird Zaheer et al. (2020), we experimented with an alternative set of ideas to handle long inputs and its extensions to a decoder for text generation. The focus of BigBird is on the idea of adding random sparse attention patterns to global-local attention, and on showing under which conditions models like BigBird/ETC are universal approximators of sequence functions and are Turing complete. While the key ideas and techniques required to achieve the state-of-the-art results mentioned above for QA tasks are the focus of this paper, the reader is referred to the BigBird work for a joint evaluation of ETC (referred to as BigBird-ETC in that work) and the idea of random sparse attention patterns.






2 Background


 Refer to caption 
Figure 1: An illustration of mechanisms to scale attention to long inputs, including our proposed model, ETC.


Many variants of the original Transformer model Vaswani et al. (2017) have been proposed for scaling up training (Liu et al., 2019, RoBERTa,), the internal representation (Lan et al., 2019, ALBERT,), or both (Raffel et al., 2019, T5,), outperforming BERT Devlin et al. (2018) in tasks such as GLUE Wang et al. (2018), SQuAD Rajpurkar et al. (2016) or RACE Lai et al. (2017). However, these models typically limit inputs to  n=512  tokens due to the  O(n^{2})  cost of attention. We classify prior approaches to scale up attention into four categories: sparse attention, recurrence, hierarchical mechanisms, and compressed attention.




Sparse Attention involves limiting each token to attend to a subset of the other tokens. For example, the Sparse Transformer Child et al. (2019) used predefined attention patterns for both text and image generation. They showed that attending only to previous pixels in the same row or column was enough to generate high quality images, while keeping attention cost at  O(n\sqrt{n}) . In the Adaptive Attention Span Transformer Sukhbaatar et al. (2019) each attention head is associated with a decaying learnable masking function, which limits the number of tokens it can attend to. They show that lower layers learn to use short attention spans, and only in higher layers are attention spans longer. Sparse attention has also been used to increase the interpretability of attention heads by allowing attention to assign exactly zero weight to certain input tokens Correia et al. (2019). The Reformer Kitaev et al. (2020) model finds the nearest neighbors of the attention query (those input tokens that would result in the highest attention weights) using locality sensing hashing Andoni et al. (2015) and only uses those for attention. This reduces attention cost to  O(n\,\mathit{log}(n)) . The Routing Transformer Roy et al. (2020) learns dynamic sparse attention patterns using online  k -means, reducing complexity to  O(n^{1
  - rev_ev_be1d5b9e5f6421b2074e04fc · wrk_a9a4baa3dff9bff4db50db4f · parsed_2d4e471627cdd4a78432a153 [8000, 16000): .5}) . Finally, the most related approach to the work presented in this paper is Longformer Beltagy et al. (2020), developed concurrently to ETC, and which features a very similar global-local attention mechanism as ETC’s but does not directly encode graph or hierarchical structure (more detailed comparison in Section 3).




Recurrence incorporates elements of recurrent neural networks into Transformer models to lengthen their attention span. Transformer-XL Dai et al. (2019) takes this approach, dividing the input sequence into segments and then processing these segments one at a time. At each layer, the model attends to the layer immediately below for both the current and previous input segments. The effect is that layer  k  is influenced by the current segment and the  k-1  previous segments, as shown in the top-right of Figure 1.




In Hierarchical Mechanisms the input sequence is split into blocks that are ingested independently to produce summary embeddings that represent the whole block. Then, separate layers ingest the concatenation of these embeddings. For example, HIBERT Zhang et al. (2019) uses this idea at the sentence level for extractive summarization (illustrated in the bottom-left of Figure 1). Hierarchical attention in Transformers has also been applied to other NLP tasks such as neural machine translation Maruf et al. (2019). Moreover, notice that this idea of processing the input hierarchically is not specific to Transformer models, and it has been applied to recurrent neural network models both at the level of sentences Yang et al. (2016); Miculicich et al. (2018) and blocks Shen et al. (2018).




Compressed Attention takes the idea of hierarchical attention one step further by selectively compressing certain parts of the input. The BP-Transformer Ye et al. (2019) model builds a binary partitioning tree over the input, and only lets the model attend to the leaves (the raw tokens) for nearby tokens, and higher nodes in the tree (summaries of groups of tokens) as tokens grow more distant (see Figure 1, middle top). Other ideas include memory compressed attention Liu et al. (2018) where groups of  k  tokens are compressed via a convolution filter before they are attended to, and the Star Transformer Guo et al. (2019), where each token can attend only to its immediate left/right neighbors and to a separate special auxiliary token that represents a summary of the whole input (see Figure 1, left).
The Compressive Transformer Rae et al. (2019) integrates this idea into Transformer-XL by compressing tokens in the input that are far away. The model benefits from detailed attention to nearby tokens, while using summarized information for more distant tokens (see Figure 1, lower right).






3 Extended Transformer Construction



Our model follows the original Transformer architecture Vaswani et al. (2017), with key modifications to tackle long and structured inputs: relative position encoding, global-local attention, and a CPC pre-training task, explained below. In this paper, we consider only the encoder side of the Transformer, and leave the decoder for future work.




3.1 Relative Position Encoding



Inspired by the work of Shaw et al. (2018), ETC replaces absolute position encodings with relative position encodings, which provide information about the relative position of tokens in the input sequence with respect to one another. Given the input sequence  x=(x_{1},...,x_{n}) , we can see it as a labeled fully connected and directed graph, where  l_{ij}  is the label of the edge that connects  x_{i}  to  x_{j} . Given a maximum clipping distance  k , Shaw et al. define  2k+1  relative position labels:  l_{-k},...,l_{k} . The label of the edge between two input tokens depends only on their relative position  j-i . For input pairs with  j-i\geq k , label  l_{k}  is given, and with  j-i\leq-k ,  l_{-k}  is given. Each label then becomes a learnable vector  a_{l}^{K} , which modifies the attention mechanism (equations in the next section)33
              3
              
              
              
            In the work of Shaw et al., a second  a_{l}^{V}  vector was used, but their ablations showed it may not affect performance..




Figure 2: Sparsity diagram showing which attention queries (rows) can attend to which attention keys (columns) a) for standard Transformer attention with input size  n ; b) for global-local attention with input sizes  n_{g} ,  n_{l} , and radius  r ; c) how the l2l attention piece is reshaped into a much smaller attention matrix, limited by local radius.


Relative position encodings are independent of input length, so it is easy to adapt a model to greater input lengths than seen during pre-training. As other recent work Shaw et al. (2019), ETC’s attention mechanism uses relative position labels not just for relative positions in a sequence but also to express arbitrary pairwise token relations useful for structured inputs, as explained below.






3.2 Global-Local Attention



Global-local attention is a generalization of several of the models presented above. ETC receives two separate input sequences: the global input  x^{g}=(x^{g}_{1},...,x^{g}_{n_{g}})  and the long input  x^{l}=(x^{l}_{1},...,x^{l}_{n_{l}}) . Typically, the long input contains the input a standard Transformer would receive, while the global input contains a much smaller number of auxiliary tokens ( n_{g}\ll n_{l} ). Attention is then split into four separate pieces: global-to-global (g2g), global-to-long (g2l), long-to-global (l2g), and long-to-long (l2l).
Attention in the l2l piece (the most computationally expensive piece) is restricted to a fixed radius  r\ll n_{l} . To compensate for this limited attention span, the tokens in the global input have unrestricted attention, and thus long input tokens can transfer information to each other through global input tokens. Accordingly, g2g, g2l, and l2g pieces of attention are unrestricted.




This concept is illustrated in Figure 2, where each cell (row  i , column  j ) is shaded grey if token  x_{i}  can attend to token  x_{j} . As we can see, in a regular Transformer, attention is unrestricted (full  n\times n  attention). ETC, illustrated in Figure 2b, however, restricts the l2l piece to a local radius, significantly reducing computational and memory complexity for very long inputs. Conceptually, the l2l attention piece is reshaped into a  n_{l}\times(2r+1)  matrix as illustrated in Figure 2c.44
              4
              
              
              
            In practice, for GPU/TPU efficiency, a different reshaping occurs that yields identical outputs (see the appendices).




If  r=1  and  n_{g}=1 , we recover exactly the Star Transformer (Section 2). Similarly, placing all the tokens in the global input and setting  n_{l}=0  yields standard Transformer attention. Attention in ETC is  O(n_{g}(n_{g}+n_{l})+n_{l}(n_{g}+2r+1)) . If we assume  n_{g}=O(2r+1) , we see attention is linear in the size of the long input:  O(n_{g}^{2}+n_{g}n_{l}) .




To provide flexible attention and help with structured inputs, per-instance Boolean attention matrices  M^{g2g} ,  M^{g2l} ,  M^{l2g} , and  M^{l2l}  exist, with zeroes for those pairs of tokens that should not attend to one another.
Each g2g attention head works as follows. Given the global input  x^{g}=(x^{g}_{1},...,x^{g}_{n_{g}}) , which is a sequence of token representations  x^{g}_{i}\in\mathbb{R}^{d_{x}} , the output of attention is  z^{g}=(z^{g}_{1},...,z^{g}_{n_{g}}) , where each  z^{g}_{i}\in\mathbb{R}^{d_{z}}  is calculated as follows:




	
 z^{g}_{i}=\sum_{j=1}^{n_{g}}\alpha^{g2g}_{ij}x^{g}_{j}W^{V} 	
	





	
 \alpha^{g2g}_{ij}=\frac{\exp(e^{g2g}_{ij})}{\sum_{\ell=1}^{n}\exp(e^{g2g}_{i\ell})} 	
	





	
 e^{g2g}_{ij}=\frac{x^{g}_{i}W^{Q}(x^{g}_{j}W^{K}+a_{ij}^{K})^{T}}{\sqrt{d_{z}}}-(1-M^{g2g}_{ij})C 	
	


where:  M^{g2g}  is a binary attention mask,  W^{Q} ,  W^{K} , and  W^{V}  are learnable weight matrices, and 
  - rev_ev_19fcdc3314166f9e835554e1 · wrk_a9a4baa3dff9bff4db50db4f · parsed_2d4e471627cdd4a78432a153 [16000, 24000):  a_{ij}^{K}  are learnable vectors representing the relative position labels, and  C  is a large constant ( C=10000  in our experiments to follow the same convention as BERT). Attention for the other 3 pieces is analogous. We experiment with having separate  W^{K}  and  W^{V}  across all four attention pieces, or sharing them. And for  W^{Q} , we experiment with having one for g2g and g2l, and a separate one for l2g and l2l; or sharing them also. To recover BERT as a special case when  r  is large enough to remove sparsity, attention is actually only split into 2 pieces internally instead of 4, as g2g+g2l can be computed jointly (top half of Figure 2c), and l2g+l2l can also be computed jointly (bottom half of Figure 2c). A single softmax is used to jointly calculate  \alpha^{g2g}_{ij}  and  \alpha^{g2l}_{ij} , and another for  \alpha^{l2g}_{ij}  and  \alpha^{l2l}_{ij} .




Thus, the output of global-local attention is a sequence of length  n_{g}  and one of length  n_{l} . These sequences go through a layer normalization and feed forward layer in the same way as in the standard transformer.






3.3 Long Inputs and Global-Local Attention



Figure 3: Example attention patterns for handling (a) long inputs and (b) structured inputs. White background means attention is masked via  M , and the other colors indicate different relative position labels.


Let us illustrate how ETC can be used to encode long inputs. A general way to handle long inputs in ETC is to place the entire sequence of input tokens (e.g., word pieces) in the long input, and then assuming some sort of division into segments (e.g., sentences), place one auxiliary token in the global input per segment in the long input. We then use one relative position label to link the global segment tokens with the word piece tokens that belong to them, and a different label for those that do not. Moreover, as we will show in the experiments below, we have seen that using the  M^{g2l}  attention masks to perform hard masking in one direction (g2l) can bring performance gains in some datasets. This last asymmetric hard-masking is illustrated in Figure 3a, where we used different colors to indicate different relative position labels. In this way, although tokens in the long input can only attend to the local neighborhood defined by the radius  k , they can indirectly attend to all other tokens in the input sequence via the global tokens.






3.4 Structured Inputs



A standard Transformer resembles a graph neural network Scarselli et al. (2008) over a fully connected graph  g ; see Ye et al. (2019). Thanks to the combination of global-local attention and relative position labels, ETC exploits this relation to encode structured inputs.
Given the input  x=(x_{1},...,x_{n}) , we use the term structure to refer to the relations that exist between the tokens in  x . When  x  is a plain ordered sequence, the only relation is the sequential order of tokens, which is the only structure captured by BERT (encoded by absolute position encodings, used to modify attention). We define structured inputs as those that have additional relations between the tokens beyond sequential order. In principle, we could think of inputs with arbitrary graph structure (such as chemical molecule graphs), but here we focus on structure in NLP tasks.




ETC is particularly well suited to capture hierarchical structure thanks to three mechanisms. First, as originally conceived, the vocabulary of relative position labels is used to represent token relative positions. However, seeing a Transformer as a graph neural network over a graph  g  (with one vertex per token in  x , and edges representing their relations), we can expand this vocabulary to label some edges with labels for relations such as is-a, part-of, or others. Second, the division between long and global input induces a natural structure where the global input contains summary tokens of sets of tokens in  x  (a 2-level hierarchy). However, we can also have tokens summarizing sets of summary tokens (constructing a 3-level hierarchy, or beyond). Third, if some pairs of tokens should not have an edge between them, this can be captured with the  M^{g2g} ,  M^{g2l} ,  M^{l2g} ,  M^{l2l}  masks. An illustration of all these concepts is shown in Figure 3b, which uses masking and relative position labels to represent a context-sentence-token hierarchy that includes within-context order of sentences but no order between contexts.
Another example would be social community graphs structure, where we could partition the graph into components, use  M^{l2l}  to constrain attention to within components, and add per-component global tokens, linked to allow information to propagate from one component to another in a hierarchical way.






3.5 Pre-training Tasks



We use two pre-training tasks: (1) a masked language model (MLM) task with whole word masking (if one word piece token is masked, then all other tokens of the same word are masked); and (2) instead of using BERT’s next sentence prediction (NSP), we adapt Contrastive Predictive Coding (CPC) Oord et al. (2018) for ETC.




The goal of CPC is to predict subsequent inputs in latent space, i.e., to predict internal hidden representations of blocks of tokens. We adapted this idea in ETC by using global input sentence summary tokens. Given an input sequence containing  n  sentences, we mask all the tokens corresponding to a subset of sentences (but leave the sentence summary tokens in the global input). We then train the model to minimize the difference between the hidden representation of the global sentence summary tokens for the masked sentences with respect to that of a global summary token that can see the unmasked sentence and nothing else. We use a Noise Contrastive Estimation (NCE) loss as in the work of Oord et al. (2018) (details in the appendices).




Having described ETC, we can now compare it with Longformer Beltagy et al. (2020), which uses a similar attention mechanism, except Longformer has a single input sequence with some tokens marked as global (the only ones that use full attention). The key differences are that (1) ETC’s combination of global-local attention with relative position encodings and flexible masking enables it to encode structured inputs in a similar way as graph neural networks do; (2) global tokens in Longformer are never pre-trained with anything like our CPC loss, and thus their use must be learned during fine-tuning.






3.6 Lifting Weights from Existing Models



ETC and BERT share enough similarities that BERT parameters are useful to perform a warm start. The parameters are compatible because the global-local attention mechanism includes BERT as a special case if the input is small enough or the local radius is large enough to eliminate sparsity.
Moreover, when lifting weights from BERT into an ETC model with separate  W^{Q} ,  W^{K} , and  W^{V}  projection matrices, BERT’s parameters are just copied over to the different matrices of ETC.




Although pre-training is still required to adapt the weights to use global tokens and relative position encodings, we show that initializing from RoBERTa results in significant performance improvements compared to pre-training from scratch. Specifically, we initialized from the RoBERTa checkpoints reported in the work of Rothe et al. Rothe et al. (2020).








4 Empirical Evaluation



This section focuses on evaluating our two main contributions: (1) long inputs, and (2) structure in text inputs, as well as initialization from existing BERT models.
We chose four datasets (Table 1) with long inputs or interesting input structure.




NQ Kwiatkowski et al. (2019): in Google’s Natural Questions (NQ) dataset the input consists of a question and a full Wikipedia article. The task is to identify both a short answer (a few words from the article) and a long answer (e.g., a whole paragraph), if they exist within the article (and otherwise, return null a
  - rev_ev_5c408a1b7d612695c97215d8 · wrk_1d226f3de697a1fc11238ac0 · abs_2e94167eb43762252612d0d5 [0, 1258): Vision transformers have achieved significant improvements on various vision tasks but their quadratic interactions between tokens significantly reduce computational efficiency. Many pruning methods have been proposed to remove redundant tokens for efficient vision transformers recently. However, existing studies mainly focus on the token importance to preserve local attentive tokens but completely ignore the global token diversity. In this paper, we emphasize the cruciality of diverse global semantics and propose an efficient token decoupling and merging method that can jointly consider the token importance and diversity for token pruning. According to the class token attention, we decouple the attentive and inattentive tokens. In addition to preserving the most discriminative local tokens, we merge similar inattentive tokens and match homogeneous attentive tokens to maximize the token diversity. Despite its simplicity, our method obtains a promising trade-off between model complexity and classification accuracy. On DeiT-S, our method reduces the FLOPs by 35% with only a 0.2% accuracy drop. Notably, benefiting from maintaining the token diversity, our method can even improve the accuracy of DeiT-T by 0.1% after reducing its FLOPs by 40%.
  - rev_ev_133231ca3f94ea3098690304 · wrk_b092087b380f1fd2f334f5e2 · abs_1616bb168aeeba228cbb982f [0, 817): This paper presents an overview and evaluation of some of the end-to-end ASR models on long-form audios. We study three categories of Automatic Speech Recognition(ASR) models based on their core architecture: (1) convolutional, (2) convolutional with squeeze-and-excitation and (3) convolutional models with attention. We selected one ASR model from each category and evaluated Word Error Rate, maximum audio length and real-time factor for each model on a variety of long audio benchmarks: Earnings-21 and 22, CORAAL, and TED-LIUM3. The model from the category of self-attention with local attention and global token has the best accuracy comparing to other architectures. We also compared models with CTC and RNNT decoders and showed that CTC-based models are more robust and efficient than RNNT on long form audio.

### NP-2 · 文献比较评审发生技术错误，尚不能作出新颖性判断

提出基于相似度统计分析音乐重复结构并确定结构相关小节，使细粒度注意力能够选择性覆盖与当前生成位置结构相关的小节。

**Reviewer 裁定：** 文献比较评审发生技术错误，尚不能作出新颖性判断  
**裁定理由：** 现有可用判断显示，Self-Similarity-Based and Novelty-based loss for music structure analysis 与 SSM-Net 均以片段相似度或自相似矩阵表征音乐结构，但材料未确认其专门以相似度统计探究重复结构。RPPNet涉及相似性感知分组及层级生成，然而现有判断同样不足以确认其采用所述统计流程；其交叉注意力访问结构记忆也不能证明注意力直接选择由相似度统计确定的相关小节。另一篇长序列生成文献仅能确认一般性注意力机制，不能补足该组合。没有一篇剩余文献的已有判断确认完整特征组合；但多项关键关系为 unknown，且相关材料为局部片段，不能据此认定这些文献未采用该机制或据此裁定新颖性。  
**置信度：** 0.94  
**报告摘要：** Self-Similarity-Based and Novelty-based loss for music structure analysis 与 SSM-Net 均利用音乐片段相似度或自相似矩阵表征结构，但其已核实内容主要涉及结构分析、特征学习或边界检测。RPPNet以声学线索、听觉惯性和相似性感知进行可变长结构分组，并采用层级旋律生成；Efficient Long-Sequence Diffusion Modeling for Symbolic Music Generation 则以状态空间模型和局部细化处理长程上下文。上述工作与本查新点在音乐相似性、结构建模或长序列生成方面存在关联，但现有材料未能确认其依据相似度统计确定结构相关小节，并将这些小节作为生成时细粒度注意力的直接对象。由于关键环节仍有未确认之处，目前不足以作出新颖性裁定。  
**未完成原因：** 文献比较评审发生技术错误，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_40ef221ac0c08df93ce1d524：已读摘要及正文片段确认该文以音频时间片段的成对相似度构造自相似矩阵，并以标注片段标签生成监督矩阵；还披露了沿矩阵主对角线卷积以估计新颖度分数的机制。材料可用于比较音乐片段相似性与结构分析，但未确认其以相似度统计识别重复结构并选择相关小节供生成时细粒度注意力直接关注。
F1：正文说明以编码后的时间片段两两计算相似度形成自相似矩阵，并用标注片段标签构造监督矩阵；这确认了相似度用于音乐片段关系及结构分析的一部分机制，但材料描述的是边界检测和片段标签监督，未确认其专门统计探究重复结构。
F2：已读正文披露自相似矩阵沿主对角线卷积以估计新颖度分数，并以自注意力使片段特征依赖曲目上下文；这些机制不足以确认其依据相似度确定结构相关小节并将其作为生成时细粒度注意力的直接关注对象。 (cards: card_a64b3c9c9e834a65a3c37157)
  - wrk_cce8f9e40216e66f5f8ac772：已读摘要及正文片段确认，SSM-Net以余弦相似度计算音频片段嵌入之间的自相似矩阵，并依据标注分段的同标签关系构造真实矩阵，训练编码器使估计矩阵逼近真实矩阵；因此可用于比较相似度关系如何表征音乐结构。已读材料未确认其将相似度统计用于确定生成时的结构相关小节，也未披露细粒度注意力选择或覆盖小节的机制。
F1：正文说明以余弦相似度计算嵌入间的自相似矩阵，并按标注分段的同标签关系构造真实矩阵，确认了用相似度关系表征音乐结构的机制；但已读内容聚焦于结构分析特征学习，未确认其具体探究重复结构的统计流程及必要条件。
F2：已读正文描述自相似矩阵的估计、训练和结构分析评估，但没有说明据此确定供生成使用的相关小节，也未描述细粒度注意力直接选择或覆盖小节的机制；现有材料不足以判断该特征，不能据此推断整篇文献不存在这些机制。 (cards: card_604ae6f9cc6d41b4164aacd9)
  - wrk_cc87cd8ae12c69417c235064：已读材料可用于有限比较：RPPNet明确以声学线索、听觉惯性和相似性感知进行可变长RPP分组，并说明相似性关联动机重复与变奏；其方法部分描述的是基于节奏权重的动态规划分段。已读内容未确认其使用相似度统计分析重复结构，也未见依据统计结果选取相关小节供细粒度注意力直接关注的机制。
F1：原文将相似性感知作为结构分组依据，并称其关联动机重复与变奏；但所读方法描述的是按节奏权重进行动态规划分段，未确认以相似度统计探究重复结构，故不足以判断该特征。
F2：原文说明RPP级结构规划及音符级解码通过交叉注意力访问结构记忆，但未说明依据相似度统计确定结构相关小节并将其作为细粒度注意力对象；已读材料不足以确认该机制。 (cards: card_2471089870c1486527847b15)
  - wrk_c72f7907f407515ae3776fc5：已读摘要及正文片段说明该文提出并采用 SMDIM，以结构化状态空间模型建模长程上下文，并在 MFA 模块中结合 Mamba、前馈层与自注意力进行全局建模和局部细节处理；还描述了扩散流程、模块结构及消融结果。这些材料可用于比较其长序列音乐生成架构和注意力机制，但未确认其使用相似度统计分析重复结构，也未说明据此识别结构相关小节并将其作为注意力对象；正文读取仍为部分内容。
F1：已读正文将长程上下文建模归于结构化状态空间模型，并说明自注意力用于捕捉细粒度 token 细节；这些片段没有说明以相似度统计探究音乐重复结构，故该机制无法确认。
F2：已读正文说明 MFA 的自注意力处理 token 级细节，并与 Mamba 的全局建模配合；但未说明依据相似度统计确定结构相关小节，或让注意力直接选择这些小节，相关机制无法确认。 (cards: card_ed2fa3372a1b6ce228667d88)

**原文核验证据：**
  - rev_ev_af185d257934d94155b65247 · wrk_40ef221ac0c08df93ce1d524 · parsed_f81f94af2cdaabec88b31cb3 [0, 8000): 
Self-Similarity-Based and Novelty-based loss for music structure analysis


Abstract

    
msa (msa) is the task aiming at identifying musical segments that compose a music track and possibly label them based on their similarity.
In this paper we propose a supervised approach for the task of music boundary detection.
In our approach we simultaneously learn features and convolution kernels.
For this we jointly optimize
- a loss based on the  ssm (ssm) obtained with the learned features, denoted by SSM-loss, and
- a loss based on the novelty score obtained applying the learned kernels to the estimated SSM, denoted by novelty-loss.
We also demonstrate that relative feature learning, through self-attention, is beneficial for the task of MSA.
Finally, we compare the performances of our approach to previously proposed approaches on the standard RWC-Pop, and various subsets of SALAMI.

  










1 Introduction



msa (msa) is the task aiming at identifying musical segments that compose a music track (a.k.a. segment boundary estimation) and possibly label them based on their similarity (a.k.a. segment labeling).
We deal here with msa from audio.
msa is one of the oldest task in mir11
            1
            
            
            
          Foote’s paper [1] on ssm was published in 1999. but still one of the most challenging.
This is due to the difficulty to exactly define what music structure is and hence be able to create annotated datasets to measure progress or train systems.
People agree that the structure can be considered from multiple viewpoints22
            2
            
            
            
          musical role, acoustic similarity, instrument role, perceptual tests [2][3], is hierarchical [4] and is partly subjective [5].
Probably because of this complexity, the number of contributions in msa has remained low despite its large number of applications: audio summarization [6], interactive browsing [7, 8, 9], musical analysis [10], tools for researcher (to help chord recognition [11], source separation [12] or downbeat estimation [13]).




To solve the two msa tasks (boundary detection and segment labeling), three assumptions [14] are commonly used:
(1) novelty (we assume that segments are defined by large —novel— changes of the musical content over time),
(2) homogeneity (the musical content is homogeneous within a given segment) and
(3) repetition (the musical content —homogeneous or not— can be repeated over time).
This has been extended by [15] to a fourth regularity assumption (the segment’s durations are regular over time).
Combining those allows to construct msa systems.




1.1 Related works



Over time, a large palette of approaches has been proposed for msa.
We only review the ones related to our work and refer the reader to Nieto et al. [16] for a good overview.
We consider three periods according to
the nature of the af – hc (hc) or learned by  dl (dl) –, and
the nature of the ds which uses the af – hc or trained by dl –.




First period: hc ds applied to hc af.
In these systems hc af (such as MFCC or Chroma) were given as input to hc ds (such as the checkerboard kernel, novelty-score [17]),
unsupervised training (such as HMM [6], NMF [18]),
supervised (such as OLDA [19]) or
pattern matching algorithms (such as DTW [20] or variants [21]) .




Second period: dl ds applied to hc af.
Over time, more and larger annotated datasets for msa have been developed; which concomitantly with the development of dl has allowed to re-formulate the msa task in terms of supervised learning.
The ds developed here mainly target the task of boundary detection.
For example, [22] [23] [24] propose to train in a supervised way a  cnn (cnn)  \hat{y}=f^{\theta}(\mathbf{X})  to estimate if the center of a patch of hc af  \mathbf{X}  is a boundary ( y =1).
Various hc af (or combinations of) are used here: lms, pcp through ssm expressed in (time,time) or (time,lag).




Third period: hc ds applied to dl af.

To deal with the endless debate about the choice of hc af, McCallum et al. [25] propose to learn them.
For this, they train an encoder  f^{\theta}  by minimizing a  tl (tl) [26] between patches of beat-synchronous  cqt (cqt).
For the tl, they propose a  ssl (ssl) paradigm33
              3
              
              
              
            which does not require any annotated segments and labels to define the anchor  A  patch, positive  P  patch and negative  N  patch.
Using the homogeneity assumption, neighboring times are supposed to be more similar to each other (therefore used to define  A  and  P ) than to distant ones (used to define  N ).
For training they use a very large unlabeled dataset of 28345 songs.
This method however does not consider the repetition assumption44
              4
              
              
              
             N  could potentially be in a segment which is a repetition of the segment containing  A .




Wang et al. [27] revised McCallum approach in a supervised setting.
In this, the patches  P  (resp.  N ) are now explicitly chosen so as to have the same (resp. different) annotated segment label than the patches  A .
This supervised method now consider both the homogeneity and repetition assumption.
In another work [28], they propose a spectral-temporal Transformer-based model (SpecTNT) trained with a connectionist temporal localization (CTL) loss to jointly estimate music segments ad their labels.




McCallum approach has also been extended by Buisson et al. [29] to take benefit from the hierarchy of structure in music.
They show that the obtained deep embeddings can improve segmentation at various levels of granularity.




Rather than learning features for msa, Salamon et al. [30] proposed to re-use pretrained ones.
Those are obtained using encoders previously trained on different tasks (Few-Shot Learning sound event and music auto-tagging).
Those are then used as input to a lsd algorithm for msa.






1.2 Proposal and paper organization



 Refer to caption 

Figure 1: Proposed architecture and training paradigm minimizing a ssm loss  \mathcal{L}^{\theta}_{SSM}  and a novety loss  \mathcal{L}^{\theta}_{nov}  .



Following the previous taxonomy, our proposal would belong to the category “dl ds applied to dl af” .
Unlike previous feature learning approaches (that rely on a Triplet Loss paradigm), we utilize a more straightforward paradigm (illustrated in Figure 1) which is a succession of two steps, each with its own objective.
The two objectives are jointly optimized.




In the first step, we learn the parameters  \theta  of an encoder  f^{\theta}  such that when applied to the sequence of inputs  \{\mathbf{X}_{i}\}_{i\in\{1\ldots T\}}  that represent a given track (where  T  is the length of temporal sequence), the encoded features allows the estimation of a ssm,  \mathbf{\hat{S}}_{ij}^{\theta} , which attempts to reproduce a ground-truth ssm,  \mathbf{S}_{ij} .
For training  f^{\theta}  we use an approach similar to the SSM-Net approach proposed in [31], i.e. defining a loss which directly compare the obtained SSM  \mathbf{\hat{S}}_{ij}^{\theta}  to a ground-truth SSM  \mathbf{S}_{ij} .




In the second step, we learn a set of kernels  \mathbf{K}^{\theta}  such that when convolved over the main diagonal of the estimated ssm  \mathbf{\hat{S}}_{ij}^{\theta}  it allows the estimation of a novelty score  \mathbf{\hat{n}}_{i}^{\theta} , which attempts to reproduce a ground-truth novelty score,  \mathbf{n}_{i} .
This novelty score is usually obtained using a fixed checkerboard kernel [32].
The resulting function is named novelty score since high values in it indicate times where the content change (it is homogeneous before and after).
It has been shown that better kernels can be used (for example using multi-scale kernels [33]) and that it is possible to train such kernels  \mathbf{K}^{\theta}  considered as the kernels of a ConvNet (for example [22] and [23] in the case of a (time,lag) SSM
  - rev_ev_2675094d0cb2d8b8d02e4307 · wrk_40ef221ac0c08df93ce1d524 · parsed_f81f94af2cdaabec88b31cb3 [8000, 16000):  or [24] in the case of a (time,time) SSM, which is our case).
This is the approach we follow here.




Another proposal we make in this paper, is to consider the learning of relative features, i.e. features which are relative to the given track.




Paper organization.
We provide an overview of our system in part 2, describe the inputs to our system (part 2.1), detail the two losses (parts 2.2 and 2.3), motivate relative feature learning (part 2.4), detail the architecture of our encoder  f^{\theta}  (part 2.5) and the training process (part 2.6).
In part 3, we provide a large-scale evaluation of our proposal.
It should be noted that although we only evaluate our method for the task of segment boundary detection, it can also be used for segment labeling given the clearness of the obtained SSM.








2 Proposal



2.1 Input data  \{\mathbf{X}_{i}\} 



The inputs  \{\mathbf{X}_{i}\}  to our system are simple patches55
              5
              
              
              
            We utilized patches as input (rather than frames) because we believe that homogeneity exists at the pattern level rather than the frame level. of Log-Mel-Spectrogram.
We didn’t consider beat-synchronous features as in [25] given the non-reliability of beat estimation outside popular music.
Using librosa [34], we first computed Mel-spectrogram with 80 mel-bands, using a 92ms window length and 23ms hop size.
Those are then converted to log-amplitude using  \log(1\!+\!100\cdot mel) .
We then aggregate them (mean operator) over time to lead to a 0.1s hop size.
The final  \{\mathbf{X}_{i}\}  are then patches of 40 successive frames (corresponding to 4s.) with a hop size of 5 frames (corresponding to 0.5s.).






2.2 SSM-loss



Given a sequence of inputs  \{\mathbf{X}_{i}\}_{i\in\{1\ldots T\}}  , we apply the same encoder  f^{\theta}  individually to each  \mathbf{X}_{i}  to obtain the corresponding sequence of embeddings  \{\mathbf{e}^{\theta}_{i}\}_{i\in\{1\ldots T\}} .
Those are then L2-normalized.
We can then easily construct an estimated ssm,  \mathbf{\hat{S}}_{ij}^{\theta} , using a distance/similarity/divergence  g  between all pairs of projections:




	
 \mathbf{\hat{S}}_{ij}^{\theta}=g(\mathbf{e}^{\theta}_{i}=f^{\theta}(\mathbf{X}_{i}),\mathbf{e}^{\theta}_{j}=f^{\theta}(\mathbf{X}_{j})),\;\;\;\forall i,j 	
	
(1)	


We use here a “scaled” cosine-similarity for  g  which, because the embeddings are L2-normalized, reduces to




	
 \mathbf{\hat{S}}_{ij}^{\theta}=1-\frac{1}{4}\lVert\mathbf{e}^{\theta}_{i}-\mathbf{e}^{\theta}_{j}\rVert_{2}^{2}\;\;\;\in[0,1] 	
	
(2)	





It is then possible to compare  \mathbf{\hat{S}}_{ij}^{\theta}  to a ground-truth binary ssm,  \mathbf{S}_{ij} , derived from annotations.
We consider this as a multi-class (a set of  T^{2}  binary classifications) problem and hence minimize the sum of  bce (bce) losses.
However, given the unbalancing between the two classes in  \mathbf{S}_{ij}  (which contains much more 0 than 1), we used a weighting factor  \lambda  computed as the percentage of positive values in  \mathbf{S}_{ij} .
The lower  \lambda  is, the more we put emphasis on positive ( \mathbf{S}_{ij} =1) examples:




	
 \mathcal{L}^{\theta}_{SSM}\!=\!-\!\frac{1}{T^{2}}\!\sum_{i,j=1}^{T}\!(1\!-\lambda)\!\left[\mathbf{S}_{ij}\!\log(\!\mathbf{\hat{S}}_{ij}^{\theta}\!)\!\right]\!+\!\lambda\!\left[\!(\!1\!-\!\mathbf{S}_{ij}\!)\!\log\!(\!1\!-\!\mathbf{\hat{S}}_{ij}^{\theta}\!)\!\right] 	
	
(3)	





Since the computation of the ssm  \mathbf{\hat{S}}_{ij}^{\theta}  is differentiable w.r.t. to the embeddings  \{\mathbf{e}^{\theta}_{i}\} , we can compute  \frac{\partial\mathcal{L}^{\theta}_{SSM}}{\partial\theta} :







	
 \frac{\partial\mathcal{L}^{\theta}_{SSM}}{\partial\theta}=\sum_{i,j=1}^{T}\frac{\partial\mathcal{L}^{\theta}_{SSM}}{\partial\mathbf{\hat{S}}_{ij}^{\theta}}\left(\frac{\partial\mathbf{\hat{S}}_{ij}^{\theta}}{\partial\mathbf{e}^{\theta}_{i}}\frac{\partial\mathbf{e}^{\theta}_{i}}{\partial\theta}+\frac{\partial\mathbf{\hat{S}}_{ij}^{\theta}}{\partial\mathbf{e}^{\theta}_{j}}\frac{\partial\mathbf{e}^{\theta}_{j}}{\partial\theta}\right) 	
	
(4)	


We can then use standard gradient-descent algorithms to optimize  \theta  which will jointly optimize  f^{\theta}  for all the  \mathbf{X}_{i} .




Optimizing directly  \mathbf{\hat{S}}_{ij}^{\theta}  has relationship with Metric Learning / Contrastive Learning in which the  A , P , N  are chosen based on their similarity (such as in Wang et al. [27]).
In comparison, we consider here simultaneously all possible pairs of time as  A , P , N .
This is actually in line with the fact that we aim at learning features relative to a track (see part 2.4) and we therefore need to consider simultaneously the interaction between all projections  \{\mathbf{e}^{\theta}_{i}\} .






2.3 Novelty-loss



We propose to learn the kernels  \mathbf{K}^{\theta}  such that when convolved with the estimated ssm  \mathbf{\hat{S}}_{ij}^{\theta}  (see eq.(2)) along its main diagonal the resulting estimated novelty score  \mathbf{\hat{n}}_{i}^{\theta}  approximate a ground-truth novelty score  \mathbf{n}_{i} .
This kernel convolution can be simply implemented as an extra convolution layer (without bias) on top of the estimated ssm  \mathbf{\hat{S}}_{ij}^{\theta}  with a sigmoid output activation.
We then define the novelty-loss as




	
 \mathcal{L}^{\theta}_{nov}=\frac{1}{T}\sum_{i=1}^{T}BCE(\mathbf{\hat{n}}_{i}^{\theta},\mathbf{n}_{i}) 	
	
(5)	







2.4 Relative feature learning



In previous works dealing with feature learning for msa it is assumed that, once trained, the network  f^{\theta}  always projects a given segment  \mathbf{X}_{i}  in the same way whatever its surrounding context.




We advocate here that for the task of msa the projection of  \mathbf{X}_{i}  should depend on its context.
The motivation for doing so is that the features that highlight the temporal structure of a music track usually depend on the track itself.
For example, if the instrumentation or the timbre remains constant over the track, the structure may arise from variation of the harmonic content; in other cases, it will be the opposite.
Therefore, feature learning for msa should be made relative-to-a-track.




To let each feature  \mathbf{X}_{i}  “know” about surrounding times features  \{\mathbf{X}_{1}\ldots\mathbf{X}_{i-1},\mathbf{X}_{i+1}\ldots\mathbf{X}_{T}\}  we introduce layers of  sa (sa) [35] in our encoder66
              6
              
              
              
            Note that the use of the SSM-loss alone does not allows  f^{\theta}  to encode relative features; this is the task of the sa..






2.5 Network architecture  f^{\theta} 



The architecture of the encoder  f^{\theta}  is given in Figure 1.
It is made of a succession of 5 consecutive convolution blocks followed by  N  blocks of Transformer-Encoder.




Each convolution block is made of a 2D convolution followed by a PReLU [36] activation and a 2D max-pooling.
The kernel size  (k_{f},k_{t}) , the number of channels  n_{c}  and pooling size  (p_{f},p_{t}) ) of each layer are the following:
layer-1:  (k_{f},k_{t}) =(5,5)  n_{c} =32  (p_{f},p_{t}) =(2,2),
layer-2: (5,5) 32 (2,2),
layer-3: (5,5) 64 (2,2),
layer-4: (5,5) 64 (2,2),
layer-5: (5,2) 128 (5,2).
The output of the last convolutional blocks has dimension (1,1) with  n_{c} =128 channels and is flattened to a 128-dim vector.




Each input  \mathbf{X}_{i}  is independently projected using the convolutional blocks.
These outputs are then considered as a temporal sequence which is fed to  N  blocks of Transformer Encoder (each made up of a sa layer with 8 heads, skip-connection, a normalization layer and two fully-connected layers with an internal dimension of 128).
The outputs are then passed to a tanh and L2-normalized.
They form a sequence of embeddings  \{\mathbf{e}^{\theta}_{i}\}_{i\in\{1\ldots T\}}  with  \mathbf{e}^{\theta}_{i}\in R^{128}  which are used to compute  \mathbf{\hat
  - rev_ev_d2518068020098f191238f83 · wrk_40ef221ac0c08df93ce1d524 · parsed_f81f94af2cdaabec88b31cb3 [16000, 24000): {S}}_{ij}^{\theta} .




The size of the kernels  \mathbf{K}^{\theta}  is fixed to (41,41) which roughly corresponds to 20s.
The kernels  \mathbf{K}^{\theta}  are either initialized randomly or initialized with checkerboard kernels similar to the ones of [32].
In this case, checkerboard kernels have the same size (41,41) but are damped with Gaussian function with different  \sigma  (randomly chosen in the range  [3s,5s] ).
We used 3 different kernels  \mathbf{K}^{\theta}  which are then combined using (1x1) convolution.
The diagonal of the resulting feature-map then goes to a sigmoid activation and is considered as the estimated novelty  \mathbf{\hat{n}}_{i}^{\theta} .




Our architecture remains lightweight with a number of parameters ranging from 268K to 567K depending on the number of Transformer Encoder blocks (from  N =0 to 3).






2.6 Training.



We train our network by minimizing jointly the two losses defined by eq. (3) and eq. (5):




	
 \mathcal{L}^{\theta}=\alpha\mathcal{L}^{\theta}_{SSM}+(1-\alpha)\mathcal{L}^{\theta}_{nov} 	
	
(6)	





We used the ADAM optimizer with a learning rate of 0.001, used early-stopping monitoring  \mathcal{L}^{\theta}  on the validation data with a patience of 50 and a maximum of 500 epochs.




Considering that we need the whole sequence of embeddings  \{\mathbf{e}^{\theta}_{i}\}  of a track to compute  \mathbf{\hat{S}}_{ij}^{\theta}  and get the gradients  \frac{\partial\mathcal{L}^{\theta}}{\partial\theta} , the mini-batch-size  m  is here defined as the number of tracks.
We used a value of  m =10 tracks.




2.6.1 Generating ground-truth for training



Ground-truth SSM  \mathbf{S}_{ij} .
The ground-truth ssm,  \mathbf{S}_{ij} , is constructed using annotated segments (start and end time) and their associated labels.
We rely on the homogeneity assumption, i.e. we suppose that all times  t_{i}  that fall within a segment are identical since they share the same label.
If we denote by  \text{seg}(t_{i})  the segment  t_{i}  belongs to and by  \text{label}(\text{seg}(t_{i}))  its label, we assign the value  \mathbf{S}_{ij}\!=\!1  if  \text{label}(\text{seg}(t_{i}))=\text{label}(\text{seg}(t_{j}))  and  0  otherwise.
Note that we could relax this identity constraint to allow representing similarity between labels (for example using an edit distance between labels).
This is for example important for RWC-POP dataset, where labels denotes some proximities (verse A and verse B) but are here considered as different.
Also, it could be important to consider the case of non-homogeneity of the repetitions and create a ground-truth  \mathbf{S}_{ij}  made of “sub-diagonals” rather than “blocks”.




Ground-truth novelty score  \mathbf{n}_{i} .
The ground-truth novelty score,  \mathbf{n}_{i} , is also constructed using the annotated segments (start and end time). We set  \mathbf{n}_{i}  to 1 when segment changes at time  i , 0 otherwise.
As proposed by [37] we smooth over time the boundary annotations by applying a low-pass filter with a triangular-shape  \{0.25,0.5,1,0.5,0.25\} .










3 Evaluation



We assess here the performance of our proposal using various test sets, compare it to previously published results, conduct an ablation study, and illustrate its results.




3.1 Datasets



For training we used a subset of 693 tracks from the Harmonix dataset [38]77
              7
              
              
              
            Given the non-accessibility of Harmonix audio, those have been downloaded from YouTube and re-annotation has been necessary because of non-synchronicity of the original annotations. and
the 298 tracks of the Isophonics dataset [39].
For testing we used


• 

RWC-Pop-AIST the 100 tracks of the RWC-Pop [40] with AIST annotations [41] and the following three subsets of the SALAMI [3] dataset:




• 

SA-Pop is the subset of SALAMI tracks with CLASS equal to Popular,




• 

SA-IA is the subset of SALAMI tracks with SOURCE equal to IA (Internet Archive),




• 

SA-Two is the subset of SALAMI tracks with at least two annotations.





For each SALAMI subset we considered the two annotations (An1, An2) and the two levels of flat annotations (Upper, Lower); those correspond to the files textfile{1,2}_{upper,lowercase}.txt.







Datasets	
T	
S	
L	
S	
L	


Harmonix	
693	
13	
17.15	
	
	


Isophonics	
298	
11	
15.98	
	
	


RWC-Pop-AIST	
100	
17	
14.31	
	
	


	
	
Upper	
	
Lower	
	


SA-Pop (An1)	
276	
12	
15.49	
30	
5.73	


SA-Pop (An2)	
175	
12	
14.64	
31	
5.67	


SA-IA (An1)	
444	
14	
18.32	
50	
4.43	


SA-IA (An2)	
244	
12.5	
18.67	
37	
7.00	


SA-Two (An1)	
882	
11	
18.25	
30	
6.89	


SA-Two (An2)	
882	
11	
17.76	
31	
6.39	



Table 1: Description of the datasets used in our evaluation: number of tracks  T , median value of the number of segments per track  S  , median value of segment duration  L  in seconds (note that [29] indicate  L  in number of beats).


In Table 1 we describe these datasets.
According to the values of  L  our training-sets better match the Upper annotations than the Lower ones of SALAMI.
Also, the size of our kernels  \mathbf{K}^{\theta}  (roughly 20s., see part 2.5) assumes homogeneous segments of roughly 10s. and are therefore closest to the  L  of Upper annotations.







	
RWC-Pop-AIST	
SA-Pop	
SA-IA	
SA-Two	
	


	
HR.5F	
HR3F	
HR.5F	
HR3F	
HR.5F	
HR3F	
HR.5F	
HR3F	
Annotation	




Grill [23, 42] GS1	
.506	
.715	
-	
-	
-	
-	
.541	
.623	
Up./An-*	


McCallum [25] Unsynch.	
-	
-	
-	
-	
-	
.497	
-	
-	
	


          Beat-synch.	
-	
-	
-	
-	
-	
.535	
-	
-	
	


Salamon [30]  \text{DEF}_{0\!.5\!,0\!.\!5} / *_{\mu\!^{H},\!\gamma\!^{H}} 	
-	
-	
-	
-	
-	
-	
.337	
.563	
Up./An-*	


Wang [27] scluster/D/eu/mul	
.438	
.653	
.447	
.623	
-	
-	
.356	
.553	
Up./An-*	


Buisson [29]  \text{HE}_{0} / \text{HE}_{1} 	
-	
.681	
-	
-	
-	
-	
-	
.597 / .595	
Up./An-1/2	


	
	
	
-	
-	
-	
-	
-	
.611 / .600	
Low./An-1/2	


Ours (best conf.)	
.399	
.713	
.298 / .295	
.631/ .624	
.250 / .261	
.520 / .511	
.231 / .237	
.521 / .530	
Up./An-1/2	


	
	
	
.296 / .318	
.570 / .610	
.302 / .336	
.547 / .612	
.287 / .287	
.589 / .589	
Low./An-1/2	


Ablation study  N 	
	
	
	
	
	
	
	
	
	


N=3/ \alpha =0.5/K:train-Init:chck	
	
.713	
	
.532	
	
.472	
	
.448	
Up./An-1	


N=2/ \alpha =0.5/K:train-Init:chck	
	
.701	
	
.535	
	
.474	
	
.449	
Up./An-1	


N=1/ \alpha =0.5/K:train-Init:chck	
	
.677	
	
.631	
	
.520	
	
.521	
Up./An1	


N=0/ \alpha =0.5/K:train-Init:chck	
	
.696	
	
.535	
	
.459	
	
.443	
Up./An-1	


Ablation study  \alpha 	
	
	
	
	
	
	
	
	
	


N=3/ \alpha =1/K:train-Init:chck	
	
.154	
	
.121	
	
.102	
	
.111	
Up./An-1	


N=3/ \alpha =0/K:train-Init:chck	
	
.007	
	
.120	
	
.026	
	
.095	
Up./An-1	


Ablation study  \mathbf{K}^{\theta} 	
	
	
	
	
	
	
	
	
	


N=3/ \alpha =0.5/K:train-Init:randn	
	
.713	
	
.543	
	
.470	
	
.457	
Up./An-1	


N=1/ \alpha =0.5/K:train-Init:randn	
	
.709	
	
.547	
	
.470	
	
.457	
Up./An-1	


N=3/ \alpha =0.5/K:fix-Init:chck	
	
.330	
	
.250	
	
.199	
	
.196	
Up./An-1	



Table 2: Results of segment boundary detection using various test-sets and configurations




3.2 Segment detection from novelty score



To get the estimated segment boundaries from the estimated novelty score  \mathbf{\hat{n}}_{i}^{\theta}  we used a simple peak-to-mean ratio algorithm similar to [25].
Using the same notations as [25] eq. (5), we compute the mean with a window of duration  2T =20s, and then detect local peaks with a threshold  \tau =1.35 and a minimum inter-distance of 7s.






3.3 Performance metrics



We evaluate the performance of segment boundary detection using the common Hit-Rate metrics using precision-windows of 3s and 0.5s.
We only display here the Hit-Rate F-measures denoted by HR3F  and HR0.5F.
We used mir_eval  [43] with mir_eval.segment.detection ignoring track start and end annotations (Trim=True).
We point out that without “trimming” (the start and end time) we would gain +3% on average (from .713 to .743 for RWC-Pop).






3.4 Comparison with previous works



In the f
  - rev_ev_f829740fc984e270bce07487 · wrk_40ef221ac0c08df93ce1d524 · parsed_f81f94af2cdaabec88b31cb3 [24000, 32000): ollowing we will compare our results with the ones previously published by
Grill and Schlüter in [23, 42],
McCallum et al. in [25],
Salamon et al. in [30],
Wang et al. in [27] and
Buisson et al. in [29].
We first check if their test-sets match ours.




For SA-Pop, Wang [27] used “a subset with 445 annotated songs (from 274 unique songs) in the “popular” genre”.
This roughly matches our SA-Pop (An1)+(An2) which provides 276+175=451 annotations.
They used the Upper-case annotations (personal communication).




For SA-IA, McCallum [25] used “the internet archive portion of the SALAMI dataset (SALAMI-IA) consisting of 375 hand annotated recordings”.
This is much lower than our SA-IA (An1)+(An2) which provides 444+244=688 annotations.
Moreover, it is not clear whether they used the Upper, Lower or Functional annotations.




Finally, for SA-Two, Salamon [30] Table 3 used the Upper-case annotations of tracks with at least 2 annotations (884 tracks);
Wang et al. [27] “we treat each annotation of a song separately, yielding 2243 annotated songs in total” and
Buisson et al. [29] used the Upper and Lower-case annotations of tracks with at least 2 annotations (884 tracks).
This roughly corresponds to our SA-Pop (An1)+(An2) which has 882 tracks.






3.5 Results and discussions



Results are given in Table 2.
The upper part shows previously published results, although not all systems were evaluated on all test sets.
The middle part shows the results achieved with the best configuration of our system.




For RWC-Pop-AIST, we obtained a HR3F= .71388
              8
              
              
              
            The Precision and Recall at 3seconds are P3F=.735, R3F=0.715 which is comparable to those of Grill and Schlüter (.715). However, for HR.5F our results are below (.399 < .506).
This can be explained by the fact that the hop-size of our features \{\mathbf{X}_{i}\}  was chosen large (0.5s) and does not allow to have a precise boundary estimation.
We have chosen a large hop size to reduce the size of  \mathbf{\hat{S}}_{ij}^{\theta}  (hence the computation time and memory footprints); it also allows to keep the size of the  \mathbf{K}^{\theta}  manageable.
Because of this, all our results with HR.5F are actually low.
Therefore, we only discuss the results for HR3F in the following.




For SA-Pop, we obtained a HR3F of .631/.62499
              9
              
              
              
            P3F=.581, R3F=0.760/ P3F=.566, R3F=0.771  \rightarrow  over-segmentation for the two Upper annotations (Up./An-1/2) which is slightly above those of Wang et al. (.623).
For the two lower annotations (Low./An-1/2) we get a HR3F of .570/.6101010
              10
              
              
              
            P3F=.860, R3F=0.468/ P3F=.877, R3F=0.497  \rightarrow  under-segment..
Wang et al. does not provide these results.




For SA-IA, we obtained a HR3F of .520/.5111111
              11
              
              
              
            P3F=.435, R3F=0.718/ P3F=.411, R3F=0.751  \rightarrow  over-segment. for the two Upper annotations and .547/.6121212
              12
              
              
              
            P3F=.811, R3F=0.451/ P3F=.756, R3F=0.546  \rightarrow  under-segment. for the two Lower annotations.
This has to be compared to the .497 (unsynchronized) and .535 (beat-synchronized) obtained by McCallum et al., but as explained, it is not clear whether they used Upper, Lower or Functional annotations.




For SA-Two, we obtained a HR3F of .521/.5301313
              13
              
              
              
            P3F=.433, R3F=0.749/ P3F=.442, R3F=0.754 \rightarrow  over-segment. for the two Upper annotations.
This is slightly lower than the results of Wang et al. (.553), Salamon et al. (.563), Buisson et al. (.597) and largely below the ones of Grill and Schlüter (.623).
For the Lower annotations, we obtained a HR3F of .589/.5891414
              14
              
              
              
            P3F=.768, R3F=0.523/ P3F=.768, R3F=0.523 \rightarrow  under-segment. which is slightly below the ones of Buisson et al. (.611).
It should be noted however that in our work we didn’t used any data from SALAMI, neither for training or validation (such as early stopping).




For SA-IA and SA-two, our results are higher for the Lower annotations than the Upper ones.
This is surprising since according to Table 1 the characteristics ( L  value) of our training sets are closer to the Upper case.
Also (see footnotes 8–14), our algorithm tends to over-segment when considering the Upper annotation and under-segment when considering the Lower ones.
Our kernel size is actually between the  L  values of the Upper and Lower annotations.






3.6 Ablation study



In the lower part of Table 2 we perform an ablation study of our system.
For the SA-{Pop,IA,Two} test-sets, we only perform the study using the Upper/An1 annotations




We first check the optimal number  N\in\{0,1,2,3\}  of layers of Transformer Encoder.
We see that for all test-sets the use of Transformer Encoder ( N>0 ) is beneficial.
For RWC-Pop-AIST, the optimal number is  N =3 while for all three SA-{Pop,IA,Two} test-sets it is always  N =1.




We then check whether jointly optimizing the two losses  L^{\theta}_{SSM}  and  \mathcal{L}^{\theta}_{nov}  of eq. (6) is necessary.
We considered three cases:  \alpha =1 (only optimizing  L^{\theta}_{SSM} ),  \alpha =0.5 (optimizing both),  \alpha =0 (only optimizing  \mathcal{L}^{\theta}_{nov} ).
For all test-sets, we see that optimizing jointly the two losses is highly beneficial: for example, for RWC-Pop-AIST, HR3F=.713 with  \alpha =0.5, .154 with  \alpha =1 and .007 for  \alpha =0.




Finally, we check various configurations of the kernels  \mathbf{K}^{\theta} .
 \mathbf{K}^{\theta}  is either
[K:train-Init:chck]: trained starting from checkerboard kernels initialisation, [K:train-Init:randn]: trained starting from random initialisations,
[K:fix-Init:chck]: fixed (not trained) to checkerboard kernels (we still train the 1x1 convolution).
We see that for all test-sets it is beneficial to train  \mathbf{K}^{\theta}  (the worst results are obtained with [K:fix-Init:chck]).
For RWC-Pop-AIST, the results are the same whether kernels are initialized randomly or with checkerboard kernels.
For SA-{Pop,IA,Two} the checkerboard kernels initialization is beneficial.






3.7 Examples



Figure 2 illustrates the three kernels  \mathbf{K}^{\theta}  learned using the [N=3/ \alpha =0.5/K:train-Init:chck] configuration.
As one can see, while the middle one looks close to the classical checkerboard kernel of Foote [32] (but with an emphasis on the diagonal), the first seems to highlight the transition from a non-homogeneous to an homogeneous part; while the third seems a re-scaled version of the second (homogeneity at a larger scale).
Figure 3 illustrates the  \mathbf{\hat{S}}_{ij}^{\theta}  and  \mathbf{\hat{n}}_{i}^{\theta}  obtained by our system on track-01 from RWC-Pop-AIST (chosen as the first item of our test-set).
We compare the results when trained in the [N=3 /  \alpha =0.5 / K:train-Init:chck] configuration and with the untrained system using [K:fix-Init:chck] for the kernels.
For comparison we indicate the ground-truth  \mathbf{S}_{ij}  and  \mathbf{n}_{i} .
In this figure, the benefits of training both  L^{\theta}_{SSM}  and \mathcal{L}^{\theta}_{nov}  appears clearly.




Reproducibility.



The code and the datasets used in this work are available at: https://github.com/geoffroypeeters/ssmnet_ISMIR2023




 Refer to caption 

Figure 2: The three kernels  \mathbf{K}^{\theta}  learned using the [N=3 /  \alpha =0.5 / K:train-Init:chck] configuration.


 Refer to caption 

Figure 3: [Top]  \mathbf{\hat{S}}_{ij}^{\theta}  and  \mathbf{\hat{n}}_{i}^{\theta}  obtained with untrained system using [K:fix-Init:chck] for the kernels,
[Middle] same with [N=3 /  \alpha =0.5 / K:train-Init:chck],
[Bottom] ground
  - rev_ev_febdd0b26afa6350e9209521 · wrk_cce8f9e40216e66f5f8ac772 · parsed_e13394f1dfd01b9eea31b5a1 [0, 8000): 
SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss


Abstract

    
In this paper, we propose a new paradigm to learn audio features for  msa (msa).
We train a deep encoder to learn features such that the  ssm (ssm) resulting from those approximates a ground-truth ssm.
This is done by minimizing a loss between both ssms.
Since this loss is differentiable w.r.t. its input features we can train the encoder in a straightforward way.
We successfully demonstrate the use of this training paradigm using the  auc (auc) on the RWC-Pop dataset.

  










1 Introduction



msa (msa) is the task aiming at identifying musical segments that compose a music track (a.k.a. segment boundary estimation) and possibly label them based on their similarity (a.k.a. segment labeling).
Over the years, systems for msa have switched from


• 

hc ds (checker-board-kernel [1] or DTW [2]) applied to hc af (MFCC or Chroma)




• 

to dl ds (boundary detection using ConvNet [3, 4, 5]) applied to hc af, and recently




• 

to hc ds (checker-board-kernel) applied to deep learned features [6, 7].





Among the paradigms used to learn these features, metric learning using the triplet loss [8] has been the most popular, either using unsupervised learning [6] or using supervised learning [7].
In this paper, we propose a new paradigm to learn these features, which is more straightforward and less-computationally expensive (on a GPU Tesla P100-PCIE, training in about 1 hour for our approach and 24 hours for [6]).






2 Proposal: SSM-Net



Our SSM-net system is illustrated in Figure 1.
The inputs and architecture (but not the loss) of our system are inspired by McCallum’s work [6] (but largely simplified11
            1
            
            
          We reduced the sampling rate of the features by a factor 8: McCallum divides each beat into 128 sub-beats while we only use 16 sub-beats. We divided by a factor 2 the number of convolutional filters of each layer and we removed the last two fully connected layers.).




 Refer to caption 

Figure 1: SSM-net architecture. From left to right: input sequence  \{\mathbf{X}_{i}\}  of beat-synchronous CQT-patches, encoder  f^{\theta}  applied to each  \mathbf{X}_{i} , estimated ssm  \mathbf{\hat{S}}_{ij}^{\theta}  computed with embeddings  \{\mathbf{e}^{\theta}_{i}\}=f^{\theta}(\{\mathbf{X}_{i}\}) , Loss  \mathcal{L}^{\theta}  computation.

 Refer to caption 
Figure 2: [Left] ssms  \mathbf{\hat{S}}_{ij}^{\theta}  computed using embeddings  \mathbf{e}^{\theta}  obtained using (from left to right): cqt, mccallum-biased, ssmnet and ground-truth ssm  \mathbf{S}_{ij} , on track 2 from RWC-Pop dataset. Loss  \mathcal{L}  and AUC are indicated on top of each.
[Right] Box-plots of Loss  \mathcal{L}  and AUC obtained for all tracks of RWC-Pop dataset.


Input data  \{\mathbf{X}_{i}\} .
Each audio track is represented as a temporal sequence of  T  audio features  \mathbf{X}_{i}  which we denote as  \{\mathbf{X}_{i}\}_{i\in\{1\ldots T\}}  or  \{\mathbf{X}_{i}\}  for short.
 \{\mathbf{X}_{i}\}  are beat-synchronized patches of  cqt (cqt), each centered on a beat position  b_{i} 22
            2
            
            
          The cqts are computed using librosa [9].
We used 72 log-frequencies ranging from C1 (31.70 Hz) to C7 (2093 Hz)..
Each patch represents 4 successive beats33
            3
            
            
          The beat positions  \{b_{i}\}  are computed using madmom [10][11]..
Each beat is further sub-divided into 16 sub-beats.
For this, the content of the cqts between two successive beats  b_{i-1}  and  b_{i}  is analyzed and clustered44
            4
            
            
          using constrained agglomerative clustering and median aggregation as implemented in librosa.segment.subsegment. into 16.
The inputs to our network are therefore patches  \mathbf{X}_{i}  of cqt, each of size (72 frequencies, 4*16 sub-beats) and centered on a beat  b_{i} .




Network architecture  \mathbf{e}^{\theta}_{i}=f^{\theta}(\mathbf{X}_{i}) .
The architecture of our encoder  f^{\theta}  is illustrated in Figure 1.
It comprises 3 consecutive blocks (L1, L2, L3) of a 2D convolution followed by a SELU [12] activation, a 2D group normalization [13] with 32 channels and a 2D max-pooling,
The convolutional layers use a kernel size of (f=6, t=4)55
            5
            
            
          f and t denotes the frequency and time dimensions and the max-pooling layers use respectively kernel sizes of (2, 4), (3, 4) and (3, 2).
The output is then passed to a single  fc (fc) layer of 128 units with a SELU activation.
The output is then L2-normalized and constitutes the embedding  \mathbf{e}^{\theta}_{i}=f^{\theta}(\mathbf{X}_{i}) .
 \theta  denotes the set of parameters to be trained (348.400 parameters).
For comparison the original McCallum [6] network has 1.280.768.




SSM-Net Loss.
We apply the same encoder  f^{\theta}  to each input  \mathbf{X}_{i} .
We then obtain the corresponding sequence of embeddings  \{\mathbf{e}^{\theta}_{i}\}_{i\in\{1\ldots T\}}=f^{\theta}(\{\mathbf{X}_{i}\}_{i\in\{1\ldots T\}}) .
We can then easily construct an estimated ssm,  \mathbf{\hat{S}}_{ij}^{\theta} , using a distance/similarity  g  function between all pairs of projections:




	
 \mathbf{\hat{S}}_{ij}^{\theta}=g(\mathbf{e}^{\theta}_{i}=f^{\theta}(\mathbf{X}_{i}),\mathbf{e}^{\theta}_{j}=f^{\theta}(\mathbf{X}_{j})),\;\;\;\forall i,j 	
	
(1)	


 g  is here a simple cosine-similarity which we scale to  [0,1] :




	
 \mathbf{\hat{S}}_{ij}^{\theta}=1-\frac{1}{4}\lVert\mathbf{e}^{\theta}_{i}-\mathbf{e}^{\theta}_{j}\rVert_{2}^{2}\;\;\;\in[0,1] 	
	
(2)	





It is then possible to compare  \mathbf{\hat{S}}_{ij}^{\theta}  to a ground-truth binary ssm,  \mathbf{S}_{ij} .
We formulate this as a multi-class problem (a set of  T^{2}  binary classifications) and minimize the sum of  bce (bce) losses.
We compensate the class unbalancing by using a weighting factor  \lambda  computed as the percentage of 1 values in  \mathbf{S}_{ij} .




	
 \mathcal{L}^{\theta}\!=\!-\!\sum_{i,j=1}^{T}\!(1\!-\lambda)\!\left[\mathbf{S}_{ij}\!\log(\!\mathbf{\hat{S}}_{ij}^{\theta}\!)\!\right]\!+\!\lambda\!\left[\!(\!1\!-\!\mathbf{S}_{ij}\!)\!\log\!(\!1\!-\!\mathbf{\hat{S}}_{ij}^{\theta}\!)\!\right] 	
	
(3)	





Since the computation of the ssm  \mathbf{\hat{S}}_{ij}^{\theta}  is differentiable w.r.t. to the embeddings  \{\mathbf{e}^{\theta}_{i}\} , we can compute  \frac{\partial\mathcal{L}^{\theta}}{\partial\theta} 




	
 \frac{\partial\mathcal{L}^{\theta}}{\partial\theta}=\sum_{i,j=1}^{T}\frac{\partial\mathcal{L}^{\theta}}{\partial\mathbf{\hat{S}}_{ij}^{\theta}}\left(\frac{\partial\mathbf{\hat{S}}_{ij}^{\theta}}{\partial\mathbf{e}^{\theta}_{i}}\frac{\partial\mathbf{e}^{\theta}_{i}}{\partial\theta}+\frac{\partial\mathbf{\hat{S}}_{ij}^{\theta}}{\partial\mathbf{e}^{\theta}_{j}}\frac{\partial\mathbf{e}^{\theta}_{j}}{\partial\theta}\right) 	
	
(4)	





Training.
We minimize the loss using MADGRAD [14] with a learning rate of  5\!\times\!10^{-4} , a weight decay of  10^{-2}  and early-stopping.
The mini-batch-size  m  (here defined as the number of full-tracks) is set to 6.




Generating a ground-truth SSM  \mathbf{S}_{ij} .
To generate  \mathbf{S}_{ij} , we rely on the homogeneity assumption, i.e. we suppose that all  t_{i}  that fall within an annotated segment are identical since they share the same label.
If we denote by  \text{seg}(t_{i})  the segment  t_{i}  belongs to and by  \text{label}(\text{seg}(t_{i}))  its label, we assign the value  \mathbf{S}_{ij}=1  if  \text{label}(\text{seg}(t_{i}))=\text{label}(\text{seg}(t_{j})) .






3 Evaluation



To evaluate the quality of the features independently of the choice of a specific detection algorithm for msa, we directly compare the ground-truth  \mathbf{S}_{ij}  and the  \mathbf{\hat{S}}_{ij}^{\theta}  obtained using various choices for  \mathbf{e}^{\theta} .
For each choice, we measu
  - rev_ev_a8bd68f6c875d4829f92294e · wrk_cce8f9e40216e66f5f8ac772 · parsed_e13394f1dfd01b9eea31b5a1 [8000, 13636): re the obtained Loss  \mathcal{L}  (lower is better) and auc (higher is better) .
We conside the following features  \mathbf{e}^{\theta} :


• 

cqt: the flattened cqt patches  \{\mathbf{X}_{i}\} 




• 

convnet: the output of the un-trained (random weight) encoder  f^{\theta}  applied to  \{\mathbf{X}_{i}\} 




• 

ssmnet: the output of  f^{\theta}  trained with SSM-Net




• 

mccallum-normal/biased: the output of the same encoder  f^{\theta}  but trained using the two unsupervised metric learning approaches described in [6]




• 

ssmnet-mccallum-normal/biased: same as for ssmnet but  f^{\theta}  is pre-trained using mccallum-normal/biased








To train our SSM-Net, , we used a sub-set of 695 tracks from the labeled dataset Harmonix [15].
To train the unsupervised metric learning approach described in [6], we used a large unlabeled dataset from YouTube of 26.000 tracks from various genres.The evaluation is performed on RWC-Pop [16] labeled with AIST annotations [17]).




In Figure 2 [Left], we give an example of the ssm  \mathbf{\hat{S}}_{ij}^{\theta}  obtained using the embeddings  \mathbf{e}^{\theta}  learned by the most representative approaches.
On this example, ssmnet gives the  \mathbf{\hat{S}}_{ij}^{\theta}  with the highest contrast and the closest to the ground-truth. It gets a small  \mathcal{L} =0.15 and a high AUC=0.81.




In Figure 2 [Right], we represent the box-plots of  \mathcal{L}  and AUC considering all tracks of RWC-Pop.
As one can see, the SSM-net approach leads to the lowest  \mathcal{L} .
However McCallum leads to a higher AUC than SSM-Net.
We therefore combine the SSM-Net training with a McCallum pre-training.
This then leads to both a low  \mathcal{L}  and a high AUC .
This is the approach we will develop in the future.








References



      
[1]

J. Foote, “Automatic audio segmentation using a measure of audio novelty,” in
Proc. of IEEE ICME (International Conference on Multimedia and Expo),
New York City, NY, USA, 2000.



      
[2]

M. Müller, N. Jiang, and P. Grosche, “A robust fitness measure for
capturing repetitions in music recordings with applications to audio
thumbnailing,” Audio, Speech and Language Processing, IEEE
Transactions on, vol. 21, no. 3, pp. 531–543, 2013.



      
[3]

K. Ullrich, J. Schlüter, and T. Grill, “Boundary Detection in Music
Structure Analysis using Convolutional Neural Networks,” in
Proc. of ISMIR (International Society for Music Information
Retrieval), Taipei, Taiwan, 2014.



      
[4]

T. Grill and J. Schlüter, “Music Boundary Detection Using Neural
Networks on Combined Features and Two-Level Annotations,” in
Proc. of ISMIR (International Society for Music Information
Retrieval), Malaga, Spain, 2015.



      
[5]

A. Cohen-Hadria and G. Peeters, “Music Structure Boundaries Estimation
Using Multiple Self-Similarity Matrices as Input Depth of
Convolutional Neural Networks,” in AES International Conference
on Semantic Audio, Erlangen, Germany, June, 22–24, 2017.



      
[6]

M. C. McCallum, “Unsupervised Learning of Deep Features for Music
Segmentation,” in Proc. of IEEE ICASSP (International Conference on
Acoustics, Speech, and Signal Processing), Brighton, UK, May 2019.



      
[7]

J.-C. Wang, J. B. L. Smith, W.-T. Lu, and X. Song, “Supervised metric learning
for music structure features,” in Proc. of ISMIR (International
Society for Music Information Retrieval), Online, November, 8–12 2021.



      
[8]

F. Schroff, D. Kalenichenko, and J. Philbin, “FaceNet: A unified embedding
for face recognition and clustering,” in 2015 IEEE Conference on
Computer Vision and Pattern Recognition (CVPR), Jun. 2015, pp.
815–823, iSSN: 1063-6919.



      
[9]

B. McFee, C. Raffel, D. Liang, D. P. Ellis, M. McVicar, E. Battenberg, and
O. Nieto, “librosa: Audio and music signal analysis in python,” in
Proceedings of the 14th python in science conference, vol. 8, 2015.



      
[10]

S. Böck and M. Schedl, “Enhanced beat tracking
with context aware neural networks,” in Proc.
of DAFx (International Conference on Digital Audio Effects), Paris, France,
2011.



      
[11]

S. Böck, F. Korzeniowski, J. Schlüter, F. Krebs, and G. Widmer,
“madmom: a new Python Audio and Music Signal Processing Library,” in
Proceedings of the 24th ACM International Conference on Multimedia,
Amsterdam, The Netherlands, 2016.



      
[12]

G. Klambauer, T. Unterthiner, A. Mayr, and S. Hochreiter, “Self-normalizing
neural networks,” in Proceedings of the 31st International Conference
on Neural Information Processing Systems, ser. NIPS’17. Red Hook, NY, USA: Curran Associates Inc., 2017, pp.
972–981.



      
[13]

Y. Wu and K. He, “Group normalization,” International Journal of
Computer Vision, vol. 128, pp. 742–755, 2019.



      
[14]

A. Defazio and S. Jelassi, “Adaptivity without Compromise: A
Momentumized, Adaptive, Dual Averaged Gradient Method for
Stochastic Optimization,” arXiv:2101.11075 [cs, math], Apr. 2021.
[Online]. Available: http://arxiv.org/abs/2101.11075



      
[15]

O. Nieto, M. McCallum, M. E. P. Davies, A. Robertson, A. Stark, and E. Egozy,
“The Harmonix Set: Beats, Downbeats, and Functional Segment
Annotations of Western Popular Music,” in Proc. of ISMIR
(International Society for Music Information Retrieval), Delft, The
Netherlands, 2019.



      
[16]

M. Goto, “Development of the RWC Music Database,” Proc. of ICA
(18th International Congress on Acoustics), 2004.



      
[17]

——, “Aist annotation for the rwc music database,” in Proc. of ISMIR
(International Society for Music Information Retrieval), Victoria, BC,
Canada, 2006, pp. pp.359–360.



    




  - rev_ev_6a63138e687d3cff64533f30 · wrk_cc87cd8ae12c69417c235064 · parsed_8ae107ef664ca45edcb35d68 [0, 8000): 
RPPNet: Perceptually-Grouped Rhythm-Pitch Primitives for Long-Term Structure Melody Generation via Boundary-Aware Modeling


Abstract

    
Existing symbolic music generation models typically use bars as the basic structural unit. However, human perception of musical phrases often does not align with notated bar lines, leading to long-term structural fragmentation. This paper proposes RPPNet—a two-stage deep learning architecture with variable structural boundaries. It first generates variable-length Rhythm-Pitch Primitive (RPP) sequences, where each RPP encodes note count, rhythm, and contour; then decodes the RPP sequences into concrete notes. The grouping of RPPs is automatically derived from acoustic cues, auditory inertia, and similarity perception based on music psychology. Experiments show that melodies generated by RPPNet are superior in both long-term structure and musicality, with significant improvements across all subjective evaluation dimensions. Ablation studies confirm that the performance gain stems from the structural correctness of the psychological representation, rather than from model capacity. This work offers an interdisciplinary perspective for music generation, integrating music theory, computational modeling, and music psychology.

  










1 Introduction



Symbolic melody generation is a core direction of generative AI in art [1]. In recent years, text-to-audio models have achieved notable results and can generate complete songs, yet they do not allow fine-grained user control [2, 3, 4]. Symbolic music, in contrast, enables precise control over melody, harmony, and other elements, holding a central position in human-AI co-creation. Consequently, this direction continues to attract significant attention from both academia and industry [5].




In recent years, researchers have drawn on language models from natural language processing to capture long-term dependencies in music and achieve structured melody generation. Such methods offer an end-to-end framework, excellent representation learning ability, and the potential to generate sequences of arbitrary length. They require no hand-crafted domain rules and can automatically extract knowledge from large-scale data; their effectiveness has been validated across multiple disciplines [6, 7, 8, 9, 10].




However, long-term structure modeling in symbolic music remains challenging [11, 12, 13]. Existing methods operate within linear sequence frameworks where attention mechanisms capture long-range token correlations yet fail to learn explicit associations between non-adjacent but functionally similar structural units; meanwhile, this task requires integrating music theory, computational modeling, psychology, and neuroscience [14]. Both factors jointly constrain effective learning of hierarchical logic, biasing models toward local statistical patterns and limiting long-term structure generation quality.




Recent works integrate computational modeling with music theory to improve long-term coherence through explicit structural boundaries and thematic features, such as Museformer [15] with its hierarchical attention mechanism, Theme Transformer [16] with thematic material retrieval, and MELONS [17] and PopMNet [18] with graph-structured thematic variation encoding. However, these methods rely on fixed bar-level units. Psychological evidence shows that listeners perceive structural boundaries through acoustic cues, auditory inertia, and similarity-based grouping [19, 20, 21], rather than fixed metric segmentation. This mismatch hinders listeners’ perceptual grouping of the generated structure, thereby reducing overall musical coherence.




To address this problem, we propose a hierarchical melody generation framework, RPPNet11
            1
            
            
          The source code is available at: https://github.com/Kreuzter0421/RPPNet-PyTorch.git. It is based on an autoregressive architecture and splits generation into an RPP-level generation stage and a Note-level generation stage. Both stages use a Transformer encoder-decoder [22].




Drawing on music theory and cognitive psychology, we use three perceptual dimensions—acoustic cues, auditory inertia, and similarity relations—and rhythmic structure analysis [20, 23, 24] to design a heuristic algorithm. This algorithm represents a melody as a sequence of non-equidistant rhythm-pitch primitives (RPPs).




The RPP-level stage employs decoupled serial prediction for autoregressive RPP generation, constructing long-term structure; the Note-level stage decodes RPPs into MIDI notes via time-scale expansion mapping. Unlike bar-based approaches (e.g., Museformer, MELONS), RPPNet replaces fixed bars with perceptually-driven flexible grouping units—the first hierarchical model to do so, grounded in psychological evidence that phrase boundaries often misalign with notated bar lines.




Our contributions are as follows:


1. 

We propose RPPNet, a two-stage hierarchical framework with a novel perception-driven structural representation. It replaces fixed bar-level boundaries with flexible rhythm-pitch primitives grouped by acoustic cues, auditory inertia, and similarity perception.




2. 

We propose an automatic grouping algorithm that derives structural boundaries without explicit annotations. Controlled ablations demonstrate that performance gains stem from perceptual grouping principles rather than model capacity.




3. 

The proposed time-scale expansion mapping bridges discrete RPP events and continuous Note-level generation, with decoupled serial prediction ensuring strict alignment between generated notes and the RPP sequences.




4. 

Experimental results show that RPPNet outperforms existing baselines in long-term structural coherence and musicality.










2 Related Work



2.1 Long Sequence Symbolic Music Generation



Symbolic music generation performs algorithmic composition by modeling discrete musical events, encoded in formats including MIDI, MusicXML, and ABC notation.Early research focused on local sequential dependency modeling: N-gram Markov chains predict the next event based on joint preceding events [25], yet can only capture short-range dependencies and fail to model deep hierarchical structures. HMM introduce latent states to implicitly control token distributions [26, 27], while dynamic Bayesian networks further explicitly model deep dependencies [28].




In recent years, deep neural network generative models have achieved significant advances in symbolic music. From RNNs [29], VAEs [30], and GANs [31], to Transformers [32, 33, 34], modeling capabilities have steadily increased. However, the quadratic complexity of Transformer self-attention, compounded by the long sequence nature of symbolic music, poses severe challenges for modeling dependencies spanning hundreds of bars.




This challenge stems from standard tokenization strategies, where a single piece can reach thousands to tens of thousands of tokens [35], severely weakening long-term dependency modeling [36, 37]. Even when subsequent studies introduce compound tokens (e.g., Compound Word [38], Octuple [39]) to compress sequence length, models still struggle to capture thematic repetition and variation spanning dozens of bars—the core difficulty of long-term structure modeling.






2.2 Structure modeling guided by music theory



To address the challenges of long-range structural modeling in music, researchers have attempted to incorporate music theory priors into model design to guide globally coherent generation. The relevant methods can be grouped into three categories.




Structure-aware attention: Optimizing attention distribution to efficiently extract musical structural features. For example, Museformer [15] combines fine- and coarse-grained attention to capture bar-level structure; HAT [40] builds a harmony-aware hierarchical Transformer, using harmonic progressions to guide long-range dependency modeling.




Extern
  - rev_ev_76bc5f11c0bac24a49c71dac · wrk_cc87cd8ae12c69417c235064 · parsed_8ae107ef664ca45edcb35d68 [8000, 16000): al structural prior injection: Explicitly introducing boundary or thematic features to constrain the generation process. Ref. [41] uses segmentation modules and multi-scale attention to inject structural boundary information, aiding long-form generation; Theme Transformer [16] takes retrieved thematic material as a conditional sequence to enhance cross-segment thematic consistency.




Hierarchical modeling and task decomposition: break long sequence generation into multi-level subtasks for globally controllable structure. MusicFramework [42] captures repetitive patterns via hierarchical representations to support multi-level abstract melody generation; TM-CGAN [43] explicitly models themes with a VAE-CGAN hybrid architecture, balancing global coherence and local variation; PhraseLDM [36] performs non-autoregressive generation in a phrase-level latent space to yield 128-bar multi-track music, alleviating long-term structure fragmentation. PopMNet [18] models internal dependencies via chord-melody graphs, while MELONS[17] combines bar-level relational graphs with GraphRNN and Transformer for long-term structure modeling.




However, these methods all lack perceptual grounding in structural segmentation. Neither explicit bar-level splitting nor implicit attention-based partitioning can capture the diversity and perceptual uncertainty of phrase boundaries, leading to structural degradation in long-term generation. Developing perceptually grounded, compact structural units for efficient structure-aware long-term structure modeling remains a core challenge.






2.3 Perceptual Theories of Musical Structure



The challenge of modeling long-range structure in symbolic music [11, 12, 13] stems from the highly structured intrinsic nature of music: its elements are organized according to certain structural frameworks and expressed in human-understandable ways [14]. This framework exhibits significant multi-dimensional characteristics [44, 45, 46], encompassing not only basic components such as harmony and phrases but also interweaving cognitive organizational principles like similarity perception [21], making the analysis and modeling of its internal logic highly complex [47].




Music psychology research shows that structural perception relies primarily on three mechanisms: (1) acoustic cues—using changes in intensity, pitch, duration, timbre, etc. to mark structural boundaries [20]; (2) auditory inertia—based on the establishment and fulfillment of expectations for musical events [19]; (3) similarity perception—associating structural elements through motivic repetition and variation [21]. Together, these mechanisms reveal the hierarchical and theme-driven nature of musical structure.




Deliege [20] validated the psychological effectiveness of grouping preference rules, confirming that acoustic changes in intensity and pitch serve as core cues for perceiving structural boundaries. Cooper and Meyer [19] identified auditory inertia as the organizing force of musical rhythm: listeners perceive continuous sound as a dynamic structure based on psychological expectations, where deviations such as syncopation and rests create tension. Lamont and Dibben [21] demonstrated through cross-genre listening experiments that similarity judgments rely primarily on surface features such as texture and pitch contour rather than deep structural assumptions, exhibiting significant contextual dependence.




Traditional music modeling is mostly based on note- or bar-level granularity, which hardly aligns with the actual mechanisms of structural perception. Drawing on the above psychological findings, this paper proposes a heuristic algorithm that automatically analyzes monophonic melody structure based on acoustic cues, auditory inertia, and similarity perception, and converts it into RPP sequence data.








3 Method



3.1 Heuristic Segmentation of Rhythm-Pitch Primitive



To construct cognitively grounded low-level structural units, we propose a heuristic melody segmentation algorithm that parses melodies into Rhythm-Pitch Primitives (RPPs), each containing at most three notes to carry local boundary information and support RPP-level generation, laying the foundation for subsequent hierarchical modeling.



 Refer to caption 
Figure 1: Example of RPP grouping (excerpt from Hey Jude). Colored legends indicate rhythmic types; black arrows denote melodic contour direction.


Primitives are defined by rhythmic patterns (five categories, e.g., iambic) and pitch contours (ascending, descending, etc.), as illustrated in Figure 1; evolutionary relationships between adjacent primitives are encoded via multi-hot vectors. Grouping employs dynamic programming to maximize the cumulative structural weight  W(\cdot) 22
              2
              
              
            The complete formalization of  W(\cdot)  is available in the repository mentioned above. of the parsed sequence (Algorithm 1), where  W(\cdot)  scores each note based on its metrical grid position, duration, and syncopation pattern.




Algorithm 1  Dynamic Programming for RPP Grouping


              0:
              
             Note sequence  P_{1:L} , Weight function  W(\cdot) 




              0:
              
             Optimal RPP list  \mathcal{R} 




              1:
              
             if  L\leq 3  then






              2:
              
              return   \{\text{MakeRPP}(P_{1:L})\} 




              3:
              
             end if



              4:
              
              dp[0]\leftarrow 0 ,   dp[1\dots L]\leftarrow-\infty 




              5:
              
              path[0\dots L]\leftarrow\emptyset 




              6:
              
             for  i=1  to  L  do






              7:
              
               k^{*}\leftarrow\arg\max_{1\leq k\leq 3}\{dp[i-k]+W(P_{i-k+1:i})\} 




              8:
              
               dp[i]\leftarrow dp[i-k^{*}]+W(P_{i-k^{*}+1:i}) 




              9:
              
               path[i]\leftarrow path[i-k^{*}]\cup\{k^{*}\} 




              10:
              
             end for



              11:
              
              \mathcal{R}\leftarrow\emptyset ,   idx\leftarrow 1 




              12:
              
             for  k\in path[L]  do






              13:
              
               \mathcal{R}\leftarrow\mathcal{R}\cup\{\text{MakeRPP}(P_{idx:idx+k-1})\} 




              14:
              
               idx\leftarrow idx+k 




              15:
              
             end for



              16:
              
             return   \mathcal{R} 









3.2 Hierarchical Sequence Representation



To overcome self-attention dilution in long sequences [15], we propose a hierarchical generation architecture that strictly decouples the RPP-level and Note-level.




3.2.1 RPP-Level Representation



We model the global structure as a sequence of Rhythm-Pitch Primitives. The sequence is  \mathcal{V}=\{v_{1},\dots,v_{T}\} . Each unit is explicitly defined as  v_{i}=\{b_{i},p_{i},d_{i},r_{i},m_{i}\} , where  b_{i} ,  p_{i} , and  d_{i}  denote the measure index, metrical position, and duration respectively. The rhythmic pattern  r_{i}  and melodic contour  m_{i}  characterize the motif. This abstraction achieves significant temporal downsampling, enabling efficient identification of form development without external priors.






3.2.2 Note-Level Representation



To realize the RPP-level representation as Note-level outputs, we define a note sequence  \mathcal{U}=\{u_{1},\dots,u_{K}\}  mapping to final MIDI events. Each unit  u_{j}=\{b_{j},p_{j},d_{j},n_{j}\}  shares the aforementioned temporal grid, while  n_{j}  explicitly defines the absolute pitch.






3.2.3 Compound Word Embedding Strategy



Extending the Compound Word parallel fusion concept [48], the discrete attributes within  v_{i}  and  u_{j}  are independently mapped into dense vectors at each time step. These vector
  - rev_ev_ee32c0f8576c214f450bc32c · wrk_cc87cd8ae12c69417c235064 · parsed_8ae107ef664ca45edcb35d68 [16000, 24000): s are subsequently aggregated into a unified hidden representation via concatenation and linear projection.








3.3 Model



As shown in Figure 2, our two-stage hierarchical generation framework decouples melody construction into RPP-level structural planning and Note-level instantiation. This multi-resolution temporal representation effectively addresses the semantic disparity between abstract structural development and Note-level symbolic generation.




Figure 2: The architecture of the proposed two-stage hierarchical generation framework. Melody construction is strictly decoupled into RPP-level structural planning and Note-level note instantiation. The dashed box details the decoupled serial prediction mechanism deployed at the output end.


3.3.1 RPP-Level Generation



The RPP-level structural module aims to generate a long-term framework guiding musical development, featuring a standard Transformer encoder-decoder architecture as its core [34].




While employing compound representation inputs to compress sequence length, we replace traditional parallel prediction with a decoupled serial prediction mechanism at the output, highlighted by the dashed box in Figure 2. Given historical context features  \mathbf{h}_{<t}  at time step  t , the joint probability of primitive  v_{t}  is strictly decoupled into the marginal probability of temporal position  pos_{t}  and conditional probabilities of detailed attributes, formulated in Eqn (1):




	
 P(v_{t}|\mathbf{h}_{<t})=P(pos_{t}|\mathbf{h}_{<t})\cdot P(d_{t},r_{t},m_{t}|\mathbf{h}_{<t},pos_{t}) 	
	
(1)	


The model first predicts  pos_{t}  solely from  \mathbf{h}_{<t} . This position representation is subsequently mapped into a temporal prior embedding and concatenated with  \mathbf{h}_{<t} , enabling the joint prediction of duration, rhythmic pattern, and melodic contour under explicit temporal constraints.






3.3.2 Note-Level Generation



The Note-level module decodes the RPP sequence into concrete note events via a Transformer encoder-decoder [34]. We construct a time-scale expansion mapping that bridges discrete RPP events and the continuous note-level time axis: for each primitive  i , the absolute onset is computed as  T_{start}=b_{i}\times\mathcal{R}_{bar}+p_{i} , and its hidden state  \mathbf{h}_{i}  is broadcast across all grid steps within  [T_{start},T_{start}+d_{i}) . This allows the decoder to attend to structural memory via cross-attention, ensuring strict alignment between output notes and the RPP-level skeleton.










4 Experiment



4.1 Dataset



We adopt the MelodyNet dataset [49], comprising over 300,000 MIDI melodies from FreeMIDI, HookTheory, BitMIDI, MuseScore, KernScores, and Kunstderfuge. After removing non-melody tracks and incomplete data, 274,300 melodies remain, split into train/validation/test sets at a ratio of  18:1:1 .






4.2 Compared Models



To evaluate the structural awareness of RPPNet, we select two representative baseline models, human-composed melodies, and two framework variants to validate the specific contribution of the proposed heuristic RPP grouping:


• 

Museformer [15]: A long-sequence music generation model with fine- and coarse-grained attention.




• 

MELONS [17]: A graph-sequence architecture that models bar-level chord and melodic contours via line graphs to condition token generation.




• 

RPPNet-Real: A variant using ground-truth RPP sequences as RPP-level input, representing the theoretical ceiling of Note-level generation.




• 

RPPNet-Random-Grouped: An ablation baseline replacing heuristic RPP grouping with random segmentation while maintaining architectural consistency and length distribution alignment.





We select Museformer [15] and MELONS [17] as primary baselines, as both exemplify fixed bar-level structural modeling — the exact assumption our work relaxes. MelodyGLM [49] is excluded because its pretrain-finetune paradigm confounds structural boundary design with large-scale pretraining. PhraseLDM [36] is excluded as it requires explicit phrase-level annotations unavailable in MelodyNet. Our ablation baseline RPPNet-Random-Grouped isolates the contribution of perceptual semantics from mere variable-length grouping, yielding a clean controlled comparison: fixed-bar (Museformer, MELONS) vs. perceptually-grouped variable-length (RPPNet) vs. randomly-grouped variable-length (ablation).






4.3 Experiment Setup



4.3.1 Objective Metrics



To validate the effectiveness of RPP grouping, we construct a random-grouping baseline (Random-Grouped) that preserves the length distribution of the RPP training set via random sampling while removing structural semantics.




Following Museformer [15], we adopt Perplexity (PPL) and Structural Error (SE) as objective metrics. This alignment isolates the effect of structural representation choice from metric selection bias. PPL requires a consistent vocabulary across models, so Museformer and MELONS are excluded from the objective comparison. We also note growing evidence questioning the perceptual validity of conventional symbolic music objective metrics [50].




We further verify the RPP-level generator’s learning of underlying distributions by comparing attribute statistics between ground-truth and generated RPP sequences.






4.3.2 Subjective Metrics



Following [49], we conduct a subjective listening test with 15 paid participants (7 with musical background, 8 without) rating generated melodies on a 10-point scale (1–-10). All models are trained from scratch, yielding 50 32-bar melodies evaluated across five configurations—RPPNet, RPPNet-Real, RPPNet-Random-Grouped, Museformer, and MELONS—alongside 10 human-composed references from the test set.




Participants were asked to rate each melody on a scale of 1–10 (lowest to highest) along the following four dimensions:


• 

Coherence: Is the melody fluent, pleasant, and engaging?




• 

Rhythmicity: Does the melody exhibit a regular metric pattern and appropriate use of rests?




• 

Structure: Does the melody display clear structural features, such as reasonable repetition and motivic development?




• 

Overall Impression: A holistic evaluation of the melody.








We select Museformer [15] and MELONS [17] as primary baselines, both representing fixed bar-level structural modeling that our work relaxes. MelodyGLM [49] is excluded as its pretrain-finetune paradigm introduces a confounding variable unrelated to boundary design. PhraseLDM [36] is excluded due to its reliance on explicit phrase annotations unavailable in MelodyNet. The ablation baseline RPPNet-Random-Grouped isolates perceptual semantics from variable-length grouping alone, enabling a controlled comparison across fixed-bar, perceptually-grouped, and randomly-grouped conditions.










5 Result






Model	
Coherence	
Rhythmicity	
Structure	
Overall	


Human	
7.29  \pm  0.74∗∗	
7.36  \pm  0.68∗∗	
7.45  \pm  0.82∗∗	
7.47  \pm  0.79∗∗	




RPPNet (Ours)	
6.61  \pm  0.71	
6.61  \pm  0.69	
6.77  \pm  0.73	
6.69  \pm  0.68	


RPPNet-Real	
6.61  \pm  0.85	
6.59  \pm  0.83	
6.51  \pm  0.98	
6.61  \pm  0.87	


RPPNet-Rnd-Grp	
5.99  \pm  0.62∗∗∗	
6.08  \pm  0.54∗∗	
6.01  \pm  0.64∗∗∗	
6.09  \pm  0.66∗∗	


Museformer [15]	
5.81  \pm  0.54∗∗∗	
5.62  \pm  0.53∗∗∗	
5.57  \pm  0.58∗∗∗	
5.73  \pm  0.54∗∗∗	


MELONS [17]	
5.39  \pm  0.69∗∗∗	
5.33  \pm  0.66∗∗∗	
5.31  \pm  0.76∗∗∗	
5.30  \pm  0.77∗∗∗	



Table 1: Results of the subjective evaluation. Scores are presented as Mean  \pm  Standard Deviation. Asterisks denote significant differences compared to our proposed RPPNet ( {}^{**}p<0.01 ,  {}^{***}p<0.001 ). “Overall” denotes the overall musical impression.





Attribute / Pattern	
Real (%)	
Generated (%)	


Note Group	
	
	


One note	
12.26	
10.61	


Two notes	
36.25	
40.41	


Three notes	
51.49	
48.98	


Rhythm Pattern	
	
	


(0,)	
7.74	
8.43	


(1,)	
4.51	
2.19	


(0, 1)	
14.29	
29.83	


(1, 0)	
21.96	
10.57	


(0, 0, 1)	
14.14	
16.31	


(0, 1, 0)	
17
  - rev_ev_f1a1c40e66f8ffef3744adfb · wrk_cc87cd8ae12c69417c235064 · parsed_8ae107ef664ca45edcb35d68 [24000, 32000): .72	
17.18	


(1, 0, 0)	
19.64	
15.49	


Melodic Contour	
	
	


Descending	
15.47	
15.15	


Ascending	
13.18	
18.19	


Stationary	
7.60	
7.06	


Cont. Descending	
7.68	
6.83	


Cont. Ascending	
7.26	
6.28	


Cont. Stationary	
6.32	
3.25	


Down then Up	
8.93	
8.91	


Up then Down	
10.11	
8.15	


Stay then Up	
2.85	
4.46	


Stay then Down	
3.30	
3.98	


Down then Stay	
2.51	
3.74	


Up then Stay	
2.54	
3.39	


Single Note	
12.26	
10.61	



Table 2: Detailed statistical distributions of note density, rhythm pattern, and melodic contour across real and generated datasets.





Model	
PPL  \downarrow 	
SE  \downarrow 	




RPPNet (Ours)	
2.21	
0.0132  \pm  0.0013	


RPPNet-Random-Grouped	
2.36	
0.0175  \pm  0.0008	



Table 3: Results of the objective evaluation in the ablation study. SE denotes the structural entropy of Rhythmic Pattern Primitives (RPPs). The best results are highlighted in bold.


5.1 Statistic Analysis



To quantify RPP-level distributional fidelity, we statistically compare real and generated attribute distributions, yielding a Pearson correlation of  92.19\%  across 23 categories (Table 2). Dimension-level analysis reveals strong alignment in note group ( r=0.98 ) and melodic contour ( r=0.90 ), while rhythm pattern shows the largest gap ( r=0.44 ), primarily due to over-generation of iambs (0,1:  +15.5\% ) and under-generation of trochees (1,0:  -11.4\% ). These results suggest the model effectively captures note grouping and pitch contour structure, while rhythmic pattern fidelity remains the primary direction for improvement.






5.2 Ablation Study



To validate the effectiveness of heuristic RPP grouping, we construct a random-grouping ablation baseline (Random-Grouped) within the RPPNet framework with aligned length distribution. Objective metrics (Table 3) show that standard RPPNet ( PPL=2.21 ,  SE=0.0132 ) outperforms Random-Grouped (2.36, 0.0175).




Subjective evaluation (Table 1) further reveals that Random-Grouped exhibits significant degradation across all dimensions upon removing heuristic grouping: coherence (5.99, p<0.001), rhythmic quality (6.08,  p<0.01 ), structural quality (6.01,  p<0.001 ), and overall impression (6.09,  p<0.01 ). This demonstrates that the structural semantics captured by heuristic grouping are critical for melodic coherence and motif organization.




Meanwhile, standard RPPNet and RPPNet-Real (ground-truth RPP input) show no significant difference in coherence (6.61 vs. 6.61,  p=1.00 ), rhythmic quality (6.61 vs. 6.59,  p=0.93 ), or overall impression (6.69 vs. 6.61,  p=0.55 ), with structural quality also approaching non-significance (6.77 vs. 6.51,  p=0.08 ). This suggests that the RPP-level generator of RPPNet possesses strong distribution fitting capabilities, corroborating the findings from statistical experiments.






5.3 Comparison with Previous Models



Table 1 presents the subjective ratings and significance tests against baselines. Human-composed melodies score 7.47 overall as the reference ceiling. RPPNet achieves an overall impression of 6.69, significantly outperforming Museformer (5.73,  p<0.001 ) and Melons (5.30,  p<0.001 ). The advantage is most pronounced in structural quality: RPPNet (6.77) exceeds Museformer (5.57,  p<0.001 ) and MELONS (5.31,  p<0.001 ) by 1.20 and 1.46 points, respectively, demonstrating that explicit hierarchical structural modeling effectively enhances the organization of long-term structure.








6 Discussion



This work integrates music-psychological principles with music theory to propose RPPNet, a perception-driven structural representation for melody generation that transcends fixed bar-level boundaries through hierarchical decoupled generation. Experiments confirm that this framework significantly outperforms existing baselines in long-term structural coherence and overall musicality.




These results demonstrate that perception-driven grouping significantly outperforms fixed bar-level representations. Ablation experiments reveal that performance gains stem from the proper encoding of perceptual grouping principles—merely breaking bar isometry without respecting perceptual rules yields no benefit.




Although RPPNet significantly outperforms existing baselines, a quality gap remains compared to human compositions (overall  7.47vs.6.69 ), likely attributable to the distributional mismatch in rhythmic patterns (Pearson  r=0.44 ). Closing this gap is the central challenge going forward.




Future work will proceed along three directions: (1) hybrid data-driven and rule-driven structural strategies; (2) introducing micro-macro feedback mechanisms where Note-level generation revises RPP-level structure; and (3) extending this representation to polyphonic music and accompaniment generation, evaluating its capability under complex musical textures.






References



[1]
S. Ji, X. Yang, and J. Luo (2023)

A survey on deep learning for symbolic music generation: Representations, algorithms, evaluations, and challenges.

ACM Computing Surveys 56 (1), pp. 1–39.

Cited by: §1.


[2]
J. Copet, F. Kreuk, I. Gat, T. Remez, D. Kant, G. Synnaeve, Y. Adi, and A. Défossez (2023)

Simple and controllable music generation.

Advances in neural information processing systems 36, pp. 47704–47720.

Cited by: §1.


[3]
J. Liang, H. Zhang, H. Liu, Y. Cao, Q. Kong, X. Liu, W. Wang, M. D. Plumbley, H. Phan, and E. Benetos (2024)

WavCraft: audio editing and generation with large language models.

In ICLR 2024 Workshop on LLM Agents,

External Links: Link

Cited by: §1.


[4]
H. Liu, Z. Chen, Y. Yuan, X. Mei, X. Liu, D. Mandic, W. Wang, and M. D. Plumbley (2023)

Audioldm: Text-to-audio generation with latent diffusion models.

arXiv preprint arXiv:2301.12503.

External Links: 2301.12503

Cited by: §1.


[5]
J. Briot and F. Pachet (2020)

Deep learning for music generation: challenges and directions.

Neural Computing and Applications 32 (4), pp. 981–993.

Cited by: §1.


[6]
H. C. Anna, V. Ashish, U. Jakob, S. Ian, H. Curtis, S. Noam, D. Monica, E. Douglas, et al. (2018)

Music transformer: Generating music with long-term structure.

arXiv preprint.

Cited by: §1.


[7]
J. Jumper, R. Evans, A. Pritzel, T. Green, M. Figurnov, O. Ronneberger, K. Tunyasuvunakool, R. Bates, A. Žídek, A. Potapenko, et al. (2021)

Highly accurate protein structure prediction with AlphaFold.

nature 596 (7873), pp. 583–589.

Cited by: §1.


[8]
N. Li, S. Liu, Y. Liu, S. Zhao, and M. Liu (2019)

Neural speech synthesis with transformer network.

In Proceedings of the AAAI Conference on Artificial Intelligence,

Vol. 33, pp. 6706–6713.

Cited by: §1.


[9]
P. Schwaller, B. Hoover, J. Reymond, H. Strobelt, and T. Laino (2021)

Extraction of organic chemistry grammar from unsupervised learning of chemical reactions.

Science Advances 7 (15), pp. eabe4166.

Cited by: §1.


[10]
J. M. J. Valanarasu, P. Oza, I. Hacihaliloglu, and V. M. Patel (2021)

Medical transformer: Gated axial-attention for medical image segmentation.

In International Conference on Medical Image Computing and Computer-Assisted Intervention,

pp. 36–46.

Cited by: §1.


[11]
F. Carnovalini and A. Rodà (2020)

Computational creativity and music generation systems: An introduction to the state of the art.

Frontiers in Artificial Intelligence 3, pp. 14.

Cited by: §1,
§2.3.


[12]
Y. Ma, A. Øland, A. Ragni, B. M. Del Sette, C. Saitis, C. Donahue, C. Lin, C. Plachouras, E. Benetos, E. Shatri, et al. (2024)

Foundation models for music: A survey.

arXiv preprint arXiv:2408.14340.

External Links: 2408.14340

Cited by: §1,
§2.3.


[13]
Z. Yin, F. Reuben, S. Stepney, and T. Collins (2023)

Deep learning’s shallow gains: A comparative evaluation of algorithms for automatic music generation.

Machine Learning 112 (5), pp. 1785–1822.

Cited by: §1,
§2.3.


[14]
R. Bader (2018)

Springer handbook of systematic musicology.

 Springer.

Cited by: §1,
§2.3.


[15]
B. Yu, P. Lu, R. Wang, W. Hu, X. Tan, W. Ye, S. Zhang, T. Qin, an
  - rev_ev_4133171678fe39c0a7cbffd0 · wrk_cc87cd8ae12c69417c235064 · parsed_8ae107ef664ca45edcb35d68 [32000, 40000): d T. Liu (2022)

Museformer: Transformer with fine-and coarse-grained attention for music generation.

Advances in neural information processing systems 35, pp. 1376–1388.

Cited by: §1,
§2.2,
§3.2,
1st item,
§4.2,
§4.3.1,
§4.3.2,
Table 1.


[16]
Y. Shih, S. Wu, F. Zalkow, M. Müller, and Y. Yang (2022)

Theme transformer: Symbolic music generation with theme-conditioned transformer.

IEEE Transactions on Multimedia 25, pp. 3495–3508.

Cited by: §1,
§2.2.


[17]
Y. Zou, P. Zou, Y. Zhao, K. Zhang, R. Zhang, and X. Wang (2022)

Melons: generating melody with long-term structure using transformers and structure graph.

In ICASSP 2022-2022 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP),

pp. 191–195.

Cited by: §1,
§2.2,
2nd item,
§4.2,
§4.3.2,
Table 1.


[18]
J. Wu, X. Liu, X. Hu, and J. Zhu (2020)

PopMNet: Generating structured pop music melodies using neural networks.

Artificial Intelligence 286, pp. 103303.

Cited by: §1,
§2.2.


[19]
G. W. Cooper, G. Cooper, and L. B. Meyer (1963)

The rhythmic structure of music.

 University of Chicago press.

Cited by: §1,
§2.3,
§2.3.


[20]
I. Deliege (1987)

Grouping conditions in listening to music: An approach to Lerdahl & Jackendoff’s grouping preference rules.

Music perception 4 (4), pp. 325–359.

Cited by: §1,
§1,
§2.3,
§2.3.


[21]
A. Lamont and N. Dibben (2001)

Motivic structure and the perception of similarity.

Music Perception 18 (3), pp. 245–274.

Cited by: §1,
§2.3,
§2.3,
§2.3.


[22]
Y. Ren, J. He, X. Tan, T. Qin, Z. Zhao, and T. Liu (2020)

Popmag: Pop music accompaniment generation.

In Proceedings of the 28th ACM International Conference on Multimedia,

pp. 1198–1206.

Cited by: §1.


[23]
J. Edworthy (1985)

Interval and contour in melody processing.

Music Perception 2 (3), pp. 375–388.

Cited by: §1.


[24]
J. Edworthy (1982)

Pitch and contour in music processing..

Psychomusicology: A Journal of Research in Music Cognition 2 (1), pp. 44.

Cited by: §1.


[25]
F. P. Brooks, A. L. Hopkins, P. G. Neumann, and W. V. Wright (1957)

An experiment in musical composition.

IRE Transactions on Electronic Computers (3), pp. 175–182.

Cited by: §2.1.


[26]
P. Mavromatis (2006)

A hidden Markov model of melody production in Greek church chant.

Computing in musicology: a directory of research (14), pp. 93–112.

Cited by: §2.1.


[27]
P. Mavromatis (2009)

HMM Analysis of Musical Structure: Identification of Latent Variables Through Topology-Sensitive Model Selection.

In International Conference on Mathematics and Computation in Music,

pp. 205–217.

Cited by: §2.1.


[28]
K. P. Murphy (2002)

Dynamic bayesian networks: representation, inference and learning.

 University of California, Berkeley.

Cited by: §2.1.


[29]
H. Chu, R. Urtasun, and S. Fidler (2017)

Song From PI: A Musically Plausible Network for Pop Music Generation.

In 5th International Conference on Learning Representations, ICLR 2017, Toulon, France, April 24-26, 2017, Workshop Track Proceedings,

Cited by: §2.1.


[30]
I. V. Serban, A. Sordoni, R. Lowe, L. Charlin, J. Pineau, A. C. Courville, and Y. Bengio (2017)

A Hierarchical Latent Variable Encoder-Decoder Model for Generating Dialogues.

In Proceedings of the Thirty-First AAAI Conference on Artificial Intelligence, February 4-9, 2017, San Francisco, California, USA,  S. Singh and S. Markovitch (Eds.),

pp. 3295–3301.

External Links: Document

Cited by: §2.1.


[31]
L. Yang, S. Chou, and Y. Yang (2017)

MidiNet: A Convolutional Generative Adversarial Network for Symbolic-Domain Music Generation.

In Proceedings of the 18th International Society for Music Information Retrieval Conference, ISMIR 2017, Suzhou, China, October 23-27, 2017,  S. J. Cunningham, Z. Duan, X. Hu, and D. Turnbull (Eds.),

pp. 324–331.

Cited by: §2.1.


[32]
Z. Dai, Z. Yang, Y. Yang, J. G. Carbonell, Q. Le, and R. Salakhutdinov (2019)

Transformer-xl: Attentive language models beyond a fixed-length context.

In Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics,

pp. 2978–2988.

Cited by: §2.1.


[33]
A. Katharopoulos, A. Vyas, N. Pappas, and F. Fleuret (2020)

Transformers are rnns: Fast autoregressive transformers with linear attention.

In International Conference on Machine Learning,

pp. 5156–5165.

Cited by: §2.1.


[34]
A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, and I. Polosukhin (2017)

Attention is all you need.

Advances in neural information processing systems 30.

Cited by: §2.1,
§3.3.1,
§3.3.2.


[35]
N. Fradet, J. Briot, F. Chhel, A. E. F. Seghrouchni, and N. Gutowski (2023)

MidiTok: a python package for midi file tokenization.

arXiv preprint arXiv:2310.17202.

Cited by: §2.1.


[36]
L. Ou and Y. Wang (2025)

PhraseVAE and PhraseLDM: Latent Diffusion for Full-Song Multitrack Symbolic Music Generation.

CoRR abs/2512.11348.

External Links: 2512.11348,
Document

Cited by: §2.1,
§2.2,
§4.2,
§4.3.2.


[37]
N. Fradet, N. Gutowski, F. Chhel, and J. Briot (2023)

Byte pair encoding for symbolic music.

In Proceedings of the 2023 conference on empirical methods in natural language processing,

pp. 2001–2020.

Cited by: §2.1.


[38]
S. Wu and Y. Yang (2020)

The Jazz Transformer on the Front Line: Exploring the Shortcomings of AI-composed Music through Quantitative Measures.

In Proceedings of the 21th International Society for Music Information Retrieval Conference, ISMIR 2020, Montreal, Canada, October 11-16, 2020,  J. Cumming, J. H. Lee, B. McFee, M. Schedl, J. Devaney, C. McKay, E. Zangerle, and T. de Reuse (Eds.),

pp. 142–149.

Cited by: §2.1.


[39]
M. Zeng, X. Tan, R. Wang, Z. Ju, T. Qin, and T. Liu (2021)

Musicbert: Symbolic music understanding with large-scale pre-training.

In Findings of the Association for Computational Linguistics: ACL-IJCNLP 2021,

pp. 791–800.

Cited by: §2.1.


[40]
X. Zhang, J. Zhang, Y. Qiu, L. Wang, and J. Zhou (2022)

Structure-enhanced pop music generation via harmony-aware learning.

In Proceedings of the 30th ACM International Conference on Multimedia,

pp. 1204–1213.

Cited by: §2.2.


[41]
G. Wu, S. Liu, and X. Fan (2023)

The power of fragmentation: a hierarchical transformer model for structural segmentation in symbolic music generation.

IEEE/ACM Transactions on Audio, Speech, and Language Processing 31, pp. 1409–1420.

Cited by: §2.2.


[42]
S. Dai, Z. Jin, C. Gomes, and R. B. Dannenberg (2021)

Controllable deep melody generation via hierarchical music structure representation.

In Proceedings of the 22nd International Society for Music Information Retrieval Conference, ISMIR 2021, Online, November 7-12, 2021,  J. H. Lee, A. Lerch, Z. Duan, J. Nam, P. Rao, P. van Kranenburg, and A. Srinivasamurthy (Eds.),

pp. 143–150.

Cited by: §2.2.


[43]
F. Jin, P. Li, and X. Wu (2025)

A theme music generation model based on hybrid variational autoencoders and conditional generative adversarial networks.

Engineering Applications of Artificial Intelligence 161, pp. 112131.

Cited by: §2.2.


[44]
A. Forte and S. E. Gilbert (1982)

Introduction to Schenkerian analysis.

(No Title).

Cited by: §2.3.


[45]
S. Koelsch, M. Rohrmeier, R. Torrecuso, and S. Jentschke (2013)

Processing of hierarchical syntactic structure in music.

Proceedings of the National Academy of Sciences 110 (38), pp. 15443–15448.

Cited by: §2.3.


[46]
F. Lerdahl and R. S. Jackendoff (1996)

A Generative Theory of Tonal Music, reissue, with a new preface.

 MIT press.

Cited by: §2.3.


[47]
M. Rohrmeier and P. Rebuschat (2012)

Implicit learning and acquisition of music.

Topics in cognitive science 4 (4), pp. 525–553.

Cited by: §2.3.


[48]
W. Hsiao, J. Liu, Y. Yeh, and Y. Yang (2021)

Compound word transformer: Learning to compose full-song music over dynamic directed hypergraphs.

In Proceedings of the AAAI Conference on Artificial Intelligence,

Vol. 35, pp. 178–186.

Cited by: §3.2.3.


[49]
X. Wu, Z. Huang, K. Zhang, J. Yu, X. Tan, T. Zhang, Z. Wang, and L. Sun (2023)


  - rev_ev_8812a74349cdd7530107837c · wrk_cc87cd8ae12c69417c235064 · parsed_8ae107ef664ca45edcb35d68 [40000, 40403): MelodyGLM: Multi-task Pre-training for Symbolic Melody Generation.

CoRR abs/2309.10738.

External Links: 2309.10738,
Document

Cited by: §4.1,
§4.2,
§4.3.2,
§4.3.2.


[50]
A. Lerch, C. Arthur, N. Bryan-Kinns, C. Ford, Q. Sun, and A. Vinay (2025)

Survey on the evaluation of generative models in music.

ACM Comput. Surv. 58 (4).

External Links: ISSN 0360-0300,
Link,
Document

Cited by: §4.3.1.






  - rev_ev_eb98329e94190cc33dcecc00 · wrk_c72f7907f407515ae3776fc5 · parsed_65baa9774533f297401a450f [0, 8000): 
Efficient Long-Sequence Diffusion Modeling for Symbolic Music Generation



Jinhan Xu*School of Computer Science and Artificial IntelligenceWuhan University of TechnologyWuhan, China 430070

Email: 375370@whut.edu.cn

  
Xing TangSchool of Computer Science and Artificial IntelligenceWuhan University of TechnologyWuhan, China 430070

Email: tangxing@whut.edu.cn

  
Houpeng Yang*School of Computer Science and Artificial IntelligenceWuhan University of TechnologyWuhan, China 430070

Email: houpengyang@whut.edu.cn

  
Haoran ZhangSchool of Computer Science and Artificial IntelligenceWuhan University of TechnologyWuhan, China 430070

Email: 339792@whut.edu.cn

  
Shenghua YuanSchool of Computer Science and Artificial IntelligenceWuhan University of TechnologyWuhan, China 430070

Email: yuanshenghua@whut.edu.cn

  
Jiatao ChenSchool of Computer Science and Artificial IntelligenceWuhan University of TechnologyWuhan, China 430070

Email: 346777@whut.edu.cn

  
Tianming XieSchool of Computer Science and Artificial IntelligenceWuhan University of TechnologyWuhan, China 430070

Email: tianming@whut.edu.cn

  
Jing WangSchool of Computer ScienceHubei University of TechnologyWuhan, China 430068

Email: wangjing@hbut.edu.cn

  
Jiaojiao YuSchool of Information EngineeringHubei University of EconomicsWuhan, China 430205Hubei Key Laboratory of Digital Finance InnovationWuhan, China 430205

Email: jojo@hbue.edu.cn

  
Guangli XiangSchool of Computer Science and Artificial IntelligenceWuhan University of TechnologyWuhan, China 430070glxiang@whut.edu.cn
††thanks: Jinhan Xu and Houpeng Yang are co-first authors.††thanks: Jiaojiao Yu and Xing Tang are the corresponding authors.


Abstract

    
Symbolic music generation is a challenging task in multimedia generation, involving long sequences with hierarchical temporal structures, long-range dependencies, and fine-grained local details. Though recent diffusion-based models produce high quality generations, they tend to suffer from high training and inference costs with long symbolic sequences due to iterative denoising and sequence-length-related costs. To deal with such problem, we put forth a diffusing strategy named SMDIM to combine efficient global structure construction and light local refinement. SMDIM uses structured state space models to capture long range musical context at near linear cost, and selectively refines local musical details via a hybrid refinement scheme. Experiments performed on a wide range of symbolic music datasets which encompass various Western classical music, popular music and traditional folk music show that the SMDIM model outperforms the other state-of-the-art approaches on both the generation quality and the computational efficiency, and it has robust generalization to underexplored musical styles. These results show that SMDIM offers a principled solution for long-sequence symbolic music generation, including associated attributes that accompany the sequences.
We provide a project webpage with audio examples and supplementary materials at https://3328702107.github.io/smdim-music/.

  



     
     
    




	



August 24, 2026



  



1 Introduction



Symbolic music generation serves as a fundamental pillar of multimedia content production, entailing the synthesis and management of structured, time-evolving symbolic representations. [1, 2, 3]. Unlike low-level audio signals, symbolic music represents discrete musical events such as pitch, duration, rhythm, and temporal structure [4], which form a high-level abstraction of musical content that is widely used in composition, editing, and interactive creation [5, 6]. Symbolic music as a long-sequence modality also has strong temporal dependencies and hierarchical structures along with long-range structural patterns [7]. These are important for maintaining musical coherence and expressiveness over long durations. Therefore, how to deal with the problems of long-term structure and fine-grained temporal information in symbolic music has become a core problem worthy of attention by the multimedia research community [8].




In symbolic music generation, abstractions such as a Musical Instrument Digital Interface sequence allow us to represent music and provide structure and thus ease of manipulation and interpretation. This is essential for automated music composition, recommendation, and analysis. [1, 2, 9], and captures higher-level musical attributes such as melodic motifs and thematic structures [10, 11].




Diffusion-based generative models have shown strong performance in music generation [12, 13] and are well suited to symbolic music due to their robustness to discrete representations and capacity to model musical variability [14, 15]. However, extending diffusion to long symbolic sequences introduces system-level challenges [16]: iterative denoising over high-dimensional token sequences leads to rapidly increasing computation and memory costs, further exacerbated by the need to model global dependencies at each step [17, 18].




To mitigate this issue, diffusion models augmented with Mamba-style state space models (SSMs) have been explored in the vision [19]. Nevertheless, symbolic music consists of discrete event tokens with rich local dependencies that must be preserved throughout denoising, and directly transferring vision-oriented diffusion–SSM designs risks compromising token-level musical structure despite efficiency gains. As a result, effectively integrating SSM-based sequence modeling into diffusion for long-sequence symbolic music, while preserving both global coherence and fine-grained musical detail, remains an open problem.




In aggregate, current diffusion-based approaches are still inherently constrained when directly scaled up to long-sequence symbolic music generation [20]. Most existing formulations simply assume we can execute each denoising step with the full sequence efficiently, an assumption that is quickly breaking as sequence lengths increase [21]. Therefore, simply extending a diffusion pipeline to longer musical sequences is computationally prohibitive or yields poor global-structure modeling [22]. Notably, this bottleneck remains unresolved by simple architectural substitutions, as it stems from a fundamental mismatch in nature between the diffusion–based denoising paradigm and the global–local requirements of long-form symbolic music [23].




To deal with these problems, we put forward SMDIM, a novel framework for efficient long-sequence symbolic music generation based on diffusion modeling. SMDIM reformulates diffusion generation for extended temporal structures in order to better balance computational efficiency and the preservation of fine-grained musical detail. In contrast, to just optimizing for generation quality metrics, it directly targets the trade off between scale and expressiveness that arises in long-sequence diffusions. Thus, SMDIM allows coherent generation of longer musical sequences while requiring substantially less computational and memory resources.




Our contributions can be summarized as follows:


• 

A Unified Framework for Long-Sequence Diffusion:
We propose SMDIM, a system-level framework tailored for long-sequence symbolic music generation under diffusion modeling. Instead of naively scaling existing diffusion pipelines, SMDIM is designed to explicitly address the balance between computational efficiency and generation quality that arises when applying diffusion models to temporally extended symbolic sequences.




• 

Efficient Global–Local Modeling Mechanism:
SMDIM uses a hybrid architecture that facilitates both efficient global sequence modeling and selectively preserve local musical details during the diffusion process. It allows the model to keep a long-range structural coherence without the prohibitive computational and memory cost of long-sequence diffusion without relying on a single architectural component.




• 

Superior Performance Across Datasets:
When
  - rev_ev_03c312c2731c68631a8ddc66 · wrk_c72f7907f407515ae3776fc5 · parsed_65baa9774533f297401a450f [8000, 16000):  evaluated on classical, pop, and traditional Chinese folk music datasets, including FolkDB (a previously introduced dataset for traditional Chinese folk music), SMDIM outperforms state-of-the-art methods in both generation quality and computational efficiency. FolkDB, which has been largely unexplored in prior work, further demonstrates SMDIM’s effectiveness in handling diverse musical styles, particularly those underrepresented in existing studies.










2 Related Work



2.1 Symbolic Music Generation



The generation of symbolic music has usually proceeded by treating it as either an image or as a sequence of discrete tokens. Image-based methods represent music as piano rolls, where pitch and time step are encoded to the space. These are processed with methods like CNNs or GANs [24, 25]. But these don’t have the ability to discern or extract temporal hierarchies of time within the music. Unlike this token-based approach views music as comprising discrete events. Such methods are popular for being able to properly model temporal structures [26, 27]. Following [2], self attention based models have been shown to effectively capture long-range dependencies and generate coherent music sequences.






2.2 Diffusion-Based Models for Symbolic Music Generation



Diffusion models that were originally developed for images and audio generation also show promise in the area of music generation [12, 1]. And these models use their capacity to capture the complex generative processes, iteratively refining the representations through steps of adding noise and denoising. In the context of symbolic music generation, diffusion models have also been applied to tasks such as melody composition and polyphonic music generation. However, the most existing diffusion-based symbolic music models rely on transformers style architectures and they exhibit limitations when applied to long sequences.




In regards to long sequences, most approaches primarily use Transformer architectures to model the sequential structure of music tokens [28, 1, 29]. These models can generate very coherent musical structures but suffer from a quadratic computational complexity due to the self-attention mechanisms they use. It is difficult to scale for longer sequences. Previous attempts combine existing long sequence generation techniques with diffusion models have been mostly unsuccessful. Non autoregressive approaches such as masked generative transformers [30] achieve efficiency at the cost of the iterative creative exploration of diffusion, often generating monotonous and conservative music. On the other hand, approaches such as hierarchical or staged diffusion force an artificial split between structure and detail generation.






2.3 State Space Models and Diffusion for Symbolic Music Generation



Recently state space models (SSMs) have received attention for long sequence modeling, as they are able to perform linear time inference and have a strong ability to model long term dependencies. Especially, Mamba [31] has been successfully deployed in image generation, point cloud processing and time series forecasting [19, 32, 33] with more efficient results than transformer based attention.




Several recent computer vision studies replace attention-heavy blocks in U-Net with bidirectional Mamba modules, which improves the efficiency of global context modeling during denoising [34]. This trend has also led to more investigation on combining SSM-based long-range sequence modeling with diffusion framework for long-form generative task, especially when quadratic attention becomes a bottleneck [35].




These developments suggest the potential of diffusion–SSM integration for long-sequence generation. However, effectively adapting such designs to discrete symbolic music remains challenging, as global coherence and token-level musical details must be jointly preserved across denoising steps. This observation motivates our framework.More recently, PHALAR [36] addresses controllable symbolic music generation by representing music as image-like pianorolls rather than discrete tokens.








3 Methods



In this section, we present the methodological foundation and architectural design of our proposed model, SMDIM. Starting with the theoretical basis of SSMs and diffusion probabilistic models, we introduce the integration of these frameworks into a unified architecture tailored for symbolic music generation. Key innovations such as the MFA block and its hierarchical processing are discussed, highlighting how they balance efficiency and musical expressiveness.




3.1 Problem Definition



In symbolic music generation, the data consist of sequences of discrete tokens, such as pitch, duration, and timing attributes.
Let  \mathbf{x}_{0}=(x_{0,1},\ldots,x_{0,L})  denote a clean symbolic music sequence of length  L , where each token takes values from a finite vocabulary.
The forward diffusion process gradually corrupts  \mathbf{x}_{0}  by stochastically replacing tokens with a special absorbing (mask) state over  T  steps.
Specifically, the forward process is defined as a sequence of categorical transitions




	
 q(\mathbf{x}_{t}\mid\mathbf{x}_{t-1})=\prod_{i=1}^{L}q(x_{t,i}\mid x_{t-1,i}), 	
	
(1)	


where, at each step  t , a token is either kept unchanged or replaced by the absorbing state according to a predefined noise schedule.
As  t  increases, an increasing fraction of tokens are masked, and the process converges to a fully corrupted absorbing state  \mathbf{x}_{T} .




The reverse process aims to iteratively recover the original sequence by learning a denoising model  p_{\theta}(\mathbf{x}_{t-1}\mid\mathbf{x}_{t}) .
In practice, following standard masking-based discrete diffusion, the model is parameterized to directly predict the original clean tokens at masked positions, rather than predicting noise or transition probabilities.
This can be expressed in a factorized form as




	
 p_{\theta}(\mathbf{x}_{0}\mid\mathbf{x}_{t})=\prod_{i\in\mathcal{M}_{t}}p_{\theta}(x_{0,i}\mid\mathbf{x}_{t}), 	
	
(2)	


where  \mathcal{M}_{t}  denotes the set of masked positions at diffusion step  t . Starting from the absorbing state  \mathbf{x}_{T} , the denoising model is applied
iteratively from  t=T  to  t=1 , progressively reconstructing a coherent symbolic music sequence with long-range structure and fine-grained musical details.
From this perspective, symbolic music generation can be viewed as a multi-step sequence reconstruction problem under progressive masking, where the conditioning
on  \mathbf{x}_{t}  is induced solely by the diffusion process itself and does not involve any external or semantic conditioning signals.




The formulation above follows a standard discrete diffusion objective with  \mathbf{x}_{0} -prediction, without introducing additional supervision or task-specific loss terms.
The goal of this work is not to modify the diffusion objective itself, but to enable it to scale efficiently to long symbolic music sequences while maintaining
generation quality through framework-level design.






3.2 Preliminary



3.2.1 Structured State Space Models



SSMs are particularly suited for symbolic music generation due to their ability to efficiently capture long-range dependencies with linear complexity, making them scalable for long-sequence tasks. SSMs model the evolution of a system’s state through a state transition equation:




	
 \displaystyle x_{t}=Ax_{t-1}+\eta_{t} 	
	
(3)	


where  x_{t}  is the state vector, A is the transition matrix, and  \eta_{t}  represents process noise, typically modeled as Gaussian noise. The observation equation relates the observed output  y_{t}  (in our case, symbolic music tokens) to the current state  x_{t} , as:




	
 \displaystyle y_{t}=Cx_{t}+\eta_{t} 	
	
(4)	


where  C  is the observation matrix and  \eta_{t}  represents observation noise. Typically modeled as  \eta_{t}\sim N(0,R) .




We adopt Mamba, a structured state space model with
  - rev_ev_a284d61fd564fa4e0c5db06a · wrk_c72f7907f407515ae3776fc5 · parsed_65baa9774533f297401a450f [16000, 24000):  selective state spaces, for its ability to model complex, high-dimensional data with low computational overhead.






3.2.2 Discrete Denoising Diffusion Probabilistic Models



In this work, we choose our diffusion model to be a Discrete Denoising Diffusion Probabilistic Models(D3PM) [37] for symbolic music generation. D3PM extend diffusion models [38] to discrete state spaces, where data is gradually corrupted over  T  steps via a Markov chain. At each step, the forward process uses transition matrices  \{Q_{t}\}  to update the data distribution:




	
 \displaystyle q(x_{t}|x_{t-1})=\text{Cat}(x_{t};p=x_{t-1}Q_{t}) 	
	
(5)	


where  x_{t}  is a one-hot vector and  Q_{t}  is a row-stochastic matrix. The cumulative forward distribution over  T  steps is:




	
 \displaystyle q(x_{t}|x_{0})=\text{Cat}(x_{t};p=x_{0}Q_{1}Q_{2}\cdots Q_{t}) 	
	
(6)	


To reverse this process, D3PMs parameterize the reverse transition probabilities  p_{\theta}(x_{t-1}|x_{t}) , trained to approximate the true reverse process  q(x_{t-1}|x_{t},x_{0}) . The training objective minimizes the Evidence Lower Bound (ELBO), which consists of





• 

The Kullback-Leibler(KL) divergence between the forward distribution  q(x_{T}|x_{0})  and the prior  p(x_{T}) ,




• 

The KL divergence between forward and reverse transitions,




• 

The negative log-likelihood of reconstructing the original data  x_{0} 








To simplify the forward process and ensure convergence, we adopt an Absorbing State (see Figure 1) in the transition matrices  \{Q_{t}\} :




	
 \displaystyle[Q_{t}]_{ij}=\begin{cases}1,&\text{if }i=j=K\text{ (absorbing state)},\\
1-\beta_{t},&\text{if }i=j\text{ and }j\neq K,\\
\beta_{t},&\text{if }j=K\text{ and }i\neq K,\end{cases} 	
	
(7)	


where  \beta_{t}  controls the corruption rate, and  K  represents the absorbing state. This design ensures that as  t\to T , all states converge to a deterministic distribution, enabling efficient computation and training on large-scale datasets [39].



 Refer to caption 
Figure 1: A score example illustrating the absorbing state diffusion process.






3.3 Model Architecture


 Refer to caption 
Figure 2: The diagram shows SMDIM on the left and its core component, the MFA Block on the right. SMDIM processes input sequences hierarchically, while the MFA Block combines Mamba, FeedForward, and self-attention layers to balance scalability and precision. The [Mask] tokens represent noise, which is transformed into music symbols through denoising, resulting in coherent musical sequences.


The theoretical foundations discussed in Section 3.2 establish the basis for handling long-range dependencies (via SSMs) and modeling probabilistic sequences (via diffusion processes). However, directly applying these techniques to symbolic music generation presents unique challenges, particularly in balancing computational efficiency and the preservation of fine-grained musical details.




To address these challenges, we propose a new architecture SMDIM, which combines the advantages of state space models and diffusion frameworks. SMDIM is designed to handle long sequences without sacrificing musical coherence. SMDIM implements a hierarchical architecture to reconcile long-range structural dependencies with fine-grained local musicality. The following section details the SMDIM architecture and its constituent modules.




As depicted in Figure 2, SMDIM employs a hierarchical structure to reconcile global structural coherence with fine-grained local details. First is a shared embedding layer that takes token indices and outputs continuous vectors. A shared 1D convolutional layer aggregates the embeddings into a shorter sequence with a richer feature representation, enabling the model to capture fine-grained local timing patterns. Then the compressed sequence is processed through multiple MFA blocks to extract context-aware representations. Finally, a shared transposed convolution layer reconstructs the sequence to its original resolution and a shared linear layer to output predictions. This design is effective for long-form symbolic music generation and results in improved structural coherence.






3.4 MFA Block



The MFA block is designed to simultaneously facilitate global context modeling and local detail preservation. To balance computational efficiency with the ability to model token-level details, we integrate self-attention layers, Mamba modules, and feed-forward networks within a unified architecture. This design addresses the respective limitations of state space models and transformer-based architectures.




MFA block is a design to deal with both long-range dependency and fine-grained musical details. Traditional state-space models can handle long sequences with linear-time complexity, but they may exhibit limitations in preserving token-level granularity due to the compression introduced by their sequence modeling mechanism. Self-attention preserves fine-grained details but scales quadratically with sequence length, making long-sequence modeling expensive. The MFA block mitigates this by combining efficient global modeling with selective local refinement.




Building on the hybrid design above, we adopt only one self-attention layer in each MFA block,
as a single attention layer is sufficient to recover the token-level local dependencies that may be lost
during the SSM-based compression process. This design strikes a balance between representational
capacity and computational efficiency. Similar behavior has also been observed in hybrid
Attention–SSM architectures such as Jamba [40], where sparse yet strategically placed attention layers
provide the necessary inductive bias without requiring deeper attention stacks.




As illustrated in Figure 2, the MFA block is composed of three key components:




Mamba-layer is designed to select relevant data and learn time-variant dependencies with a selective SSM. Note that  x  is used as a shorthand  X_{\text{rep}} , the process can be described as:




	
 \begin{gathered}x^{\prime}=\sigma(\text{Conv1D}(\text{Linear}(x))),\\
z=\sigma(\text{Linear}(x)),\\
y^{\prime}=\text{Linear}(\text{SelectiveSSM}(x^{\prime})\odot z),\\
y=\text{LayerNorm}(y^{\prime}+x)\end{gathered} 	
	
(8)	


where  \sigma  is the activation function SiLU, and  \odot  denotes element-wise multiplication. The SelectiveSSM operation can be expressed as:




	
 \begin{gathered}\text{SelectiveSSM}(x^{\prime})=y_{t},\\
y_{t}=Ch_{t},\quad h_{t}=Ah_{t-1}+Bx^{\prime}_{t}\end{gathered} 	
	
(9)	


here, the matrices  A ,  B  and  C  are updated by a time-variant recurrent rule:




	
 \begin{gathered}B_{t}=S_{B}(x^{\prime}_{t}),\quad C_{t}=S_{C}(x^{\prime}_{t}),\\
\quad\Delta_{t}=\text{softplus}(S_{A}(x^{\prime}_{t}))\end{gathered} 	
	
(10)	


for the discrete parameters  A  and  B , we use:







	
 \begin{gathered}f_{A}(\Delta_{t},A)=\exp(\Delta_{t}A)\\
f_{B}(\Delta_{t},A,B_{t})=(\Delta_{t}A)^{-1}(\exp(\Delta_{t}A)-I)\cdot\Delta_{t}B_{t}\\
A=f_{A}(\Delta_{t},A),\quad B=f_{B}(\Delta_{t},A,B_{t})\end{gathered} 	
	
(11)	


FeedForward-layer, inspired by the transformer architecture, introduces non-linearity :




	
 \begin{gathered}x_{\text{ffn}}=\text{FeedForward}(y_{t};w_{1},\sigma,w_{2})\end{gathered} 	
	
(12)	


where  w_{1}  and  w_{2}  are learnable parameters, and  \sigma  is the activation function.

Self-attention-layer captures fine-grained token-level details while maintaining a global perspective across the sequence.




	
 \begin{gathered}x_{\text{att}}=\text{Softmax}\left(\frac{QK^{\top}}{\sqrt{d_{k}}}\right)VW^{O},\\
Q=x_{\text{ffn}}W_{Q},K=x_{\text{ffn}}W_{K},V=x_{\text{ffn}}W_{V}\end{gathered} 	
	
(13)	


where  W_{Q} ,  W_{K} ,  W_{V}  are learnable parameters and scaled dot product is used.






3.5 Efficiency Analysis



In this section, we explore the computational efficiency of SMDIM by examining whether it is scalable for long-sequence symbolic music generation. The proposed architecture strategically c
  - rev_ev_95b8c8338c1a648ce3f31837 · wrk_c72f7907f407515ae3776fc5 · parsed_65baa9774533f297401a450f [24000, 32000): ombines Mamba, FeedForward, and self-attention modules to balance computational efficiency with modeling capacity.




Computation Efficiency:
We analysis the computational cost of our proposed MFA block, which includes Mamba, FeedForward and Self-attention layers. The key observation is that, aside from the self-attention component, the remaining modules achieve linear complexity with respect to the input sequence length  L . The total computational complexity of the MFA block can be expressed as the sum of the complexities of the individual layers:





• 

Mamba Layer:
The Mamba layer introduces a quadratic dependency on the feature dimension  D ,
while remaining linear with respect to the sequence length  L  and the state dimension  N .
The expansion dimension is set to  E=2D  by default. Most of the computation cost is attributed to input projection, selective state-space modeling(SSM) and output projection.
Ignoring lower-order terms, the overall computational complexity of the Mamba layer is




	
 \displaystyle\Omega(\text{Mamba})\approx 4LEN+3LED=8LDN+6LD^{2}. 	
	
(14)	





• 

FeedForward Layer:
FeedForward Network (FFN) introduces a quadratic dependency on feature dimension  D 
while maintaining linear complexity with respect to the sequence length  L .
The major cost comes from the 2 linear transforms from  D  to the hidden dimension




	
 \displaystyle\Omega(\text{FFN})=8LD^{2}. 	
	
(15)	





• 

Self-Attention Layer:
The self-attention mechanism suffers from a quadratic dependency of  L  due to pairwise interactions between all tokens. Although linear projections have a cost of  O(LD^{2}) , it’s mainly dominated by parameter generation, computing the attention matrix, and weighted aggregation.
The total computational complexity is expressed as:




	
 \displaystyle\Omega(\text{Self-Attention})=2L^{2}D+4LD^{2}. 	
	
(16)	





• 

Overall MFA Complexity:
An MFA block consists of multiple Mamba layers, one FFN layer, and one self-attention layer.
The total computational complexity is therefore given by




	
 \displaystyle\Omega(\text{MFA})=8LDN+18LD^{2}+2L^{2}D. 	
	
(17)	


SMDIM restricts self-attention to a single layer in each MFA block, which improves scalability while preserving token-level modeling capacity. This design makes SMDIM well suited for long-sequence symbolic music generation.




• 

Threshold Analysis:
Since the computational cost of self-attention grows quadratically with  L , whereas the Mamba and FFN components scale linearly with  L ,
self-attention becomes the dominant computational bottleneck when




	
 \displaystyle 2L^{2}D>8LDN+18LD^{2}. 	
	
(18)	


Simplifying the expression, the critical sequence length can be derived as:




	
 \displaystyle L_{C}=9D+4N. 	
	
(19)	


When  L<L_{C} , the linear terms dominate the computational cost; whereas when  L>L_{C} , the self-attention term becomes the primary bottleneck .








Comparison to transformer-based Models:
Traditional transformers that use self-attention heavily have quadratic complexity. It is impractical for long sequences as those that would arise from high-res music generation. On the other hand, SMDIM SMDIM predominantly relies on Mamba blocks and FFN layers, allowing the overall computation to scale approximately linearly with sequence length while capturing both global structure and fine-grained local details. This design significantly reduces GPU memory consumption and accelerates both training and inference, enabling SMDIM to handle longer sequences more effectively than transformer-based diffusion models.






3.6 Additional Method Comparison



Table 1 presents the main differences between SMDIM and representative baselines with respect to the generative paradigm, and step-wise design decisions which are key for efficient long-sequence symbolic music generation. Both autoregressive methods such as MusicTr and GETMusic use transformers to capture global dependencies but do not reformulate the diffusion process. This makes them unable to incorporate the step-wise global–local modeling mechanism explicitly. SCHmUBERT follows a diffusion paradigm but does full-sequence denoising with heavy attention-based architectures, limiting its scalability to long symbolic sequences. MusicMamba improves long-range modeling efficiency with state space models but is based on an autoregressive formulation, not explicitly addressing the iterative denoising dynamics and selective recovery of local musical details.




In contrast, SMDIM reformulates diffusive generation specifically for long symbolic sequences by means of a step-wise global–local design. At each denoising step, SMDIM combines SSM-based global modeling with lightweight attention for selective local recovery, enabling efficient long-range dependency modeling while preserving fine-grained token-level musical structure. This combination of diffusive reformulation and step-wise global–local modeling is missing in existing baselines and is responsible for the increased scalability and generation quality we observe in our experiments.








4 Experiments



Table 1: Comparison of architectural and generative designs for long-sequence music generation. (Diff.: Diffusion; AR: Autoregressive; G–L: Global–Local)



Method	


Backbone
	
Paradigm	
Rep.	


Diff.
Ref.
	


G–L
Des.
	


Loc.
Rec.
	




MusicTr [41]	


Transformer
	
AR	
MIDI	
✗	
✗	
✗	


GETMusic [42]	


Transformer
	
AR/S2S	
Score	
✗	
✗	
✗	


SCHmUBERT [28]	


Transformer
	
Diff.	
VAE	
✗	
✗	
✗	


MusicMamba [43]	


SSM (Mamba)
	
AR	
REMI	
✗	
✗	
✗	


SMDIM (Ours)	


Hybrid
	
Diff.(Ref)	
Token	
✓	
✓	
✓	





Table 2: Objective evaluation of unconditional generation. The OA for 7 music attributes and the average OA are reported. The highest and second highest OA excluding GT are bolded and underlined respectively.




Dataset	
Method	
Used Pitch	
IOI	
Pitch Hist	
Pitch Range	
Velocity	
Note Duration	
Note Density	
Avg	




Maestro	
GT	
 0.905\pm 0.127 	
 0.902\pm 0.025 	
 0.955\pm 0.009 	
 0.909\pm 0.007 	
 0.910\pm 0.281 	
 0.896\pm 0.016 	
 0.917\pm 0.015 	
 0.913\pm 0.009 	


MusicTr	
 0.631\pm 0.092 	
 \underline{0.836\pm 0.033} 	
 \underline{0.868\pm 0.054} 	
 0.813\pm 0.070 	
 0.604\pm 0.048 	
 0.350\pm 0.058 	
 \underline{0.894\pm 0.012} 	
 0.755\pm 0.016 	


SCHmUBERT	
 0.429\pm 0.059 	
 0.502\pm 0.051 	
 0.701\pm 0.030 	
 0.678\pm 0.053 	
 0.417\pm 0.074 	
 0.885\pm 0.015 	
 0.773\pm 0.046 	
 0.626\pm 0.027 	


Polyffusion	
 \mathbf{0.803\pm 0.020} 	
 0.831\pm 0.024 	
 0.770\pm 0.040 	
 0.814\pm 0.017 	
 0.424\pm 0.068 	
 0.786\pm 0.021 	
 0.823\pm 0.027 	
 0.750\pm 0.013 	


MusicMamba	
 0.551\pm 0.027 	
 0.707\pm 0.019 	
 0.669\pm 0.012 	
 \underline{0.846\pm 0.022} 	
 \mathbf{0.915\pm 0.010} 	
 \mathbf{0.936\pm 0.007} 	
 \mathbf{0.897\pm 0.015} 	
 \underline{0.789\pm 0.010} 	


GETMusic	
 0.542\pm 0.100 	
 0.799\pm 0.045 	
 \mathbf{0.949\pm 0.020} 	
 0.683\pm 0.049 	
 \underline{0.883\pm 0.026} 	
 0.857\pm 0.032 	
 0.539\pm 0.059 	
 0.750\pm 0.016 	


Ours	
 \underline{0.793\pm 0.049} 	
 \mathbf{0.883\pm 0.023} 	
 0.760\pm 0.026 	
 \mathbf{0.866\pm 0.034} 	
 0.871\pm 0.026 	
 \underline{0.891\pm 0.017} 	
 0.884\pm 0.027 	
 \mathbf{0.850\pm 0.018} 	


Pop	
GT	
 0.881\pm 0.026 	
 0.901\pm 0.051 	
 0.957\pm 0.011 	
 0.869\pm 0.021 	
 0.911\pm 0.026 	
 0.923\pm 0.014 	
 0.903\pm 0.023 	
 0.906\pm 0.010 	


MusicTr	
 \underline{0.807\pm 0.041} 	
 \mathbf{0.904\pm 0.026} 	
 0.810\pm 0.036 	
 \underline{0.833\pm 0.019} 	
 0.725\pm 0.044 	
 0.735\pm 0.068 	
 \mathbf{0.872\pm 0.025} 	
 0.596\pm 0.018 	


SCHmUBERT	
 0.754\pm 0.042 	
 0.236\pm 0.031 	
 \underline{0.940\pm 0.013} 	
 0.491\pm 0.055 	
 0.808\pm 0.032 	
 0.819\pm 0.038 	
 0.465\pm 0.048 	
 \underline{0.645\pm 0.018} 	


Polyffusion	
 0.177\pm 0.006 	
 \underline{0.888\pm 0.036} 	
 0.544\pm 0.030 	
 0.166\pm 0.001 	
 0.804\pm 0.033 	
 0.816\pm 0.018 	
 0.756\pm 0.061 	
 0.544\pm 0.015 	


MusicMamba	
 0.229\pm 0.015 	
 0.151\pm 0.012 	
 0.917\pm 0.005 	
 0.156\pm 0.013 	
 \underline
  - rev_ev_7ebd11256c4149eeed4eada4 · wrk_c72f7907f407515ae3776fc5 · parsed_65baa9774533f297401a450f [32000, 40000): {0.819\pm 0.016} 	
 \mathbf{0.949\pm 0.013} 	
 0.299\pm 0.027 	
 0.503\pm 0.007 	


GETMusic	
 0.304\pm 0.061 	
 0.404\pm 0.024 	
 \mathbf{0.957\pm 0.010} 	
 0.074\pm 0.038 	
 0.715\pm 0.059 	
 0.687\pm 0.057 	
 0.520\pm 0.041 	
 0.523\pm 0.024 	


Ours	
 \mathbf{0.881\pm 0.018} 	
 0.862\pm 0.033 	
 0.938\pm 0.014 	
 \mathbf{0.906\pm 0.014} 	
 \mathbf{0.828\pm 0.033} 	
 \underline{0.914\pm 0.020} 	
 \underline{0.868\pm 0.025} 	
 \mathbf{0.885\pm 0.012} 	


Chinese Tradition	
GT	
 0.904\pm 0.021 	
 0.881\pm 0.016 	
 0.956\pm 0.012 	
 0.914\pm 0.012 	
 0.745\pm 0.035 	
 0.910\pm 0.014 	
 0.919\pm 0.013 	
 0.890\pm 0.006 	


MusicTr	
 0.549\pm 0.089 	
 \underline{0.808\pm 0.031} 	
 0.854\pm 0.037 	
 0.638\pm 0.081 	
 0.651\pm 0.038 	
 0.847\pm 0.040 	
 0.844\pm 0.029 	
 0.742\pm 0.026 	


SCHmUBERT	
 \mathbf{0.895\pm 0.016} 	
 0.300\pm 0.038 	
 0.882\pm 0.018 	
 \mathbf{0.920\pm 0.008} 	
 0.593\pm 0.019 	
 0.362\pm 0.028 	
 0.886\pm 0.021 	
 0.691\pm 0.010 	


Polyffusion	
 0.135\pm 0.031 	
 0.791\pm 0.038 	
 0.710\pm 0.039 	
 0.338\pm 0.059 	
 0.585\pm 0.020 	
 0.781\pm 0.024 	
 0.816\pm 0.066 	
 0.594\pm 0.013 	


MusicMamba	
 0.796\pm 0.060 	
 \mathbf{0.894\pm 0.020} 	
 0.890\pm 0.030 	
 0.837\pm 0.055 	
 \underline{0.672\pm 0.062} 	
 \underline{0.889\pm 0.025} 	
 \mathbf{0.915\pm 0.014} 	
 \underline{0.842\pm 0.022} 	


GETMusic	
 \underline{0.895\pm 0.015} 	
 0.382\pm 0.051 	
 \underline{0.950\pm 0.018} 	
 \underline{0.917\pm 0.014} 	
 0.299\pm 0.042 	
 0.790\pm 0.047 	
 0.724\pm 0.053 	
 0.708\pm 0.023 	


Ours	
 0.891\pm 0.016 	
 0.685\pm 0.036 	
 \mathbf{0.962\pm 0.007} 	
 0.901\pm 0.011 	
 \mathbf{0.732\pm 0.041} 	
 \mathbf{0.903\pm 0.019} 	
 \underline{0.901\pm 0.013} 	
 \mathbf{0.854\pm 0.011} 	







4.1 Data and Representation



Dataset: We conduct experiments on a variety of different symbolic music datasets from different musical cultures and styles, such as MAESTRO [44], POP909 [45], and FolkDB [43]. MAESTRO consists of approximately 200 hours of Western classical piano performances, providing rich melodic and harmonic textures for analysis and modeling. POP909 dataset comprises about 60 hours of Chinese pop piano music which focuses on more contemporary harmonic language and repetition of structures. We additionally include FolkDB, an 11-hour dataset of traditional Chinese music that incorporates both pentatonic and heptatonic scales. This provides an evaluation of the model’s generalization to different modal systems and culturally specific rhythmic patterns.




Data Representation: We employ the REvamped MIDI-derived (REMI) representation [46] to encode MIDI data into discrete tokens that jointly represent local musical events and global structural information. In contrast to raw MIDI [47], REMI explicitly encodes note length, metrical structure, and harmonic information, enabling the model to learn rhythmic stability, phrasing, and harmonic structure. This structured representation enables SMDIM to handle long sequences while remaining musically expressive and structurally coherent across genres.




Data Preprocessing: Each musical piece is represented as a discrete REMI token sequence. The resulting sequence is treated as a single training sample  x_{0}\in\mathcal{D} , which is then used as clean data input for the diffusion.






4.2 Training Process and Setup



The training process of SMDIM follows a diffusion-based framework, as outlined in Algorithm 1, which provides a detailed description of the reverse diffusion training procedure. In particular, We consider the unconditional symbolic music generation setting, where the model learns a generative distribution over musical token sequences directly from data, without introducing explicit source–target pairs or conditional inputs. Table 3 summarizes the key hyperparameters and training configurations, which were carefully chosen to balance performance and computational feasibility. These settings allow the model to effectively capture complex musical patterns from large-scale symbolic datasets while maintaining manageable training times.




Algorithm 1  Training Process for SMDIM


              1:
              
              
            Input: Dataset  \mathcal{D}=\{\mathbf{x}_{0}^{(i)}\}_{i=1}^{N} , where each  \mathbf{x}_{0}^{(i)}  is a clean REMI token sequence; forward diffusion process  q(\mathbf{x}_{t}|\mathbf{x}_{t-1})  with absorbing state; denoising model  p_{\theta}(\mathbf{x}_{t-1}|\mathbf{x}_{t}) .




              2:
              
              
            Initialize model parameters  \theta .




              3:
              
              
            for each training step  k=1,\dots,K  do




              4:
              
              
              Sample a clean sequence  \mathbf{x}_{0}\sim\mathcal{D} .




              5:
              
              
              Sample a diffusion step  t\sim\mathcal{U}(\{1,\dots,T\}) .




              6:
              
              
              Sample corrupted sequence  \mathbf{x}_{t}\sim q(\mathbf{x}_{t}|\mathbf{x}_{0})  using the cumulative transition matrix  \bar{Q}_{t} .




              7:
              
              
              Compute the analytic posterior  q(\mathbf{x}_{t-1}|\mathbf{x}_{t},\mathbf{x}_{0})  from the forward process.




              8:
              
              
              Predict  p_{\theta}(\mathbf{x}_{0}|\mathbf{x}_{t})  using the denoising network.




              9:
              
              
              Construct  p_{\theta}(\mathbf{x}_{t-1}|\mathbf{x}_{t})  by combining  p_{\theta}(\mathbf{x}_{0}|\mathbf{x}_{t})  with  q(\mathbf{x}_{t-1}|\mathbf{x}_{t},\mathbf{x}_{0}) .




              10:
              
              
              Reweight ELBO by  w_{t}=(T-t+1)/T .




	
 \mathcal{L}_{\mathrm{vb}}=D_{\mathrm{KL}}\!\left(q(\mathbf{x}_{T}|\mathbf{x}_{0})\,\|\,p(\mathbf{x}_{T})\right) 	
	





	
 +\sum_{t=2}^{T}w_{t}\,\mathbb{E}_{q(\mathbf{x}_{t}|\mathbf{x}_{0})}\!\left[D_{\mathrm{KL}}\!\left(q(\mathbf{x}_{t-1}|\mathbf{x}_{t},\mathbf{x}_{0})\,\|\,p_{\theta}(\mathbf{x}_{t-1}|\mathbf{x}_{t})\right)\right] 	
	





	
 -\mathbb{E}_{q(\mathbf{x}_{1}|\mathbf{x}_{0})}\!\left[\log p_{\theta}(\mathbf{x}_{0}|\mathbf{x}_{1})\right]. 	
	





              11:
              
              
              Update  \theta  by minimizing  \mathcal{L}_{\mathrm{vb}}  via gradient descent.




              12:
              
              
            end forreturn Optimized parameters  \theta .







Table 3:  Training Configuration and Hyperparameters.




Component	
Setting/Parameter	


Framework	
PyTorch	


Hardware	
2 × NVIDIA RTX 4090	


Training duration	
12 hours	


Training steps	
200,000	


Optimizer	
AdamW	


Initial learning rate	
 5\times 10^{-4} 	


Warm-up	
First 10k steps	


Diffusion steps	
1024	


Batch size	
64	


Input sequence length	
2048	


Generated music length	
16 bars	


Transformer embedding size	
512	


Transformer attention heads	
8	


MFA block layers	
8	


LR schedule	
Cosine annealing	











5 Evaluation



5.1 Baselines and Model Settings



To benchmark SMDIM against representative state-of-the-art methods for symbolic music generation, we select five baseline models covering distinct architectural and training paradigms [41, 29, 28, 43, 42]. As summarized in Table 4, all baselines are trained and evaluated on the same datasets, following the hyperparameters and optimization settings reported in the original publications whenever applicable.
The selected baselines employ different symbolic representations, reflecting that no single representation simultaneously optimizes expressivity, computational efficiency, and modeling convenience. Enforcing a unified representation would deviate from the original model designs and may misrepresent their reported performance. To ensure fair comparison, we use identical source data across models, together with representation-agnostic objective metrics and subjective listening tests, so t
  - rev_ev_f362934c6ee9983410cbfd87 · wrk_c72f7907f407515ae3776fc5 · parsed_65baa9774533f297401a450f [40000, 48000): hat the relative quality and efficiency of SMDIM are assessed under the same dataset conditions.




Table 4: Baselines for music generation.




Method	
Model	
Dataset	
Representation	




MusicTr	
transformer	
Maestro	
MIDI-like	


PolyDiff	
Diffusion	
POP909	
Piano roll	


SCHmUBERT	
Diffusion	
LMD	
MusicVAE	


GETMusic	
Diffusion	
Musescore	
GetScore	


MusicMamba	
Mamba	
FolkDB	
REMI-M	







Table 5: Ablation experiments for the design of SMDIM with various architectures. The order of layers significantly impacts the performance. The highest and second-highest OA excluding GT are bolded and underlined, respectively.




Dataset	
Method	
Used Pitch	
IOI	
Pitch Hist	
Pitch Range	
Velocity	
Note Duration	
Note Density	
Avg	




Maestro	
GT	
 0.905\pm 0.127 	
 0.902\pm 0.025 	
 0.955\pm 0.009 	
 0.909\pm 0.007 	
 0.910\pm 0.281 	
 0.896\pm 0.016 	
 0.917\pm 0.015 	
 0.913\pm 0.009 	


Mamba Block	
 \underline{\mathbf{0.795\pm 0.033}} 	
 0.151\pm 0.016 	
 \mathbf{0.826\pm 0.191} 	
 \underline{0.856\pm 0.026} 	
 0.789\pm 0.051 	
 0.413\pm 0.073 	
 0.448\pm 0.062 	
 0.605\pm 0.033 	


Transformer Block	
 0.662\pm 0.068 	
 \mathbf{0.911\pm 0.017} 	
 0.762\pm 0.030 	
 0.729\pm 0.066 	
 \mathbf{0.906\pm 0.021} 	
 0.888\pm 0.018 	
 \underline{0.876\pm 0.021} 	
 0.819\pm 0.024 	


AFM	
 0.792\pm 0.049 	
 0.832\pm 0.030 	
 \underline{0.826\pm 0.027} 	
 0.851\pm 0.045 	
 0.843\pm 0.031 	
 0.820\pm 0.026 	
 0.868\pm 0.035 	
 \underline{0.833\pm 0.020} 	


FMA	
 0.724\pm 0.076 	
 0.891\pm 0.018 	
 0.737\pm 0.029 	
 0.849\pm 0.043 	
 0.848\pm 0.034 	
 \underline{0.891\pm 0.016} 	
 0.873\pm 0.021 	
 0.830\pm 0.021 	


MFA (2SA)	
 0.805\pm 0.048 	
 0.803\pm 0.037 	
 0.812\pm 0.028 	
 0.889\pm 0.035 	
 0.751\pm 0.046 	
 0.849\pm 0.037 	
 0.843\pm 0.025 	
 0.822\pm 0.026 	


Ours	
 \underline{0.793\pm 0.049} 	
 0.883\pm 0.023 	
 0.760\pm 0.026 	
 \mathbf{0.866\pm 0.034} 	
 \underline{0.871\pm 0.026} 	
 \mathbf{0.891\pm 0.017} 	
 \mathbf{0.884\pm 0.027} 	
 \underline{\mathbf{0.850\pm 0.018}} 	


Pop	
GT	
 0.881\pm 0.026 	
 0.901\pm 0.051 	
 0.957\pm 0.011 	
 0.869\pm 0.021 	
 0.911\pm 0.026 	
 0.923\pm 0.014 	
 0.903\pm 0.023 	
 0.906\pm 0.010 	


Mamba Block	
 \underline{0.852\pm 0.030} 	
 0.179\pm 0.034 	
 0.882\pm 0.015 	
 0.784\pm 0.047 	
 0.470\pm 0.026 	
 0.872\pm 0.036 	
 \underline{0.669\pm 0.071} 	
 0.673\pm 0.019 	


Transformer Block	
 0.302\pm 0.051 	
 0.103\pm 0.031 	
 0.547\pm 0.026 	
 0.209\pm 0.032 	
 0.179\pm 0.005 	
 0.398\pm 0.051 	
 0.112\pm 0.042 	
 0.264\pm 0.020 	


AFM	
 0.837\pm 0.030 	
 \underline{0.347\pm 0.029} 	
 \underline{\mathbf{0.952\pm 0.010}} 	
 0.833\pm 0.026 	
 \underline{0.878\pm 0.020} 	
 0.908\pm 0.011 	
 0.590\pm 0.052 	
 \underline{0.763\pm 0.011} 	


FMA	
 0.844\pm 0.038 	
 0.011\pm 0.006 	
 \underline{0.951\pm 0.013} 	
 \underline{0.871\pm 0.024} 	
 \underline{\mathbf{0.928\pm 0.012}} 	
 \underline{0.911\pm 0.027} 	
 0.176\pm 0.045 	
 0.670\pm 0.010 	


MFA (2SA)	
 0.846\pm 0.082 	
 0.008\pm 0.001 	
 \underline{\mathbf{0.965\pm 0.024}} 	
 0.877\pm 0.021 	
 0.925\pm 0.036 	
 \underline{\mathbf{0.926\pm 0.092}} 	
 0.206\pm 0.070 	
 0.679\pm 0.025 	


Ours	
 \underline{\mathbf{0.881\pm 0.018}} 	
 \underline{\mathbf{0.862\pm 0.033}} 	
 0.938\pm 0.014 	
 \underline{\mathbf{0.906\pm 0.014}} 	
 0.828\pm 0.033 	
 0.914\pm 0.020 	
 \underline{\mathbf{0.868\pm 0.025}} 	
 \underline{\mathbf{0.885\pm 0.012}} 	


Chinese Tradition	
GT	
 0.904\pm 0.021 	
 0.881\pm 0.016 	
 0.956\pm 0.012 	
 0.914\pm 0.012 	
 0.745\pm 0.035 	
 0.910\pm 0.014 	
 0.919\pm 0.013 	
 0.890\pm 0.006 	


Mamba Block	
 0.889\pm 0.018 	
 0.522\pm 0.033 	
 0.889\pm 0.020 	
 \mathbf{0.916\pm 0.015} 	
 \mathbf{0.755\pm 0.033} 	
 0.886\pm 0.012 	
 0.875\pm 0.027 	
 0.819\pm 0.010 	


Transformer Block	
 0.881\pm 0.019 	
 0.570\pm 0.048 	
 0.933\pm 0.012 	
 \underline{0.914\pm 0.009} 	
 0.673\pm 0.020 	
 \underline{0.901\pm 0.014} 	
 0.878\pm 0.016 	
 0.821\pm 0.012 	


AFM	
 \underline{0.892\pm 0.023} 	
 0.655\pm 0.043 	
 \underline{0.957\pm 0.007} 	
 0.903\pm 0.020 	
 0.698\pm 0.017 	
 0.892\pm 0.013 	
 \underline{0.899\pm 0.019} 	
 0.842\pm 0.010 	


FMA	
 \mathbf{0.893\pm 0.019} 	
 \mathbf{0.714\pm 0.049} 	
 0.948\pm 0.013 	
 0.900\pm 0.014 	
 0.699\pm 0.028 	
 0.885\pm 0.026 	
 0.898\pm 0.017 	
 0.848\pm 0.006 	


MFA (2SA)	
 0.877\pm 0.018 	
 0.748\pm 0.045 	
 0.948\pm 0.010 	
 0.914\pm 0.013 	
 0.706\pm 0.020 	
 0.882\pm 0.020 	
 0.895\pm 0.023 	
 \underline{0.853\pm 0.007} 	


Ours	
 0.891\pm 0.016 	
 0.685\pm 0.036 	
 \mathbf{0.962\pm 0.007} 	
 0.901\pm 0.011 	
 \underline{0.732\pm 0.041} 	
 \mathbf{0.903\pm 0.019} 	
 \mathbf{0.901\pm 0.013} 	
 \mathbf{0.854\pm 0.011} 	









5.2 Objective evaluations



Metrics:
Objective evaluation in symbolic music generation remains an open problem [4]. We adopt the metric of the average overlap area (OA), as proposed by [48]. The OA metric quantifies the similarity between the distributions of specific musical attributes in the generated music and the original dataset by measuring the overlapping area between their intra-set and inter-set distributions. We evaluate seven key musical attributes (pitch range, note density, etc.).




Results:
The objective evaluation results are presented in Table 2, which shows the OA scores for each musical attribute across the three datasets: MAESTRO, POP909, and FolkDB. In the table, bolded values indicate the highest OA scores, while underlined values represent the second-highest scores.
The proposed SMDIM consistently achieves the highest mean OA across all evaluated datasets, which means it is much closer to the ground truth. While each baseline performs well on its respective dataset, SMDIM consistently achieves stronger overall quality and better scalability under long-sequence settings.



 Refer to caption 
Figure 3: Ablation results on GFLOPs of SMDIM model vs. SCHmUBERT model at different input seq. lengths. All GFLOPs are calculated by thop package for comparison.




5.3 Efficiency Evaluations



To validate the computational advantages of SMDIM, we compare its memory usage, execution time, and computational cost against SCHmUBERT [28], a transformer-based diffusion model that also represents MIDI files as tokens. As shown in Table 6, SMDIM reduces memory consumption to 21 GB (vs. 35 GB for SCHmUBERT) and achieves a faster step time of 0.35 seconds (vs. 0.54 seconds), demonstrating its suitability for resource-constrained environments.
Figure 3 illustrates the efficiency of SMDIM in terms of GFLOPs across various input sequence lengths. For sequences of length 2048, the amount of GFLOPs by roughly 30% and has a growing efficiency gap compared to SCHmUBERT as sequence length increases. These results suggest that SMDIM is well suited for long-sequence symbolic music generation, as its structured design reduces computational overhead without relying heavily on computationally intensive components.




Table 6: Comparison of per-step latency and GPU memory usage with SCHmUBERT and MFA (2SA) on 2048-token sequences. Our method achieves the lowest latency and memory footprint.




Method	
Step Time (s)	
GPU Memory (GB)	




SCHmUBERT	
0.54	
35	


MFA (2SA)	
0.63	
24	


Ours	
0.35	
21	









5.4 Long-Sequence Generation Stability



To further test the stability of SMDIM with respect to generation length, we observe the statistical quality of generated music with respect to increase in output sequence length. Taking the Chinese Tradition dataset as a representative example, we measure the average Overlapping Area (OA) across multiple musical attributes for samples generated at different sequence lengths.




As shown in Fig. 4, the OA of SMDIM remains consistently stable as the generation length increases from 128 to 2048 tokens, with only minor fluctuations and no observable degradation at longer lengths, indicating robust generation quality under long-sequence settings.



 Refer to caption 
Figure 4: Average Overlapping Area (OA) of music generated by SMDIM under differ
  - rev_ev_a71b854199c103923f6e220d · wrk_c72f7907f407515ae3776fc5 · parsed_65baa9774533f297401a450f [48000, 56000): ent output sequence lengths.




5.5 Ablation Studies



To evaluate the performance of the Mamba layer, FeedForward layer, and Self-Attention layer within the MFA block, we conducted ablation studies. Table 5 presents the results across the three datasets.





• 

Transformer Block:
The transformer-only configuration achieves high scores on local-detail metrics such as IOI (e.g., 0.911 on MAESTRO). However, since it does not model the global effect, it obtains a lower score on pitch range and note density(e.g., 0.909, 0.896). The overall average score is less than the MFA block (0.833 < 0.850) which shows that using self-attention alone is limited.




• 

Mamba Block:
Using Mamba layers alone is good at global modeling metrics like Used Pitch and Pitch Range (e.g., 0.889, 0.916 on Chinese Tradition). However, the self-attention does not capture local token-level details, resulting in a low IOI and Velocity score (e.g., 0.832, 0.896 on MAESTRO). Self-attention is necessary for fine-grained representation.




• 

AFM Reordering:
Reorder MFA block operations as AFM: (Attention→FeedForward→Mamba) leads to consistent performance drop across all datasets. For example, the average OA score on MAESTRO decrease from 0.850 to 0.763, This implies that applying self-attention prior to Mamba-based compression may lead to the loss of global dependency information. In contrast, this result underscores the importance of the bottom-up refinement flow adopted in our design, where the Mamba layer first captures long-range dependencies, followed by non-linear refinement through the FeedForward layer, and finally local-detail enhancement via self-attention.




• 

FMA Reordering:
We also evaluate the FMA ordering to test whether moving the non-linear refinement from the end of the block to the beginning improves performance. The results indicate that FMA underperforms the original MFA design. When the FeedForward layer comes before Mamba, some of the early nonlinear projection is lost during the following state-space compression and so its effect is less in refining the tokens. Although Mamba can still capture global structure, the disruption of the progressive refinement pipeline leads to a consistent drop in OA scores across all datasets. This verifies that putting the FeedForward layer between Mamba and self-attention is necessary for keeping the hierarchical information flow.




• 

MFA with Two Attention Layers:
To explore if increasing the depth of the attention component would improve the expressiveness of the MFA block, we add a Double-SA variant with each MFA block containing two consecutive self-attention layers instead of one. For all datasets, the Double-SA design does in fact decrease the mean OA, implying that deeper attention does not imply better ability to model symbolic-music. Table 6 also confirms this: the Double-SA configuration has a much higher step time and memory footprint, but does not improve OA. From the above, it is evident that the original single attention MFA was already effective at finding an excellent tradeoff between performance and efficiency.








These experiments show how each MFA block component works together. The Mamba layer is computationally efficient and captures global dependencies, whereas the self-attention layer is more computationally expensive and focuses on token-level interactions. The FeedForward layer is used to refine the non-linear representations, which can integrate both global and local feature. The original processing order (Mamba → FeedForward → Attention) is essential for achieving the best performance across all datasets, as it balances global compression with the preservation of local details.




Table 7: Demographic profiles of the 15 professional evaluators.



ID	
Grp.	
Profession / Major	
Status	
Yrs	
Area of Expertise	


P01	
Theo.	
Composition	
Asst. Prof.	
17	
Harmony, Counterpoint	


P02	
Theo.	
Music Theory	
PhD Cand.	
14	
Form, Tonal Harmony	


P03	
Theo.	
Screen Scoring	
Composer	
11	
Orchestration, Development	


P04	
Theo.	
Jazz Studies	
Master Std.	
10	
Jazz Harmony, Improv.	


P05	
Theo.	
Comp. & Arranging	
Lecturer	
19	
Arrangement, Aural Skills	


P06	
Perf.	
Piano Performance	
Musician	
15	
Classical, Articulation	


P07	
Perf.	
Violin Performance	
Master Std.	
12	
Ensemble, Intonation	


P08	
Perf.	
Accompaniment	
Grad. Std.	
11	
Keyboard Harmony, Voicing	


P09	
Perf.	
Pop/Jazz Keyboard	
Musician	
9	
Groove, Pop Progressions	


P10	
Perf.	
Conducting	
Master Std.	
13	
Score Reading, Balance	


P11	
App.	
Music Technology	
Master Std.	
8	
MIDI Editing, Rendering	


P12	
App.	
Music Production	
Producer	
12	
Mixing, Texture Control	


P13	
App.	
Musicology	
PhD Cand.	
13	
Style Analysis, Genre	


P14	
App.	
Electronic Music	
Indep. Musician	
10	
Sound Design, Synth	


P15	
App.	
Music Education	
Grad. Std.	
7	
Pedagogy, Perception	


Avg.	
–	
–	
–	
12.7	
–	







5.6 Subjective Evaluations



To ensure a fair subjective evaluation, a double-blind listening test protocol was adopted. The assessment involved 15 recruited participants—including university music professors, professional musicians, and graduate researchers—all of whom possess formal training in music composition, theory, or performance. The comprehensive demographic profiles of these professional evaluators are detailed in Table 7. For each dataset, each participant judged 20 randomly sampled music clips per model. The length of each audio clip was about 150 seconds, which was converted into waveform audio with fixed tempo and instruments from symbolic music. The scores for each method were averaged over all participants and evaluated samples.




The evaluation followed four commonly adopted dimensions in music perception research [4], which are closely related to established concepts in auditory and musical perception. Specifically, Emotional Consistency reflects listeners’ perception of affective coherence over time, Melodic Fluency corresponds to melodic continuity and pitch trajectory smoothness, Rhythmic Stability relates to temporal regularity and rhythm perception, and Structural Clarity captures the perceptual organization of long-term musical form and sectional coherence.




As shown in Table 8, our model achieved competitive or superior scores compared with all baseline methods, demonstrating its ability to generate musically coherent and stylistically consistent outputs, with particularly strong gains in Melodic Fluency and Structural Clarity. Statistical significance was assessed using paired two-sided t-tests, and the improvements in Melodic Fluency and Structural Clarity were found to be statistically significant ( p<0.05 ).




Table 8: Subjective listening study results of the 4 evaluation aspects (1-10 scale).
Statistically significant improvements over the best baseline are marked with * ( p<0.05 , paired two-sided t-test).




Models	
Emotional	
Melodic	
Rhythmic	
Structural	


	
Consistency	
Fluency	
Stability	
Clarity	




MusicTr	
7.68	
7.87	
7.37	
6.99	


SCHmUBERT	
7.72	
7.85	
7.38	
7.03	


PolyFusion	
7.63	
7.83	
7.34	
6.98	


MusicMamba	
7.69	
7.85	
7.29	
7.00	


Ours	
7.66	
7.90∗	
7.30	
7.09∗	











 Refer to caption 


Figure 5: Representative failure cases generated by the proposed model.
(a)–(b) Failure cases exhibiting extreme pitch ranges and overly dense vertical note stacking,
resulting in musically implausible symbolic structures.
The regions highlighted in red and blue indicate representative local errors,
including abnormal pitch outliers and excessive simultaneous note activations.
(c) A failure case from the final portion of a generated sequence,
illustrating structural degradation and weakened global musical organization over time.






6 Failure Case Analysis



Although the proposed model is good for both objective and subjective evaluations, we have some systematic failure cases under certain musical and structural conditions. These findings help reveal the remain

### NP-3 · 比较证据不足，尚不能作出新颖性判断

在Museformer输入层中，为每个小节插入用于局部信息聚合的总结token，并以小节和节拍信息编码音乐位置，再与token embedding拼接后线性映射为最终表示。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有剩余卡片未能核实目标输入层组合。关于逐小节插入总结token，相关判断均为 unknown；关于小节与节拍embedding，只有一篇文献支持小节级位置表示的一部分，未确认节拍embedding；关于拼接后线性映射，通用位置编码文献支持拼接投影这一形式，但未确认其位置特征包含小节和节拍信息。其他卡片主要基于摘要或局部材料，未提及目标机制不能视为已证实差异。现有证据也没有显示同一篇参考文献披露了三项特征的完整组合，因此不足以据此作出新颖性裁定。  
**置信度：** 0.94  
**报告摘要：** Generating High-quality Symbolic Music Using Fine-grained Discriminators 披露了用于节奏判别器的小节级相对位置编码；Fusion Matters: Length-Aware Analysis of Positional-Encoding Fusion in Transformers 则明确研究token embedding与通用位置编码拼接后线性投影。两者分别涉及小节相关位置表示和位置—内容融合形式，但现有材料未确认逐小节插入用于局部聚合的总结token，也未确认小节与节拍embedding共同表示音乐位置并与token embedding拼接投影的完整输入层组合。其他相关工作虽涉及位置编码或token表示，所给材料仍不足以核实这些具体机制。故目前尚不能据此作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_9469e09f5d0e89502455bfcc：已读材料包括摘要及方法部分，足以确认该文提出并用于节奏判别器的小节级相对位置编码：位置在每个小节起始处重置，采用可学习嵌入，并与传统正弦/余弦位置编码共同构成位置表示。材料未确认每小节后插入用于局部聚合的总结token，也未披露小节与节拍embedding联合表示，或将这些位置embedding与token embedding拼接后线性映射；已读方法描述不足以判断这些机制是否存在于其他未读部分。
F1：已读方法描述该文的节奏判别器使用小节级相对位置编码，但没有说明在每小节后插入总结token或以其聚合局部信息；因此该特征在已读材料中无法确认，不能据此推断全文不存在。
F2：原文确认节奏判别器使用从小节起始处重置、可学习的小节级相对位置嵌入，且位置公式还包含传统序列正弦/余弦编码；这支持小节相关位置表示这一部分，但未确认同时使用节拍embedding，故联合机制仍不完整。
F3：原文说明可学习的小节级相对位置与token embedding及常规位置embedding相加，并未披露将小节、节拍信息与token embedding拼接后经线性层映射；已读材料不足以确认该特征，不能把相加这一不同描述直接视为明确不符。 (cards: card_27559747ee833d948fbfd1bc)
  - wrk_3da2ae7a3663f8d69d3d1829：已读材料包括摘要、引言、相关工作及方法部分，足以有限比较该文对通用文本Transformer位置编码融合的处理：方法明确给出token embedding与正弦位置编码拼接后经线性投影，以及加法和门控融合方案。已读内容未确认小节总结token，也未披露小节与节拍embedding；其位置编码描述针对一般序列位置，不能据此推及音乐结构位置。
F3：该文作者明确将token embeddings与positional encodings拼接，并以线性矩阵投影回模型维度，确认了拼接及线性映射这一部分机制；但其位置编码是通用序列位置编码，未确认小节、节拍信息，因此音乐位置特征条件仍未知。 (cards: card_9804d39a26ac19a5f20b6ccc)
  - wrk_a1eed2c30e482db5c6255f8f：已读材料包括该文摘要、引言、相关工作及方法等正文片段，足以确认其提出并采用了基于掩码/已揭示token可用性分布的位置特征：token级特征经线性映射后加到token embedding，另有注意力对特征用于调整RoPE相位。材料可用于比较位置特征注入方式；但未披露音乐小节/节拍表示或每小节总结token，且token级注入是相加而非拼接后投影。
F2：方法以序列索引、RoPE频率及已揭示/掩码token的可用性分布构造位置特征；已读内容未说明小节embedding与节拍embedding，因此无法确认该特征。
F3：原文明确将线性映射得到的可用性特征加到token embedding上（加法残差），而非披露位置embedding与token embedding拼接后再线性映射；但其输入特征并非小节、节拍信息，故目标特征的具体机制仍无法确认，不能将这种差异直接判为不符。 (cards: card_b2a148dcd3da5af5a210c475)
  - wrk_952f020e3dcf244a2a835cb7：已读材料包括该文摘要全文，足以有限比较其总体位置编码思路：文中将连续时间戳、周期性时间模式和类别元数据经双分支 SIREN 引入 RoPE 旋转维度，并区分 token embedding 的语义作用与旋转编码的动态关系作用。但摘要未说明音乐小节总结 token、小节与节拍 embedding 的联合构造，或与 token embedding 拼接后线性投影的输入层机制；这些特征仍无法据此确认。
F1：摘要说明该文以 SIREN 将异质信号引入 RoPE 旋转维度，但没有描述按小节插入总结 token 或其局部聚合机制；因此无法确认该特征，不能据此推断全文不存在。
F2：摘要提及连续时间戳和周期性时间模式用于 RoPE 旋转维度，但未确认其采用小节与节拍 embedding 表示音乐位置，也未说明相关音乐输入机制；故该特征无法判断。
F3：摘要区分 token embedding 与旋转编码，并称异质信号经双分支 SIREN 引入旋转维度；未说明小节、节拍信息与 token embedding 拼接后经线性层映射，因此无法确认该特征。 (cards: card_20623f90b8f9169d97fe7474)
  - wrk_91de6c6b1edbaeeb8ec4cf5b：已读材料为该文摘要，足以确认其提出能量门控注意力，并以学习的高斯窗小波替代固定正弦编码来处理位置与尺度选择性局部性；但摘要未说明音乐小节/节拍表示、逐小节总结token，或输入embedding的拼接与投影流程，因此这些具体机制仍无法由当前材料判断。
F1：摘要说明EGA按key token embedding的能量估计门控值聚合，MoPE以小波编码位置，但没有说明插入逐小节总结token；摘要不足以确认该机制是否存在。
F2：摘要确认MoPE使用学习的高斯窗小波编码位置，但未说明其是否使用小节embedding与节拍embedding表示音乐时序位置，故无法判断该特征。
F3：摘要提及key token embedding及位置编码，但未描述将小节、节拍信息与token embedding拼接并经线性层映射的输入构造流程，故无法判断该特征。 (cards: card_2aee78e7d0f78e05a7d2cd85)
  - wrk_418cf0b872184bec6b65f54f：已读材料为该文摘要，确认其讨论视觉Transformer分割推理中的token位置保留、位置预测与空间布局恢复，并提及移除位置嵌入的防御；这些内容可用于有限比较其对位置特征的处理。摘要未说明按小节插入总结token、以小节和节拍embedding联合编码音乐位置，或将这些位置embedding与token embedding拼接后线性映射的输入构造细节，故不能据此确认这些机制是否存在于全文。
F1：摘要说明该文预测token位置并恢复空间布局，但没有提及按小节插入总结token或其局部聚合用途；因此无法确认该特征，全文是否披露仍未知。
F2：摘要提到token的位置与位置嵌入，但未说明使用小节embedding和节拍embedding，也未描述音乐时序位置编码；不足以确认该特征，相关方法细节仍未知。
F3：摘要提及token表示及位置嵌入，并称防御会移除位置嵌入，但未说明位置与token embedding的拼接或线性映射；因此无法判断该特征，全文输入层细节仍未知。 (cards: card_e8aea0b35b03f85afa5ed941)
  - wrk_d1f711b808ce009402b523e1：已读材料包括 SpecFormer 的摘要，确认该文献提出用于推荐场景的可学习谱软化、谱软化注意力及基于奇异值泰勒展开的谱残差位置编码；这些内容可用于有限比较其总体位置编码设计。摘要未说明音乐小节或节拍位置表示、每小节总结token、位置与token embedding的拼接及线性映射，因此不能据此确认这些具体输入机制，也不能推断整篇文献未披露。
F1：已读摘要列出 SpecFormer 的谱软化模块、注意力机制和谱残差位置编码，但未说明按小节插入总结token或其局部聚合作用；该机制及必要条件无法确认，摘要也不足以确认方法归属细节。
F2：摘要仅提及基于奇异值泰勒展开的谱残差位置编码，没有说明小节embedding与节拍embedding如何共同表示音乐时序位置；目标特征的关键机制未获确认，不能据此判为不符。
F3：摘要未描述将小节、节拍信息与token embedding拼接并经线性层映射的输入流程；因此该组合机制无法判断，摘要也未提供足以确认方法归属的细节。 (cards: card_6066bc8b535f4a5812838dbd)
  - wrk_a201ae8ff20e708c7d94cc74：已读材料为该文摘要，足以确认其研究以字符序列栅格图像替代索引式token embedding，并使用视觉编码器及二维位置编码；可用于有限比较其输入模态与位置编码概况。摘要未说明小节总结token、小节与节拍embedding，或将这些位置embedding与token embedding拼接后线性映射的机制，因此这些特征无法据此判断。
F1：摘要说明该文以字符序列图像替代索引式token embedding，并未提及按小节插入总结token或其局部聚合用途；现有摘要不足以确认该机制是否存在。
F2：摘要提到视觉编码器使用二维位置编码，但未说明小节embedding与节拍embedding共同表示音乐时序位置；二维位置编码不足以确认该特征，具体机制仍未知。
F3：摘要描述图像输入经视觉编码器处理，但未说明小节、节拍信息与token embedding拼接后再经线性层映射；因此无法确认该组合及投影机制。 (cards: card_d7bb9cfc580c6b6fa88312ce)
  - wrk_b98e4e299d06a6a566a3d5ac：已读材料为 SemShareKV 的摘要，确认其使用 token embedding 上的 LSH 模糊匹配，并结合 RoPE 保留位置信息，以选择性复用参考提示的 KV cache。该摘要可用于比较其 token 匹配与位置处理的概述，但未说明小节总结 token、小节与节拍 embedding 的联合表示，或位置与 token embedding 拼接后线性映射的输入构造细节；这些机制在当前已读材料中仍无法确认。
F1：摘要说明该文以 LSH 对 token embedding 进行模糊匹配，并结合 RoPE 保留位置信息，但没有提及按小节插入总结 token 或其局部聚合用途；因此当前材料不足以确认该特征，不能据此推断整篇文献没有。
F2：摘要仅概述使用 RoPE 保留位置信息，未说明以小节 embedding 和节拍 embedding 表示音乐时序位置；具体位置编码机制及其条件无法由当前材料确认。
F3：摘要提到 token embedding 上的 LSH 匹配及 RoPE，但未说明将小节、节拍信息与 token embedding 拼接，也未说明经线性层映射得到最终表示；该输入构造机制在当前材料中无法确认。 (cards: card_2b185b16b9f86c1d433f6387)

**原文核验证据：**
  - rev_ev_5d1f76f3619b05b2b9a21ce7 · wrk_9469e09f5d0e89502455bfcc · parsed_2fa77a0aaba3367c4bc6a55c [0, 8000): 
GENERATING HIGH-QUALITY SYMBOLIC MUSIC
USING FINE-GRAINED DISCRIMINATORS



Zhedong Zhang

Affiliation: Hangzhou Dianzi University, Hangzhou, Zhejiang, China

  
Liang Li

Affiliation: Institute of Computing Technology, Chinese Academy of Sciences, Beijing, China

  
Jiehua Zhang

Affiliation: Xi’an Jiaotong University, Xi’an, Shan Xi, China

  
Zhenghui Hu

Affiliation: Hangzhou Innovation Institute, Beihang University, Hangzhou, Zhejiang, China

  
Hongkui Wang

Affiliation: Hangzhou Dianzi University, Hangzhou, Zhejiang, China

  
Chenggang Yan

Affiliation: Hangzhou Dianzi University, Hangzhou, Zhejiang, China

  
Jian Yang

Affiliation: Macquarie University, Sydney, New South Wales, Australia

  
Yuankai Qi

Affiliation: Macquarie University, Sydney, New South Wales, Australia



Abstract

    
Existing symbolic music generation methods usually utilize discriminator to improve the quality of generated music via global perception of music.
However, considering the complexity of information in music, such as rhythm and melody, a single discriminator cannot fully reflect the differences in these two primary dimensions of music.
In this work, we
propose to decouple the melody and rhythm from music, and design corresponding fine-grained discriminators to tackle the aforementioned issues.
Specifically, equipped with a pitch augmentation strategy, the melody discriminator discerns the melody variations presented by the generated samples.
By contrast, the rhythm discriminator, enhanced with bar-level relative positional encoding, focuses on
the
velocity of generated notes.
Such a design allows the generator to be more explicitly aware of which aspects should be adjusted in the generated music, making it easier to mimic human-composed music.
Experimental results on the POP909 benchmark demonstrate the favorable performance of the proposed method compared to several state-of-the-art methods
in terms of both objective and subjective metrics.
More demos are available at https://zzdoog.github.io/fg-discriminators/.

  



1 Introduction



Due to the high-level representation of music based on Musical Instrument Digital Interface (MIDI) and its variants, symbolic music generation models do not need to learn how to create the sounds of various instruments so that they can focus more on the music itself [12, 17, 2].
Since the high-level discrete tokens of music are similar to words of text, transformer-based models [9, 8, 10, 18] have been widely applied in symbolic music generation, and towards the goal of generating high-quality music in recent years.
Most symbolic music generation models are trained to maximize the likelihood of observed sequences.
These methods can learn the patterns of discrete token sequences and ensure statistical consistency, but they may suffer from noticeable quality degradation when generating complex music sequences due to exposure bias [16].



 Refer to caption 
Figure 1: (a) Main structure of conventional GAN-based method with coarse-grained global discriminator. (b) The structure of proposed fine-grained discriminators architecture.



Some studies [16, 25, 4] have attempted to address the aforementioned issues by introducing adversarial loss [6].
They enhance the generative model by utilizing the feedback from the discriminator based on the discriminator’s discernment on generated and real music.
Despite the progress,
their discriminators cannot explicitly reflect the defects in terms of two important music properties: melody and rhythm, due to the lack of corresponding designs.
According to music perception theory, melody and rhythm are two primary dimensions of music [5]. They respectively represent the arrangement of musical pitches in a particular order and the progression patterns of notes, which constitute the core of music composition [11].
Well-sounding music should feature a stable melody with rich variation, supported by a rhythmic framework that maintains smooth and varied progressions [5].
Lacking an effective targeted model, the quality of music generated by existing methods is limited.




To address the above problems, we propose a novel architecture with fine-grained discriminators for symbolic music generation, as shown in Fig. 1.
Aiming to provide fine-grained adversarial feedback to the generator, we first design a decoupling module to well disentangle the melody and rhythm information from music.
Specifically, we mask all the note velocity and note pitch tokens with the same token [Mask] in the sequence respectfully to extract melody and rhythm information from the original music sequence.
After decoupling, we design the corresponding fine-grained melody and rhythm discriminator for the generator.
To discriminate whether the melodies of generated music closely resemble real data,
a pitch augmentation strategy is used in the melody discriminator to reduce the impact of the absolute pitch.
Correspondingly, we design a fine-grained rhythm discriminator elaborately.
By devising a bar-level relative positional encoding to enhance the discriminator to better capture the rhythm pattern within the local structure.




The contributions of this paper are summarized below:


 \bullet  

We propose a fine-grained discriminators architecture for melody and rhythm respectfully in symbolic music generation domain, which is more aligned with music perception theories.




 \bullet  

We design a melody-rhythm decoupling module for symbolic music and incorporate pitch enhancement strategies and bar-level relative position encoding to enhance the corresponding fine-grained discriminators, providing elaborate feedback to the generator.




 \bullet  

Extensive experiments show the favorable performance of our method in terms of both objective metrics and subjective listening tests. More generated examples are available at supplementary materials.







 Refer to caption 
Figure 2: 
Main framework of the proposed symbolic music generation model, consists of three main components: a music generator and two fine-grained discriminators — rhythm discriminator and melody discriminator.




2 METHODOLOGY



The proposed model consists of an auto-regressive symbolic music generator and two fine-grained discriminators as shown in Fig. 2.
First, the generator takes a representative condition music sequence  c  as the input, and attempts to generate whole music sequence align with the condition.
Then, during the generator optimization, the fine-grained melody and rhythm discriminators provide more precise feedback to the generator by decoupling and analyzing the output of the generator.
Simultaneously, the fine-grained discriminators continually enhance their discriminatory abilities relying on samples generated by the evolving generator to provide further feedback to the generator.
The value function of the generator and fine-grained melody and rhythm discriminators are defined as follows:




	
 \begin{split}&\min_{G_{\theta}}\max_{D_{m},D_{r}}V=\{\mathbb{E}[logD_{m}(s_{r})]+\mathbb{E}[logD_{r}(s_{r})]+\\
&\mathbb{E}[log(1-D_{m}(G_{\theta}(c)))]+\mathbb{E}[log(1-D_{r}(G_{\theta}(c)))]\},\end{split} 	
	
(1)	


where the  G ,  D_{m} , and  D_{r}  denote the generator,melody discriminator,
and rhythm discriminator respectively.
 \theta  and  s_{r}  denote the parameter of the generator and real sample from the dataset respectively.




2.1 Generator



We adopt the seq2seq symbolic music generation transformer model [19] as our generator.
It takes condition music sequence as input and generates a complete and harmonious music composition that aligns with the input.
The condition music sequence is the thematic material of each music composition, implies the main idea of the whole composition, retrieved from the complete music by clustering algorithm [19].
The overall loss function of the generator as follows:




	
 \mathcal{L}_{G}=\mathcal{L}_{NLL}+\alpha\cdot\mathcal{L}_{adv\_{Melody}}+\beta\cdot\mathcal{L}_{adv\_{Rhythm}}, 	
	
(2
  - rev_ev_3ad912072710f808403136fe · wrk_9469e09f5d0e89502455bfcc · parsed_2fa77a0aaba3367c4bc6a55c [8000, 16000): )	





	
 \mathcal{L}_{NLL}=\sum_{n=1}^{N}-logP(x_{n}|\theta,x_{1:n-1},c), 	
	
(3)	


where the  \alpha  and  \beta  are pre-defined hyper-parameters.
Details of the two adversarial losses are in the following sections.
Note that our fine-grained discriminators architecture applies equally to other state-of-the-art music generation methods.






2.2 Melody Discriminator with Pitch Augmentation Strategy



Melody is one of the primary properties of music.
It provides a tuneful and recognizable musical line that serves as a focal point for listeners.
The arrangement of pitches in a particular order and duration forms the melody [15].
Traditional NLL-trained models perform poorly in generating long and harmonious melodies due to the lack of specific guidance.
To deal with this issue, we propose a melody discriminator with a pitch augmentation strategy to facilitate the discrimination of the melody in generated music.




First, we decouple the melody information from symbolic music
by replacing all the [Note-Velocity] tokens with the [mask] token.
Then, to enhance our melody discriminator, we augment the original data via uniformly raising or decreasing the absolute pitch of all original notes to simulate the melody in different voice parts, as shown in Fig. 2 top right.
All these decoupled melody data are fed into the melody discriminator which uses an encoder-only transformer with a multi-head self-attention mechanism as backbone [21].
During the adversarial training process, the adversarial loss from the melody discriminator and back-propagation gradients to the melody discriminator are formulated as :




	
 \begin{split}\mathcal{L}_{adv\_{Melody}}=\frac{1}{N}\sum_{i=1}^{N}[log(1-D_{m}(G_{\theta}(c^{(i)})))],\\
\nabla_{\theta_{m}}\frac{1}{N}\sum_{i=1}^{N}[log(D(s_{r}^{(i)})+log(1-D_{m}(G_{\theta}(c^{(i)})))],\end{split} 	
	
(4)	


where  \theta_{m}  denotes the parameter
of melody discriminator,  s_{r}^{(i)}  and  c_{r}^{(i)}  denote as  i -th ground truth and conditional input.






2.3 Rhythm Discriminator with Bar-level Relative Positional Encoding


 Refer to caption 
Figure 3: 
Illustration of the proposed bar-level relative positional encoding (RPE).
The relative position accumulates from the previous [Bar] token to the next [Bar] token,
implemented by learnable embedding, and then added to the token embedding with the vanilla positional embedding.


In addition to melody, rhythm is another crucial property of music, as it reflects the progression of notes and variations in velocity, governing the dynamics of music [7].
To improve the quality in terms of rhythm, we design a fine-grained rhythm discriminator.




To facilitate the discriminator to focus on rhythms instead of other music elements,
we decouple rhythm information from the music by
replacing the
[Note-On-Pitch] token with the [Mask] token.
Apart from that, we observe that the symbol “bar” plays a fundamental role in organizing and structuring music, which therefore can help establish the rhythmic framework of the music [14].
Based on this observation, we introduce a bar-level relative positional encoding as shown in Fig. 3.
It accumulates position starting from the beginning of each bar and resets at the beginning of the next bar, i.e \ldotp , from [Bar] token to next [Bar] token, embeds the bar-level relative position information into the decoupled music rhythm sequence.
Like other relative position embedding implementations, our bar-level position embedding is also learnable.
The general position encoding of a symbolic music token, e.g.,  t -th in the whole sequence and  x -th within the current bar, is defined as follows:







	
 A_{t,x}=cos/sin(t/1000^{2i/d})+W_{BRPE}[\delta(x,1),\delta(x,2),\dots], 	
	
(5)	





where the first part is traditional sine and cosine position encoding in the Transformer, the  W_{BRPE}  is a learnable matrix, and  \delta(\cdot)  is dirichlet function.
The rhythm discriminator shares similar back-propagation and adversarial loss to the generator as the melody discriminator in Equation (4).








3 EXPERIMENTS



3.1 Experimental Setting



Dataset and preprocess. We employ the POP909 dataset [22] for performance evaluation.
There are three separate tracks in each arrangement in the dataset: MELODY, BRIDGE and PIANO.
To encode a MIDI file into a sequence of discrete tokens, we adopt the REMI-like [10] encoding method.
In detail, we use metric-related tokens [Bar], [Tempo], [Position] and note-related tokens [Note-On-Pitch], [Note-Duration] and [Note-Velocity] to represent music, as shown in the generator part of Fig. 2.
For fair comparisons, we retrain all the baseline models using the same data as ours, and reserve 4% of them only for evaluation where all models take the same music piece as the condition or the prefix sequence.




Implementation Details. The proposed melody and rhythm discriminators use a 6-layer encoder-only Transformer as the backbone.
Both of them have 8 heads for multi-head attention, 256 hidden dimensions, 1,024-dim feed-forward layers, and ReLU as the activation function.
In the first stage, we pre-train the generator along with all baseline models using Adam optimizer ( \beta_{1} =0.9 and  \beta_{2} =0.99) [13] until the training NLL loss model below 0.55.
Afterward, we pre-train the melody and rhythm discriminator using the dataset and the output of the trained generator for 120 epochs.
During adversarial training, both  \alpha  and  \beta  are set to 0.15, and using the same optimizer in the first stage to train the generator for 100 epochs.




Baselines. 1) GT [22]: the above-mentioned 4% of the dataset which is not included in the training set or validation set.
2) Music Transformer (MT) [9]: pioneer algorithm that successfully applied the transformer model to the domain of symbolic music generation.
3) Theme Transformer (TT) [19]: a theme-conditioned music generation model optimized by NLL loss only.
4) Anticipatory Music Transformer (AMT) [20]: the current state-of-art model for piano music generation based on transformer.
5) WGAN [25]: music generation model that utilizes a conventional
global discriminator which will primarily serve to validate the effectiveness of our proposed fine-grained discriminator approach.
6,7) Ours (wRo) & Ours (wMo): our model uses only rhythm discriminator or melody discriminator in the adversarial training.
8) Ours: the complete fine-grained discriminator model.






3.2 Objective Evaluation



Evaluation Metrics.
We employ various metrics to demonstrate the comprehensive performance of the models.
First, following  [23, 3], we adopt 1) pitch class entropy, 2) scale consistency, and 3) groove consistency to evaluate entropy of the normalized note pitch class histogram, largest pitch-in-scale rate over all major and minor scales, and mean hamming distance of the neighboring measures.
Then, we calculate the 4) pitch and 5) velocity divergence between the generated and real music to measure the distribution similarity in melody and rhythm respectively.
Furthermore, we utilize a pre-trained music understanding model MIDI-BERT [1] and transform the music into feature vectors.
The cosine 6) MIDI-BERT similarity between generated and real music can measure the proximity of generated music to real music in a higher-level feature.




Table 1: The results of objective evaluation. For the pitch class entropy, groove consistency and scale consistency, a closer value to that of ground truth is considered better. Mean values
and 95% confidence intervals are reported. Red and blue fonts denote the best and second-best performance, respectively. 



	
 


Pitch Class

Entropy
	
 


Groove

Consistency
	
 


Scale

Consistency
	
 


Pitch

Divergence \downarrow 
	
 


Velocity

Divergence \downarrow 
	
 


MIDI-BERT

Similarity \uparrow 
	


GT [22]	
 2.7726\pm 0.0012 	
 0.9889\pm 0.0023 	
 0.9799\pm 0.0029 	
-	
-	
-	


MT [9]	
 2.5907\pm 0.0035 	
 0.9876\pm 0.0029 	
 0.9634\pm 0.0039 	
 0.709
  - rev_ev_7aa01d8dd8bfa902070f0df1 · wrk_9469e09f5d0e89502455bfcc · parsed_2fa77a0aaba3367c4bc6a55c [16000, 24000): 2\pm 0.0085 	
 0.3529\pm 0.0089 	
 0.3073\pm 0.0046 	


TT [19]	
 2.6749\pm 0.0073 	
 0.9572\pm 0.0038 	
 0.9706\pm 0.0020 	
 0.1470\pm 0.0007 	
 0.0904\pm 0.0011 	
 0.2809\pm 0.0027 	


AMT [20]	
 2.7133\pm 0.0094 	
 0.9165\pm 0.0043 	
 0.9792\pm 0.0033 	
 1.3645\pm 0.0165 	
 0.6346\pm 0.0132 	
 0.2921\pm 0.0025 	


WGAN [16]	
 2.6437\pm 0.0129 	
 0.9575\pm 0.0064 	
 0.9739\pm 0.0074 	
 0.1516\pm 0.0012 	
 0.0824\pm 0.0010 	
 0.2733\pm 0.0012 	


Ours (wRo)	
 2.7123\pm 0.0088 	
 0.9579\pm 0.0020 	
 0.9735\pm 0.0047 	
 0.1598\pm 0.0028 	
 0.0625\pm 0.0012 	
 0.3103\pm 0.0030 	


Ours (wMo)	
 2.7590\pm 0.0021 	
 0.9553\pm 0.0045 	
 0.9743\pm 0.0035 	
 0.1368\pm 0.0014 	
 0.0726\pm 0.0031 	
 0.3205\pm 0.0028 	


Ours	
 2.7164\pm 0.0024 	
 0.9583\pm 0.0022 	
 0.9763\pm 0.0026 	
 0.1282\pm 0.0013 	
 0.0675\pm 0.0021 	
 0.3239\pm 0.0026 	






Compared with SOTA methods.
Table 1 shows the comparison results. We can observe that the introduction of the fine-grained melody discriminator makes our model closer to the ground truth on pitch class entropy, scale consistency, and pitch distribution divergence.
Regarding rhythm, we can see that our model and Music Transformer [9] outperform other models in groove consistency, suggesting better rhythm control and more stable groove.
With the inclusion of the rhythm discriminator, music generated by our model is also closer to ground truth in note velocity distribution.
In terms of MIDI-BERT similarity, which largely reflects the overall quality of the generated music, our complete model achieves the highest average similarity.
This suggests that according to the pre-trained music understanding model, music generated by our model exhibits a closer resemblance to human music compositions, both in style and musical quality.




Overall, compared to the conventional GAN-based baseline model WAGN [16] and other benchmark models, our model achieves superior performance in objective performance metrics attributable to the fine-grained tuning of the generator by melody and rhythm discriminators.






3.3 Subjective Evaluation



To assess the quality of music samples generated by our model, we conduct a listening test with 17 survey participants.
Ten of them can play at least one musical instrument and understand basic music theory.
We provide 6 sets of 30 music samples for participants, consisting of ground truth and samples generated by each model.
All generated MIDI files are rendered to audio using MuseScore General SoundFont [3].
In the questionnaire, each participant is asked to listen to all 30 samples and then rate them on a scale of 1 to 5 according to three criteria—coherence, richness, and overall. Results are reported in Table 2.




Table 2: The results of the subjective evaluation. Mean values and 95% confidence intervals are reported.


	
Coherence	
Richness	
Overall	


GT [22]	
 3.98\pm 0.18 	
 4.15\pm 0.23 	
 4.06\pm 0.10 	


MT [9]	
 3.56\pm 0.24 	
 2.94\pm 0.18 	
 3.37\pm 0.33 	


TT [19]	
 3.21\pm 0.20 	
 3.48\pm 0.16 	
 3.44\pm 0.32 	


AMT [20]	
 3.43\pm 0.34 	
 3.32\pm 0.27 	
 3.39\pm 0.24 	


WGAN [16]	
 3.60\pm 0.35 	
 3.57\pm 0.29 	
 3.59\pm 0.26 	


Ours	
 3.68\pm 0.28 	
 3.81\pm 0.25 	
 3.71\pm 0.26 	




The results show that our model achieves higher scores across all criteria than other models.
It’s worth noticing that while Music Transformer [9] surpasses our model in terms of the groove consistency metric in objective evaluation, it is less favorable than our model in terms of coherence and richness in subjective listening tests, especially richness.
Based on the feedback from survey participants, we find that the music generated by Music Transformer contains a larger amount of repetition, leading to a monotonous listening experience.
Benefiting from the fine-grained adversarial optimization, our model outperforms the SOTA single discriminator method WGAN.
The performance improvements demonstrate the effectiveness of our method on both coherence and richness aspects and overall quality.






3.4 Ablation Studies and Qualitative Evaluation



As shown in Table 1, when using only the fine-grained melody discriminator, our method has shown a significant improvement compared to other baseline models in metrics strongly related to melody such as pitch class entropy, scale consistency, and pitch divergence, reaching a closer level to real music.
Moreover, since melody and pitch are the core components of music expression [24], the melody discriminator enables the model to generate more realistic music, as indicated by the outstanding MIDI-BERT similarity.
When solely using the fine-grained rhythm discriminator, our method also achieves better performance than baseline models in velocity divergence and MIDI-BERT similarity, proving the effectiveness of both fine-grained discriminators.






 Refer to caption 
((a)) Note Pitch Distribution


 Refer to caption 
((b)) Note Velocity Distribution



Figure 4: 
Quantitative analysis.
(a) & (b)Visualization of the note pitch and note velocity distribution of music generated by different models and the Ground Truth.



Fig. 4 (a) and (b) visualize the pitch and velocity distribution between the music generated by different models and the ground truth.
We approximate each distribution to a normal distribution for better comparison.
It can be observed that benefiting from the fine-grained melody and rhythm discriminators, our model is closer to real music in both attributes.



 Refer to caption 
Figure 5: The PCA visualization results of music feature obtained from MIDI-BERT [1].



To better evaluate the effectiveness of our method, we compute the feature vectors of music generated by each model along with the ground truth using the pre-trained music understanding model MIDI-BERT [1].
We utilize PCA algorithm to reduce the high-dimensional feature vectors to 2 dimensions and visualize the feature vectors in Fig. 5.
It is evident that the music generated by other baseline models exhibits a noticeable domain gap compared to the ground truth, while MIDI-BERT can effectively distinguish whether they are real music or not.
Music Transformer [9] and AMT [20] are trained solely using maximum likelihood as a training objective function, thus they suffer from quality degradation caused by exposure bias.
Therefore, music generated by them has a certain degree of uniformity, with their feature vector distributions being highly concentrated.



 Refer to caption 
Figure 6: WGAN [16], AMT [20], and our model’s generated examples and their corresponding ground truth music piece.



WGAN [16] alleviates quality degradation through adversarial loss, resulting in a more dispersed distribution of its feature vectors compared to the previous two, but still exists a considerable gap from the ground truth.
Equipped with fine-grained discriminators, our model’s style vectors exhibit a distribution that closely resembles the ground truth and also diversifies itself.




Fig. 6 illustrates examples generated by both our model, WGAN [16] and AMT [20] when giving the same condition.
Compared to other models, our generated example exhibits a closer resemblance to the ground truth in terms of melody design and transitions (highlighted by the green bounding boxes).
The example from AMT [20] and WGAN [16] exhibits some disharmony caused by abnormal notes and discrepant rhythm patterns (highlighted by the red bounding box).








4 Conclusion



This work proposes a fine-grained discriminators architecture for the symbolic music generation task.
We decouple the music into melody and rhythm for independent discrimination, which provides the generator with more specific feedback.
We also devise a pitch augment strategy and a bar-level relative positional encoding scheme to enhance the learning of melody discriminator and rhythm discriminator, respectively.
Extensive objective and subjective results demonstrate the effectiveness of the proposed method.






References



      

  - rev_ev_987bd1cf80a4fcf763f47212 · wrk_3da2ae7a3663f8d69d3d1829 · parsed_db092a273475916ef9fd68ac [0, 8000): 
Fusion Matters: Length-Aware Analysis of Positional-Encoding Fusion in Transformers



Mohamed Amine Hallam

Affiliation: School of Computer Science and Technology

Affiliation: Harbin Institute of Technology

Email: 25sf51027@stu.hit.edu.cn

  
Kuo-Kun Tseng

Affiliation: School of Computer Science and Technology

Affiliation: Harbin Institute of Technology

Email: kktseng@hit.edu.cn



Abstract

    
Transformers require positional encodings to represent sequence order, yet most prior work focuses on designing new positional encodings rather than examining how positional information is fused with token embeddings. In this paper, we study whether the fusion mechanism itself affects performance, particularly in long-sequence settings. We conduct a controlled empirical study comparing three canonical fusion strategies—element-wise addition, concatenation with projection, and scalar gated fusion—under identical Transformer architectures, data splits, and random seeds. Experiments on three text classification datasets spanning short (AG News), medium (IMDB), and long (ArXiv) sequences show that fusion choice has negligible impact on short texts but produces consistent gains on long documents. To verify that these gains are structural rather than stochastic, we perform paired-seed analysis and cross-dataset comparison across short, medium, and long sequence regimes. Additional experiments on the ArXiv dataset indicate that the benefit of learnable fusion generalizes across multiple positional encoding families. Finally, we explore a lightweight convolutional gating mechanism that introduces local inductive bias at the fusion level, evaluated on long documents only. Our results indicate that positional-encoding fusion is a non-trivial design choice for long-sequence Transformers and should be treated as an explicit modeling decision rather than a fixed default.

  



     
     
    




	



August 24, 2026



  



1 Introduction



Transformers have become the dominant architecture for sequence modeling across natural language processing tasks, including text classification, machine translation, and long-document understanding. Because self-attention is inherently permutation-invariant, positional information must be injected explicitly in order to represent token order. As a result, positional encodings have been a core component of Transformer architectures since their introduction.[1]




A substantial body of prior work has focused on what positional information should be encoded. This includes sinusoidal encodings, learned absolute embeddings[1], relative position representations[2], rotary embeddings[3], and bias-based formulations[4]. These approaches differ in how they represent order, distance, or relative position, and many have been proposed specifically to address limitations of Transformers on long sequences.




However, an orthogonal and largely overlooked design choice concerns how positional encodings are fused with token embeddings. In most standard implementations, positional encodings are injected via simple element-wise addition. This practice implicitly assumes that positional information should contribute uniformly across tokens and layers, and that its influence should be fixed rather than learned. While this assumption has become a de-facto default, it is rarely justified explicitly and is seldom questioned in empirical studies.




This omission is notable given recent trends in long-context modeling. Modern benchmarks increasingly involve long documents, such as scientific articles, legal texts, and multi-paragraph narratives, where positional relevance may vary substantially across the sequence. In such settings, treating positional information as a uniform additive signal may be unnecessarily restrictive. Yet, despite extensive work on alternative positional encoding representations, the fusion mechanism itself is typically held fixed.[5, 6]




In this work, we isolate the positional-encoding fusion operator as an independent modeling variable. Rather than proposing a new positional encoding, we ask whether the method used to combine token embeddings and positional encodings materially affects Transformer performance, particularly as sequence length increases. Our focus is intentionally narrow: we hold the Transformer architecture, optimization procedure, data splits, and random seeds constant, and vary only the fusion mechanism.




We investigate three core questions:





1. 

Does the choice of positional-encoding fusion operator affect downstream performance when all other factors are controlled?




2. 

Is any observed effect dependent on sequence length, or does it persist across short, medium, and long documents?




3. 

Can inductive bias be introduced at the fusion level—without modifying attention or the Transformer encoder—to better handle long sequences?





To answer these questions, we conduct a controlled empirical study across three text classification datasets spanning short (AG News), medium (IMDB), and long (ArXiv) sequence regimes. We compare element-wise addition, concatenation with projection, and learnable gating under identical experimental conditions. To rule out stochastic explanations, we perform paired-seed analyses in which fusion methods are compared using identical random seeds and data splits.




Beyond global gating, we further explore a lightweight convolutional gating mechanism applied solely to positional encodings. This design introduces local inductive bias at the fusion stage while leaving the Transformer core unchanged. The goal is not to outperform specialized long-sequence architectures, but to assess whether modest structural bias at the fusion level can yield consistent gains on long documents.




Our results show that positional-encoding fusion is not a neutral design choice. While fusion differences are negligible on short and medium-length datasets—where performance saturates—they produce consistent and statistically stable improvements on long documents. These findings suggest that positional-encoding fusion should be treated as an explicit modeling decision rather than a fixed default. Across long-document classification on ArXiv, scalar gated fusion improves accuracy by approximately 6.5 absolute points over standard additive fusion, while producing no consistent gains on short or medium-length datasets.




Contributions.




This paper makes the following contributions:





• 

We provide the first controlled, cross-dataset study isolating positional-encoding fusion as a modeling variable in Transformers.




• 

We show that learnable fusion mechanisms yield consistent improvements on long-sequence classification, while offering little benefit on short or medium-length texts.




• 

We introduce and evaluate a lightweight convolutional gating mechanism that injects local inductive bias at the fusion level without modifying attention.




• 

We demonstrate robustness of these findings through paired-seed analysis and evaluation across multiple positional encoding families.










2 Related Work



The original Transformer introduces sinusoidal positional encodings that are combined with token embeddings through element-wise addition [1]. Subsequent work explored alternative representations, including learned absolute embeddings, relative position representations [2, 7, 8], rotary embeddings [3], and bias-based approaches such as ALiBi [4]. Variants of relative positional bias have also been adopted in large-scale pretrained models, such as the T5 architecture [9]. Several studies analyze the limitations and extrapolation behavior of existing positional encodings [10, 11], highlighting that the choice of positional representation can significantly affect long-context modeling.

A separate line of research addresses the challenge of modeling long sequences by modifying attention patterns or improving computational efficiency. Sparse-attention architectures s
  - rev_ev_2c6c7f058fa88bcacc34614c · wrk_3da2ae7a3663f8d69d3d1829 · parsed_db092a273475916ef9fd68ac [8000, 16000): uch as Longformer [6] and BigBird [12] reduce the quadratic complexity of self-attention, while approximate or low-rank methods such as Reformer [13], Performer [14], and Linformer [15] enable linear-time attention. Hierarchical encoders such as ETC further target structured long inputs [16]. While effective, these approaches typically introduce architectural changes and retain the standard additive fusion of token embeddings and positional encodings.

Gating and modulation mechanisms have been explored within Transformer architectures to control information flow in attention and feed-forward layers. Examples include gated linear units [17], stabilization techniques for training Transformers [18], and feature-wise modulation mechanisms such as FiLM [19]. Related ideas have also been applied to positional signals within attention [8]. However, these mechanisms are generally applied to intermediate representations rather than to the fusion of token embeddings and positional encodings at the model input.

Across most Transformer variants, the fusion of token embeddings and positional encodings is inherited from the original architecture and implemented as a fixed additive operation [1]. Even when alternative positional representations or attention mechanisms are introduced, the fusion operator itself is rarely varied or analyzed in isolation. In contrast, our work focuses on this under-explored design dimension by systematically evaluating different fusion operators while holding architecture, optimization, and data splits fixed across sequence-length regimes.






3 Method



3.1 Base Model and Positional Encoding



All experiments use a fixed encoder-only Transformer architecture. To avoid confounding factors, the architecture, optimization procedure, and training schedule are identical across fusion variants.




We use sinusoidal positional encodings throughout the main experiments. This choice enables direct comparison across datasets of different lengths and avoids introducing additional variability from alternative encoding schemes.






3.2 Positional-Encoding Fusion Operators



Let  \bm{E}\in\mathbb{R}^{L\times d}  denote token embeddings and  \bm{P}\in\mathbb{R}^{L\times d}  positional encodings, where  L  is sequence length and  d  is model dimension.




3.2.1 Additive fusion (Add)



The standard approach combines token embeddings and positional encodings via element-wise addition:




	
 \bm{H}=\bm{E}+\bm{P}. 	
	
(1)	


This method does not introduce additional parameters and assumes a fixed, uniform contribution of positional information across tokens.






3.2.2 Concatenation with projection (Concat).



Token embeddings and positional encodings are concatenated and projected back to the model dimension:




	
 \bm{H}=\bm{W}\,[\bm{E};\bm{P}],\qquad\bm{W}\in\mathbb{R}^{d\times 2d}, 	
	
(2)	


Where [E;P] denotes concatenation along the feature dimension. This operator allows the model to learn a linear combination of content and positional features.






3.2.3 Gated Addition (Gate-Scalar).



To relax the assumption that positional information should contribute uniformly across all tokens, we introduce a gated fusion mechanism that learns a position-dependent trade-off between token embeddings and positional encodings.




Let  \mathbf{E}\in\mathbb{R}^{L\times d}  denote token embeddings and  \mathbf{P}\in\mathbb{R}^{L\times d}  positional encodings. For each token position  i , we compute a scalar gate based on the concatenation of token and positional representations:




	
 g_{i}=\sigma\!\left(\mathbf{w}^{\top}[\mathbf{E}_{i};\mathbf{P}_{i}]+b\right), 	
	
(3)	


We refer to this variant as Gate-Scalar to distinguish it from more expressive MLP-based gating mechanisms evaluated separately in Supplementary Experiments 11.
where  [\mathbf{E}_{i};\mathbf{P}_{i}]  denotes feature-wise concatenation,  \mathbf{w}\in\mathbb{R}^{2d}  and  b\in\mathbb{R}  are learnable parameters, and  \sigma(\cdot)  is the sigmoid function. 

In all main experiments, the gate is a scalar computed from the concatenation of token and positional representations, This design introduces minimal interaction, ensuring that fusion remains a lightweight modulation rather than a full content–position transformation.




The gate is a scalar value computed independently at each position and shared across feature dimensions.




	
 \mathbf{H}_{i}=g_{i}\,\mathbf{E}_{i}+(1-g_{i})\,\mathbf{P}_{i}. 	
	
(4)	







 Refer to caption 
(a) Additive (Add)


 Refer to caption 
(b) Concat + projection (Concat)



Figure 1: Fusion operators in the evaluated experiments.






3.3 Local Convolutional Positional Gating



In addition to global gated fusion, we explore a local convolutional gating variant evaluated on long documents only. The motivation is to introduce a mild inductive bias that allows the contribution of positional information at a given token to depend on its local neighborhood, without modifying the Transformer encoder or attention mechanism.
We instantiate this local gating using a depth-wise 1D convolution; other local sequence models (e.g., TCNs or shallow MLPs over local windows) are possible but not explored here.




For each token position  i , we compute a scalar gate by applying a depth-wise one-dimensional convolution over the positional encodings:




	
 g_{i}=\sigma\!\left(\sum_{k=-K}^{K}\mathbf{w}_{k}\odot\mathbf{P}_{i+k}\right), 	
	
(5)	


where  \{\mathbf{w}_{k}\}  are learnable depth-wise convolution kernels of size  2K+1 ,  \sigma(\cdot)  denotes the sigmoid function, and  \odot  represents element-wise multiplication.




The fused representation is then obtained using the same convex combination as in global gated fusion:




	
 \mathbf{H}_{i}=g_{i}\,\mathbf{E}_{i}+(1-g_{i})\,\mathbf{P}_{i}. 	
	
(6)	





Unlike global scalar gating (Gate-Scalar), which determines the gate independently at each position, this formulation allows positional relevance to be modulated based on nearby positions. Importantly, the convolution operates solely on the positional encodings and introduces no changes to the self-attention mechanism or Transformer architecture. We evaluate this variant as an exploratory design to assess whether locality-aware fusion provides additional benefits in long-sequence settings.



 Refer to caption 
Figure 2: Local convolutional positional gating (Gate-CNN). The gate is computed from a depth-wise 1D convolution over positional encodings only, then used to mix token and positional features.






4 Experimental Setup



4.1 Dataset



We evaluate on three text classification datasets with increasing sequence length:

  1. Ag News (Short sequences)

  2. IMDB (medium-length sequences)

  3. ArXiv (long documents, up to several thousand tokens)

We focus on classification tasks because they isolate sequence representation quality and avoid confounding factors introduced by decoding or generation.






4.2 Protocol



Across all experiments, data splits and hyperparameters are held fixed across fusion variants, and models are trained using multiple random seeds. For paired comparisons, the same random seed is used across fusion methods, ensuring identical initialization and data ordering. This experimental protocol isolates the effect of the fusion operator and ensures that observed performance differences cannot be attributed to stochastic variation. All fusion operators differ only in the embedding fusion step; the Transformer encoder and attention mechanism are unchanged. Code and reproduction materials are available online [20].








5 Fusion Benchmark Lengths



Table 1: Mean test accuracy (± standard deviation) across fusion strategies using sinusoidal positional encodings



Dataset	
Add	
Concat	
Gate-Scalar	




AG News	
91.15  \pm  0.08	
90.93  \pm  0.11	
91.07  \pm  0.09	


IMDB	
83.28  \pm  0.15	
83.78  \pm  0.13	
83.40  \pm  0.14	


ArXiv	
59.22  \pm  0.32	
63.44  \pm  0.28	
65.73  \pm  0.30	





On AG News and IMD
  - rev_ev_019d9479d3f8cf5e2b5bba06 · wrk_a1eed2c30e482db5c6255f8f · parsed_9d11df7296064285e625607c [0, 8000): 
MDLMPE: Distribution Aware Positional Encoding for Masked Diffusion Language Models



Tong Ling

  
Hang Lei

  
Feng Xiao

  
Changhui Sun

  
Jiahang Xie

  
Hao Liu

  
Lu Liu

  
Yanlong Du



Abstract

    
Masked diffusion language models (MDLMs) enable parallel generation and bidirectional context modeling, but their positional context differs fundamentally from that of autoregressive (AR) models. Whereas AR decoding exposes a contiguous prefix, MDLM denoising produces dynamic, non-contiguous configurations of revealed and masked tokens. Conventional positional encodings such as RoPE capture sequence order and pairwise displacement but remain insensitive to this evolving token-availability structure. To address this limitation, we propose MDLMPE, a positional encoding designed specifically for masked diffusion. To the best of our knowledge, MDLMPE is the first method to make positional representations explicitly aware of the changing revealed/masked configuration. It represents token availability as a binary sequence, applies distance-aware Gaussian weighting, and projects the resulting pattern through a cosine basis to obtain distribution-aware positional features. These features are added to token embeddings and mapped by a lightweight MLP to angular offsets that modulate the standard RoPE phases. Extensive experiments on LLaDA and DREAM demonstrate that MDLMPE generally outperforms conventional positional encoding methods across supervised fine-tuning, pretraining, zero-shot evaluation, and block-diffusion settings. Further ablations show that the complete combination of availability state, Gaussian locality, spectral basis, and embedding injection yields the strongest result. These results establish the evolving token-availability distribution as a useful positional signal for masked diffusion language models.

  



    

1University Chinese Academic of Science

2HUJING Digital Media & Entertainment Group

3State Key Laboratory for Novel Software Technology, Nanjing University, China

4School of Data Science, Fudan University, Shanghai, China



  



1 Introduction



Autoregressive (AR) large language models (radford2019language; brown2020language; touvron2023llama) have transformed language modeling, yet their left-to-right factorization imposes sequential generation and causal, unidirectional attention. Bidirectional pretraining enriches contextual representations, but AR decoding remains sequential. This limitation motivates masked diffusion language models (MDLMs), which iteratively denoise a masked sequence and support parallel generation, flexible generation orders (stern2019insertion), and bidirectional context modeling (nie2025llada; ye2025dream; seeddiffusion2025). Systems including LLaDA (nie2025llada), DREAM (ye2025dream), and LLaDA2.0 (bie2025llada2) show that this paradigm can scale to billions of parameters while retaining competitive language-modeling ability. As scalability becomes established, a more specific question emerges: how should positional context be represented when the visible sequence state changes throughout denoising?




This question arises because MDLM generation exposes a positional structure that AR decoding never encounters. An AR model reveals a contiguous prefix, whereas an MDLM may recover tokens in a non-contiguous order. A token can retain the same absolute index while the semantic evidence available around it changes as other positions are revealed or re-masked. Its prediction depends not only on where it is located, but also on how the available context is organized. Figure 1 shows this contrast by comparing the monotonic AR prefix with the evolving position availability of MDLM generation. As highlighted by the two red boxes, the two masked tokens remain at fixed sequence positions throughout denoising, while the distribution of surrounding tokens continually changes; existing positional encoding methods cannot reflect this evolving contextual structure.



 Refer to caption 
Figure 1: Position availability in AR and masked diffusion generation. AR exposes a contiguous prefix, whereas MDLM denoising reveals a changing, non-contiguous set of response positions.

 Refer to caption 
Figure 2: Instruction post-training accuracies for the four table settings, ordered left to right as LLaDA-8B Tulu, DREAM-7B Tulu, LLaDA-8B SmolTalk, and DREAM-7B SmolTalk. Dashed blue circles denote RoPE and solid orange squares denote MDLMPE.


The limitation becomes clearer when viewed through Rotary Position Embedding (RoPE) (su2024roformer), the mainstream positional encoding used by MDLM backbones. RoPE associates each index with a rotation and represents the relation between two positions through their distance-dependent phase difference. This geometry is suited to AR generation: every visible prefix position contains a real token, so pairwise displacement provides a reliable description of where usable context is located. In an MDLM, however, the same indices and displacement may occur under different revealed/masked configurations. The attention relation should therefore reflect both pairwise distance and the distribution of available evidence around the two positions. This observation suggests three requirements for a position-distribution representation: (i) revealed-token density, which estimates the amount of semantic evidence; (ii) target-relative distance to the revealed-token distribution, which indicates contextual relevance; and (iii) the global topology of the revealed/masked pattern, which distinguishes distributional structures that isolated indices cannot express.




This objective also distinguishes MDLMPE from RoPE adaptations for long-context diffusion models (liu2025longllada; he2025ultrallada). LongLLaDA applies NTK-based extrapolation, while UltraLLaDA modifies RoPE during post-training for 128K contexts. These methods address coordinate behavior beyond the pretraining length; our focus is the revealed/masked availability pattern within the current denoising sequence.




Motivated by this gap, we propose MDLMPE, a positional encoding that makes the denoising state an explicit positional signal. MDLMPE represents real and masked tokens as a binary availability sequence. It then applies target-centered Gaussian weighting so that the representation reflects where revealed evidence lies relative to each token; for an attention pair, the two centered views are averaged into a joint distribution. A cosine-basis projection converts this pattern into distribution-aware features. MDLMPE uses them through two complementary paths: token features are added to embeddings, while a lightweight MLP maps pair features to angular offsets for RoPE. The resulting design preserves RoPE’s relative-position geometry while making both token representations and attention rotations responsive to the evolving mask pattern.




To determine whether this positional signal is useful both when adapting existing checkpoints and when learning from scratch, we evaluate MDLMPE on LLaDA and DREAM. The matched 7B/8B post-training results summarized in Figure 2 show improvements across most knowledge, reasoning, and code tasks on both Tulu and SmolTalk, with broadly comparable performance on the remaining tasks. This consistency across model architectures and training datasets motivates our subsequent controlled evaluations, which cover 100M-parameter pretraining and zero-shot evaluation, block diffusion, and component ablations. Our contributions are threefold:





• 

We introduce MDLMPE, a positional encoding for MDLMs that explicitly models the evolving position-distribution structure induced by the revealed/masked token configuration.




• 

We identify the changing token-availability pattern as a distinctive challenge of MDLM decoding and construct a Gaussian-weighted, cosine-projected representation of this pattern.




• 

Extensive experiments on LLaDA and DREAM demonstrate improvements over conventional posit
  - rev_ev_b22d73c96dad6d059f2805c7 · wrk_a1eed2c30e482db5c6255f8f · parsed_9d11df7296064285e625607c [8000, 16000): ional encodings, while controlled ablations characterize how the MDLMPE components combine.










2 Related Work



Positional encoding.



Position encoding provides the coordinate system through which attention distinguishes order (vaswani2017attention). Existing designs instantiate this role in different ways: absolute encodings attach vectors to indices (devlin2019bert); relative methods modify attention by pairwise displacement (shaw2018self; dai2019transformerxl; he2021deberta); RoPE rotates queries and keys (su2024roformer); and ALiBi adds a head-specific distance bias (press2022alibi). Position Interpolation and YaRN further extend pretrained coordinates to longer contexts (chen2023extending; peng2024yarn).




Although these methods differ in form, they share a fixed-coordinate premise: an index is mapped to a vector, rotation, or bias independently of the current observation state. Extrapolation methods modify the rotary spectrum or training positions—xPos changes the parameterization (sun2023xpos), LongRoPE uses non-uniform rescaling (ding2024longrope), and PoSE trains on skipped indices (zhu2024pose)—but retain this premise. LongLLaDA and UltraLLaDA likewise adapt RoPE for long-context diffusion models (liu2025longllada; he2025ultrallada); MDLMPE addresses a different question by conditioning an in-window position on the observed availability state.




This distinction is largely hidden in AR decoding, where the causal mask and revealed prefix coincide, but becomes consequential in an MDLM that exposes both tokens and masks. An index-only encoding states that two positions are  k  steps apart without indicating whether either has nearby usable evidence. MDLMPE therefore retains RoPE’s index relation while adding the observed/masked configuration to the residual stream and rotary coordinates.






Masked diffusion language modeling.



In parallel, diffusion language modeling has progressed from extending continuous denoising (ho2020denoising; nichol2021improved; song2021scorebased) to categorical states (austin2021d3pm; hoogeboom2021argmax) toward increasingly capable text generators. Diffusion-LM, DiffuSeq, and iterative masked generation establish text settings (li2022diffusionlm; gong2023diffuseq; ghazvininejad2019maskpredict; gu2019levenshtein; chang2022maskgit); SEDD, MD4, RADD, and TESS refine objectives or parameterizations (lou2024sedd; shi2024md4; ou2025radd; mahabadi2024tess); and LLaDA, DREAM, LLaDA2.0, and Seed Diffusion scale the approach (nie2025llada; ye2025dream; bie2025llada2; seeddiffusion2025).




Together, these advances improve diffusion objectives, scale, and generation strategies, yet the denoiser still repeatedly infers missing tokens from a partially observed sequence. Diffusion time is usually encoded globally, whereas the spatial layout of the observed subset remains implicit in mask-token activations and attention. DiffusionBERT, Block Diffusion, and DFlash modify the objective, generation factorization, or speculative-drafting mechanism (he2023diffusionbert; arriola2025blockdiffusion; chen2026dflash). MDLMPE complements these directions: it leaves their generation machinery unchanged and adds a coordinate derived from the realized availability pattern.








3 Method



The preceding discussion identifies a representation gap: masked denoising needs positional signals that follow the changing mask state, distinguish both the amount and location of available evidence, and preserve the geometry of a RoPE-pretrained backbone. MDLMPE meets these requirements with a shared availability encoder and two complementary paths: token-centered features enrich the residual stream, while pair-centered features adjust selected rotary relations.




3.1 Availability-Aware Positional Representation



The first requirement is state sensitivity. Although an MDLM can identify individual [MASK] tokens, their spatial arrangement remains entangled with content. We expose this structure explicitly through a minimal content-free state. For  \bm{x}=(x_{1},\ldots,x_{L}) , define




	
 b_{t}=\mathbb{I}[x_{t}\neq x_{\mathrm{mask}}]a_{t},\qquad b_{t}\in\{0,1\}, 	
	
(1)	


where  a_{t}\in\{0,1\}  excludes attention-invalid positions. The signal therefore changes as soon as a token is revealed, without encoding lexical content or clean targets.




State alone, however, does not express how strongly each revealed position should influence a target. Because nearby and distant evidence need not be equally useful, a normalized truncated Gaussian converts the global mask pattern into a target-relative neighborhood:




	
 w_{i,t}=\frac{\exp\left(-\frac{(i-t)^{2}}{2\sigma^{2}}\right)\mathbb{I}[|i-t|\leq W]a_{t}}{\sum_{u=1}^{L}\exp\left(-\frac{(i-u)^{2}}{2\sigma^{2}}\right)\mathbb{I}[|i-u|\leq W]a_{u}+\varepsilon}, 	
	
(2)	


where  W  is the radius and  \sigma=\max(\rho W,1) . Normalization stabilizes boundaries; truncation controls locality and cost. We use  W/L=3/16  and  \rho=1/4  (e.g.,  W=192 ,  \sigma=48  at  L=1024 ). The symmetric kernel models bidirectional evidence without a learned left/right preference.



 Refer to caption 
Figure 3: Gaussian local encoding for one position (top) and the pair-level distribution used by the rotary branch (bottom). The token-centered upper construction supplies the embedding branch. For an attention pair  (i,j) , the implemented rotary branch averages the two weighted sequences as  g_{ij,t}=\tfrac{1}{2}(g_{i,t}+g_{j,t}) .


Local weighting makes the representation target-relative, but a weighted count would still collapse equal-density layouts. We therefore preserve their topology on RoPE’s multiscale frequency grid. For  F=d_{h}/2  rotary pairs, let  c_{t,f}=\frac{1}{2}[1+\sin(t\omega_{f})]  be a nonnegative shifted-sine coordinate and form




	
 \displaystyle u_{i,f} 	
 \displaystyle=\sum_{t=1}^{L}w_{i,t}b_{t}c_{t,f}, 	
	
(3)	


	
 \displaystyle d_{i,f} 	
 \displaystyle=\sum_{t=1}^{L}w_{i,t}a_{t}c_{t,f}+\varepsilon,\qquad r_{i,f}=\frac{u_{i,f}}{d_{i,f}}. 	
	


with  0\leq r_{i,f}\leq 1 . Low frequencies summarize broad availability and higher frequencies retain finer changes, distinguishing the equal-density layouts in Figure 4.




Once this topology has been encoded, it must enter the model at the granularity required by each path. Let  \bm{u}_{i}=(u_{i,1},\ldots,u_{i,F})  and  \bm{d}_{i}=(d_{i,1},\ldots,d_{i,F})  denote the token-centered availability numerator and its all-valid reference. Token embeddings use  \bm{z}_{i}=\bm{W}_{p}\bm{u}_{i}+\bm{b}_{p}  and  \widetilde{\bm{e}}_{i}=\bm{e}_{i}+\gamma\bm{z}_{i} , with  \gamma\leq 0.10  initialized to  0.01 . For the pair branch, define  \bm{A}_{i}\equiv\bm{u}_{i}  and  \bm{D}_{i}\equiv\bm{d}_{i} . The symmetric pair feature is




	
 \bm{r}_{ij}=g(\bm{A}_{i},\bm{D}_{i},\bm{A}_{j},\bm{D}_{j}),\qquad[\bm{r}_{ij}]_{f}=\frac{A_{i,f}+A_{j,f}}{D_{i,f}+D_{j,f}}, 	
	
(4)	


which is equivalent to  u_{ij,f}=\tfrac{1}{2}(u_{i,f}+u_{j,f}) ,  d_{ij,f}=\tfrac{1}{2}(d_{i,f}+d_{j,f}) , and  r_{ij,f}=u_{ij,f}/d_{ij,f}  in Figure 3. Thus  \bm{u}_{i}  describes one token’s surroundings, whereas  \bm{r}_{ij}  summarizes the joint context used by an attention pair. Appendices A and F provide safeguards and deterministic analyses.



 Refer to caption 
Figure 4: Equal-density availability patterns produce different deterministic MDLMPE signatures under the default geometry. Each length-256 mask reveals exactly 64 positions (25%); the dashed line marks the center target. With  W/L=3/16 ,  \sigma/W=1/4 , and a fixed RoPE frequency grid, local, uniformly spaced, edge-clustered, and periodic arrangements yield distinct vectors  \{r_{i,f}\}_{f} . The figure illustrates representational topology, not learned embeddings or benchmark outcomes.




3.2 Availability-Conditioned Rotary Adaptation



The pair feature now captures joint context, but replacing RoPE angles with it would discard pretrained displacement geometry. MDLMPE instead uses this information as a b
  - rev_ev_2603b5ab8a327d29e0260445 · wrk_a1eed2c30e482db5c6255f8f · parsed_9d11df7296064285e625607c [16000, 24000): ounded residual, beginning with the fixed angularization




	
 \bm{s}_{ij}=\arccos(2\bm{r}_{ij}-\bm{1})-\tfrac{\pi}{2}\bm{1}, 	
	
(5)	


where  \arccos  is applied elementwise. The inverse-cosine map spreads the normalized availability range over a stable angular domain, while the subsequent learnable transformation determines how this signal should interact across frequencies;  \bm{s}_{ij}  is therefore an intermediate coordinate rather than a rotary angle. To make the high-level path in Figure 5 explicit, a shared hidden layer applies a linear transformation and SiLU activation to  \bm{s}_{ij} , producing  \bm{\psi}_{ij}\in\mathbb{R}^{H} , where  H=\max(16,F/2)  by default. Each frequency-specific output head then maps  \bm{\psi}_{ij}  to the phase residual  \delta_{ij,f}=h_{f}(\bm{\psi}_{ij}) :




	
 h_{f}(\bm{\psi}_{ij})=\tau_{\max}\tanh(\bm{w}_{2,f}^{\top}\bm{\psi}_{ij}+b_{2,f}). 	
	
(6)	


Here  \tau_{\max}=0.25 ,  \bm{w}_{2,f}^{\top}  is the  f th row of the shared output layer, and the output heads are zero initialized. This gives the high-level computation  \bm{r}_{ij}\!\rightarrow\!\bm{\psi}_{ij}\!\rightarrow\!\delta_{ij,f} . Let  \bar{\bm{q}}_{i,f}=\bm{R}(i\omega_{f})\bm{q}_{i,f}  and  \bar{\bm{k}}_{j,f}=\bm{R}(j\omega_{f})\bm{k}_{j,f}  denote the ordinary RoPE-rotated two-dimensional query and key pair. The adapted pair contribution is




	
 S_{ij,f}=\begin{cases}\bar{\bm{q}}_{i,f}^{\top}\bar{\bm{k}}_{j,f},&f\in\mathcal{F}_{\mathrm{RoPE}},\\
\bar{\bm{q}}_{i,f}^{\top}\bm{R}(\delta_{ij,f})\bar{\bm{k}}_{j,f},&f\in\mathcal{F}_{\mathrm{MDLMPE}},\end{cases} 	
	
(7)	


with  |\mathcal{F}_{\mathrm{MDLMPE}}|\approx F/2  and  S_{ij}=\sum_{f}S_{ij,f}/\sqrt{d_{h}} . Equivalently, the angular relation used by attention is




	
 \Delta\phi_{ij,f}=\begin{cases}(j-i)\omega_{f},&f\in\mathcal{F}_{\mathrm{RoPE}},\\
(j-i)\omega_{f}+\delta_{ij,f},&f\in\mathcal{F}_{\mathrm{MDLMPE}}.\end{cases} 	
	
(8)	


The construction thus preserves the familiar displacement relation and augments it only where the observed context provides additional structure. Every adapted pair retains RoPE’s displacement term while adding joint-context information; clipping  \arccos  prevents endpoint singularities, and bounding  \bm{\delta}_{ij}  limits the perturbation.



 Refer to caption 
Figure 5: System-level view of the high-level two-branch architecture. The token feature  \bm{u}_{i}  supplies the enabled embedding branch, while the pair feature  \bm{r}_{ij}  supplies the shared MLP and bounded RoPE residual; half of the interleaved rotary pairs remain ordinary RoPE. The pair feature  \bm{r}_{ij} , its MLP transformation  \bm{\psi}_{ij} , and the resulting phase residual  \delta_{ij,f}  are defined in the main text.




3.3 Checkpoint-Compatible Integration



The preceding construction is useful in large backbones only if its additional expressivity can be introduced without disturbing the pretrained interface. LLaDA and DREAM therefore share one module that builds availability from token IDs and the validity mask, computes Gaussian summaries once per forward pass, and reuses them across layers. Hidden size, tokenizer, denoising schedule, and output head are unchanged.




Because pair-conditioned phases are evaluated inside attention, fused kernels require an MDLMPE-aware extension; the reference implementation evaluates these phases in query blocks. Local aggregation costs  O(LWF) , the enabled embedding projection costs  O(LFd) , and pair-phase evaluation adds  O(L^{2}FH)  for the shared map before the selected-frequency score update. A query block of size  C  bounds extra working storage by  O(CLF) .




Frequency and head allocation.



Within this implementation, one availability representation is shared across the model rather than divided into four view groups. Rotary pairs alternate between RoPE and MDLMPE, giving an approximately 50/50 split: unchanged pairs preserve a direct checkpoint path, while interleaving covers the frequency range. Training from scratch and inference activate all key–value heads. During instruction post-training, the active fraction rises linearly from zero at 10% of updates to one at 90%; selected heads are distributed approximately uniformly, and grouped query heads follow their key–value head.






Implementation details.



Numerical safeguards preserve this gradual integration in practice. Availability is constructed before rotary embedding and excludes invalid positions. The basis and Gaussian are fixed and symmetric; denominators and  \arccos  inputs are clamped for mixed precision. Zero-initializing the phase-MLP output starts the rotary path exactly at RoPE, while the bounded embedding gate controls the second residual path.




Finally, the availability signal is always recomputed from the information actually visible to the denoiser. During pretraining,  \bm{b}  is obtained from the sampled corruption state; during instruction post-training, it includes the prompt and revealed response tokens but excludes masked response targets. The same operation is repeated after each inference update. Training and inference therefore expose MDLMPE to the same information pattern, preventing the positional feature from leaking clean responses.







Metric	
LLaDA-8B	
DREAM-7B	


	
T RoPE	
T MDLMPE	
S RoPE	
S MDLMPE	
T RoPE	
T MDLMPE	
S RoPE	
S MDLMPE	


MMLU (5)	
60.3	
60.5	
61.1	
60.7	
62.2	
63.8	
64.3	
63.6	


MMLU-Pro (0)	
41.8	
42.3	
39.2	
41.4	
45.1	
44.5	
42.2	
43.6	


HellaSwag (0)	
68.6	
71.4	
70.4	
69.3	
67.5	
67.4	
71.4	
73.1	


ARC-C (0)	
60.7	
63.2	
58.3	
59.9	
65.3	
66.6	
62.1	
64.0	


GSM8K (4)	
67.4	
70.1	
68.2	
68.5	
71.2	
70.8	
70.0	
70.5	


MATH (4)	
30.2	
29.3	
31.7	
32.2	
35.5	
36.4	
32.8	
33.6	


HumanEval (0)	
42.3	
44.6	
38.6	
39.3	
50.4	
52.8	
51.6	
51.4	


MBPP (4)	
40.7	
40.3	
39.6	
39.4	
42.4	
43.0	
43.5	
43.8	



Table 1: Instruction post-training results on Tulu (T) and SmolTalk (S), transposed for metric-wise comparison. Every RoPE/MDLMPE column pair starts from the same RoPE-pretrained checkpoint.






3.4 Compatibility with Blockwise Denoising



Having defined the encoder independently of a particular sampler, we next consider whether the same representation remains meaningful under blockwise generation. If  q_{s}  is the active-block boundary and  \mathcal{P}  the prompt, blocked context exposes  \mathcal{P}\cup\{t:t\leq q_{s}\} , whereas the LLaDA-style regime exposes the full partially denoised response. MDLMPE encodes no block ID; it recomputes  \bm{b}  from the state presented to attention and applies the same dual-path construction. It therefore supports both factorizations without changing the objective, schedule, or update rule.








4 Experiments



4.1 Experimental Design



The method makes claims at several levels—checkpoint compatibility, from-scratch positional bias, robustness to changing visibility, and component interaction—so we organize the evaluation around these four questions. For checkpoint adaptation, we conduct instruction post-training of LLaDA-8B and DREAM-7B on Tulu-3 and SmolTalk, using supervised fine-tuning (SFT) as the optimization recipe (lambert2024tulu3; allal2025smollm2smolgoesbig). To isolate the positional inductive bias, we pretrain matched 100M-parameter models on OpenWebText (OWT) for 200K steps at length 1,024 (gokaslan2019openwebtext). Component analyses use LLaDA-7B with 50K/2K Tulu train/test examples. All training uses  8\times  A100 80GB GPUs.




To make these questions comparable, RoPE (su2024roformer) serves as the primary baseline, while ALiBi (press2022alibi) and absolute embeddings provide controlled-pretraining diagnostics. Within each comparison, tokenizer, corruption, token budget, optimizer, decoding, and normalization are fixed. Post-training activates MDLMPE heads progressively from 10% to 90% of updates; from-scratch models use it throughout. Appendix B specifies the complete protocol.






4.2 Instruction Post-Training at 7B/8B Scale



With 
  - rev_ev_f090f5a8b3a69cf461e3aaf7 · wrk_a1eed2c30e482db5c6255f8f · parsed_9d11df7296064285e625607c [24000, 32000): the evaluation protocol fixed, we first ask whether a state-dependent coordinate can be introduced after pretraining while preserving the backbone’s learned geometry. The matched results in Table 1 show improvements across knowledge, reasoning, and code tasks. On LLaDA–Tulu, HellaSwag increases from 68.6 to 71.4 and GSM8K from 67.4 to 70.1. On DREAM–Tulu, MATH increases from 35.5 to 36.4 and HumanEval from 50.4 to 52.8; DREAM–SmolTalk also improves HellaSwag from 71.4 to 73.1. Since each comparison shares its starting checkpoint, data order, scheduler, decoding budget, and selection rule, these gains demonstrate that MDLMPE can add availability structure effectively through instruction post-training.






4.3 Controlled Pretraining and Cross-Corpus Evaluation



Post-training establishes checkpoint compatibility, but from-scratch pretraining asks the complementary question of whether availability awareness is useful as an inductive bias in its own right. We therefore train matched 100M-parameter models and report pretraining-validation and zero-shot perplexity in Table 2. For LLaDA-100M, MDLMPE obtains 229.80 on 1BW compared with 239.34 for RoPE, 203.65 on Text8 compared with 214.31, and 26.13 on OWT compared with 27.08. DREAM-100M shows particularly clear improvements on PTB, from 97.05 to 81.24, and on WikiText-2, from 63.74 to 58.82; its WikiText-103 perplexity also reaches 61.64. Together, the in-domain and external-corpus results show that availability-aware positioning contributes during pretraining and carries into zero-shot evaluation across different document structures.







Corpus	
RoPE	
ALiBi	
MDLMPE	


LLaDA-100M	


1BW	
239.34	
273.42	
229.80	


PTB	
144.55	
135.60	
170.18	


Text8	
214.31	
243.30	
203.65	


WT103	
103.12	
107.09	
104.84	


WT2	
71.07	
87.18	
68.10	


OWT	
27.08	
26.41	
26.13	


DREAM-100M	


1BW	
196.50	
198.73	
194.54	


PTB	
97.05	
101.53	
81.24	


Text8	
116.94	
103.46	
107.10	


WT103	
64.49	
62.79	
61.64	


WT2	
63.74	
61.28	
58.82	


OWT	
52.37	
52.64	
52.29	



Table 2: Controlled pretraining-validation and zero-shot perplexity for 100M-parameter LLaDA and DREAM models. OWT is the training distribution; the remaining corpora evaluate cross-corpus transfer.




4.4 Robustness under Blockwise Post-Training



Beyond the training regime, blockwise generation changes the visibility structure that MDLMPE is designed to represent. Varying the active block determines which response positions are jointly available and thus directly tests topology sensitivity. The two visibility patterns are illustrated in Figure 6, while each comparison in Table 3 shares its checkpoint, prompt, block rule, denoising budget, and extractor. Block size changes  r_{ij,f}  through the mask state; MDLMPE receives no block ID and leaves the update rule unchanged.






 Refer to caption 


Figure 6: Blocked-context and full-sequence block diffusion. MDLMPE encodes the visibility pattern presented to attention.






Pos.	
B	
MMLU	
ARC	
Hella.	


DREAM-7B	


RoPE	
16	
61.3	
63.4	
66.0	


MDLMPE	
16	
61.8	
63.2	
67.1	


RoPE	
32	
61.7	
62.8	
65.1	


MDLMPE	
32	
61.9	
63.3	
67.7	


RoPE	
64	
60.9	
63.1	
66.6	


MDLMPE	
64	
62.0	
63.3	
65.9	


LLaDA-8B	


RoPE	
16	
60.1	
60.7	
68.4	


MDLMPE	
16	
60.4	
60.1	
68.4	


RoPE	
32	
59.5	
60.2	
67.4	


MDLMPE	
32	
59.9	
60.8	
67.9	


RoPE	
64	
59.6	
60.0	
68.2	


MDLMPE	
64	
60.3	
60.9	
68.6	





Table 3: Matched block-size results. B denotes block size; all scores are accuracies (%). ARC denotes ARC-Challenge. Within each model panel, data, decoding budget, and evaluation harness are fixed.





Under this controlled change in visibility, the block-size sweep provides concrete evidence across both backbones. For DREAM-7B at block size 32, HellaSwag increases from 65.1 to 67.7 and ARC-Challenge from 62.8 to 63.3. At block size 64, DREAM reaches 62.0 on MMLU and 63.3 on ARC-Challenge. LLaDA-8B at block size 64 improves MMLU from 59.6 to 60.3, ARC-Challenge from 60.0 to 60.9, and HellaSwag from 68.2 to 68.6. Because the same encoder is used without a block identifier, these improvements show that MDLMPE responds directly to the visibility pattern produced by different block configurations.






4.5 Component Analysis



Finally, we connect the end-to-end gains back to the structure of the method by examining how its components combine. The incremental configurations in Table 4 introduce binary availability, Gaussian locality, the shifted-sine basis, and the embedding path in sequence. The reported final row corresponds to the complete dual-path MDLMPE method; the intermediate rows characterize component interactions rather than implying that every added component improves the metric in isolation.







Bin.	
Gauss.	
Basis	
Emb.	
Train loss \downarrow 	
Eval PPL \downarrow 	




–	
–	
–	
–	
3.159	
17.24	


✓	
–	
–	
–	
3.193	
17.67	


✓	
✓	
–	
–	
3.154	
16.88	


✓	
✓	
✓	
–	
3.163	
17.05	


✓	
✓	
✓	
✓	
3.131	
16.13	



Table 4: Component analysis during LLaDA-7B instruction post-training on 50K Tulu examples, evaluated on 2K examples. The first row is RoPE (su2024roformer); the final row is the dual-path MDLMPE method.


The progression in Table 4 provides a direct link between the representation design and its optimization behavior. Under matched data order, seed, and checkpoint rules, the Gaussian configuration obtains a training loss of 3.154 and an evaluation perplexity of 16.88. The complete dual-path configuration achieves the strongest reported values, with a training loss of 3.131 and an evaluation perplexity of 16.13. These results support combining target-relative Gaussian structure, the multiscale basis, and the two feature-injection paths in the main method. Appendix E further links the aggregate ARC, MMLU, and GSM8K metrics to paired generations.








5 Conclusion



This work introduced MDLMPE, which, to our knowledge, is the first distribution-aware positional encoding method designed for masked diffusion language models. To address the dynamically changing and non-contiguous distributions of revealed and masked positions during denoising, MDLMPE builds upon RoPE to represent token availability through binary availability states, Gaussian local weighting, and a RoPE-aligned sinusoidal basis transformation. The resulting features are incorporated into token embeddings and selected rotary phases. Experiments on LLaDA and DREAM, including supervised fine-tuning of 7B/8B models and pretraining and zero-shot evaluation at the 100M scale, demonstrate that MDLMPE generally outperforms RoPE. These results indicate that dynamic token distributions provide MDLMs with useful positional cues beyond absolute position indices, highlighting the research value and practical potential of MDLMPE. Future work will further evaluate its pretraining effectiveness and scalability on larger MDLMs, explore more effective approaches to token-position-distribution modeling, positional encoding, and feature injection, and examine its generalization across a broader range of model architectures and data distributions.






Supplementary Material for MDLMPE:

Distribution Aware Positional Encoding for Masked Diffusion Language Models

Tong Ling1,
Hang Lei2,
Feng Xiao2,
Changhui Sun3,
Jiahang Xie4,
Hao Liu2,
Lu Liu2,
Yanlong Du2






Supplementary Material





Overview




• 

Appendix A: Detailed formulation.


– 

A.1 RoPE-aligned sinusoidal coordinates formalizes the revealed-token indicator and the paired sinusoidal reference aligned with the RoPE frequency grid.




– 

A.2 Embedding-level injection characterizes residual-stream conditioning by availability-distribution features, its complementarity to rotary attention, and its information-independence and stability properties.




– 

A.3 RoPE-aligned sinusoidal basis examines the shared frequency grid, linear projection, spectral properties, and associated limitations of the fixed coordinate basis.




– 

A.4 Local availability ratios and rotary injecti
  - rev_ev_93f06df3a0f700cf565d526d · wrk_952f020e3dcf244a2a835cb7 · abs_c7185cd46a4a8e3aa0bbeca1 [0, 1897): Every Transformer architecture dedicates enormous capacity to learning rich representations in semantic embedding space -- yet the rotation manifold acted upon by Rotary Positional Embeddings (RoPE) has been treated as a fixed, hand-crafted structure, populated only by discrete ordinal indices. We argue that this rotation space is a largely overlooked second dimension of expressivity in the attention mechanism, one whose systematic exploration may open a new door for attention-based architectures. The analogy to complex numbers is instructive: just as introducing the imaginary axis -- orthogonal to and independent of the real line -- unlocked new algebraic structure once believed impossible, treating the rotation manifold as a learnable, signal-conditioned space opens an orthogonal degree of freedom in attention. In this framing, the token embedding encodes the semantic (real) component of a representation -- what a token means -- while the rotation encodes its dynamic (imaginary) component -- how it relates to every other token across time, position, and context. We introduce SIREN-RoPE, a concrete instantiation of this idea, which populates the rotation dimension with heterogeneous signals -- continuous timestamps, cyclical temporal patterns, and categorical metadata -- via a dual-branch Sinusoidal Representation Network (SIREN). As a proof of concept, we evaluate on a production-scale news feed dataset from a major social network using a generative recommender as the ranking model, demonstrating that activating this hidden dimension yields consistent improvements across calibration and ranking objectives with negligible computational overhead. We invite the community to view the rotation space not as a solved positional-encoding detail, but as an untapped axis whose rich structure may prove as consequential for attention as the imaginary unit proved for algebra.
  - rev_ev_cb565957dbc3a4a2345aecf2 · wrk_91de6c6b1edbaeeb8ec4cf5b · abs_bcf6931c7aa79d4dbbc307c9 [0, 1890): Standard transformer attention computes pairwise token similarity but treats all tokens as equally salient and all positions as equally local, regardless of the informational structure of the input. We identify two complementary inductive biases that standard attention lacks: energy salience (which tokens concentrate informational energy, learned end-to-end without explicit frequency decomposition) and scale-selective locality (how far positional influence extends at each frequency, implemented via Morlet wavelet encoding). We address both with two simple components. Energy-Gated Attention (EGA) gates value aggregation by a learned energy estimate of key token embeddings, computed via a single linear projection; it selects what to attend to. Morlet Positional Encoding (MoPE) replaces fixed sinusoidal encodings with learned Gaussian-windowed wavelets that adapt the joint position-frequency localization to the corpus; it specifies where attention operates at each scale. On TinyShakespeare, EGA alone achieves +0.092 validation loss improvement over standard attention (+0.103 over Phase 1-3 baseline); MoPE alone is -0.032 (below baseline as a standalone encoding); but their combination achieves +0.119 -- more than the sum of parts. This superadditivity, observed across two independent training runs, is the central empirical finding: salience and locality are complementary inductive biases, each addressing a gap the other cannot fill alone. Ablations confirm that structured spectral priors (Morlet wavelet gates, scale-initialized heads, fixed sinusoidal PE) consistently underperform their unconstrained learned counterparts, while complementary learned components interact superadditively. All experiments are at small scale (<=6M parameters, character-level benchmarks, single seed); larger-scale multi-seed validation is the most important direction for future work.
  - rev_ev_2979f4189bb0b5f164e26a2f · wrk_418cf0b872184bec6b65f54f · abs_756fe2496d84a60793e7c01e [0, 1608): Vision Transformers (ViTs) are increasingly used in split-inference systems, where edge devices transmit intermediate token representations to a remote cloud. In this setting, token reduction lowers computation and communication costs, while token shuffling disrupts the spatial organization of the transmitted tokens, potentially limiting information leakage. However, their privacy benefits remain unclear against feature inversion attacks, which attempt to reconstruct the input from the transmitted embeddings. In this work, we show that, despite disrupting the spatial structure required by conventional reconstruction attacks, transmitted token embeddings retain substantial positional information. Based on this observation, we introduce the Spatially Aligned Reconstruction Attack (SARA), a unified pipeline that predicts token positions, restores their spatial layout, reconstructs missing embeddings using a feature-space masked autoencoder, and recovers the input image. Our results demonstrate that token shuffling provides only apparent privacy, as SARA largely reconstructs the original token organization. Token reduction offers stronger protection, but significant leakage persists when the retained tokens preserve sufficient semantic and positional information. Finally, we introduce a lightweight edge-side defense that removes positional embeddings and progressively adapts the edge-side transformer blocks through knowledge distillation. It substantially reduces attack performance against SARA, while preserving downstream task accuracy and requiring no changes to the cloud-side model.
  - rev_ev_9ce837ef981c1c31304b78a9 · wrk_d1f711b808ce009402b523e1 · abs_f9af95cfb275269756f5609b [0, 1809): Transformer architectures have achieved remarkable success across diverse domains; however, directly applying their standard self-attention mechanism to recommendation often yields suboptimal performance, sometimes even trailing behind well-designed simple recommendation models. In this paper, we reveal that this performance bottleneck stems from severe embedding and attention collapse unique to recommendation scenarios. The heterogeneity and long-tail nature of recommendation data lead to a severe spectral collapse dominated by a few principal singular values. We further theoretically demonstrate that this triggers a vicious cycle in recommendation model's forward and backward propagation, which accelerates embedding and attention collapse and limits the model's scaling capability with increased depth. To address these issues, we propose SpecFormer, a novel Spectral-Aware Transformer designed for mitigating embedding and attention collapse in recommendation. Specifically, SpecFormer introduces 1) a Learnable Spectral Softening module to dynamically smooth the singular values distribution of the input token embeddings; 2) a Spectrum-softened Attention mechanism to model feature interaction under a more uniform spectral distribution space; 3) a Spectral Residual Position Encoding via Taylor expansion of singular values, explicitly providing a spectral inductive bias for feature interactions. Extensive experiments on one industrial and two public datasets demonstrate that SpecFormer significantly outperforms state-of-the-art baselines. Notably, SpecFormer has been successfully deployed in a real-world commercial recommender system and exhibits exceptional scaling capabilities: stacking SpecFormer layers actively improves the attention effective rank and recommendation performance.
  - rev_ev_27b8f522c414ab4f392f4c82 · wrk_b98e4e299d06a6a566a3d5ac · abs_ee670cda3bdf93b33d3558a7 [0, 1343): As large language models (LLMs) continue to scale, the memory footprint of key-value (KV) caches during inference has become a significant bottleneck. Existing approaches primarily focus on compressing KV caches within a single prompt or reusing shared prefixes or frequently ocurred text segments across prompts. However, such strategies are limited in scenarios where prompts are semantically similar but lexically different, which frequently occurs in tasks such as multi-document summarization and conversational agents. We propose \textit{SemShareKV}, a KV cache sharing and compression framework that accelerates LLM inference by reusing KVCache in semantically similar prompts. Instead of relying on exact token matches, SemShareKV applies fuzzy token matching using locality-sensitive hashing (LSH) on token embeddings and incorporates Rotary Position Embedding (RoPE) to better preserve positional information. By selectively reusing relevant key-value pairs from a reference prompt's cache, SemShareKV reduces redundant computation while maintaining output quality. Experiments on diverse summarization datasets show up to 6.25$\times$ speedup and 42\% lower GPU memory usage with 5k tokens input, with negligible quality degradation. These results highlight the potential of semantic-aware cache sharing for efficient LLM inference.

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-1：比较证据不足，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：文献比较评审发生技术错误，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-3：比较证据不足，尚不能作出新颖性判断。
- NP-3：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_41050e5131630ca2b929ce0c: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- 被拒绝证据：card_68b8b64c4c9abd5977e7a2f4: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 3 次、失败 1 次、未执行 0 项。存在检索执行失败；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 4 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-3：已记录检索执行：arxiv 成功 6 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- 部分单卡核验已保存，但查新点汇总未完成；局部核验不能替代最终裁定。
- NP-1 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.
- NP-3 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

- card_41050e5131630ca2b929ce0c：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- card_68b8b64c4c9abd5977e7a2f4：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- Kwai Summary Attention Technical Report：[https://arxiv.org/pdf/2604.24432](https://arxiv.org/pdf/2604.24432)
- FreqFormer: Hierarchical Frequency-Domain Attention with Adaptive Spectral Routing for Long-Sequence Video Diffusion Transformers：[https://arxiv.org/pdf/2604.22808](https://arxiv.org/pdf/2604.22808)
- Investigating End-to-End ASR Architectures for Long Form Audio Transcription：[https://arxiv.org/pdf/2309.09950](https://arxiv.org/pdf/2309.09950)
- Beyond Attentive Tokens: Incorporating Token Importance and Diversity for Efficient Vision Transformers：[https://arxiv.org/pdf/2211.11315](https://arxiv.org/pdf/2211.11315)
- ETC: Encoding Long and Structured Inputs in Transformers：[https://arxiv.org/pdf/2004.08483](https://arxiv.org/pdf/2004.08483)
- Generating High-quality Symbolic Music Using Fine-grained Discriminators：[https://arxiv.org/pdf/2408.01696](https://arxiv.org/pdf/2408.01696)
- Self-Similarity-Based and Novelty-based loss for music structure analysis：[https://arxiv.org/pdf/2309.02243](https://arxiv.org/pdf/2309.02243)
- RPPNet: Perceptually-Grouped Rhythm-Pitch Primitives for Long-Term Structure Melody Generation via Boundary-Aware Modeling：[https://arxiv.org/pdf/2607.19776](https://arxiv.org/pdf/2607.19776)
- SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：[https://arxiv.org/pdf/2211.08141](https://arxiv.org/pdf/2211.08141)
- Fusing Memory and Attention: A study on LSTM, Transformer and Hybrid Architectures for Symbolic Music Generation：[https://arxiv.org/pdf/2603.21282](https://arxiv.org/pdf/2603.21282)
- Learning Transposition-Invariant Interval Features from Symbolic Music and Audio：[https://arxiv.org/pdf/1806.08236](https://arxiv.org/pdf/1806.08236)
- SqueezeComposer: Temporal Speed-up is A Simple Trick for Long-form Music Composing：[https://arxiv.org/pdf/2603.21073](https://arxiv.org/pdf/2603.21073)
- Automatic Segmentation of Broadcast News Audio using Self Similarity Matrix：[https://arxiv.org/pdf/1403.6901](https://arxiv.org/pdf/1403.6901)
- Efficient Long-Sequence Diffusion Modeling for Symbolic Music Generation：[https://arxiv.org/pdf/2603.00576](https://arxiv.org/pdf/2603.00576)
- Position Matters: Feature Inversion Attacks in ViT Split Inference with Token Reduction and Shuffling：[https://arxiv.org/pdf/2609.01232](https://arxiv.org/pdf/2609.01232)
- MDLMPE: Distribution Aware Positional Encoding for Masked Diffusion Language Models：[https://arxiv.org/pdf/2608.03769](https://arxiv.org/pdf/2608.03769)
- SpecFormer: Mitigating Embedding and Attention Collapse via Spectral-Aware Transformer for Recommendation：[https://arxiv.org/pdf/2607.24025](https://arxiv.org/pdf/2607.24025)
- One Image, No Tokens: A Controlled Study of Glyph-Based Chinese Language Modeling：[https://arxiv.org/pdf/2607.03994](https://arxiv.org/pdf/2607.03994)
- Energy-Gated Attention and Wavelet Positional Encoding: Complementary Inductive Biases for Transformer Attention：[https://arxiv.org/pdf/2605.26355](https://arxiv.org/pdf/2605.26355)
- Learning to Rotate: Temporal and Semantic Rotary Encoding for Sequential Modeling：[https://arxiv.org/pdf/2604.24717](https://arxiv.org/pdf/2604.24717)
- Fusion Matters: Length-Aware Analysis of Positional-Encoding Fusion in Transformers：[https://arxiv.org/pdf/2601.05807](https://arxiv.org/pdf/2601.05807)
- SemShareKV: Efficient KVCache Sharing for Semantically Similar Prompts via Token-Level LSH Matching：[https://arxiv.org/pdf/2509.24832](https://arxiv.org/pdf/2509.24832)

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
| 任务读取、构建及补正审计 | research-runs/NP-3/T-R2-SEMANTIC-1/attempt-2.json | [查看文件](<../research-runs/NP-3/T-R2-SEMANTIC-1/attempt-2.json>) |

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
